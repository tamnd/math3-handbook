---
title: Bài tập
source: content/N1-calculus/09-taylor/exercises.md
source_hash: "aa021394"
translator: agent
reviewed_by: ""
---

::: exercise exr:tay-polynomial-practice {level=1}
Tìm đa thức Taylor $T_3$ của mỗi hàm số tại điểm đã cho.

1. $x^4$ tại $a = 1$.
2. $1/x$ tại $a = 1$.
3. $\sqrt x$ tại $a = 4$.
4. $(1 + x)^{-2}$ tại $a = 0$.
:::

::: exercise exr:tay-cbrt-bound {level=1}
1. Tìm $T_2$ của $\sqrt[3]{1 + x}$ tại 0.
2. Dùng @cor:tay-bound để chặn sai số của $T_2(0.1)$ khi dùng làm xấp xỉ của $\sqrt[3]{1.1}$.
3. So sánh chặn với sai số thực. Một máy tính bỏ túi cho $\sqrt[3]{1.1} = 1.0322801\ldots$.
:::

::: exercise exr:tay-second-test-practice {level=1}
Tìm các điểm tới hạn của mỗi hàm số, và quyết định bằng @thm:second-derivative-test điểm nào là cực đại địa phương và điểm nào là cực tiểu địa phương. Chỉ ra những chỗ tiêu chuẩn không cho câu trả lời.

1. $x^4 - 4x^3 + 4x^2$.
2. $x^3 - 3x$.
3. $x^5$.
4. $x^4$.
:::

::: exercise exr:tay-o-practice {level=1}
Quyết định xem khẳng định nào đúng khi $x \to 0$, và giải thích.

1. $x^3 + x^4 = o(x^2)$.
2. $x^2 = O(x^3)$.
3. $x^2/(1 + x) = O(x^2)$.
4. $|x|^{3/2} = o(x)$.
5. $o(x^2) + o(x^3) = o(x^3)$.
:::

::: exercise exr:tay-sin-cubic {level=2 source=spivak2008}
Dùng các đạo hàm của $\sin$ từ Chương 16.

1. Chứng minh rằng $|\sin x - (x - x^3/6)| \le 0.5^5/120 < 2.7 \times 10^{-4}$ với $|x| \le 0.5$.
2. Một máy tính bỏ túi cho $\sin 0.5 = 0.4794255\ldots$. So sánh sai số thực tại $0.5$ với chặn.
3. Vì sao chặn dùng lũy thừa 5 mà không dùng lũy thừa 4?
:::

::: exercise exr:tay-limits {level=2}
Tính các giới hạn bằng đa thức Taylor và @thm:taylor-peano. Dùng các đạo hàm của $\exp$, $\sin$ và $\cos$ từ Chương 16.

1. $\displaystyle\lim_{x \to 0} \frac{\sin x - x}{x^3}$.
2. $\displaystyle\lim_{x \to 0} \frac{1 - \cos x}{x^2}$.
3. $\displaystyle\lim_{x \to 0} \frac{\exp(x) - 1 - x}{x^2}$.
4. $\displaystyle\lim_{x \to 0} \frac{\sqrt[3]{1 + x} - 1 - x/3}{x^2}$.
:::

::: exercise exr:tay-derivatives-from-series {level=2}
1. Cho $f(x) = 1/(1 + x^2)$. Tìm $f^{(10)}(0)$ và $f^{(11)}(0)$ bằng @ex:tay-uniqueness.
2. Cho $g(x) = x^2/(1 - x^3)$. Tìm đa thức Taylor $T_9$ của $g$ tại 0 bằng @prop:taylor-uniqueness, và tìm $g^{(8)}(0)$.
:::

::: exercise exr:tay-inequalities {level=2}
Dùng các đạo hàm của $\exp$, $\sin$ và $\cos$ từ Chương 16. Chứng minh các bất đẳng thức bằng @thm:taylor-lagrange.

1. $\exp(x) \ge 1 + x$ với mọi số thực $x$, và dấu bằng chỉ xảy ra tại 0.
2. $\cos x \ge 1 - x^2/2$ với mọi số thực $x$.
3. $\sin x \ge x - x^3/6$ với mọi $x \ge 0$.
:::

::: exercise exr:tay-compute-e {level=2 compute=true}
Viết một chương trình tính $e$ tới 50 chữ số thập phân với một chặn đã được chứng minh.

