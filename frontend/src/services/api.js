//Este archivo configura Axios para que, antes de enviar cada petición a Flask, revise si hay un 
// JWT disponible y, si lo hay, lo envíe en la cabecera.


import axios from 'axios' //permite realizar solicitudes http para comunicrnos con Flask
import { useAuthStore } from '@/stores/auth'//permite acceder al jwt q guardamos al iniciar sesion

const api = axios.create({   //creamos nuestra propia instancia de axios llamada api
    baseURL: 'http://localhost:5001'  //todas las peticiones que haga api comienzan en este localhost
})

api.interceptors.request.use((config) => {//antes de enviar la petición con la instancia de axios
// , ejecuta esta función

    const authStore = useAuthStore()// accedemos al store de pinia donde guardamos los datos del
    //  usuario que inició sesión

    if (authStore.jwt) {//preguntamos si tenemos un jwt guardado en el store de autenticacion
        config.headers.Authorization = `Bearer ${authStore.jwt}`//si tenemos jwt, lo agregamos 
        // a la cabecera de la petición
    }

    return config //[permite que axios continue y envie la peticion con la cabecera configurada
})

export default api  //permite importar esta configuración desde otros archivos