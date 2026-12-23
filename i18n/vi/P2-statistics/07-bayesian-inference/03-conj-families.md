---
title: "Các họ liên hợp"
source: content/P2-statistics/07-bayesian-inference/03-conj-families.md
source_hash: "25445c78"
translator: agent
reviewed_by: ""
---

Tiên nghiệm beta dùng được cho dữ liệu nhị thức vì hàm hợp lý $p^k(1-p)^{n-k}$ có cùng dạng với mật độ beta. Mục này đặt tên cho tính chất đó và tìm nó trong các mô hình khác.

::: definition def:conj-conjugate (Họ liên hợp)
Cho $\mathcal{P}$ là một họ tiên nghiệm trên $\Theta$ cho mô hình $f(x \mid \theta)$. Họ này liên hợp với mô hình nếu, với mọi tiên nghiệm trong $\mathcal{P}$ và mọi dữ liệu $x$ với $m(x) > 0$, hậu nghiệm lại thuộc $\mathcal{P}$. Một phần tử của một họ như vậy là một **tiên nghiệm liên hợp**.
:::

::: lean def:conj-conjugate
:::

Họ mọi phân phối trên $\Theta$ liên hợp với mọi mô hình, nên định nghĩa chỉ hữu ích cho các họ nhỏ có ít tham số. Khi đó phép cập nhật là một ánh xạ từ các tham số cũ và dữ liệu sang các tham số mới. @thm:conj-beta-binomial nói rằng các phân phối beta liên hợp với dữ liệu nhị thức, với ánh xạ $(a, b) \mapsto (a + k, b + n - k)$.

## Tiên nghiệm gamma cho cường độ

::: proposition prop:conj-gamma-poisson (Tiên nghiệm gamma cho dữ liệu Poisson và dữ liệu mũ)
Cho $\lambda \sim \operatorname{Gamma}(a, b)$ với hình dạng $a$ và cường độ $b$, và cho $x_1, \dots, x_n$ độc lập khi biết $\lambda$, với tổng $s = \sum_i x_i$.

1. Nếu $X_i \sim \operatorname{Poisson}(\lambda)$, hậu nghiệm là $\operatorname{Gamma}(a + s, b + n)$.
2. Nếu $X_i \sim \operatorname{Exp}(\lambda)$, hậu nghiệm là $\operatorname{Gamma}(a + n, b + s)$.
:::

::: proof
1. $\pi(\lambda \mid x) \propto \lambda^{a-1}e^{-b\lambda} \prod_i e^{-\lambda} \lambda^{x_i} \propto \lambda^{a+s-1}e^{-(b+n)\lambda}$, là mật độ gamma với hình dạng $a + s$ và cường độ $b + n$, sai khác một hằng số.
2. $\pi(\lambda \mid x) \propto \lambda^{a-1}e^{-b\lambda} \prod_i \lambda e^{-\lambda x_i} = \lambda^{a+n-1}e^{-(b+s)\lambda}$.
:::

::: lean prop:conj-gamma-poisson
:::

Với dữ liệu Poisson, hình dạng đếm các biến cố và cường độ đếm các đơn vị phơi nhiễm. Kỳ vọng hậu nghiệm là $\frac{a+s}{b+n} = w_n \bar x + (1 - w_n)\frac ab$ với $w_n = \frac{n}{b+n}$, lại là một trung bình có trọng số của kỳ vọng tiên nghiệm và giá trị ước lượng hợp lý cực đại.

::: example ex:conj-horse-kicks (Những cú ngựa đá)
Bortkiewicz đếm số ca tử vong do ngựa đá trong 200 quân đoàn-năm của quân đội Phổ: 109 quân đoàn-năm không có ca tử vong nào, 65 có một ca, 22 có hai ca, 3 có ba ca và 1 có bốn ca [@bortkiewicz1898]. Tức là $s = 122$ ca tử vong trong $n = 200$ quân đoàn-năm. Lấy tiên nghiệm $\operatorname{Gamma}(2, 2)$, với kỳ vọng 1 ca tử vong mỗi quân đoàn-năm và trọng lượng 2 quân đoàn-năm. Hậu nghiệm là $\operatorname{Gamma}(124, 202)$, với kỳ vọng $0.614$ và độ lệch chuẩn $\frac{\sqrt{124}}{202} = 0.055$. Giá trị ước lượng hợp lý cực đại là $0.61$, và tiên nghiệm đã dịch nó đi ít hơn 0.01 (@fig:conj-gamma-poisson).
:::

