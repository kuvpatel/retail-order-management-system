type Props = {
  show: boolean;
  customerName: string;
  deleting: boolean;
  onCancel: () => void;
  onConfirm: () => void;
};

export default function DeleteCustomerModal({
  show,
  customerName,
  deleting,
  onCancel,
  onConfirm,
}: Props) {
  if (!show) return null;

  return (
    <>
      <div className="modal fade show d-block">
        <div className="modal-dialog">
          <div className="modal-content">

            <div className="modal-header">
              <h5 className="modal-title">
                Delete Customer
              </h5>
            </div>

            <div className="modal-body">
              <p>
                Are you sure you want to delete
              </p>

              <strong>{customerName}</strong>

              <p className="mt-3 text-danger">
                This action cannot be undone.
              </p>
            </div>

            <div className="modal-footer">

              <button
                className="btn btn-secondary"
                onClick={onCancel}
                disabled={deleting}
              >
                Cancel
              </button>

              <button
                className="btn btn-danger"
                onClick={onConfirm}
                disabled={deleting}
              >
                {deleting ? "Deleting..." : "Delete"}
              </button>

            </div>

          </div>
        </div>
      </div>

      <div className="modal-backdrop fade show"></div>
    </>
  );
}