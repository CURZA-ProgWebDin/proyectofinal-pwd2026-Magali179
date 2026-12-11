
import { defineStore } from 'pinia' /* crea almacen de estado con pinia */
import { ref } from 'vue' /* cfrea variable reactiva */

export const useLoadingStore = defineStore('loading', () => {

    const isLoading = ref(false) /* indica si la animaciona esta visible o no */

    let inicioCarga = 0 /*  momento de comienzo carga de la animacion */
    let contadorCargas = 0  /* cuenta cuantas operaciones estan activas y necesitan mostrar la animacion de carga */
    let temporizador = null /* controla la espera antes de ocultar animacion de carga para que se vea 
    la animacion aunque la operacion sea muy rapida
 */
    // cada vez que una vista solicita mostrar animacion se incrementa el contador
    const mostrarLoading = () => {

        contadorCargas++

        console.log('MOSTRAR:', contadorCargas)

        if (temporizador) {
            clearTimeout(temporizador)
            temporizador = null
        }
        // cuando comienza animacion registra hora y activa animacion
        if (contadorCargas === 1) {
            inicioCarga = Date.now()
            isLoading.value = true
        }
    }

    const ocultarLoading = () => {

        contadorCargas = Math.max(0, contadorCargas - 1) /* reduce contador cuando termina una operacion */

        console.log('OCULTAR:', contadorCargas)

        if (contadorCargas === 0) {

            // cuando ya no quedan operaciones activas calcula tiempo que falta para completar 1.5 segundos 
            // y espera ese tiempo antes de ocultar animacion
            const tiempoTranscurrido = Date.now() - inicioCarga
            const tiempoRestante = Math.max(0, 1500 - tiempoTranscurrido)

            console.log('TIEMPO RESTANTE:', tiempoRestante)

            temporizador = setTimeout(() => {

                if (contadorCargas === 0) {
                    isLoading.value = false
                    console.log('ANIMACIÓN OCULTADA')
                }

                temporizador = null

            }, tiempoRestante)
        }
    }

    return {
        isLoading,
        mostrarLoading,
        ocultarLoading
    }

})



