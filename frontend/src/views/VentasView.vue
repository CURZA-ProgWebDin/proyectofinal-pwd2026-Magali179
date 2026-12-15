
<template>
    <div class="ventas-page">
        <div class="ventas-contenido">

            <!-- Encabezado -->
            <div class="encabezado-ventas">
                <h1>Ventas</h1>

                <div class="acciones-ventas">
                    <button
                        type="button"
                        class="btn-registrar-venta"
                        @click="abrirModalVenta"
                    >
                        Registrar venta
                    </button>

                    <button
                        type="button"
                        class="btn-registrar-devolucion"
                        @click="abrirModalDevolucion"
                    >
                        Registrar devolución
                    </button>
                </div>
            </div>
            <!-- Buscador de ventas -->
            <div class="buscador-ventas">
                <input
                    type="text"
                    v-model="busqueda"
                    @input="buscarVenta"
                    placeholder="Buscar N° de venta..."
                    class="input-busqueda"
                />

                <button type="button" class="btn-busqueda" @click="buscarVenta">
                    <img src="@/assets/icons/buscar.svg" alt="Buscar">
                </button>
            </div>

            <!-- Mensaje de éxito -->
            <div v-if="mensaje" class="mensaje-exito">
                {{ mensaje }}
            </div>

            <!-- Mensajes de error -->
            <div v-if="errores.length" class="mensaje-error">
                <p
                    v-for="(error, index) in errores"
                    :key="index"
                >
                    {{ error }}
                </p>
            </div>

            <!-- Listado de ventas -->
            <div class="lista-ventas">
                <h2>Ventas registradas</h2>

                <p v-if="ventasStore.ventas.length === 0">
                    No hay ventas registradas.
                </p>

                <table v-else>
                    <thead>
                        <tr>
                            <th>N.º Venta</th>
                            <th>Fecha</th>
                            <th>Total</th>
                            <th>Acciones</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr
                            v-for="venta in ventasFiltradas"
                            :key="venta.id"
                        >
                            <td>{{ venta.id }}</td>

                            <td>
                                {{ formatearFecha(venta.created_at) }}
                            </td>

                            <td>
                                {{ formatearPrecio(venta.total) }}
                            </td>

                            <td>
                                <button
                                    type="button"
                                    class="btn-detalle"
                                    @click="consultarDetalle(venta.id)"
                                >
                                    Ver detalle
                                </button>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>


<!-- Modal para registrar una venta -->
<ModalFormulario
    v-if="modalVentaVisible"
    titulo="Registrar venta"
    @cerrar="modalVentaVisible = false"
>
    <form @submit.prevent="registrarVenta" class="formulario-venta">

        <h3>Libros de la venta</h3>

        <div
            v-for="(detalle, index) in detallesNuevaVenta"
            :key="index"
            class="detalle-nueva-venta"
        >

            
<div class="campo-venta campo-busqueda-libro">
    <label>Libro</label>

    <input
        type="text"
        v-model="detalle.busqueda"
        placeholder="Seleccionar libro..."
        autocomplete="off"
        @input="buscarLibro(index)"
    />

    <div
        v-if="detalle.busqueda && !detalle.producto_id"
        class="resultados-libros"
    >
        <button
            v-for="producto in filtrarLibros(detalle.busqueda)"
            :key="producto.id"
            type="button"
            @click="seleccionarLibro(index, producto)"
        >
            {{ producto.nombre }}
            — Stock: {{ producto.stock_actual }}
        </button>

        <p
            v-if="filtrarLibros(detalle.busqueda).length === 0"
            class="sin-resultados"
        >
            No se encontraron libros.
        </p>
    </div>
