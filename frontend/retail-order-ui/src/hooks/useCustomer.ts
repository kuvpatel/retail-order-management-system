import { useQuery, keepPreviousData } from "@tanstack/react-query";
import { getCustomers } from "../api/customerApi";
import { getCustomerById } from "../api/customerApi";

export function useCustomers(
  page: number,
  pageSize: number,
  search: string,
  sortBy: string,
  direction: string
) {
  
  return useQuery({
    queryKey: ["customers", page, pageSize, search, sortBy, direction], 

    queryFn: () =>
      getCustomers({
        page,
        pageSize,
        search,
        sortBy,
        direction
      }),

    placeholderData: keepPreviousData,
  });
}

export function useCustomer(id: number) {
  return useQuery({
    queryKey: ["customer", id],
    queryFn: () => getCustomerById(id),
    enabled: !!id,
  });
}