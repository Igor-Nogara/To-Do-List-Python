from time import sleep
tarefas = []
while True:
    print('[1] - Adicionar Tarefa')
    print('[2] - Listar Tarefas')
    print('[3] - Remover Tarefa')
    print('[4] - Marcar como Concluída')
    print('[5] - Sair')
    opcao = str(input('Digite a opção desejada: '))
    if opcao == '1':
        tarefas.append(str(input('Digite a tarefa desejada: ')))
        print('Tarefa adicionada com sucesso!')
        sleep(0.5)

    elif opcao == '2':
        if tarefas == []:
            print('A lista de tarefas está vazia!')
            sleep(0.5)
        else:
            for indice, tarefa in enumerate(tarefas, start=1):
                print(f'{indice} - {tarefa}')
            sleep(0.5)

    elif opcao == '3':
        remover_tarefa = int(input('Digite a tarefa a ser removida: '))
        if remover_tarefa <= 0 or remover_tarefa - 1 >= len(tarefas):
            print('Isso não é possível!')
            sleep(0.5)
        else:
            tarefas.pop(remover_tarefa - 1)
            print('Tarefa removida com sucesso!')
            sleep(0.5)
    elif opcao == '4':
        tarefa_concluida = int(input('Digite a tarefa a ser concluída: '))
        if tarefa_concluida <= 0 or tarefa_concluida - 1 >= len(tarefas):
            print('Isso não é possível!')
            sleep(0.5)
        elif '*' in tarefas[tarefa_concluida - 1]:
            print('Esta tarefa ja foi concluída!')
            sleep(0.5)
        else:
            tarefas[tarefa_concluida - 1] += '*'
            print('Concluído com sucesso!')
            sleep(0.5)

    elif opcao == '5':
        break
print('Fim do Programa!')