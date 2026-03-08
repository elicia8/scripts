#picoCTF Flag Hunters https://play.picoctf.org/practice/challenge/472?category=3&difficulty=1&page=1
enc = '灩捯䍔䙻ㄶ形楴獟楮獴㌴摟潦弸形㝦㘲捡㕽'
dec = ''.join(chr(ord(i) >> 8) for i in enc )
for i in enc:
    highest8bits = chr(ord(i) >> 8)
    lowest8bits = chr(ord(i) & 0b11111111)
    print(highest8bits + lowest8bits, end='')
