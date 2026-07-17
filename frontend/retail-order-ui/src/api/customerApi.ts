import { axiosClient } from "./axiosClient";

export const getCustomerById = async (id: number): Promise<Customer> => {
  const response = await axiosClient.get(`/customers/${id}`);
  return response.data;
};

export interface Customer {
  id: number;
  firstName: string;
  lastName: string;
  email: string;
  city: string;
  country: string;
  dateCreated: string;
}

export interface CustomerRequest {
  firstName: string;
  lastName: string;
  email: string;
  city: string;
  country: string;
}

export interface Paging {
  page: number;
  pageSize: number;
  totalCount: number;
  totalPages: number;
}

export interface PagedResponse<T> {
  items: T[];
  paging: Paging;
}

export interface GetCustomersParams {
  page: number;
  pageSize: number;
  search?: string;
  location?: string;
  sortBy?: string;
  direction?: string;
}

export const getCustomers = async (
  params: GetCustomersParams
): Promise<PagedResponse<Customer>> => {
  const response = await axiosClient.get("/customers", {
    params,
  });

  return response.data;
};

export const createCustomer = async (
  payload: CustomerRequest
): Promise<Customer> => {
  const response = await axiosClient.post("/customers", payload);
  return response.data;
};

export const updateCustomer = async (
  id: number,
  payload: CustomerRequest
): Promise<Customer> => {
  const response = await axiosClient.put(`/customers/${id}`, payload);
  return response.data;
};

export const deleteCustomer = async (id: number) => {
  const response = await axiosClient.delete(`/customers/${id}`);
  return response.data;
};