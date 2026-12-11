
import api from './api'

const DevolucionService = {
  getAll() {
    return api.get('/devoluciones/')
  },

  getById(id) {
    return api.get(`/devoluciones/${id}`)
  },

  create(datos) {
    return api.post('/devoluciones/', datos)
  }
}

export default DevolucionService
