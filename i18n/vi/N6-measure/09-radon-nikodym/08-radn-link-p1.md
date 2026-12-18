---
title: "Liên kết: mật độ và kỳ vọng có điều kiện"
source: content/N6-measure/09-radon-nikodym/08-radn-link-p1.md
source_hash: "05e57f3d"
translator: agent
reviewed_by: ""
---

P1 định nghĩa mật độ bằng một tích phân Riemann, và nó chỉ chứng minh tính duy nhất của kỳ vọng có điều kiện tổng quát. Mục này chứng tỏ rằng cả hai đều là đạo hàm của các độ đo, và nó chứng minh sự tồn tại mà P1 còn để ngỏ. Ở đây $X$ là một biến ngẫu nhiên trên một không gian xác suất $(\Omega, \mathcal{F}, \mathbb{P})$, không phải một không gian độ đo.

## Đạo hàm trong xác suất {#sec:radn-probability link=P1}

### Mật độ là một đạo hàm

Cho $X$ là một biến ngẫu nhiên trên $(\Omega, \mathcal{F}, \mathbb{P})$ với phân phối $\mu_X(B) = \mathbb{P}(X \in B)$ (@def:distribution). Nếu $f$ là một mật độ của $X$ theo nghĩa của @def:density, thì $\mu_X$ và $f \cdot m$ là các độ đo hữu hạn bằng nhau trên mỗi nửa đường thẳng $(-\infty, x]$, theo @thm:lint-riemann và @thm:lint-improper. Theo @cor:salg-line chúng bằng nhau. Nên
$$ f = \frac{d\mu_X}{dm} . $$
Điều này gợi ý định nghĩa tổng quát: $X$ có mật độ đúng khi $\mu_X \ll m$, và khi đó một mật độ là một phiên bản bất kỳ của $\frac{d\mu_X}{dm}$. Theo @thm:radn-radon-nikodym nó tồn tại. Theo @prop:lint-translation và @prop:radn-chain-rule, $\mathbb{E}[h(X)] = \int h \, d\mu_X = \int h f \, dm$ với mọi hàm Borel $h \ge 0$.

::: example ex:radn-square-uniform (Bình phương của một số đều)
Cho $U$ phân phối đều trên $[0, 1]$ và $X = U^2$. Với $0 \le t \le 1$, $F_X(t) = \mathbb{P}(U \le \sqrt t) = \sqrt t = \int_0^t \frac{ds}{2 \sqrt s}$. Nên $\frac{d\mu_X}{dm}(t) = \frac{1}{2 \sqrt t}$ trên $(0, 1]$, và bằng $0$ ở những chỗ khác. Mật độ này không bị chặn gần $0$. Nó vẫn khả tích, và @fig:radn-density cho thấy nó là giới hạn của các tỉ số $\mu_X(I) / m(I)$.
:::

::: figure fig:radn-density {fig=n6-radn-density width=0.95}
Phân phối của $X = U^2$ với $U$ phân phối đều trên $[0, 1]$. Trái: hàm phân phối $F_X(t) = \sqrt t$. Phải: mật độ $\frac{1}{2 \sqrt t}$, với các tỉ số $\mu_X(I) / m(I)$ trên các khoảng nhị phân có độ dài $2^{-4}$ dưới dạng các bậc. Bậc đầu tiên có chiều cao $4$, và mật độ không bị chặn gần $0$.
:::

Một phân phối không nhất thiết có mật độ. Một phân phối rời rạc được mang bởi một tập đếm được, và độ đo Cantor là một phân phối không có khối lượng điểm nào và không có mật độ. Theo @prop:radn-line-decomposition mỗi phân phối là tổng của một phần liên tục tuyệt đối, một phần kỳ dị liên tục và một phần nguyên tử.

### Kỳ vọng có điều kiện theo một biến ngẫu nhiên

Bây giờ ta chứng minh phần tồn tại của @thm:conditional-expectation-exists. Cho $X$ là một biến ngẫu nhiên và $Y$ khả tích. Với các tập Borel $B \subseteq \mathbb{R}$, đặt
$$ \nu(B) = \mathbb{E}[Y \, \mathbf{1}_{\{X \in B\}}] . $$
Ánh xạ $\lambda(E) = \mathbb{E}[Y \mathbf{1}_E]$ là độ đo có dấu $Y \cdot \mathbb{P}$ trên $\mathcal{F}$ (@ex:radn-signed-kinds), và $\nu(B) = \lambda(\{X \in B\})$. Tạo ảnh qua $X$ giữ các hợp rời nhau, nên $\nu$ là một độ đo có dấu trên $\mathcal{B}(\mathbb{R})$. Nếu $\mu_X(B) = 0$, thì $Y \mathbf{1}_{\{X \in B\}} = 0$ hầu chắc chắn, nên $\nu(B) = 0$. Vậy $\nu \ll \mu_X$, và $\mu_X$ hữu hạn. @thm:radn-radon-nikodym cho một hàm Borel $g$, khả tích đối với $\mu_X$, với $\nu(B) = \int_B g \, d\mu_X$. Theo @prop:lint-translation với $T = X$, $Z = g(X)$ khả tích và
$$ \int_B g \, d\mu_X = \int (g \mathbf{1}_B) \circ X \, d\mathbb{P} = \mathbb{E}[Z \, \mathbf{1}_{\{X \in B\}}] . $$
Nên $\mathbb{E}[Y \mathbf{1}_{\{X \in B\}}] = \mathbb{E}[Z \mathbf{1}_{\{X \in B\}}]$ với mỗi tập Borel $B$, và $Z$ là một kỳ vọng có điều kiện của $Y$ theo $X$ (@def:ce-general).

Các tập $\{X \in B\}$ tạo thành σ-đại số $\sigma(X) \subseteq \mathcal{F}$ sinh bởi $X$. Nên $Z$ cũng thỏa mãn @eq:radn-conditional với $\mathcal{G} = \sigma(X)$, và $\mathbb{E}[Y \mid X] = \mathbb{E}[Y \mid \sigma(X)]$ hầu chắc chắn. Chứng minh trên cho nhiều hơn: kỳ vọng có điều kiện là một hàm Borel của $X$, chính là đạo hàm $\frac{d\nu}{d\mu_X}$ lấy tại $X$. Công thức thứ nhất $\mathbb{E}[\mathbb{E}[Y \mid X]] = \mathbb{E}[Y]$ của quy tắc tháp @thm:tower-rule của P1 là trường hợp $\mathcal{G} = \sigma(X)$ và $\mathcal{H} = \{\emptyset, \Omega\}$ của @prop:radn-tower.

::: check chk:radn-link-p1
1. Cho $X$ phân phối đều trên $\{0, 1\}$ và $Y = 2X + 1$. Tìm $\nu(B)$ với $B = \{1\}$, và $g = \frac{d\nu}{d\mu_X}$ tại các điểm $0$ và $1$.
2. Tìm mật độ của $X = -\ln U$ với $U$ phân phối đều trên $(0, 1)$ dưới dạng $\frac{d\mu_X}{dm}$.
3. Một biến ngẫu nhiên có phân phối $\frac12 \delta_0 + \frac12 \mu_c$ có mật độ không?
:::
