import API from "@/lib/api";

// ✅ Login
export const loginUser = async (data: {
  email: string;
  password: string;
}) => {
  const res = await API.post("/user/login", data);

  const token = res.data.access_token;

  // store token
  localStorage.setItem("token", token);

  return res;
};

// ✅ Get current user
export const getMe = () => API.get("/user/me");

// ✅ Logout
export const logoutUser = () => {
  localStorage.removeItem("token");
};

// ✅ Get users (manager)
export const getUsers = () => API.post("/user/read");

// ✅ Update user
export const updateUser = (id: number, data: any) =>
  API.post(`/user/update/${id}`, data);

// ✅ Change password
export const changePassword = (data: any) =>
  API.post("/user/change-password", data);

// ✅ Forgot password
export const forgotPassword = (data: any) =>
  API.post("/user/forgot-password", data);