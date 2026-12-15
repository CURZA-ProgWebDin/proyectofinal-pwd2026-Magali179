
<template>
    <div class="libros-page">

        <div class="libros-contenido">

            <!-- Encabezado -->
            <div class="encabezado-libros">

                <h1>Libros</h1>

                <button
                    v-if="authStore.rol_user === 'admin'"
                    type="button"
                    class="btn-agregar"
                    @click="abrirFormulario"
                >
                    Agregar libro
                </button>

            </div>
            <!--buscar libro-->
            <div class="buscador-libros">
                <input
                    v-model="busqueda"
                    type="text"
                    placeholder="Buscar libro..."
                    class="input-busqueda"
                >

                <button class="btn-busqueda" @click="buscarLibro" title="Buscar">
                    <img src="@/assets/icons/buscar.svg" alt="Buscar">
                </button>
            </div>

            <!-- Mensaje de exito -->
            <div v-if="mensaje" class="mensaje-exito">
                {{ mensaje }}
            </div>

            <!-- Errores cuando el modal esta cerrado -->
            <div
                v-if="errores.length && !modalVisible"
                class="mensaje-error"
            >
                <p v-for="(error, index) in errores" :key="index">
                    {{ error }}
                </p>
            </div>

            <!-- Listado de libros -->
            <div class="lista-libros">

                <h2>Libros registrados</h2>

                <p v-if="productosStore.productos.length === 0">
                    No hay libros registrados.
                </p>

                <table v-else>

                    <thead>
                        <tr>
                            <th>Nombre</th>
                            <th>Autor</th>
                            <th>Descripción</th>
                            <th>Precio venta</th>
                            <th>Stock</th>
                            <th>Categoría</th>
                            <th>Proveedor</th>
                            <th v-if="authStore.rol_user === 'admin'">Acciones</th>
                        </tr>
                    </thead>

                    <tbody>

                        <tr
                            v-for="producto in librosFiltrados"
                            :key="producto.id"
                        >
                            <td>{{ producto.nombre }}</td>
                            <td>{{ producto.autor }}</td>
                            <td>{{ producto.descripcion }}</td>
                            <td>{{ producto.precio_venta }}</td>
                            <td>{{ producto.stock_actual }}</td>

                            <td>
                                {{ obtenerNombreCategoria(producto.categoria_id) }}
                            </td>

                            <td>
                                {{ obtenerNombreProveedor(producto.proveedor_id) }}
                            </td>

                            <td v-if="authStore.rol_user === 'admin'">

                                <button
                                    type="button"
                                    class="btn-editar"
                                    @click="editarProducto(producto.id)"
                                >
                                    Editar
                                </button>

                                <button
                                    type="button"
                                    class="btn-eliminar"
                                    @click="eliminarProducto(producto.id)"
                                >
                                    Eliminar
                                </button>

                            </td>
                        </tr>
                        <tr v-if="librosFiltrados.length === 0">
                            <td :colspan="authStore.rol_user === 'admin' ? 8 : 7">
                                No se encontraron libros.
                            </td>
                        </tr>

                    </tbody>

                </table>

            </div>

        </div>

        
<!-- Modal de creacion y edicion PROPS Y EMITS-->
<ModalFormulario
    v-if="modalVisible"
    :titulo="editando ? 'Editar libro' : 'Nuevo libro'"
    @cerrar="cancelarFormulario"
