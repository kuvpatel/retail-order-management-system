import { Routes, Route } from "react-router-dom";

import MainLayout from "../layouts/MainLayout";

import HomePage from "../pages/HomePage";

import CustomersPage from "../pages/customers/CustomerPage" 

import OrderListPage from "../pages/orders/OrderListPage";
import CategoryListPage from "../pages/categories/CategoryListPage";

import DashboardPage from "../pages/reports/DashboardPage";
import TopSpendersPage from "../pages/reports/TopSpendersPage";
import TopProductsPage from "../pages/reports/TopProductsPage";
import CategorySalesPage from "../pages/reports/CategorySalesPage";
import CustomerDetailsPage from "../pages/customers/CustomerDetailsPage";

export default function AppRoutes() {
  return (
    <Routes>
      <Route element={<MainLayout />}>
        <Route path="/" element={<HomePage />} />

        {/* Customers (UPDATED) */}
        <Route path="/customers" element={<CustomersPage />} />

        <Route path="/orders" element={<OrderListPage />} />
        <Route path="/categories" element={<CategoryListPage />} />

        <Route path="/reports/dashboard" element={<DashboardPage />} />
        <Route path="/customers/:id" element={<CustomerDetailsPage />} />
        <Route
          path="/reports/customers/top-spenders"
          element={<TopSpendersPage />}
        />

        <Route
          path="/reports/products/top-selling"
          element={<TopProductsPage />}
        />

        <Route
          path="/reports/categories/sales"
          element={<CategorySalesPage />}
        />
      </Route>
    </Routes>
  );
}