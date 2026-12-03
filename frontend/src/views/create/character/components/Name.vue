<script setup>
import {ref, watch} from "vue";

const props = defineProps(['Name'])
const myName = ref(props.Name)

watch(() => props.Name,newVal => {
  myName.value = newVal
})

defineExpose({
  myName,
})
</script>

<template>
  <fieldset class="fieldset">
    <label class="label text-base">名字</label>
    <input v-model="myName" type="text" class="input w-108">
  </fieldset>
</template>

<style scoped>

</style>