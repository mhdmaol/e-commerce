import { twMerge } from "tailwind-merge";

export default function Button({ children, onClick, props, className }) {
  return (
    <button
      className={twMerge(
        "border rounded text-lg font-medium hover:shadow hover:bg-gray-100 transition duration-300 py-0.5",
        className,
      )}
      onClick={onClick}
      {...props}
    >
      {children}
    </button>
  );
}
