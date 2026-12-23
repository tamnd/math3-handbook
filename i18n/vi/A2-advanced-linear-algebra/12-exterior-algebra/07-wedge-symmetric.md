---
title: Lũy thừa đối xứng
source: content/A2-advanced-linear-algebra/12-exterior-algebra/07-wedge-symmetric.md
source_hash: "31df425e"
translator: agent
reviewed_by: ""
---

Một ánh xạ $k$-tuyến tính $f : V^k \to W$ là đối xứng nếu $f(v_{\sigma(1)}, \dots, v_{\sigma(k)}) = f(v_1, \dots, v_k)$ với mọi hoán vị $\sigma$. Tích vô hướng trên $\mathbb{R}^n$ là một ví dụ. Cách xây dựng lũy thừa ngoài cũng dùng được cho các ánh xạ này, và không gian thu được là một không gian các đa thức.

::: definition def:wedge-symmetric-power (Lũy thừa đối xứng)
Cho $V$ là một không gian vectơ trên $F$ và $k \ge 1$. Một **lũy thừa đối xứng** $S^k V$ là một không gian vectơ cùng với một ánh xạ $k$-tuyến tính đối xứng $V^k \to S^k V$, viết là $(v_1, \dots, v_k) \mapsto v_1 v_2 \cdots v_k$. Nó có tính chất phổ dụng sau: với mọi không gian vectơ $W$ và mọi ánh xạ $k$-tuyến tính đối xứng $f : V^k \to W$, có đúng một ánh xạ tuyến tính $L : S^k V \to W$ với $L(v_1 \cdots v_k) = f(v_1, \dots, v_k)$ với mọi $v_1, \dots, v_k$. Ta đặt $S^0 V = F$.
:::

::: lean def:wedge-symmetric-power
:::

Cách xây dựng là cách của @prop:wedge-construction với một không gian con khác: $S^k V$ là thương của $V^{\otimes k}$ theo bao tuyến tính của các hiệu $\cdots \otimes v_i \otimes \cdots \otimes v_j \otimes \cdots - \cdots \otimes v_j \otimes \cdots \otimes v_i \otimes \cdots$, trong đó các dấu chấm thay cho cùng các vectơ ở hai vế. Chứng minh vẫn như cũ, và @exr:wedge-symmetric-construction yêu cầu bạn viết nó ra. Trong $S^k V$, các thừa số giao hoán với nhau, nên một tích các vectơ cơ sở chỉ phụ thuộc vào số lần mỗi $e_i$ xuất hiện. Với $a = (a_1, \dots, a_n)$, $a_i \ge 0$, ta viết $e^a = e_1^{a_1} \cdots e_n^{a_n}$ cho tích có $a_i$ thừa số $e_i$.

::: theorem thm:wedge-symmetric-basis (Cơ sở của lũy thừa đối xứng) {lean="none: Mathlib có lũy thừa đối xứng, nhưng không có cơ sở đơn thức của nó hay số chiều của nó"}
Cho $e_1, \dots, e_n$ là một cơ sở của $V$ và $k \ge 0$. Các phần tử $e^a$ với $a_1 + \dots + a_n = k$ lập thành một cơ sở của $S^k V$, và
$$ \dim S^k V = \binom{n + k - 1}{k} . $$
Ánh xạ tuyến tính $S^k V \to F[x_1, \dots, x_n]$ với $e^a \mapsto x_1^{a_1} \cdots x_n^{a_n}$ là một đẳng cấu lên các đa thức thuần nhất bậc $k$.
:::

::: proof
Khai triển $v_1 \cdots v_k$ theo tính tuyến tính: mỗi số hạng là một bội của một $e^a$ nào đó, nên các $e^a$ sinh ra $S^k V$. Về tính độc lập, gửi $v \in V$ tới đa thức tuyến tính $\ell_v = \sum_i v_i x_i$, trong đó $v_i$ là các tọa độ của $v$. Tích $\ell_{v_1} \cdots \ell_{v_k}$ là $k$-tuyến tính và đối xứng, nên nó cho một ánh xạ tuyến tính $L$ trên $S^k V$, biến $e^a$ thành đơn thức $x_1^{a_1} \cdots x_n^{a_n}$, và các đơn thức phân biệt độc lập tuyến tính trong vành đa thức. Vậy các $e^a$ độc lập, và $L$ là một đẳng cấu lên các đa thức thuần nhất bậc $k$. Một bộ $a$ với $a_1 + \dots + a_n = k$ là một hàng gồm $k$ quả bóng và $n - 1$ vách ngăn, nên có $\binom{n + k - 1}{k}$ bộ như vậy.
:::

Khác với $\Lambda^k V$, không gian $S^k V$ khác 0 với mọi $k$, vì $e_1^k \ne 0$. @fig:wedge-symmetric so sánh hai loại lũy thừa khi $n = 3$.

