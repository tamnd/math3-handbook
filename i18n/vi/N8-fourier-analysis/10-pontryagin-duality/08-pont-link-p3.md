---
title: "Định lý Bochner trong xác suất"
source: content/N8-fourier-analysis/10-pontryagin-duality/08-pont-link-p3.md
source_hash: "d32f4875"
translator: agent
reviewed_by: ""
---

Ta so sánh Mục 10.5 với các hàm đặc trưng của P3.

## Hàm xác định dương và phân phối {#sec:pont-p3-link link=P3}

P3 nghiên cứu phân phối $\mu$ của một biến ngẫu nhiên $X$ bằng hàm đặc trưng $g(t) = \int e^{itx} \, d\mu(x)$ của nó (@def:chf-characteristic). Theo cách nói của ta $\mu$ là một độ đo xác suất trên đối ngẫu của $\mathbb{R}$, với các đặc trưng được viết là $e^{itx}$. Nếu $\nu$ là phân phối của $\frac{X}{2\pi}$, thì $g(t) = \int e^{2\pi i t \xi} \, d\nu(\xi)$. Theo @prop:pont-positive-measure $g$ liên tục và xác định dương với $g(0) = 1$, một điều mà P3 chứng minh theo cùng một cách.

P3 cũng phát biểu chiều ngược lại (@prop:chf-bochner). Đó là @thm:pont-bochner với $n = 1$ và $\varphi(0) = 1$, nên chứng minh của Mục 10.5 bổ sung cho nó.

Hàm tam giác $\max(0, 1 - |t|)$ của @prop:chf-polya là hàm lều của @ex:pont-positive. Độ đo của nó có mật độ $\big( \frac{\sin \pi\xi}{\pi\xi} \big)^2$ theo $\xi$, và với $x = 2\pi \xi$ nó trở thành mật độ $\frac{1 - \cos x}{\pi x^2}$ của P3. Một hỗn hợp $\int \max\big( 0, 1 - \frac{|t|}{s} \big) \, d\rho(s)$ trên $s > 0$ với một độ đo xác suất $\rho$ lại là xác định dương và liên tục, nên nó là một hàm đặc trưng. Chẳng hạn, $\int_0^\infty \max\big( 0, 1 - \frac{|t|}{s} \big) \, s e^{-s} \, ds = e^{-|t|}$ cho một lần nữa rằng $e^{-|t|}$ là xác định dương. Phân phối của nó là phân phối Cauchy.

::: check chk:pont-link-p3
1. Độ đo hữu hạn nào trên $\mathbb{R}$ biểu diễn $\cos t$ dưới dạng $\int e^{itx} \, d\mu(x)$, và biến ngẫu nhiên là gì?
2. Vì sao $\max(0, 1 - t^2)$ không phải là hàm đặc trưng của một phân phối? Dùng các điểm $0, \frac12, 1$.
3. Kiểm tra công thức cho $e^{-|t|}$ ở trên.
:::
