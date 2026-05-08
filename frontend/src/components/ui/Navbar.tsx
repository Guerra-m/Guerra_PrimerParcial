import { NavLink } from "react-router-dom";

const linkBase = "rounded-md px-3 py-2 text-sm";

export const Navbar = () => {
  return (
    <header className="border-b bg-blue-200">
      <nav className="mx-auto flex max-w-6xl gap-2 p-4">
        <NavLink
          to="/productos"
          className={({ isActive }) =>
            `${linkBase} ${isActive
              ? "bg-blue-600 text-white"
              : "hover:bg-gray-100"
            }`
          }
        >
          Productos
        </NavLink>

        <NavLink
          to="/categorias"
          className={({ isActive }) =>
            `${linkBase} ${isActive
              ? "bg-blue-600 text-white"
              : "hover:bg-gray-100"
            }`
          }
        >
          Categorías
        </NavLink>

        <NavLink
          to="/ingredientes"
          className={({ isActive }) =>
            `${linkBase} ${isActive
              ? "bg-blue-600 text-white"
              : "hover:bg-gray-100"
            }`
          }
        >
          Ingredientes
        </NavLink>
      </nav>
    </header>
  );
};