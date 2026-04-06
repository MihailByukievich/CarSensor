"use client";
import { useEffect, useState } from "react";
import { useRouter, useParams } from "next/navigation";
import Cookies from "js-cookie";
import Link from "next/link";
import { fetchCar, Car } from "@/lib/api";

function getPhotos(photos: string): string[] {
  try {
    return JSON.parse(photos) || [];
  } catch {
    return [];
  }
}

const SPEC_LABELS: [keyof Car, string][] = [
  ["brand", "Brand"],
  ["model", "Model"],
  ["year", "Year"],
  ["mileage", "Mileage"],
  ["price", "Price"],
  ["engine_volume", "Engine"],
  ["transmission", "Transmission"],
  ["fuel_type", "Fuel"],
  ["color", "Color"],
  ["body_type", "Body Type"],
  ["drive_type", "Drive"],
];

export default function CarDetailPage() {
  const router = useRouter();
  const params = useParams();
  const [car, setCar] = useState<Car | null>(null);
  const [activePhoto, setActivePhoto] = useState(0);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (!Cookies.get("token")) {
      router.push("/login");
      return;
    }
    fetchCar(Number(params.id))
      .then(setCar)
      .catch(() => router.push("/cars"))
      .finally(() => setLoading(false));
  }, [params.id, router]);

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="w-12 h-12 border-4 border-blue-600 border-t-transparent rounded-full animate-spin" />
      </div>
    );
  }

  if (!car) return null;

  const photos = getPhotos(car.photos);

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white shadow-sm sticky top-0 z-10">
        <div className="max-w-5xl mx-auto px-4 py-3 flex items-center gap-3">
          <Link href="/cars" className="text-blue-600 hover:underline text-sm">← Back</Link>
          <h1 className="text-lg font-bold">{car.brand} {car.model}</h1>
        </div>
      </header>

      <main className="max-w-5xl mx-auto px-4 py-6">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Фото */}
          <div>
            <div className="bg-gray-100 rounded-xl overflow-hidden h-72 lg:h-96">
              <img
                src={photos[activePhoto] || "/no-image.svg"}
                alt={`${car.brand} ${car.model}`}
                className="w-full h-full object-cover"
                onError={(e) => { (e.target as HTMLImageElement).src = "/no-image.svg"; }}
              />
            </div>
            {photos.length > 1 && (
              <div className="flex gap-2 mt-2 overflow-x-auto pb-1">
                {photos.map((src, i) => (
                  <button
                    key={i}
                    onClick={() => setActivePhoto(i)}
                    className={`flex-shrink-0 w-16 h-12 rounded-lg overflow-hidden border-2 transition ${i === activePhoto ? "border-blue-500" : "border-transparent"}`}
                  >
                    <img src={src} alt="" className="w-full h-full object-cover"
                      onError={(e) => { (e.target as HTMLImageElement).src = "/no-image.svg"; }} />
                  </button>
                ))}
              </div>
            )}
          </div>

          {/* Характеристики */}
          <div className="bg-white rounded-xl shadow p-6">
            <p className="text-3xl font-bold text-blue-600 mb-4">
              {car.price ? `¥${car.price.toLocaleString()}` : "Price on request"}
            </p>
            <table className="w-full text-sm">
              <tbody>
                {SPEC_LABELS.map(([key, label]) => {
                  const val = car[key];
                  if (!val) return null;
                  let display: string = String(val);
                  if (key === "mileage") display = `${(Number(val) / 1000).toFixed(1)}k km`;
                  if (key === "engine_volume") display = `${val}L`;
                  if (key === "price") return null;
                  return (
                    <tr key={key} className="border-b last:border-0">
                      <td className="py-2 text-gray-500 w-1/2">{label}</td>
                      <td className="py-2 font-medium">{display}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
            {car.url && (
              <a
                href={car.url}
                target="_blank"
                rel="noopener noreferrer"
                className="mt-4 block text-center bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2 rounded-lg transition"
              >
                View on CarSensor
              </a>
            )}
          </div>
        </div>

        {/* Описание */}
        {car.description && (
          <div className="mt-6 bg-white rounded-xl shadow p-6">
            <h2 className="font-semibold text-lg mb-2">Description</h2>
            <p className="text-gray-600 text-sm whitespace-pre-line">{car.description}</p>
          </div>
        )}
      </main>
    </div>
  );
}
