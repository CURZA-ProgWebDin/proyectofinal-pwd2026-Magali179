<template> <!--part visual del componente vue-->

    <div class="movimientos-page"> <!--Contenor principal de toda la pantlla de movimientos-->

        <div class="movimientos-contenido"> <!--Organiza movimiento interno-->

            <div class="encabezado-movimientos"><!--agrupa iconos q pondremos en parte superior de pantlla(titulos,botones)-->

                <h1>Movimientos</h1>

                <div class="botones-movimientos">

                    <!--#solo admin ve todos los movimientos-->
                    <button
                        v-if="authStore.rol_user === 'admin'" 
                        class="btn-movimientos"
                        @click="mostrarTodos"
                    >
                        Todos los movimientos
                    </button>

                    <button
                        class="btn-movimientos"
                        @click="mostrarMisMovimientos"
                    >
                        Mis movimientos
                    </button>

                </div>

            </div>
            <!-- Buscador de movimientos -->
            <div class="buscador-movimientos">
                <input
                    type="text"
                    v-model="busqueda"
                    @input="buscarMovimiento"
                    placeholder="Buscar N° de movimiento..."
                    class="input-busqueda"
            />

                <button type="button" class="btn-busqueda" @click="buscarMovimiento">
                    <img src="@/assets/icons/buscar.svg" alt="Buscar">
                </button>
            </div>

            <div
                v-if="errores.length"
                class="mensaje-error"
            >

                <p
                    v-for="error in errores"
                    :key="error"
                >
                    {{ error }}
                </p>

            </div>

            <div
                v-if="productoSeleccionado"
                class="formulario-movimiento"
            >

                <h2>Registrar venta</h2>

                <p>
                    <strong>Libro:</strong>
                    {{ productoSeleccionado.nombre }}
                </p>

                <p>
                    <strong>Stock disponible:</strong>
                    {{ productoSeleccionado.stock_actual }}
                </p>

                <label>
                    Cantidad:

                    <input
                        v-model.number="cantidad"
                        type="number"
                        min="1"
                        :max="productoSeleccionado.stock_actual"
                    >
                </label>

                <label>
                    Motivo:

                    <input
                        v-model="motivo"
                        type="text"
                    >
                </label>

                <button
                    class="btn-movimientos"
                    @click="registrarMovimiento"
                >
                    Registrar venta
                </button>

                <p
                    v-if="errorMovimiento"
                    class="mensaje-error"
                >
                    {{ errorMovimiento }}
                </p>

                <p
                    v-if="mensajeMovimiento"
                    class="mensaje-exito"
                >
                    {{ mensajeMovimiento }}
                </p>

            </div>

            <div class="lista-movimientos">

                <h2>
                    {{ mostrandoMisMovimientos
                        ? 'Mis movimientos'
                        : 'Todos los movimientos'
                    }}
                </h2>

                <p v-if="movimientos.length === 0">
                    No hay movimientos registrados.
                </p>

                <table v-else>

                    <thead>

                        <tr>
                            <th>N.º de movimiento</th>
                            <th>Libro</th>
                            <th>Cantidad</th>
                            <th>Fecha de registro de la venta</th>
                            <th>Motivo</th>
                            <th>Tipo de movimiento</th>
                            <th>Última modificación</th>
                            <th v-if="authStore.rol_user === 'admin'">
                                Usuario
                            </th>
                        </tr>

                    </thead>

                    <tbody>

                        <tr
                            v-for="movimiento in movimientosFiltrados"
                            :key="movimiento.id"
                        >

                        <td>{{ movimiento.id }}</td>

                        <td>
                            {{ obtenerNombreLibro(movimiento.producto_id) }}
                        </td>

                        <td>
                            {{ movimiento.cantidad }}
                        </td>
                        <!--transforma fecha q biene de backend-->
                        <td>
                            {{formatearFecha(movimiento.created_at)}}
                        </td>

                        <td>
                            {{ movimiento.motivo }}
                        </td>

                        <td>
                            {{ movimiento.tipo_movimiento }}
                        </td>

                        <td>
                            {{ formatearFecha(movimiento.updated_at) }}
                        </td>

                        <td v-if="authStore.rol_user === 'admin'">
                        {{ obtenerNombreUsuario(movimiento.user_id) }}
                        </td>

                        </tr>

                    </tbody>
                </table>

            </div>

        </div>

    </div>

