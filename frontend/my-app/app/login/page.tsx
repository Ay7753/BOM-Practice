import LoginForm from "./LoginForm";

export default function LoginPage() {
  return (
    <div className="relative min-h-screen overflow-hidden bg-gradient-to-br from-purple-100 via-indigo-100 to-sky-100 p-4">
      <div className="pointer-events-none absolute -left-20 -top-20 h-72 w-72 rounded-full bg-purple-300/40 blur-3xl" />
      <div className="pointer-events-none absolute right-8 top-28 h-80 w-80 rounded-full bg-cyan-300/30 blur-3xl" />
      <div className="pointer-events-none absolute left-1/2 top-1/2 h-96 w-96 -translate-x-1/2 -translate-y-1/2 rounded-full bg-fuchsia-200/30 blur-3xl" />
      <div className="relative flex min-h-screen items-center justify-center">
        <LoginForm />
      </div>
    </div>
  );
}
