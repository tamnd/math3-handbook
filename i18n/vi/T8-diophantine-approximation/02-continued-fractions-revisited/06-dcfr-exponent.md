---
title: "Số mũ vô tỉ"
source: content/T8-diophantine-approximation/02-continued-fractions-revisited/06-dcfr-exponent.md
source_hash: "3c36dfb4"
translator: agent
reviewed_by: ""
---

Với $\xi = e$, sai số của các phân số tốt nhất nhỏ hơn $1/q^2$ một chút. Với các số Liouville, nó nhỏ hơn mọi lũy thừa của $1/q$ (@def:aclo-liouville). Bây giờ ta đo phép xấp xỉ trên thang các lũy thừa của $q$. Các hằng số và các lôgarit biến mất trên thang này.

::: definition def:dcfr-irrationality-exponent (Số mũ vô tỉ)
**Số mũ vô tỉ** $\mu(\xi)$ của một số thực $\xi$ là cận trên đúng trong $[0, \infty]$ của các số thực $\nu$ mà với chúng $0 < \lvert\xi - p/q\rvert < q^{-\nu}$ có vô hạn nghiệm $p/q$ tối giản với $q \geq 1$.
:::

Vậy với $\nu < \mu(\xi)$ có vô hạn nghiệm, và với $\nu > \mu(\xi)$ chỉ có hữu hạn nghiệm. Với $\nu = \mu(\xi)$, cả hai trường hợp đều có thể xảy ra.

Một số hữu tỉ có $\mu(\xi) = 1$. Thật vậy, cho $\xi = a/b$ tối giản với $b \geq 1$. Khi đó $\lvert\xi - p/q\rvert \geq \frac{1}{bq}$ nếu nó khác $0$. Với $\nu > 1$, điều này chỉ để lại hữu hạn $q$. Với $\nu < 1$, đẳng thức Bézout cho vô hạn $p/q$ tối giản có $aq - bp = 1$, và chúng có sai số $\frac{1}{bq} < \frac{1}{q^{\nu}}$ với $q$ lớn. Một số vô tỉ có $\mu(\xi) \geq 2$ theo định lý Dirichlet (@prop:cfr-dirichlet).

::: pitfall pit:dcfr-exponent
Bất đẳng thức $\lVert q\xi\rVert < q^{-\nu}$ có số mũ $\nu + 1$ theo nghĩa của định nghĩa trên, vì $\lvert\xi - p/q\rvert = \lVert q\xi\rVert/q$. Một số sách định nghĩa số mũ bằng $\lVert q\xi\rVert$. Khi đó giá trị điển hình là $1$ thay vì $2$.
:::

## Số mũ tính từ các thương riêng

::: theorem thm:dcfr-exponent (Số mũ tính từ các thương riêng) {lean="none: Mathlib has LiouvilleWith, but no irrationality exponent"}
Cho $\xi$ vô tỉ với các thương riêng $a_n$ và các phân số hội tụ $p_n/q_n$. Khi đó
$$ \mu(\xi) = 2 + \limsup_{n\to\infty}\frac{\log a_{n+1}}{\log q_n} = 1 + \limsup_{n\to\infty}\frac{\log q_{n+1}}{\log q_n} . $$
:::

Kế hoạch của chứng minh như sau. Gán cho mỗi phân số hội tụ một số mũ riêng $\mu_n$, tính nó bằng sai số chính xác, rồi dùng tiêu chuẩn Legendre để thấy rằng không phân số nào khác có ảnh hưởng.

