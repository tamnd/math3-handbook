---
title: "Tóm tắt"
source: content/N8-fourier-analysis/07-poisson-summation/summary.md
source_hash: "124082c9"
translator: agent
reviewed_by: ""
---

- Tuần hoàn hóa $f_{\mathrm{per}}(x) = \sum_n f(x + n)$ của $f \in L^1(\mathbb{R})$ (@def:psum-periodization) có các hệ số Fourier $\hat f(k)$ (@prop:psum-periodization-coefficients). Nhân nhiệt trên đường tròn là một hàm Gauss được tuần hoàn hóa, nên nó dương (@prop:psum-heat-positive).
- Công thức tổng Poisson $\sum_n f(n) = \sum_k \hat f(k)$ đúng khi $f$ liên tục và $f$ và $\hat f$ giảm nhanh hơn $\frac{1}{|x|}$ một lũy thừa (@thm:psum-poisson). Nó cho $\sum_n \frac{1}{1 + n^2} = \pi \coth \pi$ (@prop:psum-coth), và nó có thể sai nếu không có sự giảm đó (@ex:psum-failure).
- Với một dàn $L$ có dàn đối ngẫu $L^*$ (@def:psum-lattice-dual), $\sum_{v \in L} f(v) = \frac{1}{\operatorname{vol}(L)} \sum_{w \in L^*} \hat f(w)$ (@thm:psum-lattice).
- Hàm theta thỏa mãn $\vartheta(\frac1t) = \sqrt t \, \vartheta(t)$ (@thm:psum-theta), cũng như với hai biến phức (@prop:psum-theta-two). Vậy nhiều nhất bảy số hạng là đủ để tính nó (@alg:psum-theta).
- Tổng Gauss bậc hai là $G(N) = \frac{(1 + i)(1 + i^{-N})}{2} \sqrt N$ (@prop:psum-gauss-sum).
- Một hàm có băng tần giới hạn trong $[-\frac W2, \frac W2]$ (@def:psum-band-limited) là tổng của $f(\frac nW) \operatorname{sinc}(Wx - n)$ (@thm:psum-sampling). Một tốc độ thấp hơn gập các tần số $\xi + kW$ lại với nhau (@cor:psum-aliasing).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f_{\mathrm{per}}$ | tuần hoàn hóa của $f$, tổng của $f(x + n)$ trên các số nguyên $n$ | @sec:psum-periodization |
| $\operatorname{vol}(L)$ | thể tích của một ô của dàn $L$ | @sec:psum-formula |
| $L^*$ | dàn đối ngẫu của $L$, gồm các vectơ $w$ với $w \cdot v$ nguyên cho mọi $v$ trong $L$ | @sec:psum-formula |
| $\vartheta(t)$ | hàm theta, tổng của $e^{-\pi n^2 t}$ trên các số nguyên $n$ | @sec:psum-theta |
| $G(N)$ | tổng Gauss bậc hai, tổng của $e^{2\pi i n^2/N}$ trên $n \bmod N$ | @sec:psum-zeta |
| $\operatorname{sinc}(u)$ | hàm $\sin(\pi u)/(\pi u)$, với giá trị 1 tại 0 | @sec:psum-sampling |
