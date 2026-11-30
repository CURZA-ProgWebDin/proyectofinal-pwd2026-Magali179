
<template>
    <div class="usuarios-page">

        <h1>Usuarios</h1>

        <p>Gestión de usuarios de Librería Suipacha</p>

        <!-- Mensaje de exito -->
        <div v-if="mensaje" class="mensaje-exito">
            {{ mensaje }}
        </div>

        <!-- Errores fuera del modal -->
        <div v-if="errores.length && !modalVisible" class="mensaje-error">
            <p v-for="(error, index) in errores" :key="index">
                {{ error }}
            </p>
        </div>

        <!-- Encabezado del listado -->
        <div class="encabezado-listado">

            <h2>Listado de usuarios</h2>

            <button
                type="button"
                class="btn-nuevo"
                @click="abrirModalNuevo"
            >
                Nuevo usuario
            </button>

        </div>

        <!-- Tabla de usuarios -->
        <div class="usuarios-lista">

            <p v-if="usuarios.length === 0">
                No hay usuarios registrados.
            </p>

            <table v-else>

                <thead>
                    <tr>
                        <th>Usuario</th>
                        <th>Email</th>
                        <th>Rol</th>
                        <th>Acciones</th>
                    </tr>
                </thead>

                <tbody>

                    <tr
                        v-for="usuario in usuarios"
                        :key="usuario.id"
                    >
                        <td>{{ usuario.nombre }}</td>

                        <td>{{ usuario.email }}</td>

                        <td>
                            {{ usuario.rol ? usuario.rol.nombre : '' }}
                        </td>

                        <td>

                            <button
                                type="button"
                                class="btn-editar"
                                @click="editarUsuario(usuario)"
                            >
                                Editar
                            </button>

                            <button
                                type="button"
                                class="btn-eliminar"
                                @click="eliminarUsuario(usuario.id)"
                            >
                                Eliminar
                            </button>

                        </td>
                    </tr>

                </tbody>

            </table>

        </div>

        <!-- Modal de creacion y edicion -->
        <div
            v-if="modalVisible"
            class="modal-fondo"
            @click.self="cancelarFormulario"
        >

            <div class="modal-contenido">

                <!-- Boton cerrar -->
                <button
                    type="button"
                    class="btn-cerrar"
                    @click="cancelarFormulario"
                    aria-label="Cerrar"
                >
                    &times;
                </button>

                <h2>
                    {{ editando ? 'Editar usuario' : 'Nuevo usuario' }}
                </h2>

                <p class="texto-obligatorios">* Campos obligatorios</p>

                <!-- Errores del formulario -->
                <div v-if="errores.length" class="mensaje-error">
                    <p v-for="(error, index) in errores" :key="index">
                        {{ error }}
                    </p>
                </div>

                <form @submit.prevent="guardarUsuario">

                    <div class="campo">

                        <label for="nombre">Nombre *</label>

                        <input
                            id="nombre"
                            type="text"
                            v-model="formulario.nombre"
                        >

                    </div>

                    <div class="campo">

                        <label for="email">Email *</label>

                        <input
                            id="email"
                            type="email"
                            v-model="formulario.email"
                        >

                    </div>

                    <div class="campo">

                        <label for="rol">Rol *</label>

                        <select
                            id="rol"
                            v-model="formulario.rol_id"
                        >
                            <option value="">Seleccione un rol</option>

                            <option
                                v-for="rol in roles"
                                :key="rol.id"
                                :value="rol.id"
                            >
                                {{ rol.nombre }}
                            </option>

                        </select>

                    </div>

                    <div class="campo">

                        <label for="password">Contraseña *</label>

                        <input
                            id="password"
                            type="password"
                            v-model="formulario.password"
                        >

                    </div>

                    <div class="botones-formulario">

                        <button
                            type="submit"
                            class="btn-guardar"
                        >
                            {{ editando ? 'Modificar' : 'Crear usuario' }}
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
import { ref, onMounted } from 'vue'
import { useUsuariosStore } from '@/stores/usuarios'
import { useRolesStore } from '@/stores/roles'

const usuariosStore = useUsuariosStore()
const rolesStore = useRolesStore()

const usuarios = ref([])
const roles = ref([])

const errores = ref([])
const mensaje = ref('')

const editando = ref(false)
const usuarioEditandoId = ref(null)

const modalVisible = ref(false)

const formulario = ref({
    nombre: '',
    email: '',
    rol_id: '',
    password: ''
})