::: example ex:conj-bus (Chờ xe buýt)
Lan đo các khoảng thời gian giữa 10 chuyến xe buýt tại trạm của cô. Tổng các khoảng này là $s = 85$ phút. Cô mô hình hóa chúng là các biến $\operatorname{Exp}(\lambda)$ độc lập, trong đó $\lambda$ là cường độ xe buýt mỗi phút. Tiên nghiệm của cô là $\operatorname{Gamma}(2, 20)$, với kỳ vọng $0.1$, tức một chuyến trong 10 phút, và trọng lượng 2 khoảng trong 20 phút. Phần 2 của @prop:conj-gamma-poisson cho hậu nghiệm $\operatorname{Gamma}(12, 105)$. Kỳ vọng của nó là $\frac{12}{105} = 0.114$ chuyến mỗi phút, và độ lệch chuẩn của nó là $\frac{\sqrt{12}}{105} = 0.033$. Giá trị ước lượng hợp lý cực đại là $\frac{10}{85} = 0.118$. Khoảng đuôi bằng nhau 95% cho $\lambda$ là $[0.059, 0.187]$, nên khoảng thời gian trung bình $\frac1\lambda$ nằm trong $[5.3, 16.9]$ phút với xác suất 0.95.
:::

Ở đây vai trò của hai tham số đổi chỗ cho nhau. Với dữ liệu mũ, hình dạng đếm các quan sát và cường độ cộng dồn các thời gian chờ. Trong cả hai trường hợp, tiên nghiệm đóng vai trò dữ liệu trước đó: $a$ biến cố trong $b$ đơn vị thời gian.

::: figure fig:conj-gamma-poisson {fig=p2-conj-gamma-poisson width=0.8}
Cường độ $\lambda$ của các ca tử vong do ngựa đá mỗi quân đoàn-năm. Tiên nghiệm $\operatorname{Gamma}(2, 2)$ (nét đứt, phóng to 10 lần để nhìn thấy được) trải trên $[0, 3]$. Hậu nghiệm $\operatorname{Gamma}(124, 202)$ (nét liền) là một đỉnh hẹp tại 0.614, cạnh giá trị ước lượng hợp lý cực đại 0.61 (đường thẳng đứng).
:::

## Dữ liệu chuẩn với phương sai đã biết

::: theorem thm:conj-normal-normal (Tiên nghiệm chuẩn, dữ liệu chuẩn)
Cho $\mu \sim \operatorname{N}(\mu_0, \tau_0^2)$, và cho $X_1, \dots, X_n$ độc lập có phân phối $\operatorname{N}(\mu, \sigma^2)$ khi biết $\mu$, với $\sigma^2$ đã biết. Khi biết dữ liệu, $\mu \sim \operatorname{N}(\mu_n, \tau_n^2)$, trong đó
$$ \frac{1}{\tau_n^2} = \frac{1}{\tau_0^2} + \frac{n}{\sigma^2} , \qquad \mu_n = \tau_n^2 \Big( \frac{\mu_0}{\tau_0^2} + \frac{n \bar x}{\sigma^2} \Big) . $$
:::

::: proof
Vì $\sum_i (x_i - \mu)^2 = \sum_i (x_i - \bar x)^2 + n(\bar x - \mu)^2$, hàm hợp lý tỉ lệ với $\exp\big(-\frac{n(\mu - \bar x)^2}{2\sigma^2}\big)$. Vậy
$$ \pi(\mu \mid x) \propto \exp\Big( -\frac{(\mu - \mu_0)^2}{2\tau_0^2} - \frac{n(\mu - \bar x)^2}{2\sigma^2} \Big) . $$
Số mũ bằng $-\frac12$ nhân với một tam thức bậc hai theo $\mu$ có hệ số bậc cao nhất $\frac{1}{\tau_0^2} + \frac{n}{\sigma^2} = \frac{1}{\tau_n^2}$ và hệ số bậc nhất $-2\big(\frac{\mu_0}{\tau_0^2} + \frac{n\bar x}{\sigma^2}\big) = -\frac{2\mu_n}{\tau_n^2}$. Phép bù bình phương cho $-\frac{(\mu - \mu_n)^2}{2\tau_n^2}$ cộng một hằng số. Đây là số mũ của mật độ $\operatorname{N}(\mu_n, \tau_n^2)$.
:::

::: lean thm:conj-normal-normal
:::

Nghịch đảo của một phương sai là một độ chính xác. Định lý nói rằng các độ chính xác cộng lại: độ chính xác hậu nghiệm bằng độ chính xác tiên nghiệm cộng với độ chính xác $\frac{n}{\sigma^2}$ của $\bar x$. Kỳ vọng hậu nghiệm là trung bình của $\mu_0$ và $\bar x$ với trọng số là các độ chính xác của chúng.

