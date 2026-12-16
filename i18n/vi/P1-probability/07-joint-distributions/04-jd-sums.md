---
title: Tổng của các biến độc lập
source: content/P1-probability/07-joint-distributions/04-jd-sums.md
source_hash: "f9a64e3c"
translator: agent
reviewed_by: ""
---

Gieo hai con xúc xắc và cộng các số lại. Tổng bằng 7 với sáu kết quả $(1, 6), (2, 5), \ldots, (6, 1)$, nằm trên một đường chéo của bảng $6 \times 6$ các kết quả. Vậy $\mathbb{P}(S = 7) = \frac{6}{36}$. Tổng quát, để có xác suất của một tổng $s$, ta đi dọc đường chéo $x + y = s$ và cộng xác suất của các ô. Khi các con xúc xắc độc lập, mỗi ô là tích của hai xác suất. Phép toán này trên hai phân phối, “nhân rồi cộng dọc các đường chéo”, có một tên gọi.

## Tích chập

::: definition def:jd-convolution (Tích chập)
1. Cho $p$ và $q$ là các hàm trên tập số nguyên $\mathbb{Z}$ với $\sum_j |p(j)| < \infty$ và $\sum_j |q(j)| < \infty$. **Tích chập** của chúng là hàm
$$ (p * q)(k) = \sum_{j \in \mathbb{Z}} p(j) \, q(k - j) , \qquad k \in \mathbb{Z} . $$
2. Cho $f$ và $g$ là các hàm liên tục từng khúc trên $\mathbb{R}$ với $\int |f| < \infty$ và $\int |g| < \infty$. Tích chập của chúng là hàm
$$ (f * g)(s) = \int_{-\infty}^{\infty} f(x) \, g(s - x) \, dx , \qquad s \in \mathbb{R} , $$
tại mỗi $s$ mà tích phân hội tụ.
:::

Phép thế $j \mapsto k - j$ cho thấy $p * q = q * p$, và điều tương tự đúng cho các mật độ với $x \mapsto s - x$.

::: proposition prop:jd-convolution-pmf (Hàm khối xác suất của một tổng)
Cho $X$ và $Y$ là các biến ngẫu nhiên độc lập với giá trị trong $\mathbb{Z}$. Khi đó $X + Y$ có hàm khối xác suất $p_{X+Y} = p_X * p_Y$:
$$ \mathbb{P}(X + Y = k) = \sum_{j \in \mathbb{Z}} \mathbb{P}(X = j) \, \mathbb{P}(Y = k - j) . $$
:::

::: proof
Biến cố $\{X + Y = k\}$ là hợp rời của các biến cố $\{X = j, Y = k - j\}$, $j \in \mathbb{Z}$. Theo tính cộng tính đếm được và tính độc lập, $\mathbb{P}(X + Y = k) = \sum_j \mathbb{P}(X = j) \, \mathbb{P}(Y = k - j)$.
:::

::: lean prop:jd-convolution-pmf
:::

Với hai con xúc xắc cân đối, $p * p (k)$ đếm các ô trên đường chéo $x + y = k$, chia cho 36: nó bằng $(k - 1)/36$ với $2 \le k \le 7$ và $(13 - k)/36$ với $7 \le k \le 12$.

## Tổng của các biến Poisson

Các cuộc gọi đến từ hai nguồn độc lập với số cuộc gọi có phân phối Poisson, trung bình 2 và 1 cuộc mỗi phút. Tổng số cuộc gọi có phân phối Poisson với trung bình 3. Chương 5 để điều này lại thành @exr:dl-poisson-sum, và bây giờ ta chứng minh nó.

::: theorem thm:jd-poisson-sum (Tổng của các biến Poisson độc lập)
Cho $X \sim \operatorname{Poisson}(\lambda)$ và $Y \sim \operatorname{Poisson}(\mu)$ độc lập. Khi đó $X + Y \sim \operatorname{Poisson}(\lambda + \mu)$. Tổng quát hơn, nếu $X_1, \ldots, X_n$ độc lập và $X_i \sim \operatorname{Poisson}(\lambda_i)$ thì $X_1 + \cdots + X_n \sim \operatorname{Poisson}(\lambda_1 + \cdots + \lambda_n)$.
:::

