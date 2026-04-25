import { useState } from "react";
import { Modal } from "../../components/ui/Modal";
import {
  useCreateIngredient,
  useDeleteIngredient,
  useIngredients,
  useUpdateIngredient,
} from "../../hooks/useIngredients";
import { getApiErrorMessage } from "../../lib/apiError";
import type { IngredienteRead } from "../../types/IngredienteRead";

type IngredientFormState = {
  nombre: string;
  descripcion: string;
  es_alergeno: boolean;
};

const emptyForm: IngredientFormState = {
  nombre: "",
  descripcion: "",
  es_alergeno: false,
};

const toForm = (ingredient: IngredienteRead): IngredientFormState => ({
  nombre: ingredient.nombre,
  descripcion: ingredient.descripcion ?? "",
  es_alergeno: ingredient.es_alergeno,
});

export const IngredientsPage = () => {
  const { data = [], isLoading, isError, error } = useIngredients();
  const createIngredient = useCreateIngredient();
  const updateIngredient = useUpdateIngredient();
  const deleteIngredient = useDeleteIngredient();

  const [open, setOpen] = useState(false);
  const [editing, setEditing] = useState<IngredienteRead | null>(null);
  const [form, setForm] = useState<IngredientFormState>(emptyForm);
  const [formError, setFormError] = useState("");

  const startCreate = () => {
    setEditing(null);
    setForm(emptyForm);
    setFormError("");
    setOpen(true);
  };

  const startEdit = (ingredient: IngredienteRead) => {
    setEditing(ingredient);
    setForm(toForm(ingredient));
    setFormError("");
    setOpen(true);
  };

  const onSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();

    if (!form.nombre.trim()) {
      setFormError("El nombre es obligatorio.");
      return;
    }

    const payload = {
      nombre: form.nombre.trim(),
      descripcion: form.descripcion.trim() || undefined,
      es_alergeno: form.es_alergeno,
    };

    try {
      if (editing) {
        await updateIngredient.mutateAsync({ id: editing.id, payload });
      } else {
        await createIngredient.mutateAsync(payload);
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
      await deleteIngredient.mutateAsync(id);
    } catch (deleteError) {
      setFormError(getApiErrorMessage(deleteError));
    }
  };

  return (
    <section className="space-y-4">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold">Ingredientes</h1>
        <button
          type="button"
          onClick={startCreate}
          className="rounded-md bg-blue-600 px-4 py-2 text-white hover:bg-blue-700"
        >
          Nuevo ingrediente
        </button>
      </div>

      {formError && (
        <p className="rounded-md border border-red-200 bg-red-50 p-2 text-sm text-red-700">
          {formError}
        </p>
      )}

      {isLoading && <p>Cargando ingredientes...</p>}
      {isError && <p className="text-red-700">{getApiErrorMessage(error)}</p>}

      {!isLoading && !isError && (
        <div className="overflow-x-auto rounded-lg border">
          <table className="min-w-full text-sm">
            <thead className="bg-blue-400 0 text-left">
              <tr>
                <th className="p-3">Nombre</th>
                <th className="p-3">Descripción</th>
                <th className="p-3">Alérgeno</th>
                <th className="p-3">Acciones</th>
              </tr>
            </thead>
            <tbody>
              {data.map((ingredient) => (
                <tr key={ingredient.id} className="border-t">
                  <td className="p-3 font-medium">{ingredient.nombre}</td>
                  <td className="p-3">{ingredient.descripcion || "-"}</td>
                  <td className="p-3">{ingredient.es_alergeno ? "Sí" : "No"}</td>
                  <td className="p-3">
                    <div className="flex gap-2">
                      <button
                        type="button"
                        onClick={() => startEdit(ingredient)}
                        className="rounded-md border px-2 py-1 hover:bg-gray-100"
                      >
                        Editar
                      </button>
                      <button
                        type="button"
                        onClick={() => void onDelete(ingredient.id)}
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
        title={editing ? "Editar ingrediente" : "Nuevo ingrediente"}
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

          <label className="flex items-center gap-2 text-sm">
            <input
              type="checkbox"
              checked={form.es_alergeno}
              onChange={(event) =>
                setForm((prev) => ({ ...prev, es_alergeno: event.target.checked }))
              }
            />
            Es alérgeno
          </label>

          {formError && <p className="text-sm text-red-700">{formError}</p>}

          <button
            type="submit"
            className="rounded-md bg-blue-600 px-4 py-2 text-white hover:bg-blue-700"
            disabled={createIngredient.isPending || updateIngredient.isPending}
          >
            {editing ? "Guardar cambios" : "Crear ingrediente"}
          </button>
        </form>
      </Modal>
    </section>
  );
};
