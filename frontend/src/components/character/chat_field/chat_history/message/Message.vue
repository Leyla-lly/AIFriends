<script setup>
import {useUserStore} from "@/stores/user.js";

defineProps(['message', 'character'])

const user = useUserStore()
</script>

<template>
  <div v-if="message.content">
    <div v-if="message.role === 'ai'" class="chat chat-start">
      <div class="chat-image avatar">
        <div class="w-10 rounded-full">
          <img :src="character.photo" alt="">
        </div>
      </div>
      <div class="chat-bubble glass-bubble whitespace-pre-wrap">{{ message.content.replace(/\*\*/g, '')  }}</div>
    </div>
    <div v-else class="chat chat-end">
      <div class="chat-image avatar">
        <div class="w-10 rounded-full">
          <img :src="user.photo" alt="">
        </div>
      </div>
      <div class="chat-bubble glass-bubble whitespace-pre-wrap">{{ message.content.replace(/\*\*/g, '')  }}</div>
    </div>
  </div>
</template>

<style scoped>
.chat-bubble.glass-bubble {
  max-width: min(78%, 28rem);
  padding: 0.65rem 1rem;
  border: 1px solid rgb(255 255 255 / 65%);
  border-radius: 1.4rem;
  background: rgb(255 250 244 / 55%);
  color: #24201e;
  backdrop-filter: blur(12px);
  box-shadow: 0 3px 12px rgb(0 0 0 / 10%),
              inset 0 1px 0 rgb(255 255 255 / 55%);
  white-space: pre-wrap;
  overflow-wrap: anywhere;
}

/* 隐藏默认的气泡小尾巴 */
.chat-bubble.glass-bubble::before {
  display: none;
}

/* 左边：AI 的消息 */
.chat-start .chat-bubble.glass-bubble {
  background: rgb(255 250 244 / 55%);
}

/* 右边：我发的消息 */
.chat-end .chat-bubble.glass-bubble {
  background: rgb(197 224 255 / 60%);
  border-color: rgb(230 242 255 / 75%);
  color: #182d46;
}
</style>