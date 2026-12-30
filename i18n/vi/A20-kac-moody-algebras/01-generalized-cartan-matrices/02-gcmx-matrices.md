---
title: "Ma trận và sơ đồ"
source: content/A20-kac-moody-algebras/01-generalized-cartan-matrices/02-gcmx-matrices.md
source_hash: "da1db571"
translator: agent
reviewed_by: ""
---

Mục này cho định nghĩa của các ma trận mà cả cuốn sách dùng, cố định quy ước cho các phần tử của chúng, và gắn một sơ đồ với mỗi ma trận.

::: definition def:gcmx-generalized-cartan (Ma trận Cartan suy rộng) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Cho $n \ge 1$. Một **ma trận Cartan suy rộng** cỡ $n$ là một ma trận $A = (a_{ij})$ với các phần tử nguyên, $1 \le i, j \le n$, sao cho

1. $a_{ii} = 2$ với mỗi $i$;
2. $a_{ij} \le 0$ với $i \ne j$;
3. $a_{ij} = 0$ khi và chỉ khi $a_{ji} = 0$.
:::

Bốn ma trận của @eq:gcmx-four là các ma trận Cartan suy rộng. Ma trận $\begin{pmatrix} 2 & 0 \\ -1 & 2 \end{pmatrix}$ thì không, vì nó vi phạm điều kiện 3. Ba điều kiện không thay đổi khi chúng ta chuyển vị $A$, nên $A^T$ là một ma trận Cartan suy rộng khi $A$ là một ma trận như thế. Trong chương này, “ma trận” nghĩa là một ma trận Cartan suy rộng, trừ khi chúng ta nói khác. Chúng ta viết $I$ cho ma trận đơn vị.

## Quy ước cho các phần tử

Cho $\alpha_1, \dots, \alpha_n$ là một cơ sở của một hệ nghiệm hữu hạn, với tích vô hướng $(\ ,\ )$, và cho $\alpha_i^\vee = 2\alpha_i / (\alpha_i, \alpha_i)$ là các đối nghiệm. Cuốn sách này đặt