</template>

<script setup>
// ppr que necesitamos auth.js? poruqe nuestra regla es que todos los mo0vimientos solo los ve el admin 

import { ref, computed, onMounted } from 'vue'//Tres funciones de vue; ref, computed y onMounted
import { useMovimientosStore } from '@/stores/movimientos'//Importamos store de movimientoss
import { useAuthStore } from '@/stores/auth'
//Tenemos 2 stores porque necesitamos 2 tipos de info
import { useRoute } from 'vue-router'//nos permite leer el id q viene en la url
import { useProductosStore } from '@/stores/productos'//nos permite buscar los datos del libro seleccionado
import { useUsuariosStore } from '@/stores/usuarios'
import { useLoadingStore } from '@/stores/loading'
//con el id busca en el store el nombre del usuario

const movimientosStore = useMovimientosStore()// Utilizar el store de movientos dentro de MovimientosView
// crea el acceso l store de moviminetos dentro de ese componente
const authStore = useAuthStore()//Nos dice quien esta logueqado y cual es su rol
const route = useRoute()//Permite acceder a los datos de la ruta y leer el id del libro
const productosStore = useProductosStore()//Accedemos al store del producto para obtener los datos del libro
const usuariosStore = useUsuariosStore()//nos permite acceder al store de usuarios


const movimientos = ref([])

const errores = ref([])

const mostrandoMisMovimientos = ref(false)

const productoSeleccionado = ref(null)//Guarda los datros del libro seleccionado
const cantidad = ref(1)//Guarda cantidad de libros a vender
const motivo = ref('Venta')//Motivo del movimiento, venta
const errorMovimiento = ref('')//Guarda mensaje si ocurre error al registrar el movimiento
const mensajeMovimiento = ref('')//Guarda mensaje de confirmacion de movimiento, venta
const loadingStore = useLoadingStore()

/* Buscar movimientos */
const busqueda = ref('')

const buscarMovimiento = () => {
    busqueda.value = busqueda.value.trim()
}

const movimientosFiltrados = computed(() => {
    return movimientos.value.filter(movimiento =>
        String(movimiento.id).includes(busqueda.value)
    )
})

const columnas = computed(() => {//columnas-varibles/crea una propiedad llamada columnas

    if (movimientos.value.length === 0) { //la lista estabvacia?/length=cuantos mov hay
        return [] // si no hay nada en lsta=o devolvemos return
    }

    return Object.keys(movimientos.value[0])//pero si hay mov los mostramos

})


const obtenerNombreLibro = (productoId) => {//la funcion ecibe id, busca en productoStore y devuelve el nombre
  const producto = productosStore.productos.find(
    producto => producto.id === productoId
  )

  return producto ? producto.nombre : 'Libro no encontrado'
}
const obtenerNombreUsuario = (userId) => {//del id se va al store y obtiene nombre
  const usuario = usuariosStore.usuarios.find(//find recorre la lista hasta encontrar el objeto
    usuario => usuario.id === userId
  )

  return usuario ? usuario.nombre : 'Usuario no encontrado'
}
const formatearFecha = (fecha) => {
    if (!fecha) return ''

    return new Date(fecha).toLocaleString('es-AR', {//transformamaos fecha que llaga del backen a formato argentino
        day: '2-digit',
        month: '2-digit',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    })
}

const mostrarTodos = async () => {
    errores.value = []
    mostrandoMisMovimientos.value = false

    loadingStore.mostrarLoading()

    try {
        await movimientosStore.getMovimientos()
        movimientos.value = movimientosStore.movimientos
    } catch (error) {
        errores.value = ['No se pudieron cargar los movimientos']
    } finally {
        loadingStore.ocultarLoading()
    }
}

const mostrarMisMovimientos = async () => {
    errores.value = []
    mostrandoMisMovimientos.value = true

    loadingStore.mostrarLoading()

    try {
        const respuesta = await movimientosStore.getMisMovimientos()
        movimientos.value = respuesta
    } catch (error) {
        errores.value = ['No se pudieron cargar tus movimientos']
    } finally {
        loadingStore.ocultarLoading()
    }
}

