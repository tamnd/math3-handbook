---
title: "Liên kết: các phân phối đến từ hàm gamma"
source: content/N23-special-functions-asymptotics-approximation/01-gamma-and-beta/10-gmfn-link-laws.md
source_hash: "baadd906"
translator: agent
reviewed_by: ""
---

Mục này cho thấy ba tích phân của chương là các phân phối xác suất trong P1. Không phần nào về sau phụ thuộc vào mục này.

## Các mật độ từ các tích phân Euler {#sec:gmfn-link-densities link=P1}

Một hàm dương có tích phân hữu hạn trở thành một mật độ khi ta chia hàm đó cho tích phân của nó. Các hàm của chương này cho ba họ theo cách đó.

*Phân phối gamma.* Với $t = \lambda s$ trong tích phân Euler, $\int_0^\infty s^{\alpha - 1} e^{-\lambda s} \, ds = \Gamma(\alpha) / \lambda^\alpha$. Vậy [[gamma-distribution|phân phối gamma]] với hình dạng $\alpha$ và cường độ $\lambda$ có mật độ của @def:gamma-law. Với một biến ngẫu nhiên $X$ có phân phối này và với $x > 0$, hai hàm gamma không đầy đủ cho
$$ \mathbb{P}(X \le x) = \frac{\gamma(\alpha, \lambda x)}{\Gamma(\alpha)} , \qquad \mathbb{P}(X > x) = \frac{\Gamma(\alpha, \lambda x)}{\Gamma(\alpha)} . $$
Với hình dạng là một số nguyên $n$, @eq:gmfn-incomplete-integer biến xác suất thứ hai thành $e^{-\lambda x} \sum_{k < n} \frac{(\lambda x)^k}{k!}$. Đây là xác suất có ít hơn $n$ biến cố trong một phân phối Poisson với trung bình $\lambda x$. Trung bình của $\ln X$ là $\psi(\alpha) - \ln \lambda$ theo @eq:gmfn-gamma-derivatives.

*Phân phối chuẩn.* Nếu $Z$ có phân phối chuẩn tắc, thì $\mathbb{P}(Z > x) = \frac12 \operatorname{erfc}(x / \sqrt2)$. Cận trên của @prop:gmfn-erfc-bounds trở thành $\mathbb{P}(Z > x) < \frac{1}{x \sqrt{2\pi}} \, e^{-x^2/2}$ với $x > 0$. Với $x = 3 \sqrt2 = 4.243$ xác suất là $1.1045 \cdot 10^{-5}$.

*Phân phối beta và dạng của nó trên một đơn hình.* [[beta-distribution|Phân phối beta]] có mật độ $x^{\alpha - 1} (1 - x)^{\beta - 1} / B(\alpha, \beta)$ trên $(0, 1)$ (@def:beta-law). @thm:gmfn-dirichlet với các số dương $a_0, \dots, a_d$ cho một mật độ trên đơn hình $S_d$,
$$ \frac{\Gamma(a_0 + \dots + a_d)}{\Gamma(a_0) \cdots \Gamma(a_d)} \, x_1^{a_1 - 1} \cdots x_d^{a_d - 1} \, (1 - x_1 - \dots - x_d)^{a_0 - 1} . $$
Phân phối có mật độ này mang tên *phân phối Dirichlet*. Với $d = 1$ đó là phân phối beta. Cùng với $x_0 = 1 - x_1 - \dots - x_d$, một điểm của $S_d$ là một danh sách gồm $d + 1$ số dương có tổng bằng 1. Vậy phân phối này mô tả các phần ngẫu nhiên của một tổng thể. Chứng minh của định lý nói thêm: tọa độ cuối cùng $x_d$ có phân phối $\operatorname{Beta}(a_d, s)$ với $s = a_0 + \dots + a_{d-1}$, và tỉ lệ của các phần trong phần còn lại, $x_i / (1 - x_d)$, độc lập với $x_d$.
