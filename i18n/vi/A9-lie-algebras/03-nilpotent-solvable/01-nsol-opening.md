---
title: "Móc của các ma trận tam giác"
source: content/A9-lie-algebras/03-nilpotent-solvable/01-nsol-opening.md
source_hash: "1fcd57f9"
translator: agent
reviewed_by: ""
---

Trong suốt chương này $k$ là một trường, mọi đại số Lie là một đại số Lie hữu hạn chiều trên $k$, và $V$ là một không gian vectơ hữu hạn chiều trên $k$. Ta viết $E_{ij}$ cho ma trận có phần tử $1$ ở hàng $i$ và cột $j$ và $0$ ở mọi chỗ khác. Như ở Chương 1, $\mathfrak{b}_n$ là đại số Lie các ma trận $n \times n$ tam giác trên và $\mathfrak{n}_n$ là đại số Lie các ma trận tam giác trên ngặt, nên $\dim \mathfrak{b}_n = n(n + 1)/2$ và $\dim \mathfrak{n}_n = n(n - 1)/2$.

Ta bắt đầu với hai ma trận của $\mathfrak{b}_3$ trên $\mathbb{Q}$:

$$
x = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 3 & 4 \\ 0 & 0 & 5 \end{pmatrix}, \qquad y = \begin{pmatrix} 2 & 0 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \qquad [x, y] = xy - yx = \begin{pmatrix} 0 & -2 & -4 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}.
$$

Cả $xy$ và $yx$ đều có đường chéo $(2, 3, 5)$, nên đường chéo triệt tiêu trong móc. Điều này đúng với mọi ma trận tam giác trên: phần tử $(i, i)$ của $xy$ và của $yx$ là $x_{ii} y_{ii}$.

Vì $E_{ij} E_{kl}$ là $E_{il}$ khi $j = k$ và là $0$ trong trường hợp còn lại,

$$
[E_{ij}, E_{kl}] = \delta_{jk} E_{il} - \delta_{li} E_{kj},
$$

trong đó $\delta_{jk}$ là $1$ khi $j = k$ và là $0$ trong trường hợp còn lại. Gọi $j - i$ là mức của $E_{ij}$, để đường chéo có mức $0$ và các đơn vị ma trận tam giác trên ngặt có mức ít nhất $1$. Tích của hai đơn vị ma trận có mức $a$ và $b$ là $0$ hoặc là một đơn vị ma trận có mức $a + b$. Với $a \ge 0$ gọi $N_a$ là không gian sinh bởi các đơn vị ma trận có mức ít nhất $a$. Khi đó $N_a N_b \subseteq N_{a + b}$, và do đó $[N_a, N_b] \subseteq N_{a + b}$. Ở đây $N_0 = \mathfrak{b}_n$ và $N_1 = \mathfrak{n}_n$.

::: example ex:nsol-b3-derived (Các đại số dẫn xuất của $\mathfrak{b}_3$)
Lấy $L = \mathfrak{b}_3$, có số chiều $6$. Theo quy tắc trên, $[L, L] \subseteq N_1 = \mathfrak{n}_3$. Đẳng thức xảy ra, vì $E_{12} = [E_{11}, E_{12}]$, $E_{23} = [E_{22}, E_{23}]$ và $E_{13} = [E_{12}, E_{23}]$. Vậy $[L, L] = \mathfrak{n}_3$ có số chiều $3$.

Tiếp theo, $[\mathfrak{n}_3, \mathfrak{n}_3] \subseteq N_2$, đường thẳng của $E_{13}$, và nó chứa $E_{13} = [E_{12}, E_{23}]$. Vậy nó là đường thẳng $k E_{13}$, có số chiều $1$. Móc của $E_{13}$ với chính nó là $0$, nên số hạng kế tiếp là $0$. Các số chiều là $6, 3, 1, 0$.
:::

Nếu thay vào đó mỗi lần ta lấy móc với cả $L$, thì các số hạng của $\mathfrak{b}_3$ dừng ở $\mathfrak{n}_3$, vì $[\mathfrak{b}_3, \mathfrak{n}_3]$ chứa $E_{12}$, $E_{23}$ và $E_{13}$. Với $\mathfrak{n}_n$ cách thứ hai này cũng đi đến $0$.

::: example ex:nsol-n4-lower (Các móc với $\mathfrak{n}_4$)
Lấy $L = \mathfrak{n}_4$, có số chiều $6$, sinh bởi $E_{12}, E_{23}, E_{34}$ có mức $1$, $E_{13}, E_{24}$ có mức $2$ và $E_{14}$ có mức $3$. Trước hết, $[L, L] \subseteq N_2$, và nó chứa $E_{13} = [E_{12}, E_{23}]$, $E_{24} = [E_{23}, E_{34}]$ và $E_{14} = [E_{12}, E_{24}]$. Vậy $[L, L] = N_2$, có số chiều $3$.

Tiếp theo, $[L, N_2] \subseteq N_3 = k E_{14}$, và $E_{14} = [E_{12}, E_{24}]$ nằm trong nó. Vậy $[L, [L, L]] = k E_{14}$, có số chiều $1$. Cuối cùng, $[L, k E_{14}] \subseteq N_4 = 0$. Các số chiều là $6, 3, 1, 0$.
:::

Hai mục tiếp theo biến hai cách này thành các định nghĩa: đại số Lie giải được và đại số Lie lũy linh.

::: check chk:nsol-opening
1. Tìm $[E_{11} + E_{23}, E_{12} + E_{33}]$ trong $\mathfrak{b}_3$, và kiểm tra rằng đường chéo của nó là $0$.
2. Không gian $[N_1, N_2]$ là gì bên trong $\mathfrak{n}_4$? Cho một cơ sở.
3. Đường thẳng $k E_{13}$ có phải là một iđêan của $\mathfrak{b}_3$ không?
:::
