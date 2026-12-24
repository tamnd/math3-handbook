---
title: Lời giải
source: content/A2-advanced-linear-algebra/04-invariant-subspaces/solutions.md
source_hash: "e0a95266"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:inv-direct-sums
Không. Vectơ $(1, 1, 0)$ thuộc tổng của hai đường thẳng đầu, nên phép thử 3 không thỏa với $j = 3$. Phép thử 4 cũng không thỏa: ba đường thẳng cộng lại thành mặt phẳng $z = 0$, có số chiều $2$, không phải $3$. Mỗi cặp đường thẳng chỉ cắt nhau tại $0$, như trong @pit:inv-pairwise.
:::

::: answer chk:inv-projections
Có: $P^2 = \begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix} = P$. Ảnh của nó là đường thẳng qua $(1, 0)$, và hạt nhân của nó là đường thẳng qua $(1, -1)$, nên nó chiếu lên đường thẳng thứ nhất dọc theo đường thẳng thứ hai. Nó không trực giao, vì $P^{\mathsf T} \neq P$ (@prop:inv-orthogonal-case).
:::

::: answer chk:inv-invariant
$\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}(1, 1) = (3, 3)$, nên đường thẳng bất biến: $(1, 1)$ là một vectơ riêng. $\begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}(1, 1) = (3, 1)$ không nằm trên đường thẳng, nên đường thẳng không bất biến dưới ma trận thứ hai.
:::

::: answer chk:inv-block-triangular
$Ae_1 = (1, 0, 4)$, $Ae_2 = (2, 3, 5)$ và $Ae_3 = (0, 0, 6)$. Chỉ có $\operatorname{span}(e_1, e_3)$ bất biến. Trong cơ sở $e_1, e_3, e_2$, ma trận là $\begin{bmatrix} 1 & 0 & 2 \\ 4 & 6 & 5 \\ 0 & 0 & 3 \end{bmatrix}$. Khối $\begin{bmatrix} 1 & 0 \\ 4 & 6 \end{bmatrix}$ có các trị riêng $1$ và $6$, và toán tử thương có trị riêng $3$. Vậy các trị riêng của $A$ là $1$, $6$ và $3$.
:::

::: answer chk:inv-triangularization
Đa thức đặc trưng của nó là $x^2 + 1$, không tách thành các nhân tử bậc nhất trên $\mathbb{R}$. Vậy nó không tam giác hóa được trên $\mathbb{R}$, theo @thm:inv-triangularization. Trên $\mathbb{C}$ thì được, với $i$ và $-i$ trên đường chéo.
:::

::: answer chk:inv-commuting
Các không gian riêng của $S$ là các đường thẳng của $e_1$ và $e_2$. Nếu $ST = TS$, cả hai đường thẳng đều bất biến dưới $T$, nên $Te_1$ là một bội của $e_1$ và $Te_2$ là một bội của $e_2$: $T$ là ma trận chéo. Mỗi ma trận chéo $T$ đều giao hoán với $S$. Vậy câu trả lời là: các ma trận chéo.
:::

## Bài tập

::: solution exr:inv-direct-test
1. Trực tiếp: ba vectơ là các cột của một ma trận tam giác có định thức $1$, nên chúng là một cơ sở (phép thử 5).
2. Không trực tiếp: $\dim U + \dim W = 3 + 2 > 4$. Giao là đường thẳng qua $(0, 0, 1, 1)$, nên $(0, 0, 1, 1) = (0, 0, 1, 1) + 0 = 0 + (0, 0, 1, 1)$ tách được theo hai cách.
3. Trực tiếp: $1$, $x$ và $1 + x + x^2$ độc lập, nên chúng là một cơ sở của $\mathcal{P}_2$.
4. Trực tiếp: một ma trận có $A^{\mathsf T} = A$ và $A^{\mathsf T} = -A$ thì $A = -A$, nên $A = 0$. Tổng là toàn bộ không gian, vì $A = \tfrac{1}{2}(A + A^{\mathsf T}) + \tfrac{1}{2}(A - A^{\mathsf T})$.
:::

