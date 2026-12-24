---
title: Tóm tắt
source: content/N1-calculus/15-power-series/summary.md
source_hash: "7ca13101"
translator: agent
reviewed_by: ""
---

- Một chuỗi lũy thừa $\sum c_n (x - a)^n$ hội tụ tuyệt đối bên trong một bán kính $R$ và phân kỳ bên ngoài nó (@def:radius-of-convergence, @prop:ps-radius). Mỗi đầu mút cần được xét riêng.
- Bán kính là $R = 1/\limsup \sqrt[n]{|c_n|}$ (@thm:cauchy-hadamard), và $R = \lim |c_n/c_{n+1}|$ khi giới hạn này tồn tại (@prop:ps-ratio-radius).
- Trên mỗi khoảng đóng $[a - r, a + r]$ với $r < R$, chuỗi hội tụ đều, nên tổng của nó liên tục trên khoảng hội tụ mở (@thm:ps-uniform).
- Một chuỗi lũy thừa có thể lấy đạo hàm và tích phân từng số hạng bên trong bán kính của nó, và các chuỗi mới có cùng bán kính (@thm:power-series-differentiable, @prop:ps-integrate). Tổng là hàm trơn, và $c_n = f^{(n)}(a)/n!$ (@cor:ps-smooth), nên các hệ số là duy nhất.
- Chuỗi Taylor của một hàm trơn $f$ tại $a$ là $\sum f^{(n)}(a)(x - a)^n/n!$ (@def:taylor-series). Nó hội tụ về $f$ khi các đạo hàm tăng không nhanh hơn $M K^n$ (@thm:taylor-series-converges). Một hàm trơn không nhất thiết giải tích: $e^{-1/x^2}$ có chuỗi Taylor bằng 0 tại 0 (@ex:ps-flat).
- Với $\alpha$ hữu tỉ và $|x| < 1$, $(1 + x)^\alpha = \sum \binom{\alpha}{n} x^n$ (@thm:binomial-series). Chuỗi này tính căn nhanh, chẳng hạn $\sqrt 2 = \frac75 \sqrt{1 + 1/49}$.
- Nếu $\sum c_n$ hội tụ thì $\sum c_n x^n \to \sum c_n$ khi $x \to 1^-$ (@thm:abel). Vậy $1 - \frac12 + \frac13 - \cdots = \ln 2$ và $1 - \frac13 + \frac15 - \cdots = \frac{\pi}{4}$. Mệnh đề đảo sai.
- Công thức Machin và phép tính số nguyên với một cận sai số đã được chứng minh cho 1000 chữ số của $\pi$ với 934 số hạng (@alg:machin, @prop:ps-machin-correct).
- Bên trong bán kính nhỏ hơn, tích của hai chuỗi lũy thừa là chuỗi lũy thừa có các hệ số của tích Cauchy (@prop:ps-product), và các hệ số của $1/g$ suy ra từ @eq:ps-reciprocal.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\binom{\alpha}{n}$ | hệ số nhị thức của một số thực $\alpha$ và một số nguyên $n \ge 0$ | @sec:ps-binomial |