::: example ex:conj-rice (Các bao gạo)
Một máy đóng gạo vào bao, và khối lượng của một bao có phân phối chuẩn với độ lệch chuẩn đã biết $\sigma = 4$ g. Tiên nghiệm của Ana cho kỳ vọng $\mu$ là $\operatorname{N}(1000, 3^2)$ g. Chín bao có khối lượng trung bình $\bar x = 1004.2$ g. Các độ chính xác là $\frac19 = 0.111$ và $\frac{9}{16} = 0.5625$, với tổng $0.674$. Vậy $\tau_n^2 = 1.485$, $\tau_n = 1.22$ g, và $\mu_n = 0.165 \cdot 1000 + 0.835 \cdot 1004.2 = 1003.51$ g (@fig:conj-normal-normal).
:::

::: figure fig:conj-normal-normal {fig=p2-conj-normal-normal width=0.8}
Các bao gạo của Ana. Tiên nghiệm $\operatorname{N}(1000, 9)$ (nét đứt), hàm hợp lý của $\mu$ từ chín bao, dưới dạng mật độ $\operatorname{N}(1004.2, \frac{16}{9})$ (nét chấm), và hậu nghiệm $\operatorname{N}(1003.51, 1.485)$ (nét liền). Hậu nghiệm hẹp hơn cả hai, vì các độ chính xác cộng lại.
:::

## Nhiều loại

Với dữ liệu thuộc $m$ loại với các xác suất $p = (p_1, \dots, p_m)$, các số đếm $(n_1, \dots, n_m)$ có phân phối đa thức, và hàm hợp lý là $\prod_j p_j^{n_j}$. Phân phối Dirichlet $\operatorname{Dir}(a_1, \dots, a_m)$ trên đơn hình $\{p_j \ge 0, \sum_j p_j = 1\}$ có mật độ tỉ lệ với $\prod_j p_j^{a_j - 1}$. Cùng phép tính như cho @thm:conj-beta-binomial cho hậu nghiệm $\operatorname{Dir}(a_1 + n_1, \dots, a_m + n_m)$. Với $m = 2$, đây là cặp beta-nhị thức.

## Họ mũ

Các cặp ở trên đều là trường hợp riêng của một định lý. Viết mô hình dưới dạng một họ mũ ở dạng tự nhiên (@def:pest-exponential-family), $f(x \mid \eta) = h(x) \exp(\eta \cdot T(x) - A(\eta))$.

::: theorem thm:conj-expfam-conjugate (Tiên nghiệm liên hợp của một họ mũ)
Với $\nu \in \mathbb{R}^k$ và $n_0 > 0$ sao cho $c(\nu, n_0) = \int \exp(\eta \cdot \nu - n_0 A(\eta)) \, d\eta < \infty$, đặt
$$ \pi(\eta \mid \nu, n_0) = \frac{\exp(\eta \cdot \nu - n_0 A(\eta))}{c(\nu, n_0)} . $$
Khi biết các giá trị độc lập $x_1, \dots, x_n$ từ mô hình, hậu nghiệm là $\pi(\eta \mid \nu + \sum_i T(x_i), \, n_0 + n)$. Vậy họ này liên hợp.
:::

::: lean thm:conj-expfam-conjugate
:::

Chứng minh là @exr:conj-expfam. Tiên nghiệm đóng vai trò $n_0$ quan sát trước đó với tổng $\nu$ của thống kê đủ. Dữ liệu đi vào hậu nghiệm chỉ qua $\sum_i T(x_i)$, thống kê đủ của @prop:pest-expfam-sufficient. Với mô hình Bernoulli theo tham số $p$, tiên nghiệm của định lý trở thành một phân phối beta (@exr:conj-expfam).

::: pitfall pit:conj-parameter-change (Một mật độ phụ thuộc vào tham số)
Một mật độ tiên nghiệm thay đổi khi ta đổi tham số. Định lý đặt một mật độ lên $\eta = \ln \frac{p}{1-p}$, và mật độ tương ứng cho $p$ có thêm thừa số $\big|\frac{d\eta}{dp}\big| = \frac{1}{p(1-p)}$. Một tiên nghiệm phẳng theo một tham số thì không phẳng theo một tham số khác (@exr:conj-flat-logit).
:::

::: check chk:conj-families
1. Mười lăm cuộc gọi đến trong 5 giờ, theo một quá trình Poisson với cường độ $\lambda$ mỗi giờ. Hãy cho biết hậu nghiệm từ tiên nghiệm $\operatorname{Gamma}(3, 1)$ và kỳ vọng của nó.
2. Trong @thm:conj-normal-normal, hậu nghiệm là gì khi $\tau_0 \to \infty$?
:::
