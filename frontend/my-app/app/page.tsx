"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";
import DashboardHeader from "./components/DashboardHeader";

export default function Home() {
  const router = useRouter();

  useEffect(() => {
    const token = localStorage.getItem("token");

    // 🔐 Protect route
    if (!token) {
      router.push("/login");
    }
  }, []);

  return (
    <div className="p-6">
      <DashboardHeader />
      <h1 className="text-2xl font-bold">Dashboard</h1>
    </div>
  );
}
   