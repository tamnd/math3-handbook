---
title: Hàm zeta
source: content/N5-complex-analysis/12-gamma-zeta/06-gz-zeta.md
source_hash: "34063499"
translator: agent
reviewed_by: ""
---

Euler nghiên cứu các tổng $\sum n^{-k}$ với các số nguyên $k \ge 2$ và tìm ra tích của chúng trên các số nguyên tố. Riemann xét các số mũ phức và nghiên cứu tổng này như một hàm của một biến phức. Theo ông, ta viết $s = \sigma + it$ với $\sigma, t$ thực.

## Chuỗi

Với $n \ge 1$ đặt $n^{-s} = e^{-s \ln n}$. Khi đó $|n^{-s}| = n^{-\sigma}$, và $n^{-s}$ là một hàm nguyên của $s$.

::: definition def:gz-zeta (Hàm zeta Riemann)
Với $\operatorname{Re} s > 1$, **hàm zeta Riemann** là
$$ \zeta(s) = \sum_{n = 1}^{\infty} \frac{1}{n^s} . $$ {#eq:gz-zeta}
:::

::: lean def:gz-zeta
:::

Trên mỗi nửa mặt phẳng $\sigma \ge \sigma_0 > 1$ các số hạng bị chặn bởi $n^{-\sigma_0}$, và $\sum n^{-\sigma_0}$ hội tụ. Theo tiêu chuẩn M (@prop:nsp-m-test) chuỗi hội tụ đều ở đó, nên $\zeta$ chỉnh hình trên $\operatorname{Re} s > 1$ theo @thm:cif-weierstrass. Với $s = \sigma$ thực, đó là tổng của N1, và $\zeta(\sigma) \to \infty$ khi $\sigma \to 1^+$, vì [[harmonic-series|chuỗi điều hòa]] phân kỳ. Chương 6 đã tính $\zeta(2) = \frac{\pi^2}{6}$ (@prop:res-basel). Các giá trị tại các số nguyên chẵn có trong @sec:gz-functional-equation.

## Tích Euler

::: theorem thm:gz-euler-product (Tích Euler)
Với $\operatorname{Re} s > 1$,
$$ \zeta(s) = \prod_{p} \frac{1}{1 - p^{-s}} = \lim_{N \to \infty} \prod_{p \le N} \frac{1}{1 - p^{-s}} , $$ {#eq:gz-euler-product}
trong đó $p$ chạy trên các số nguyên tố theo thứ tự tăng dần. Hơn nữa $\zeta(s) \ne 0$ với $\operatorname{Re} s > 1$.
:::

::: proof
Với một số nguyên tố $p$, $|p^{-s}| < 1$, và chuỗi hình học cho $\frac{1}{1 - p^{-s}} = \sum_{k \ge 0} p^{-ks}$. Nhân các chuỗi hội tụ tuyệt đối này với các số nguyên tố $p \le N$. Một tích các số hạng có dạng $(p_1^{k_1} \cdots p_r^{k_r})^{-s}$, và theo [[fundamental-theorem-of-arithmetic|định lý cơ bản của số học]], mỗi số nguyên có mọi ước nguyên tố không vượt quá $N$ xuất hiện đúng một lần. Vậy
$$ \prod_{p \le N} \frac{1}{1 - p^{-s}} = \sum_{n \in S_N} \frac{1}{n^s} , $$
trong đó $S_N$ là tập các số nguyên $n \ge 1$ có mọi ước nguyên tố không vượt quá $N$. Mọi $n \le N$ đều thuộc $S_N$, nên hiệu với $\zeta(s)$ không vượt quá $\sum_{n > N} n^{-\sigma}$, và tổng này dần tới $0$.

Với khẳng định thứ hai, $|1 - p^{-s}| \le 1 + p^{-\sigma}$, và $\prod_{p \le N} (1 + p^{-\sigma}) \le \sum_{n \le M} n^{-\sigma} \le \zeta(\sigma)$ với một $M$ lớn, bằng cùng phép khai triển đó. Vậy mỗi tích riêng trong @eq:gz-euler-product có môđun ít nhất bằng $\frac{1}{\zeta(\sigma)}$, và giới hạn cũng vậy.
:::

::: lean thm:gz-euler-product
:::

Công thức @eq:gz-euler-product là **tích Euler** của $\zeta$. Nó là một dạng của tính phân tích duy nhất, được viết thành một đồng nhất thức giữa các hàm. @fig:gz-euler-product cho thấy các tích riêng tại $s = 2$.

::: figure fig:gz-euler-product {fig=n5-gz-euler-product width=0.52}
Các tích Euler riêng $\prod_{p \le x} (1 - p^{-2})^{-1}$ (màu nhấn) và các tổng riêng $\sum_{n \le x} n^{-2}$ (nét đứt) với $1 \le x \le 60$, so với $\frac{\pi^2}{6} = 1.6449$. Tích chỉ nhảy tại các số nguyên tố và nằm trên tổng, vì nó chứa mọi số hạng $n^{-2}$ với $n \le x$ và còn nhiều hơn nữa. Tại $x = 60$ tích bằng $1.6396$ và tổng bằng $1.6284$.
:::

Định lý cho chứng minh của Euler rằng có vô hạn số nguyên tố. Nếu chỉ có hữu hạn số nguyên tố, tích tại $s = \sigma > 1$ sẽ bị chặn khi $\sigma \to 1^+$, trong khi $\zeta(\sigma) \to \infty$. Lấy lôgarit cho nhiều hơn thế. Với $\sigma > 1$,
$$ \ln \zeta(\sigma) = \sum_p -\ln(1 - p^{-\sigma}) = \sum_p \frac{1}{p^\sigma} + O(1) , $$
vì các số hạng của các lôgarit chứa $p^{-2\sigma}$ và các lũy thừa cao hơn có tổng không quá $\sum_p \frac{1}{p(p - 1)} < 1$. Khi $\sigma \to 1^+$ vế trái dần tới $\infty$, nên $\sum_p \frac1p$ phân kỳ.

## Thác triển lên nửa mặt phẳng Re s > 0 {#sec:gz-zeta-half-plane}

::: theorem thm:gz-zeta-continuation (Thác triển của hàm zeta lên Re s > 0)
Hàm $\zeta(s) - \frac{1}{s - 1}$ thác triển thành một hàm chỉnh hình trên nửa mặt phẳng $\operatorname{Re} s > 0$. Vậy $\zeta$ thác triển thành một hàm phân hình trên $\operatorname{Re} s > 0$ có cực điểm duy nhất là một cực điểm đơn tại $1$ với thặng dư $1$.
:::

::: proof
Với $\operatorname{Re} s > 1$, $\frac{1}{s - 1} = \int_1^\infty x^{-s} \, dx$, và do đó
$$ \zeta(s) - \frac{1}{s - 1} = \sum_{n = 1}^{\infty} \int_n^{n + 1} \big( n^{-s} - x^{-s} \big) \, dx . $$ {#eq:gz-zeta-minus-pole}
Mỗi số hạng là hàm nguyên, theo @prop:cif-integral-holomorphic. Với $n \le x \le n + 1$,
$$ |n^{-s} - x^{-s}| = \Big| s \int_n^x u^{-s - 1} \, du \Big| \le \frac{|s|}{n^{\sigma + 1}} . $$
Vậy trên tập $\sigma \ge \sigma_0 > 0$, $|s| \le R$, số hạng thứ $n$ không vượt quá $R n^{-\sigma_0 - 1}$. Theo tiêu chuẩn M, chuỗi hội tụ đều ở đó, và tổng của nó chỉnh hình trên $\operatorname{Re} s > 0$. Nó cho thác triển. Hàm $\frac{1}{s - 1}$ có một cực điểm đơn tại $1$ với thặng dư $1$.
:::

::: lean thm:gz-zeta-continuation
:::

Một công thức thứ hai cho thác triển dùng chuỗi đan dấu. Với $\operatorname{Re} s > 1$,
$$ \big( 1 - 2^{1 - s} \big) \zeta(s) = \sum_{n = 1}^{\infty} \frac{(-1)^{n + 1}}{n^s} , $$ {#eq:gz-eta}
vì $2^{1 - s} \zeta(s) = \sum 2 (2n)^{-s}$ bỏ đi các số hạng chẵn hai lần. Vế phải hội tụ với $\operatorname{Re} s > 0$, và tổng của nó chỉnh hình ở đó (@exr:gz-eta). Vậy @eq:gz-eta đúng trên $\operatorname{Re} s > 0$. Với $0 < \sigma < 1$ thực, tổng đan dấu dương và $1 - 2^{1 - \sigma} < 0$. Vậy $\zeta(\sigma) < 0$ trên $(0, 1)$, và $\zeta$ không có không điểm thực ở đó.

::: check chk:gz-zeta
1. Tìm các thừa số của @eq:gz-euler-product với $p = 2$ và $p = 3$ tại $s = 2$, và tích của chúng.
2. Vì sao @eq:gz-euler-product cho thấy $\zeta(\sigma) > 1$ với $\sigma > 1$ thực?
3. Tính thặng dư của $\zeta(s)^2$ tại $s = 1$, biết rằng $\zeta(s) - \frac{1}{s - 1} \to \gamma$ khi $s \to 1$.
:::
