---
title: "Tóm tắt"
source: content/N23-special-functions-asymptotics-approximation/05-asymptotic-expansions/summary.md
source_hash: "805f562a"
translator: agent
reviewed_by: ""
---

- Một thang là một dãy hàm $\varphi_n$ với $\varphi_{n+1} = o(\varphi_n)$. Khai triển $f \sim \sum a_n \varphi_n$ có nghĩa là với mỗi $N$, sai số sau $N$ số hạng là $O(\varphi_N)$ (@def:asxp-scale, @def:asxp-expansion). Đây là một phát biểu về một giới hạn với số số hạng cố định, và chuỗi có thể phân kỳ.
- Các hệ số là duy nhất, còn hàm thì không duy nhất (@prop:asxp-unique). Một hàm nhỏ hơn mọi bậc của thang, chẳng hạn $e^{-x}$ so với các lũy thừa của $\frac1x$, không làm thay đổi hệ số nào.
- Các khai triển theo các lũy thừa của $\frac1z$ có thể cộng, nhân và chia (@prop:asxp-algebra), và có thể lấy tích phân (@prop:asxp-integration). Có thể lấy đạo hàm các khai triển này nếu hàm chỉnh hình trong một hình quạt, với một phần mất đi ở biên của hình quạt (@thm:asxp-differentiation). Một khai triển đúng đều theo mọi hướng thì hội tụ (@prop:asxp-convergent).
- Mỗi dãy hệ số đều thuộc về một hàm chỉnh hình trong đĩa đơn vị có vết cắt (@thm:asxp-borel-ritt).
- Bổ đề Watson: nếu $f(t) \sim \sum a_n t^{\lambda_n - 1}$ khi $t \to 0+$ thì $\int_0^\infty e^{-zt} f(t) \, dt \sim \sum a_n \Gamma(\lambda_n) z^{-\lambda_n}$ khi $z \to \infty$, đều với $|\operatorname{Arg} z| \le \frac\pi2 - \delta$ (@thm:asxp-watson). Từ một cận của sai số của $f$ ta suy ra một cận của sai số của tích phân (@prop:asxp-watson-bound).
- Nếu $f$ chỉnh hình với $|\operatorname{Arg} t| < \beta$ thì khai triển đúng với $|\operatorname{Arg} z| < \frac\pi2 + \beta - \delta$ (@thm:asxp-watson-sector). Trên một vòng quanh trục âm, thừa số là $\frac{1}{\Gamma(1 - \lambda_n)}$, và mọi $\lambda_n$ thực đều được phép (@thm:asxp-loop).
- Với $q \sim 1 + \sum q_k x^{-k}$, phương trình $w'' = qw$ có các nghiệm $w_\pm \sim e^{\pm x} x^{\pm q_1/2} \sum a_k^\pm x^{-k}$. Nghiệm giảm về 0 là duy nhất, và nghiệm tăng là duy nhất sai khác một bội của nghiệm giảm về 0 (@thm:asxp-irregular). Với $q \sim -1 + \sum q_k x^{-k}$, có hai nghiệm $w_\pm \sim e^{\pm ix} x^{\mp i q_1/2} \sum a_k^\pm x^{-k}$, mỗi nghiệm là duy nhất, và chúng dao động (@cor:asxp-oscillating).
- Sai số của chuỗi Euler cho $S(x)$ có dấu của số hạng bị bỏ đầu tiên và có giá trị tuyệt đối nhỏ hơn số hạng đó. Tổng riêng với $\lfloor \frac1x \rfloor$ số hạng có sai số dưới $\frac{e}{\sqrt x} e^{-1/x}$ (@prop:asxp-euler-error).
- Hàm $S$ có bước nhảy $-\frac{2\pi i}{y} e^{-1/y}$ qua vết cắt tại $-y$. Thác triển của hàm này vẫn có khai triển đó khi $|\arg x| \le \frac{3\pi}2 - \delta$, và một hàm mũ xuất hiện tại $\arg x = \pi$ (@prop:asxp-euler-jump). Đây là hiện tượng Stokes.
- Phép lặp $y = g(y)$ với đạo hàm của $g$ nhỏ cho khai triển của các nghiệm: $x_k = k\pi + \frac{1}{k\pi} - \frac{4}{3(k\pi)^3} + O(k^{-5})$ đối với $x \tan x = 1$ (@prop:asxp-tangent-roots), và $W(y) = \ln y - \ln \ln y + \frac{\ln \ln y}{\ln y} + \cdots$ đối với $W e^W = y$ (@prop:asxp-lambert).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S(x)$ | tích phân $\int_0^\infty \frac{e^{-t}}{1 + xt} \, dt$ | @sec:asxp-opening |
| $s_N(x)$ | tổng của $N$ số hạng đầu tiên của $\sum (-1)^n n! \, x^n$ | @sec:asxp-opening |
| $\varphi_n$ | các hàm của một thang tiệm cận | @sec:asxp-definition |
| $f \sim \sum a_n \varphi_n$ | chuỗi là một khai triển tiệm cận của $f$ | @sec:asxp-definition |
| $\operatorname{Arg} z$, $\operatorname{Log} z$ | acgumen chính trong $(-\pi, \pi]$ và lôgarit chính | @sec:asxp-borel-ritt |
| $I(x)$ | tích phân $\int_0^\infty e^{-xt} \frac{dt}{\sqrt{t(1 + t)}}$ | @sec:asxp-watson |
| $H_{r,\eta}$ | chu tuyến Hankel với bán kính $r$ và các tia theo các góc $\pm(\pi - \eta)$ | @sec:asxp-loop |
| $J(x)$ | tích phân trên một vòng $\frac{1}{2\pi i} \int e^{xt} f(t) \, dt$ | @sec:asxp-loop |
| $\kappa$, $\rho$, $a_k^\pm$ | tốc độ, số mũ và các hệ số của một nghiệm ở vô cùng | @sec:asxp-ode |
| $w_+$, $w_-$ | hai nghiệm của $w'' = qw$ có khai triển cho trước | @sec:asxp-ode |
| $R_N(x)$ | sai số $S(x) - s_N(x)$ | @sec:asxp-stokes |
| $S_\pm(-y)$ | các giới hạn của $S$ tại $-y$ từ phía trên và từ phía dưới | @sec:asxp-stokes |
| $\tilde S$ | thác triển của $S$ lên $\lvert \arg x \rvert < \frac{3\pi}2$ | @sec:asxp-stokes |
| $W(y)$ | hàm $W$ của Lambert, nghiệm của $W e^W = y$ | @sec:asxp-roots |
