import { Outlet } from "react-router-dom";
import { Navbar } from "../ui/Navbar";
import { Footer } from "../ui/Footer";

export const AppLayout = () => {
  return (
    <div className="min-h-screen bg-gray-100">
      <Navbar />

      <main className="min-h-230 mx-auto max-w-6xl p-12">
        <Outlet />
      </main>
      <Footer/>
    </div>
  );
};