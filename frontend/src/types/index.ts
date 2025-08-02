export interface User {
  id: number;
  username: string;
  email: string;
  first_name: string;
  last_name: string;
}

export interface AuthState {
  user: User | null;
  access: string | null;
  refresh: string | null;
  organisation: string | null;
  role: string | null;
  isAuthenticated: boolean;
  loading: boolean;
  error: string | null;
}

export interface TariffUpdate {
  id: number;
  date: string;
  country: string;
  product: string;
  new_rate: number;
  source_url: string | null;
  created_at: string;
  updated_at: string;
}

export interface FTAAgreement {
  id: number;
  name: string;
  countries_involved: string[];
  start_date: string;
  summary: string;
  document_url: string | null;
  created_at: string;
  updated_at: string;
}

export interface BunkerPrice {
  id: number;
  port: string;
  date: string;
  fuel_type: string;
  fuel_type_display: string;
  price_per_ton: number;
  created_at: string;
  updated_at: string;
}

export interface MarketStatistic {
  id: number;
  country: string;
  commodity: string;
  date: string;
  value: number;
  volume: number | null;
  source_url: string | null;
  created_at: string;
  updated_at: string;
}

export interface Alert {
  id: number;
  type: string;
  type_display: string;
  title: string;
  summary: string;
  region_tag: string;
  effective_date: string;
  created_at: string;
  updated_at: string;
}

export interface PaginatedResponse<T> {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
}