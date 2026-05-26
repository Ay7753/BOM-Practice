"use client";

import { useState, useRef, useEffect } from "react";
import { useRouter } from "next/navigation";

export default function DashboardHeader() {
  const router = useRouter();
  const [open, setOpen] = useState(false);
  const dropdownRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    function handleClickOutside(event: MouseEvent) {
      if (
        dropdownRef.current &&
        !dropdownRef.current.contains(event.target as Node)
      ) {
        setOpen(false);
      }
    }

    document.addEventListener("mousedown", handleClickOutside);
    return () =>
      document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  return (
    <header className="mb-6 flex justify-between items-center p-4 bg-slate-900 text-white rounded-xl shadow">
      
      {/* Title */}
      <h2 className="text-lg font-semibold text-white">Dashboard</h2>

      {/* Profile */}
      <div className="relative" ref={dropdownRef}>
        <button
          onClick={() => setOpen(!open)}
          className="flex items-center gap-2 border border-slate-700 px-3 py-2 rounded-full bg-slate-800 hover:bg-slate-700 transition"
        >
          <span className="h-7 w-7 bg-blue-500 text-white flex items-center justify-center rounded-full text-xs font-semibold">
            B
          </span>
          <span className="text-sm">BOM User</span>
        </button>

        {open && (
          <div className="absolute right-0 mt-2 w-44 bg-white border border-slate-200 rounded-xl shadow-lg z-50">
            
            {/* Add User */}
            <button
              onClick={() => {
                router.push("/users/add");
                setOpen(false);
              }}
              className="w-full text-left px-4 py-2 text-sm text-slate-700 hover:bg-blue-50 rounded-t-xl"
            >
              ➕ Add User
            </button>

            {/* Edit User */}
            <button
              onClick={() => {
                router.push("/users/edit");
                setOpen(false);
              }}
              className="w-full text-left px-4 py-2 text-sm text-slate-700 hover:bg-gray-100"
            >
              ✏️ Edit User
            </button>

            {/* Items */}
            <button
              onClick={() => {
                router.push("/items");
                setOpen(false);
              }}
              className="w-full text-left px-4 py-2 text-sm text-slate-700 hover:bg-gray-100"
            >
              📦 Product Items
            </button>

            {/* Categories */}
            <button
              onClick={() => {
                router.push("/category");
                setOpen(false);
              }}
              className="w-full text-left px-4 py-2 text-sm text-slate-700 hover:bg-blue-50 rounded-b-xl"
            >
              🏷️ Product Categories
            </button>




          </div>
        )}
      </div>
    </header>
  );
}