import asyncio
import json
import re
import logging
from playwright.async_api import async_playwright
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Car
from app.translator import (
    BRAND_MAP, TRANSMISSION_MAP, FUEL_MAP, BODY_MAP, DRIVE_MAP, COLOR_MAP,
    translate, parse_price, parse_mileage, parse_engine
)

logger = logging.getLogger(__name__)

BASE_URL = "https://www.carsensor.net/usedcar/search.php"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36"
}

async def scrape_listing_page(page, url: str) -> list[dict]:
    """Парсит страницу со списком автомобилей, возвращает список ссылок на детали"""
    await page.goto(url, wait_until="domcontentloaded", timeout=30000)
    await page.wait_for_timeout(2000)

    cars = []
    items = await page.query_selector_all("div.cassetteMain")
    for item in items:
        try:
            link_el = await item.query_selector("a.cassetteMain__link")
            href = await link_el.get_attribute("href") if link_el else None
            if href and not href.startswith("http"):
                href = "https://www.carsensor.net" + href
            cars.append(href)
        except Exception as e:
            logger.warning(f"Error parsing listing item: {e}")
    return [c for c in cars if c]

async def scrape_car_detail(page, url: str) -> dict | None:
    """Парсит страницу детального описания автомобиля"""
    try:
        await page.goto(url, wait_until="domcontentloaded", timeout=30000)
        await page.wait_for_timeout(1500)

        data = {"url": url, "source_id": url.split("/")[-2] if "/" in url else url}

        # Заголовок: марка + модель
        title_el = await page.query_selector("h1.carName__title")
        if title_el:
            title = await title_el.inner_text()
            parts = title.strip().split(" ", 1)
            data["brand"] = translate(parts[0], BRAND_MAP)
            data["model"] = parts[1] if len(parts) > 1 else ""

        # Цена
        price_el = await page.query_selector("span.carPrice__price")
        if price_el:
            data["price"] = parse_price(await price_el.inner_text())

        # Фото
        photos = []
        photo_els = await page.query_selector_all("img.carPhoto__image")
        for el in photo_els[:10]:
            src = await el.get_attribute("src")
            if src:
                photos.append(src)
        data["photos"] = json.dumps(photos)

        # Таблица характеристик
        spec_map = {}
        keys = await page.query_selector_all("th.carSpec__label, dt.carSpec__label")
        vals = await page.query_selector_all("td.carSpec__data, dd.carSpec__data")
        for k, v in zip(keys, vals):
            key = (await k.inner_text()).strip()
            val = (await v.inner_text()).strip()
            spec_map[key] = val

        # Альтернативный парсинг через универсальные th/td
        if not spec_map:
            ths = await page.query_selector_all("th")
            tds = await page.query_selector_all("td")
            for th, td in zip(ths, tds):
                spec_map[(await th.inner_text()).strip()] = (await td.inner_text()).strip()

        JP_KEYS = {
            "年式": "year", "走行距離": "mileage", "排気量": "engine_volume",
            "ミッション": "transmission", "燃料": "fuel_type", "色": "color",
            "ボディタイプ": "body_type", "駆動方式": "drive_type",
        }
        for jp, en in JP_KEYS.items():
            if jp in spec_map:
                val = spec_map[jp]
                if en == "year":
                    m = re.search(r"(\d{4})", val)
                    data["year"] = int(m.group(1)) if m else None
                elif en == "mileage":
                    data["mileage"] = parse_mileage(val)
                elif en == "engine_volume":
                    data["engine_volume"] = parse_engine(val)
                elif en == "transmission":
                    data["transmission"] = translate(val, TRANSMISSION_MAP)
                elif en == "fuel_type":
                    data["fuel_type"] = translate(val, FUEL_MAP)
                elif en == "color":
                    data["color"] = translate(val, COLOR_MAP)
                elif en == "body_type":
                    data["body_type"] = translate(val, BODY_MAP)
                elif en == "drive_type":
                    data["drive_type"] = translate(val, DRIVE_MAP)

        # Описание
        desc_el = await page.query_selector("div.carComment__text, p.carComment")
        if desc_el:
            data["description"] = (await desc_el.inner_text()).strip()

        return data
    except Exception as e:
        logger.error(f"Error scraping {url}: {e}")
        return None

def save_cars(cars_data: list[dict]):
    db: Session = SessionLocal()
    try:
        saved = 0
        for data in cars_data:
            if not data or not data.get("source_id"):
                continue
            existing = db.query(Car).filter(Car.source_id == data["source_id"]).first()
            if existing:
                for k, v in data.items():
                    setattr(existing, k, v)
            else:
                db.add(Car(**data))
                saved += 1
        db.commit()
        logger.info(f"Saved/updated {saved} cars")
    finally:
        db.close()

async def run_scraper(max_pages: int = 5):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent=HEADERS["User-Agent"],
            locale="ja-JP"
        )
        page = await context.new_page()

        all_car_urls = []
        for page_num in range(1, max_pages + 1):
            url = f"{BASE_URL}?STID=CS_SHOP&SORT=NEW&page={page_num}"
            logger.info(f"Scraping listing page {page_num}")
            urls = await scrape_listing_page(page, url)
            all_car_urls.extend(urls)
            if not urls:
                break
            await asyncio.sleep(2)

        logger.info(f"Found {len(all_car_urls)} car URLs")

        cars_data = []
        for i, car_url in enumerate(all_car_urls):
            logger.info(f"Scraping car {i+1}/{len(all_car_urls)}: {car_url}")
            car_data = await scrape_car_detail(page, car_url)
            if car_data:
                cars_data.append(car_data)
            await asyncio.sleep(1.5)

        await browser.close()
        save_cars(cars_data)
        return len(cars_data)

def scrape_sync():
    return asyncio.run(run_scraper())
