
<template>
    <div class="categorias-page">

        <h1>Categorías</h1>

        <p>Gestión de categorías de Librería Suipacha</p>

        <!-- Mensajes -->
        <div v-if="mensaje" class="mensaje-exito"> <!--muestra elemento si se da 1 condicion -->
            {{ mensaje }}
        </div>

        <div v-if="errores.length && !modalVisible" class="mensaje-error">
            <p v-for="(error, index) in errores" :key="index">
                {{ error }}
            </p>
        </div>

        <!-- Botón para abrir el formulario de creación -->
        <div class="encabezado-listado">
            <h2>Categorías registradas</h2>

            <button @click="nuevaCategoria" type="button"
    class="btn-nueva">
                    Nueva categoría
            </button>
        </div>
        <!-- Buscador de categorías -->
        <div class="buscador-categorias">
            <input
                type="text"
                v-model="busqueda"
                @input="buscarCategoria"
                placeholder="Buscar categoría..."
                class="input-busqueda"
            />
            <button type="button" class="btn-busqueda" @click="buscarCategoria">
                <img src="@/assets/icons/buscar.svg" alt="Buscar">
            </button>
            </div>

        <!-- Listado de categorías -->
        <div class="lista-categorias">

            <p v-if="categorias.length === 0"> <!--si no hay categorías registradas-->
                No hay categorías registradas.
            </p>

            <table v-else> <!--si hay categorías registradas, las muestra-->

                <thead>
                    <tr>
                        <th>Nombre</th>
                        <th>Descripción</th>
                        <th>Acciones</th>
                    </tr>
                </thead>

                <tbody>
                    <!--v-for recorre la lista y muestra-->
                    <tr
                        
                        v-for="categoria in categoriasFiltradas"
                        :key="categoria.id"
                    >
                    
                        <td>{{ categoria.nombre }}</td>

                        <td>
                            {{ categoria.descripcion || 'Sin descripción' }}
                        </td>

                        <td>
                            <!-- boton editar y eliminar-->
                            <button
                                type="button"
                                class="btn-editar"
                                @click="editarCategoria(categoria.id)"
                            >
                                Editar
                            </button>

                            <button
                                type="button"
                                class="btn-eliminar"
                                @click="eliminarCategoria(categoria.id)"
                            >
                                Eliminar
                            </button>
                        </td>
                    </tr>
                </tbody>

            </table>

        </div>

        <!-- Modal de creación y edición, muestra el modal cuando es verdadero -->
<ModalFormulario
    v-if="modalVisible"
    :titulo="editando ? 'Editar categoría' : 'Nueva categoría'"
    @cerrar="cancelarFormulario"
>
    <!-- Botón cerrar -->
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

    
<form @submit.prevent="editando ? guardarEdicionCategoria() : guardarNuevaCategoria()">

    <div class="campo">
        <label>Nombre *</label>
        <input
            type="text"
            v-model="formulario.nombre"
        >
    </div>

    <div class="campo">
        <label>Descripción</label>
        <textarea
            v-model="formulario.descripcion"
        ></textarea>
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
import { useCategoriasStore } from '@/stores/categorias'
import { useLoadingStore } from '@/stores/loading'

// Instancias de los stores
const categoriasStore = useCategoriasStore()
const loadingStore = useLoadingStore()

// Variables reactivas
const categorias = ref([])
const errores = ref([])
const mensaje = ref('')



// Control del formulario y del modal
const modalVisible = ref(false)
const editando = ref(false)
const categoriaEditandoId = ref(null)

// Datos del formulario
const formulario = ref({
    nombre: '',
    descripcion: ''
})

/* Buscar categorías */
const busqueda = ref('')

const buscarCategoria = () => {
    busqueda.value = busqueda.value.trim()
}

const categoriasFiltradas = computed(() => {
    return categoriasStore.categorias.filter(categoria =>
        categoria.nombre.toLowerCase().includes(busqueda.value.toLowerCase())
    )
})

// Cargar categorías
const cargarCategorias = async () => {
    errores.value = []

    loadingStore.mostrarLoading()

    try {
        await categoriasStore.getCategorias()
        categorias.value = categoriasStore.categorias

    } catch (error) {
        errores.value = ['No se pudieron cargar las categorías']

    } finally {
        loadingStore.ocultarLoading()
    }
}

// Limpiar formulario
const limpiarFormulario = () => {
    formulario.value = {
        nombre: '',
        descripcion: ''
    }

    categoriaEditandoId.value = null
    editando.value = false
    errores.value = []
}

// Abrir formulario para una nueva categoría
const nuevaCategoria = () => {
    limpiarFormulario()
    mensaje.value = ''
    modalVisible.value = true
}

// Cerrar formulario y cancelar
const cancelarFormulario = () => {
    limpiarFormulario()
    modalVisible.value = false
}

