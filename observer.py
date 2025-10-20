class MessageSender:

    def __init__(self):
        self.listeners={}

    def listen(self,event_name,callback):
        if event_name not in self.listeners:
            self.listeners[event_name]=[]
        self.listeners[event_name].append(callback)
    
    def emit(self,event_name,message):
        if event_name in self.listeners:
            for callback in self.listeners[event_name]:
                callback(message)


def on_message(msg):
    print(f"Got message: {msg}")
 

# Example usage :

messageSenderObg=MessageSender()

messageSenderObg.listen('message',on_message)

messageSenderObg.emit('message','Hello')