</div>


            <div class="campo-venta">
                <label>Cantidad</label>

                <input
                    type="number"
                    min="1"
                    :max="obtenerProducto(detalle.producto_id)?.stock_actual"
                    v-model.number="detalle.cantidad"
                    required
                />
            </div>

            <div class="campo-venta">
                <label>Precio unitario</label>

                <p>
                    {{ formatearPrecio(
                        obtenerPrecioProducto(detalle.producto_id)
                    ) }}
                </p>
            </div>

            <div class="campo-venta">
                <label>Subtotal</label>

                <p>
                    {{ formatearPrecio(calcularSubtotal(detalle)) }}
                </p>
            </div>

            <button
                v-if="detallesNuevaVenta.length > 1"
                type="button"
                class="btn-quitar-detalle"
                @click="quitarDetalleVenta(index)"
            >
                Quitar
            </button>

        </div>

        <button
            type="button"
            class="btn-agregar-detalle"
            @click="agregarDetalleVenta"
        >
            Agregar otro libro
        </button>

        <div class="total-nueva-venta">
            <strong>Total de la venta:</strong>

            {{ formatearPrecio(calcularTotalVenta()) }}
        </div>

        <div class="acciones-formulario-venta">

            <button
                type="button"
                class="btn-cancelar-venta"
                @click="modalVentaVisible = false"
            >
                Cancelar
            </button>

            <button
                type="submit"
                class="btn-confirmar-venta"
            >
                Confirmar venta
            </button>

        </div>

    </form>
</ModalFormulario>


<!-- Modal de detalle de venta -->
<ModalFormulario
    v-if="modalDetalleVisible"
    titulo="Detalle de venta"
    @cerrar="modalDetalleVisible = false"
>
                <div class="detalle-venta">

                    <p>
                        <strong>Número de venta:</strong>
                        {{ ventaSeleccionada?.id }}
                    </p>

                    <p>
                        <strong>Realizada por:</strong>
                        {{ obtenerNombreUsuario(ventaSeleccionada) }}
                    </p>

                    <p>
                        <strong>Fecha:</strong>
                        {{ formatearFecha(ventaSeleccionada?.created_at) }}
                    </p>

                    <h3>Libros vendidos</h3>

                    <table>
                        <thead>
                            <tr>
                                <th>Libro</th>
                                <th>Cantidad</th>
                                <th>Precio unitario</th>
                                <th>Subtotal</th>
                            </tr>
                        </thead>

                        <tbody>
                            <tr
                                v-for="detalle in detallesVenta"
                                :key="detalle.id"
                            >
                                <td>
                                    {{ obtenerNombreLibro(detalle.producto_id) }}
                                </td>

                                <td>{{ detalle.cantidad }}</td>

                                <td>
                                    {{ formatearPrecio(detalle.precio_unitario) }}
                                </td>

                                <td>
                                    {{ formatearPrecio(detalle.subtotal) }}
                                </td>
                            </tr>
                        </tbody>
                    </table>

                    <p class="total-venta">
                        <strong>Total:</strong>
                        {{ formatearPrecio(ventaSeleccionada?.total) }}
                    </p>

                </div>
</ModalFormulario>



<!-- Modal para registrar una devolución -->
<ModalFormulario
    v-if="modalDevolucionVisible"
    titulo="Registrar devolución"
    @cerrar="modalDevolucionVisible = false"
>
    <form
        class="formulario-devolucion"
        @submit.prevent="registrarDevolucion"
    >

        <h3>Datos de la devolución</h3>

        <!-- Seleccionar venta -->
        <div class="campo-venta">
            <label for="venta-devolucion">
                Venta
            </label>

            <select
                id="venta-devolucion"
                v-model="ventaDevolucionSeleccionada"
                @change="cargarDetallesDevolucion"
                required
            >
                <option value="">
                    Seleccioná una venta
                </option>

                <option
                    v-for="venta in ventasStore.ventas"
                    :key="venta.id"
                    :value="venta.id"
                >
                    Venta N.º {{ venta.id }} -
                    {{ formatearFecha(venta.created_at) }}
                </option>
            </select>
        </div>

        <!-- Seleccionar libro -->
        <div
            class="campo-venta"
            v-if="detallesDevolucion.length"
        >
            <label for="detalle-devolucion">
                Libro a devolver
            </label>

            <select
                id="detalle-devolucion"
                v-model="detalleDevolucionSeleccionado"
                required
            >
                 <option value="">Seleccioná un libro</option>

                <option
                    v-for="detalle in detallesDevolucion"
                    :key="detalle.id"
                    :value="detalle.id"
                    :disabled="obtenerCantidadPendiente(detalle) === 0"
            >
                    {{ obtenerNombreLibro(detalle.producto_id) }}
                    — {{ obtenerEstadoDevolucion(detalle) }}
                </option>
            </select>
        </div>

        <!-- Cantidad -->
        <div
            class="campo-venta"
            v-if="detalleDevolucionSeleccionado"
        >
            <label for="cantidad-devolucion">
                Cantidad a devolver
            </label>

            <input
                id="cantidad-devolucion"
                type="number"
                min="1"
                v-model.number="cantidadDevolucion"
                required
            />
        </div>

        <!-- Motivo -->
        <div
            class="campo-venta"
            v-if="detalleDevolucionSeleccionado"
        >
            <label for="motivo-devolucion">
                Motivo de la devolución
            </label>

            <textarea
                id="motivo-devolucion"
                v-model="motivoDevolucion"
                maxlength="255"
                placeholder="Ingresá el motivo de la devolución"
                required
            ></textarea>
        </div>

        <!-- Botones -->
        <div class="acciones-formulario-venta">

            <button
                type="button"
                class="btn-cancelar-venta"
                @click="modalDevolucionVisible = false"
            >
                Cancelar
            </button>

            <button
                type="submit"
                class="btn-confirmar-venta"
                :disabled="
                    !ventaDevolucionSeleccionada ||
                    !detalleDevolucionSeleccionado ||
                    cantidadDevolucion < 1 ||
                    !motivoDevolucion.trim()
                "
            >
                Confirmar devolución
            </button>

        </div>

    </form>
