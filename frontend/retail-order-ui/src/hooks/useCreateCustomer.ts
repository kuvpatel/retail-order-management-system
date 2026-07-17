import { useMutation, useQueryClient } from "@tanstack/react-query";
import { createCustomer } from "../api/customerApi";
import type { CustomerRequest } from "../api/customerApi";
import { useToast } from "../components/toast/ToastProvider";
import { useMutationWithLoading } from "./useMutationWithLoading";

export function useCreateCustomer() {
  const queryClient = useQueryClient();
  const { showToast } = useToast();
  const loading = useMutationWithLoading();

  return useMutation({
    mutationFn: (data: CustomerRequest) => createCustomer(data),

    onMutate: loading.onMutate,
    onSettled: loading.onSettled,

    onSuccess: () => {
      queryClient.invalidateQueries({
        queryKey: ["customers"],
      });

      showToast("Customer created successfully", "success");
    },

    onError: (error: any) => {
      showToast(error.message, "error");
    },
  });
}