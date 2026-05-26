"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import API from "@/lib/api";
import ReCAPTCHA from "react-google-recaptcha";

export default function LoginPage() {
  const router = useRouter();

  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [captcha, setCaptcha] = useState<string | null>(null);

  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: any) => {
    e.preventDefault();
    setError("");

    if (!email || !password) {
      setError("Email & password required");
      return;
    }

    // ✅ CAPTCHA validation
    if (!captcha) {
      setError("Please verify captcha");
      return;
    }

    try {
      setLoading(true);

      const res = await API.post("/user/login", {
        email,
        password,
        captcha, // send to backend
      });

      // ✅ Save token
      localStorage.setItem("token", res.data.access_token);

      // ✅ Redirect
      router.push("/");
    } catch (err: any) {
      setError(err.response?.data?.detail || "Login failed ❌");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex justify-center items-center h-screen bg-gray-900">
      <form
        onSubmit={handleSubmit}
        className="p-6 bg-black shadow rounded w-80"
      >
        <h2 className="text-xl font-bold mb-4 text-white">Login</h2>

        {error && <p className="text-red-500 text-sm mb-2">{error}</p>}

        {/* Email */}
        <input
          className="border p-2 w-full mb-3"
          placeholder="Email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />

        {/* Password */}
        <input
          type="password"
          className="border p-2 w-full mb-3"
          placeholder="Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />

        {/* CAPTCHA */}
        <div className="mb-3">
          <ReCAPTCHA
            sitekey="6LeM064sAAAAAEHPV7WMZPtptJ8PukUEkkDOffQr"
            onChange={(value) => setCaptcha(value)}
          />
        </div>

        {/* Login Button */}
        <button
          className="bg-blue-600 text-white w-full py-2 rounded"
          disabled={loading}
        >
          {loading ? "Loading..." : "Login"}
        </button>

        {/* Links */}
        <div className="flex justify-between mt-4 text-sm">
          <button
            type="button"
            onClick={() => router.push("/forgot-password")}
            className="text-blue-400 hover:underline"
          >
            Forgot Password?
          </button>

          <button
            type="button"
            onClick={() => router.push("/register")}
            className="text-green-400 hover:underline"
          >
            Create Account
          </button>
        </div>
      </form>
    </div>
  );
}