</ModalFormulario>




        </div>
    </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'

import ModalFormulario from '@/components/ModalFormulario.vue'

import { useVentasStore } from '@/stores/ventas'
import { useProductosStore } from '@/stores/productos'
import { useLoadingStore } from '@/stores/loading'
import { useDevolucionesStore } from '@/stores/devoluciones'
import { useUsuariosStore } from '@/stores/usuarios'

const ventasStore = useVentasStore()
const productosStore = useProductosStore()
const loadingStore = useLoadingStore()

/* Buscar ventas */
const busqueda = ref('')

const buscarVenta = () => {
    busqueda.value = busqueda.value.trim()
}

const ventasFiltradas = computed(() => {
    return ventasStore.ventas.filter(venta =>
        String(venta.id).includes(busqueda.value)
    )
})

const devolucionesStore = useDevolucionesStore()
const usuariosStore = useUsuariosStore()


const mensaje = ref('')
const errores = ref([])

const modalVentaVisible = ref(false)
const modalDevolucionVisible = ref(false)
const modalDetalleVisible = ref(false)

const detallesVenta = ref([])
const ventaSeleccionada = ref(null)

// Datos para registrar una devolución
const ventasDevolucion = ref([]) //lista de ventas disponibles para seleccinonar
const detallesDevolucion = ref([]) // libros q contiene la venta seleccionada
const ventaDevolucionSeleccionada = ref('') // venta seleccionada para realizar la devolucion
const detalleDevolucionSeleccionado = ref('') // libro seleccionado para devolver
const cantidadDevolucion = ref(1) // cantidad  de libros a devolver
const motivoDevolucion = ref('') //motivo de la devolucion

const detallesNuevaVenta = ref([
    {
        producto_id: '',
        busqueda: '',
        cantidad: 1
    }
])

// Abrir formulario de venta
const abrirModalVenta = () => {
    errores.value = []
    mensaje.value = ''
    modalVentaVisible.value = true
}

// Abrir formulario de devolución
const abrirModalDevolucion = async () => {
    errores.value = []
    mensaje.value = ''

    loadingStore.mostrarLoading()

    try {
        await ventasStore.getVentas()
        await devolucionesStore.getDevoluciones()

        modalDevolucionVisible.value = true
    } catch (error) {
        errores.value = [
            error.response?.data?.message ||
            'No se pudieron cargar los datos para registrar la devolución.'
        ]
    } finally {
        loadingStore.ocultarLoading()
    }
}

const buscarLibro = (index) => {
    detallesNuevaVenta.value[index].producto_id = ''
}

const filtrarLibros = (busqueda) => {
    return productosStore.productos.filter(producto =>
        producto.activo === 'S' &&
        producto.stock_actual > 0 &&
        producto.nombre.toLowerCase().includes(
            busqueda.toLowerCase()
        )
    )
}

const seleccionarLibro = (index, producto) => {
    detallesNuevaVenta.value[index].producto_id = producto.id
    detallesNuevaVenta.value[index].busqueda = producto.nombre
}

// Cargar ventas y libros
const cargarVentas = async () => {
    loadingStore.mostrarLoading()

    try {
        await ventasStore.getVentas()
        await productosStore.getProductos()

    } catch (error) {
        errores.value = [
            error.response?.data?.message ||
            'No se pudieron cargar las ventas.'
        ]

    } finally {
        loadingStore.ocultarLoading()
    }
}

