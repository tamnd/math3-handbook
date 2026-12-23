---
title: Ma trận tam giác khối
source: content/A2-advanced-linear-algebra/04-invariant-subspaces/04-inv-block-triangular.md
source_hash: "237fbb0c"
translator: agent
reviewed_by: ""
---

Một không gian con bất biến hiện ra trong ma trận của $T$ dưới dạng một khối số không, khi cơ sở bắt đầu bằng một cơ sở của không gian con đó. Trong mục này $V$ có số chiều $n$, và $U$ là một không gian con số chiều $m$ với $0 < m < n$. Ta lấy một cơ sở $u_1, \dots, u_m$ của $U$ và mở rộng nó thành một cơ sở $\mathcal{B} = (u_1, \dots, u_m, w_1, \dots, w_{n-m})$ của $V$. Đặt $W = \operatorname{span}(w_1, \dots, w_{n-m})$, một phần bù của $U$.

::: theorem thm:inv-block-triangular (Không gian con bất biến và các khối) {lean="none: Mathlib có ma trận tam giác khối, nhưng không có liên hệ giữa một không gian con bất biến và các khối của ma trận trong một cơ sở phù hợp"}
1. $U$ bất biến dưới $T$ đúng khi
$$ [T]_{\mathcal{B}} = \begin{bmatrix} A & B \\ 0 & D \end{bmatrix} $$ {#eq:inv-block}
với $A$ cỡ $m \times m$, $D$ cỡ $(n - m) \times (n - m)$, và một khối không cỡ $(n - m) \times m$. Khi đó $A$ là ma trận của $T|_U$ trong cơ sở $u_1, \dots, u_m$.
2. $U$ và $W$ cùng bất biến dưới $T$ đúng khi, thêm vào đó, $B = 0$. Khi đó $D$ là ma trận của $T|_W$ trong cơ sở $w_1, \dots, w_{n-m}$.
:::

::: proof
1. Cột $j$ của $[T]_{\mathcal{B}}$ chứa tọa độ của ảnh của vectơ cơ sở thứ $j$ (A1, @def:matrix-of-map). Tọa độ trong một cơ sở là duy nhất, nên một vectơ thuộc $U$ đúng khi $n - m$ tọa độ cuối của nó bằng $0$. Do đó $m$ cột đầu có các số không ở $n - m$ phần tử cuối đúng khi mỗi $Tu_j$ thuộc $U$, và điều này đúng khi $U$ bất biến. Khi đó $Tu_j = a_{1j} u_1 + \dots + a_{mj} u_m$, nghĩa là cột $j$ của $A$ chứa tọa độ của $T|_U(u_j)$.

2. Tương tự, $n - m$ cột cuối có các số không ở $m$ phần tử đầu đúng khi mỗi $Tw_j$ thuộc $W$.
:::

@fig:inv-block-shape cho thấy hình dạng này. Với nhiều không gian con bất biến và $V = V_1 \oplus \dots \oplus V_k$, cùng chứng minh đó cho một ma trận chéo khối, với ma trận của $T|_{V_j}$ là khối thứ $j$. Ví dụ mở đầu là trường hợp $\mathbb{R}^3 = (\text{mặt phẳng}) \oplus (\text{đường thẳng})$.

::: figure fig:inv-block-shape {fig=a2-inv-block-shape width=0.95}
(a) Ma trận của $T$ trong một cơ sở bắt đầu bằng một cơ sở của $U$. $m$ cột đầu là ảnh của $u_1, \dots, u_m$, nên chúng có các số không bên dưới khối $A$. (b) Trên mặt phẳng, $U$ là một đường thẳng gồm các vectơ riêng: $Tu$ ở lại trên $U$, còn $Tw = bu + dw$ rời khỏi đường thẳng của $w$.
:::

::: pitfall pit:inv-basis-order (Thứ tự của cơ sở là quan trọng)
Khối không nằm ở góc dưới bên trái chỉ khi cơ sở của $U$ đứng trước. Nếu nó đứng sau, các số không chuyển lên góc trên bên phải. Và một khối không ở góc dưới bên trái không nói gì về $W$: phần bù $W$ chỉ bất biến khi thêm vào đó $B = 0$.
:::

Khối $D$ cũng có một ý nghĩa: nó là ma trận của một toán tử trên không gian thương $V/U$ của Chương 2. Nhắc lại rằng $V/U$ là không gian các lớp kề $v + U$, và $v + U = v' + U$ đúng khi $v - v'$ thuộc $U$.

::: definition def:inv-quotient-operator (Toán tử thương)
Cho $U$ bất biến dưới $T$. **Toán tử thương** $T/U \colon V/U \to V/U$ được cho bởi $(T/U)(v + U) = Tv + U$.
:::

::: lean def:inv-quotient-operator
:::

Công thức không phụ thuộc vào cách chọn $v$ trong lớp kề của nó. Nếu $v + U = v' + U$ thì $v - v'$ thuộc $U$, nên $Tv - Tv' = T(v - v')$ thuộc $U$, và $Tv + U = Tv' + U$. Ở đây ta dùng việc $U$ bất biến. Toán tử $T/U$ tuyến tính vì $T$ tuyến tính.

