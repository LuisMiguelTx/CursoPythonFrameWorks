# Simulação das variáveis de status
conta_ativa = True
e_convidado = False
servidor_manutencao = False

# A primeira parte da lógica: o usuário é válido se for ativo OU convidado
usuario_valido = conta_ativa or e_convidado

# A condição final: o usuário precisa ser válido E o servidor não pode estar em manutenção
pode_jogar = usuario_valido and (not servidor_manutencao)

print(f"O usuário pode jogar? {pode_jogar}")