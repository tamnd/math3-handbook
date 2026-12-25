---
title: Thay toán tử vào đa thức
source: content/A2-advanced-linear-algebra/05-polynomials-of-operators/02-minp-evaluation.md
source_hash: "3896752f"
translator: agent
reviewed_by: ""
---

Từ đây, $V$ là một không gian vectơ trên $F$ có số chiều hữu hạn $n \geq 1$, và $T$ là một toán tử trên $V$. Ta có thể cộng các toán tử, nhân chúng với vô hướng và hợp thành chúng. Vậy ta có thể thay $T$ vào một đa thức.

::: definition def:minp-evaluation (Đa thức của một toán tử)
Cho $p(x) = a_0 + a_1 x + \dots + a_m x^m$ là một đa thức trên $F$. Toán tử
$$ p(T) = a_0 I + a_1 T + a_2 T^2 + \dots + a_m T^m $$
là **đa thức của toán tử** $T$ cho bởi $p$. Ở đây $T^k$ là $T$ hợp thành với chính nó $k$ lần, và $T^0 = I$. Với một ma trận $A$ cỡ $n \times n$, ma trận $p(A)$ được định nghĩa theo cùng cách.
:::

::: lean def:minp-evaluation
:::

Hạng tử tự do trở thành $a_0 I$, chứ không phải $a_0$. Với $p(x) = x^2 - 5x - 2$ và ma trận $A$ của phần mở đầu, $p(A) = A^2 - 5A - 2I = 0$. Nếu $[T]$ là ma trận của $T$ trong một cơ sở thì $p(T)$ có ma trận $p([T])$, vì tổng, bội vô hướng và tích của các toán tử chuyển thành cùng các phép toán trên ma trận của chúng.

::: proposition prop:minp-evaluation (Phép thay giữ tổng và tích)
Với các đa thức $p$ và $q$ trên $F$ và một vô hướng $c$:
$$ (p + q)(T) = p(T) + q(T), \qquad (cp)(T) = c\,p(T), \qquad (pq)(T) = p(T)\,q(T). $$
Nói riêng, $p(T)$ và $q(T)$ giao hoán.
:::

::: proof
Hai quy tắc đầu đúng vì các hệ số của $p + q$ và $cp$ là $a_i + b_i$ và $c a_i$. Với tích, cả hai vế đều tuyến tính theo $p$ và theo $q$ nhờ hai quy tắc đầu. Vậy chỉ cần kiểm tra với $p = x^i$ và $q = x^j$, khi đó cả hai vế đều bằng $T^{i+j}$. Vì $pq = qp$, ta được $p(T) q(T) = (pq)(T) = (qp)(T) = q(T) p(T)$.
:::

::: lean prop:minp-evaluation
:::

Mệnh đề cho phép ta phân tích thành nhân tử. Chẳng hạn $T^2 - 5T + 6I = (T - 2I)(T - 3I) = (T - 3I)(T - 2I)$, như với các số. Nhưng nói chung các toán tử không giao hoán: $p(S, T)$ với hai toán tử $S$ và $T$ không có các quy tắc như vậy. Chứng minh chỉ dùng các lũy thừa của một toán tử, và chúng giao hoán với nhau.

::: corollary cor:minp-kernel-invariant (Hạt nhân của các đa thức của T)
Với mỗi đa thức $p$, các không gian con $\ker p(T)$ và $\operatorname{im} p(T)$ bất biến dưới $T$, và dưới mọi toán tử giao hoán với $T$.
:::

::: proof
Nếu $ST = TS$ thì $S$ giao hoán với mọi lũy thừa của $T$, nên với $p(T)$. Theo Chương 4 (@prop:inv-commuting-eigenspaces), một toán tử giữ hạt nhân và ảnh của mọi toán tử giao hoán với nó.
:::

::: lean cor:minp-kernel-invariant
:::

Không gian riêng $E_\lambda = \ker(T - \lambda I)$ là trường hợp $p = x - \lambda$. Phần lớn các không gian con bất biến trong phần này của sách là hạt nhân của các đa thức của $T$.

## Vectơ riêng và đa thức

Trên một vectơ riêng, một đa thức của $T$ tác động như một số.

::: proposition prop:minp-eigen-poly (Đa thức trên vectơ riêng)
Nếu $Tv = \lambda v$ thì $p(T)v = p(\lambda) v$ với mọi đa thức $p$.
:::

