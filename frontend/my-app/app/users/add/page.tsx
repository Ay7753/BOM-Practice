"use client";

import { useState } from "react";
import API from "@/lib/api";

export default function AddUserPage() {
  const [name, setName] = useState("");
  const [employeeId, setEmployeeId] = useState("");
  const [email, setEmail] = useState("");
  const [role, setRole] = useState("");

  const handleSubmit = async () => {
    try {
      const data = {
        name,
        employee_id: employeeId,
        email,
        role,
      };

      await API.post("/user/register", data);

      alert("User added successfully ✅");

      setName("");
      setEmployeeId("");
      setEmail("");
      setRole("");
    } catch (error: any) {
      console.error(error);
      alert(error.response?.data?.detail || "Error ❌");
    }
  };

  return (
    <div className="p-6 max-w-md">
      <h1 className="text-2xl font-bold mb-4">Add User</h1>

      <input
        className="border p-2 rounded w-full mb-3"
        placeholder="Name"
        value={name}
        onChange={(e) => setName(e.target.value)}
      />

      <input
        className="border p-2 rounded w-full mb-3"
        placeholder="Employee ID"
        value={employeeId}
        onChange={(e) => setEmployeeId(e.target.value)}
      />

      <input
        className="border p-2 rounded w-full mb-3"
        placeholder="Email"
        value={email}
        onChange={(e) => setEmail(e.target.value)}
      />

      <input
        className="border p-2 rounded w-full mb-3"
        placeholder="Role"
        value={role}
        onChange={(e) => setRole(e.target.value)}
      />

      <button
        onClick={handleSubmit}
        className="bg-blue-600 text-white px-4 py-2 rounded w-full hover:bg-blue-700"
      >
        Submit
      </button>
    </div>
  );
}