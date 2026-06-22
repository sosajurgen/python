def send_messages(unsent_messages,sent_messages):
    while unsent_messages:
        current_message = unsent_messages.pop()
        print(f'Sending Message: "{current_message}."')
        messages.append(current_message)

def sent_messages(messages):
    print(f"The following messages have been sent: ")
    for message in messages:
        print(message)


unset_messages=['Hello, Tyler', 'See you at 12o clock','Have a Good Night!']
messages=[]

send_messages(unset_messages[:], messages)
sent_messages(messages)

print()
print(unset_messages)
print(messages)