::: proof
Bằng quy nạp, $T^k v = \lambda^k v$: $T^{k+1} v = T(\lambda^k v) = \lambda^k Tv = \lambda^{k+1} v$. Khi đó $p(T)v = \sum a_k T^k v = \sum a_k \lambda^k v = p(\lambda) v$.
:::

::: lean prop:minp-eigen-poly
:::

Vậy nếu $T$ có một cơ sở gồm các vectơ riêng $v_1, \dots, v_n$ với các trị riêng $\lambda_1, \dots, \lambda_n$, thì $p(T)$ có cùng các vectơ riêng, với các trị riêng $p(\lambda_1), \dots, p(\lambda_n)$ (@fig:minp-functional-calculus). Dưới dạng ma trận, $A = SDS^{-1}$ với $D$ chéo cho
$$ p(A) = S\,p(D)\,S^{-1}, \qquad p(D) = \operatorname{diag}(p(\lambda_1), \dots, p(\lambda_n)). $$
Đẳng thức thứ nhất đúng với mọi $S$ khả nghịch và mọi $D$, vì $(SDS^{-1})^k = SD^kS^{-1}$.

::: figure fig:minp-functional-calculus {fig=a2-minp-functional-calculus width=0.9}
Ma trận $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ có các vectơ riêng $(1, 1)$ và $(1, -1)$, với các trị riêng $3$ và $1$. Với $p(x) = x^2 - 3x + 1$, ma trận $p(A)$ có cùng các vectơ riêng, với các trị riêng $p(3) = 1$ và $p(1) = -1$. Bên trái: một đường tròn và ảnh của nó qua $A$. Bên phải: cùng đường tròn đó và ảnh của nó qua $p(A)$.
:::

Điều tương tự đúng với một ma trận tam giác. Các phần tử chéo của một tích các ma trận tam giác trên là tích của các phần tử chéo. Vậy nếu $A$ là tam giác trên với đường chéo $\lambda_1, \dots, \lambda_n$ thì $p(A)$ là tam giác trên với đường chéo $p(\lambda_1), \dots, p(\lambda_n)$. Cùng với dạng tam giác của Chương 4 (@thm:inv-triangularization), điều này cho kết quả tiếp theo.

::: proposition prop:minp-spectral-mapping (Trị riêng của p(T)) {lean="none: Mathlib có định lý ánh xạ phổ cho đa thức trên một trường đóng đại số, nhưng không có đa thức đặc trưng của p(T)"}
Cho đa thức đặc trưng của $T$ tách thành các nhân tử bậc nhất, dưới dạng $\chi_T = (x - \lambda_1) \cdots (x - \lambda_n)$. Khi đó đa thức đặc trưng của $p(T)$ là $(x - p(\lambda_1)) \cdots (x - p(\lambda_n))$. Nói riêng, các trị riêng của $p(T)$ là các số $p(\lambda)$ với $\lambda$ là các trị riêng của $T$.
:::

::: proof
Chọn một cơ sở trong đó $T$ có ma trận tam giác trên $A$ với đường chéo $\lambda_1, \dots, \lambda_n$. Khi đó $p(A)$ là tam giác trên với đường chéo $p(\lambda_1), \dots, p(\lambda_n)$, và đa thức đặc trưng của một ma trận tam giác là tích của các nhân tử $x - a_{ii}$.
:::

::: example ex:minp-nilpotent-shift (Đạo hàm và phép dịch)
1. Cho $D$ là phép lấy đạo hàm trên không gian $\mathcal{P}_{n-1}$ các đa thức bậc nhiều nhất $n - 1$. Mỗi lần lấy đạo hàm hạ bậc xuống, nên $D^n = 0$ nhưng $D^{n-1} x^{n-1} = (n-1)!$, khác $0$ trên $\mathbb{Q}$, $\mathbb{R}$ hay $\mathbb{C}$. Do đó $p(D) = 0$ với $p = x^n$, và không với đa thức $x^k$ nào có $k < n$.
2. Cho $N$ là phép dịch trên $F^n$, với $Ne_1 = 0$ và $Ne_j = e_{j-1}$ khi $j \geq 2$. Ma trận của nó có các số một ngay phía trên đường chéo. Khi đó $N^k e_j = e_{j-k}$ khi $j > k$ và $N^k e_j = 0$ trong các trường hợp còn lại. Vậy $N^n = 0$ và $N^{n-1} e_n = e_1 \neq 0$.
:::

::: check chk:minp-evaluation
Cho $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$ và $p(x) = x^2 - 3x$. Tính $p(A)$ theo hai cách: từ $A^2$, và dưới dạng $A(A - 3I)$.
:::
