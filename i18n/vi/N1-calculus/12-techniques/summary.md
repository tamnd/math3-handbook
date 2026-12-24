---
title: Tóm tắt
source: content/N1-calculus/12-techniques/summary.md
source_hash: "f975f466"
translator: agent
reviewed_by: ""
---

- Mỗi dòng của bảng nguyên hàm có một lý do, là một đạo hàm từ Chương 7 hoặc Chương 16 (@prop:tech-table). Quy tắc tuyến tính, quy tắc cho $g'/g$ và quy tắc cho $g^r g'$ mở rộng bảng. Cùng một tích phân có thể có các nguyên hàm trông khác nhau nhưng sai khác nhau một hằng số.
- Mỗi hàm hữu tỉ là một đa thức cộng với tổng của các phân thức đơn giản $\frac{A}{(x - a)^k}$ và $\frac{Bx + C}{(x^2 + px + q)^k}$ (@thm:partial-fractions). Vậy nó có một nguyên hàm được xây dựng từ các hàm hữu tỉ, $\ln$ và $\arctan$ (@cor:tech-rational-antiderivative). Hãy chia trước khi bậc của tử số không nhỏ hơn bậc của mẫu số.
- Các công thức hạ bậc cho phép tích phân các lũy thừa của $\sin$ và $\cos$. Phép đổi biến $x = \sin \theta$ khử $\sqrt{1 - x^2}$, và $x = \tan \theta$ khử $1 + x^2$. Hãy kiểm tra dấu của căn bậc hai.
- Tích phân suy rộng là giới hạn của các tích phân trên $[a, b]$ khi $b \to \infty$, hoặc khi một đầu mút dần tới một điểm mà tại đó $f$ không bị chặn (@def:improper-integral). Khi có hai đầu suy rộng, hãy tách ra và lấy hai giới hạn độc lập. $\int_1^\infty x^{-p}$ hội tụ khi $p > 1$, và $\int_0^1 x^{-p}$ hội tụ khi $p < 1$.
- Với $0 \le f \le g$, sự hội tụ của $\int g$ kéo theo sự hội tụ của $\int f$ (@prop:improper-comparison). Hội tụ tuyệt đối kéo theo hội tụ (@prop:tech-absolute-convergence), nhưng điều ngược lại không đúng.
- Tiêu chuẩn tích phân: với $f \ge 0$ giảm, $\sum f(k)$ và $\int_1^\infty f$ cùng hội tụ hoặc cùng phân kỳ, và phần đuôi của tổng nằm giữa hai tích phân (@thm:integral-test). Nó cho $H_n = \ln n + \gamma + \varepsilon_n$ với $\varepsilon_n \approx \frac{1}{2n}$ và hằng số Euler $\gamma \approx 0.5772$ (@cor:euler-constant).
- $\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt \pi$ (@thm:gaussian-integral). Chứng minh lấy đạo hàm dưới dấu tích phân (@lem:tech-differentiate-under).
- Hàm gamma $\Gamma(x) = \int_0^\infty t^{x-1} e^{-t} \, dt$ thỏa mãn $\Gamma(n + 1) = n!$ và $\Gamma(\tfrac12) = \sqrt \pi$ (@def:gamma-function, @prop:gamma-factorial).
- Tích Wallis $\frac21 \cdot \frac23 \cdot \frac43 \cdot \frac45 \cdots = \frac\pi2$ đến từ các tích phân của $\sin^n$ (@thm:wallis-product). Công thức Stirling $n! \sim \sqrt{2\pi n} \, (n/e)^n$ đến từ các hình thang nằm dưới $\ln$, với hằng số lấy từ tích Wallis (@thm:stirling).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\int_{a}^{\infty} f$ | tích phân suy rộng của $f$ trên $[a, \infty)$, giới hạn của các tích phân trên $[a, b]$ khi $b \to \infty$ | @sec:tech-improper |
| $\gamma$ | hằng số Euler, giới hạn của $H_n - \ln n$, khoảng 0.5772 | @sec:tech-integral-test |
| $\Gamma(x)$ | hàm gamma, tích phân của $t^{x - 1} e^{-t}$ trên $(0, \infty)$, với $\Gamma(n + 1) = n!$ | @sec:tech-gamma-stirling |
