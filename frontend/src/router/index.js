import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  
  routes: [
    // Dirección inicial de la aplicación.
        // Cuando entramos a "/", vamos al formulario de login.
    {
            path: '/',
            redirect: '/inicio' 
  },
  {
        path: '/login',
        name: 'login',
        component: () => import('../views/LoginView.vue'),
    },

    {
        path: '/inicio',
        name: 'inicio',
        component: () => import('../views/InicioView.vue'),
        meta: {
            requiresAuth: true
        },
    },
  
  {
    path: '/libros', /*Es la dirección que usamos en el navegador.*/
    name: 'libros', /*Es el nombre que le damos a esta ruta dentro de Vue Router.*/
    component: () => import('../views/LibroView.vue'),/*Esta línea establece qué componente se debe mostrar cuando entramos a /libros.*/
    meta: {
        requiresAuth: true
    }, 
},
{
    path: '/usuarios', /*Es la dirección que vamos a usar en el navegador:*/
    name: 'usuarios', /*Es el nombre interno de esta ruta dentro de Vue Router.*/
    component: () => import('../views/UsuariosView.vue'),/*Le indicamos a Vue qué vista tiene que mostrar cuando entramos a /usuarios.*/
    meta: {
        requiresAuth: true,
        requiresAdmin: true
    },  
},

{
    path: '/categorias',
    name: 'categorias',
    component: () => import('../views/CategoriasView.vue'),
    meta: {
        requiresAuth: true,
        requiresAdmin: true
    },  
},
{
    path: '/proveedores',
    name: 'proveedores',
    component: () => import('../views/ProveedoresView.vue'),
    meta: {
        requiresAuth: true,
        requiresAdmin: true
    },  
},

{
    path: '/movimientos',
    name: 'movimientos',
    component: () => import('../views/MovimientosView.vue'),
    meta: {
        requiresAuth: true
    },
},

{
    path: '/ventas',
    name: 'ventas',
    component: () => import('../views/VentasView.vue'),
    meta: {
        requiresAuth: true
    },
},

  ],
})
router.beforeEach((to) => {

    const authStore = useAuthStore()

    // Verificar si el usuario inició sesión
    if (to.meta.requiresAuth && !authStore.is_authenticated) {
        return '/login'
    }

    // Verificar si la ruta requiere permisos de administrador
    if (to.meta.requiresAdmin && authStore.rol_user !== 'admin') {
        return '/inicio'
    }

    // Evitar que un usuario autenticado vuelva al login
    if (to.name === 'login' && authStore.is_authenticated) {
        return '/inicio'
    }

})

export default router
