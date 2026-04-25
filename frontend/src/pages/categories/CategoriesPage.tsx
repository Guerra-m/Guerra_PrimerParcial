import { useState } from "react";
import { Modal } from "../../components/ui/Modal";
import {
  useCategories,
  useCreateCategory,
  useDeleteCategory,
  useUpdateCategory,
} from "../../hooks/useCategories";
import { getApiErrorMessage } from "../../lib/apiError";
import type { CategoriaRead } from "../../types/CategoriaRead";

type CategoryFormState = {
  nombre: string;
  descripcion: string;
  imagen_url: string;
  parent_id: string;
};

const emptyForm: CategoryFormState = {
  nombre: "",
  descripcion: "",
  imagen_url: "",
  parent_id: "",
};

const toForm = (category: CategoriaRead): CategoryFormState => ({
  nombre: category.nombre,
  descripcion: category.descripcion ?? "",
  imagen_url: category.imagen_url ?? "",
  parent_id: category.parent_id ? String(category.parent_id) : "",
});

export const CategoriesPage = () => {
  const { data = [], isLoading, isError, error } = useCategories();
  const createCategory = useCreateCategory();
  const updateCategory = useUpdateCategory();
  const deleteCategory = useDeleteCategory();

  const [open, setOpen] = useState(false);
  const [editing, setEditing] = useState<CategoriaRead | null>(null);
  const [form, setForm] = useState<CategoryFormState>(emptyForm);
  const [formError, setFormError] = useState("");

  const startCreate = () => {
    setEditing(null);
    setForm(emptyForm);
    setFormError("");
    setOpen(true);
  };

  const startEdit = (category: CategoriaRead) => {
    setEditing(category);
    setForm(toForm(category));
    setFormError("");
    setOpen(true);
  };

  const onSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();

    if (!form.nombre.trim()) {
      setFormError("El nombre es obligatorio.");
      return;
    }

    const parsedParentId = Number(form.parent_id);

    const payload = {
      nombre: form.nombre.trim(),
      descripcion: form.descripcion.trim() || undefined,
      imagen_url: form.imagen_url.trim() || undefined,
      parent_id:
        form.parent_id.trim() === ""
          ? undefined
          : Number.isNaN(parsedParentId)
          ? undefined
          : parsedParentId,
    };

    try {
      if (editing) {
        await updateCategory.mutateAsync({ id: editing.id, payload });
      } else {
        await createCategory.mutateAsync(payload);
      }

      setOpen(false);
      setEditing(null);
      setForm(emptyForm);
      setFormError("");
    } catch (submitError) {
      setFormError(getApiErrorMessage(submitError));
    }
  };

  const onDelete = async (id: number) => {
    try {
      await deleteCategory.mutateAsync(id);
    } catch (deleteError) {
      setFormError(getApiErrorMessage(deleteError));
    }
  };

  return (
    <section className="space-y-4">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold">Categorías</h1>
        <button
          type="button"
          onClick={startCreate}
          className="rounded-md bg-blue-600 px-4 py-2 text-white hover:bg-blue-700"
        >
          Nueva categoría
        </button>
      </div>

      {formError && (
        <p className="rounded-md border border-red-200 bg-red-50 p-2 text-sm text-red-700">
          {formError}
        </p>
      )}

      {isLoading && <p>Cargando categorías...</p>}
      {isError && <p className="text-red-700">{getApiErrorMessage(error)}</p>}

      {!isLoading && !isError && (
        <div className="overflow-x-auto rounded-lg border">
          <table className="min-w-full text-sm">
            <thead className="bg-blue-400  text-left">
              <tr>
                <th className="p-3">Nombre</th>
                <th className="p-3">Descripción</th>
                <th className="p-3"></th>
                <th className="p-3">Acciones</th>
              </tr>
            </thead>
            <tbody>
              {data.map((category) => (
                <tr key={category.id} className="border-t">
                  <td className="p-3 font-medium">{category.nombre}</td>
                  <td className="p-3">{category.descripcion || "-"}</td>
                  <td className="p-3">{category.parent_id ?? "-"}</td>
                  <td className="p-3">
                    <div className="flex gap-2">
                      <button
                        type="button"
                        onClick={() => startEdit(category)}
                        className="rounded-md border px-2 py-1 hover:bg-gray-100"
                      >
                        Editar
                      </button>
                      <button
                        type="button"
                        onClick={() => void onDelete(category.id)}
                        className="rounded-md border border-red-300 px-2 py-1 text-red-700 hover:bg-red-50"
                      >
                        Eliminar
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      <Modal
        open={open}
        onClose={() => setOpen(false)}
        title={editing ? "Editar categoría" : "Nueva categoría"}
      >
        <form className="grid gap-3" onSubmit={(event) => void onSubmit(event)}>
          <input
            value={form.nombre}
            onChange={(event) =>
              setForm((prev) => ({ ...prev, nombre: event.target.value }))
            }
            className="rounded-md border p-2"
            placeholder="Nombre"
          />

          <textarea
            value={form.descripcion}
            onChange={(event) =>
              setForm((prev) => ({ ...prev, descripcion: event.target.value }))
            }
            className="rounded-md border p-2"
            placeholder="Descripción"
          />

          <input
            value={form.imagen_url}
            onChange={(event) =>
              setForm((prev) => ({ ...prev, imagen_url: event.target.value }))
            }
            className="rounded-md border p-2"
            placeholder="URL imagen"
          />

          {!editing && (
            <input
              value={form.parent_id}
              onChange={(event) =>
                setForm((prev) => ({ ...prev, parent_id: event.target.value }))
              }
              className="rounded-md border p-2"
              placeholder="Parent ID (opcional)"
              type="number"
              min={1}
            />
          )}

          {formError && <p className="text-sm text-red-700">{formError}</p>}

          <button
            type="submit"
            className="rounded-md bg-blue-600 px-4 py-2 text-white hover:bg-blue-700"
            disabled={createCategory.isPending || updateCategory.isPending}
          >
            {editing ? "Guardar cambios" : "Crear categoría"}
          </button>
        </form>
      </Modal>
    </section>
  );
};
