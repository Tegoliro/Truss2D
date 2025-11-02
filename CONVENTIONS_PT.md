# CONVENTIONS.md

### --------------------------------------------------------------------------------------------------------------------- ###
### ------------------------------------------------------Português------------------------------------------------------ ###
### --------------------------------------------------------------------------------------------------------------------- ###

Este documento define as convenções do Truss2D (treliça 2D, método da rigidez direta).
As seções são apresentadas primeiro em inglês, seguidas de uma tradução técnica para o português.

------------------------------------------------------------

## 1) Sistema de coordenadas e indexação global (PT)

Dimensão    | DOFs por nó   | Nós por elemento | DOFs totais | Tamanho da matriz
------------|----------------|------------------|--------------|-------------------
1D          | 1 (ux)         | 2                | 2            | 2x2
2D          | 2 (ux, uy)     | 2                | 4            | 4x4
3D          | 3 (ux, uy, uz) | 2                | 6            | 6x6

Regra de indexação global (linearização):
dof(ux_i) = 2i,  dof(uy_i) = 2i + 1

------------------------------------------------------------

## 2) Matrizes de rigidez local (PT)

Elemento 1D (barra no eixo X)

k_local(1D) = (EA/L) * [[ 1, -1 ],
                        [ -1, 1 ]]

Elemento 2D (treliça plana)

k_local(2D) = (EA/L) * [[  1,  0, -1,  0 ],
                        [  0,  0,  0,  0 ],
                        [ -1,  0,  1,  0 ],
                        [  0,  0,  0,  0 ]]

------------------------------------------------------------

## 3) Matrizes de transformação (PT)

Matriz de transformação 2D (rotação de ângulo θ)

T(2D) = [[  c,  s, 0, 0 ],
         [ -s,  c, 0, 0 ],
         [  0,  0, c, s ],
         [  0,  0,-s, c ]]

k_global = transposta(T) * k_local * T

------------------------------------------------------------

## 4) Tabela resumo (PT)

Sistema | DOFs por nó | DOFs totais | Tamanho k_local | Cossenos usados | T muda por barra
--------|-------------|-------------|-----------------|-----------------|-----------------
1D      | 1           | 2           | 2x2             | —               | Não
2D      | 2           | 4           | 4x4             | c, s            | Sim
3D      | 3           | 6           | 6x6             | c, s, l         | Sim

------------------------------------------------------------

## 5) Exemplo: Barra vertical 2D (PT)

A = (2,2), B = (2,5)  →  barra vertical
L = 3,  c = 0,  s = 1

T = [[ 0, 1, 0, 0 ],
     [-1, 0, 0, 0 ],
     [ 0, 0, 0, 1 ],
     [ 0, 0, -1, 0 ]]

k_local = (EA/3) * [[  1, 0, -1, 0 ],
                    [  0, 0,  0, 0 ],
                    [ -1, 0,  1, 0 ],
                    [  0, 0,  0, 0 ]]

k_global = (EA/3) * [[  0, 0,  0,  0 ],
                     [  0, 1,  0, -1 ],
                     [  0, 0,  0,  0 ],
                     [  0, -1, 0,  1 ]]

### --------------------------------------------------------------------------------------------------------------------- ###
### -------------------------------------------------Unidades e Montagem------------------------------------------------- ###
### --------------------------------------------------------------------------------------------------------------------- ###

Unidades (PT)

O sistema Truss2D adota unidades de engenharia coerentes para todos os dados de entrada e cálculos.
Salvo indicação contrária, todos os valores estão no Sistema Internacional (SI) com prefixos usuais de engenharia.

| Grandeza        | Unidade | Símbolo | Observações                                       |
| --------------- | ------- | ------- | ------------------------------------------------- |
| Força           | kN      | F       | 1 kN = 1000 N                                     |
| Comprimento     | m       | L       | Coordenadas e deslocamentos                       |
| Tensão / Módulo | MPa     | σ, E    | 1 MPa = 1000 kN/m²                                |
| Área            | m²      | A       | Área da seção transversal                         |
| Ângulo          | rad     | θ       | Medido no sentido anti-horário a partir do eixo X |
| Deslocamento    | m       | u       | Deslocamento nodal global                         |
| Carga           | kN      | P       | Forças nodais externas                            |

Para evitar inconsistências numéricas, recomenda-se que todos os dados geométricos (coordenadas, deslocamentos) 
permaneçam na escala de metros, e que as propriedades de material (E, A) estejam compatíveis com kN e MPa.

--------------------------------------------------------------------------

Montagem e Mapeamento de Graus de Liberdade (PT)

Cada elemento conecta dois nós, cada um com dois graus de liberdade (ux, uy).
O sistema global é construído pela montagem das matrizes de rigidez locais de acordo com seus índices globais de DOF.

Regra de mapeamento de DOFs globais:

| Nó  | DOF_X | DOF_Y |
| --- | ----- | ----- |
| 0   | 0     | 1     |
| 1   | 2     | 3     |
| 2   | 4     | 5     |
| ... | ...   | ...   |

A rotina de montagem segue a equação clássica do método dos elementos finitos:

K_global = Σ (Tᵀ k_local T)

onde cada k_local de elemento é somada à matriz K_global nas posições de DOF correspondentes.
Esse processo é controlado por um mapa de graus de liberdade (dof_map), que relaciona cada DOF local ao seu índice global.

----------------------------------------------------------------------------

### --------------------------------------------------------------------------------------------------------------------- ###
### -----------------------------------------------------RESUMO---------------------------------------------------------- ###
### --------------------------------------------------------------------------------------------------------------------- ###

RESUMO (PT)

Cada nó: 2 DOFs → (ux, uy).
Indexação global: dof(ux_i) = 2i, dof(uy_i) = 2i + 1
Unidades: kN, m, MPa
Rigidez do elemento: k_global = Tᵀ k_local T
Montagem: K_global = Σ k_global
Deslocamentos: u = K⁻¹ F
