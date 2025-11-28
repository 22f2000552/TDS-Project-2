with open('test_file.txt', 'w') as f:
    f.write('hello')
with open('test_file.txt', 'r') as f:
    content = f.read()
    print(content)
