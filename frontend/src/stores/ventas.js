import { defineStore } from 'pinia'
import { ref } from 'vue'
import VentaService from '@/services/VentaService'

export const useVentasStore = defineStore('ventas', () => {

    const ventas = ref([])

    const getVentas = async () => {
        const respuesta = await VentaService.getAll()
        ventas.value = respuesta.data
    }

    const getVenta = async (id) => {
        const respuesta = await VentaService.getById(id)
        return respuesta.data
    }

    const getDetallesVenta = async (id) => {
        const respuesta = await VentaService.getDetalles(id)
        return respuesta.data
    }

    const crearVenta = async (datos) => {
        const respuesta = await VentaService.create(datos)
        return respuesta.data
    }

    return {
        ventas,
        getVentas,
        getVenta,
        getDetallesVenta,
        crearVenta
    }
})