::: solution exr:inv-projection-along
1. $M = \begin{bmatrix} 1 & 1 \\ 2 & -1 \end{bmatrix}$ và $M^{-1} = \tfrac{1}{3}\begin{bmatrix} 1 & 1 \\ 2 & -1 \end{bmatrix}$. Theo @eq:inv-oblique, $P = \tfrac{1}{3}\begin{bmatrix} 1 & 1 \\ 2 & 2 \end{bmatrix}$. Khi đó $P(1, -1) = 0$, $P(1, 2) = (1, 2)$, và $P^2 = P$.
2. Viết $v = p + t(1, 0, 0)$ với $p$ thuộc mặt phẳng. Tổng các phần tử của $p$ bằng $0$, nên $t = v_1 + v_2 + v_3$, và $Pv = (-v_2 - v_3, v_2, v_3)$. Vậy $P = \begin{bmatrix} 0 & -1 & -1 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$.
:::

::: solution exr:inv-diagonal-invariant
1. $De_j = d_j e_j$ thuộc bao tuyến tính của $e_j$, nên bao tuyến tính của mọi tập con đều bất biến. Có $2^3 = 8$ tập con, từ tập rỗng (không gian con $\{0\}$) đến toàn bộ tập.
2. Một đường thẳng bất biến được sinh bởi một vectơ riêng (@prop:inv-eigen-line). Các trị riêng $1, 2, 3$ phân biệt, nên mỗi không gian riêng là một đường thẳng, và các đường thẳng bất biến là ba trục.
3. Không: $D(1, 1, 0) = (1, 2, 0)$ không thuộc mặt phẳng $x = y$.
4. Cho $U$ bất biến. Chứng minh của @lem:inv-restriction-diagonalizable chỉ ra rằng $U = (U \cap E_1) \oplus (U \cap E_2) \oplus (U \cap E_3)$, trong đó $E_j$ là trục của $e_j$. Mỗi $U \cap E_j$ là $\{0\}$ hoặc cả trục, nên $U$ là bao tuyến tính của một tập con của $\{e_1, e_2, e_3\}$.
:::

::: solution exr:inv-check-invariant
$Ae_1 = 2e_1$, nên $\operatorname{span}(e_1)$ bất biến với thu hẹp $[2]$. $Ae_2 = (1, 2, 0)$ không phải là một bội của $e_2$, nên $\operatorname{span}(e_2)$ không bất biến. $\operatorname{span}(e_1, e_2)$ bất biến, với thu hẹp $\begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$. $Ae_3 = 3e_3$, nên $\operatorname{span}(e_3)$ bất biến với thu hẹp $[3]$. $A(1, 0, 1) = (2, 0, 3)$ không phải là một bội của $(1, 0, 1)$, nên $\operatorname{span}(e_1 + e_3)$ không bất biến.
:::

::: solution exr:inv-rotation
1. Ma trận của $R$ là chéo khối, với khối quay trên mặt phẳng $xy$ và $1$ trên trục $z$. Đa thức đặc trưng của nó là $(x - 1)(x^2 - 2x\cos\theta + 1)$. Nhân tử bậc hai có biệt thức $4\cos^2\theta - 4 < 0$, nên $1$ là trị riêng thực duy nhất. Không gian riêng của nó là $L$, vì $R - I$ có hạng $2$.
2. Theo phần 1 và @prop:inv-eigen-line, đường thẳng bất biến duy nhất là $L$. Mặt phẳng $L^\perp$ bất biến theo @ex:inv-rotations. Cho $U$ là một mặt phẳng bất biến với $U \neq L^\perp$. Hai mặt phẳng khác nhau qua $0$ trong $\mathbb{R}^3$ cắt nhau theo một đường thẳng, nên $U \cap L^\perp$ là một đường thẳng, bất biến theo @prop:inv-sum-intersection. Khi đó nó là $L$, nhưng $L$ không nằm trong $L^\perp$. Vậy không có $U$ như vậy.
3. Với $\theta = \pi$, $R = \operatorname{diag}(-1, -1, 1)$. Mỗi đường thẳng của mặt phẳng $xy$ là một đường thẳng riêng ứng với $-1$, nên có nhiều không gian con bất biến hơn hẳn: mỗi đường thẳng của $L^\perp$, $L$, mỗi mặt phẳng chứa $L$, và $L^\perp$.
:::

::: solution exr:inv-derivative
Mỗi $\mathcal{P}_k$ bất biến theo @ex:inv-derivative. Cho $U \neq \{0\}$ bất biến, và cho $p$ là một đa thức của $U$ có bậc lớn nhất $k$. Khi đó $p, Dp, \dots, D^k p$ thuộc $U$, với các bậc $k, k - 1, \dots, 0$. Các đa thức có bậc khác nhau thì độc lập, nên $k + 1$ đa thức này là một cơ sở của $\mathcal{P}_k$, và $\mathcal{P}_k \subseteq U$. Mỗi đa thức của $U$ có bậc nhiều nhất là $k$, nên $U \subseteq \mathcal{P}_k$. Do đó $U = \mathcal{P}_k$.
:::