::: proposition prop:inv-quotient-block (Khối của toán tử thương) {lean="none: Mathlib có toán tử thương theo một không gian con bất biến, nhưng không có ma trận của nó như một khối của ma trận của T"}
Cho $U$ bất biến dưới $T$, với @eq:inv-block. Các lớp kề $w_1 + U, \dots, w_{n-m} + U$ là một cơ sở của $V/U$, và $D$ là ma trận của $T/U$ trong cơ sở này.
:::

::: proof
Mỗi $v$ là $u + c_1 w_1 + \dots + c_{n-m} w_{n-m}$ với $u$ thuộc $U$, nên $v + U = c_1(w_1 + U) + \dots + c_{n-m}(w_{n-m} + U)$, và các lớp kề sinh ra không gian thương. Nếu $c_1(w_1 + U) + \dots + c_{n-m}(w_{n-m} + U) = 0 + U$ thì $c_1 w_1 + \dots + c_{n-m} w_{n-m}$ thuộc $U$, là một tổ hợp của $u_1, \dots, u_m$. Cơ sở $\mathcal{B}$ độc lập, nên mọi $c_l = 0$. Cột $j$ của ma trận cho $Tw_j = \sum_i b_{ij} u_i + \sum_l d_{lj} w_l$, nên $(T/U)(w_j + U) = \sum_l d_{lj} (w_l + U)$.
:::

Như vậy $A$ mô tả $T$ bên trong $U$, còn $D$ mô tả những gì $T$ làm với phần còn lại, khi ta bỏ qua phần trong $U$. Định thức của ma trận khối là tích của hai định thức.

::: lemma lem:inv-block-det (Định thức của một ma trận tam giác khối)
Cho $A$ cỡ $m \times m$ và $D$ cỡ $k \times k$. Khi đó
$$ \det \begin{bmatrix} A & B \\ 0 & D \end{bmatrix} = \det A \, \det D . $$
:::

::: proof
Quy nạp theo $m$. Gọi ma trận khối là $M$, và khai triển $\det M$ theo cột đầu tiên (A1, @prop:cofactor-expansion). Chỉ $m$ phần tử đầu $a_{11}, \dots, a_{m1}$ của cột này có thể khác không. Nếu ta bỏ hàng $i \leq m$ và cột $1$ của $M$, ta được ma trận khối với $A_{i1}$ ở vị trí của $A$, trong đó $A_{i1}$ là $A$ bỏ đi hàng $i$ và cột $1$. Với $m = 1$ đây là $D$, nên $\det M = a_{11} \det D$. Với $m > 1$, giả thiết quy nạp cho $\det D \det A_{i1}$ với mỗi $i$, và
$$ \det M = \sum_{i=1}^{m} (-1)^{i+1} a_{i1} \det A_{i1} \det D = \det A \, \det D . $$
Chứng minh chỉ dùng tổng và tích của các phần tử, nên bổ đề cũng đúng khi các phần tử là đa thức theo $x$.
:::

::: lean lem:inv-block-det
:::

::: corollary cor:inv-charpoly-factors (Đa thức đặc trưng phân tích thành tích)
Nếu $U$ bất biến dưới $T$, thì đa thức đặc trưng của $T$ là tích của các đa thức đặc trưng của $T|_U$ và của $T/U$.
:::

::: proof
Với @eq:inv-block, $xI - [T]_{\mathcal{B}}$ là tam giác khối với các khối chéo $xI - A$ và $xI - D$. Áp dụng @lem:inv-block-det, và dùng @prop:inv-quotient-block cho $D$.
:::

::: lean cor:inv-charpoly-factors
:::

Vậy các trị riêng của $T$, tính cả bội đại số, là các trị riêng của $T|_U$ cùng với các trị riêng của $T/U$. Trong ví dụ mở đầu, mặt phẳng $U$ cho $x^2 - 2x + 2$, và toán tử thương là ma trận cỡ $1 \times 1$ là $[2]$.

::: example ex:inv-quotient-small (Một toán tử thương trên mặt phẳng)
Cho $T$ có ma trận $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ trên $\mathbb{R}^2$, và cho $U$ là đường thẳng của vectơ riêng $u = (1, 1)$, với $Tu = 3u$. Lấy $w = (0, 1)$. Khi đó $Tw = (1, 2) = u + w$, nên trong cơ sở $u, w$
$$ [T]_{\mathcal{B}} = \begin{bmatrix} 3 & 1 \\ 0 & 1 \end{bmatrix} . $$
Toán tử thương nhân lớp kề $w + U$ với $1$, và đa thức đặc trưng là $(x - 3)(x - 1)$. Đường thẳng của $w$ không bất biến, vì $B = 1 \neq 0$. Đường thẳng của $(1, -1)$ là một phần bù bất biến.
:::

::: check chk:inv-block-triangular
Cho $A = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 3 & 0 \\ 4 & 5 & 6 \end{bmatrix}$. Mặt phẳng nào trong các mặt phẳng $\operatorname{span}(e_1, e_2)$, $\operatorname{span}(e_1, e_3)$ và $\operatorname{span}(e_2, e_3)$ bất biến dưới $A$? Dùng câu trả lời để tìm các trị riêng của $A$.
:::
