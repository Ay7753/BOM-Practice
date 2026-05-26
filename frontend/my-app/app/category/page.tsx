"use client";

import { useEffect, useState } from "react";
import { getCategories, createCategory, updateCategory, deleteCategory, ProductCategory } from "../services/category";
import DashboardHeader from "../components/DashboardHeader";

export default function CategoryPage() {
  const [categories, setCategories] = useState<ProductCategory[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [showModal, setShowModal] = useState(false);
  const [isEditing, setIsEditing] = useState(false);
  const [currentCat, setCurrentCat] = useState<Partial<ProductCategory>>({ name: "", description: "" });

  const fetchCategories = async () => {
    try {
      const data = await getCategories();
      setCategories(data);
    } catch (err: any) {
      setError("Failed to load categories.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchCategories();
  }, []);

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      if (isEditing && currentCat.id) {
        await updateCategory(currentCat.id, { name: currentCat.name, description: currentCat.description });
      } else {
        await createCategory({ name: currentCat.name!, description: currentCat.description! });
      }
      setShowModal(false);
      setCurrentCat({ name: "", description: "" });
      fetchCategories();
    } catch (err: any) {
      alert(err.response?.data?.detail || "Action failed");
    }
  };

  const handleDelete = async (id: number) => {
    if (confirm("Are you sure you want to delete this category?")) {
      try {
        await deleteCategory(id);
        fetchCategories();
      } catch (err: any) {
        alert(err.response?.data?.detail || "Delete failed");
      }
    }
  };

  return (
    <div className="min-h-screen bg-slate-50 p-6">
      <DashboardHeader />

      <div className="max-w-5xl mx-auto">
        <div className="flex justify-between items-center mb-8">
          <div>
            <h1 className="text-3xl font-bold text-slate-900">Product Categories</h1>
            <p className="text-slate-500 mt-1">Organize your products by category</p>
          </div>
          <button
            onClick={() => {
              setIsEditing(false);
              setCurrentCat({ name: "", description: "" });
              setShowModal(true);
            }}
            className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl font-semibold shadow-lg transition-transform hover:-translate-y-1"
          >
            ➕ Add Category
          </button>
        </div>

        {loading ? (
          <div className="flex justify-center py-20">
            <div className="animate-spin rounded-full h-10 w-10 border-t-2 border-b-2 border-blue-600"></div>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {categories.map((cat) => (
              <div key={cat.id} className="bg-white p-6 rounded-2xl shadow-md border border-slate-200 flex flex-col justify-between hover:shadow-lg transition-all">
                <div>
                  <h3 className="text-xl font-bold text-slate-900">{cat.name}</h3>
                  <p className="text-slate-500 text-sm mt-2 line-clamp-3">{cat.description || "No description provided."}</p>
                </div>
                <div className="mt-6 flex gap-3 border-t pt-4 border-slate-100">
                  <button
                    onClick={() => {
                      setIsEditing(true);
                      setCurrentCat(cat);
                      setShowModal(true);
                    }}
                    className="flex-1 py-2 text-sm font-semibold text-blue-600 hover:bg-blue-50 rounded-lg transition"
                  >
                    ✏️ Edit
                  </button>
                  <button
                    onClick={() => handleDelete(cat.id)}
                    className="flex-1 py-2 text-sm font-semibold text-red-600 hover:bg-red-50 rounded-lg transition"
                  >
                    🗑️ Delete
                  </button>
                </div>
              </div>
            ))}
            {categories.length === 0 && (
              <div className="col-span-full py-20 text-center text-slate-400">
                No categories found.
              </div>
            )}
          </div>
        )}
      </div>

      {showModal && (
        <div className="fixed inset-0 bg-slate-900/40 backdrop-blur-sm flex items-center justify-center p-4 z-[100]">
          <div className="bg-white w-full max-w-md rounded-3xl shadow-2xl overflow-hidden animate-in fade-in zoom-in duration-200">
            <div className="bg-slate-900 p-6 text-white text-center">
              <h2 className="text-2xl font-bold">{isEditing ? "Edit Category" : "Add Category"}</h2>
            </div>
            <form onSubmit={handleSave} className="p-8 space-y-6">
              <div className="space-y-2">
                <label className="text-sm font-semibold text-slate-700">Category Name</label>
                <input
                  type="text"
                  required
                  className="w-full px-4 py-3 rounded-xl border border-slate-200 outline-none focus:border-blue-500 focus:ring-4 focus:ring-blue-100 transition-all font-medium"
                  value={currentCat.name}
                  onChange={(e) => setCurrentCat({ ...currentCat, name: e.target.value })}
                />
              </div>
              <div className="space-y-2">
                <label className="text-sm font-semibold text-slate-700">Description</label>
                <textarea
                  rows={3}
                  className="w-full px-4 py-3 rounded-xl border border-slate-200 outline-none focus:border-blue-500 focus:ring-4 focus:ring-blue-100 transition-all resize-none"
                  value={currentCat.description}
                  onChange={(e) => setCurrentCat({ ...currentCat, description: e.target.value })}
                />
              </div>
              <div className="flex gap-4 pt-4">
                <button
                  type="button"
                  onClick={() => setShowModal(false)}
                  className="flex-1 py-3 font-bold text-slate-500 hover:bg-slate-50 rounded-xl transition"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="flex-1 py-3 font-bold text-white bg-blue-600 hover:bg-blue-700 rounded-xl shadow-lg shadow-blue-200 transition transform hover:-translate-y-1"
                >
                  {isEditing ? "Update" : "Create"}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