$$ a_{ij} = \langle \alpha_i^\vee, \alpha_j \rangle = \frac{2 (\alpha_i, \alpha_j)}{(\alpha_i, \alpha_i)} . $$ {#eq:gcmx-entry}

Vậy chúng ta chia cho bình phương độ dài của nghiệm ứng với hàng. Đây là quy ước của [@kac1990, Chapter 1]. Trong một đại số Lie nó có nghĩa là $[h_i, e_j] = a_{ij} e_j$: hàng ứng với phần tử $h_i$ của đại số con Cartan, và cột ứng với nghiệm của $e_j$. A9 chia cho bình phương độ dài của nghiệm ứng với cột: ma trận Cartan $C$ của nó có $c_{ij} = 2(\alpha_i, \alpha_j)/(\alpha_j, \alpha_j)$ theo @eq:dynk-entry. Vậy

$$ A = C^T . $$

Lấy cơ sở của $B_2$ với $\alpha_1$ dài và $\alpha_2$ ngắn, với $(\alpha_1, \alpha_1) = 2$, $(\alpha_2, \alpha_2) = 1$ và $(\alpha_1, \alpha_2) = -1$. Khi đó

$$ A = \begin{pmatrix} 2 & -1 \\ -2 & 2 \end{pmatrix}, \qquad C = \begin{pmatrix} 2 & -2 \\ -1 & 2 \end{pmatrix} . $$

Trong $A$ phần tử $-2$ nằm ở hàng của nghiệm ngắn. Mỗi trích dẫn A9 trong cuốn sách này dùng $A = C^T$. Các ma trận Cartan của A9 thỏa mãn ba điều kiện của @def:gcmx-generalized-cartan, và các ma trận chuyển vị của chúng cũng vậy.

::: pitfall pit:gcmx-transpose
Các sách và các chương trình dùng cả hai quy ước. [@kac1990] dùng @eq:gcmx-entry. [@humphreys1972] và A9 dùng ma trận chuyển vị, và các ma trận `CartanMatrix.B`, `CartanMatrix.C` và `CartanMatrix.F₄` của Mathlib [@mathlib2026] cũng vậy. Trước khi chép một ma trận kiểu $B_\ell$, $C_\ell$, $F_4$ hay $G_2$, hãy kiểm tra quy ước của nó. Hãy tìm xem phép chia là cho bình phương độ dài của nghiệm ứng với hàng hay ứng với cột.
:::

## Sơ đồ

::: definition def:gcmx-diagram (Sơ đồ của một ma trận) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
*Sơ đồ* của $A$ có các đỉnh $1, \dots, n$. Hai đỉnh $i \ne j$ với $a_{ij} = 0$ không có cạnh nối. Nếu $a_{ij} \ne 0$, hãy đặt tên hai đỉnh sao cho $|a_{ij}| \ge |a_{ji}|$.

1. Nếu $a_{ij} a_{ji} \le 4$, hai đỉnh được nối bằng $|a_{ij}|$ nét. Nếu $|a_{ij}| > 1$, các nét mang một mũi tên chỉ đến $i$. Nếu $a_{ij} = a_{ji} = -2$, có mũi tên chỉ đến cả hai đầu.
2. Nếu $a_{ij} a_{ji} > 4$, hai đỉnh được nối bằng một cạnh ghi cặp số $(|a_{ij}|, |a_{ji}|)$, trong đó $|a_{ij}|$ nằm cạnh $i$.
:::

Sơ đồ cho lại ma trận. Trong trường hợp 1, số nét là $|a_{ij}|$, và phần tử kia là $-1$, trừ trường hợp nét đôi với hai mũi tên, khi đó nó là $-2$. Vậy các cặp $(|a_{ij}|, |a_{ji}|)$ có thể có là $(1, 1)$, $(2, 1)$, $(3, 1)$, $(4, 1)$ và $(2, 2)$. Trong trường hợp 2 cặp số ghi trên cạnh cho cả hai phần tử.

Với một hệ nghiệm, $a_{ij}/a_{ji} = (\alpha_j, \alpha_j)/(\alpha_i, \alpha_i)$ theo @eq:gcmx-entry. Vậy $|a_{ij}| \ge |a_{ji}|$ nghĩa là $\alpha_i$ là nghiệm ngắn hơn, và mũi tên chỉ đến nghiệm ngắn hơn, như trong A9. Sơ đồ của $A = C^T$ là sơ đồ Dynkin của A9, với cùng các mũi tên. Nếu bạn đọc chính ma trận $C$ như một ma trận Cartan suy rộng, mỗi mũi tên quay ngược lại, vì $C = A^T$ đổi chỗ $a_{ij}$ và $a_{ji}$.

Chẳng hạn, $B_3$ theo cách đánh số của A9 có nghiệm ngắn $\alpha_3$, nên $a_{32} = -2$:

$$ A = \begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -2 & 2 \end{pmatrix} . $$

Sơ đồ của nó là đường đi $1 - 2 \Rightarrow 3$, với một nét đôi giữa $2$ và $3$ và mũi tên ở $3$. Trong các ma trận ở @eq:gcmx-four, $P_1$ có một nét và $P_2$ có một nét đôi với hai mũi tên. $P_3$ có bốn nét với mũi tên ở $1$, và $P_4$ có một cạnh ghi cặp số $(3, 3)$.

## Ma trận không phân tích được

Cho $J$ là một tập con khác rỗng của $\{1, \dots, n\}$. *Ma trận con chính* $A_J$ giữ các hàng và các cột có chỉ số trong $J$. Nó là một ma trận Cartan suy rộng, và sơ đồ của nó là phần của sơ đồ của $A$ trên các đỉnh của $J$, với mọi cạnh giữa chúng. Một *phép đánh số lại* của $A$ là một ma trận $PAP^{-1}$ với $P$ là một ma trận hoán vị. Nó hoán vị các hàng và các cột theo cùng một cách, và nó đổi tên các đỉnh của sơ đồ.

::: definition def:gcmx-indecomposable (Ma trận không phân tích được) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Một ma trận $A$ là *phân tích được* nếu các chỉ số tách thành hai tập khác rỗng $J$ và $K$ sao cho $a_{jk} = 0$ với mọi $j \in J$ và $k \in K$. Nếu không, $A$ là *không phân tích được*.
:::

Theo điều kiện 3, $a_{jk} = 0$ với mọi $j \in J$, $k \in K$ kéo theo $a_{kj} = 0$ với cùng các cặp ấy. Vậy một phép đánh số lại đưa một ma trận phân tích được về dạng khối với các khối $A_J$ và $A_K$. Một tập $J$ sao cho $a_{jk} = 0$ với mọi $j \in J$, $k \notin J$ là một hợp của các thành phần liên thông của sơ đồ. Vậy $A$ không phân tích được khi và chỉ khi sơ đồ của nó liên thông. Sau một phép đánh số lại, mỗi ma trận là một ma trận chéo khối, mà các khối là các ma trận không phân tích được của các thành phần liên thông của sơ đồ của nó.

Chúng ta thường dùng ma trận

$$ N = 2I - A . $$ {#eq:gcmx-n}

Nó có $0$ trên đường chéo và $-a_{ij} \ge 0$ ngoài đường chéo, nên nó là một ma trận không âm. Cho $n \ge 2$. Khi đó $N$ là [[irreducible-matrix|bất khả quy]] (@def:man-irreducible) khi và chỉ khi $A$ không phân tích được. Thật vậy, phần tử $N_{ij}$ dương khi và chỉ khi $i$ và $j$ được nối trong sơ đồ. Vậy một đường đi từ $j$ đến $i$ trong sơ đồ là một đường đi có cùng độ dài đối với $N$. Với $i = j$, hãy đi từ $i$ đến một đỉnh kề rồi quay lại, điều này cần $n \ge 2$. Với $n = 1$ ma trận $N = (0)$ không bất khả quy, và $A = (2)$ là ma trận duy nhất.

::: check chk:gcmx-matrices

1. Ma trận nào trong các ma trận sau là ma trận Cartan suy rộng: $\begin{pmatrix} 2 & -1 \\ 0 & 2 \end{pmatrix}$, $\begin{pmatrix} 2 & -5 \\ -1 & 2 \end{pmatrix}$, $\begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$?
2. Vẽ sơ đồ của $\begin{pmatrix} 2 & -1 \\ -3 & 2 \end{pmatrix}$. Nghiệm nào ngắn khi ma trận đến từ một hệ nghiệm?
3. Viết ma trận $C$ của A9 cho cơ sở của $B_3$ ở trên, đọc nó như một ma trận Cartan suy rộng, và vẽ sơ đồ của nó.
:::
