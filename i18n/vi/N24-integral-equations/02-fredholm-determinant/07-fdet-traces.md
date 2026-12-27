---
title: "Các tổng trên các trị riêng"
source: content/N24-integral-equations/02-fredholm-determinant/07-fdet-traces.md
source_hash: "7d8925da"
translator: agent
reviewed_by: ""
---

Với một ma trận, $\operatorname{tr} A^n = \sum_j \mu_j^n$, trong đó $\mu_j$ là các trị riêng của ma trận. Với một nhân, vết được thay bằng tích phân trên đường chéo. Với nhân của sợi dây $\min(x, y) - xy$, các trị riêng là $\frac{1}{n^2\pi^2}$, và
$$ \sum_{n=1}^\infty \frac{1}{n^2 \pi^2} = \frac16 = \int_0^1 (x - x^2) \, dx . $$ {#eq:fdet-basel}
Đây là tổng của Euler $\sum \frac{1}{n^2} = \frac{\pi^2}{6}$, đọc được từ một đường chéo. Ta hỏi khi nào một công thức như vậy đúng.

Gọi $k_n(x, y)$ là nhân của $K^n$: $k_1 = k$ và $k_{n+1}(x, y) = \int_a^b k(x, z) \, k_n(z, y) \, dz$. Các số $\int_a^b k_n(x, x) \, dx$ là các *vết* của $k$.

::: proposition prop:fdet-log (Lôgarit của định thức) {lean="none: Mathlib không có định thức Fredholm"}
Cho $k$ liên tục trên $[a, b]^2$ với $|k| \le M$, và cho $|\lambda| < \frac{1}{M(b - a)}$. Khi đó $D(\lambda) \ne 0$, và lôgarit của $D$ với giá trị 0 tại $\lambda = 0$ là
$$ \log D(\lambda) = - \sum_{n=1}^\infty \frac{\lambda^n}{n} \int_a^b k_n(x, x) \, dx . $$
:::

::: proof
Ta có $|k_n| \le M^n (b - a)^{n-1}$. Vậy chuỗi $r(x, y; \lambda) = \sum_{n \ge 1} \lambda^{n-1} k_n(x, y)$ hội tụ đều theo $x, y$ với các $\lambda$ như vậy. Gọi $R$ là toán tử của nhân này. Khi đó $R = K + \lambda K R = K + \lambda R K$, tính từng số hạng. Như trong chứng minh của @thm:fdet-resolvent, $I - \lambda K$ là một song ánh với nghịch đảo $I + \lambda R$. Vậy $\lambda$ không là giá trị đặc trưng, và $D(\lambda) \ne 0$ theo @thm:fdet-zeros. Nghịch đảo là duy nhất, nên với $\lambda \neq 0$, $R$ cũng có nhân $\frac{D(x, y; \lambda)}{D(\lambda)}$. Hai nhân liên tục có cùng một toán tử thì bằng nhau, nên
$$ \frac{D'(\lambda)}{D(\lambda)} = - \int_a^b \frac{D(x, x; \lambda)}{D(\lambda)} \, dx = - \sum_{n=1}^\infty \lambda^{n-1} \int_a^b k_n(x, x) \, dx $$
theo phần 1 của @thm:fdet-zeros. Với $\lambda = 0$, đẳng thức này cũng đúng. Lấy tích phân từ 0 đến $\lambda$.
:::

Mặt khác, @thm:ent-hadamard viết $D$ thành một tích trên các không điểm của nó. Các không điểm là $\lambda_j = \frac{1}{\mu_j}$. Khi so sánh hai dạng, ta được công thức vết.

::: theorem thm:fdet-trace-formula (Công thức vết) {lean="none: Mathlib không có công thức vết cho toán tử tích phân"}
Cho $k$ liên tục trên $[a, b]^2$, và cho $\mu_1, \mu_2, \dots$ là các trị riêng khác 0 của $K$, mỗi trị riêng được lặp lại theo bội của nó.

1. Với mỗi số nguyên $n \ge 3$, ta có $\sum_j |\mu_j|^n < \infty$ và
$$ \sum_j \mu_j^n = \int_a^b k_n(x, x) \, dx . $$ {#eq:fdet-trace-formula}
2. Nếu $|k(x, y) - k(x', y)| \le L|x - x'|^\alpha$ với một $\alpha > \frac12$ nào đó, hoặc nếu $k$ thỏa mãn điều kiện này theo biến $y$, thì $\sum_j |\mu_j| < \infty$, công thức @eq:fdet-trace-formula đúng với mọi $n \ge 1$, và
$$ D(\lambda) = \prod_j (1 - \lambda \mu_j) \qquad \text{với mọi } \lambda \in \mathbb{C} . $$ {#eq:fdet-product-eigenvalues}
:::

::: proof
Theo @thm:fdet-zeros và @thm:fdet-multiplicity, các không điểm của $D$, lặp lại theo cấp của chúng, là $\lambda_j = \frac{1}{\mu_j}$. Gọi $\rho$ là cấp của $D$ và $p$ là số nguyên với $p \le \rho < p + 1$. Theo @thm:ent-hadamard, $\sum_j |\mu_j|^{p+1} < \infty$ và
$$ D(\lambda) = e^{g(\lambda)} \prod_j E_p(\lambda \mu_j) , \qquad E_p(w) = (1 - w) \exp \Big( w + \frac{w^2}{2} + \dots + \frac{w^p}{p} \Big) , $$
với một đa thức $g$ có bậc không vượt quá $p$, trong đó $g(0) = 0$ vì $D(0) = 1$. Với $|w| < 1$, lôgarit của $E_p(w)$ có giá trị 0 tại $w = 0$ là $- \sum_{n > p} \frac{w^n}{n}$. Vậy với $|\lambda|$ nhỏ,
$$ \log D(\lambda) = g(\lambda) - \sum_{n > p} \frac{\lambda^n}{n} \sum_j \mu_j^n . $$
Ta được phép đổi thứ tự hai tổng nếu $|\lambda \mu_j| \le \frac12$ với mọi $j$, vì $\sum_{n > p} |\lambda \mu_j|^n \le 2 |\lambda \mu_j|^{p+1}$. So sánh các hệ số của $\lambda^n$ với @prop:fdet-log khi $n > p$. Đa thức $g$ không đóng góp gì, nên @eq:fdet-trace-formula đúng với mọi $n > p$.

Theo @prop:fdet-order, $\rho \le 2$, nên $p \le 2$, và như vậy mọi $n \ge 3$ đã được xét. Trong phần 2, ta có $\rho \le \frac{2}{1 + 2\alpha} < 1$. Vậy $p = 0$, $g = 0$ và $E_0(w) = 1 - w$. Điều này cho @eq:fdet-product-eigenvalues và công thức với mọi $n \ge 1$.
:::

::: example ex:fdet-min-kernel (Nhân $\min(x, y)$)
Nhân $k(x, y) = \min(x, y)$ trên $[0, 1]$ là Lipschitz, và theo @prop:cst-min-kernel, các trị riêng của nó là $\mu_j = \frac{1}{(j - \frac12)^2 \pi^2}$. Mỗi trị riêng có bội 1: các hàm riêng trong mệnh đề đó là một hệ trực chuẩn đầy đủ, các số $\mu_j$ khác nhau, và với một toán tử tự liên hợp, $(I - \lambda K)^2u = 0$ với $\lambda$ thực cho $(I - \lambda K)u = 0$. Theo @eq:fdet-product-eigenvalues,
$$ D(\lambda) = \prod_{j=1}^\infty \Big( 1 - \frac{\lambda}{(j - \frac12)^2 \pi^2} \Big) = \cos \sqrt\lambda . $$
Đây là tích của hàm côsin, vì $\cos z = \frac{\sin 2z}{2 \sin z}$ và @thm:ent-sine-product để lại các thừa số ứng với các bội lẻ của $\frac\pi2$. Vậy $D(1) = \cos 1 = .5403\ldots$ Công thức vết với $n = 1$ là $\sum_j \frac{1}{(j - \frac12)^2\pi^2} = \int_0^1 x \, dx = \frac12$.
:::

Với nhân của @ex:fdet-zero-corner, không có trị riêng nào ngoài 0. Khi đó công thức vết nói rằng $\int k_n(x, x) \, dx = 0$, và điều này đúng, vì $k_n(x, y) = 0$ khi $y \ge x$.

## Vì sao công thức bắt đầu từ $n = 3$

Với một nhân chỉ liên tục, trường hợp $n = 1$ có thể sai. Có một hàm liên tục $e$ trên đường tròn sao cho toán tử với nhân $e(x - y)$ có $\sum_j |\mu_j| = \infty$ (@exr:fdet-circle-kernel). Khi đó vế trái của @eq:fdet-trace-formula không có nghĩa với $n = 1$, trong khi vế phải là $2\pi \, e(0)$.

Với $n = 2$, tổng $\sum_j |\mu_j|^2$ không vượt quá $\iint |k|^2$ (@exr:fdet-square-sum), nên cả hai vế đều có nghĩa. Chứng minh của ta không đạt tới trường hợp này, vì $g$ có thể làm thay đổi hệ số của $\lambda^2$. Công thức vẫn đúng, như ta thấy ở dưới.

Với $n = 1$, điều kiện đúng đắn là điều kiện về toán tử chứ không phải về nhân: các giá trị kỳ dị có tổng hữu hạn.

::: theorem thm:fdet-lidskii (Định lý Lidskii, chỉ phát biểu) {lean="none: Mathlib không có lớp vết và cũng không có định lý này"}
Cho $T$ là một toán tử compact trên một không gian Hilbert phức khả li với $\sum_n s_n(T) < \infty$, và cho $\mu_j$ là các trị riêng khác 0 của $T$, mỗi trị riêng được lặp lại theo bội của nó. Khi đó $\sum_j |\mu_j| \le \sum_n s_n(T)$, và với mỗi cơ sở trực chuẩn $(e_n)$,
$$ \sum_n \langle e_n, T e_n \rangle = \sum_j \mu_j . $$
:::

Về chứng minh, xem [@simon2005, Chương 3]. Với một toán tử tự liên hợp $T$, có một cơ sở trực chuẩn gồm các vectơ riêng, và trong cơ sở này hai tổng trùng nhau. Trong trường hợp tổng quát, có thể có quá ít vectơ riêng, như trong @ex:fdet-zero-corner.

Định lý Lidskii cũng cho trường hợp $n = 2$ của @eq:fdet-trace-formula với mỗi nhân liên tục. Toán tử $K^2$ là một tích của hai toán tử Hilbert-Schmidt, nên các giá trị kỳ dị của nó có tổng hữu hạn (@sec:fdet-trace-class). Các trị riêng khác 0 của toán tử này là các $\mu_j^2$. Ta không dùng trường hợp này.

::: pitfall pit:fdet-trace-class (Liên tục là chưa đủ)
Tích phân $\int_a^b k(x, x) \, dx$ tồn tại với mỗi nhân liên tục. Sự tồn tại này không làm cho tích phân trở thành một tổng trên các trị riêng, và cũng không làm cho $\sum_n s_n$ hữu hạn. Một số mũ Hölder lớn hơn $\frac12$ theo một biến là đủ để có @eq:fdet-trace-formula với $n = 1$.
:::

::: check chk:fdet-traces
1. Tính $\int_0^1 k_2(x, x) \, dx$ cho $k(x, y) = xy + x^2y^2$, và so sánh với $\mu_1^2 + \mu_2^2$ tính từ các không điểm trong @ex:fdet-two-unknowns.
2. Dùng $D(\lambda) = \cos \sqrt\lambda$ để tìm $\sum_j \frac{1}{(j - \frac12)^4 \pi^4}$.
3. Cho $k(x, y) = \sqrt{|x - y|}$ trên $[0, 1]$. Với những $n$ nào thì @thm:fdet-trace-formula cho công thức vết?
:::
