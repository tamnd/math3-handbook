---
title: "Tóm tắt"
source: content/N8-fourier-analysis/03-l2-theory/summary.md
source_hash: "1919a4de"
translator: agent
reviewed_by: ""
---

- Đẳng thức Parseval $\lVert f \rVert_2^2 = \sum_n |\hat f(n)|^2$ chia năng lượng của $f$ cho các họa âm của nó (@eq:ltwo-parseval). Sóng tam giác và hệ số góc của nó cho $\zeta(2) = \frac{\pi^2}{6}$ (@eq:ltwo-slope), và $\theta^2$ cho $\zeta(4) = \frac{\pi^4}{90}$ (@cor:ltwo-zeta-four).
- Các trung bình Fejér của $f \in L^2(\mathbb{T})$ hội tụ tới $f$ trong $L^2$, nên hệ lượng giác đầy đủ mà không cần định lý Stone-Weierstrass, và $S_N f \to f$ trong $L^2$ (@thm:ltwo-parseval-fejer, @prop:ltwo-polarized).
- Mỗi dãy bình phương khả tổng là dãy hệ số của đúng một $f \in L^2(\mathbb{T})$, và $f \mapsto \hat f$ là một ánh xạ unita lên $\ell^2(\mathbb{Z})$ (@thm:ltwo-riesz-fischer).
- Không gian Sobolev $H^s(\mathbb{T})$ được định nghĩa bằng các trọng $(1 + n^2)^s$ (@def:ltwo-sobolev). Với $s$ nguyên, nó chứa các hàm có $s$ đạo hàm trong $L^2$ (@prop:ltwo-sobolev-derivatives), và với $s > \frac12$, các hàm của nó có chuỗi hội tụ tuyệt đối (@thm:ltwo-sobolev-embedding). Sóng vuông thuộc $H^s$ đúng khi $s < \frac12$, và sóng tam giác đúng khi $s < \frac32$.
- Một hàm Hölder cấp $\alpha > \frac12$ có chuỗi Fourier hội tụ tuyệt đối (@thm:ltwo-bernstein). Theo bổ đề Wiener, nếu $\sum |\hat f(n)| < \infty$ và $f$ không có không điểm, thì $1/f$ cũng có tính chất đó.
- Một độ đo phức trên đường tròn có các hệ số Fourier-Stieltjes bị chặn (@def:ltwo-fourier-stieltjes), và chúng xác định độ đo đó (@prop:ltwo-measure-unique). Một dãy là xác định dương (@def:ltwo-positive-definite) đúng khi nó là dãy hệ số của một độ đo dương hữu hạn (@thm:ltwo-herglotz).
- Chuỗi Fourier của các đa thức Bernoulli cho mọi giá trị $\zeta(2k)$ qua các số Bernoulli (@prop:ltwo-bernoulli), với $\zeta(2) = 1.6449341$ và $\zeta(4) = 1.0823232$ (@alg:ltwo-zeta).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{T}_N$ | các đa thức lượng giác bậc không quá $N$ | @sec:ltwo-completeness |
| $\ell^p$ | các dãy phức hai phía có tổng $\lvert c_n \rvert^p$ hữu hạn, ở đây dùng với $p = 2$ dưới dạng $\ell^2(\mathbb{Z})$ | @sec:ltwo-riesz-fischer |
| $H^s(\mathbb{T})$ | không gian Sobolev cấp $s$ trên đường tròn | @sec:ltwo-sobolev |
| $\lVert f \rVert_{H^s}$ | chuẩn của $H^s$, căn bậc hai của tổng các $(1 + n^2)^s \lvert \hat f(n) \rvert^2$ | @sec:ltwo-sobolev |
| $\hat\mu(n)$ | hệ số Fourier-Stieltjes thứ $n$ của một độ đo $\mu$ | @sec:ltwo-measures |
