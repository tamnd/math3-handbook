---
title: Vết bằng không
source: content/A17-matrix-analysis/01-unitary-similarity/06-usim-zero-trace.md
source_hash: "fdacfa53"
translator: agent
reviewed_by: ""
---

Vết là tổng các phần tử trên đường chéo, và nó không đổi qua phép đồng dạng. Một phép đồng dạng unita giữ nguyên tổng các phần tử trên đường chéo, và mục này chỉ ra rằng phép đó có thể làm cho các phần tử ấy bằng nhau hết. Tính lồi của miền giá trị số làm việc này, và một câu hỏi cổ điển về các hoán tử nhận được một câu trả lời ngắn.

## Một đường chéo bằng không

::: proposition prop:usim-zero-diagonal (Một đường chéo hằng) {lean="none: Mathlib không có miền giá trị số"}
Mỗi $A \in M_n$ đồng dạng unita với một ma trận có mọi phần tử trên đường chéo bằng $(\operatorname{tr} A)/n$. Nói riêng, một ma trận có vết $0$ đồng dạng unita với một ma trận có đường chéo bằng không.
:::

::: proof
Đặt $\tau = (\operatorname{tr} A)/n$. Nếu $U^*(A - \tau I)U$ có đường chéo bằng không thì $U^*AU = U^*(A - \tau I)U + \tau I$ có đường chéo hằng $\tau$. Vậy chỉ cần xét một ma trận $A$ có vết $0$. Ta dùng quy nạp theo $n$. Với $n = 1$, ma trận là $(0)$.

Cho $n \ge 2$ và $\operatorname{tr} A = 0$. Các số $a_{ii} = \langle e_i, Ae_i \rangle$ thuộc $W(A)$, và $0 = \frac{1}{n} \operatorname{tr} A = \frac{1}{n} \sum_{i=1}^n a_{ii}$ là một tổ hợp lồi của chúng. Theo @thm:usim-toeplitz-hausdorff, $0 \in W(A)$. Vậy có một vectơ đơn vị $x$ với $\langle x, Ax \rangle = 0$. Bổ sung $x$ thành một cơ sở trực chuẩn (@alg:cip-gram-schmidt), gồm các cột của một ma trận unita $U$. Phần tử $(1,1)$ của $U^*AU$ là $\langle x, Ax \rangle = 0$, nên khối dưới bên phải $A' \in M_{n-1}$ của nó có vết $0$. Theo giả thiết quy nạp, có một ma trận unita $V' \in M_{n-1}$ sao cho $V'^*A'V'$ có đường chéo bằng không. Với $V = 1 \oplus V'$, ma trận $V^*U^*AUV$ có phần tử $(1,1)$ bằng $0$ và khối dưới bên phải $V'^*A'V'$. Vậy nó có đường chéo bằng không.
:::

@exr:usim-zero-diagonal-steps cho một chứng minh thứ hai với các khối $2 \times 2$.

## Các hoán tử

[Hoán tử]{.idx} của $X, Y \in M_n$ là $XY - YX$. Vết của nó bằng $0$, vì $\operatorname{tr}(XY) = \operatorname{tr}(YX)$. Nói riêng, ma trận đơn vị không phải là một hoán tử. Điều ngược lại của điều kiện về vết cũng đúng.

::: theorem thm:usim-commutator (Định lý Shoda) {lean="none: không có trong Mathlib"}
Một ma trận $A \in M_n$ là một hoán tử $XY - YX$ của hai ma trận $X, Y \in M_n$ khi và chỉ khi $\operatorname{tr} A = 0$. Hơn nữa, có thể lấy $X$ là ma trận Hermite.
:::

::: proof
Nếu $A = XY - YX$ thì $\operatorname{tr} A = \operatorname{tr}(XY) - \operatorname{tr}(YX) = 0$.

Ngược lại, cho $\operatorname{tr} A = 0$. Theo @prop:usim-zero-diagonal, có một ma trận unita $U$ sao cho $B = U^*AU$ có $b_{ii} = 0$ với mọi $i$. Cho $D = \operatorname{diag}(d_1, \dots, d_n)$ với các số thực $d_i$ đôi một khác nhau, chẳng hạn $d_i = i$. Định nghĩa $Y_0 \in M_n$ bởi
$$ (Y_0)_{ij} = \frac{b_{ij}}{d_i - d_j} \quad (i \ne j) , \qquad (Y_0)_{ii} = 0 . $$
Phần tử $(i,j)$ của $DY_0 - Y_0D$ là $d_i(Y_0)_{ij} - (Y_0)_{ij}d_j = (d_i - d_j)(Y_0)_{ij}$. Với $i \ne j$, số này là $b_{ij}$, và với $i = j$, nó là $0 = b_{ii}$. Vậy $B = DY_0 - Y_0D$. Đặt $X = UDU^*$ và $Y = UY_0U^*$. Khi đó $XY - YX = U(DY_0 - Y_0D)U^* = UBU^* = A$, và $X$ là ma trận Hermite, vì $D$ là ma trận chéo thực.
:::

Chứng minh cần đường chéo bằng không, vì các phần tử trên đường chéo của $DY_0 - Y_0D$ luôn bằng $0$.

::: example ex:usim-commutator-numbers (Một ma trận chéo là một hoán tử)
Cho $A = \operatorname{diag}(1, -1)$. Một phép kiểm tra trực tiếp cho $A = NN^* - N^*N$ với $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. Chứng minh tìm ra một cặp khác. Vectơ đơn vị $x = \tfrac{1}{\sqrt 2}(1, 1)$ cho $\langle x, Ax \rangle = \tfrac12 - \tfrac12 = 0$. Ta bổ sung $x$ thành ma trận unita $U$ dưới đây, và được $B$:
$$ U = \frac{1}{\sqrt 2} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} , \qquad B = U^*AU = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$
Lấy $D = \operatorname{diag}(1, 2)$. Khi đó $(Y_0)_{12} = 1/(1 - 2) = -1$ và $(Y_0)_{21} = 1/(2 - 1) = 1$, và $DY_0 - Y_0D = \begin{pmatrix} 0 & -1 \\ 2 & 0 \end{pmatrix} - \begin{pmatrix} 0 & -2 \\ 1 & 0 \end{pmatrix} = B$. Vậy $X = UDU^*$ và $Y = UY_0U^*$ thỏa mãn $XY - YX = A$.
:::

Một hoán tử không nhất thiết lũy linh: ma trận $A$ của ví dụ khả nghịch. Nhưng nếu hoán tử $C = XY - YX$ giao hoán với $X$ thì $C$ lũy linh (@exr:usim-jacobson).

::: check chk:usim-zero-trace
1. Cho $N \in M_n$ lũy linh. Chỉ ra rằng $I + N$ không phải là một hoán tử.
2. Cho $A = \operatorname{diag}(1, 2, -3)$. Tìm một vectơ đơn vị $x$ với $\langle x, Ax \rangle = 0$.
3. Trong chứng minh của @thm:usim-commutator, vì sao các số $d_1, \dots, d_n$ phải đôi một khác nhau?
:::
