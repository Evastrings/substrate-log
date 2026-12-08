def parse_command(line):
    valid_command = ['add', 'list', 'delete', 'total', 'summary', 'help', 'quit']
    argument_count = {
        'add': [3],
        'delete': [1],
        'total': [0, 1],
        'list': [0],
        'summary': [0],
        'help': [0],
        'quit': [0]
    }

    command_format = {
        'add': 'add <title> <episodes> <genre>',
        'delete': 'delete <id>',
        'total': 'total or total <genre>',
        'list': 'list',
        'summary': 'summary',
        'help': 'help',
        'quit': 'quit'
    }
    command_examples = {
        'add': 'add naruto 220 shonen',
        'delete': 'delete 3',
        'total': 'total or total shonen',
        'list': 'list',
        'summary': 'summary',
        'help': 'help',
        'quit': 'quit'
    }
    invalid_command_message = ''
    for key, val in command_examples.items():
        invalid_command_message += key + ': ' + val + '\n'
    
    split_line = line.strip().split()

    if split_line == []:
        raise ValueError("empty or spaces only lines not allowed")
    command, *args = split_line

    if command not in argument_count:
        raise ValueError(f"Invalid command was entered, these are the valid commands: {valid_command}\nExamples:\n{invalid_command_message}")
    
    if len(args) not in argument_count[command]:
        raise ValueError(f"{command_format[command]}")


        
    return (command, args)





# list, delete 3, total shonen, total, dance, delete and total a b
assert parse_command('list') == ('list', []), "parse command 'list' failed"
assert parse_command('delete 3') == ('delete', ['3']), "parse command 'delete 3' failed"
assert parse_command('total shonen') == ('total', ['shonen']), "parse command 'total shonen' failed"
assert parse_command('total') == ('total', []), "parse command 'total' failed"
try:
    assert parse_command('dance') == ('list', []), "parse command 'list' failed"
except ValueError as e:
    assert str(e) == (f"Invalid command was entered, these are the valid commands: {valid_command}\nExamples:\n{invalid_command_message}")
else:
    raise AssertionError("parse_command failed to raise ValueError for invalid command 'dance")

try:
    assert parse_command('delete') == ('list', []), "parse command 'list' failed"
except ValueError as e:
    assert str(e) == (f"{command_format[command]}")
else:
    raise AssertionError("parse_command failed to raise ValueError for invalid command 'delete")

try:
    assert parse_command('total a b') == ('list', []), "parse command 'list' failed"
except ValueError as e:
    assert str(e) == (f"{command_format[command]}")
else:
    raise AssertionError("parse_command failed to raise ValueError for invalid format 'total a b")
assert parse_command(list) == ('list', []), "parse command 'list' failed"
assert parse_command(list) == ('list', []), "parse command 'list' failed"
# start 9:11
# stop 9:31





# li = "add Naruto 220 shonen"

# test_li = li.strip().split()
# print(test_li)

# com, *res = test_li

# print(com)
# print(f'This is res -> {res}')

# print(parse_command('quit'))
# print(parse_command(" add steinsgate16 pyschological"))