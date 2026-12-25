---
title: "Bài tập"
source: content/T3-analytic-number-theory/01-dirichlet-series/exercises.md
source_hash: "94b6fa56"
translator: agent
reviewed_by: ""
---

::: exercise exr:ands-abscissas {level=1}
Hãy tìm $\sigma_c$ và $\sigma_a$ của chuỗi với $a_n = (-1)^n$, với $a_n = \log n$ và với $a_n = 2^{-n}$.
:::

::: exercise exr:ands-squarefree-series {level=1}
Cho $\lambda(n) = (-1)^{\Omega(n)}$, trong đó $\Omega(n)$ đếm các ước nguyên tố, mỗi ước được đếm số lần bằng số mũ của nó. Hãy tìm các chuỗi của $\mu(n)^2$ và $\lambda(n)$ từ các tích Euler của chúng. Tích của hai chuỗi là gì, và điều này nói gì về $\mu^2 * \lambda$?
:::

::: exercise exr:ands-sqrt-sum {level=1}
Hãy chứng tỏ rằng $\sum_{n \le x} \sqrt n = \frac23 x^{3/2} + O(\sqrt x)$ với $x \ge 1$. Hãy so sánh hai vế khi $x = 100$.
:::

::: exercise exr:ands-loglog {level=1}
Hãy chứng tỏ rằng $\sum_{2 \le n \le x} \frac{1}{n \log n} = \log \log x + c + O\big( \frac{1}{x \log x} \big)$ với $x \ge 2$ và một hằng số $c$. Dùng @eq:ands-harmonic và $f(t) = \frac{1}{\log t}$.
:::

::: exercise exr:ands-gap {level=2}
Với mỗi $\delta$ sao cho $0 \le \delta \le 1$, hãy tìm một chuỗi Dirichlet có $\sigma_a - \sigma_c = \delta$. Gợi ý: cộng hai chuỗi mà bạn đã biết.
:::

::: exercise exr:ands-growth {level=2}
Giả sử $\sum a_n$ phân kỳ, nên $\sigma_c \ge 0$. Đặt $A(x) = \sum_{n \le x} a_n$. Hãy chứng tỏ rằng $\sigma_c = \limsup_{x \to \infty} \frac{\log \lvert A(x) \rvert}{\log x}$, với $\log 0 = -\infty$. Vì sao công thức sai với $a_n = 2^{-n}$?
:::

::: exercise exr:ands-phi-mean {level=2}
1. Hãy chứng tỏ rằng giá trị trung bình của $\frac{\varphi(n)}{n}$ là $\frac{6}{\pi^2}$, với một sai số $O(\frac{\log x}{x})$ cho trung bình theo các $n \le x$, với $x \ge 2$.
2. Hãy dùng phép lấy tổng từng phần để tìm $\sum_{n \le x} \varphi(n)$ với một sai số $O(x \log x)$.
:::

::: exercise exr:ands-two-omega-sum {level=2}
1. Hãy chứng tỏ rằng $2^{\omega(n)} = \sum_{d^2 \mid n} \mu(d)\, \tau(\frac{n}{d^2})$.
2. Hãy chứng tỏ rằng $\sum_{n \le x} 2^{\omega(n)} = \frac{6}{\pi^2}\, x \log x + O(x)$ với $x \ge 2$.
3. Hãy tìm số hạng tiếp theo, với một sai số $O(\sqrt x \log x)$.
:::

::: exercise exr:ands-circle {level=2}
Hãy chứng minh @prop:ands-circle bằng các hình vuông của @fig:ands-circle. Hãy chỉ ra một hằng số cụ thể cho sai số.
:::

::: exercise exr:ands-omega-mean {level=2}
Hãy chứng tỏ rằng trung bình của $\omega(n)$ theo $n \le x$ là $\log \log x + B + O(\frac{1}{\log x})$ với $x \ge 2$.
:::

::: exercise exr:ands-turan {level=3}
Hãy chứng minh định lý Turán: với hầu hết mọi $n \le x$, số $\omega(n)$ sai khác $L = \log \log x$ không quá $L^{3/4}$. Số các ngoại lệ, chia cho $x$, tiến tới 0.

1. Hãy chứng tỏ rằng $\sum_{n \le x} \omega(n)^2 \le x (P^2 + P)$ với $P = \sum_{p \le x} \frac1p$.
2. Hãy chứng tỏ rằng $\sum_{n \le x} (\omega(n) - L)^2 = O(xL)$ với $x \ge 16$.
3. Hãy đếm các số $n \le x$ có $\lvert \omega(n) - L \rvert > L^{3/4}$.
:::

::: exercise exr:ands-lcm {level=3}
Theo T1 (@exr:cheb-lcm), $\log \operatorname{lcm}(1, 2, \dots, n) = \psi(n)$. Hãy chỉ dùng công thức thứ nhất của @eq:ands-mertens-first để tìm các hằng số $0 < c < C$ sao cho $cn \le \psi(n) \le Cn$ với mọi $n$ đủ lớn. Gợi ý: xét các số nguyên nằm giữa $\frac nK$ và $n$.
:::