::: solution exr:inv-shift
1. $La = \lambda a$ nghĩa là $a_{k+1} = \lambda a_k$ với mọi $k$, nên $a = a_0(1, \lambda, \lambda^2, \dots)$. Mỗi $\lambda$ là một trị riêng, với các vectơ riêng là các cấp số nhân.
2. Nếu $a$ thỏa quy tắc thì $La$ cũng vậy, vì quy tắc cho $La$ tại $k$ là quy tắc cho $a$ tại $k + 1$. Tổng và bội giữ nguyên quy tắc, nên $U$ là một không gian con. Một dãy của $U$ được xác định bởi $a_0$ và $a_1$, nên $a \mapsto (a_0, a_1)$ là một đẳng cấu từ $U$ đến $\mathbb{R}^2$, và $\dim U = 2$.
3. $Lf = (0, 1, 1, 2, \dots) = g$ và $Lg = (1, 1, 2, 3, \dots) = f + g$. Vậy $[L|_U] = \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$, với đa thức đặc trưng $x^2 - x - 1$ và các trị riêng $\tfrac{1}{2}(1 \pm \sqrt{5})$.
:::

::: solution exr:inv-quotient-matrix
1. Cột đầu là $e_1$, nên $U$ bất biến, và theo @prop:inv-quotient-block ma trận của $A/U$ là $\begin{bmatrix} 4 & 5 \\ 6 & 7 \end{bmatrix}$. Theo @cor:inv-charpoly-factors, $\chi_A = (x - 1)(x^2 - 11x - 2)$.
2. $A(1, 1, 1) = (2, 2, 2)$, nên $U$ bất biến, với trị riêng $2$. Trong cơ sở $(1, 1, 1), e_2, e_3$: $Ae_2 = (1, 0, 1) = (1, 1, 1) - e_2$ và $Ae_3 = (1, 1, 0) = (1, 1, 1) - e_3$. Vậy ma trận của $A/U$ là $-I$, và các trị riêng của $A$ là $2$, $-1$ và $-1$.
:::

::: solution exr:inv-projection-eigen
1. Nếu $Pv = \lambda v$ với $v \neq 0$ thì $\lambda v = Pv = P^2 v = \lambda^2 v$, nên $\lambda^2 = \lambda$ và $\lambda$ là $0$ hoặc $1$.
2. Theo @thm:inv-projection-correspondence, $V = \operatorname{im} P \oplus \ker P$. Mỗi vectơ khác không của $\operatorname{im} P$ là một vectơ riêng ứng với $1$, và mỗi vectơ khác không của $\ker P$ là một vectơ riêng ứng với $0$. Một cơ sở của $\operatorname{im} P$ theo sau là một cơ sở của $\ker P$ cho ma trận $\operatorname{diag}(1, \dots, 1, 0, \dots, 0)$, với $r = \operatorname{rank} P$ số một.
3. Các ma trận đồng dạng có cùng vết, và vết của ma trận chéo là $r$.
:::

::: solution exr:inv-compute-oblique
1. Bốn vectơ độc lập, và chương trình trả về
$$ P = \frac{1}{2}\begin{bmatrix} 1 & -1 & 1 & 1 \\ -1 & 1 & 1 & 1 \\ 1 & -1 & 1 & 1 \\ -1 & 1 & 1 & 1 \end{bmatrix} . $$
Các cột của $W$ đi đến $0$, các cột của $U$ đi đến chính chúng, $P^2 = P$, và vết bằng $2 = \dim U$.
2. Không: $p_{14} = \tfrac{1}{2}$ và $p_{41} = -\tfrac{1}{2}$, nên $P^{\mathsf T} \neq P$.
3. Bây giờ $(1, 0, 1, 0) + (0, 1, 0, 1) = (1, 1, 0, 0) + (0, 0, 1, 1)$, nên $U \cap W$ chứa $(1, 1, 1, 1)$. Ma trận $M$ suy biến, và hàm trả về lỗi `ErrNotComplement`.
:::

