import { twMerge } from "tailwind-merge";
export default function Input({props, className, placeholder, onChange, value}){
    return(
        <input className={twMerge("bg-gray-200 text-black py-2 px-4 rounded", className)} {...props} placeholder={placeholder} value={value} onChange={onChange}/>
    )

}