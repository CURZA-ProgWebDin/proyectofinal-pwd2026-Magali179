

<template>
    <div>

        <header class="barra-superior">

            <h1 class="titulo-app">Librería Suipacha</h1>

            <!-- Menu de navegacion -->
            <nav class="menu-superior">

                <RouterLink
                    v-if="authStore.is_authenticated"
                    to="/libros"
                    class="opcion-menu"
                >
                    <img src="@/assets/icons/libro.svg" alt="Libros">
                    <span>Libros</span>
                </RouterLink>

                <!-- Categorias: solo administrador -->
                <RouterLink
                    v-if="authStore.is_authenticated && authStore.rol_user === 'admin'"
                    to="/categorias"
                    class="opcion-menu"
                >
                    <img src="@/assets/icons/categoria.svg" alt="Categorías">
                    <span>Categorías</span>
                </RouterLink>

                <RouterLink
                    v-if="authStore.is_authenticated"
                    to="/movimientos"
                    class="opcion-menu"
                >
                    <img src="@/assets/icons/movimientos.svg" alt="Movimientos">
                    <span>Movimientos</span>
                </RouterLink>

                <!-- Ventas: administrador y operadores -->
                <RouterLink
                    v-if="authStore.is_authenticated"
                    to="/ventas"
                    class="opcion-menu"
>
                    <img src="@/assets/icons/ventas.svg" alt="Ventas">
                    <span>Ventas</span>
                </RouterLink>

                <!-- Proveedores: solo administrador -->
                <RouterLink
                    v-if="authStore.is_authenticated && authStore.rol_user === 'admin'"
                    to="/proveedores"
                    class="opcion-menu"
                >
                    <img src="@/assets/icons/proveedor.svg" alt="Proveedores">
                    <span>Proveedores</span>
                </RouterLink>

                <!-- Usuarios: solo administrador -->
                <RouterLink
                    v-if="authStore.is_authenticated && authStore.rol_user === 'admin'"
                    to="/usuarios"
                    class="opcion-menu"
                >
                    <img src="@/assets/icons/usuarios.svg" alt="Usuarios">
                    <span>Usuarios</span>
                </RouterLink>

                
            </nav>

            <!-- Usuario que inició sesión y cierre de sesión -->
            <div
                v-if="authStore.is_authenticated"
                class="menu-sesion"
            >

                <!-- Identificacion del usuario, sin navegacion -->
                <div class="opcion-menu">
                    <img src="@/assets/icons/usuario.svg" alt="Usuario">
                    <span>
                        {{ authStore.rol_user === 'admin' ? 'Admin-Soto' : authStore.auth_user }}
                    </span>
                </div>

                <button
                    type="button"
                    class="boton-logout"
                    @click="cerrarSesion"
                    title="Cerrar sesión"
                >
                    <img src="@/assets/icons/log-out.svg" alt="Cerrar sesión">
                    <span>Salir</span>
                </button>

            </div>

        </header>
        <Loading v-if="loadingStore.isLoading" /> <!-- si mostrar o no animacion de carga -->
        <main class="fondo-aplicacion">
       

        <RouterView />
        </main>

    </div>
</template>

<script setup>

import { useRouter } from 'vue-router' /* permite navegar entre rutas */
import { useAuthStore } from '@/stores/auth' /* permite acceder al estado de autenticacion */
import Loading from '@/components/Loading.vue' /* importa el componente que reproduce la animacion */
import { useLoadingStore } from '@/stores/loading' /* permite acceder al estado global de carga */

// Instancia del store de autenticacion
const authStore = useAuthStore()
console.log('Rol del usuario:', authStore.rol_user)
console.log('¿Es administrador?', authStore.rol_user === 'Admin-Soto')
console.log('App.vue se ejecutó')

const loadingStore = useLoadingStore() /* creamos instancia del store para que funcione la animacion */

// Instancia del router
const router = useRouter()

// Funcion para cerrar sesion
const cerrarSesion = () => {

    authStore.logout()

    router.push('/login')

}

</script>

<style scoped>

.fondo-aplicacion {
    min-height: 100vh;
    background-image:
        linear-gradient(rgba(255, 248, 238, 0.65), rgba(255, 248, 238, 0.65)),
        url('@/assets/images/fondo-libreria.png');
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

.barra-superior {
    min-height: 75px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 35px;
    background-color: #F6D3A7;
}

.titulo-app {
    margin: 0;
    font-size: 28px;
    color: #392714;
}

.menu-superior {
    display: flex;
    align-items: center;
    gap: 25px;
}

.menu-sesion {
    display: flex;
    align-items: center;
    gap: 20px;
}

.opcion-menu {
    display: flex;
    align-items: center;
    gap: 8px;
    color: #392714;
    font-size: 16px;
    font-weight: 500;
}

.opcion-menu img {
    width: 28px;
    height: 28px;
}

.boton-logout {
    display: flex;
    align-items: center;
    gap: 8px;
    border: none;
    background: transparent;
    color: #392714;
    font-size: 16px;
    font-weight: 500;
    cursor: pointer;
}

.boton-logout img {
    width: 28px;
    height: 28px;
}

.boton-logout:hover {
    opacity: 0.75;
}

</style>