1. Tính $s_n = \sum_{k=0}^{n} 1/k!$ dưới dạng một phân số chính xác, chẳng hạn bằng `fractions.Fraction` của Python.
2. Dùng @eq:tay-e-error để tìm $n$ nhỏ nhất với $3/(n+1)! < 10^{-51}$.
3. In các chữ số thập phân của $s_n$ và của $s_n + 3/(n+1)!$, và đọc ra 50 chữ số thập phân đầu tiên của $e$ mà hai số này có chung.
4. Giải thích vì sao chặn $3/(n+1)! < 10^{-50}$ nói chung không đủ để chắc chắn về chữ số thập phân thứ 50.
:::

::: exercise exr:tay-higher-test {level=3}
Cho $n \ge 2$, cho $f$ khả vi $n - 1$ lần trên một khoảng mở chứa $c$, và giả sử $f^{(n)}(c)$ tồn tại. Giả sử $f'(c) = f''(c) = \dots = f^{(n-1)}(c) = 0$ và $f^{(n)}(c) \ne 0$.

1. Nếu $n$ chẵn và $f^{(n)}(c) > 0$, chứng minh rằng $f$ có cực tiểu địa phương ngặt tại $c$.
2. Nếu $n$ chẵn và $f^{(n)}(c) < 0$, chứng minh rằng $f$ có cực đại địa phương ngặt tại $c$.
3. Nếu $n$ lẻ, chứng minh rằng $f$ không có cực trị địa phương tại $c$.
4. Áp dụng tiêu chuẩn tại 0 cho $x^5 - x^4$ và cho $x^3 + x^5$.
:::

::: exercise exr:tay-e-irrational {level=3}
Đây là chứng minh của Fourier rằng $e$ là số vô tỉ.

1. Đặt $s_n = \sum_{k=0}^{n} 1/k!$. Chứng minh rằng $n!\, s_n$ là một số nguyên với mọi $n$.
2. Dùng @eq:tay-e-error để chứng minh rằng $0 < n!\,(e - s_n) < 3/(n + 1)$.
3. Giả sử $e = p/q$ với các số nguyên $p, q \ge 1$. Áp dụng phần 2 với $n = \max(q, 2)$, và suy ra một mâu thuẫn.
:::

::: exercise exr:tay-log-series {level=3}
Dùng hàm lôgarit $\ln$ từ Chương 16, với $\ln 1 = 0$ và $\ln'(x) = 1/x$ với $x > 0$. Cho $f(x) = \ln(1 + x)$ trên $(-1, \infty)$.

1. Chứng minh rằng $f^{(k)}(x) = (-1)^{k-1} (k - 1)!\, (1 + x)^{-k}$ với $k \ge 1$, và tìm $T_n$ tại 0.
2. Dùng dạng Lagrange để chứng minh rằng $R_n(x) \to 0$ khi $n \to \infty$ với $0 \le x \le 1$. Suy ra $\ln 2 = 1 - \tfrac12 + \tfrac13 - \tfrac14 + \cdots$.
3. Chứng tỏ rằng với $x = -0.9$, dạng Lagrange không cho $R_n(x) \to 0$ bằng lập luận này.
4. Dùng dạng Cauchy để chứng minh rằng $|R_n(x)| \le |x|^{n+1}/(1 + x)$ với $-1 < x < 0$, và do đó $R_n(x) \to 0$.
:::

::: exercise exr:tay-bump {level=3}
Cho $g(x) = \exp(-1/x)$ với $x > 0$ và $g(x) = 0$ với $x \le 0$. Dùng các sự kiện về $\exp$ từ Chương 16.

1. Chứng minh rằng $g$ trơn trên $\mathbb{R}$ và $g^{(k)}(0) = 0$ với mọi $k$. Làm theo @ex:tay-flat.
2. Chứng minh rằng $h(x) = g(x)\, g(1 - x)$ trơn, dương trên $(0, 1)$, và bằng 0 bên ngoài $(0, 1)$.
3. Chứng minh rằng $H(x) = g(x)/\big(g(x) + g(1 - x)\big)$ trơn, với $H = 0$ trên $(-\infty, 0]$, $H = 1$ trên $[1, \infty)$, và $0 < H < 1$ trên $(0, 1)$.
:::

::: exercise exr:tay-borel {level=4 source=borel1895}
Cho $(a_k)_{k \ge 0}$ là một dãy số thực bất kỳ. Chứng minh rằng tồn tại một hàm trơn $f$ trên $\mathbb{R}$ với $f^{(k)}(0) = a_k$ với mọi $k$. Đây là định lý Borel năm 1895. Chuỗi Taylor của $f$ tại 0 có thể phân kỳ với mọi $x \ne 0$, như khi $a_k = (k!)^2$.
:::
