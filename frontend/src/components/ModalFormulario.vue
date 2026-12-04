
<!-- componente hijo que se encarga de mostrar un modal con un formulario, recibe como prop el 
titulo del modal y utiliza un slot para mostrar el contenido del formulario. -->
<template>
    <div
    class="modal-fondo"
    @click.self="$emit('cerrar')"
>
        <div class="modal-contenido">
            <h2>{{ titulo }}</h2>

            <slot></slot>
        </div>
    </div>
</template>

<script setup>
defineProps({
    titulo: {
        type: String,
        required: true
    }
})
defineEmits(['cerrar'])
</script>

<style scoped>
.modal-fondo {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-color: rgba(0, 0, 0, 0.55);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 1000;
    padding: 20px;
}

.modal-contenido {
    position: relative;
    background-color: white;
    padding: 30px;
    border-radius: 10px;
    width: 100%;
    max-width: 600px;
    max-height: 90vh;
    overflow-y: auto;
}

.modal-contenido h2 {
    margin-bottom: 20px;
}
</style>
