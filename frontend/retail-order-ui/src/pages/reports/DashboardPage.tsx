export default function DashboardPage() {
  return (
    <>
      <h2>Dashboard</h2>

      <div className="row">

        <div className="col-md-3">
          <div className="card">
            <div className="card-body">
              <h6>Total Customers</h6>
              <h3>100</h3>
            </div>
          </div>
        </div>

        <div className="col-md-3">
          <div className="card">
            <div className="card-body">
              <h6>Total Orders</h6>
              <h3>500</h3>
            </div>
          </div>
        </div>

      </div>
    </>
  );
}