// Formatear fecha
const formatearFecha = (fecha) => {
    if (!fecha) return ''

    return new Date(fecha).toLocaleString('es-AR', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    })
}

// Formatear precio
const formatearPrecio = (precio) => {
    return new Intl.NumberFormat('es-AR', {
        style: 'currency',
        currency: 'ARS'
    }).format(precio)
}

// Obtener nombre del libro a partir del producto_id
const obtenerNombreLibro = (productoId) => {
    const producto = productosStore.productos.find(
        producto => producto.id === productoId
    )

    return producto ? producto.nombre : 'Libro no encontrado'
}

const obtenerProducto = (productoId) => {
    return productosStore.productos.find(
        producto => producto.id === Number(productoId)
    )
}

const obtenerPrecioProducto = (productoId) => {
    const producto = obtenerProducto(productoId)

    return producto ? Number(producto.precio_venta) : 0
}

const calcularSubtotal = (detalle) => {
    return obtenerPrecioProducto(detalle.producto_id) *
        Number(detalle.cantidad)
}

const calcularTotalVenta = () => {
    return detallesNuevaVenta.value.reduce(
        (total, detalle) => total + calcularSubtotal(detalle),
        0
    )
}

const agregarDetalleVenta = () => {
    detallesNuevaVenta.value.push({
        producto_id: '',
        busqueda: '',
        cantidad: 1
    })
}

const quitarDetalleVenta = (index) => {
    detallesNuevaVenta.value.splice(index, 1)
}

const registrarVenta = async () => {
    errores.value = []
    mensaje.value = ''

    const detallesValidos = detallesNuevaVenta.value.every(
        detalle =>
            detalle.producto_id &&
            Number(detalle.cantidad) > 0
    )

    if (!detallesValidos) {
        errores.value = [
            'Seleccioná un libro y una cantidad válida para cada detalle.'
        ]
        return
    }

    const productosSeleccionados = detallesNuevaVenta.value.map(
        detalle => Number(detalle.producto_id)
    )

    if (new Set(productosSeleccionados).size !== productosSeleccionados.length) {
        errores.value = [
            'No se puede repetir un libro en la misma venta.'
        ]
        return
    }

    loadingStore.mostrarLoading()

    try {
        await ventasStore.crearVenta({
            detalles: detallesNuevaVenta.value.map(detalle => ({
                producto_id: Number(detalle.producto_id),
                cantidad: Number(detalle.cantidad)
            }))
        })

        modalVentaVisible.value = false

        detallesNuevaVenta.value = [
            {
                producto_id: '',
                busqueda: '',
                cantidad: 1
            }
        ]

        mensaje.value = 'La venta se registró correctamente.'

        await cargarVentas()

    } catch (error) {
        errores.value = [
            error.response?.data?.message ||
            'No se pudo registrar la venta.'
        ]

    } finally {
        loadingStore.ocultarLoading()
    }
}

// Consultar detalle de una venta
const consultarDetalle = async (id) => {
    errores.value = []
    mensaje.value = ''

    loadingStore.mostrarLoading()

    try {
        ventaSeleccionada.value = ventasStore.ventas.find(
            venta => venta.id === id
        )

        detallesVenta.value = await ventasStore.getDetallesVenta(id)

        modalDetalleVisible.value = true

    } catch (error) {
        errores.value = [
            error.response?.data?.message ||
            'No se pudo consultar el detalle de la venta.'
        ]

    } finally {
        loadingStore.ocultarLoading()
    }
}


const cargarDetallesDevolucion = async () => {
    errores.value = []
    detallesDevolucion.value = []
    detalleDevolucionSeleccionado.value = ''
    cantidadDevolucion.value = 1

    if (!ventaDevolucionSeleccionada.value) {
        return
    }

    loadingStore.mostrarLoading()

    try {
        detallesDevolucion.value =
            await ventasStore.getDetallesVenta(
                ventaDevolucionSeleccionada.value
            )

    } catch (error) {
        errores.value = [
            error.response?.data?.message ||
            'No se pudieron cargar los detalles de la venta.'
        ]

    } finally {
        loadingStore.ocultarLoading()
    }
}

const obtenerCantidadDevuelta = (detalleId) => {
    return devolucionesStore.devoluciones
        .filter(
            devolucion =>
                Number(devolucion.detalle_venta_id) === Number(detalleId)
        )
        .reduce(
            (total, devolucion) => total + Number(devolucion.cantidad),
            0
        )
}

