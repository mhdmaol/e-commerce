import Button from "./Button";
import Input from "./Input";
import { ShoppingCart } from "lucide-react";

export default function NavBar({ value, onChange, onClick, children }) {
  return (
    <nav className={"flex bg-gray-800 text-white p-4 gap-4 sticky top-0 z-10"}>
      <div className="flex flex-1 gap-4 max-w-200 mx-auto">
        <Input
          placeholder="Search products..."
          className="flex-10"
          value={value}
          onChange={onChange}
        ></Input>
        <Button aria-label="Shopping Cart" className="flex-1 hover:bg-gray-900" onClick={onClick}>
          <ShoppingCart aria-hidden="true" className="mx-auto size-5"></ShoppingCart>
        </Button>

        {children}
      </div>
    </nav>
  );
}
