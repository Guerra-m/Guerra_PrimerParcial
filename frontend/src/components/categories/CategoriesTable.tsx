import type { CategoriaRead } from "../../types/CategoriaRead";

type Props = {
  categories: CategoriaRead[];
  onEdit: (category: CategoriaRead) => void;
  onDelete: (id: number) => void;
};

export const CategoriesTable = ({
  categories,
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
            <th className="p-3">Parent ID</th>
            <th className="p-3">Acciones</th>
          </tr>
        </thead>

        <tbody>
          {categories.map((category) => (
            <tr key={category.id} className="border-t">
              <td className="p-3 font-medium">
                {category.nombre}
              </td>

              <td className="p-3">
                {category.descripcion || "-"}
              </td>

              <td className="p-3">
                {category.parent_id ?? "-"}
              </td>

              <td className="p-3">
                <div className="flex gap-2">
                  <button
                    type="button"
                    onClick={() => onEdit(category)}
                    className="rounded-md border px-2 py-1 hover:bg-gray-100"
                  >
                    Editar
                  </button>

                  <button
                    type="button"
                    onClick={() => onDelete(category.id)}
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