const obtenerCantidadPendiente = (detalle) => {
    return Math.max(
        Number(detalle.cantidad) -
        obtenerCantidadDevuelta(detalle.id),
        0
    )
}

const obtenerEstadoDevolucion = (detalle) => {
    const devueltos = obtenerCantidadDevuelta(detalle.id)
    const comprados = Number(detalle.cantidad)

    if (devueltos >= comprados) {
        return 'DEVUELTO'
    }

    if (devueltos > 0) {
        return `DEVOLUCIÓN PARCIAL (${devueltos} de ${comprados})`
    }

    return 'PENDIENTE'
}

const registrarDevolucion = async () => {
    errores.value = []
    mensaje.value = ''

    const detalle = detallesDevolucion.value.find(
        detalle =>
            Number(detalle.id) ===
            Number(detalleDevolucionSeleccionado.value)
    )

    if (!detalle) {
        errores.value = ['Seleccioná un libro válido para devolver.']
        return
    }

    if (
        !Number.isInteger(cantidadDevolucion.value) ||
        cantidadDevolucion.value < 1
    ) {
        errores.value = ['La cantidad debe ser un número entero positivo.']
        return
    }

    const pendiente = obtenerCantidadPendiente(detalle)

    if (cantidadDevolucion.value > pendiente) {
        errores.value = [
            `Solo podés devolver ${pendiente} unidad(es) de este libro.`
        ]
        return
    }

    if (!motivoDevolucion.value.trim()) {
        errores.value = ['Ingresá el motivo de la devolución.']
        return
    }

    loadingStore.mostrarLoading()

    try {
        await devolucionesStore.crearDevolucion({
            venta_id: Number(ventaDevolucionSeleccionada.value),
            detalle_venta_id: Number(detalleDevolucionSeleccionado.value),
            cantidad: cantidadDevolucion.value,
            motivo: motivoDevolucion.value.trim()
        })

        await ventasStore.getVentas()
        await productosStore.getProductos()
        await devolucionesStore.getDevoluciones()

        mensaje.value = 'La devolución se registró correctamente.'

        modalDevolucionVisible.value = false

        ventaDevolucionSeleccionada.value = ''
        detallesDevolucion.value = []
        detalleDevolucionSeleccionado.value = ''
        cantidadDevolucion.value = 1
        motivoDevolucion.value = ''

    } catch (error) {
        errores.value = [
            error.response?.data?.message ||
            'No se pudo registrar la devolución.'
        ]
    } finally {
        loadingStore.ocultarLoading()
    }
}

const obtenerNombreUsuario = (venta) => {
    return venta?.nombre_usuario || 'Usuario no encontrado'
}


// Cargar datos al ingresar
onMounted(async () => {
    await cargarVentas()
})
</script>

<style scoped>

/* Buscador de ventas */
.buscador-ventas {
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
.ventas-page {
    min-height: 100vh;
    padding: 30px;
}

.ventas-contenido {
    max-width: 1200px;
    margin: 0 auto;
    padding: 30px;
    background: rgba(255, 255, 255, 0.88);
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12);
}

/* Encabezado */
.encabezado-ventas {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
    margin-bottom: 30px;
}

.encabezado-ventas h1 {
    margin: 0;
    color: #5b3825;
}

/* Botones */
.acciones-ventas {
    display: flex;
    gap: 12px;
}

.btn-registrar-venta,
.btn-registrar-devolucion,
.btn-detalle {
    padding: 10px 18px;
    border: none;
    border-radius: 6px;
    color: white;
    font-weight: bold;
    cursor: pointer;
    transition: background-color 0.2s;
}

.btn-registrar-venta {
    background-color: #6b8e23;
}

.btn-registrar-venta:hover {
    background-color: #556f1b;
}

.btn-registrar-devolucion {
    background-color: #a66a3f;
}

.btn-registrar-devolucion:hover {
    background-color: #855331;
}

.btn-detalle {
    background-color: #76543b;
}

.btn-detalle:hover {
    background-color: #573c29;
}

/* Listado */
.lista-ventas {
    margin-top: 25px;
}

.lista-ventas h2 {
    color: #5b3825;
    margin-bottom: 20px;
}

.lista-ventas table,
.detalle-venta table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 15px;
}

