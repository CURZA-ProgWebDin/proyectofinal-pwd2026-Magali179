import api from './api'

const AuthService = {
    login(datos) {
        return api.post('/login', datos)
    }
}

export default AuthService
//Esta line hace que AuthServiceService.js pueda ser utilizado desde otros archivos
//de otra manera no podemos importar el objeto