import type { IngredienteRead } from "../../types/IngredienteRead";

type Props = {
  ingredients: IngredienteRead[];
  onEdit: (ingredient: IngredienteRead) => void;
  onDelete: (id: number) => void;
};

export const IngredientsTable = ({
  ingredients,
  onEdit,
  onDelete,
}: Props) => {
  return (
    <div className="overflow-x-auto rounded-lg border">
      <table className="min-w-full text-sm">

        <thead className="bg-blue-400 text-left">
          <tr>
            <th className="p-3">Nombre</th>
            <th className="p-3">Descripción</th>
            <th className="p-3">Alérgeno</th>
            <th className="p-3">Acciones</th>
          </tr>
        </thead>

        <tbody>
          {ingredients.map((ingredient) => (
            <tr
              key={ingredient.id}
              className="border-t"
            >

              <td className="p-3 font-medium">
                {ingredient.nombre}
              </td>

              <td className="p-3">
                {ingredient.descripcion || "-"}
              </td>

              <td className="p-3">
                {ingredient.es_alergeno
                  ? "Sí"
                  : "No"}
              </td>

              <td className="p-3">
                <div className="flex gap-2">

                  <button
                    type="button"
                    onClick={() => onEdit(ingredient)}
                    className="rounded-md border px-2 py-1 hover:bg-gray-100"
                  >
                    Editar
                  </button>

                  <button
                    type="button"
                    onClick={() =>
                      onDelete(ingredient.id)
                    }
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
  );
};