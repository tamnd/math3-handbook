---
title: Hàm điểm và thông tin
source: content/P2-statistics/04-maximum-likelihood/03-mle-information.md
source_hash: "893ba4af"
translator: agent
reviewed_by: ""
---

MLE nằm ở nơi hệ số góc của hàm log hợp lý bằng 0. Trước khi quan sát, hệ số góc đó là một hàm ngẫu nhiên của $\theta$. Mục này nghiên cứu phân phối của nó tại giá trị thật. Trung bình của nó bằng 0, và phương sai của nó, thông tin Fisher, đo một quan sát cho ta biết bao nhiêu về $\theta$.

Trong mục này và ba mục tiếp theo, tham số là một số thực trong một khoảng mở $\Theta$. Ta giả sử các điều kiện chính quy: tập $\{x : f(x; \theta) > 0\}$ không phụ thuộc vào $\theta$, hàm $\theta \mapsto f(x; \theta)$ khả vi liên tục hai lần với mỗi $x$, và ta có thể lấy đạo hàm $\int f(x; \theta) \, dx$ hai lần dưới dấu tích phân (@lem:tech-differentiate-under). Với các hàm khối xác suất, các tích phân là các tổng. Mô hình đều trên $(0, \theta)$ không thỏa mãn điều kiện thứ nhất.

## Hàm điểm

::: definition def:mle-score (Hàm điểm)
**Hàm điểm** của một mẫu là đạo hàm của hàm log hợp lý,
$$ S_n(\theta) = \ell_n'(\theta) = \sum_{i=1}^n \frac{\partial}{\partial\theta} \ln f(x_i; \theta) . $$
Ta viết $S(\theta; x) = \frac{\partial}{\partial\theta} \ln f(x; \theta)$ cho hàm điểm của một quan sát.
:::

::: lean def:mle-score
:::

::: example ex:mle-poisson-score
Với các số đếm Poisson, $\ln f(x; \lambda) = x \ln\lambda - \lambda - \ln x!$, nên $S(\lambda; x) = \frac{x}{\lambda} - 1$ và $S_n(\lambda) = \frac{T}{\lambda} - n$ với $T = \sum_i x_i$. @fig:mle-score vẽ $S_{20}$ với năm mẫu mô phỏng cỡ 20 từ phân phối với $\lambda = 3$. Mỗi đường cong đi xuống, và nó cắt 0 tại trung bình riêng $\frac{T}{20}$ của nó: tại 3.35, 2.6, 3.25, 2.8 và 3.3. Tại giá trị thật $\lambda = 3$, năm hàm điểm phân tán quanh 0.
:::

::: figure fig:mle-score {fig=p2-mle-score width=1}
Hàm điểm $S(\lambda) = \frac{T}{\lambda} - 20$ của năm mẫu Poisson mô phỏng cỡ 20 với trung bình 3. Mỗi đường cong cắt 0 tại trung bình mẫu của nó, tức là MLE. Tại giá trị thật $\lambda = 3$ các hàm điểm phân tán quanh 0.
:::

::: proposition prop:mle-score-mean-zero (Hàm điểm có trung bình 0)
Dưới các điều kiện chính quy, $E_\theta S(\theta; X) = 0$ với mọi $\theta \in \Theta$.
:::

::: proof
Trên tập mà $f > 0$, $S(\theta; x) f(x; \theta) = \frac{\partial}{\partial\theta} f(x; \theta)$. Vậy
$$ E_\theta S(\theta; X) = \int \frac{\partial}{\partial\theta} f(x; \theta) \, dx = \frac{d}{d\theta} \int f(x; \theta) \, dx = \frac{d}{d\theta} 1 = 0 , $$
trong đó ta đổi chỗ đạo hàm và tích phân nhờ các điều kiện chính quy.
:::

::: lean prop:mle-score-mean-zero
:::

