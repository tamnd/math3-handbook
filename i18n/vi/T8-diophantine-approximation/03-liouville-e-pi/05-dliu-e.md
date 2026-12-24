---
title: "Số $e$ siêu việt"
source: content/T8-diophantine-approximation/03-liouville-e-pi/05-dliu-e.md
source_hash: "962ce8df"
translator: agent
reviewed_by: ""
---

Mọi thành phần đã sẵn sàng. Các số nguyên $Q, P_1, \dots, P_m$ của @prop:dliu-hermite-fractions xấp xỉ các lũy thừa của $e$, và ta được chọn cấp $s$ của các không điểm. Chứng minh lấy một số nguyên tố $s = p$.

::: theorem thm:dliu-e (Định lý Hermite về $e$) {lean="none: not in the pinned Mathlib, which has LindemannWeierstrass.exp_polynomial_approx; later versions have transcendental_e"}
Số $e$ siêu việt.
:::

Định lý nói rằng $e$ siêu việt là **định lý Hermite về $e$**. Kế hoạch của chứng minh, với bốn bước:

1. Hệ thức là một đa thức bậc $m$ có nghiệm $e$. Hàm phụ trợ là $f$ trong @eq:dliu-hermite-function với $s = p$.
2. Số $N = a_0Q + a_1P_1 + \dots + a_mP_m$ nhỏ, vì mọi $Qe^k - P_k$ đều nhỏ.
3. Số $N$ khác $0$, vì mọi số hạng trừ số hạng đầu tiên đều chia hết cho $p$.
4. Số $N$ là số nguyên, nên $\lvert N\rvert \geq 1$.

::: proof
Giả sử $e$ là số đại số. Khi đó có $m \geq 1$ và các số nguyên $a_0, \dots, a_m$, không cùng bằng $0$, với
$$ a_0 + a_1e + \dots + a_me^m = 0 . $$ {#eq:dliu-relation}
Ta có thể giả sử $a_0 \neq 0$. Nếu không, ta chia cho một lũy thừa của $e$. Sau đó bậc vẫn ít nhất là $1$, vì một hằng số khác $0$ thì không bằng $0$. Từ đây trở đi, $m$ và các $a_k$ là cố định.

Cho $p$ là một số nguyên tố với $p > m$ và $p > \lvert a_0\rvert$. Lấy $Q, P_1, \dots, P_m$ từ @prop:dliu-hermite-fractions với $s = p$, và đặt
$$ N = a_0Q + a_1P_1 + \dots + a_mP_m . $$

*Số $N$ khác $0$.* Theo phần 1 của mệnh đề, $P_1, \dots, P_m$ chia hết cho $p$, và theo phần 2
$$ N \equiv a_0Q \equiv a_0\bigl((-1)^mm!\bigr)^p \pmod p . $$
Vì $p > m$, số $m!$ không chia hết cho số nguyên tố $p$. Vì $0 < \lvert a_0\rvert < p$, số $a_0$ cũng không chia hết cho $p$. Nếu một tích chia hết cho một số nguyên tố, thì một thừa số chia hết cho số nguyên tố đó. Vậy $p \nmid N$, và nói riêng, $N \neq 0$.

*Số $N$ nhỏ.* Lấy $N$ trừ đi $Q$ lần @eq:dliu-relation, và dùng phần 3 của mệnh đề:
$$ \lvert N\rvert = \Bigl\lvert\sum_{k=1}^{m}a_k(P_k - Qe^k)\Bigr\rvert \leq \Bigl(\sum_{k=1}^{m}\lvert a_k\rvert ke^k\Bigr)\frac{m^{(m+1)p-1}}{(p-1)!} . $$ {#eq:dliu-e-small}
Thừa số trong ngoặc không phụ thuộc vào $p$. Có vô hạn số nguyên tố, và vế phải tiến đến $0$ khi $p \to \infty$. Vậy cuối cùng, ta có thể chọn $p$ lớn đến mức vế phải nhỏ hơn $1$. Khi đó $\lvert N\rvert < 1$, nhưng $N$ là một số nguyên khác $0$. Đây là một mâu thuẫn.
:::

Số nguyên tố được chọn sau hệ thức. Không có một số nguyên tố dùng được cho mọi hệ thức.

Vì sao lại lấy một số nguyên tố? Số $F(0)$ chia hết cho $(p-1)!$ nhưng không chia hết cho $p!$, còn mọi $F(k)$ với $k \geq 1$ đều chia hết cho $p!$. Sự chênh lệch một thừa số $p$ này là toàn bộ bước 3. Với một cấp $s$ là hợp số, số $a_0(m!)^s$ có thể chia hết cho $s$, và khi đó bước 3 không nói gì.

::: example ex:dliu-prime (Số nguyên tố nào là đủ?)
Đa thức $x^2 - 2x - 2$ có giá trị $-0.0475\ldots$ tại $e$. Định lý nói rằng giá trị này khác $0$, nhưng số nguyên tố nào cho thấy điều đó? Ở đây $m = 2$ và $\lvert a_0\rvert = 2$, nên $p \geq 3$. Cận trong @eq:dliu-e-small là
$$ (2e + 2e^2)\,\frac{2^{3p-1}}{(p-1)!} = 20.21\ldots \cdot \frac{2^{3p-1}}{(p-1)!} . $$
Nó vào khoảng $5.3$ với $p = 23$ và $0.0051$ với $p = 29$. Vậy $p = 29$ là số nguyên tố nhỏ nhất mà với nó cận này đủ dùng. Với giá trị lớn nhất thật sự của $\lvert f\rvert$, các số nguyên tố nhỏ hơn nhiều đã đủ (@exr:dliu-degree-two).
:::

Chứng minh này không chỉ loại trừ $0$. Giả sử $a_0 + a_1e + \dots + a_me^m = \eta$ với các số nguyên $a_k$ và $a_0 \neq 0$. Khi đó $N = Q\eta + \sum a_k(P_k - Qe^k)$. Lấy một số nguyên tố $p$ với $p > m$ và $p > \lvert a_0\rvert$, nên $N \neq 0$. Nếu $p$ còn lớn đến mức tổng này có giá trị tuyệt đối không quá $\frac12$, thì
$$ \lvert\eta\rvert \geq \frac{1}{2\lvert Q\rvert} . $$ {#eq:dliu-eta}
Đây là một cận dưới cho giá trị của một đa thức tại $e$. Nó tường minh, vì $p$ và $Q$ tính được từ $m$ và các $a_k$. @sec:dliu-classes đặt tên cho những cận như vậy.

::: pitfall pit:dliu-small-not-zero
Một bảng giá trị không thể thay cho bước 3. Số $e$ thỏa mãn $\lvert 71e - 193\rvert < 0.002$, và có các đa thức hệ số nguyên có giá trị tại $e$ nhỏ tùy ý. Một giá trị nhỏ không bao giờ là chứng minh cho “bằng $0$”, và một chứng minh cho “khác $0$” cần một lập luận, chẳng hạn tính chia hết.
:::

::: check chk:dliu-e
1. Chứng minh dùng $p > m$ ở đâu, và dùng $p > \lvert a_0\rvert$ ở đâu?
2. Hệ thức $a_0 + a_1e + \dots + a_me^m = 0$ có $a_0 = 0$ và $a_1 \neq 0$. Chứng minh bắt đầu như thế nào?
3. Chứng minh này có cho thấy rằng $e^2$ siêu việt không?
:::
