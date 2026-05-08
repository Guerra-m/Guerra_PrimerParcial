import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import { CategoriesPage } from "../pages/categories/CategoriesPage";
import { IngredientsPage } from "../pages/ingredients/IngredientsPage";
import { ProductDetailPage } from "../pages/products/ProductDetailPage";
import { ProductsPage } from "../pages/products/ProductsPage";
import { AppLayout } from "../components/layout/AppLayout";



export const AppRouter = () => {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<AppLayout/>}>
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
