import ShoppingCartItem from "./ShoppingCartItem";

export default function ShoppingCartList({ products, dispatch }) {
  return (
    <div className="flex flex-col gap-4 border mt-2 mx-4 fixed right-0 top-20 w-90 bg-gray-800 p-4">
      {products.map((product) => (
        <ShoppingCartItem key={product.id} {...product} dispatch={dispatch}/>
      ))}
    </div>
  );
}
