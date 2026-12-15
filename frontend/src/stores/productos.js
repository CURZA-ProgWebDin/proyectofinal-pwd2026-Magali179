import { ref } from 'vue' // Traemos ref de Vue, para uardqr productos en variable reactiva ref([])
import { defineStore } from 'pinia' //Trae defineStore(crrear store de pinia) desde  pinia
import ProductoService from '@/services/ProductoService'//Importa el ProductoService. ProductoService.js 
                                                        // se comunica con backend por medio de axios.
//@ representa carpeta src/== @/services/ProductoService== src/services/ProductoService.js

export const useProductosStore = defineStore('productos', () => { //Creamos el Store de productos
    
    const productos = ref([]) //El array se llenara con productos que devuelva backend Flask
                            

    const getProductos = async () => {//funcion getProductos, obtenemos todos los productos 
        const respuesta = await ProductoService.getAll() 
        productos.value = respuesta.data//Guardamos en el store los productos que llegan del backend
    }

    const getProducto = async (id) => {//Obtener producto especifico por su ID
        const respuesta = await ProductoService.getById(id)
        return respuesta.data
    }

    const crearProducto = async (datos) => { //Creando funcion Producto, la func recibe "datos"
                                            
        
        const respuesta = await ProductoService.create(datos)//await espera resp. de Flask antes de continuar
        return respuesta.data//Contiene lo que devolvio Flask
    }

    const actualizarProducto = async (id, datos) => {//Modificar producto que ya existe, recibe parametros ID y data
        const respuesta = await ProductoService.update(id, datos)
        return respuesta.data
    }

    const eliminarProducto = async (id) => {//Recibe ID del producto a elimninar
        const respuesta = await ProductoService.delete(id)
        return respuesta.data
    }

    return { //expone hacia afuera del Store todo lo que queremos que puedan utilizar nuestras 
            // vistas u otros componentes
        productos, //Expone funcion que obtiene productos
        getProductos, //Expone funcion que obtiene ztodos los productos
        getProducto,//Expone funcion que obtiene 1 producto x su ID
        crearProducto,//Expone funcion q permite crear 1 producto
        actualizarProducto,//Expone funcion que permite modificar un producto existente
        eliminarProducto//Expone funcion q permite eliminar 1 producto
    }
})