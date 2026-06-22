import ex_8_11_archived_messages as archived_messages

unset_messages=['Hello, Tyler', 'See you at 12o clock','Have a Good Night!']
messages=[]

archived_messages.send_messages(unset_messages[:], messages)
archived_messages.sent_messages(messages)

print()
print(unset_messages)
print(messages)