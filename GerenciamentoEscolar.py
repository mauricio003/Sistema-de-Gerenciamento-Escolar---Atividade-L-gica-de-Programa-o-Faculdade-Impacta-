import os

print("=== SISTEMA DE GERENCIAMENTO ESCOLAR ===")

nome = input("Nome do aluno: ")
disciplina = input("Informe a disciplina: ")

p1 = float(input("Nota P1: "))
p2 = float(input("Nota P2: "))
pd = float(input("Nota PD: "))
pp1 = float(input("Nota Pp1: "))
pp2 = float(input("Nota Pp2: "))
pp3 = float(input("Nota Pp3: "))

media = (p1 + p2 + pd + pp1 + pp2 + pp3) / 6

print(f"\nAluno: {nome}")
print(f"Disciplina: {disciplina}")
print(f"Média Final: {media:.2f}")

if media >= 6:
    print("Aluno Aprovado")
elif media >= 4:
    print("Aluno em Recuperação")
else:
    print("Aluno Reprovado")