::: proof
Cho $n$ đủ lớn để $q_n \geq 2$. Định nghĩa $\mu_n$ bởi $\lvert\xi - p_n/q_n\rvert = q_n^{-\mu_n}$. Theo @thm:cfr-error, sai số là $\frac{1}{q_n^2S_n}$ với $S_n = x_{n+1} + q_{n-1}/q_n$, và $a_{n+1} < S_n < a_{n+1} + 2$. Vậy
$$ \mu_n = 2 + \frac{\log S_n}{\log q_n}, \qquad 0 < \log S_n - \log a_{n+1} < \log\frac{a_{n+1}+2}{a_{n+1}} \leq \log3 . $$ {#eq:dcfr-local-exponent}
Vì $\log q_n \to \infty$, ta có $\limsup\mu_n = 2 + \limsup\frac{\log a_{n+1}}{\log q_n}$. Gọi số này là $\theta \in [2, \infty]$. Ta chứng minh rằng $\mu(\xi) = \theta$.

Cho $\nu < \theta$. Khi đó $\mu_n > \nu$ với vô hạn $n$, và mỗi phân số hội tụ như vậy thỏa mãn $0 < \lvert\xi - p_n/q_n\rvert < q_n^{-\nu}$. Vậy $\mu(\xi) \geq \nu$, và do đó $\mu(\xi) \geq \theta$.

Bây giờ cho $\nu > 2$ là một số mà với nó có vô hạn $p/q$ như trong định nghĩa. Với mỗi $q$ chỉ có hữu hạn $p$, nên $q$ không bị chặn trong các phân số này. Khi $q^{\nu-2} \geq 2$, sai số nhỏ hơn $\frac{1}{2q^2}$, và theo @thm:cfr-legendre-criterion, $p/q = p_n/q_n$ với $q = q_n$. Với vô hạn $n$ này, ta có $\mu_n > \nu$, nên $\theta \geq \nu$. Do đó $\mu(\xi) \leq \theta$.

Với dạng thứ hai, dùng $a_{n+1}q_n \leq q_{n+1} \leq (a_{n+1}+1)q_n$ với $n \geq 0$. Vậy $\frac{\log q_{n+1}}{\log q_n}$ khác $1 + \frac{\log a_{n+1}}{\log q_n}$ không quá $\frac{\log2}{\log q_n}$.
:::

Như vậy, một thương riêng lớn chỉ có ý nghĩa khi so với mẫu số đứng trước nó.

::: example ex:dcfr-exponent-e (Số mũ của $e$)
Theo @thm:dcfr-e, ta có $a_{n+1} \leq n + 2$ với $n \geq 0$. Các mẫu số tăng ít nhất như các số Fibonacci, $q_n \geq F_{n+1}$, nên $\log q_n \geq cn$ với $n$ lớn và một hằng số $c > 0$. Do đó $\log a_{n+1}/\log q_n \to 0$ và $\mu(e) = 2$. Nhưng các thương riêng không bị chặn, nên $k(e) = 0$. Các số mũ $\mu_n$ của từng phân số hội tụ giảm xuống chậm (@fig:dcfr-exponents). Chúng là $2.838$, $2.459$ và $2.319$ với $\frac{19}{7}$, $\frac{193}{71}$ và $\frac{2721}{1001}$.
:::

::: figure fig:dcfr-exponents {fig=t8-dcfr-exponents width=0.95}
Các số mũ $\mu_n$ của các phân số hội tụ của $e$ (bên trái) và của $\pi$ (bên phải) theo $\log_{10}q_n$. Với $e$, chúng tiến đến $2$. Với $\pi$, Chương 3 cho một cận của giới hạn trên, và một bản thảo năm 2026 tuyên bố rằng giới hạn là $2$ [@openai2026h]. Bản thảo này chưa được phản biện. Hai điểm cao là $\frac{22}{7}$ và $\frac{355}{113}$.
:::

## Mọi số mũ đều xuất hiện

::: corollary cor:dcfr-every-exponent (Mọi số mũ từ 2 trở lên) {lean="none: Mathlib has LiouvilleWith, but no irrationality exponent"}
Với mỗi $\mu \in [2, \infty]$, có một số vô tỉ $\xi$ với $\mu(\xi) = \mu$.
:::

::: proof
Với $\mu = 2$, lấy tỉ số vàng, hoặc $e$. Với $2 < \mu < \infty$, chọn $a_0 = 0$, $a_1 = 2$, rồi $a_{n+1} = \lfloor q_n^{\mu-2}\rfloor$ với $n \geq 1$. Có thể chọn như vậy, vì $q_n$ chỉ phụ thuộc vào $a_0, \dots, a_n$. Ta có $q_n \geq 2$, nên $a_{n+1} \geq 1$ và $\frac12q_n^{\mu-2} < a_{n+1} \leq q_n^{\mu-2}$. Vậy $\log a_{n+1}/\log q_n \to \mu - 2$, và $\mu(\xi) = \mu$ theo @thm:dcfr-exponent. Với $\mu = \infty$, lấy $a_{n+1} = q_n^n$. Khi đó thương của hai lôgarit là $n$.
:::

Với $\mu = 3$, quy tắc là $a_{n+1} = q_n$, và liên phân số là $[0; 2, 2, 5, 27, 734, 538783, \dots]$. Các mẫu số là $1, 2, 5, 27, 734, 538783, \dots$, và mỗi mẫu số lớn hơn bình phương của mẫu số trước nó một chút.

Một số cho trước có số mũ nào? Với một số đại số bậc $d$, định lý Liouville về xấp xỉ cho $\mu(\xi) \leq d$ nếu $d \geq 2$ (@thm:aclo-liouville). Các chương tiếp theo hạ cận này xuống, và định lý Roth về xấp xỉ trong Chương 8 cho $\mu(\xi) = 2$.

::: check chk:dcfr-exponent
1. Cho $a_n = n^2$ với $n \geq 1$. Tìm $\mu(\xi)$ và $k(\xi)$.
2. Tính $\mu_n$ với phân số hội tụ $\frac{355}{113}$ của $\pi$. Sai số là $2.668\cdot10^{-7}$.
3. Tìm $\mu(\xi)$ với $a_{n+1} = 2^{q_n}$.
:::
