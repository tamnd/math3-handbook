---
title: "Liên kết: kỳ vọng là một tích phân"
source: content/N6-measure/05-lebesgue-integral/07-lint-link-p1.md
source_hash: "0b23c176"
translator: agent
reviewed_by: ""
---

Tập P1 đã định nghĩa kỳ vọng của một biến ngẫu nhiên qua các hàm bậc thang và để lại một bước cho tập này. Với tích phân của chương này, bước đó giờ là một chứng minh ngắn.

## Kỳ vọng trong ngôn ngữ độ đo {#sec:lint-probability link=P1}

### Kỳ vọng là một tích phân

Một [[random-variable|biến ngẫu nhiên]] $X$ trên một không gian xác suất $(\Omega, \mathcal{F}, \mathbb{P})$ là một hàm đo được, và $\mathbb{P}$ là một độ đo với $\mathbb{P}(\Omega) = 1$. P1 định nghĩa [[expectation|kỳ vọng]] của $X \ge 0$ trong @def:expectation-general là $\lim_n \mathbb{E}[\psi_n(X)]$, với $\psi_n(x) = \min(n, 2^{-n} \lfloor 2^n x \rfloor)$. Hàm $\psi_n(X)$ là hàm bậc thang $\varphi_n$ của @thm:mfn-simple-approx, và kỳ vọng $\sum_v v \, \mathbb{P}(\psi_n(X) = v)$ của nó là tích phân của một hàm đơn giản theo @def:lint-simple-integral. Các hàm bậc thang tăng tới $X$, nên @thm:lint-simple-increasing cho
$$ \mathbb{E}[X] = \lim_{n \to \infty} \int \varphi_n \, d\mathbb{P} = \int_\Omega X \, d\mathbb{P} . $$
P1 gọi $X$ là [[integrable-random-variable|khả tích]] khi $\mathbb{E}[|X|] < \infty$, và đặt $\mathbb{E}[X] = \mathbb{E}[X^+] - \mathbb{E}[X^-]$. Đây là @def:lint-integrable và @def:lint-integral cho độ đo $\mathbb{P}$.

### Bước còn bỏ ngỏ trong P1

Phần 1 của @thm:exp-general-agrees nói rằng $\mathbb{E}[Y_n] \to \mathbb{E}[X]$ khi các $Y_n \ge 0$ nhận hữu hạn giá trị và tăng tới $X$. Mỗi $Y_n$ là một hàm đơn giản, và $\mathbb{E}[Y_n] = \int Y_n \, d\mathbb{P}$. Vậy phần 1 là @thm:lint-simple-increasing với $\mu = \mathbb{P}$, và kỳ vọng không phụ thuộc vào cách chọn các hàm bậc thang. Chứng minh của @thm:linearity-expectation trong P1 đã dùng phần này, nên tính tuyến tính của kỳ vọng cho mọi biến ngẫu nhiên khả tích giờ đã được chứng minh. Nó cũng là @thm:lint-linear.

### Phân phối và các bất đẳng thức

[[distribution|Phân phối]] $\mu_X$ của $X$ là độ đo ảnh $X_*\mathbb{P}$ của @def:mfn-image. Phần 1 của @prop:lint-translation cho
$$ \mathbb{E}[g(X)] = \int_\Omega g(X) \, d\mathbb{P} = \int_{\mathbb{R}} g \, d\mu_X $$
với $g \ge 0$ đo được, và với mọi $g$ có $\mathbb{E}[|g(X)|] < \infty$. Vậy kỳ vọng của $g(X)$ chỉ phụ thuộc vào phân phối của $X$, như P1 đã ghi nhận. Bất đẳng thức Markov của P1 (@thm:markov-inequality) là @prop:lint-markov với $\mu = \mathbb{P}$. Một biến ngẫu nhiên nhận giá trị trong $[-\infty, \infty]$ với $\mathbb{E}[|X|] < \infty$ thì hữu hạn hầu chắc chắn theo @prop:lint-finite-ae.

::: check chk:lint-link-p1
1. Cho $X$ nhận các giá trị $1, 2, 3$ với xác suất $\frac12, \frac13, \frac16$. Viết $\mathbb{E}[X]$ thành tích phân của một hàm đơn giản.
2. Cho $X$ phân phối đều trên $[0, 1]$, nên $\mu_X$ là độ đo Lebesgue trên $[0, 1]$. Tính $\mathbb{E}[X^2]$ bằng @prop:lint-translation.
3. Nếu $\mathbb{E}[X^2] = 0$ thì bạn có thể nói gì về $X$?
:::
