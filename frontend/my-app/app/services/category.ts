import API from "@/lib/api";

export interface ProductCategory {
  id: number;
  name: string;
  description?: string;
}

// ✅ List all categories
export const getCategories = async () => {
  const res = await API.get<ProductCategory[]>("/category/");
  return res.data;
};

// ✅ Get categories by item
export const getCategoriesByItem = async (itemId: number) => {
  const res = await API.get<ProductCategory[]>(`/category/item/${itemId}`);
  return res.data;
};

// ✅ Create a new category
export const createCategory = async (data: Omit<ProductCategory, "id">) => {
  const res = await API.post<ProductCategory>("/category/create", data);
  return res.data;
};

// ✅ Update category
export const updateCategory = async (id: number, data: Partial<Omit<ProductCategory, "id">>) => {
  const res = await API.post<ProductCategory>(`/category/update/${id}`, data);
  return res.data;
};

// ✅ Delete category
export const deleteCategory = async (id: number) => {
  const res = await API.post(`/category/delete/${id}`);
  return res.data;
};
