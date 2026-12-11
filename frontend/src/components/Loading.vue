<!--unica funcion mostrar animacion-->
<template>
    <div class="loading-contenedor">

        <!-- es el reproductor de animaciones Lottie en formato .lottie -->
        <DotLottieVue  
            :src="animacion" 
            autoplay
            loop
            class="animacion-libro"
        />
    </div>
</template>

<script setup>
import { DotLottieVue } from '@lottiefiles/dotlottie-vue' /* reproductor instalado con npm */
import animacion from '@/assets/animaciones/2gqzlRJvOY.lottie' /* animacion en formato .lottie, descargada de lottiefiles.com */
</script>

<style scoped>
.loading-contenedor {
    position: fixed;
    inset: 0;
    display: flex;
    justify-content: center;
    align-items: center;
    background-color: rgba(255, 255, 255, 0.85);
    z-index: 2000;
}

.animacion-libro {
    width: 180px;
    height: 180px;
}
</style>
