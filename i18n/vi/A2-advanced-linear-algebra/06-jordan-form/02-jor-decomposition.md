---
title: Phân tích thành các không gian riêng suy rộng
source: content/A2-advanced-linear-algebra/06-jordan-form/02-jor-decomposition.md
source_hash: "e11bb758"
translator: agent
reviewed_by: ""
---

Một toán tử chéo hóa được khi các không gian riêng của nó lấp đầy không gian. Nói chung chúng không lấp đầy, nhưng các không gian riêng suy rộng thì có, ngay khi đa thức đặc trưng tách thành các nhân tử bậc $1$. Trên $\mathbb{C}$ nó luôn tách được, theo định lý cơ bản của đại số.

::: theorem thm:jor-decomposition (Phân tích thành các không gian riêng suy rộng) {lean="none: Mathlib có tổng trực tiếp của các không gian riêng suy rộng, nhưng không có số chiều a_i của chúng hay đa thức đặc trưng của các thu hẹp"}
Giả sử đa thức đặc trưng của $T$ tách thành các nhân tử bậc nhất trên $F$:
$$ \chi_T = (x - \lambda_1)^{a_1} \cdots (x - \lambda_k)^{a_k}, $$
với $\lambda_1, \dots, \lambda_k$ phân biệt. Khi đó
$$ V = G_{\lambda_1}(T) \oplus \cdots \oplus G_{\lambda_k}(T). $$
Mỗi $G_{\lambda_i}$ bất biến dưới $T$ và có số chiều $a_i$, và thu hẹp của $T$ lên nó có đa thức đặc trưng $(x - \lambda_i)^{a_i}$.
:::

::: proof
Theo định lý Cayley-Hamilton (@thm:minp-cayley-hamilton), $m_T$ chia hết $\chi_T$, và cả hai đều có các trị riêng của $T$ làm nghiệm (@thm:minp-minimal-polynomial). Vậy $m_T = (x - \lambda_1)^{e_1} \cdots (x - \lambda_k)^{e_k}$ với $1 \leq e_i \leq a_i$. Phân tích nguyên sơ (@thm:minp-primary-decomposition) cho
$$ V = K_1 \oplus \cdots \oplus K_k, \qquad K_i = \ker (T - \lambda_i)^{e_i}, $$
với mỗi $K_i$ bất biến dưới $T$.

Ta chứng tỏ $K_i = G_{\lambda_i}$. Mọi vectơ bị $(T - \lambda_i)^{e_i}$ triệt tiêu đều nằm trong $G_{\lambda_i}$, nên $K_i \subseteq G_{\lambda_i}$. Cho $v$ thuộc $G_{\lambda_i}$, và viết $v = v_1 + \dots + v_k$ với $v_j$ thuộc $K_j$. Khi đó $0 = (T - \lambda_i)^n v = \sum_j (T - \lambda_i)^n v_j$, và số hạng thứ $j$ nằm trong không gian con bất biến $K_j$. Tổng là trực tiếp, nên $(T - \lambda_i)^n v_j = 0$ với mọi $j$. Với $j \neq i$, $v_j$ nằm trong $K_j \subseteq G_{\lambda_j}$, nơi $T - \lambda_i$ khả nghịch (@prop:jor-generalized-invariant). Vậy $v_j = 0$ với $j \neq i$, và $v = v_i$ nằm trong $K_i$.

Về số chiều, đặt $d_i = \dim G_{\lambda_i}$, và lấy một cơ sở của $V$ ghép từ các cơ sở của các $G_{\lambda_i}$. Ma trận của $T$ là chéo khối, với ma trận $A_i$ của $T|_{G_{\lambda_i}}$ ở khối thứ $i$. Vậy $\chi_T = \chi_{A_1} \cdots \chi_{A_k}$. Mỗi $\chi_{A_i}$ chia hết $\chi_T$, nên nó tách thành các nhân tử bậc nhất, và các nghiệm của nó là trị riêng của $T|_{G_{\lambda_i}}$. Theo phần 3 của @prop:jor-generalized-invariant, trị riêng duy nhất ở đó là $\lambda_i$. Vậy $\chi_{A_i} = (x - \lambda_i)^{d_i}$, và sự phân tích duy nhất (@prop:minp-unique-factorization) cho $d_i = a_i$.
:::