::: figure fig:wedge-symmetric {fig=a2-wedge-symmetric width=1}
(a) Cơ sở của $S^3 F^3$: mười đơn thức $x^a y^b z^c$ với $a + b + c = 3$, xếp thành một tam giác với $x^3$, $y^3$ và $z^3$ ở các đỉnh. (b) Số chiều của $S^k F^3$ và $\Lambda^k F^3$ với $k = 0, \dots, 5$. Dãy thứ nhất là $\binom{k + 2}{2} = 1, 3, 6, 10, 15, 21$; dãy thứ hai là $\binom{3}{k} = 1, 3, 3, 1, 0, 0$.
:::

## Dạng toàn phương

Một dạng song tuyến tính đối xứng $b$ trên $V$ cũng chính là một dạng tuyến tính trên $S^2 V$, và dạng toàn phương $q(v) = b(v, v)$ của nó là giá trị của dạng tuyến tính đó tại $v^2 \in S^2 V$. Theo tọa độ, $q(x) = x^{\mathsf T} B x$ với ma trận đối xứng $B = [b(e_i, e_j)]$, và đây là một [[quadratic-form|dạng toàn phương]] của A1 (@def:quadratic-form) khi $F = \mathbb{R}$.

Nếu $1 + 1 \ne 0$ trong $F$ thì $q$ cho lại $b$:
$$ b(u, v) = \tfrac{1}{2} \big( q(u + v) - q(u) - q(v) \big) . $$ {#eq:wedge-polarization}
Đây là khai triển $(u + v)^2 = u^2 + 2uv + v^2$ trong $S^2 V$. Trên $\mathbb{F}_2$, điều này không đúng: các dạng $b(x, y) = x_1 y_2 + x_2 y_1$ và $b = 0$ trên $\mathbb{F}_2^2$ có cùng dạng toàn phương $q(x) = 2 x_1 x_2 = 0$.

## Hai nửa của bình phương tensor

Với $k = 2$, cả hai loại lũy thừa đều là thương của $V \otimes V$, và nếu $1 + 1 \ne 0$ thì chúng tách nó làm hai. Cho $\tau$ là phép đổi chỗ $u \otimes v \mapsto v \otimes u$ của @exr:tp-sym-alt, và cho $\mathrm{Sym}$ và $\mathrm{Alt}$ là các tensor với $\tau t = t$ và $\tau t = -t$.

::: proposition prop:wedge-tensor-square (Bình phương tensor tách làm hai) {lean="none: Mathlib không có sự tách bình phương tensor thành phần đối xứng và phần phản đối xứng"}
Nếu $1 + 1 \ne 0$ trong $F$ thì $V \otimes V = \mathrm{Sym} \oplus \mathrm{Alt}$. Ánh xạ thương $V \otimes V \to \Lambda^2 V$ biến $\mathrm{Alt}$ một cách đẳng cấu lên $\Lambda^2 V$ và có hạt nhân $\mathrm{Sym}$, còn ánh xạ thương $V \otimes V \to S^2 V$ biến $\mathrm{Sym}$ một cách đẳng cấu lên $S^2 V$ và có hạt nhân $\mathrm{Alt}$. Về số chiều, $n^2 = \binom{n + 1}{2} + \binom{n}{2}$.
:::

::: proof
Mọi tensor đều là $t = \frac{1}{2}(t + \tau t) + \frac{1}{2}(t - \tau t)$, và một tensor nằm trong cả hai phần thì có $t = -t$, nên $t = 0$. Theo @prop:wedge-construction, hạt nhân của $V \otimes V \to \Lambda^2 V$ được sinh bởi các tensor $v \otimes v$. Chúng nằm trong $\mathrm{Sym}$, và chúng sinh ra không gian đó, vì $u \otimes v + v \otimes u = (u + v) \otimes (u + v) - u \otimes u - v \otimes v$. Vậy hạt nhân là $\mathrm{Sym}$, và ánh xạ là một đẳng cấu trên $\mathrm{Alt}$. Hạt nhân của $V \otimes V \to S^2 V$ được sinh bởi các $u \otimes v - v \otimes u$, và chúng sinh ra $\mathrm{Alt}$, nên cùng lập luận đó áp dụng được.
:::

Theo ma trận, khi đọc $u \otimes v$ là $u v^{\mathsf T}$ như trong Chương 11, phép đổi chỗ là phép chuyển vị, và mệnh đề chính là việc tách một ma trận vuông thành một phần đối xứng và một phần phản đối xứng, $M = \frac{1}{2}(M + M^{\mathsf T}) + \frac{1}{2}(M - M^{\mathsf T})$. Với $k \ge 3$, các tensor đối xứng và các tensor thay phiên không còn lấp đầy $V^{\otimes k}$ nữa.

::: check chk:wedge-symmetric
1. Tìm $\dim S^2 F^3$ và $\dim S^3 F^2$, và liệt kê các phần tử cơ sở $e^a$ của $S^2 F^3$.
2. Ma trận đối xứng nào ứng với dạng toàn phương $q(x) = x_1^2 + 4 x_1 x_2 + 3 x_2^2$?
3. Tách $M = \begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$ thành một phần đối xứng và một phần phản đối xứng.
:::
