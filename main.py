from des import encrypt_message, decrypt_message

# Solicita chave do usuário
chave_usuario = input("Digite uma chave de 8 caracteres: ")
if len(chave_usuario) != 8:
    raise ValueError("A chave deve ter exatamente 8 caracteres.")
chave_bytes = chave_usuario.encode('utf-8') #converte a string para bytes, pois o DES trabalha com bits e bytes.

# Solicita mensagem a ser cifrada
mensagem = input("Digite a mensagem para cifrar: ")
mensagem_bytes = mensagem.encode('utf-8')

# Encripta a mensagem
cifrado = encrypt_message(mensagem_bytes, chave_bytes)
print("Mensagem cifrada (hex):", cifrado.hex())

# Solicita chave para decifrar
chave_dec = input("Digite a chave para decifrar: ")
if chave_dec != chave_usuario:
    print("Chave incorreta! Não é possível decifrar.")
else:
    decifrado_bytes = decrypt_message(cifrado, chave_bytes)
    # Remove possíveis espaços adicionados no último bloco
    decifrado_str = decifrado_bytes.rstrip(b' ').decode('utf-8')
    print("Mensagem decifrada:", decifrado_str)