::: proof
Theo @prop:jd-convolution-pmf, với $k \ge 0$ chỉ các số hạng $0 \le j \le k$ đóng góp, và
$$ \mathbb{P}(X + Y = k) = \sum_{j=0}^{k} e^{-\lambda} \frac{\lambda^j}{j!} \, e^{-\mu} \frac{\mu^{k-j}}{(k - j)!} = \frac{e^{-(\lambda + \mu)}}{k!} \sum_{j=0}^{k} \binom{k}{j} \lambda^j \mu^{k-j} = e^{-(\lambda + \mu)} \frac{(\lambda + \mu)^k}{k!} , $$
theo định lý nhị thức. Với $n$ biến, dùng quy nạp theo $n$. Tổng $S = X_1 + \cdots + X_{n-1}$ là một hàm của $(X_1, \ldots, X_{n-1})$, nên nó độc lập với $X_n$ theo @prop:jd-functions-independent. Theo giả thiết quy nạp $S \sim \operatorname{Poisson}(\lambda_1 + \cdots + \lambda_{n-1})$, và trường hợp hai biến hoàn tất chứng minh.
:::

Tương tự, các biến $\operatorname{Bin}(m, p)$ và $\operatorname{Bin}(n, p)$ độc lập có tổng là một biến $\operatorname{Bin}(m + n, p)$ (@exr:jd-binomial-sum).

## Mật độ của một tổng

Với các biến có mật độ, tổng dọc một đường chéo trở thành một tích phân dọc đường thẳng $x + y = s$.

::: theorem thm:convolution-density (Tích chập của các mật độ)
Cho $X$ và $Y$ độc lập, với các mật độ $f_X$ và $f_Y$. Khi đó $X + Y$ có mật độ $f_X * f_Y$:
$$ f_{X+Y}(s) = \int_{-\infty}^{\infty} f_X(x) \, f_Y(s - x) \, dx . $$
:::

::: proof
Theo @thm:independence-product-density, $(X, Y)$ có mật độ đồng thời $f_X(x) f_Y(y)$. Biến cố $\{X + Y \le t\}$ là biến cố $(X, Y)$ nằm trong nửa mặt phẳng phía dưới đường thẳng $x + y = t$. Tính xác suất của nó như một tích phân lặp, với tích phân theo $y$ ở bên trong:
$$ \mathbb{P}(X + Y \le t) = \int_{-\infty}^{\infty} f_X(x) \Big( \int_{-\infty}^{t - x} f_Y(y) \, dy \Big) dx = \int_{-\infty}^{\infty} f_X(x) \Big( \int_{-\infty}^{t} f_Y(s - x) \, ds \Big) dx , $$
trong đó ta đặt $y = s - x$ trong tích phân bên trong, với $x$ cố định. Hàm dưới dấu tích phân $f_X(x) f_Y(s - x)$ không âm, nên ta có thể đổi thứ tự hai tích phân:
$$ \mathbb{P}(X + Y \le t) = \int_{-\infty}^{t} \Big( \int_{-\infty}^{\infty} f_X(x) f_Y(s - x) \, dx \Big) ds = \int_{-\infty}^{t} (f_X * f_Y)(s) \, ds . $$
Điều này đúng với mọi $t$, nên $f_X * f_Y$ là một mật độ của $X + Y$ (@def:density).
:::

::: example ex:jd-uniform-sum (Ví dụ mẫu: tổng của hai số có phân phối đều)
Cho $U_1$ và $U_2$ độc lập và có phân phối đều trên $[0, 1]$, với mật độ $f = \mathbf{1}_{[0, 1]}$. Hàm dưới dấu tích phân $f(x) f(s - x)$ bằng 1 khi $0 \le x \le 1$ và $0 \le s - x \le 1$, tức là khi $x \in [0, 1] \cap [s - 1, s]$, và bằng 0 trong trường hợp khác. Vậy $(f * f)(s)$ là độ dài của khoảng này:
$$ f_{U_1 + U_2}(s) = \begin{cases} s , & 0 \le s \le 1 , \\ 2 - s , & 1 \le s \le 2 , \\ 0 & \text{trường hợp khác.} \end{cases} $$
Mật độ là một tam giác với đỉnh tại 1, giá trị trung bình. Với ba biến, lấy tích chập của tam giác với $f$ thêm một lần: $f_{U_1 + U_2 + U_3}(s) = \int_{s-1}^{s} f_{U_1 + U_2}(x) \, dx$, điều này cho
$$ f_{U_1 + U_2 + U_3}(s) = \begin{cases} s^2 / 2 , & 0 \le s \le 1 , \\ (-2s^2 + 6s - 3)/2 , & 1 \le s \le 2 , \\ (3 - s)^2 / 2 , & 2 \le s \le 3 . \end{cases} $$
Ở đây ta dùng việc $U_1 + U_2$ độc lập với $U_3$. Ba mảnh nối với nhau không có góc gãy, và đồ thị đã trông giống một quả chuông, như @fig:jd-convolution-uniforms cho thấy.
:::

