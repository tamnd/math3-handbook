---
title: "Một tổng tính bằng một tích phân"
source: content/N8-fourier-analysis/07-poisson-summation/01-psum-examples.md
source_hash: "83e12c01"
translator: agent
reviewed_by: ""
---

Hãy bắt đầu với một hàm đã biết biến đổi. Theo @ex:ftr-four, mật độ Cauchy $\frac{1}{\pi(1 + x^2)}$ có biến đổi $e^{-2\pi|\xi|}$. Vậy $f(x) = \frac{1}{1 + x^2}$ có biến đổi $\hat f(\xi) = \pi e^{-2\pi|\xi|}$. Hãy so sánh các tổng của $f$ và của $\hat f$ trên các số nguyên.

| $N$ | $\sum_{\lvert n \rvert \le N} f(n)$ | $K$ | $\sum_{\lvert k \rvert \le K} \hat f(k)$ |
| --- | --- | --- | --- |
| 10 | 2.9635856 | 0 | 3.1415927 |
| 100 | 3.1334484 | 1 | 3.1533261 |
| 1000 | 3.1513491 | 2 | 3.1533481 |

Cột bên trái nhích lên từng chút, với sai số gần bằng $\frac2N$. Cột bên phải là một chuỗi hình học, và tổng của nó là
$$ \pi \Big( 1 + 2 \sum_{k=1}^{\infty} e^{-2\pi k} \Big) = \pi \, \frac{1 + e^{-2\pi}}{1 - e^{-2\pi}} = \pi \coth \pi = 3.1533481 . $$
Mục 7.3 chứng minh rằng cột bên trái dần tới cùng số đó.

Ví dụ thứ hai là hàm Gauss $f(x) = e^{-x^2}$. Nó là $e^{-\pi \delta x^2}$ với $\delta = \frac1\pi$, nên @thm:ftr-gaussian cho $\hat f(\xi) = \sqrt\pi \, e^{-\pi^2 \xi^2}$. Hai tổng là
$$ \sum_{n \in \mathbb{Z}} e^{-n^2} = 1.7726372, \qquad \sqrt\pi \sum_{k \in \mathbb{Z}} e^{-\pi^2 k^2} = \sqrt\pi \, \big( 1 + 2 e^{-\pi^2} + \cdots \big) = 1.7726372 . $$
Số hạng $k = 0$ ở bên phải là $\sqrt\pi = 1.7724539$. Nó đã đúng đến một phần $9000$, vì hai số hạng $k = \pm 1$ cộng thêm lượng tương đối $2 e^{-\pi^2} = 0.000103$ và các số hạng khác cộng thêm ít hơn $10^{-16}$.

## Vì sao hai tổng có thể trùng nhau

Số hạng $k = 0$ ở bên phải là $\hat f(0) = \int_{-\infty}^{\infty} f(x) \, dx$. Ở bên trái, $\sum_n f(n)$ là tổng diện tích các hình chữ nhật có chiều rộng $1$ và chiều cao $f(n)$, một tổng Riemann với bước $1$ cho cùng tích phân đó. Vậy các số hạng với $k \ne 0$ là sai số của tổng Riemann.

Một số hạng với $k \ne 0$ là $\hat f(k) = \int f(x) e^{-2\pi i k x} \, dx$, phần của $f$ dao động với một số nguyên chu kỳ giữa hai số nguyên. Các điểm $n \in \mathbb{Z}$ không thể thấy dao động này, vì $e^{-2\pi i k n} = 1$ với mọi $n$. Đối với chúng, sóng có tần số $k$ trông giống như hằng số $1$.

Mục 7.2 dựng từ $f$ hàm $\sum_n f(x + n)$ có chu kỳ $1$, và Mục 7.3 tính chuỗi Fourier của nó tại $x = 0$. Các Mục 7.4 và 7.5 áp dụng công thức cho các hàm Gauss: hàm theta, hàm zeta và các tổng Gauss. Mục 7.6 đổi vai trò của $f$ và $\hat f$ và chứng minh định lý lấy mẫu. Mục 7.7 xem xét dạng rời rạc của công thức.

::: check chk:psum-examples
1. Tìm $\hat f$ cho $f(x) = e^{-2\pi|x|}$, và viết ra hai tổng phải trùng nhau.
2. Với $f(x) = e^{-\pi x^2}$ hai tổng là cùng một chuỗi. Tính nó đến sáu chữ số thập phân.
3. Cho $f$ là hàm chỉ thị của $(-\frac12, \frac12)$. Tính $\sum_n f(n)$ và $\sum_k \hat f(k)$.
:::
