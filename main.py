def compararSalario():
    salarioMinimo = 1621
    
    salarioUsuario = int(input('Digite seu Salário: '))
    
    qtdSalarioMin = salarioUsuario / salarioMinimo
    
    print(f'\nCom o salario mínimo valendo \033[0;32mR${salarioMinimo:.2f}\033[m, seu salario de \033[0;34mR${salarioUsuario:.2f}\033[m vale \033[0;33m{qtdSalarioMin:.2f}\033[m salario mínimos.')

compararSalario()    
