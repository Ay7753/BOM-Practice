import API from "@/lib/api";

export interface ProductItem {
  id: number;
  display_code: string;
  name: string;
  description?: string;
  category?: string;
  status: string;
}

// ✅ List all items
export const getItems = async () => {
  const res = await API.get<ProductItem[]>("/items/");
  return res.data;
};

// ✅ Get a specific item
export const getItem = async (id: number) => {
  const res = await API.get<ProductItem>(`/items/${id}`);
  return res.data;
};

// ✅ Create a new item
export const createItem = async (data: Omit<ProductItem, "id">) => {
  const res = await API.post<ProductItem>("/items/create", data);
  return res.data;
};

// ✅ Update an existing item
export const updateItem = async (id: number, data: Partial<Omit<ProductItem, "id">>) => {
  const res = await API.post<ProductItem>(`/items/update/${id}`, data);
  return res.data;
};
