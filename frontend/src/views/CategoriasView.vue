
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

            <button
                type="button"
                class="btn-nueva"
                @click="abrirModalNueva"
            >
                Nueva categoría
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
                        
                        v-for="categoria in categorias"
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
                                @click="editarCategoria(categoria)"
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
        <div
            
            v-if="modalVisible"
            class="modal-fondo"
            @click.self="cancelarFormulario"
        >
            <div class="modal-contenido">

                <button
                    type="button"
                    class="btn-cerrar"
                    @click="cancelarFormulario"
                    aria-label="Cerrar"
                >
                    &times;
                </button>
                <!--titulo dinamico, verdadero=editar cat, falso=nueva cat-->
                <h2>
                    {{ editando ? 'Editar categoría' : 'Nueva categoría' }}
                </h2>

                <p class="texto-obligatorios">* Campos obligatorios</p>

                <!-- Errores del formulario -->
                <div v-if="errores.length" class="mensaje-error">
                    <p v-for="(error, index) in errores" :key="index">
                        {{ error }}
                    </p>
                </div>
                <!--@submit=detecta envio formulario, prevent evita recarga pagina-->
                <form @submit.prevent="guardarCategoria">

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

            </div>
        </div>

    </div>
</template>

<script setup>
// ref=variables Reactivas,onMounted=ejecuta funcion cuando componente se monta en pantalla,
// userCategoriasStore= permite acceder al store de categorias
import { ref, onMounted } from 'vue'
import { useCategoriasStore } from '@/stores/categorias'
// instancia de store para usar sus funciones
const categoriasStore = useCategoriasStore()

const categorias = ref([]) //guarda categorias q se muestran en la tabla

const errores = ref([]) //guarda mensajes de error q se muestran x pantalla
const mensaje = ref('') //guarda msaje exito

const editando = ref(false) //indica si estamos editando
const categoriaEditandoId = ref(null) //editando x id

const modalVisible = ref(false) //controla si modal esta abierto ocerrado

const formulario = ref({//guarda datos del formulario
    nombre: '',
    descripcion: ''
})

// Cargar categorías, las obtenemos del store y las guardamos en la variable categorias
const cargarCategorias = async () => {
    errores.value = []

    try {
        await categoriasStore.getCategorias()
        categorias.value = categoriasStore.categorias //copiamos las categorias del store en la variable
    } catch (error) {
        errores.value = ['No se pudieron cargar las categorías']
    }
}

// prepara formulario para crear una categoría
const abrirModalNueva = () => {
    formulario.value = {
        nombre: '',
        descripcion: ''
    }

    editando.value = false //no estamos editando
    categoriaEditandoId.value = null //limpia el identificador de la categoria q se está edit.

    errores.value = []
    mensaje.value = ''

    modalVisible.value = true //abre el modal
}

// Crear o modificar una categoría
const guardarCategoria = async () => {
    errores.value = []
    mensaje.value = ''

    if (!formulario.value.nombre.trim()) {
        errores.value.push('El nombre es requerido')
    }

    if (errores.value.length > 0) {
        return
    }

    const datos = {
        nombre: formulario.value.nombre,
        descripcion: formulario.value.descripcion
    }

    try {
        let respuesta

        if (editando.value) { //si editando verdadero, llama a funcion actualizarCat. del store
            respuesta = await categoriasStore.actualizarCategoria(
                categoriaEditandoId.value,
                datos
            )
        } else { //si editando es falso, llama a funcion crearCat. del store
            respuesta = await categoriasStore.crearCategoria(datos)
        }

        mensaje.value = respuesta.message //guardar mensaje de exito desde el backend
        // limpiamos el formulario y cerramos el modal
        formulario.value = {
            nombre: '',
            descripcion: ''
        }

        editando.value = false
        categoriaEditandoId.value = null
        modalVisible.value = false

        await categoriasStore.getCategorias()
        categorias.value = categoriasStore.categorias

    } catch (error) {
        if (error.response?.data?.errores) {
            errores.value = error.response.data.errores
        } else if (error.response?.data?.message) {
            errores.value = [error.response.data.message]
        } else {
            errores.value = [
                editando.value
                    ? 'No se pudo modificar la categoría'
                    : 'No se pudo crear la categoría'
            ]
        }
    }
}

// Abrir modal para editar una categoría
const editarCategoria = (categoria) => {
    editando.value = true
    categoriaEditandoId.value = categoria.id
    //edicion de categoria, aparecen datos existentes de la categoria en el formulario
    formulario.value = {
        nombre: categoria.nombre,
        descripcion: categoria.descripcion || ''
    }

    errores.value = []
    mensaje.value = ''

    modalVisible.value = true
}

// Cerrar modal y limpiar el formulario
const cancelarFormulario = () => {
    formulario.value = {
        nombre: '',
        descripcion: ''
    }

    editando.value = false
    categoriaEditandoId.value = null

    errores.value = []
    modalVisible.value = false
}

// Eliminar categoría
const eliminarCategoria = async (id) => { //recibe id de cat. a eliminar
    errores.value = []
    mensaje.value = ''

    try { //si operacion exitosa, llama a funcion eliminarCat. del store y actualiza listado cat.
        const respuesta = await categoriasStore.eliminarCategoria(id)

        mensaje.value = respuesta.message

        await categoriasStore.getCategorias()
        categorias.value = categoriasStore.categorias

    } catch (error) {
        if (error.response?.data?.message) {
            errores.value = [error.response.data.message]
        } else {
            errores.value = ['No se pudo eliminar la categoría']
        }
    }
}

onMounted(() => { //vue monta la vista de cat. se ejcuta funcion cargarCAt. para mostrar listado de cat.
    cargarCategorias()
})
</script>

<style scoped>
.categorias-page {
    padding: 30px;
}

.categorias-page h1 {
    margin-bottom: 10px;
}

.categorias-page > p {
    margin-bottom: 25px;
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
