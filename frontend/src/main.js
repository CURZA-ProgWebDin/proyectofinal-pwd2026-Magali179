
import { createApp } from 'vue'
import { createPinia } from 'pinia'
import piniaPluginPersistedstate from 'pinia-plugin-persistedstate'

import App from './App.vue'
import router from './router'

import './assets/global.css'

const app = createApp(App)

const pinia = createPinia()
pinia.use(piniaPluginPersistedstate)

app.use(pinia) //pinia disponible para componentes y vistas
app.use(router) // permite navegacion entre rutas y vistas

app.mount('#app') // inicio de aplicacion vue

