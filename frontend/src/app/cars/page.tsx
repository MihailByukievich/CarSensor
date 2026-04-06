"use client";
import { useEffect, useState, useCallback } from "react";
import { useRouter } from "next/navigation";
import Cookies from "js-cookie";
import { fetchCars, CarList, Filters } from "@/lib/api";
import CarCard from "@/components/CarCard";
import FilterBar from "@/components/FilterBar";
import Pagination from "@/components/Pagination";

export default function CarsPage() {
  const router = useRouter();
  const [data, setData] = useState<CarList | null>(null);
  const [filters, setFilters] = useState<Filters>({ page: 1, page_size: 20 });
  const [loading, setLoading] = useState(true);

  const load = useCallback(async () => {
    setLoading(true);
    try {
      const result = await fetchCars(filters);
      setData(result);
    } catch {
      router.push("/login");
    } finally {
      setLoading(false);
    }
  }, [filters, router]);

  useEffect(() => {
    if (!Cookies.get("token")) {
      router.push("/login");
      return;
    }
    load();
  }, [load, router]);

  function logout() {
    Cookies.remove("token");
    router.push("/login");
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white shadow-sm sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 py-3 flex items-center justify-between">
          <h1 className="text-xl font-bold text-blue-700">CarSensor</h1>
          <button onClick={logout} className="text-sm text-gray-500 hover:text-red-500 transition">
            Logout
          </button>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 py-6 space-y-4">
        <FilterBar filters={filters} onChange={setFilters} />

        {loading ? (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            {Array.from({ length: 8 }).map((_, i) => (
              <div key={i} className="bg-white rounded-xl shadow h-64 animate-pulse" />
            ))}
          </div>
        ) : data && data.items.length > 0 ? (
          <>
            <p className="text-sm text-gray-500">{data.total} cars found</p>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              {data.items.map((car) => (
                <CarCard key={car.id} car={car} />
              ))}
            </div>
            <Pagination
              page={data.page}
              total={data.total}
              pageSize={data.page_size}
              onChange={(p) => setFilters((f) => ({ ...f, page: p }))}
            />
          </>
        ) : (
          <div className="text-center py-20 text-gray-400">No cars found</div>
        )}
      </main>
    </div>
  );
}
