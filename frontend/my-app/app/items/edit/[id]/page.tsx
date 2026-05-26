"use client";

import { useState, useEffect } from "react";
import { useRouter, useParams } from "next/navigation";
import { getItem, updateItem, ProductItem } from "../../../services/items";
import DashboardHeader from "../../../components/DashboardHeader";

export default function EditItemPage() {
  const { id } = useParams();
  const [formData, setFormData] = useState({
    display_code: "",
    name: "",
    description: "",
    category: "",
    status: "active",
  });
  const [loading, setLoading] = useState(true);
  const [submitLoading, setSubmitLoading] = useState(false);
  const [error, setError] = useState("");
  const router = useRouter();

  useEffect(() => {
    const fetchItem = async () => {
      try {
        const item = await getItem(Number(id));
        setFormData({
          display_code: item.display_code,
          name: item.name,
          description: item.description || "",
          category: item.category || "",
          status: item.status,
        });
      } catch (err: any) {
        setError("Failed to load item details.");
        console.error(err);
      } finally {
        setLoading(false);
      }
    };

    if (id) fetchItem();
  }, [id]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitLoading(true);
    setError("");

    try {
      await updateItem(Number(id), formData);
      router.push("/items");
    } catch (err: any) {
      setError(err.response?.data?.detail || "Failed to update item.");
      console.error(err);
    } finally {
      setSubmitLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-slate-50 p-6 flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-600"></div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-slate-50 p-6">
      <DashboardHeader />

      <div className="max-w-2xl mx-auto">
        <button
          onClick={() => router.back()}
          className="mb-6 text-slate-500 hover:text-slate-900 flex items-center gap-2 transition-colors"
        >
          ← Back to Items
        </button>

        <div className="bg-white rounded-2xl shadow-xl border border-slate-200 overflow-hidden">
          <div className="bg-blue-600 p-6">
            <h1 className="text-2xl font-bold text-white">Edit Product Item</h1>
            <p className="text-blue-100 text-sm mt-1">Update the details of the item below.</p>
          </div>

          <form onSubmit={handleSubmit} className="p-8 space-y-6">
            {error && (
              <div className="bg-red-50 border border-red-200 text-red-700 p-4 rounded-xl text-sm">
                {error}
              </div>
            )}

            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="space-y-2">
                <label className="text-sm font-semibold text-slate-700">Display Code</label>
                <input
                  type="text"
                  required
                  placeholder="e.g. PRD-001"
                  className="w-full px-4 py-3 rounded-xl border border-slate-200 focus:border-blue-500 focus:ring-4 focus:ring-blue-100 transition-all outline-none bg-slate-50"
                  value={formData.display_code}
                  onChange={(e) => setFormData({ ...formData, display_code: e.target.value })}
                />
              </div>

              <div className="space-y-2">
                <label className="text-sm font-semibold text-slate-700">Item Name</label>
                <input
                  type="text"
                  required
                  placeholder="e.g. Premium Widget"
                  className="w-full px-4 py-3 rounded-xl border border-slate-200 focus:border-blue-500 focus:ring-4 focus:ring-blue-100 transition-all outline-none"
                  value={formData.name}
                  onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                />
              </div>
            </div>

            <div className="space-y-2">
              <label className="text-sm font-semibold text-slate-700">Category</label>
              <input
                type="text"
                placeholder="e.g. Electronics, Furniture"
                className="w-full px-4 py-3 rounded-xl border border-slate-200 focus:border-blue-500 focus:ring-4 focus:ring-blue-100 transition-all outline-none"
                value={formData.category}
                onChange={(e) => setFormData({ ...formData, category: e.target.value })}
              />
            </div>

            <div className="space-y-2">
              <label className="text-sm font-semibold text-slate-700">Description</label>
              <textarea
                rows={3}
                placeholder="Brief description of the product..."
                className="w-full px-4 py-3 rounded-xl border border-slate-200 focus:border-blue-500 focus:ring-4 focus:ring-blue-100 transition-all outline-none resize-none"
                value={formData.description}
                onChange={(e) => setFormData({ ...formData, description: e.target.value })}
              />
            </div>

            <div className="space-y-2">
              <label className="text-sm font-semibold text-slate-700">Status</label>
              <select
                className="w-full px-4 py-3 rounded-xl border border-slate-200 focus:border-blue-500 focus:ring-4 focus:ring-blue-100 transition-all outline-none appearance-none bg-white"
                value={formData.status}
                onChange={(e) => setFormData({ ...formData, status: e.target.value })}
              >
                <option value="active">Active</option>
                <option value="inactive">Inactive</option>
              </select>
            </div>

            <div className="flex gap-4">
              <button
                type="button"
                onClick={() => router.push("/items")}
                className="flex-1 py-4 rounded-xl font-bold text-slate-500 border border-slate-200 hover:bg-slate-50 transition-all"
              >
                Cancel
              </button>
              <button
                type="submit"
                disabled={submitLoading}
                className={`flex-[2] py-4 rounded-xl font-bold text-white shadow-lg transition-all transform hover:-translate-y-1 ${
                  submitLoading ? "bg-slate-400" : "bg-blue-600 hover:bg-blue-700 shadow-blue-200"
                }`}
              >
                {submitLoading ? "Saving..." : "Save Changes"}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
}
