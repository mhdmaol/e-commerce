import ProductCard from "./ProductCard"

export default function ProductList({ products, dispatch }){
    return(
        <div className="flex flex-wrap gap-3 m-6 border py-4 justify-center">
            {products.map(product => (
                <ProductCard key={product.id} product={product} dispatch={dispatch}></ProductCard>
            ))}
        </div>
    )
}