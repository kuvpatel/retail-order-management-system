import { useMutation, useQueryClient } from "@tanstack/react-query";
import { useToast } from "../components/toast/ToastProvider";
import { deleteCustomer } from "../api/customerApi";

export function useDeleteCustomer() {
  const queryClient = useQueryClient();
  const { showToast } = useToast();

  return useMutation({
    mutationFn: (id: number) => deleteCustomer(id),

    onSuccess: () => {
       showToast("Customer deleted successfully.", "success");

      queryClient.invalidateQueries({
        queryKey: ["customers"],
      });
    },

    onError: (error: any) => {
     showToast(
        error.response?.data?.detail ?? "Unable to delete customer.",
        "error"
      );
    },
  });
}