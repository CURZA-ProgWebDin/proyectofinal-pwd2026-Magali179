<template>
    <div class="login-page">

        <div class="login-container">
            <div v-if="errorLogin" class="mensaje-error">
                {{ errorLogin }}
            </div>

          
            <h2 class="subtitulo-login">Iniciar Sesion</h2>

            <form @submit.prevent="iniciarSesion">
                <div class="formulario">
                    <label class="label-login">Usuario</label>
                    <input type="text" v-model="usuario">
                </div>
                <div class="formulario">

                    <label class="label-login">Contraseña</label>
                    <input type="password" v-model="password">
                </div>

            <button class="btn-login" type="submit" >Iniciar</button>
            
            </form>
        </div>
    </div>
    
</template>



<script setup>
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

const usuario = ref('')
const password = ref('')
const errorLogin = ref('')

const authStore = useAuthStore()
const router = useRouter()

const iniciarSesion = async () => {
    errorLogin.value = ''

    const datos = {
        nombre: usuario.value,
        password: password.value
    }

    const respuesta = await authStore.login(datos)

    if (respuesta.status_code === 200) {
        router.push('/inicio')
    } else {
        errorLogin.value = respuesta.mensaje
    }
}
</script>

<style scoped>
.mensaje-error {
    background-color: #fde8e8;
    color: #b91c1c;
    border: 1px solid #f5b5b5;
    padding: 15px 20px;
    margin: 15px 0;
    border-radius: 8px;
    font-size: 14px;
    font-weight: 500;
    display: flex;
    align-items: center;
    gap: 10px;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.08);
}

    .login-page {
    min-height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
     
}
   .login-container {
    width: 380px; /*  Define el ancho de nuestra tarjeta. */
    padding: 30px;  /* espacio entre el contenido y los bordes de la tarjeta. */
    background-color: white;
    border-radius: 10px;
}
.formulario {
    display: flex;
    flex-direction: column;
    margin-bottom: 15px;
}
.btn-login {
    width: 100%; /*boton ocupa todo el ancho disponible*/
    padding: 10px; /* agregfa espqcio interno y qumenta altur*/
    border: none; /*elinina borfde predeterminado por el navegdor*/
    border-radius: 6px; /*redonde esquinas*/
    cursor: pointer; /*pasamos el mauose por eriba del bton y e[se conviete en icono mamo que puede clicker*/
}
.btn-login:hover {
    opacity: 0.8; /* Hace que el botón sea un poco transparente al pasar el mouse */
}
.titulo-login {
    text-align: center; /*Centra el texto dentro del espacio disponible:*/
    margin-bottom: 10px; /*Agrega espacio por debajo del elemento.*/
}

.subtitulo-login {
    text-align: center;
    margin-bottom: 25px;
}
.label-login {
    margin-bottom: 5px;
}
</style>