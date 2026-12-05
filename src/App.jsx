import { useReducer, useState } from "react";
import NavBar from "./components/NavBar";
import productsData from "./data/products";
import ProductList from "./components/ProductList";
import ShoppingCartList from "./components/ShoppingCartList";

function App() {
  const [products, dispatchProduct] = useReducer(productReducer, productsData);

  function productReducer(state, action) {
    switch (action.type) {
      case "incQty": {
        const result = state.map((product) => {
          if (product.id === action.id && product.quantity < product.stock) {
            return {
              ...product,
              quantity: product.quantity + 1,
            };
          }

          return product;
        });
        return result;
      }

      case "decQty": {
        const result = state.map((product) => {
          if (product.id === action.id && product.quantity > 0) {
            return {
              ...product,
              quantity: product.quantity - 1,
            };
          }

          return product;
        });
        return result;
      }
    }
  }

  const [searchTerm, setSearchTerm] = useState("");
  const [isCartOpen, setIsCartOpen] = useState(false);
  const cartProducts = products.filter((product) => product.quantity > 0);

  let filteredProducts = products.filter((product) =>
    product.name.toLowerCase().includes(searchTerm.toLowerCase()),
  );

  return (
    <>
      <NavBar
        value={searchTerm}
        onChange={(e) => setSearchTerm(e.target.value)}
        onClick={() => setIsCartOpen(!isCartOpen)}
      >
        {isCartOpen && (
          <ShoppingCartList
            products={cartProducts}
            dispatch={dispatchProduct}
          />
        )}
      </NavBar>
      <ProductList
        products={filteredProducts}
        dispatch={dispatchProduct}
      ></ProductList>
    </>
  );
}

export default App;
