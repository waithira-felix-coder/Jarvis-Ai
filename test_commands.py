from brain.intent_engine import process_command
from speech.speaker import talk

# Test various commands
test_commands = [
    'hello',
    'who are you',
    'search for python tutorials'
]

print('Testing command processing:')
print('-' * 50)
for cmd in test_commands:
    print(f'\nProcessing: "{cmd}"')
    process_command(cmd)

print('\n' + '-' * 50)
print('All tests completed successfully!')