// Validar datos del formulario
const validarFormulario = () => {
    errores.value = []

    if (!formulario.value.nombre.trim()) {
        errores.value.push('El nombre es requerido')
    }

    return errores.value.length === 0
}

// Preparar datos para enviar al backend
const obtenerDatosFormulario = () => {
    return {
        nombre: formulario.value.nombre,
        descripcion: formulario.value.descripcion
    }
}

// Guardar una categoría nueva
const guardarNuevaCategoria = async () => {
    mensaje.value = ''

    if (!validarFormulario()) {
        return
    }

    const datos = obtenerDatosFormulario()

    loadingStore.mostrarLoading()

    try {
        const respuesta = await categoriasStore.crearCategoria(datos)

        mensaje.value = respuesta.message

        await cargarListadoActualizado()

        limpiarFormulario()
        modalVisible.value = false

    } catch (error) {
        manejarError(error, 'No se pudo crear la categoría')

    } finally {
        loadingStore.ocultarLoading()
    }
}

// Guardar cambios de una categoría existente
const guardarEdicionCategoria = async () => {
     console.log('Se ejecutó guardarEdicionCategoria')
    mensaje.value = ''

    if (!validarFormulario()) {
        return
    }

    const datos = obtenerDatosFormulario()

    loadingStore.mostrarLoading()

    try {
        const respuesta = await categoriasStore.actualizarCategoria(
            categoriaEditandoId.value,
            datos
        )

        mensaje.value = respuesta.message

        await cargarListadoActualizado()

        limpiarFormulario()
        modalVisible.value = false

    } catch (error) {
        manejarError(error, 'No se pudo modificar la categoría')

    } finally {
        loadingStore.ocultarLoading()
    }
}

// Actualizar listado de categorías
const cargarListadoActualizado = async () => {
    await categoriasStore.getCategorias()
    categorias.value = categoriasStore.categorias
}

// Manejar errores del backend
const manejarError = (error, mensajePorDefecto) => {
    if (error.response?.data?.errores) {
        errores.value = error.response.data.errores

    } else if (error.response?.data?.message) {
        errores.value = [error.response.data.message]

    } else {
        errores.value = [mensajePorDefecto]
    }
}

// Obtener una categoría y abrir el modal para editar
const editarCategoria = async (id) => {

    errores.value = []
    mensaje.value = ''

    loadingStore.mostrarLoading()

    try {

        const categoria = await categoriasStore.getCategoria(id)

        formulario.value = {
            nombre: categoria.nombre,
            descripcion: categoria.descripcion || ''
        }

        categoriaEditandoId.value = id
        editando.value = true
        modalVisible.value = true

    } catch (error) {

        errores.value = ['No se pudo cargar la categoría']

    } finally {

        loadingStore.ocultarLoading()

    }
}

// Eliminar categoría
const eliminarCategoria = async (id) => {
    errores.value = []
    mensaje.value = ''

    loadingStore.mostrarLoading()

    try {
        const respuesta = await categoriasStore.eliminarCategoria(id)

        mensaje.value = respuesta.message

        await cargarListadoActualizado()

    } catch (error) {
        manejarError(error, 'No se pudo eliminar la categoría')

    } finally {
        loadingStore.ocultarLoading()
    }
}

// Cargar categorías al ingresar a la vista
onMounted(async () => {
    await cargarCategorias()
})
</script>

<style scoped>

/* Buscador de categorías */
.buscador-categorias {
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

/* Encabezado del listado */
.encabezado-listado {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
}

.encabezado-listado h2 {
    margin: 0;
}

.btn-nueva {
    padding: 10px 18px;
    background-color: #8b5e3c;
    color: white;
    border: none;
    border-radius: 5px;
    cursor: pointer;
}

.btn-nueva:hover,
.btn-guardar:hover {
    background-color: #70482e;
}

/* Listado */
.lista-categorias {
    margin-top: 15px;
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

.btn-editar,
.btn-eliminar {
    padding: 7px 12px;
    margin-right: 5px;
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

/* Fondo oscuro del modal */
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
    z-index: 1000; /* modal por encima de pantallla */
    padding: 20px;
    box-sizing: border-box;
}

/* Ventana del modal */
.modal-contenido {
    position: relative;
    background-color: white;
    width: 100%;
    max-width: 500px;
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
.campo textarea {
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

/* Adaptación a pantallas pequeñas */
@media (max-width: 600px) {
    .categorias-page {
        padding: 15px;
    }

    .encabezado-listado {
        align-items: flex-start;
        gap: 15px;
        flex-direction: column;
    }

    .modal-contenido {
        padding: 25px 20px;
    }

    .lista-categorias {
        overflow-x: auto;
    }
}
</style>
