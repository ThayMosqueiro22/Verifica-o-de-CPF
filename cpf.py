"""
Calculo do primeiro dígito do CPF
CPF: 746.824.890-70
Colete a soma dos 9 primeiros dígitos do CPF
Multiplicando cada um dos valores por um contagem regressiva começando de 10

EX.: 746.824.890-70 (746824890)
10  9   8   7   6   5   4   3   2 
x7  x4  x6  x8  x2  x4  x8  x9  x0
70  36  48  56  12  20  32  27  0

Somar todos os resultados:
70+36+48+56+12+20+32+27+0 =301
Multiplicar o resultado anterior por 10
301 * 10 = 3010
Obter o resto da divisão da conta anterior por 11
3010 % 11 = 7
Se o resultado anterior for maior que 9: 
    resultado é 0
contrário disso:
    resultado é o valor da conta 

o primeiro dígito do CPF É 7
"""
# import re

while True:
    import sys
    cpf=input('Digite o CPF:')\
        .replace('.','')\
        .replace(' ','')\
        .replace('-','')
# # cpfS = re.sub(
# #     r'[^0-9]',
# #     '',
# #     cpf
# )

    ent_e_sequencial = cpf == cpf[0] * len(cpf)
    if ent_e_sequencial:
        print('Você enviou dados sequenciais.')
        sys.exit()

    cpf_digitado = cpf[:9]
    resultado1= 0
    cont_reg_10= 10
    for pri_digito in cpf_digitado:
        resultado1 += int(pri_digito)*cont_reg_10
        cont_reg_10 -= 1
        mult_resto1 = (resultado1 *10) % 11
        pri_digito = mult_resto1 if mult_resto1 <=9 else 0
        # print(pri_digito)
    
    cpf_digitado_10 = cpf[:9]+str(pri_digito)
    resultado2=0
    cont_reg_11 = 11
    for seg_digito in cpf_digitado_10:
            resultado2 += int(seg_digito)*cont_reg_11
            cont_reg_11 -= 1
            mult_resto2 =  (resultado2 * 10) % 11
            seg_digito = mult_resto2 if mult_resto2 <= 9 else 0
        # print(seg_digito)

    cpf_valido = f'{cpf_digitado}{pri_digito}{seg_digito}'

    if cpf == cpf_valido:
        print(f'{cpf} é valido')
    else:
        print('CPF inválido')
    
    sair = input('Deseja consutar mais CPF? [s]im ou [n]ão: ').lower().startswith('n')#simplificar

    
    if sair is True:
        break   
