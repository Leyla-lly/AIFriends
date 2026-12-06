<script setup>
import {useUserStore} from "@/stores/user.js";
import MarkdownIt from 'markdown-it'

defineProps(['message', 'character'])

const user = useUserStore()
const md = new MarkdownIt({ html: false, breaks: true })
</script>

<template>
  <div v-if="message.content">
    <div v-if="message.role === 'ai'" class="chat chat-start">
      <div class="chat-image avatar">
        <div class="w-10 rounded-full">
          <img :src="character.photo" alt="">
        </div>
      </div>
      <div class="chat-bubble glass-bubble markdown-body" v-html="md.render(message.content)"></div>
    </div>
    <div v-else class="chat chat-end">
      <div class="chat-image avatar">
        <div class="w-10 rounded-full">
          <img :src="user.photo" alt="">
        </div>
      </div>
      <div class="chat-bubble glass-bubble whitespace-pre-wrap">{{ message.content  }}</div>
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

.chat-bubble.glass-bubble.markdown-body {
  white-space: normal;
}

.markdown-body :deep(pre) {
  white-space: pre-wrap;
}

.markdown-body :deep(ul) {
  list-style: disc;
  padding-left: 1.25rem;
}

.markdown-body :deep(ol) {
  list-style: decimal;
  padding-left: 1.25rem;
}
</style>