import ShoppingCartItem from "./ShoppingCartItem";

export default function ShoppingCartList({ products, dispatch }) {
  return (
    <div className="flex flex-col gap-4 border right-4 w-[calc(100%_-_2rem)] h-[calc(100dvh_-_6rem)] mt-2 mx-4 fixed top-20 max-w-90 max-h-130 overflow-y-auto bg-gray-800 p-4">
      {products.map((product) => (
        <ShoppingCartItem key={product.id} {...product} dispatch={dispatch}/>
      ))}
    </div>
  );
}