.lista-ventas th,
.lista-ventas td,
.detalle-venta th,
.detalle-venta td {
    padding: 12px;
    border-bottom: 1px solid #ddd;
    text-align: left;
}

.lista-ventas th,
.detalle-venta th {
    background-color: #f1e4d5;
    color: #5b3825;
}

/* Mensajes */
.mensaje-exito {
    padding: 12px;
    margin-bottom: 20px;
    background-color: #e4f3df;
    color: #315b27;
    border-radius: 6px;
}

.mensaje-error {
    padding: 12px;
    margin-bottom: 20px;
    background-color: #f8dddd;
    color: #842929;
    border-radius: 6px;
}

/* Detalle de venta */
.detalle-venta {
    width: 100%;
}

.detalle-venta h3 {
    color: #5b3825;
    margin-top: 25px;
}

.total-venta {
    text-align: right;
    font-size: 1.2rem;
    margin-top: 20px;
    color: #5b3825;
}

/* Adaptación a pantallas pequeñas */
@media (max-width: 700px) {
    .ventas-page {
        padding: 15px;
    }

    .ventas-contenido {
        padding: 20px;
    }

    .encabezado-ventas {
        flex-direction: column;
        align-items: flex-start;
    }

    .acciones-ventas {
        flex-direction: column;
        width: 100%;
    }

    .lista-ventas,
    .detalle-venta {
        overflow-x: auto;
    }
}


.formulario-venta {
    display: flex;
    flex-direction: column;
    gap: 20px;
}

.formulario-venta h3 {
    color: #5b3825;
}

.detalle-nueva-venta {
    display: grid;
    grid-template-columns: 2fr 1fr 1fr 1fr auto;
    gap: 15px;
    align-items: end;
    padding: 15px;
    background: #faf5ef;
    border-radius: 8px;
}

.campo-venta {
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.campo-venta label {
    font-weight: bold;
    color: #5b3825;
}

.campo-venta select,
.campo-venta input {
    padding: 9px;
    border: 1px solid #cbb9a6;
    border-radius: 5px;
    min-width: 0;
}

.campo-venta p {
    margin: 0;
    padding: 9px 0;
}

.btn-agregar-detalle,
.btn-quitar-detalle,
.btn-cancelar-venta,
.btn-confirmar-venta {
    padding: 10px 16px;
    border: none;
    border-radius: 6px;
    cursor: pointer;
    font-weight: bold;
}

.btn-agregar-detalle {
    background: #e8d7c4;
    color: #5b3825;
    align-self: flex-start;
}

.btn-quitar-detalle {
    background: #b94a48;
    color: white;
}

.total-nueva-venta {
    text-align: right;
    font-size: 1.25rem;
    color: #5b3825;
    padding: 15px;
    border-top: 1px solid #ddd;
}

.acciones-formulario-venta {
    display: flex;
    justify-content: flex-end;
    gap: 12px;
}

.btn-cancelar-venta {
    background: #ddd;
    color: #333;
}

.btn-confirmar-venta {
    background: #6b8e23;
    color: white;
}

.btn-confirmar-venta:hover {
    background: #556f1b;
}

@media (max-width: 800px) {
    .detalle-nueva-venta {
        grid-template-columns: 1fr 1fr;
    }
}


/* Buscador de libros */
.campo-busqueda-libro {
    position: relative;
}

.campo-busqueda-libro input {
    width: 100%;
    box-sizing: border-box;
    padding: 9px;
    border: 1px solid #cbb9a6;
    border-radius: 5px;
    background-color: white;
    color: #5b3825;
}

.campo-busqueda-libro input:focus {
    outline: none;
    border-color: #a66a3f;
    box-shadow: 0 0 4px rgba(166, 106, 63, 0.3);
}

/* Resultados de búsqueda */
.resultados-libros {
    position: absolute;
    top: 100%;
    left: 0;
    right: 0;
    z-index: 20;
    max-height: 220px;
    overflow-y: auto;
    background: white;
    border: 1px solid #cbb9a6;
    border-radius: 5px;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.12);
}

.resultados-libros button {
    display: block;
    width: 100%;
    padding: 10px;
    border: none;
    background: white;
    color: #5b3825;
    text-align: left;
    cursor: pointer;
}

.resultados-libros button:hover {
    background: #f1e4d5;
}

.sin-resultados {
    padding: 10px;
    margin: 0;
    color: #777;
}


</style>

