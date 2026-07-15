import { useState, useEffect } from "react";
import type { UpdateCustomerRequest } from "../../api/customerApi";

type Props = {
  show: boolean;
  onClose: () => void;
  onSave: (data: UpdateCustomerRequest) => void;
  initialData: UpdateCustomerRequest;
};

export default function EditCustomerModal({
  show,
  onClose,
  onSave,
  initialData,
}: Props) {
  const [form, setForm] = useState(initialData);

  useEffect(() => {
    setForm(initialData);
  }, [initialData]);

  if (!show) return null;

  const handleChange = (
    e: React.ChangeEvent<HTMLInputElement>
  ) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  return (
    <div className="modal d-block" tabIndex={-1}>
      <div className="modal-dialog">
        <div className="modal-content">

          <div className="modal-header">
            <h5 className="modal-title">Edit Customer</h5>
            <button className="btn-close" onClick={onClose} />
          </div>

          <div className="modal-body">

            <input
              className="form-control mb-2"
              name="firstName"
              placeholder="First Name"
              value={form.firstName}
              onChange={handleChange}
            />

            <input
              className="form-control mb-2"
              name="lastName"
              placeholder="Last Name"
              value={form.lastName}
              onChange={handleChange}
            />

            <input
              className="form-control mb-2"
              name="email"
              placeholder="Email"
              value={form.email}
              onChange={handleChange}
            />

            <input
              className="form-control mb-2"
              name="city"
              placeholder="City"
              value={form.city}
              onChange={handleChange}
            />

            <input
              className="form-control mb-2"
              name="country"
              placeholder="Country"
              value={form.country}
              onChange={handleChange}
            />
          </div>

          <div className="modal-footer">
            <button
              className="btn btn-secondary"
              onClick={onClose}
            >
              Cancel
            </button>

            <button
              className="btn btn-primary"
              onClick={() => onSave(form)}
            >
              Save
            </button>
          </div>

        </div>
      </div>
    </div>
  );
}