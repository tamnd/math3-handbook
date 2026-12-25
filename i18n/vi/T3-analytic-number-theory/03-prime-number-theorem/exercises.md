---
title: "Bài tập"
source: content/T3-analytic-number-theory/03-prime-number-theorem/exercises.md
source_hash: "d26def6b"
translator: agent
reviewed_by: ""
---

::: exercise exr:anpt-prime-sum {level=1}
Hãy chứng tỏ rằng $\sum_{p \le x} p \sim \frac{x^2}{2 \log x}$.
:::

::: exercise exr:anpt-log-square {level=1}
Hãy chứng tỏ rằng $\int_2^x \frac{dt}{\log^2 t} = \frac{x}{\log^2 x} + O\big( \frac{x}{\log^3 x} \big)$ với $x \ge 2$.
:::

::: exercise exr:anpt-doubling {level=1}
Hãy chứng tỏ rằng $\pi(2x) - \pi(x) \sim \pi(x)$.
:::

::: exercise exr:anpt-powers-of-two {level=1}
Với mọi $n$ lớn, có một lũy thừa của 2 giữa $p_n$ và $p_{n + 1}$ không?
:::

::: exercise exr:anpt-transfer-log {level=2}
Giả sử $\psi(x) = x + O\big( \frac{x}{\log^2 x} \big)$ với $x \ge 2$. Hãy chứng tỏ rằng $\pi(x) = \operatorname{li}(x) + O\big( \frac{x}{\log^3 x} \big)$.
:::

::: exercise exr:anpt-minus-one {level=2}
Chương 7 chứng tỏ nhiều hơn $\pi(x) = \operatorname{li}(x) + O\big( \frac{x}{\log^3 x} \big)$. Ở đây hãy giả sử điều này, và cho $a$ là một số thực.

1. Hãy chứng tỏ rằng $\pi(x) - \frac{x}{\log x - a} = (1 - a) \frac{x}{\log^2 x} + O_a\big( \frac{x}{\log^3 x} \big)$ với $x$ lớn. Giá trị $a$ nào là tốt nhất?
2. Hãy so sánh $a = 1$ với giá trị $a = 1.08366$ của Legendre khi $x = 10^6$ và $10^{12}$.
:::

::: exercise exr:anpt-dense {level=2}
Hãy chứng tỏ rằng các phân số $\frac pq$ với các số nguyên tố $p$ và $q$ trù mật trong tập các số thực dương.
:::

::: exercise exr:anpt-reciprocal-log {level=2}
1. Hãy chứng tỏ rằng $\sum_p \frac{1}{p \log p}$ hội tụ.
2. Hãy chứng tỏ rằng phần của tổng với $p > x$ tương đương với $\frac{1}{\log x}$ khi $x \to \infty$. Tổng tới $10^7$ là $1.5746$. Hãy ước lượng cả tổng.
:::

::: exercise exr:anpt-mobius-to-psi {level=2}
Giả sử $M(x) = o(x)$. Hãy chứng minh $\psi(x) \sim x$ bằng @eq:anpt-mobius-bridge và @lem:ands-hyperbola. Gợi ý: trước hết lấy $b \le z$ với $z$ cố định.
:::

::: exercise exr:anpt-k-primes {level=2}
Cho $k \ge 1$ cố định, và gọi $\pi_k(x)$ là số các $n \le x$ là tích của $k$ số nguyên tố, trong đó các số nguyên tố có thể bằng nhau. Hãy chứng tỏ rằng $\pi_k(x) \sim \frac{x\, (\log \log x)^{k - 1}}{(k - 1)!\, \log x}$.

Gợi ý: viết $n = mq$ với số nguyên tố lớn nhất $q$, và chứng tỏ rằng $\frac xm \ge x^{1/k}$.
:::

::: exercise exr:anpt-newman-power {level=3}
Giả sử $a_n \to 0$, và đặt $f(w) = \sum_{n = 0}^\infty a_n w^n$ với $\lvert w \rvert < 1$. Giả sử $f$ thác triển được thành một hàm chỉnh hình trên một tập mở chứa đĩa đơn vị mở và điểm 1. Hãy chứng tỏ rằng $\sum a_n$ hội tụ về $f(1)$.

Gợi ý: dùng một đường tròn nhỏ $\lvert w - 1 \rvert = R$ và thừa số $w^{-N} \frac{(w - w_+)(w - w_-)}{R^2}$, trong đó $w_+$ và $w_-$ là các điểm của đường tròn này có $\lvert w \rvert = 1$.
:::

::: exercise exr:anpt-liouville {level=3}
Đặt $\lambda(n) = (-1)^{\Omega(n)}$ như trong @exr:ands-squarefree-series, và $L(x) = \sum_{n \le x} \lambda(n)$. Hãy chứng tỏ $L(x) = o(x)$ bằng hai cách: bằng @thm:anpt-tauberian, và bằng $\lambda(n) = \sum_{d^2 \mid n} \mu(\frac{n}{d^2})$ cùng với $M(x) = o(x)$.
:::

