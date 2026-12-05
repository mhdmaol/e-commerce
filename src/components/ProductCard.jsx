import Button from "./Button";

export default function ProductCard({ product, dispatch }) {
  return (
    <div className="flex flex-col border p-4 w-60 justify-between">
      <img
        src={`public/${product.image}`}
        alt={product.name}
        className="w-full h-40 object-contain mb-2"
      />

      <h1 className="text-lg font-bold">{product.name}</h1>
      <p className="text-gray-600">{product.category}</p>
      <p className="text-xl font-bold">
        Rp {product.price.toLocaleString("id-ID")}
      </p>
      <p className="text-green-500 font-semibold">
        Stok: {product.stock ? product.stock : "Out of stock"}
      </p>

      <Button
        onClick={() => {
          if(!product.stock){
            return
          }
          dispatch({ type: "incQty", id: product.id })
        }}
        disabled={!product.stock}
        className={`mt-2 ${!product.stock ? "bg-gray-300 cursor-not-allowed" : "bg-green-400 hover:bg-green-500 cursor-pointer active:scale-[0.95]"}`}
      >
        Add to cart
      </Button>
    </div>
  );
}