Trong ví dụ Poisson, $E_\lambda S(\lambda; X) = \frac{E X}{\lambda} - 1 = 0$. Trung bình bằng 0 chỉ tại giá trị thật. Dưới $P_3$, hàm điểm tại $\lambda = 2.5$ có trung bình $\frac{3}{2.5} - 1 = 0.2$ trên mỗi quan sát.

## Thông tin Fisher

::: definition def:mle-fisher-information (Thông tin Fisher)
**Thông tin Fisher** của một quan sát là
$$ I(\theta) = E_\theta \big[ S(\theta; X)^2 \big] = \operatorname{Var}_\theta S(\theta; X) . $$
Thông tin của một mẫu $X_1, \dots, X_n$ là $I_n(\theta) = \operatorname{Var}_\theta S_n(\theta)$.
:::

::: lean def:mle-fisher-information
:::

Hai dạng trùng nhau theo @prop:mle-score-mean-zero. Thông tin lớn nghĩa là hàm điểm biến đổi mạnh theo dữ liệu. Khi đó hệ số góc của $\ell_n$ tại $\theta$ là một tín hiệu nhạy, và dữ liệu phân biệt tốt $\theta$ với các giá trị lân cận. Định lý tiếp theo cho một công thức thứ hai, thường dễ tính hơn và gắn thông tin với độ cong của $\ell$.

::: theorem thm:mle-information-identity (Đẳng thức thông tin)
Dưới các điều kiện chính quy,
$$ I(\theta) = -E_\theta \Big[ \frac{\partial^2}{\partial\theta^2} \ln f(X; \theta) \Big] . $$
:::

::: proof
Viết $f'$ và $f''$ cho các đạo hàm của $f(x; \theta)$ theo $\theta$. Tại những nơi $f > 0$,
$$ \frac{\partial^2}{\partial\theta^2} \ln f = \frac{\partial}{\partial\theta} \frac{f'}{f} = \frac{f''}{f} - \Big(\frac{f'}{f}\Big)^2 = \frac{f''}{f} - S^2 . $$
Lấy trung bình dưới $P_\theta$. Số hạng thứ nhất có trung bình $\int f''(x; \theta) \, dx = \frac{d^2}{d\theta^2} \int f(x; \theta) \, dx = 0$, nhờ phép đổi chỗ thứ hai giữa đạo hàm và tích phân. Vậy $E_\theta \frac{\partial^2}{\partial\theta^2} \ln f = -E_\theta S^2 = -I(\theta)$.
:::

::: lean thm:mle-information-identity
:::

::: example ex:mle-information-examples
Với một phép thử Bernoulli, $\ln f(x; p) = x \ln p + (1 - x) \ln(1 - p)$, có đạo hàm cấp hai là $-\frac{x}{p^2} - \frac{1-x}{(1-p)^2}$. Trung bình của nó là $-\frac1p - \frac{1}{1-p}$, nên $I(p) = \frac{1}{p(1-p)}$. Với phân phối Poisson, đạo hàm cấp hai là $-\frac{x}{\lambda^2}$, nên $I(\lambda) = \frac{1}{\lambda}$. Với $\mathcal N(\mu, \sigma^2)$ khi $\sigma$ đã biết, đạo hàm cấp hai theo $\mu$ là hằng số $-\frac{1}{\sigma^2}$, nên $I(\mu) = \frac{1}{\sigma^2}$. Trong mỗi trường hợp, thông tin là nghịch đảo của phương sai của một quan sát, một sự trùng hợp của ba mô hình này mà mục sau sẽ giải thích.
:::

::: proposition prop:mle-information-additive (Thông tin cộng lại)
Với một mẫu i.i.d., $I_n(\theta) = n \, I(\theta)$.
:::

::: proof
$S_n(\theta) = \sum_i S(\theta; X_i)$ là tổng của các số hạng độc lập, nên phương sai của nó là tổng các phương sai, theo @thm:variance-of-sum.
:::

::: lean prop:mle-information-additive
:::

## Thông tin và độ cong