::: exercise exr:anpt-one-sided {level=3}
Giả sử $a_n$, $F$ và $c$ thỏa mãn các giả thiết của @thm:anpt-tauberian, không kể điều kiện của phần (b).

1. Hãy chứng tỏ rằng $\frac{A(x)}{x} \to c$ nếu mọi $a_n$ đều là số thực và $a_n \ge -1$.
2. Hãy chứng tỏ điều tương tự với $a_n$ phức thỏa mãn $\lvert a_n \rvert \le K$ với mọi $n$.
3. Điều kiện nào không được thỏa mãn trong @ex:anpt-signs?
:::

::: exercise exr:anpt-ordered-products {level=3}
Gọi $h(n)$ là số các tích có thứ tự trong @sec:anpt-wiener-ikehara, và đặt $F(s) = \sum h(n) n^{-s}$.

1. Hãy chứng tỏ rằng $\zeta(\rho) = 2$ với đúng một số thực $\rho > 1$, và $F(s) = \frac{1}{2 - \zeta(s)}$ với $\sigma > \rho$.
2. Hãy chứng tỏ rằng $\zeta(\rho + it) \ne 2$ với mọi số thực $t \ne 0$. Gợi ý: xét $n = 2$ và $n = 3$.
3. Hãy kết luận rằng $\sum_{n \le x} h(n) \sim C x^\rho$, và tìm $C$.
:::

::: exercise exr:anpt-elementary {level=4 source=selberg1949}
Hãy hoàn thành chứng minh sơ cấp. Đặt $R(x) = \psi(x) - x$ và $V(u) = e^{-u} R(e^u)$.

1. Hãy chứng tỏ $\lvert R(x) \rvert \log^2 x \le \sum_{n \le x} \Lambda_2(n)\, \lvert R(\frac xn) \rvert + O(x \log x)$. Hãy dùng @eq:anpt-selberg-lambda tại $x$ và tại mọi $\frac xm$.
2. Hãy thay $\Lambda_2(n)$ bằng $2 \log n$ và thay tổng bằng một tích phân: $\xi^2 \lvert V(\xi) \rvert \le 2 \int_0^\xi (\xi - u)\, \lvert V(u) \rvert\, du + O(\xi)$ với $\xi \ge 1$.
3. Hãy chứng tỏ rằng $\big\lvert \int_a^b V(u)\, du \big\rvert$ bị chặn với $0 \le a < b$. Hãy chứng tỏ rằng $\lvert V(u + v) \rvert \le \lvert V(u) \rvert + v + O(\frac1u)$ với $0 \le v \le \log 2$ và $u \ge 1$.
4. Đặt $\alpha = \limsup \lvert V(u) \rvert$. Hãy chứng tỏ rằng $\alpha > 0$ dẫn đến mâu thuẫn.
5. Hãy đọc nguồn và [@erdos1949]. Mỗi bước của bạn xuất hiện ở đâu?
:::

::: exercise exr:anpt-zagier {level=4 source=zagier1997}
1. Nguồn có sáu bước và một định lý giải tích. Hãy tìm từng phần đó trong cuốn này.
2. Nguồn dùng $\sum_p \frac{\log p}{p^s}$ thay cho $-\frac{\zeta'(s)}{\zeta(s)}$. Hãy chứng tỏ rằng hiệu của chúng chỉnh hình với $\sigma > \frac12$.
3. Nguồn chứng tỏ $\zeta(1 + it) \ne 0$ bằng một lũy thừa bậc bốn. Hãy viết ra đầy đủ, và so sánh với $3 + 4 \cos \alpha + \cos 2\alpha \ge 0$.
4. Nguồn xử lý phần của chu tuyến ở gần $\pm iR$ như thế nào? Hãy bổ sung chi tiết còn thiếu.
:::

::: exercise exr:anpt-count-program {level=2 compute=true}
Hãy viết @alg:anpt-prime-count thành một chương trình, thử nó với bảng trong @sec:anpt-opening, và tính $\pi(10^{10})$. Hãy đếm các phép trừ với $x = 10^8$ và $x = 10^{10}$.
:::

::: exercise exr:anpt-lean {level=2 lean=true}
Mathlib có định lý số nguyên tố dưới tên `Chebyshev.isEquivalent_theta_id`, và một cận cho $\psi(x) - \theta(x)$ dưới tên `Chebyshev.abs_psi_sub_theta_le_sqrt_mul_log`. Hãy chứng minh trong Lean rằng từ $\theta(x) \sim x$ suy ra $\psi(x) \sim x$.
:::

## Thảo luận

- Hãy giải thích cho một người bạn vì sao các số nguyên tố không theo quy luật khi xét từng số mà lại đều đặn khi lấy trung bình.
- Bạn có mười phút để trình bày chứng minh trong một buổi seminar. Bạn trình bày đầy đủ bước nào, và những bước nào bạn chỉ phát biểu?
- Dự án: lấy các số nguyên tố có dạng $4n + 1$, hoặc các cặp số nguyên tố $p, p + 2$. Hãy đoán một mật độ như Gauss đã làm, và thử nó bằng một chương trình. Phương pháp của chương này có thể chứng minh những dự đoán nào của bạn?
