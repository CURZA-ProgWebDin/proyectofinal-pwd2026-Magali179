
import { ref } from 'vue'
import { defineStore } from 'pinia'
import AuthService from '@/services/AuthService'

export const useAuthStore = defineStore(
    'auth',
    () => {
        const auth_user = ref('')
        const jwt = ref('')
        const rol_user = ref('')
        const is_authenticated = ref(false)

        async function login(datos) {
            try {
                const respuesta = await AuthService.login(datos)
                const data = respuesta.data

                auth_user.value = data.nombre
                jwt.value = data.access_token
                rol_user.value = data.rol
                is_authenticated.value = true

                return {
                    mensaje: 'Login exitoso',
                    status_code: respuesta.status
                }

            } catch (error) {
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


