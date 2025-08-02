import React, { useEffect, useState } from 'react';
import { useAppSelector } from '../hooks/redux';
import api from '../services/api';
import { Alert, BunkerPrice, TariffUpdate } from '../types';

const Dashboard: React.FC = () => {
  const { user, organisation } = useAppSelector((state) => state.auth);
  const [alerts, setAlerts] = useState<Alert[]>([]);
  const [bunkerPrices, setBunkerPrices] = useState<BunkerPrice[]>([]);
  const [tariffs, setTariffs] = useState<TariffUpdate[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const [alertsRes, bunkerRes, tariffsRes] = await Promise.all([
        api.get('/alerts/recent/'),
        api.get('/bunker/latest_prices/'),
        api.get('/tariffs/?page_size=5'),
      ]);

      setAlerts(alertsRes.data);
      setBunkerPrices(bunkerRes.data);
      setTariffs(tariffsRes.data.results);
    } catch (error) {
      console.error('Error fetching dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center min-h-screen">
        <div className="text-gray-500">Loading...</div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900">
          Welcome back, {user?.first_name || user?.username}!
        </h1>
        <p className="text-gray-600 mt-1">{organisation}</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8">
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Recent Alerts</h2>
          {alerts.length > 0 ? (
            <div className="space-y-3">
              {alerts.slice(0, 3).map((alert) => (
                <div key={alert.id} className="border-l-4 border-indigo-500 pl-4">
                  <p className="text-sm font-medium text-gray-900">{alert.title}</p>
                  <p className="text-xs text-gray-500">
                    {alert.type_display} - {new Date(alert.effective_date).toLocaleDateString()}
                  </p>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-500">No recent alerts</p>
          )}
        </div>

        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Latest Bunker Prices</h2>
          {bunkerPrices.length > 0 ? (
            <div className="space-y-2">
              {bunkerPrices.slice(0, 4).map((price) => (
                <div key={price.id} className="flex justify-between items-center">
                  <div>
                    <p className="text-sm font-medium text-gray-900">{price.port}</p>
                    <p className="text-xs text-gray-500">{price.fuel_type_display}</p>
                  </div>
                  <p className="text-sm font-semibold text-gray-900">
                    ${price.price_per_ton}
                  </p>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-500">No bunker prices available</p>
          )}
        </div>

        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Recent Tariff Updates</h2>
          {tariffs.length > 0 ? (
            <div className="space-y-2">
              {tariffs.slice(0, 3).map((tariff) => (
                <div key={tariff.id}>
                  <p className="text-sm font-medium text-gray-900">
                    {tariff.country} - {tariff.product}
                  </p>
                  <p className="text-xs text-gray-500">
                    New rate: {tariff.new_rate}%
                  </p>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-500">No tariff updates</p>
          )}
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Quick Links</h2>
          <div className="grid grid-cols-2 gap-4">
            <a
              href="/tariffs"
              className="bg-indigo-50 p-4 rounded-lg text-center hover:bg-indigo-100 transition"
            >
              <p className="text-indigo-700 font-medium">Tariff Updates</p>
            </a>
            <a
              href="/bunker"
              className="bg-green-50 p-4 rounded-lg text-center hover:bg-green-100 transition"
            >
              <p className="text-green-700 font-medium">Bunker Prices</p>
            </a>
            <a
              href="/fta"
              className="bg-blue-50 p-4 rounded-lg text-center hover:bg-blue-100 transition"
            >
              <p className="text-blue-700 font-medium">FTA Agreements</p>
            </a>
            <a
              href="/market"
              className="bg-purple-50 p-4 rounded-lg text-center hover:bg-purple-100 transition"
            >
              <p className="text-purple-700 font-medium">Market Stats</p>
            </a>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Your Watchlist</h2>
          <p className="text-gray-500 text-center py-8">
            Watchlist feature coming soon...
          </p>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;