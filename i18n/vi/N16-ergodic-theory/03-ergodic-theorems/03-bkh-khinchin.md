---
title: "Các lần quay lại lớn"
source: content/N16-ergodic-theory/03-ergodic-theorems/03-bkh-khinchin.md
source_hash: "cf391f4c"
translator: agent
reviewed_by: ""
---

Chương 2 cho thấy rằng một tập $A$ có độ đo dương gặp $T^{-n}A$ theo một tập có độ đo dương với nhiều $n$ (@thm:prc-difference). Ta có thể mong $\mu(A \cap T^{-n}A)$ lớn đến đâu? Nếu $A$ và $T^{-n}A$ độc lập, thì độ đo này là $\mu(A)^2$. Định lý Khinchin nói rằng giá trị này đạt được nếu cho phép sai số $\varepsilon$, và với các khoảng hở bị chặn.

::: theorem thm:bkh-khinchin (Định lý hồi quy Khinchin)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ, $A \in \mathcal{B}$ và $\varepsilon > 0$. Tập các $n \ge 1$ có
$$ \mu(A \cap T^{-n}A) > \mu(A)^2 - \varepsilon $$ {#eq:bkh-khinchin}
là syndetic.
:::

::: proof
Đặt $f = 1_A$ và $U = U_T$. Khi đó $\langle U^n f, f \rangle = \int 1_A(T^n x) \, 1_A(x) \, d\mu = \mu(A \cap T^{-n}A)$. Với $M, N \ge 1$ đặt $B_{M,N} = \frac1N \sum_{n=M}^{M+N-1} U^n f$. Theo @eq:bkh-uniform và bất đẳng thức Cauchy-Schwarz,
$$ \Big\lvert \frac1N \sum_{n=M}^{M+N-1} \mu(A \cap T^{-n}A) - \langle Pf, f \rangle \Big\rvert = \lvert \langle B_{M,N} - Pf, f \rangle \rvert \le \lVert A_N f - Pf \rVert_2 . $$
Theo @thm:bkh-von-neumann ta có thể cố định $N$ sao cho vế phải nhỏ hơn $\varepsilon$. Cùng một $N$ dùng được cho mọi $M$.

Số $\langle Pf, f \rangle$ là $\lVert Pf \rVert_2^2$. Hàm hằng $1$ là bất biến, nên $\langle Pf, 1 \rangle = \langle f, P1 \rangle = \langle f, 1 \rangle = \mu(A)$. Theo bất đẳng thức Cauchy-Schwarz $\mu(A)^2 = \langle Pf, 1 \rangle^2 \le \lVert Pf \rVert_2^2$.

Vậy với mỗi $M \ge 1$, trung bình của các số $\mu(A \cap T^{-n}A)$ với $M \le n < M + N$ lớn hơn $\mu(A)^2 - \varepsilon$. Ít nhất một trong các số này cũng vậy, nên mỗi khối gồm $N$ số nguyên dương liên tiếp chứa một $n$ có @eq:bkh-khinchin.
:::

Ta không thể bỏ $\varepsilon$ mà vẫn có dấu ngặt. Trong phép dịch Bernoulli của $(\frac12, \frac12)$ cho $A = [1]$. Khi đó $A$ và $\sigma^{-n}A$ độc lập, và $\mu(A \cap \sigma^{-n}A) = \mu(A)^2$ với mỗi $n \ge 1$.

::: example ex:bkh-golden (Phép quay vàng)
Cho $\alpha = \frac{\sqrt5 - 1}{2}$ và $A = [0, 0.3)$ trên đường tròn. Ta viết $\lVert t \rVert_{\mathbb{Z}}$ cho khoảng cách từ $t$ tới số nguyên gần nhất. Cung $R_\alpha^{-n}A$ là $A$ được dời đi $\lVert n\alpha \rVert_{\mathbb{Z}}$ về một phía, nên
$$ m(A \cap R_\alpha^{-n}A) = \max \big( 0, \ 0.3 - \lVert n\alpha \rVert_{\mathbb{Z}} \big) . $$
Với $\varepsilon = 0.01$ điều kiện @eq:bkh-khinchin là $\lVert n\alpha \rVert_{\mathbb{Z}} < 0.22$. Nó đúng với $n = 3, 5, 8, 10, 11, 13, 16, 18, 21, 23, 24, \dots$. Các bội của $\alpha$ lấp đầy đường tròn một cách đều đặn, nên tỉ lệ của các $n$ này là $0.44$. Tới $n = 10^6$, khoảng hở lớn nhất là $3$. @fig:bkh-khinchin cho thấy rằng nhiều lần quay lại khác là rỗng, và giá trị trung bình là $\mu(A)^2 = 0.09$.
:::

::: figure fig:bkh-khinchin {fig=n16-bkh-khinchin width=0.95}
Độ đo của $A \cap R_\alpha^{-n}A$ với phép quay vàng, $A = [0, 0.3)$ và $1 \le n \le 60$. Các cột cao hơn $0.08$ được tô màu. Đường ngang nằm ở mức $\mu(A)^2 = 0.09$.
:::

Chứng minh cho thấy nhiều hơn: trung bình của $\mu(A \cap T^{-n}A)$ dần tới $\lVert \mathbb{E}[1_A \mid \mathcal{I}] \rVert_2^2$. Trong một hệ ergodic số này là $\mu(A)^2$. Nếu $T$ là ánh xạ đồng nhất thì nó là $\mu(A)$. Chương 11 hỏi cùng câu hỏi này cho ba hay nhiều tập hơn $A, T^{-n}A, T^{-2n}A, \dots$, và ở đó định lý ergodic trung bình chỉ là bước đầu tiên.

::: check chk:bkh-khinchin
1. Cho $T$ đổi chỗ hai nửa của $[0, 1)$ bằng $x \mapsto x + \frac12 \bmod 1$, và cho $A = [0, \frac12)$. Với những $n$ nào thì @eq:bkh-khinchin đúng với $\varepsilon = \frac18$? Trung bình của $\mu(A \cap T^{-n}A)$ là gì?
2. Vì sao $A_N f \to Pf$ là chưa đủ cho chứng minh?
:::
