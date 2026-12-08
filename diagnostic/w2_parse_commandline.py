def parse_command(line):
    valid_command = ['add', 'list', 'delete', 'total', 'summary', 'help', 'quit']
    argument_count = {
        'add': 3,
        'delete': 1,
        'total': [0, 1],
        'list': 0,
        'summary': 0,
        'help': 0,
        'quit': 0
    }

    command_format = {
        'add': 'add <title> <episodes> <genre>',
        'delete': 'delete <title>',
        'total': 'total or total <category>',
        'list': 'list',
        'summary': 'summary',
        'help': 'help',
        'quit': 'quit'
    }

    split_line = line.strip().split()
    command, *args = split_line

    if command not in argument_count:
        raise ValueError(f"Invalid command was entered, these are the valid commands: {valid_command}")
    
    if len(args) != argument_count[command]:
        raise ValueError(f"{command_format[command]}")


        
    return (command, args)

li = "add Naruto 220 shonen"

test_li = li.strip().split()
print(test_li)

com, *res = test_li

print(com)
print(f'This is res -> {res}')

print(parse_command('quit'))
print(parse_command("add Naruto 220"))

# start 18:11
# stop 18:36