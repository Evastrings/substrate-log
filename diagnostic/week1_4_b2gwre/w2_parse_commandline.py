# rules
#1 add takes 3 arguments
#2 total takes a genre or no arguments
#3 list, summary, help, quit takes 0 arguments
#4 delete takes 1 argument
#5 accepts only one word anime, animes with more that one word should be joined with hyphen or underscore
#6 returns the format incase of wrong command format
#7 returns list of commands with examples incase of wrong comand
#8 raises ValueError for emptylist or blank spaces
message = (
    "Invalid command was entered, these are the valid commands: ['add', 'list', 'delete', 'total', 'summary', 'help', 'quit']\n"
    "Examples:\n"
    "add: add naruto 220 shonen\n"
    "delete: delete 3\n"
    "total: total or total shonen\n"
    "list: list\n"
    "summary: summary\n"
    "help: help\n"
    "quit: quit\n"

)

def parse_command(line):
    valid_command = ['add', 'list', 'delete', 'total', 'summary', 'help', 'quit']
    argument_count = {
        'add': [3], #rule 1
        'delete': [1], #rule 4
        'total': [0, 1],#rule 2
        'list': [0], #rule 3
        'summary': [0],#rule 3
        'help': [0],#rule 3
        'quit': [0] #rule 3
    }

    command_format = {
        'add': 'add <title> <episodes> <genre>',
        'delete': 'delete <id>',
        'total': 'total or total <genre>',
        'list': 'list',
        'summary': 'summary',
        'help': 'help',
        'quit': 'quit'
    } #rule 6
    command_examples = {
        'add': 'add naruto 220 shonen',
        'delete': 'delete 3',
        'total': 'total or total shonen',
        'list': 'list',
        'summary': 'summary',
        'help': 'help',
        'quit': 'quit'
    }
    invalid_command_message = '' #rule 7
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





#rule 1, 2, 3 and 4 test
assert parse_command('list') == ('list', []), "parse command 'list' failed"
assert parse_command('delete 3') == ('delete', ['3']), "parse command 'delete 3' failed"
assert parse_command('total shonen') == ('total', ['shonen']), "parse command 'total shonen' failed"
assert parse_command('total') == ('total', []), "parse command 'total' failed"
# test 5
assert parse_command('add steins-gate 23 psychological') == ('add', ['steins-gate', '23', 'psychological']), "parse steins gate failed"

#rule 7 test
try:
    parse_command('dance')
except ValueError as e:
    assert str(e) == message

else:
    raise AssertionError("parse_command failed to raise ValueError for invalid command 'dance")

#rule 6 test
try:
    parse_command('delete')
except ValueError as e:
    assert str(e) == "delete <id>"
else:
    raise AssertionError("parse_command failed to raise ValueError for invalid command 'delete")

#rule 6 test
try:
    parse_command('total a b')
except ValueError as e:
    assert str(e) == "total or total <genre>"
else:
    raise AssertionError("parse_command failed to raise ValueError for invalid format 'total a b")

# rule 8 test
try:
    parse_command('')
except ValueError as e:
    assert str(e) == "empty or spaces only lines not allowed"
else:
    raise AssertionError("parse command failed ro raise assertion error for empty string")

# rule 8 test
try:
    parse_command('                       ')
except ValueError as e:
    assert str(e) == "empty or spaces only lines not allowed"
else:
    raise AssertionError("parse command failed ro raise assertion error for space only lines")
print("ALL TEST PASS")
# start 17:00
# stop 17:30





# li = "add Naruto 220 shonen"

# test_li = li.strip().split()
# print(test_li)

# com, *res = test_li

# print(com)
# print(f'This is res -> {res}')

# print(parse_command('quit'))
# print(parse_command(" add steinsgate16 pyschological"))