const cargarProductoSeleccionado = async () => {

    const productoId = route.query.producto_id // Obtiene el ID del libro desde la URL.

    if (!productoId) {
        return // Si no hay producto seleccionado, no hace nada.
    }

    try {

        productoSeleccionado.value =
            await productosStore.getProducto(Number(productoId))
        // Busca en el backend los datos del libro seleccionado.

    } catch (error) {

        errorMovimiento.value =
            'No se pudo cargar el libro seleccionado'
        // Guarda un mensaje si no se pudo obtener el libro.

    }

}
const registrarMovimiento = async () => {
    console.log('Se hizo clic en Registrar venta')

    errorMovimiento.value = ''
    mensajeMovimiento.value = ''

    try {

        const respuesta = await movimientosStore.crearMovimiento({
            tipo_movimiento: 'salida',
            cantidad: cantidad.value,
            motivo: motivo.value,
            producto_id: productoSeleccionado.value.id
        })

        mensajeMovimiento.value = respuesta.message
        if (authStore.rol_user === 'admin') {
        await mostrarTodos()
        } else {
            await mostrarMisMovimientos()
        }

    } catch (error) {

        if (error.response?.data?.message) {

            errorMovimiento.value = error.response.data.message

        } else if (error.response?.data?.errores) {

            errorMovimiento.value =
                error.response.data.errores.join(', ')

        } else {

            errorMovimiento.value =
                'No se pudo registrar el movimiento'

        }

    }

}

onMounted(async () => {
  await productosStore.getProductos()//carga libros q existan

  if (authStore.rol_user === 'admin') {//consulta todos los moviminetos
    await usuariosStore.getUsuarios()
  }

  await cargarProductoSeleccionado()

  if (authStore.rol_user === 'admin') {
    await mostrarTodos()
  } else {
    await mostrarMisMovimientos()
  }
})


</script>
<style scoped>

/* Buscador de movimientos */
.buscador-movimientos {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 20px;
}

.input-busqueda {
    padding: 8px 12px;
    border: 1px solid #8b5e3c;
    border-radius: 5px;
    outline: none;
    font-size: 14px;
}

.input-busqueda:focus {
    border-color: #6f452b;
    box-shadow: 0 0 4px rgba(139, 94, 60, 0.4);
}

.btn-busqueda {
    background-color: #8b5e3c;
    border: none;
    border-radius: 5px;
    padding: 8px;
    cursor: pointer;
}

.btn-busqueda img {
    width: 20px;
    height: 20px;
    display: block;
}

.movimientos-page {
    min-height: 100vh;
    padding: 40px;
}

.movimientos-contenido {
    max-width: 1100px;
    margin: 0 auto;
}

.encabezado-movimientos {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 30px;
}

.encabezado-movimientos h1 {
    color: #392714;
    font-size: 32px;
}

.botones-movimientos {
    display: flex;
    gap: 15px;
}

.btn-movimientos {
    padding: 12px 20px;
    background-color: #896449;
    border: 2px solid #5A4537;
    border-radius: 8px;
    color: white;
    font-size: 16px;
    font-weight: bold;
    cursor: pointer;
}

.btn-movimientos:hover {
    background-color: #715B4C;
}

.mensaje-error {
    margin-bottom: 20px;
    padding: 15px;
    background-color: rgba(255, 230, 230, 0.95);
    border: 2px solid #8B0000;
    border-radius: 8px;
    color: #8B0000;
}

.lista-movimientos {
    background-color: rgba(255, 250, 243, 0.95);
    padding: 25px;
    border-radius: 12px;
    border: 2px solid #896449;
    overflow-x: auto;
}

.lista-movimientos h2 {
    color: #392714;
    margin-bottom: 20px;
}

table {
    width: 100%;
    border-collapse: collapse;
}

th,
td {
    padding: 12px;
    border: 1px solid #5A4537;
    text-align: center;
}

th {
    background-color: #D6B796;
    color: #392714;
}

td {
    color: #392714;
}

</style>