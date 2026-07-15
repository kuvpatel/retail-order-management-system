import { useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { useCustomer } from "../../hooks/useCustomer";
import { useUpdateCustomer } from "../../hooks/useUpdateCustomer";
import EditCustomerModal from "../../components/customers/EditCustomerModal";
import type{ UpdateCustomerRequest } from "../../api/customerApi";
import { useDeleteCustomer } from "../../hooks/useDeleteCustomer";
import  ConfirmModal from "../../components/common/ConfirmModal";

export default function CustomerDetailsPage() {
  const { id } = useParams();
  const navigate = useNavigate();
  const customerId = Number(id);
  const { data, isLoading, isError } = useCustomer(customerId);
  const updateCustomer = useUpdateCustomer();
  const [showModal, setShowModal] = useState(false);
  const deleteCustomer = useDeleteCustomer();
  const [showDeleteModal, setShowDeleteModal] = useState(false);

  if (isLoading) return <div className="container mt-4">Loading...</div>;

  if (isError || !data) {
    return (
      <div className="container mt-4">
        <div className="alert alert-danger">Error loading customer</div>
      </div>
    );
  }

  const handleSave = (updated: UpdateCustomerRequest) => {
    updateCustomer.mutate(
      { id: customerId, data: updated },
      {
        onSuccess: () => setShowModal(false),
      }
    );
  };

  const handleDelete = () => {
  deleteCustomer.mutate(customerId, {
    onSuccess: () => {
      setShowDeleteModal(false);
      navigate("/customers");
    },
  });
 };

  return (
    <div className="container mt-4">

      <button
        className="btn btn-outline-secondary mb-3"
        onClick={() => navigate("/customers")}
      >
        ← Back
      </button>

      <button
        className="btn btn-primary mb-3 ms-2"
            onClick={() => setShowModal(true)}
        >
        Edit Customer
      </button>

      <button
        className="btn btn-danger mb-3 ms-2"
        onClick={() => setShowDeleteModal(true)}
        >
        Delete Customer
     </button>

      <div className="card">
        <div className="card-header">
          <h4>
            {data.firstName} {data.lastName}
          </h4>
        </div>

        <div className="card-body">
          <p>Email: {data.email}</p>
          <p>City: {data.city}</p>
          <p>Country: {data.country}</p>
        </div>
      </div>

      {/* MODAL */}
      <EditCustomerModal
        show={showModal}
        onClose={() => setShowModal(false)}
        onSave={handleSave}
        initialData={{
          firstName: data.firstName,
          lastName: data.lastName,
          email: data.email,
          city: data.city,
          country: data.country,
        }}
      />

      <ConfirmModal
        show={showDeleteModal}
        title="Delete Customer"
        message="Are you sure you want to delete this customer? This action cannot be undone."
        onCancel={() => setShowDeleteModal(false)}
        onConfirm={handleDelete}
        />
    </div>
  );
}