>
    <!-- Boton cerrar -->
    <button
        type="button"
        class="btn-cerrar"
        @click="cancelarFormulario"
        aria-label="Cerrar"
    >
        &times;
    </button>

    <p class="texto-obligatorios">* Campos obligatorios</p>

    <!-- Errores del formulario -->
    <div v-if="errores.length" class="mensaje-error">
        <p v-for="(error, index) in errores" :key="index">
            {{ error }}
        </p>
    </div>

    <form @submit.prevent="guardarProducto">

        <div class="campo">
            <label>Nombre *</label>
            <input type="text" v-model="formulario.nombre">
        </div>

        <div class="campo">
            <label>Autor *</label>
            <input type="text" v-model="formulario.autor">
        </div>

        <div class="campo">
            <label>Descripción</label>
            <textarea v-model="formulario.descripcion"></textarea>
        </div>

        <div class="campo">
            <label>Precio de costo *</label>
            <input
                type="number"
                step="0.01"
                v-model="formulario.precio_costo"
            >
        </div>

        <div class="campo">
            <label>Precio de venta *</label>
            <input
                type="number"
                step="0.01"
                v-model="formulario.precio_venta"
            >
        </div>

        <div class="campo">
            <label>Stock actual *</label>
            <input
                type="number"
                min="0"
                v-model="formulario.stock_actual"
            >
        </div>

        <div class="campo">
            <label>Stock mínimo *</label>
            <input
                type="number"
                min="0"
                v-model="formulario.stock_minimo"
            >
        </div>

        <div class="campo">
            <label>Categoría *</label>
            <select v-model="formulario.categoria_id">
                <option value="">Seleccionar categoría</option>
                <option
                    v-for="categoria in categoriasStore.categorias"
                    :key="categoria.id"
                    :value="categoria.id"
                >
                    {{ categoria.nombre }}
                </option>
            </select>
        </div>

        <div class="campo">
            <label>Proveedor</label>
            <select v-model="formulario.proveedor_id">
                <option value="">Sin proveedor</option>
                <option
                    v-for="proveedor in proveedoresStore.proveedores"
                    :key="proveedor.id"
                    :value="proveedor.id"
                >
                    {{ proveedor.nombre }}
                </option>
            </select>
        </div>

        <div class="botones-formulario">
            <button type="submit" class="btn-guardar">
                {{ editando ? 'Modificar' : 'Guardar' }}
            </button>

            <button
                type="button"
                class="btn-cancelar"
                @click="cancelarFormulario"
            >
                Cancelar
            </button>
        </div>

    </form>
</ModalFormulario>


    </div>
</template>

<script setup>

import { ref, onMounted, computed } from 'vue'
import ModalFormulario from '@/components/ModalFormulario.vue'
import { useProductosStore } from '@/stores/productos'
import { useCategoriasStore } from '@/stores/categorias'
import { useProveedoresStore } from '@/stores/proveedores'
import { useLoadingStore } from '@/stores/loading' /* permite q este archivo pueda utilizar el store */ 
import { useAuthStore } from '@/stores/auth'/*permite consultar info de autenticacion y rol*/
/* de carga loadingStore.js */

const productosStore = useProductosStore()
const categoriasStore = useCategoriasStore()
const proveedoresStore = useProveedoresStore()
const authStore = useAuthStore()
const loadingStore = useLoadingStore() /* constante q sera la referencia q utizamos para acceder */
/*  al store de carga */

/* Buscar libros */
const busqueda = ref('')

const buscarLibro = () => {
    busqueda.value = busqueda.value.trim()
}

const librosFiltrados = computed(() => {
    return productosStore.productos.filter(producto =>
        producto.nombre.toLowerCase().includes(busqueda.value.toLowerCase())
    )
})


const obtenerNombreCategoria = (categoriaId) => {
    const categoria = categoriasStore.categorias.find(
        categoria => categoria.id === categoriaId
    )

    return categoria ? categoria.nombre : ''
}

const obtenerNombreProveedor = (proveedorId) => {
    const proveedor = proveedoresStore.proveedores.find(
        proveedor => proveedor.id === proveedorId
    )

    return proveedor ? proveedor.nombre : ''
}

// Control del formulario y del modal
const modalVisible = ref(false)
const editando = ref(false)
const productoId = ref(null)

const errores = ref([])
const mensaje = ref('')

// Datos del formulario
const formulario = ref({
    nombre: '',
    autor: '',
    descripcion: '',
    precio_costo: '',
    precio_venta: '',
    stock_actual: 0,
    stock_minimo: 0,
    categoria_id: '',
    proveedor_id: ''
})

// Cargar productos, categorias y proveedores
const cargarDatos = async () => {

    loadingStore.mostrarLoading()

    try {
        await productosStore.getProductos()
        await categoriasStore.getCategorias()
        await proveedoresStore.getProveedores()

    } finally {
        loadingStore.ocultarLoading()
    }
}

// Limpiar formulario
const limpiarFormulario = () => {
    formulario.value = {
        nombre: '',
        autor: '',
        descripcion: '',
        precio_costo: '',
        precio_venta: '',
        stock_actual: 0,
        stock_minimo: 0,
        categoria_id: '',
        proveedor_id: ''
    }

    productoId.value = null
    editando.value = false
    errores.value = []
}

