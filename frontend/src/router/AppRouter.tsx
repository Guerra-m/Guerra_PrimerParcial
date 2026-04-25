import { BrowserRouter, NavLink, Navigate, Outlet, Route, Routes } from "react-router-dom";
import { CategoriesPage } from "../pages/categories/CategoriesPage";
import { IngredientsPage } from "../pages/ingredients/IngredientsPage";
import { ProductDetailPage } from "../pages/products/ProductDetailPage";
import { ProductsPage } from "../pages/products/ProductsPage";

const linkBase = "rounded-md px-3 py-2 text-sm";

const AppLayout = () => {
  return (
    <div className="min-h-screen bg-gray-100">
      <header className="border-b bg-blue-200">
        <nav className="mx-auto flex max-w-6xl gap-2 p-4 bg-blue-200">
          <NavLink
            to="/productos"
            className={({ isActive }) =>
              `${linkBase} ${isActive ? "bg-blue-600 text-white" : "hover:bg-gray-100"}`
            }
          >
            Productos
          </NavLink>
          <NavLink
            to="/categorias"
            className={({ isActive }) =>
              `${linkBase} ${isActive ? "bg-blue-600 text-white" : "hover:bg-gray-100"}`
            }
          >
            Categorías
          </NavLink>
          <NavLink
            to="/ingredientes"
            className={({ isActive }) =>
              `${linkBase} ${isActive ? "bg-blue-600 text-white" : "hover:bg-gray-100"}`
            }
          >
            Ingredientes
          </NavLink>
        </nav>
      </header>

      <main className="mx-auto max-w-6xl p-12">
        <Outlet />
      </main>
    </div>
  );
};

export const AppRouter = () => {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<AppLayout />}>
          <Route path="/" element={<Navigate to="/productos" replace />} />
          <Route path="/productos" element={<ProductsPage />} />
          <Route path="/productos/:id" element={<ProductDetailPage />} />
          <Route path="/categorias" element={<CategoriesPage />} />
          <Route path="/ingredientes" element={<IngredientsPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
};
