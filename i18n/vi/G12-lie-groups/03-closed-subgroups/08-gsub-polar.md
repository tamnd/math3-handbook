---
title: "Phân tích cực của một nhóm ma trận"
source: content/G12-lie-groups/03-closed-subgroups/08-gsub-polar.md
source_hash: "c6540009"
translator: agent
reviewed_by: ""
---

A2 viết mỗi ma trận khả nghịch theo đúng một cách thành $A = UP$ với $U$ unita và $P$ xác định dương (@thm:spec-polar). Với nhiều nhóm ma trận, cả hai nhân tử ở lại trong nhóm. Khi đó tôpô của nhóm là tôpô của một nhóm compact.

::: theorem thm:gsub-polar (Phân tích cực của một nhóm ma trận) {lean="none: Mathlib không có phân tích cực của các ma trận"}
Cho $S$ là một tập các đa thức với hệ số thực theo các phần thực và phần ảo của các phần tử của một ma trận $n \times n$. Giả sử rằng $G = \{ A \in GL(n, \mathbb{C}) : p(A) = 0 \text{ với mọi } p \in S \}$ là một nhóm, và $A^* \in G$ với mỗi $A \in G$. Cho
$$ K = G \cap U(n) , \qquad \mathfrak{p} = \{ X \in \mathfrak{g} : X^* = X \} . $$ {#eq:gsub-kp}

1. Ánh xạ $K \times \mathfrak{p} \to G$, $(k, X) \mapsto k \, e^X$, là một vi phôi.
2. $K$ là một nhóm con compact, và không nhóm con nào lớn hơn của $G$ là compact. Đại số Lie $\mathfrak{k}$ của nó gồm các $X \in \mathfrak{g}$ với $X^* = -X$, và $\mathfrak{g} = \mathfrak{k} \oplus \mathfrak{p}$.
:::

::: proof
$G$ đóng trong $GL(n, \mathbb{C})$, nên nó là một nhóm Lie. Cho $\operatorname{Herm}(n)$ là không gian vectơ thực gồm các ma trận Hermite.

*Bước 1: $G = GL(n, \mathbb{C})$.* Một ma trận Hermite $X$ là $V\operatorname{diag}(a_1, \dots, a_n)V^{-1}$ với $V$ unita và $a_i$ thực. Vậy $e^X$ xác định dương, và mỗi $P$ xác định dương là $e^X$ với đúng một ma trận Hermite $X$. Vi phân của $X \mapsto e^X$ tại $X$ đưa $Y$ đến
$$ \int_0^1 e^{uX} \, Y \, e^{(1-u)X} \, du , $$
như ta thấy bằng cách lấy tích phân đạo hàm của $e^{(1-u)X}e^{u(X + sY)}$ theo $u$, chia cho $s$ và cho $s \to 0$. Trong cơ sở gồm các cột của $V$, nó nhân phần tử $Y_{ij}$ với $\int_0^1 e^{ua_i + (1-u)a_j} \, du > 0$. Vậy nó là đơn ánh. Do đó $X \mapsto e^X$ là một vi phôi từ $\operatorname{Herm}(n)$ lên tập mở các ma trận xác định dương trong $\operatorname{Herm}(n)$. Ánh xạ $(U, X) \mapsto Ue^X$ là một song ánh $U(n) \times \operatorname{Herm}(n) \to GL(n, \mathbb{C})$ theo @thm:spec-polar. Nghịch đảo của nó trơn: từ $A = Ue^X$ ta được $A^*A = e^{2X}$, nên $X$ là một hàm trơn của $A$, và $U = Ae^{-X}$.

*Bước 2: $e^{2X} \in G$ kéo theo $e^{sX} \in G$ với mọi $s$ thực.* Cho $X$ là Hermite, với $V$ và $a_i$ như trên. Với $p \in S$, các phần tử của $e^{2sX} = V\operatorname{diag}(e^{2sa_i})V^{-1}$ là các tổ hợp tuyến tính của các $e^{2sa_i}$, và do đó
$$ p(e^{2sX}) = \sum_j c_j e^{b_js} $$ {#eq:gsub-exp-poly}
với các số thực khác nhau $b_1 > b_2 > \cdots$ và $c_j$ thực. Nếu $e^{2X} \in G$ thì $e^{2sX} \in G$ với $s = 1, 2, 3, \dots$, và tổng bằng $0$ với các $s$ này. Chia cho $e^{b_1s}$ và cho $s \to \infty$ trong các số nguyên: $c_1 = 0$. Theo cùng cách, mọi $c_j$ bằng $0$. Vậy $p(e^{2sX}) = 0$ với mọi $s$ thực.

*Bước 3: thu hẹp lên $G$.* Cho $A = Ue^X \in G$ với $U$ unita và $X$ Hermite. Khi đó $e^{2X} = A^*A \in G$. Theo Bước 2, $e^{sX} \in G$ với mọi $s$. Vậy $X \in \mathfrak{g}$, do đó $X \in \mathfrak{p}$, và $U = Ae^{-X} \in K$. Vậy vi phôi của Bước 1 đưa đa tạp con đóng $K \times \mathfrak{p}$ lên đa tạp con đóng $G$. Nó trơn theo cả hai chiều với tư cách một ánh xạ giữa chúng (@thm:sie-immersed-smooth). Đó là phần 1.

*Bước 4: phần 2.* $K$ đóng và bị chặn, nên nó compact. Đại số Lie của nó là $\mathfrak{g} \cap \mathfrak{u}(n)$. Không gian $\mathfrak{g}$ đóng đối với $X \mapsto X^*$, vì $e^{tX^*} = (e^{tX})^*$. Vậy $X = \frac12(X - X^*) + \frac12(X + X^*)$ cho $\mathfrak{g} = \mathfrak{k} \oplus \mathfrak{p}$. Cho $L \supseteq K$ là một nhóm con compact của $G$ và $ke^X \in L$ với $k \in K$, $X \in \mathfrak{p}$. Khi đó $e^X \in L$, và $e^{mX} \in L$ với mọi số nguyên $m$. Nếu $X$ có một trị riêng $a \ne 0$ thì các trị riêng $e^{ma}$ sẽ không bị chặn. Vậy $X = 0$, và $L = K$.
:::

Ta gọi $A = ke^X$ là **phân tích cực của nhóm ma trận**. Nhóm $K$ là một nhóm con compact tối đại. Không gian $\mathfrak{p}$ là một không gian vectơ, nên nó co được về $0$. Theo @thm:fgrp-homotopy-invariance, các nhóm $G$ và $K$ có cùng các thành phần và cùng nhóm cơ bản.

**Các giả thiết.** Với $GL(n, \mathbb{C})$, lấy $S = \emptyset$. Điều kiện $\det A \ne 0$ không phải là một phương trình đa thức, nhưng định lý chỉ thử các đa thức trên các ma trận khả nghịch. Với $GL(n, \mathbb{R})$, tập $S$ chứa các phần ảo của các phần tử. Nếu $A^{\mathsf{T}}I_{p,q}A = I_{p,q}$ thì lấy nghịch đảo cho $AI_{p,q}A^{\mathsf{T}} = I_{p,q}$. Vậy $O(p, q)$ đóng đối với $A \mapsto A^{\mathsf{T}}$. Với $Sp(2n, \mathbb{R})$, cách làm đó cũng dùng được, với $J_n^{-1} = -J_n$.

::: example ex:gsub-polar-hypotheses (Các nhóm mà kết luận không đúng)
Nhóm $\{ 2^mI : m \in \mathbb{Z} \}$ đóng và ổn định dưới $A \mapsto A^*$. Nó không được cho bởi các phương trình đa thức. Ở đây $K = \{I\}$ và $\mathfrak{p} = 0$, nên $K \times \mathfrak{p}$ là một điểm và kết luận không đúng.

Nhóm các ma trận $\begin{pmatrix} 1 & x \\ 0 & 1 \end{pmatrix}$ với $x \in \mathbb{R}$ được cho bởi các phương trình đa thức, nhưng nó không ổn định dưới $A \mapsto A^*$. Lại có $K = \{I\}$ và $\mathfrak{p} = 0$.
:::

| $G$ | $K$ | $\dim \mathfrak{p}$ |
| --- | --- | --- |
| $GL(n, \mathbb{C})$ | $U(n)$ | $n^2$ |
| $SL(n, \mathbb{C})$ | $SU(n)$ | $n^2 - 1$ |
| $GL(n, \mathbb{R})$ | $O(n)$ | $n(n + 1)/2$ |
| $SL(n, \mathbb{R})$ | $SO(n)$ | $n(n + 1)/2 - 1$ |
| $O(p, q)$ | $O(p) \times O(q)$ | $pq$ |

::: corollary cor:gsub-components (Các thành phần và các nhóm cơ bản) {lean="none: chứng minh cần phân tích cực của một nhóm ma trận, mà Mathlib không có"}
1. Cho $p, q \ge 1$. Khi đó $O(p, q)$ có $4$ thành phần và $SO(p, q)$ có $2$ thành phần.
2. $SL(2, \mathbb{R})$ vi phôi với $S^1 \times \mathbb{R}^2$, và $\pi_1(SL(2, \mathbb{R})) \cong \mathbb{Z}$.
:::

::: proof
1\. Cho $A \in O(p, q) \cap O(p + q)$. Từ $A^{\mathsf{T}}I_{p,q}A = I_{p,q}$ và $A^{\mathsf{T}} = A^{-1}$, ta được $I_{p,q}A = AI_{p,q}$. Vậy $A = \operatorname{diag}(B, C)$ với $B \in O(p)$ và $C \in O(q)$, và mỗi ma trận như vậy nằm trong $K$. Mỗi nhóm $O(p)$ và $O(q)$ có hai thành phần, xác định bởi định thức. Vậy $O(p) \times O(q)$ có bốn thành phần, và nhóm con với $\det B\det C = 1$ có hai thành phần.

2\. $K = SO(2)$ là một đường tròn, và $\mathfrak{p}$ là không gian các ma trận đối xứng $2 \times 2$ có vết $0$, có số chiều $2$ (@fig:gsub-polar).
:::

::: figure fig:gsub-polar {fig=g12-gsub-polar width=1.0}
$SL(2, \mathbb{R})$ là tích của một đường tròn và một đĩa. (a) Ma trận $R(\theta)e^X$ là điểm có góc $\theta$ và có $X \in \mathfrak{p}$ được vẽ trong đĩa. Mặt phẳng $\mathfrak{p}$ được co lại thành một đĩa mở, nên biên không nằm trong nhóm. Đường tròn ở giữa là $K = SO(2)$. (b) Một đĩa: $\mathfrak{p}$ với các tọa độ $x, y$ của $X = \begin{pmatrix} x & y \\ y & -x \end{pmatrix}$, và các đường cong $\operatorname{tr} e^X = 2\cosh\sqrt{x^2 + y^2} = 3$, $6$ và $12$.
:::

::: example ex:gsub-lorentz (Nhóm Lorentz)
$SO(1, 3)$ có $2$ thành phần. Nhóm con compact tối đại của nó là $S(O(1) \times O(3))$, nhóm các ma trận $\operatorname{diag}(\varepsilon, B)$ với $B \in O(3)$ và $\varepsilon = \det B = \pm 1$. Vậy $B \mapsto \operatorname{diag}(\det B, B)$ là một đẳng cấu từ $O(3)$ lên nó. Với $B = -I$, phần tử đó là $-I$, nó đảo ngược thời gian và không gian. Thành phần đơn vị của $SO(1, 3)$ có nhóm cơ bản của $SO(3)$, tức là $\mathbb{Z}/2$. Không gian $\mathfrak{p}$ có số chiều $3$. Nó gồm các phần tử sinh của các phép tăng tốc, một phần tử cho mỗi hướng.
:::

::: check chk:gsub-polar
1. Tìm phân tích cực của $\begin{pmatrix} 0 & 2 \\ 2 & 0 \end{pmatrix}$ trong $GL(2, \mathbb{R})$.
2. Chứng minh rằng $SL(n, \mathbb{C})$ đơn liên.
3. Nhóm compact nào có cùng nhóm cơ bản với $U(1, 1)$? Tìm $\pi_1(U(1, 1))$.
:::
