
import api from './api'

const VentaService = {
getAll() {
    return api.get('/ventas/')
},

getById(id) {
    return api.get(`/ventas/${id}`)
},

getDetalles(id) {
    return api.get(`/ventas/${id}/detalles`)
},

create(datos) {
    return api.post('/ventas/', datos)
}
}

export default VentaService
