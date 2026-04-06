BRAND_MAP = {
    "トヨタ": "Toyota", "ホンダ": "Honda", "日産": "Nissan", "マツダ": "Mazda",
    "スバル": "Subaru", "三菱": "Mitsubishi", "スズキ": "Suzuki", "ダイハツ": "Daihatsu",
    "レクサス": "Lexus", "BMW": "BMW", "メルセデス・ベンツ": "Mercedes-Benz",
    "アウディ": "Audi", "フォルクスワーゲン": "Volkswagen", "ボルボ": "Volvo",
    "プジョー": "Peugeot", "フォード": "Ford", "シボレー": "Chevrolet",
    "ジープ": "Jeep", "ポルシェ": "Porsche", "フェラーリ": "Ferrari",
    "ランボルギーニ": "Lamborghini", "マクラーレン": "McLaren", "ベントレー": "Bentley",
    "ロールスロイス": "Rolls-Royce", "アルファロメオ": "Alfa Romeo",
}

TRANSMISSION_MAP = {
    "AT": "Automatic", "MT": "Manual", "CVT": "CVT", "DCT": "DCT",
    "オートマ": "Automatic", "マニュアル": "Manual", "セミAT": "Semi-Auto",
}

FUEL_MAP = {
    "ガソリン": "Gasoline", "ディーゼル": "Diesel", "ハイブリッド": "Hybrid",
    "電気": "Electric", "プラグインハイブリッド": "Plug-in Hybrid",
    "LPG": "LPG", "天然ガス": "CNG",
}

BODY_MAP = {
    "セダン": "Sedan", "SUV": "SUV", "ミニバン": "Minivan", "ハッチバック": "Hatchback",
    "クーペ": "Coupe", "ワゴン": "Wagon", "コンバーチブル": "Convertible",
    "軽自動車": "Kei Car", "トラック": "Truck", "バン": "Van",
    "ステーションワゴン": "Station Wagon", "クロスオーバー": "Crossover",
}

DRIVE_MAP = {
    "2WD": "2WD", "4WD": "4WD", "FF": "FWD", "FR": "RWD",
    "AWD": "AWD", "MR": "MR", "4×4": "4x4",
}

COLOR_MAP = {
    "ホワイト": "White", "ブラック": "Black", "シルバー": "Silver",
    "グレー": "Gray", "レッド": "Red", "ブルー": "Blue", "グリーン": "Green",
    "イエロー": "Yellow", "ブラウン": "Brown", "ゴールド": "Gold",
    "オレンジ": "Orange", "パープル": "Purple", "ベージュ": "Beige",
    "白": "White", "黒": "Black", "赤": "Red", "青": "Blue",
}

def translate(value: str, mapping: dict) -> str:
    if not value:
        return value
    return mapping.get(value.strip(), value.strip())

def parse_price(text: str) -> int:
    """Парсит цену из японского формата: '198万円' -> 1980000"""
    if not text:
        return 0
    text = text.replace(",", "").replace(" ", "").replace("円", "")
    if "万" in text:
        parts = text.split("万")
        man = float(parts[0]) if parts[0] else 0
        rest = float(parts[1]) if len(parts) > 1 and parts[1] else 0
        return int(man * 10000 + rest)
    try:
        return int(float(text))
    except:
        return 0

def parse_mileage(text: str) -> int:
    """Парсит пробег: '3.2万km' -> 32000"""
    if not text:
        return 0
    text = text.replace(",", "").replace(" ", "").replace("km", "").replace("Km", "")
    if "万" in text:
        parts = text.split("万")
        return int(float(parts[0]) * 10000)
    try:
        return int(float(text))
    except:
        return 0

def parse_engine(text: str) -> float:
    """Парсит объём двигателя: '2000cc' -> 2.0"""
    if not text:
        return 0.0
    text = text.replace("cc", "").replace("CC", "").replace("L", "").strip()
    try:
        val = float(text)
        return round(val / 1000, 1) if val > 100 else val
    except:
        return 0.0