Đẳng thức thông tin nói rằng $I_n(\theta)$ là độ cong trung bình $-E_\theta \ell_n''(\theta)$. Với dữ liệu quan sát được, độ cong $-\ell_n''(\hat\theta)$ tại cực đại đo độ nhọn của đỉnh. @fig:mle-information so sánh hai mẫu Bernoulli gồm 40 lần thử. Với 4 lần thành công, $\hat p = 0.1$ và độ cong là $\frac{40}{0.1 \cdot 0.9} \approx 444$. Với 20 lần thành công, $\hat p = 0.5$ và độ cong là $\frac{40}{0.25} = 160$. Đỉnh thứ nhất nhọn hơn. Gần biên của $[0, 1]$, một phép thử mang nhiều thông tin hơn, vì $p(1-p)$, phương sai của một phép thử, nhỏ ở đó.

::: figure fig:mle-information {fig=p2-mle-information width=1}
Hai hàm log hợp lý Bernoulli với $n = 40$, mỗi hàm được dịch để cực đại bằng 0. Với 4 lần thành công, đỉnh tại $\hat p = 0.1$ có độ cong 444; với 20 lần thành công, đỉnh tại $0.5$ có độ cong 160. Các đường nét đứt là các parabol có các độ cong này.
:::

Một phép đổi tham số làm thay đổi thông tin. Nếu $\theta = h(\psi)$ với $h$ khả vi, quy tắc dây chuyền cho hàm điểm $S(h(\psi); x) \, h'(\psi)$ theo tham số $\psi$, nên
$$ I^{(\psi)}(\psi) = I(h(\psi)) \, h'(\psi)^2 . $$
Với mô hình Bernoulli theo tham số tự nhiên $\eta = \ln\frac{p}{1-p}$, $p = \frac{e^\eta}{1 + e^\eta}$ có $\frac{dp}{d\eta} = p(1-p)$, và $I^{(\eta)} = \frac{p^2(1-p)^2}{p(1-p)} = p(1-p)$.

## Nhiều tham số

Với một tham số $\theta = (\theta_1, \dots, \theta_k)$ trong một tập mở của $\mathbb R^k$, hàm điểm là gradient $\nabla_\theta \ln f(x; \theta)$, một vectơ có trung bình 0. Thông tin Fisher là ma trận $k \times k$
$$ I(\theta)_{jl} = E_\theta \Big[ \frac{\partial \ln f}{\partial\theta_j} \, \frac{\partial \ln f}{\partial\theta_l} \Big] = -E_\theta \Big[ \frac{\partial^2 \ln f}{\partial\theta_j \, \partial\theta_l} \Big] , $$
ma trận hiệp phương sai của hàm điểm. Các chứng minh là những chứng minh của @prop:mle-score-mean-zero và @thm:mle-information-identity, áp dụng cho mỗi đạo hàm riêng. Với $\mathcal N(\mu, \sigma^2)$ trong tọa độ $(\mu, \sigma^2)$, các đạo hàm cấp hai của $\ln f = -\frac12 \ln \sigma^2 - \frac{(x - \mu)^2}{2\sigma^2} + c$ cho
$$ I(\mu, \sigma^2) = \begin{pmatrix} 1/\sigma^2 & 0 \\ 0 & 1/(2\sigma^4) \end{pmatrix} . $$
Số 0 ngoài đường chéo nói rằng, ở bậc nhất, dữ liệu cho ta thông tin về $\mu$ và về $\sigma^2$ một cách riêng rẽ.

::: check chk:mle-information
1. Tìm hàm điểm và thông tin của một quan sát từ phân phối mũ với cường độ $\lambda$.
2. Với phân phối Poisson, tính trực tiếp $I(\lambda)$ từ $E S^2$, và so sánh với @ex:mle-information-examples.
3. Thông tin về $p$ trong 40 phép thử Bernoulli khi $p = 0.1$ là bao nhiêu?
:::
