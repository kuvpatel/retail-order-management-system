import { NavLink, Outlet } from "react-router-dom";

export default function MainLayout() {
  return (
    <div className="container-fluid p-0">
      <div className="row g-0">

        {/* Sidebar */}
        <aside className="col-md-3 col-lg-2 sidebar">

          <div className="p-3">

            <div className="mb-4">
              <h3 className="fw-bold text-white mb-0">
                Retail API
              </h3>

              <small className="text-secondary">
                Management Dashboard
              </small>
            </div>

            {/* Home */}
            <div className="menu-section mb-4">
              <NavLink
                to="/"
                end
                className={({ isActive }) =>
                  `sidebar-link ${isActive ? "active" : ""}`
                }
              >
                <i className="bi bi-house-door me-2"></i>
                Home
              </NavLink>
            </div>

            {/* Management */}
            <div className="menu-section mb-4">

              <h6 className="menu-title">
                Management
              </h6>

              <NavLink
                to="/customers"
                className={({ isActive }) =>
                  `sidebar-link ${isActive ? "active" : ""}`
                }
              >
                <i className="bi bi-people me-2"></i>
                Customers
              </NavLink>

              <NavLink
                to="/orders"
                className={({ isActive }) =>
                  `sidebar-link ${isActive ? "active" : ""}`
                }
              >
                <i className="bi bi-box-seam me-2"></i>
                Orders
              </NavLink>

              <NavLink
                to="/categories"
                className={({ isActive }) =>
                  `sidebar-link ${isActive ? "active" : ""}`
                }
              >
                <i className="bi bi-tags me-2"></i>
                Categories
              </NavLink>

            </div>

            {/* Reports */}
            <div className="menu-section">

              <h6 className="menu-title">
                Reports
              </h6>

              <NavLink
                to="/reports/dashboard"
                className={({ isActive }) =>
                  `sidebar-link ${isActive ? "active" : ""}`
                }
              >
                <i className="bi bi-speedometer2 me-2"></i>
                Dashboard
              </NavLink>

              <NavLink
                to="/reports/customers/top-spenders"
                className={({ isActive }) =>
                  `sidebar-link ${isActive ? "active" : ""}`
                }
              >
                <i className="bi bi-currency-pound me-2"></i>
                Top Spenders
              </NavLink>

              <NavLink
                to="/reports/products/top-selling"
                className={({ isActive }) =>
                  `sidebar-link ${isActive ? "active" : ""}`
                }
              >
                <i className="bi bi-star me-2"></i>
                Top Products
              </NavLink>

              <NavLink
                to="/reports/categories/sales"
                className={({ isActive }) =>
                  `sidebar-link ${isActive ? "active" : ""}`
                }
              >
                <i className="bi bi-graph-up-arrow me-2"></i>
                Category Sales
              </NavLink>

            </div>

          </div>
        </aside>

        {/* Main Content */}
        <main className="col-md-9 col-lg-10 bg-light min-vh-100">

          {/* Top Navigation Bar */}
          <div className="bg-white border-bottom shadow-sm px-4 py-3">
            <h4 className="mb-0">
              Retail Customer Orders
            </h4>
          </div>

          {/* Page Content */}
          <div className="p-4">
            <Outlet />
          </div>

        </main>

      </div>
    </div>
  );
}