// Cargar usuarios y roles
const cargarDatos = async () => {
    errores.value = []

    try {
        await usuariosStore.getUsuarios()
        usuarios.value = usuariosStore.usuarios

        await rolesStore.getRoles()
        roles.value = rolesStore.roles

    } catch (error) {
        errores.value = ['No se pudieron cargar los usuarios']
    }
}

// Abrir modal para crear un usuario
const abrirModalNuevo = () => {

    formulario.value = {
        nombre: '',
        email: '',
        rol_id: '',
        password: ''
    }

    editando.value = false
    usuarioEditandoId.value = null

    errores.value = []
    mensaje.value = ''

    modalVisible.value = true
}

// Crear o modificar usuario
const guardarUsuario = async () => {

    errores.value = []
    mensaje.value = ''

    // Validaciones de campos obligatorios
    if (!formulario.value.nombre) {
        errores.value.push('El nombre es requerido')
    }

    if (!formulario.value.email) {
        errores.value.push('El email es requerido')
    }

    if (!formulario.value.rol_id) {
        errores.value.push('El rol es requerido')
    }

    if (!formulario.value.password) {
        errores.value.push('La contraseña es requerida')
    }

    if (errores.value.length > 0) {
        return
    }

    const datos = {
        nombre: formulario.value.nombre,
        email: formulario.value.email,
        rol_id: formulario.value.rol_id,
        password: formulario.value.password
    }

    try {

        let respuesta

        if (editando.value) {

            respuesta = await usuariosStore.actualizarUsuario(
                usuarioEditandoId.value,
                datos
            )

        } else {

            respuesta = await usuariosStore.crearUsuario(datos)

        }

        mensaje.value = respuesta.message

        formulario.value = {
            nombre: '',
            email: '',
            rol_id: '',
            password: ''
        }

        editando.value = false
        usuarioEditandoId.value = null

        modalVisible.value = false

        await usuariosStore.getUsuarios()
        usuarios.value = usuariosStore.usuarios

    } catch (error) {

        if (error.response?.data?.errores) {

            errores.value = error.response.data.errores

        } else if (error.response?.data?.message) {

            errores.value = [error.response.data.message]

        } else {

            errores.value = [
                editando.value
                    ? 'No se pudo modificar el usuario'
                    : 'No se pudo crear el usuario'
            ]

        }
    }
}

// Abrir modal para editar un usuario
const editarUsuario = (usuario) => {

    editando.value = true
    usuarioEditandoId.value = usuario.id

    formulario.value = {
        nombre: usuario.nombre,
        email: usuario.email,
        rol_id: usuario.rol ? usuario.rol.id : '',
        password: ''
    }

    errores.value = []
    mensaje.value = ''

    modalVisible.value = true
}

// Cerrar modal y limpiar formulario
const cancelarFormulario = () => {

    formulario.value = {
        nombre: '',
        email: '',
        rol_id: '',
        password: ''
    }

    editando.value = false
    usuarioEditandoId.value = null

    errores.value = []
    modalVisible.value = false
}

// Eliminar usuario
const eliminarUsuario = async (id) => {

    errores.value = []
    mensaje.value = ''

    try {

        const respuesta = await usuariosStore.eliminarUsuario(id)

        mensaje.value = respuesta.message

        await usuariosStore.getUsuarios()
        usuarios.value = usuariosStore.usuarios

    } catch (error) {

        if (error.response?.data?.message) {

            errores.value = [error.response.data.message]

        } else {

            errores.value = ['No se pudo eliminar el usuario']

        }
    }
}

onMounted(() => {
    cargarDatos()
})
</script>

<style scoped>

.usuarios-page {
    padding: 30px;
}

.usuarios-page h1 {
    margin-bottom: 10px;
}

.usuarios-page > p {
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

.btn-nuevo {
    padding: 10px 18px;
    background-color: #8b5e3c;
    color: white;
    border: none;
    border-radius: 5px;
    cursor: pointer;
}

.btn-nuevo:hover,
.btn-guardar:hover {
    background-color: #70482e;
}

/* Listado de usuarios */
.usuarios-lista {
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

/* Contenido del modal */
.modal-contenido {
    position: relative;
    background-color: white;
    width: 100%;
    max-width: 500px;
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
.campo select {
    padding: 10px;
    border: 1px solid #8b5e3c;
    border-radius: 4px;
    font-family: inherit;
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
@media (max-width: 600px) {

    .usuarios-page {
        padding: 15px;
    }

    .encabezado-listado {
        align-items: flex-start;
        flex-direction: column;
        gap: 15px;
    }

    .modal-contenido {
        padding: 25px 20px;
    }

    .usuarios-lista {
        overflow-x: auto;
    }
}

</style>
