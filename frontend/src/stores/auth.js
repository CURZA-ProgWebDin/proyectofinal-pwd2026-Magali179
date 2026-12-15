
import { ref } from 'vue'
import { defineStore } from 'pinia' // crea el store de pinia
import AuthService from '@/services/AuthService' // importa el servicio q se comunica con backend

export const useAuthStore = defineStore( //crea un store llamado auth
    'auth',
    () => {
        const auth_user = ref('')
        const jwt = ref('')
        const rol_user = ref('')
        const is_authenticated = ref(false)

        async function login(datos) {
            try {
                //recive "respuesta" del backend con los datos del usuario y el token
                //llama al AuthService.login() que hace la peticion al backend
                const respuesta = await AuthService.login(datos)
                const data = respuesta.data
                // obtiene datos de la respuesta y los guarda en las variables del store
                auth_user.value = data.nombre
                jwt.value = data.access_token
                rol_user.value = data.rol
                is_authenticated.value = true

                return {
                    mensaje: 'Login exitoso',
                    status_code: respuesta.status
                }

            } catch (error) { //si falla ejecuta logout para limpiar el store
                logout()

                const data = error.response?.data

                let mensaje = 'No se pudo conectar con el servidor'

                if (data?.message) {
                    mensaje = data.message
                } else if (data?.errores) {
                    mensaje = data.errores.join(', ')
                }

                return {
                    mensaje,
                    status_code: error.response?.status || null
                }
            }
        }

        function logout() {
            auth_user.value = ''
            jwt.value = ''
            rol_user.value = ''
            is_authenticated.value = false
        }

        return {
            auth_user,
            jwt,
            rol_user,
            is_authenticated,
            login,
            logout
        }
    },
    {
        persist: true
    }
)