::: exercise exr:ands-tau-size {level=3}
1. Cho $0 < \delta < 1$. Hãy chứng tỏ rằng $\tau(n) \le n^\delta \big( 1 + \frac{1}{\delta \log 2} \big)^{2^{1/\delta}}$. Gợi ý: $\frac{\tau(n)}{n^\delta}$ là một tích theo các số nguyên tố, và các thừa số với $p^\delta \ge 2$ không vượt quá 1.
2. Hãy chứng tỏ rằng $\log \tau(n) \le (1 + o(1))\, \log 2 \cdot \frac{\log n}{\log \log n}$ khi $n \to \infty$.
3. Hãy chứng tỏ rằng các tích của những số nguyên tố đầu tiên đạt tới độ lớn này.
:::

::: exercise exr:ands-zeros {level=3}
1. Cho $F(s) = \sum a_n n^{-s}$ hội tụ ở đâu đó. Giả sử $F(s_k) = 0$ với vô hạn $s_k$ có phần thực $\sigma_k > \sigma_a + 1$ và $\sigma_k \to \infty$. Hãy chứng tỏ rằng mọi $a_n$ đều bằng 0.
2. Hãy dùng $1 - 2^{-s}$ để chứng tỏ rằng có vô hạn không điểm trong một nửa mặt phẳng thì chưa đủ.
:::

::: exercise exr:ands-dirichlet-paper {level=4 source=dirichlet1849}
Hãy đọc xem nguồn tìm giá trị trung bình của $\tau(n)$ và của $\varphi(n)$ thế nào. Hãy viết một bản tường trình gồm các phần sau.

1. So sánh chứng minh của nguồn cho $\tau$ với chứng minh của chúng tôi. Mỗi bước của @lem:ands-hyperbola xuất hiện ở đâu?
2. Chia $n$ cho $1, 2, \dots, n$. Với tỉ lệ nào của các số $d$ này thì số dư nhỏ hơn $\frac d2$? Hãy dùng $D(2n)$ và $D(n)$ để chứng tỏ rằng tỉ lệ đó tiến tới $2 - 2 \log 2 = 0.6137$, và cho một số hạng sai số.
:::

::: exercise exr:ands-mertens-paper {level=4 source=mertens1874}
Mertens không dùng hai trung bình có trọng số của chúng tôi. Cách của ông bắt đầu với chuỗi $\sum_p p^{-1-\delta}$ và phần của nó với $p > x$.

1. Hãy dùng @eq:ands-mertens-first để chứng tỏ rằng với $x \ge 2$ cố định và $\delta \to 0$, ta có $\sum_{p > x} \frac{1}{p^{1 + \delta}} = \int_x^\infty \frac{dt}{t^{1 + \delta} \log t} + O(\frac{1}{\log x})$.
2. Hãy chứng tỏ rằng tích phân là $-\log \delta - \log \log x - \gamma + o(1)$. Dùng @eq:ands-mean-h.
3. Hãy suy ra @lem:ands-mertens-constant.
4. Hãy đọc nguồn, và nói nguồn tìm hằng số Euler thế nào và có cận nào cho sai số.
:::

::: exercise exr:ands-circle-error {level=2 compute=true}
Cho $E(x)$ là số điểm nguyên với $a^2 + b^2 \le x$ trừ đi $\pi x$. Hãy tính $E(x)$ với mọi số nguyên $x \le 10^6$. Hãy in các giá trị lớn nhất của $\lvert E(x) \rvert\, x^{-1/2}$ và $\lvert E(x) \rvert\, x^{-1/4}$, cùng căn bậc hai của trung bình của $E^2$ tới $10^k$. Bạn thấy lũy thừa nào của $x$?
:::

::: exercise exr:ands-lean {level=2 lean=true}
Hãy chứng minh trong Lean rằng $\sum_{d \mid n} \Lambda(d) = \log n$ với $n \ge 1$ (hãy tìm điều này trong Mathlib). Sau đó hãy chứng minh bước đầu tiên của định lý Mertens thứ nhất: $\sum_{n \le N} \log n = \sum_{d \le N} \Lambda(d) \lfloor \frac Nd \rfloor$.
:::

## Thảo luận

- Hãy giải thích cho một người bạn vì sao trung bình của $\tau(n)$ tăng, dù có vô hạn $n$ chỉ có hai ước.
- Bạn dạy phép lấy tổng từng phần cho một lớp đã biết tích phân từng phần. Bạn vẽ hình nào, và bạn tính tổng nào trước tiên?
- Dự án: hãy chọn một hàm số học không có trong bảng của chúng tôi, chẳng hạn số cách viết $n$ thành tích của ba thừa số. Hãy tìm chuỗi của nó, đoán trung bình của nó, và kiểm tra phỏng đoán bằng một chương trình.
