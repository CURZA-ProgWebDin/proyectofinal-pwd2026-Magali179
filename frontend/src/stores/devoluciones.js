
import { defineStore } from 'pinia'
import { ref } from 'vue'
import DevolucionService from '@/services/DevolucionService'

export const useDevolucionesStore = defineStore('devoluciones', () => {

    const devoluciones = ref([])

    const getDevoluciones = async () => {
        const respuesta = await DevolucionService.getAll()
        devoluciones.value = respuesta.data
    }

    const crearDevolucion = async (datos) => {
        const respuesta = await DevolucionService.create(datos)
        return respuesta.data
    }

    return {
        devoluciones,
        getDevoluciones,
        crearDevolucion
    }
})
