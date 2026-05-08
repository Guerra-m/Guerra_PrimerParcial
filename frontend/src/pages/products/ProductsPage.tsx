import { ProductFormModal } from "../../components/modals/ProductFormModal";

import { ProductsTable } from "../../components/products/ProductsTable";

import { useCategories } from "../../hooks/useCategories";
import { useIngredients } from "../../hooks/useIngredients";
import { useProducts } from "../../hooks/useProducts";

import { useProductForm } from "../../hooks/useProductForm";

import { getApiErrorMessage } from "../../lib/apiError";

export const ProductsPage = () => {
  const {
    data = [],
    isLoading,
    isError,
    error,
  } = useProducts();

  const { data: categories = [] } =
    useCategories();

  const { data: ingredients = [] } =
    useIngredients();

  const {
    open,
    setOpen,

    editing,

    form,
    setForm,

    formError,

    startCreate,
    startEdit,

    onSubmit,
    onDelete,

    toggleId,

    isSubmitting,
  } = useProductForm();

  return (
    <section className="space-y-4">

      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold">
          Productos
        </h1>

        <button
          type="button"
          onClick={startCreate}
          className="rounded-md bg-blue-600 px-4 py-2 text-white hover:bg-blue-700"
        >
          Nuevo producto
        </button>
      </div>

      {formError && (
        <p className="rounded-md border border-red-200 bg-red-50 p-2 text-sm text-red-700">
          {formError}
        </p>
      )}

      {isLoading && (
        <p>Cargando productos...</p>
      )}

      {isError && (
        <p className="text-red-700">
          Error: {getApiErrorMessage(error)}
        </p>
      )}

      {!isLoading && !isError && (
        <ProductsTable
          products={data}
          onEdit={startEdit}
          onDelete={(id) => void onDelete(id)}
        />
      )}

      <ProductFormModal
        open={open}
        editing={editing}
        form={form}
        categories={categories}
        ingredients={ingredients}
        formError={formError}
        isSubmitting={isSubmitting}
        toggleId={toggleId}
        onClose={() => setOpen(false)}
        onChange={setForm}
        onSubmit={onSubmit}
      />

    </section>
  );
};