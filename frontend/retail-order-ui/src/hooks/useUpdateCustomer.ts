import { useMutation, useQueryClient } from "@tanstack/react-query";
import { updateCustomer } from "../api/customerApi";
import type { UpdateCustomerRequest } from "../api/customerApi";
import { useToast } from "../components/toast/ToastProvider";
import { useMutationWithLoading } from "./useMutationWithLoading";

export function useUpdateCustomer() {
  const queryClient = useQueryClient();
  const { showToast } = useToast();
  const loading = useMutationWithLoading();

  return useMutation({
    mutationFn: ({
      id,
      data,
    }: {
      id: number;
      data: UpdateCustomerRequest;
    }) => updateCustomer(id, data),

    onMutate: loading.onMutate,
    onSettled: loading.onSettled,

    onSuccess: (_, variables) => {
      queryClient.invalidateQueries({
        queryKey: ["customer", variables.id],
      });

      queryClient.invalidateQueries({
        queryKey: ["customers"],
      });

      showToast("Customer updated successfully", "success");
    },

    onError: (error: any) => {
      showToast(error.message, "error");
    },
  });
}