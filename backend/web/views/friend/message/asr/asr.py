import asyncio
import json
import os
import uuid

import websockets
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

#这个文件因为阿里云的语音识别更新了。所以代码和教程会有一些不同
class ASRView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self,request):
        audio = request.FILES.get('audio')
        if not audio:
            return Response({
                'result':'音频不存在',
            })
        pcm_data = audio.read()
        text = asyncio.run(self.run_asr_tasks(pcm_data))
        return Response({
            'result': 'success',
            'text': text,
        })

    async def asr_sender(self,pcm_data,ws,task_id):
        chunk = 3200
        for i in range(0, len(pcm_data), chunk):
            await ws.send(pcm_data[i: i+chunk])
            await asyncio.sleep(0.01)
        await ws.send(json.dumps({
            "header": {
                "action": "finish-task",
                "task_id": task_id,
                "streaming": "duplex"
            },
            "payload": {
                "input": {}
            }
        }))

    async def asr_receiver(self, ws):
        text = ''

        async for msg in ws:
            data = json.loads(msg)

            event = data.get('header', {}).get('event')

            if event == 'result-generated':
                output = data.get('payload', {}).get('output', {})
                sentence = output.get('sentence', {})

                # 只获取完整句子的最终结果，避免重复拼接中间结果
                if sentence.get('sentence_end'):
                    sentence_text = sentence.get('text', '')
                    text += sentence_text

                    print('识别结果：', sentence_text)

            elif event == 'task-finished':
                print('语音识别任务完成')
                break

            elif event == 'task-failed':
                header = data.get('header', {})
                error_code = header.get('error_code')
                error_message = header.get('error_message')

                raise RuntimeError(
                    f'ASR任务失败：{error_code} - {error_message}'
                )

        print('最终识别文本：', text)
        return text

    async def run_asr_tasks(self,pcm_data):
        task_id = uuid.uuid4().hex
        api_key = os.getenv('API_KEY')
        wss_url = os.getenv('WSS_URL')
        headers = {
            "Authorization": f"Bearer {api_key}"
        }
        async with  websockets.connect(wss_url, additional_headers=headers) as ws:
            await ws.send(json.dumps({
                "header": {
                    "action": "run-task",
                    "task_id": task_id,
                    "streaming": "duplex"
                },
                "payload": {
                    "task_group": "audio",
                    "task": "asr",
                    "function": "recognition",
                    "model": "fun-asr-realtime",
                    "parameters": {
                        "format": "pcm",
                        "sample_rate": 16000,
                        "language_hints": ["zh"]
                    },
                    "input": {}
                }
            }))
            async for msg in ws:
                if json.loads(msg)['header']['event'] == 'task-started':
                    break
            _, text = await asyncio.gather(
                self.asr_sender(pcm_data, ws, task_id),
                self.asr_receiver(ws),
            )
            return text