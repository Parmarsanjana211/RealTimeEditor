# Is variable ko class ke bahar rakho taaki sabhi users ke liye common rahe
import json
connected_users = 0

class EditorConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        global connected_users
        connected_users += 1
        self.room_name = 'global_editor'
        await self.channel_layer.group_add(self.room_name, self.channel_name)
        await self.accept()
        
        # Naye user ko count bhejo
        await self.channel_layer.group_send(
            self.room_name, {'type': 'user_count_update', 'count': connected_users}
        )

    async def disconnect(self, close_code):
        global connected_users
        connected_users -= 1
        await self.channel_layer.group_discard(self.room_name, self.channel_name)
        await self.channel_layer.group_send(
            self.room_name, {'type': 'user_count_update', 'count': connected_users}
        )

    async def user_count_update(self, event):
        await self.send(text_data=json.dumps({'type': 'count', 'count': event['count']}))