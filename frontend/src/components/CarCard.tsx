import Link from "next/link";
import { Car } from "@/lib/api";

function getFirstPhoto(photos: string): string {
  try {
    const arr = JSON.parse(photos);
    return arr[0] || "/no-image.svg";
  } catch {
    return "/no-image.png";
  }
}

export default function CarCard({ car }: { car: Car }) {
  return (
    <Link href={`/cars/${car.id}`} className="block bg-white rounded-xl shadow hover:shadow-md transition overflow-hidden">
      <div className="relative h-48 bg-gray-100">
        <img
          src={getFirstPhoto(car.photos)}
          alt={`${car.brand} ${car.model}`}
          className="w-full h-full object-cover"
          onError={(e) => { (e.target as HTMLImageElement).src = "/no-image.svg"; }}
        />
      </div>
      <div className="p-4">
        <h2 className="font-semibold text-lg truncate">{car.brand} {car.model}</h2>
        <p className="text-blue-600 font-bold text-xl mt-1">
          {car.price ? `¥${car.price.toLocaleString()}` : "—"}
        </p>
        <div className="mt-2 flex flex-wrap gap-2 text-sm text-gray-500">
          {car.year && <span>{car.year}</span>}
          {car.mileage != null && <span>{(car.mileage / 1000).toFixed(1)}k km</span>}
          {car.transmission && <span>{car.transmission}</span>}
          {car.fuel_type && <span>{car.fuel_type}</span>}
        </div>
      </div>
    </Link>
  );
}
