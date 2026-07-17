import { useState } from "react";
import { useSearchParams, useNavigate } from "react-router-dom";

import { useCustomers } from "../../hooks/useCustomer";
import { useDebounce } from "../../hooks/useDebounce";

import DeleteCustomerModal from "../../components/customers/DeleteCustomerModal";
import CustomerModal from "../../components/customers/CustomerModal";
import { useDeleteCustomer } from "../../hooks/useDeleteCustomer";
import { useCreateCustomer } from "../../hooks/useCreateCustomer";

import type { CustomerRequest } from "../../api/customerApi";

export default function CustomersPage() {
  const [searchParams, setSearchParams] = useSearchParams();
  const navigate = useNavigate();

  // ---------------------------
  // URL AS SOURCE OF TRUTH
  // ---------------------------
  const page = Number(searchParams.get("page") || "1");
  const pageSize = 10;
  const searchFromUrl = searchParams.get("search") || "";

  const [search, setSearch] = useState(searchFromUrl);
  const debouncedSearch = useDebounce(search, 500);

  const sortBy = searchParams.get("sortBy") || "lastName";
  const direction = searchParams.get("direction") || "asc";

  // ---------------------------
  // API CALL
  // ---------------------------
  const { data, isLoading, isError } = useCustomers(
    page,
    pageSize,
    debouncedSearch,
    sortBy,
    direction
  );

  const customers = data?.items ?? [];
  const paging = data?.paging;

  // ---------------------------
  // SEARCH
  // ---------------------------
  const handleSearchChange = (value: string) => {
    setSearch(value);

    setSearchParams({
      search: value,
      page: "1",
      sortBy,
      direction
    });
  };

  // ---------------------------
  // PAGINATION
  // ---------------------------
  const handleNext = () => {
    const currentPage = Number(searchParams.get("page") || "1");

    if (paging && currentPage >= paging.totalPages) return;

    setSearchParams({
      page: String(currentPage + 1),
      search: searchParams.get("search") || "",
      sortBy,
      direction
    });
  };

  const handlePrev = () => {
    const currentPage = Number(searchParams.get("page") || "1");

    if (currentPage <= 1) return;

    setSearchParams({
      page: String(currentPage - 1),
      search: searchParams.get("search") || "",
      sortBy,
      direction
    });
  };

  const [customerToDelete, setCustomerToDelete] =
  useState<{
    id: number;
    name: string;
  } | null>(null);
  
  const deleteMutation = useDeleteCustomer();

  const handleSort = (column: string) => {
    const isSameColumn = sortBy === column;
    const newDirection =
        isSameColumn && direction === "asc" ? "desc" : "asc";

        setSearchParams({
        page: "1",
        search: searchParams.get("search") || "",
        sortBy: column,
        direction: newDirection,
        });
    };

  const getSortIcon = (column: string) => {
    if (sortBy !== column) return "";
    return direction === "asc" ? " ▲" : " ▼";
  };

const handleDelete = () => {
  if (!customerToDelete) return;

  deleteMutation.mutate(customerToDelete.id, {
    onSuccess: () => {
      setCustomerToDelete(null);
    },
  });
};

const [showCreateModal, setShowCreateModal] = useState(false);

const createCustomer = useCreateCustomer();

const handleCreate = (customer: CustomerRequest) => {
    createCustomer.mutate(customer, {
        onSuccess: () => {
            setShowCreateModal(false);
        },
    });
};


  // ---------------------------
  // UI
  // ---------------------------
  return (
    <div className="container mt-4">
      <h3>Customers</h3>

      {/* SEARCH */}
      <input
        className="form-control mb-3"
        placeholder="Search..."
        value={search}
        onChange={(e) => handleSearchChange(e.target.value)}
      />

    <button
        className="btn btn-primary"
        onClick={() => setShowCreateModal(true)}
    >
        <i className="bi bi-plus-lg me-2"></i>
        Add Customer
    </button>


      {/* LOADING */}
      {isLoading && (
        <div className="alert alert-info">
          Loading customers...
        </div>
      )}

      {/* ERROR */}
      {isError && (
        <div className="alert alert-danger">
          Failed to load customers
        </div>
      )}

      {/* TABLE */}
      {!isLoading && customers.length > 0 && (
        <table className="table table-striped">
          <thead>
            <tr>
             <th onClick={() => handleSort("lastName")} style={{ cursor: "pointer" }}>
                Name{getSortIcon("lastName")}
              </th>
               <th onClick={() => handleSort("email")} style={{ cursor: "pointer" }}>
                Email{getSortIcon("email")}
              </th>

              <th onClick={() => handleSort("city")} style={{ cursor: "pointer" }}>
                City{getSortIcon("city")}
              </th>
              <th onClick={() => handleSort("country")} style={{ cursor: "pointer" }}>
                Country{getSortIcon("country")}
              </th>
            </tr>
          </thead>

          <tbody>
            {customers.map((c) => (
              <tr
                key={c.id}
                style={{ cursor: "pointer" }}
                onClick={() => navigate(`/customers/${c.id}`)}
              >
                    <td>
                    {c.firstName} {c.lastName}
                    </td>
                    <td>{c.email}</td>
                    <td>{c.city}</td>
                    <td>{c.country}</td>
                    <td width={120}>
                    <button
                        className="btn btn-outline-danger btn-sm"
                        onClick={(e) => {
                        e.stopPropagation();

                        setCustomerToDelete({
                            id: c.id,
                            name: `${c.firstName} ${c.lastName}`,
                        });
                        }}
                    >
                        Delete
                    </button>
                    </td>
               </tr>
            ))}
          </tbody>
        </table>
      )}

      {/* EMPTY STATE */}
      {!isLoading && customers.length === 0 && (
        <div className="alert alert-warning">
          No customers found
        </div>
      )}

      {/* PAGINATION */}
      {paging && (
        <div className="d-flex gap-3 align-items-center">
          <button
            className="btn btn-primary"
            onClick={handlePrev}
            disabled={page <= 1}
          >
            Prev
          </button>

          <span>
            Page {page} / {paging.totalPages}
          </span>

          <button
            className="btn btn-primary"
            onClick={handleNext}
            disabled={page >= paging.totalPages}
          >
            Next
          </button>
        </div>
      )}

    <CustomerModal
        show={showCreateModal}
        mode="create"
        onClose={() => setShowCreateModal(false)}
        onSave={handleCreate}
    />

       <DeleteCustomerModal
            show={customerToDelete !== null}
            customerName={customerToDelete?.name ?? ""}
            deleting={deleteMutation.isPending}
            onCancel={() => setCustomerToDelete(null)}
            onConfirm={handleDelete}
        />
    </div>
  );
}

