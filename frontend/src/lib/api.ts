import axios from "axios";
import Cookies from "js-cookie";

const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000",
});

api.interceptors.request.use((config) => {
  const token = Cookies.get("token");
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

api.interceptors.response.use(
  (r) => r,
  (err) => {
    if (err.response?.status === 401 && typeof window !== "undefined") {
      Cookies.remove("token");
      window.location.href = "/login";
    }
    return Promise.reject(err);
  }
);

export default api;

export interface Car {
  id: number;
  source_id: string;
  brand: string;
  model: string;
  year: number;
  mileage: number;
  price: number;
  engine_volume: number;
  transmission: string;
  fuel_type: string;
  color: string;
  body_type: string;
  drive_type: string;
  photos: string;
  description: string;
  url: string;
  created_at: string;
}

export interface CarList {
  total: number;
  page: number;
  page_size: number;
  items: Car[];
}

export interface Filters {
  brand?: string;
  model?: string;
  year_min?: number;
  year_max?: number;
  price_min?: number;
  price_max?: number;
  mileage_max?: number;
  transmission?: string;
  fuel_type?: string;
  body_type?: string;
  sort_by?: string;
  sort_order?: string;
  page?: number;
  page_size?: number;
}

export async function fetchCars(filters: Filters = {}): Promise<CarList> {
  const params = Object.fromEntries(
    Object.entries(filters).filter(([, v]) => v !== undefined && v !== "")
  );
  const { data } = await api.get<CarList>("/cars", { params });
  return data;
}

export async function fetchCar(id: number): Promise<Car> {
  const { data } = await api.get<Car>(`/cars/${id}`);
  return data;
}

export async function login(username: string, password: string): Promise<string> {
  const { data } = await api.post<{ access_token: string }>("/auth/login", {
    username,
    password,
  });
  return data.access_token;
}
