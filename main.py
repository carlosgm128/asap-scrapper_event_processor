from kafka import KafkaConsumer
from dotenv import load_dotenv
from model.EventExecutorABC import EventExecutorABC
from model.Event import Event
from processors import scrap_ashly_board

print("application started")
load_dotenv()

consumer = KafkaConsumer(
    'scrapping-job-task',
    bootstrap_servers=['localhost:9092'],
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='scrapping-job-task',
)



def execute_consumer_events():
    processors = EventCollectorExecutor()

    for message in consumer:
        print(f'event type: {message.value.decode("utf-8")}')
        event_json = message.value.decode("utf-8")
        event_parsed = Event.model_validate_json(event_json, extra="ignore", strict=False)
        if not event_parsed:
            print(f"Event {event_parsed} failed")
        processors.dispatch_event(event_parsed)





execute_consumer_events()