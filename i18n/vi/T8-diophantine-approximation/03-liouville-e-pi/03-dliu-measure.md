---
title: "Độ đo tính vô tỉ"
source: content/T8-diophantine-approximation/03-liouville-e-pi/03-dliu-measure.md
source_hash: "62b0f3c4"
translator: agent
reviewed_by: ""
---

Một số vô tỉ không bằng phân số nào. Nó cách mỗi phân số ít nhất bao xa? Một câu trả lời với các hằng số tường minh cho biết ta phải tính bao nhiêu chữ số thập phân để phân biệt số đó với các phân số có mẫu số cho trước.

::: definition def:dliu-irrationality-measure (Độ đo tính vô tỉ)
Cho $\xi$ vô tỉ. Một **độ đo tính vô tỉ** (measure of irrationality) của $\xi$ với số mũ $\nu$ là một cận dưới
$$ \Bigl\lvert\xi - \frac pq\Bigr\rvert > \frac{c}{q^{\nu}} \qquad\text{với mọi số nguyên } p \text{ và } q \geq 1 , $$ {#eq:dliu-measure}
trong đó hằng số $c > 0$ chỉ phụ thuộc vào $\xi$ và $\nu$.
:::

Từ “độ đo” ở đây không liên quan gì đến độ đo Lebesgue. Cận này là một hàm của $q$, và nó đo xem các phân số có thể xấp xỉ tốt đến mức nào. Nếu một chứng minh cho phép ta tính $c$, thì ta gọi độ đo này là hữu hiệu. Một cận với mọi $q \geq q_0$ là đủ: chỉ còn lại hữu hạn $q$, và với mỗi $q$ đó, $\lvert\xi - p/q\rvert$ có một giá trị nhỏ nhất lớn hơn $0$. Vậy một hằng số $c$ nhỏ hơn dùng được cho cả các $q$ đó.

Chương 2 đã định nghĩa số mũ vô tỉ $\mu(\xi)$. Đó là cận trên đúng của các $\nu$ mà với chúng $0 < \lvert\xi - p/q\rvert < q^{-\nu}$ có vô hạn nghiệm tối giản (@def:dcfr-irrationality-exponent). Hai khái niệm này khớp với nhau.

::: proposition prop:dliu-measure-exponent (Độ đo và số mũ) {lean="none: Mathlib has LiouvilleWith, but no irrationality exponent"}
Cho $\xi$ vô tỉ.

1. Nếu $\xi$ có một độ đo tính vô tỉ với số mũ $\nu$, thì $\mu(\xi) \leq \nu$.
2. Với mỗi $\nu > \mu(\xi)$, có một độ đo tính vô tỉ với số mũ $\nu$.
3. Số $\xi$ là số Liouville khi và chỉ khi $\mu(\xi) = \infty$, tức là khi và chỉ khi nó không có độ đo tính vô tỉ nào.
:::

::: proof
(1) Giả sử $\mu(\xi) > \nu$, và chọn $\nu'$ với $\nu < \nu' < \mu(\xi)$. Với vô hạn $p/q$, sai số nhỏ hơn $q^{-\nu'}$. Với mỗi $q$, có hữu hạn $p$ như vậy, nên $q$ không bị chặn trong các phân số này. Nhưng $c q^{-\nu} < q^{-\nu'}$ sai khi $q^{\nu'-\nu} \geq 1/c$.

(2) Ta có $\nu > \mu(\xi) \geq 2$. Chỉ có hữu hạn phân số tối giản có sai số nhỏ hơn $q^{-\nu}$. Gọi $c_0 > 0$ là số nhỏ nhất trong $1$ và các giá trị $q^{\nu}\lvert\xi - p/q\rvert$ của những phân số này. Khi đó $\lvert\xi - p/q\rvert \geq c_0q^{-\nu}$ với mỗi phân số tối giản. Với một phân số chưa tối giản $(kp)/(kq)$, vế trái không đổi và vế phải nhỏ hơn. Lấy $c = c_0/2$.

(3) Nếu $\mu(\xi) = \infty$, thì với mỗi $n$, có vô hạn phân số có sai số nhỏ hơn $q^{-n}$, và một trong chúng có $q \geq 2$. Vậy $\xi$ là một số Liouville. Ngược lại, cho $\xi$ là một số Liouville, và giả sử @eq:dliu-measure đúng với một $c$ và một $\nu$ nào đó. Với mỗi $n > \nu$, có một phân số với $q \geq 2$ và $c q^{-\nu} < q^{-n}$. Vậy $2^{n-\nu} \leq q^{n-\nu} < 1/c$ với mọi $n > \nu$, và điều này sai. Do đó $\xi$ không có độ đo nào, và $\mu(\xi) = \infty$ theo (2).
:::

Một số hữu tỉ $\xi = a/b$ có $\mu(\xi) = 1$ và thỏa mãn $\lvert\xi - p/q\rvert \geq \frac{1}{bq}$ với mọi $p/q \neq \xi$. Nhưng nó không có độ đo tính vô tỉ nào, vì sai số bằng $0$ khi $p/q = \xi$.

Với $e$, mọi số mũ lớn hơn $2$ đều dùng được. Với một số đại số thực vô tỉ bậc $d$, định lý Liouville cho số mũ $d$ và một hằng số tính được.

## Từ một dãy phân số đến một độ đo

Làm thế nào để tìm một độ đo cho một số mà ta không biết các thương riêng? Bổ đề tiếp theo là công cụ chính. Nó cần một dãy phân số tốt. Sai số của chúng không được quá lớn, và cũng không được quá nhỏ. Trong bổ đề, $o(1)$ là ký hiệu của một dãy tiến đến $0$.

::: lemma lem:dliu-sequence (Một độ đo từ một dãy) {lean="none: not in Mathlib"}
Cho $\xi$ là số thực, và cho $0 < r < 1 < R$. Cho $a_n$ và $b_n \neq 0$ là các số nguyên với $n \geq 1$, thỏa mãn
$$ \lvert b_n\xi - a_n\rvert = r^{n(1+o(1))}, \qquad \lvert b_n\rvert \leq R^{n(1+o(1))} \qquad (n \to \infty) . $$
Khi đó $\xi$ vô tỉ, và
$$ \mu(\xi) \leq 1 + \frac{\log R}{\log(1/r)} . $$
:::

Kế hoạch của chứng minh: cho trước $p/q$, ta lấy $n$ đầu tiên mà với nó dạng $b_n\xi - a_n$ nhỏ hơn $\frac{1}{2q}$. Nếu $a_n/b_n \neq p/q$, thì khoảng cách giữa hai phân số này giữ $\xi$ ở xa $p/q$. Nếu chúng bằng nhau, thì cận dưới của dạng làm việc đó.

::: proof
Viết $l_n = b_n\xi - a_n$. Trước hết, $\xi$ vô tỉ: nếu $\xi = a/b$ với $b \geq 1$, thì $bl_n = ab_n - ba_n$ là một số nguyên. Nó khác $0$ với $n$ lớn, nhưng nó tiến đến $0$, và ta có mâu thuẫn.

Cho $0 < \varepsilon < \frac12$. Số này được chọn trước tiên, và mọi hằng số dưới đây có thể phụ thuộc vào $\varepsilon$. Có $n_0$ sao cho với mọi $n \geq n_0$
$$ r^{n(1+\varepsilon)} \leq \lvert l_n\rvert \leq r^{n(1-\varepsilon)}, \qquad \lvert b_n\rvert \leq R^{n(1+\varepsilon)} . $$ {#eq:dliu-two-sided}
Nói riêng, $l_n \neq 0$ với $n \geq n_0$.

Bây giờ cho $p/q$ là một phân số với $2q > r^{-n_0(1-\varepsilon)}$. Gọi $n$ là số nguyên nhỏ nhất với $r^{n(1-\varepsilon)} \leq \frac{1}{2q}$. Khi đó $n > n_0$, và $\lvert l_n\rvert \leq \frac{1}{2q}$. Vì $n - 1$ không thỏa mãn điều kiện này,
$$ r^{(n-1)(1-\varepsilon)} > \frac{1}{2q} . $$ {#eq:dliu-least-n}

Ta chứng minh rằng
$$ \lvert b_n\rvert\Bigl\lvert\xi - \frac pq\Bigr\rvert \geq r^{n(1+\varepsilon)} . $$ {#eq:dliu-both-cases}
*Trường hợp 1:* $a_nq \neq b_np$. Khi đó $\bigl\lvert b_n\frac pq - a_n\bigr\rvert \geq \frac1q$, và
$$ \lvert b_n\rvert\Bigl\lvert\xi - \frac pq\Bigr\rvert = \Bigl\lvert l_n - \Bigl(b_n\frac pq - a_n\Bigr)\Bigr\rvert \geq \frac1q - \frac{1}{2q} = \frac{1}{2q} \geq r^{n(1-\varepsilon)} \geq r^{n(1+\varepsilon)} . $$
*Trường hợp 2:* $a_nq = b_np$. Khi đó $\xi - \frac pq = l_n/b_n$, và @eq:dliu-both-cases chính là cận dưới của $\lvert l_n\rvert$.

Đặt $\kappa = \log R/\log(1/r)$, nên $R = r^{-\kappa}$. Theo @eq:dliu-both-cases và @eq:dliu-two-sided,
$$ \Bigl\lvert\xi - \frac pq\Bigr\rvert \geq r^{n(1+\varepsilon)}R^{-n(1+\varepsilon)} = r^{n(1+\kappa)(1+\varepsilon)} . $$
Theo @eq:dliu-least-n, $r^n > r\,(2q)^{-1/(1-\varepsilon)}$. Do đó
$$ \Bigl\lvert\xi - \frac pq\Bigr\rvert > \frac{c}{q^{\nu}}, \qquad \nu = (1+\kappa)\frac{1+\varepsilon}{1-\varepsilon} , $$
với mọi $q$ lớn, trong đó $c > 0$ phụ thuộc vào $r$, $R$ và $\varepsilon$. Theo @prop:dliu-measure-exponent, $\mu(\xi) \leq \nu$. Điều này đúng với mỗi $\varepsilon \in (0, \frac12)$, và $\nu \to 1 + \kappa$ khi $\varepsilon \to 0$.
:::

Cận trên và cận dưới của $\lvert l_n\rvert$ có cùng cơ số $r$. Nếu cận dưới có cơ số nhỏ hơn, thì Trường hợp 2 xấu đi, và số mũ tăng lên (@exr:dliu-two-bases).

::: example ex:dliu-root-two (Căn bậc hai của hai)
Đặt $l_n = (\sqrt2 - 1)^n$. Các lũy thừa của $\sqrt2 - 1$ có dạng $b_n\sqrt2 - a_n$ với các số nguyên, và $\lvert b_n\rvert \leq (1+\sqrt2)^n$. Ở đây $r = \sqrt2 - 1$ và $R = 1 + \sqrt2 = 1/r$. Bổ đề cho $\mu(\sqrt2) \leq 2$, và do đó $\mu(\sqrt2) = 2$.
:::

Đây là trường hợp tốt nhất: các mẫu số tăng nhanh đúng như các dạng co lại. Trong @sec:dliu-zeta-two, ban đầu các phân số có $R = 1/r$, nhưng tử số của chúng không phải là số nguyên. Các mẫu số chung nhân $r$ và $R$ với cùng một thừa số lớn hơn $1$, và mất mát này đưa số mũ từ $2$ lên $24.7$.

::: pitfall pit:dliu-form-or-fraction
Cơ số $r$ thuộc về dạng $\lvert b_n\xi - a_n\rvert$, không phải về sai số $\lvert\xi - a_n/b_n\rvert$ của phân số. Với $\sqrt2$, sai số của phân số vào khoảng $(3 - 2\sqrt2)^n$. Với $r = 3 - 2\sqrt2$, bổ đề sẽ cho $\frac32$, một số nhỏ hơn $2$, và điều đó sai.
:::

::: check chk:dliu-measure
1. Chứng minh của @lem:dliu-sequence lấy $n$ nào cho một $q$ đã cho, và vì sao ở đó $l_n \neq 0$?
2. Cho $r = \frac1{10}$ và $R = 1000$. Ta suy ra cận nào cho $\mu(\xi)$?
3. Tìm một $c$ sao cho $\lvert\sqrt2 - p/q\rvert > c/q^2$ đúng với mọi $p$ và $q \geq 1$. (Nhân với $\lvert\sqrt2 + p/q\rvert$.)
:::