::: figure fig:jd-convolution-uniforms {fig=p1-convolution-uniforms width=1}
(a) Tích chập $(f * f)(s)$ của mật độ đều $f$ trên $[0, 1]$ là độ dài phần chung của $[0, 1]$ với khoảng dịch chuyển $[s - 1, s]$, ở đây với $s = 1.4$. (b) Các mật độ của $U_1$, của $U_1 + U_2$ và của $U_1 + U_2 + U_3$: một bậc thang, một tam giác và ba mảnh parabol.
:::

Với các thời gian chờ có phân phối mũ, tích chập cho phân phối gamma của Chương 6 (@def:gamma-law). Nếu $X$ và $Y$ độc lập với mật độ $\lambda e^{-\lambda t}$ trên $t > 0$ thì $X + Y$ có mật độ $\lambda^2 s e^{-\lambda s}$ trên $s > 0$ (@exr:jd-exponential-sum).

::: example ex:jd-normal-sum (Tổng của các biến chuẩn độc lập)
Cho $X \sim \mathcal{N}(0, \sigma_1^2)$ và $Y \sim \mathcal{N}(0, \sigma_2^2)$ độc lập, với các mật độ chuẩn của @def:normal-law. Đặt $\sigma^2 = \sigma_1^2 + \sigma_2^2$. Số mũ của $f_X(x) f_Y(s - x)$ là $-\frac12 Q$ với
$$ Q = \frac{x^2}{\sigma_1^2} + \frac{(s - x)^2}{\sigma_2^2} = \frac{\sigma^2}{\sigma_1^2 \sigma_2^2} \Big( x - \frac{\sigma_1^2}{\sigma^2} s \Big)^2 + \frac{s^2}{\sigma^2} , $$
như bạn có thể kiểm tra bằng cách khai triển cả hai vế. Tích phân theo $x$ của $e^{-\frac12 Q}$ là một tích phân chuẩn, $\sqrt{2\pi} \, \sigma_1 \sigma_2 / \sigma \cdot e^{-s^2 / (2\sigma^2)}$. Với các hằng số $1 / (2\pi \sigma_1 \sigma_2)$ của hai mật độ,
$$ f_{X+Y}(s) = \frac{1}{\sqrt{2\pi} \, \sigma} e^{-s^2 / (2\sigma^2)} . $$
Vậy $X + Y \sim \mathcal{N}(0, \sigma_1^2 + \sigma_2^2)$. Kết hợp với @thm:normal-affine cho các giá trị trung bình: tổng của các biến chuẩn độc lập có phân phối chuẩn, và trung bình và phương sai của nó là tổng các trung bình và tổng các phương sai.
:::

::: pitfall pit:jd-convolution-needs-independence (Phân phối của một tổng cần phân phối đồng thời)
Tích chập cho phân phối của $X + Y$ chỉ khi $X$ và $Y$ độc lập. Với $Y = X$ có phân phối đều trên $[0, 1]$, tổng $2X$ có phân phối đều trên $[0, 2]$, không phải tam giác. Với $Y = 1 - X$, tổng là hằng số 1. Phân phối của $X$ và của $Y$ là như nhau trong cả ba trường hợp. Chỉ phân phối đồng thời quyết định.
:::

::: check chk:jd-sums
1. Cho $X$ và $Y$ độc lập, mỗi biến có phân phối đều trên $\{0, 1, 2\}$. Hãy tìm hàm khối xác suất của $X + Y$.
2. Các cuộc gọi đến từ ba nguồn Poisson độc lập với trung bình 0.5, 1 và 1.5 cuộc mỗi phút. Hãy tìm xác suất không có cuộc gọi nào trong một phút.
3. Dùng @thm:convolution-density, hãy tìm $\mathbb{P}(U_1 + U_2 \le 0.5)$ với hai số độc lập có phân phối đều. Hãy kiểm tra kết quả bằng diện tích của một tam giác.
:::
