---
title: "Tóm tắt"
source: content/N23-special-functions-asymptotics-approximation/02-euler-maclaurin/summary.md
source_hash: "0cad819c"
translator: agent
reviewed_by: ""
---

- Các đa thức Bernoulli thỏa mãn $B_n' = n B_{n-1}$, $B_n(x + 1) - B_n(x) = n x^{n-1}$ và $B_n(1 - x) = (-1)^n B_n(x)$ (@prop:eums-bernoulli-rules). Hàm $B_{2m}(x) - B_{2m}$ không đổi dấu trên $[0, 1]$ (@lem:eums-sign).
- Với các số nguyên $a < b$, ta có $\sum_{k=a}^{b} f(k) = \int_a^b f \, dx + \frac{f(a) + f(b)}{2} + \sum_{j=1}^{m} \frac{B_{2j}}{(2j)!} (f^{(2j-1)}(b) - f^{(2j-1)}(a)) + E_m$ (@thm:eums-euler-maclaurin). Sai số $E_m$ là một tích phân của $B_{2m+2} - \tilde B_{2m+2}$ nhân với $f^{(2m+2)}$ (@cor:eums-remainder).
- Nếu $f^{(2m+2)}$ và $f^{(2m+4)}$ cùng $\ge 0$ hoặc cùng $\le 0$, thì $E_m$ nằm giữa 0 và số hạng bị bỏ đầu tiên (@thm:eums-sign-of-error).
- Một tổng với cận trên $n$ bằng một hằng số cộng với các số hạng chỉ phụ thuộc vào $n$ (@prop:eums-constant). Mười số hạng cho $\gamma$ đến mười hai chữ số thập phân (@ex:eums-gamma).
- Công thức cho $\zeta(s)$ với $\operatorname{Re} s > 1 - 2m$, và cho $\zeta(1 - n) = -B_n/n$ với $n \ge 2$ (@thm:eums-zeta). Với $s$ phức, sai số có giá trị tuyệt đối không vượt quá số hạng tiếp theo nhân với $\frac{|s + 2m + 1|}{\sigma + 2m + 1}$ (@prop:eums-zeta-error).
- Ta có $\operatorname{Log} \Gamma(z) = (z - \frac12) \operatorname{Log} z - z + \frac12 \ln 2\pi + \frac{1}{12z} - \cdots$ trong mặt phẳng có vết cắt. Sai số có giá trị tuyệt đối không vượt quá số hạng bị bỏ đầu tiên nhân với $\sec^{2m}(\theta/2)$ (@thm:eums-stirling). Khi không lấy số hạng nào của chuỗi, sai số là hàm Binet, một biến đổi Laplace với $\operatorname{Re} z > 0$ (@prop:eums-binet).
- Ta có $\frac{\Gamma(z + a)}{\Gamma(z + b)} = z^{a-b} (1 + O(\frac1z))$ trong mỗi hình quạt tách khỏi trục âm (@cor:eums-ratio), và $|\Gamma(\sigma + it)|$ xấp xỉ bằng $\sqrt{2\pi} \, |t|^{\sigma - 1/2} e^{-\pi |t|/2}$ với $|t|$ lớn (@cor:eums-vertical).
- Chuỗi Stirling phân kỳ với mọi $z$. Số hạng nhỏ nhất của chuỗi tại $x > 0$ ở gần $j = \pi x$, và có độ lớn khoảng $\frac{e^{-2\pi x}}{\pi \sqrt x}$ (@prop:eums-divergence). Một đối số lớn hơn cho nhiều chữ số hơn, còn nhiều số hạng hơn thì không.
- Đối với một hàm chỉnh hình trong dải $|\operatorname{Im} z| < a$, sai số của quy tắc hình thang không vượt quá $\frac{2M}{e^{2\pi a n} - 1}$ trong trường hợp tuần hoàn và $\frac{2M}{e^{2\pi a/h} - 1}$ trên đường thẳng (@thm:eums-trapezoid-periodic, @thm:eums-trapezoid-line).
- Ta có $\sum_{n \ge 0} f(n) = \int_0^\infty f \, dx + \frac{f(0)}{2} + i \int_0^\infty \frac{f(iy) - f(-iy)}{e^{2\pi y} - 1} \, dy$ khi độ tăng của $f$ có một cận thích hợp (@thm:eums-abel-plana).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $B_n(x)$ | đa thức Bernoulli bậc $n$ | @sec:eums-bernoulli-polynomials |
| $\tilde B_n(x)$ | hàm Bernoulli tuần hoàn $B_n(x - \lfloor x \rfloor)$ | @sec:eums-bernoulli-polynomials |
| $T_j$ | số hạng hiệu chỉnh ứng với số Bernoulli $B_{2j}$ | @sec:eums-formula |
| $E_m$ | sai số sau số hạng hiệu chỉnh $T_m$ | @sec:eums-formula |
| $Q_n(f)$ | tổng hình thang của $f$ với $n$ đoạn | @sec:eums-formula |
| $(s)_n$ | tích $s(s + 1) \cdots (s + n - 1)$ | @sec:eums-constants |
| $\operatorname{Log} \Gamma$ | lôgarit chỉnh hình của $\Gamma$ trên mặt phẳng có vết cắt, nhận giá trị thực trên $(0, \infty)$ | @sec:eums-stirling |
| $R_m(z)$ | sai số của công thức Stirling sau $m - 1$ số hạng của chuỗi | @sec:eums-stirling |
| $\mu(z)$ | hàm Binet, bằng $R_1(z)$ | @sec:eums-stirling |
| $Z_m(s)$ | giá trị xấp xỉ của $\zeta(s)$ với $m$ số hạng hiệu chỉnh | @sec:eums-computing |