Vậy số chiều của $G_\lambda$ là bội đại số của $\lambda$, và số chiều của $E_\lambda \subseteq G_\lambda$ là bội hình học của nó. Hai số này bằng nhau với mọi $\lambda$ đúng khi $G_\lambda = E_\lambda$ với mọi $\lambda$, tức là khi $T$ chéo hóa được. Chứng minh cũng cho thấy số mũ $e_i$ của $x - \lambda_i$ trong $m_T$ là số $k$ nhỏ nhất với $\ker (T - \lambda_i)^k = G_{\lambda_i}$: điểm mà dãy hạt nhân trong @lem:jor-kernel-chain dừng lại.

::: example ex:jor-decomposition (Phân tích cho một ma trận cỡ 3 nhân 3)
Với $B$ của @ex:jor-three, $\chi_B = (x - 3)^2 (x - 2)$. Mặt phẳng $G_3$, $z = x$, có số chiều $2$, và đường thẳng $G_2$ của $e_3$ có số chiều $1$, đúng như định lý nói. Hai không gian cùng nhau cho $\mathbb{R}^3$: chẳng hạn $(1, 0, 0) = (1, 0, 1) + (0, 0, -1)$, với vectơ thứ nhất thuộc $G_3$ và vectơ thứ hai thuộc $G_2$. Các số mũ của $m_B = (x - 3)^2 (x - 2)$ là các bước mà tại đó các hạt nhân dừng lại: $\ker (B - 3I)^2 = G_3$ và $\ker (B - 2I) = G_2$. @fig:jor-generalized-spaces vẽ mặt phẳng và đường thẳng này.
:::

::: figure fig:jor-generalized-spaces {fig=a2-jor-generalized-spaces width=0.7}
Các không gian riêng suy rộng của $B$ trong @ex:jor-three. Mặt phẳng $G_3$ ($z = x$) chứa đường thẳng riêng của $(1, 0, 1)$ và vectơ $e_2$, mà $B - 3I$ biến thành $(1, 0, 1)$. Đường thẳng $G_2$ là trục của $e_3$. Vectơ $(1, 0, 0)$ tách thành $(1, 0, 1)$ trong mặt phẳng và $(0, 0, -1)$ trên đường thẳng.
:::

Các phép chiếu lên các $G_{\lambda_i}$ dọc theo các không gian còn lại là các đa thức của $T$, như trong Chương 5. Chúng lại cho phân tích Jordan-Chevalley: $S = \sum_i \lambda_i E_i$ chéo hóa được, $N = T - S$ lũy linh, và $S N = N S$ (@thm:minp-jordan-chevalley). Dạng Jordan, trong hai mục tiếp theo, tìm một cơ sở trong đó $N$ có hình dạng đơn giản.

::: pitfall pit:jor-split (Đa thức đặc trưng phải tách được)
Trên $\mathbb{R}$, phép quay $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ có $\chi_R = x^2 + 1$ và không có trị riêng thực. Mỗi $G_\lambda(R)$ với $\lambda$ thực là $\{0\}$, và chúng không lấp đầy $\mathbb{R}^2$. Trên $\mathbb{C}$ định lý áp dụng được, với $G_i$ và $G_{-i}$. Mục 6.7 đưa ra một dạng thực giữ nguyên các số thực.
:::

::: check chk:jor-decomposition
Cho $A = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 4 \end{bmatrix}$. Tìm $G_1$ và $G_4$, và tách $(1, 1, 1)$ thành các phần của nó trong $G_1$ và $G_4$.
:::