::: solution exr:inv-lean-kernel
Nếu $Tu = 0$ thì $T(Su) = S(Tu) = 0$, nên $Su$ thuộc $\ker T$. Nếu $v = Tx$ thì $Sv = STx = T(Sx)$ thuộc $\operatorname{im} T$. Để có ví dụ, cho $T = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$, với $\ker T = \operatorname{span}(e_2)$, và $S = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. Khi đó $Se_2 = e_1$ không thuộc $\ker T$. Ở đây $ST = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix} \neq TS = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$.
:::

::: hint exr:inv-projection-family
Nhân $P_1 + \dots + P_k = I$ với $P_j$ để được $P_j^2 = P_j$. Mỗi $v$ bằng $P_1 v + \dots + P_k v$, nên các ảnh sinh ra $V$. Nếu $v_1 + \dots + v_k = 0$ với $v_i = P_i x_i$, hãy áp dụng $P_j$: mọi số hạng trừ $P_j v_j = v_j$ đều triệt tiêu. Sau đó dùng phép thử 2 của @thm:inv-direct-sum-many.
:::

::: hint exr:inv-real-odd
1. Đa thức đặc trưng có bậc lẻ và hệ số thực, nên nó nhận giá trị của cả hai dấu và có một nghiệm thực. 2. Vectơ riêng là $(1, \omega^2, \omega)$. Phần thực và phần ảo của nó là $(1, -\tfrac{1}{2}, -\tfrac{1}{2})$ và $(0, -\tfrac{\sqrt{3}}{2}, \tfrac{\sqrt{3}}{2})$. Chúng sinh ra mặt phẳng $x + y + z = 0$.
:::

::: hint exr:inv-quotient-diagonalizable
1. Theo chứng minh của @lem:inv-restriction-diagonalizable, $U = (U \cap E_1) \oplus \dots \oplus (U \cap E_r)$. Chọn một phần bù $W_l$ của $U \cap E_l$ bên trong $E_l$, và đặt $W = W_1 \oplus \dots \oplus W_r$. 2. Các lớp kề của một cơ sở gồm các vectơ riêng của $W$ là một cơ sở của $V/U$ gồm các vectơ riêng của $T/U$. 3. Dùng ma trận cỡ $3 \times 3$ có các số một ngay phía trên đường chéo và các số không ở mọi chỗ khác, với $U = \operatorname{span}(e_1)$.
:::

::: hint exr:inv-triangularize-3
$\chi_A = (x - 2)^3$, và $A - 2I$ có hạng $1$. Không gian riêng là mặt phẳng $x = y$, sinh bởi $e_3$ và $(1, 1, 0)$. Với $Q = [\,e_3 \;\; (1, 1, 0) \;\; e_1\,]$, ta được $Q^{-1} A Q = \begin{bmatrix} 2 & 0 & 1 \\ 0 & 2 & -1 \\ 0 & 0 & 2 \end{bmatrix}$.
:::

::: hint exr:inv-commuting-projections
$(PQ)^2 = PQPQ = P^2 Q^2 = PQ$. Với hạt nhân, hãy viết $v = (v - Qv) + Qv$. Để có ví dụ, lấy $P = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ và phép chiếu trực giao $Q$ lên đường thẳng qua $(1, 1)$.
:::

::: hint exr:inv-common-eigenvector-family
Các toán tử của $\mathcal{F}$ sinh ra một không gian con của không gian mọi toán tử, là không gian có số chiều hữu hạn. Lấy một cơ sở $T_1, \dots, T_r$ của bao tuyến tính này từ $\mathcal{F}$. Một vectơ riêng chung của $T_1, \dots, T_r$ là một vectơ riêng chung của mỗi tổ hợp. Hãy tìm nó bằng quy nạp theo $r$: một không gian riêng của $T_1$ bất biến dưới $T_2, \dots, T_r$, và chúng giao hoán trên đó. Với cơ sở tam giác, hãy lặp lại chứng minh của @prop:inv-simultaneous-triangular.
:::

::: hint exr:inv-nilpotent-chain
Cho $U \neq \{0\}$ bất biến. Trong các vectơ khác không của $U$, chọn $u$ có phần tử khác không đầu tiên ở vị trí $p$ nhỏ nhất. Khi đó $u, Su, \dots, S^{n-p} u$ có phần tử khác không đầu tiên ở các vị trí $p, p + 1, \dots, n$, nên chúng độc lập và sinh ra $V_{n-p+1}$. Theo cách chọn $p$, $U \subseteq V_{n-p+1}$. Với $\operatorname{diag}(0, 0, 1)$, hãy lấy các đường thẳng của $e_1$ và $e_3$.
:::
