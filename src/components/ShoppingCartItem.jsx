import Button from "./Button";
import { Minus, Plus } from "lucide-react";

export default function ShoppingCartItem({
  id,
  name,
  price,
  stock,
  quantity,
  image,
  dispatch,
}) {
  const availableStock = stock - quantity;

  return (
    <div className="flex flex-col w-full bg-gray-100 text-gray-800 rounded py-2">
      <div className="flex items-center justify-start">
        <img
          src={`public/${image}`}
          alt={name}
          className="w-20 h-20 object-contain m-2"
        />
        <div className="flex flex-col justify-center ml-2">
          <h1 className="text-lg font-bold">{name}</h1>
          <p className="text-xl font-bold">{`Rp ${price.toLocaleString("id-ID")}`}</p>
        </div>
      </div>

      <div className="flex items-center justify-around mt-2">
        <p className="text-sm text-gray-500 ml-2">Stock: {stock}</p>

        {/* Tombol Minus */}
        <div className="flex items-center gap-2">
          <Button
            onClick={() => quantity > 0 && dispatch({ type: "decQty", id: id })}
            className={`${quantity <= 0 ? "bg-gray-300 cursor-not-allowed" : "bg-red-400 hover:bg-red-500 cursor-pointer active:scale-[0.95]"}`}
            disabled={quantity <= 0}
          >
            <Minus></Minus>
          </Button>

          <div className="font-bold">{quantity}</div>

          {/* Tombol Plus */}
          <Button
            onClick={() =>
              availableStock > 0 && dispatch({ type: "incQty", id: id })
            }
            disabled={stock <= 0}
            className={`${availableStock <= 0 ? "bg-gray-300 cursor-not-allowed" : "bg-green-400 hover:bg-green-500 cursor-pointer active:scale-[0.95]"}`}
          >
            <Plus></Plus>
          </Button>
        </div>
      </div>
    </div>
  );
}