// Abrir modal para agregar un libro
const abrirFormulario = () => {
    limpiarFormulario()
    mensaje.value = ''
    modalVisible.value = true
}

// Cerrar modal y cancelar
const cancelarFormulario = () => {
    limpiarFormulario()
    modalVisible.value = false
}

// Guardar o modificar un libro
const guardarProducto = async () => {

    errores.value = []
    mensaje.value = ''

    // Validaciones de campos obligatorios
    if (!formulario.value.nombre) {
        errores.value.push('El nombre es requerido')
    }

    if (!formulario.value.autor) {
        errores.value.push('El autor es requerido')
    }

    if (
        formulario.value.precio_costo === '' ||
        formulario.value.precio_costo === null
    ) {
        errores.value.push('El precio de costo es requerido')
    }

    if (
        formulario.value.precio_venta === '' ||
        formulario.value.precio_venta === null
    ) {
        errores.value.push('El precio de venta es requerido')
    }

    if (
        formulario.value.stock_actual === '' ||
        formulario.value.stock_actual === null
    ) {
        errores.value.push('El stock actual es requerido')
    }

    if (
        formulario.value.stock_minimo === '' ||
        formulario.value.stock_minimo === null
    ) {
        errores.value.push('El stock mínimo es requerido')
    }

    if (!formulario.value.categoria_id) {
        errores.value.push('La categoría es requerida')
    }

    if (errores.value.length > 0) {
        return
    }

    // Preparar los datos para enviar al backend
    const datos = {
        nombre: formulario.value.nombre,
        autor: formulario.value.autor,
        descripcion: formulario.value.descripcion,
        precio_costo: formulario.value.precio_costo,
        precio_venta: formulario.value.precio_venta,
        stock_actual: formulario.value.stock_actual,
        stock_minimo: formulario.value.stock_minimo,
        categoria_id: formulario.value.categoria_id,
        proveedor_id: formulario.value.proveedor_id || null
    }
    loadingStore.mostrarLoading()

    try {

        if (editando.value) {

            const respuesta = await productosStore.actualizarProducto(
                productoId.value,
                datos
            )

            mensaje.value = respuesta.message

        } else {

            const respuesta = await productosStore.crearProducto(datos)

            mensaje.value = respuesta.message
        }

        // Actualizar el listado
        await productosStore.getProductos()

        // Limpiar y cerrar el modal
        limpiarFormulario()
        modalVisible.value = false

    } catch (error) {

        if (error.response?.data?.errores) {

            errores.value = error.response.data.errores

        } else if (error.response?.data?.message) {

            errores.value = [error.response.data.message]

        } else {

            errores.value = ['Ocurrió un error al guardar el libro']

        }
    } finally {

        loadingStore.ocultarLoading()

    }
}


// Obtener un libro y abrir el modal para editar
const editarProducto = async (id) => {

    errores.value = []
    mensaje.value = ''

    loadingStore.mostrarLoading()

    try {

        const producto = await productosStore.getProducto(id)

        formulario.value = {
            nombre: producto.nombre,
            autor: producto.autor,
            descripcion: producto.descripcion || '',
            precio_costo: producto.precio_costo,
            precio_venta: producto.precio_venta,
            stock_actual: producto.stock_actual,
            stock_minimo: producto.stock_minimo,
            categoria_id: producto.categoria_id,
            proveedor_id: producto.proveedor_id || ''
        }

        productoId.value = id
        editando.value = true
        modalVisible.value = true

    } catch (error) {

        errores.value = ['No se pudo cargar el libro']

    } finally {

        loadingStore.ocultarLoading()

    }
}
// Eliminar un libro
const eliminarProducto = async (id) => {

    errores.value = []
    mensaje.value = ''

    loadingStore.mostrarLoading()

    try {

        const respuesta = await productosStore.eliminarProducto(id)

        mensaje.value = respuesta.message

        await productosStore.getProductos()

    } catch (error) {

        if (error.response?.data?.message) {

            errores.value = [error.response.data.message]

        } else {

            errores.value = ['No se pudo eliminar el libro']

        }

    } finally {

        loadingStore.ocultarLoading()

    }
}
// Cargar datos al ingresar a la vista
onMounted(async () => {
    await cargarDatos()
})
</script>

