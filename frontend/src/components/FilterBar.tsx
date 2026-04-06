"use client";
import { Filters } from "@/lib/api";

interface Props {
  filters: Filters;
  onChange: (f: Filters) => void;
}

export default function FilterBar({ filters, onChange }: Props) {
  const set = (key: keyof Filters, value: string) =>
    onChange({ ...filters, [key]: value || undefined, page: 1 });

  return (
    <div className="bg-white rounded-xl shadow p-4 grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3">
      <input
        className="border rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-400"
        placeholder="Brand"
        value={filters.brand || ""}
        onChange={(e) => set("brand", e.target.value)}
      />
      <input
        className="border rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-400"
        placeholder="Model"
        value={filters.model || ""}
        onChange={(e) => set("model", e.target.value)}
      />
      <input
        type="number"
        className="border rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-400"
        placeholder="Year from"
        value={filters.year_min || ""}
        onChange={(e) => set("year_min", e.target.value)}
      />
      <input
        type="number"
        className="border rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-400"
        placeholder="Price max (¥)"
        value={filters.price_max || ""}
        onChange={(e) => set("price_max", e.target.value)}
      />
      <select
        className="border rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-400"
        value={filters.transmission || ""}
        onChange={(e) => set("transmission", e.target.value)}
      >
        <option value="">Transmission</option>
        <option value="Automatic">Automatic</option>
        <option value="Manual">Manual</option>
        <option value="CVT">CVT</option>
      </select>
      <select
        className="border rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-400"
        value={`${filters.sort_by || "created_at"}:${filters.sort_order || "desc"}`}
        onChange={(e) => {
          const [sort_by, sort_order] = e.target.value.split(":");
          onChange({ ...filters, sort_by, sort_order, page: 1 });
        }}
      >
        <option value="created_at:desc">Newest</option>
        <option value="price:asc">Price ↑</option>
        <option value="price:desc">Price ↓</option>
        <option value="year:desc">Year ↓</option>
        <option value="mileage:asc">Mileage ↑</option>
      </select>
    </div>
  );
}
