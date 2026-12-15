

<template>
    <div class="proveedores-page">

        <div class="encabezado-proveedores">
            <div>
                <h1>Proveedores</h1>
                <p>Gestión de proveedores de Librería Suipacha</p>
            </div>

            <button
                type="button"
                class="btn-nuevo"
                @click="abrirFormulario"
            >
                Nuevo proveedor
            </button>
        </div>
        <!-- Buscador de proveedores -->
        <div class="buscador-proveedores">
            <input
                type="text"
                v-model="busqueda"
                @input="buscarProveedor"
                placeholder="Buscar proveedor..."
                class="input-busqueda"
            />

            <button type="button" class="btn-busqueda" @click="buscarProveedor">
                <img src="@/assets/icons/buscar.svg" alt="Buscar">
            </button>
        </div>

        <div v-if="mensaje" class="mensaje-exito">
            {{ mensaje }}
        </div>

        <div
            v-if="errores.length && !modalVisible"
            class="mensaje-error"
        >
            <p v-for="error in errores" :key="error">
                {{ error }}
            </p>
        </div>

        <div class="proveedores-lista">

            <h2>Proveedores registrados</h2>

            <p v-if="proveedores.length === 0">
                No hay proveedores registrados.
            </p>

            <table v-else>
                <thead>
                    <tr>
                        <th>Nombre</th>
                        <th>Contacto</th>
                        <th>Teléfono</th>
                        <th>Email</th>
                        <th>Acciones</th>
                    </tr>
                </thead>

                <tbody>
                    <tr
                        v-for="proveedor in proveedoresFiltrados"
                        :key="proveedor.id"
                    >
                        <td>{{ proveedor.nombre }}</td>
                        <td>{{ proveedor.contacto }}</td>
                        <td>{{ proveedor.telefono }}</td>
                        <td>{{ proveedor.email }}</td>

                        <td>
                            <button
                                type="button"
                                class="btn-editar"
                                @click="editarProveedor(proveedor.id)"
                            >
                                Editar
                            </button>

                            <button
                                type="button"
                                class="btn-eliminar"
                                @click="eliminarProveedor(proveedor.id)"
                            >
                                Eliminar
                            </button>
                        </td>
                    </tr>
                </tbody>
            </table>

        </div>

        <!-- Modal de alta y edición -->
        <ModalFormulario
            v-if="modalVisible"
            :titulo="editando ? 'Editar proveedor' : 'Nuevo proveedor'"
            @cerrar="cancelarFormulario"
        >

            <button
                type="button"
                class="btn-cerrar"
                @click="cancelarFormulario"
                aria-label="Cerrar"
            >
                &times;
            </button>

            <p class="obligatorios">* Campos obligatorios</p>

            <div v-if="errores.length" class="mensaje-error">
                <p v-for="(error, index) in errores" :key="index">
                    {{ error }}
                </p>
            </div>

            <form @submit.prevent="guardarProveedor">

                <div class="campo">
                    <label>Nombre *</label>
                    <input
                        type="text"
                        v-model="formulario.nombre"
                    >
                </div>

                <div class="campo">
                    <label>Contacto</label>
                    <input
                        type="text"
                        v-model="formulario.contacto"
                    >
                </div>

                <div class="campo">
                    <label>Teléfono</label>
                    <input
                        type="text"
                        v-model="formulario.telefono"
                    >
                </div>

                <div class="campo">
                    <label>Email</label>
                    <input
                        type="email"
                        v-model="formulario.email"
                    >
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
import { useProveedoresStore } from '@/stores/proveedores'
import { useLoadingStore } from '@/stores/loading'

const proveedoresStore = useProveedoresStore()

const loadingStore = useLoadingStore()

const proveedores = ref([])

const errores = ref([])
const mensaje = ref('')

const editando = ref(false)
const proveedorEditandoId = ref(null)
const modalVisible = ref(false)

const formulario = ref({
    nombre: '',
    contacto: '',
    telefono: '',
    email: ''
})

/* Buscar proveedores */
const busqueda = ref('')

const buscarProveedor = () => {
    busqueda.value = busqueda.value.trim()
}

const proveedoresFiltrados = computed(() => {
    return proveedoresStore.proveedores.filter(proveedor =>
        proveedor.nombre.toLowerCase().includes(busqueda.value.toLowerCase())
    )
})

const cargarProveedores = async () => {
    errores.value = []

    loadingStore.mostrarLoading()

    try {
        await proveedoresStore.getProveedores()
        proveedores.value = proveedoresStore.proveedores

    } catch (error) {
        errores.value = ['No se pudieron cargar los proveedores']

    } finally {
        loadingStore.ocultarLoading()
    }
}