<style scoped>

/* Buscador de libros */
.buscador-libros {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 20px;
}

.input-busqueda {
    padding: 8px 12px;
    border: 1px solid #8b5e3c;
    border-radius: 5px;
    outline: none;
    font-size: 14px;
}

.input-busqueda:focus {
    border-color: #6f452b;
    box-shadow: 0 0 4px rgba(139, 94, 60, 0.4);
}

.btn-busqueda {
    background-color: #8b5e3c;
    border: none;
    border-radius: 5px;
    padding: 8px;
    cursor: pointer;
}

.btn-busqueda img {
    width: 20px;
    height: 20px;
    display: block;
}

.btn-seleccionar,
.btn-seleccionar:visited,
.btn-seleccionar:hover,
.btn-seleccionar:active,
.btn-seleccionar:focus {
  background-color: #8B5E3C;
  color: white;
  text-decoration: none;
}

.libros-page {
    padding: 30px;
}

.encabezado-libros {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 25px;
}

.encabezado-libros h1 {
    margin: 0;
}

.btn-agregar {
    padding: 10px 18px;
    background-color: #8b5e3c;
    color: white;
    border: none;
    border-radius: 5px;
    cursor: pointer;
}

.btn-agregar:hover,
.btn-guardar:hover {
    background-color: #70482e;
}

/* Listado */
.lista-libros {
    margin-top: 15px;
}

.lista-libros h2 {
    margin-bottom: 15px;
}

table {
    border-collapse: collapse;
    width: 100%;
}

th,
td {
    padding: 10px;
    border: 2px solid #8b5e3c;
    text-align: left;
}

/* Botones de las acciones */
.btn-editar,
.btn-eliminar {
    padding: 7px 12px;
    margin: 3px;
    border: none;
    border-radius: 4px;
    color: white;
    cursor: pointer;
}

.btn-editar {
    background-color: #8b5e3c;
}

.btn-eliminar {
    background-color: #a94442;
}

/* Fondo del modal */
.modal-fondo {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-color: rgba(0, 0, 0, 0.55);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 1000;
    padding: 20px;
    box-sizing: border-box;
}

/* Ventana del modal */
.modal-contenido {
    position: relative;
    background-color: white;
    width: 100%;
    max-width: 600px;
    max-height: 90vh;
    overflow-y: auto;
    padding: 30px;
    border-radius: 10px;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.25);
}

.modal-contenido h2 {
    margin-top: 0;
    margin-bottom: 10px;
}

.btn-cerrar {
    position: absolute;
    top: 12px;
    right: 18px;
    border: none;
    background: none;
    font-size: 28px;
    cursor: pointer;
    color: #8b5e3c;
}

.texto-obligatorios {
    font-size: 14px;
    margin-bottom: 20px;
}

/* Campos del formulario */
.campo {
    display: flex;
    flex-direction: column;
    margin-bottom: 15px;
}

.campo label {
    margin-bottom: 5px;
    font-weight: bold;
}

.campo input,
.campo textarea,
.campo select {
    padding: 10px;
    border: 1px solid #8b5e3c;
    border-radius: 4px;
    font-family: inherit;
}

.campo textarea {
    min-height: 80px;
    resize: vertical;
}

/* Botones del formulario */
.botones-formulario {
    display: flex;
    gap: 10px;
    margin-top: 20px;
}

.btn-guardar,
.btn-cancelar {
    padding: 9px 18px;
    border: none;
    border-radius: 4px;
    cursor: pointer;
    color: white;
}

.btn-guardar {
    background-color: #8b5e3c;
}

.btn-cancelar {
    background-color: #777;
}

/* Mensajes */
.mensaje-error {
    color: red;
    margin-bottom: 15px;
}

.mensaje-exito {
    color: green;
    margin-bottom: 15px;
}

/* Adaptacion a pantallas pequeñas */
@media (max-width: 700px) {

    .libros-page {
        padding: 15px;
    }

    .encabezado-libros {
        align-items: flex-start;
        flex-direction: column;
        gap: 15px;
    }

    .modal-contenido {
        padding: 25px 20px;
    }

    .lista-libros {
        overflow-x: auto;
    }
}

</style>