const guardarProveedor = async () => {
    errores.value = []
    mensaje.value = ''

    if (!formulario.value.nombre) {
        errores.value.push('El nombre es requerido')
    }

    if (errores.value.length > 0) {
        return
    }

    const datos = {
        nombre: formulario.value.nombre,
        contacto: formulario.value.contacto,
        telefono: formulario.value.telefono,
        email: formulario.value.email
    }

    try {
        let respuesta

        if (editando.value) {
            respuesta = await proveedoresStore.actualizarProveedor(
                proveedorEditandoId.value,
                datos
            )
        } else {
            respuesta = await proveedoresStore.crearProveedor(datos)
        }

        mensaje.value = respuesta.message

        limpiarFormulario()
        modalVisible.value = false

        await cargarProveedores()

    } catch (error) {
        if (error.response?.data?.errores) {
            errores.value = error.response.data.errores
        } else if (error.response?.data?.message) {
            errores.value = [error.response.data.message]
        } else {
            errores.value = [
                editando.value
                    ? 'No se pudo modificar el proveedor'
                    : 'No se pudo crear el proveedor'
            ]
        }
    }
}

const abrirFormulario = () => {
    limpiarFormulario()
    errores.value = []
    mensaje.value = ''
    modalVisible.value = true
}

// Editar proveedor existente
const editarProveedor = async (id) => {
    errores.value = []
    mensaje.value = ''

    loadingStore.mostrarLoading()

    try {
        const proveedor = await proveedoresStore.getProveedor(id)

        

        formulario.value = {
            nombre: proveedor.nombre,
            contacto: proveedor.contacto || '',
            telefono: proveedor.telefono || '',
            email: proveedor.email || ''
        }

        proveedorEditandoId.value = id
        editando.value = true
        modalVisible.value = true

    } catch (error) {
        errores.value = ['No se pudo cargar el proveedor']
        

    } finally {
        loadingStore.ocultarLoading()
    }
}

const cancelarFormulario = () => {
    limpiarFormulario()
    errores.value = []
    modalVisible.value = false
}

const eliminarProveedor = async (id) => {
    errores.value = []
    mensaje.value = ''

    try {
        const respuesta = await proveedoresStore.eliminarProveedor(id)

        mensaje.value = respuesta.message

        await cargarProveedores()

    } catch (error) {
        if (error.response?.data?.message) {
            errores.value = [error.response.data.message]
        } else {
            errores.value = ['No se pudo eliminar el proveedor']
        }
    }
}

const limpiarFormulario = () => {
    formulario.value = {
        nombre: '',
        contacto: '',
        telefono: '',
        email: ''
    }

    editando.value = false
    proveedorEditandoId.value = null
}

onMounted(() => {
    cargarProveedores()
})
</script>

<style scoped>

/* Buscador de proveedores */
.buscador-proveedores {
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
.proveedores-page {
    padding: 30px;
}

.encabezado-proveedores {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 15px;
    margin-bottom: 25px;
}

.encabezado-proveedores h1 {
    margin-bottom: 10px;
}

.encabezado-proveedores p {
    margin: 0;
}

button {
    cursor: pointer;
}

.btn-nuevo,
.btn-guardar {
    padding: 10px 18px;
    border: none;
    border-radius: 5px;
    background-color: #8b5e3c;
    color: white;
}

.btn-nuevo:hover,
.btn-guardar:hover {
    background-color: #70472e;
}

.proveedores-lista {
    margin-top: 25px;
}

.proveedores-lista h2 {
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

th {
    font-weight: bold;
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

.mensaje-error {
    color: red;
    margin-top: 10px;
}

.mensaje-exito {
    color: green;
    margin-top: 10px;
}

/* Fondo de la ventana modal */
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
}

/* Contenido de la ventana modal */
.modal-contenido {
    position: relative;
    background-color: white;
    padding: 30px;
    border-radius: 10px;
    width: 100%;
    max-width: 550px;
    max-height: 90vh;
    overflow-y: auto;
}

.modal-contenido h2 {
    margin-bottom: 15px;
}

.btn-cerrar {
    position: absolute;
    top: 10px;
    right: 15px;
    border: none;
    background: none;
    color: #8b5e3c;
    font-size: 28px;
}

.obligatorios {
    margin-bottom: 20px;
    font-size: 14px;
}

.campo {
    display: flex;
    flex-direction: column;
    margin-bottom: 15px;
}

.campo label {
    margin-bottom: 5px;
    font-weight: bold;
}

.campo input {
    padding: 9px;
    border: 1px solid #8b5e3c;
    border-radius: 4px;
}

.botones-formulario {
    display: flex;
    gap: 10px;
    margin-top: 20px;
}

.botones-formulario button {
    padding: 9px 16px;
    border-radius: 4px;
    cursor: pointer;
}

.btn-cancelar {
    background-color: white;
    color: #8b5e3c;
    border: 1px solid #8b5e3c;
}

.btn-cancelar:hover {
    background-color: #f6d3a7;
}
</style>
