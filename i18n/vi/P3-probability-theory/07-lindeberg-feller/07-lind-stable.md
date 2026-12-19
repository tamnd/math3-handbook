---
title: Phương sai vô hạn và phân phối ổn định
source: content/P3-probability-theory/07-lindeberg-feller/07-lind-stable.md
source_hash: "b8a8c555"
translator: agent
reviewed_by: ""
---

Mọi định lý cho đến giờ đều cần phương sai hữu hạn. Mục này cho thấy điều gì xảy ra khi không có chúng. Các tổng vẫn hội tụ theo phân phối sau một phép đổi thang đo, nhưng thang đo là $n^{1/\alpha}$ thay vì $\sqrt{n}$, và các giới hạn là những phân phối mới.

## Tổng của các biến Pareto

::: example ex:lind-symmetric-pareto (Tổng Pareto đối xứng)
Cho $0 < \alpha < 2$, và cho $X$ có hàm mật độ $\alpha / (2 \lvert x \rvert^{\alpha + 1})$ với $\lvert x \rvert \ge 1$, sao cho $\mathbb{P}(\lvert X \rvert > x) = x^{-\alpha}$ với $x \ge 1$. Khi đó $\mathbb{E} X^2 = \int_1^\infty \alpha x^{1 - \alpha} \, dx = \infty$. Với các hạt giống $40$, $41$ và $42$ cho ba hàng của bảng, chương trình Go lập $S_n / n^{1/\alpha}$ với $n = 1000$, $20\,000$ lần, và ước lượng hàm đặc trưng $\mathbb{E} \cos(t S_n / n^{1/\alpha})$ của nó. Cột giới hạn là $e^{-c_\alpha \lvert t \rvert^\alpha}$, với hằng số $c_\alpha$ của @thm:lind-stable.

| $\alpha$ | $c_\alpha$ | $t = 0.5$, mô phỏng | giới hạn | $t = 1$, mô phỏng | giới hạn |
|:---|---:|---:|---:|---:|---:|
| $0.5$ | $1.25331$ | $0.4164$ | $0.4122$ | $0.2841$ | $0.2856$ |
| $1$ | $1.57080$ | $0.4500$ | $0.4559$ | $0.2058$ | $0.2079$ |
| $1.5$ | $2.50663$ | $0.4280$ | $0.4122$ | $0.0911$ | $0.0815$ |

Hai hàng đầu khớp nhau trong phạm vi sai số của mô phỏng, vào khoảng $0.005$. Với $\alpha = 1.5$ sự khớp kém hơn, và chứng minh dưới đây cho thấy lý do.
:::

::: theorem thm:lind-stable (Tổng Pareto và giới hạn ổn định)
Cho $X_1, X_2, \ldots$ độc lập có phân phối của @ex:lind-symmetric-pareto, với $0 < \alpha < 2$, và cho $S_n = X_1 + \cdots + X_n$. Khi đó $S_n / n^{1/\alpha}$ hội tụ theo phân phối tới một phân phối có hàm đặc trưng $e^{-c_\alpha \lvert t \rvert^\alpha}$, trong đó
$$ c_\alpha = \alpha \int_0^\infty \frac{1 - \cos u}{u^{\alpha + 1}} \, du . $$ {#eq:lind-stable-constant}
Nói riêng, $e^{-c \lvert t \rvert^\alpha}$ là một hàm đặc trưng với mỗi $c > 0$ và $0 < \alpha < 2$.
:::

::: proof
Tích phân trong @eq:lind-stable-constant hữu hạn: gần $0$, $1 - \cos u \le u^2/2$ và $u^{1 - \alpha}$ khả tích vì $\alpha < 2$, còn gần $\infty$, $1 - \cos u \le 2$ và $u^{-\alpha - 1}$ khả tích vì $\alpha > 0$. Phân phối của $X$ đối xứng, nên hàm đặc trưng của nó là hàm thực. Với $s \ne 0$, phép đổi biến $u = \lvert s \rvert x$ cho
$$ 1 - \varphi(s) = \int_1^\infty (1 - \cos sx) \frac{\alpha}{x^{\alpha + 1}} \, dx = \alpha \lvert s \rvert^\alpha \int_{\lvert s \rvert}^\infty \frac{1 - \cos u}{u^{\alpha + 1}} \, du . $$ {#eq:lind-pareto-chf}
Cố định $t \ne 0$ và đặt $s = t/n^{1/\alpha}$. Khi đó $n \lvert s \rvert^\alpha = \lvert t \rvert^\alpha$, và
$$ n (1 - \varphi(t / n^{1/\alpha})) = c_\alpha \lvert t \rvert^\alpha - \alpha \lvert t \rvert^\alpha \int_0^{\lvert s \rvert} \frac{1 - \cos u}{u^{\alpha + 1}} \, du \to c_\alpha \lvert t \rvert^\alpha , $$
vì tích phân trên $[0, \lvert s \rvert]$ tiến tới $0$. Theo @prop:chf-sum và phần 4 của @prop:chf-basic, $S_n / n^{1/\alpha}$ có hàm đặc trưng $\varphi(t/n^{1/\alpha})^n = (1 - c_n/n)^n$ với $c_n \to c_\alpha \lvert t \rvert^\alpha$. Theo @lem:clt-exp-limit, đại lượng này tiến tới $e^{-c_\alpha \lvert t \rvert^\alpha}$. Giới hạn liên tục tại $0$, nên @thm:chf-levy-continuity cho sự hội tụ theo phân phối. Với khẳng định cuối, $e^{-c \lvert t \rvert^\alpha}$ là hàm đặc trưng của $(c/c_\alpha)^{1/\alpha} W$ nếu $W$ là giới hạn.
:::

Hằng số này có dạng đóng $c_\alpha = \Gamma(1 - \alpha) \cos(\pi \alpha / 2)$ với $\alpha \ne 1$, và $c_1 = \pi/2$ [@feller1971]. Vậy $c_{1/2} = \sqrt{\pi/2}$ và $c_{3/2} = \sqrt{2\pi}$. Chương trình Go tính @eq:lind-stable-constant bằng một chuỗi và công thức Simpson, và kiểm tra các giá trị này.

Chứng minh cũng giải thích sự hội tụ chậm khi $\alpha = 1.5$. Trên $[0, \lvert s \rvert]$, $1 - \cos u \approx u^2/2$, nên tích phân ở đó xấp xỉ $\lvert s \rvert^{2 - \alpha}/(2(2 - \alpha))$, và
$$ n (1 - \varphi(t / n^{1/\alpha})) \approx c_\alpha \lvert t \rvert^\alpha - \frac{\alpha t^2}{2(2 - \alpha)} \, n^{1 - 2/\alpha} . $$
Số hạng hiệu chỉnh giảm như $n^{1 - 2/\alpha}$, tức là $n^{-1/3}$ khi $\alpha = 1.5$ và $n^{-3}$ khi $\alpha = 0.5$. Với $\alpha = 1.5$, $n = 1000$ và $t = 0.5$, nó dự đoán $e^{-0.8862 + 0.0375} = 0.428$, khớp với giá trị mô phỏng $0.4280$.

## Phân phối ổn định

::: definition def:lind-stable (Phân phối ổn định)
Cho $\mu$ là một phân phối trên $\mathbb{R}$ không phải là một khối lượng điểm. Khi đó $\mu$ là một **phân phối ổn định** nếu, với $X, X_1, X_2, \ldots$ độc lập có phân phối $\mu$ và với mỗi $n \ge 1$, tồn tại $a_n > 0$ và $b_n \in \mathbb{R}$ sao cho $X_1 + \cdots + X_n$ có phân phối của $a_n X + b_n$.
:::

Các phân phối chuẩn là ổn định, với $a_n = \sqrt{n}$. Phân phối có hàm đặc trưng $e^{-c \lvert t \rvert^\alpha}$, $0 < \alpha \le 2$, là ổn định với $a_n = n^{1/\alpha}$ và $b_n = 0$, vì $(e^{-c \lvert t \rvert^\alpha})^n = e^{-c \lvert n^{1/\alpha} t \rvert^\alpha}$. Nó được gọi là phân phối ổn định đối xứng với chỉ số $\alpha$. Với $\alpha = 2$ nó là một phân phối chuẩn, và với $\alpha = 1$ nó là một phân phối Cauchy (@prop:chf-table). Có thể chứng minh rằng với mọi phân phối ổn định, $a_n = n^{1/\alpha}$ với một $\alpha \in (0, 2]$ nào đó [@feller1971]. @fig:lind-stable cho thấy các hàm mật độ, mà ta tính từ @prop:chf-density. Trong mọi phân phối ổn định, chỉ có ba phân phối có hàm mật độ dạng đóng bằng các hàm sơ cấp: phân phối chuẩn, phân phối Cauchy, và phân phối Lévy một phía với $\alpha = 1/2$.

::: figure fig:lind-stable {fig=p3-lind-stable width=1.0 panels=2}
Các phân phối ổn định đối xứng có hàm đặc trưng $e^{-\lvert t \rvert^\alpha}$. (a) Các hàm mật độ với $\alpha = 0.5$, $1$, $1.5$ và $2$, được tính bằng công thức nghịch đảo của @prop:chf-density. Với $\alpha$ nhỏ hơn, đỉnh cao hơn và đuôi nặng hơn. (b) Đuôi $\log_{10} \mathbb{P}(X > x)$ theo $\log_{10} x$ với $\alpha = 1$ và $1.5$, cùng các đường thẳng có độ dốc $-\alpha$ (nét đứt). Đuôi chuẩn rơi ra ngoài khung hình.
:::

::: proposition prop:lind-stable-moments (Phân phối ổn định không có phương sai)
Cho $X$ có hàm đặc trưng $e^{-c \lvert t \rvert^\alpha}$ với $c > 0$ và $0 < \alpha < 2$. Khi đó $\mathbb{E} X^2 = \infty$. Nếu $\alpha < 1$ thì cũng có $\mathbb{E} \lvert X \rvert = \infty$.
:::

::: proof
Nếu $\mathbb{E} X^2 < \infty$ thì $\mathbb{E} X = 0$ do tính đối xứng, và @cor:chf-second-order cho $(1 - \varphi(t))/t^2 \to \mathbb{E} X^2 / 2 < \infty$ khi $t \to 0$. Nhưng $1 - e^{-c \lvert t \rvert^\alpha} \ge c \lvert t \rvert^\alpha / 2$ với $t$ nhỏ, và $\lvert t \rvert^{\alpha - 2} \to \infty$. Nếu $\mathbb{E} \lvert X \rvert < \infty$ thì $\lvert 1 - \varphi(t) \rvert \le \lvert t \rvert \, \mathbb{E} \lvert X \rvert$, vì $\lvert e^{iu} - 1 \rvert \le \lvert u \rvert$. Với $\alpha < 1$ điều này mâu thuẫn với cùng cận dưới đó, vì $\lvert t \rvert^{\alpha - 1} \to \infty$.
:::

Chính xác hơn, $\mathbb{P}(X > x)$ giảm như $x^{-\alpha}$, như trong khung (b), và do đó $\mathbb{E} \lvert X \rvert^p < \infty$ khi và chỉ khi $p < \alpha$. Phân phối Cauchy, với $\alpha = 1$, cũng có $\mathbb{E} \lvert X \rvert = \infty$. Vì vậy một phân phối ổn định với $\alpha < 2$ không bao giờ là giới hạn trong định lý giới hạn trung tâm.

## Một phân phối Pareto một phía

::: example ex:lind-one-sided-pareto (Tổng Pareto được định tâm)
Cho $X \ge 1$ với $\mathbb{P}(X > x) = x^{-3/2}$ với $x \ge 1$. Khi đó $\mathbb{E} X = 3$ và $\mathbb{E} X^2 = \infty$. Luật mạnh cho $S_n / n \to 3$, nhưng phương sai mẫu không dần ổn định. Với hạt giống $30$, chương trình Go tìm được các trung bình mẫu $2.5544$, $2.9850$ và $2.9903$ với $10^3$, $10^5$ và $10^7$ giá trị, và các phương sai mẫu $14.23$, $477.32$ và $811.45$. Thang đo đúng cho $S_n - 3n$ là $n^{2/3}$. Với các hạt giống $20$, $21$ và $22$, chương trình lập $(S_n - 3n)/n^{2/3}$ $20\,000$ lần với mỗi $n$. Các phân vị của kết quả như sau.

| | $1\%$ | $25\%$ | $50\%$ | $75\%$ | $99\%$ |
|:---|---:|---:|---:|---:|---:|
| $n = 10$ | $-3.5358$ | $-2.4264$ | $-1.4990$ | $0.0658$ | $22.0582$ |
| $n = 100$ | $-4.7912$ | $-2.7366$ | $-1.4438$ | $0.4360$ | $19.9822$ |
| $n = 1000$ | $-5.4414$ | $-2.9184$ | $-1.4082$ | $0.6672$ | $19.7718$ |
| giới hạn | $-6.2206$ | $-3.0130$ | $-1.3225$ | $0.8885$ | $21.5053$ |

Phân phối này còn rất xa mới đối xứng: trung vị âm, và đuôi phải dài. Hàng cuối lấy từ phân phối giới hạn của @exr:lind-one-sided-pareto, bằng phép nghịch đảo số. Các tứ phân vị dịch chuyển chậm về phía nó, với tốc độ $n^{-1/3}$ của số hạng hiệu chỉnh ở trên. @fig:lind-pareto vẽ phân phối với $n = 1000$ và sự tăng của phương sai mẫu.
:::

::: figure fig:lind-pareto {fig=p3-lind-pareto width=1.0 panels=2}
Phân phối Pareto với $\mathbb{P}(X > x) = x^{-3/2}$. (a) Biểu đồ tần suất của $(S_n - 3n)/n^{2/3}$ với $n = 1000$ và $20\,000$ mẫu, so với hàm mật độ của giới hạn ổn định (đường liền). (b) Trung bình mẫu (chấm) và $\log_{10}$ của phương sai mẫu (vòng tròn) của $m$ giá trị đầu tiên, theo $\log_{10} m$. Trung bình ổn định tại $3$, còn phương sai tiếp tục tăng.
:::

## Miền hấp dẫn và phân phối khả phân vô hạn

Một phân phối $\mu$ thuộc **miền hấp dẫn** của một phân phối $G$ nếu, với $X_1, X_2, \ldots$ độc lập có phân phối $\mu$, tồn tại $a_n > 0$ và $b_n$ sao cho $(X_1 + \cdots + X_n - b_n)/a_n \Rightarrow G$. Theo @thm:chf-clt, mọi phân phối có phương sai dương hữu hạn đều thuộc miền hấp dẫn của $N(0, 1)$. Theo @thm:lind-stable, phân phối Pareto đối xứng với chỉ số $\alpha$ thuộc miền hấp dẫn của phân phối ổn định đối xứng với chỉ số $\alpha$. Chỉ các phân phối ổn định và các khối lượng điểm mới có miền hấp dẫn, vì giới hạn của $(S_{kn} - b_{kn})/a_{kn}$ cũng là một giới hạn của tổng của $k$ khối độc lập. Một phân phối thuộc miền hấp dẫn của một phân phối ổn định với chỉ số $\alpha < 2$ khi các đuôi của nó có bậc $x^{-\alpha}$, theo một nghĩa chính xác cho phép một thừa số biến thiên chậm [@feller1971].

Một phân phối $\mu$ là một **phân phối khả phân vô hạn** nếu, với mỗi $n$, nó là phân phối của tổng của $n$ biến độc lập có cùng phân phối. Các phân phối chuẩn, các phân phối Poisson và các phân phối ổn định là khả phân vô hạn, chẳng hạn $e^{\lambda(e^{it} - 1)} = (e^{(\lambda/n)(e^{it} - 1)})^n$. Phân phối đều trên $[-1, 1]$ thì không, vì hàm đặc trưng $\sin t / t$ của nó có các không điểm, trong khi hàm đặc trưng của một phân phối khả phân vô hạn không có không điểm nào. Các phân phối khả phân vô hạn chính là các giới hạn của các tổng theo hàng $X_{n,1} + \cdots + X_{n,k_n} - b_n$, trong đó các số hạng của mỗi hàng độc lập và nhỏ đều theo xác suất, và $b_n$ là các hằng số. Ở đây các số hạng không cần được định tâm, và tổng các phương sai của chúng không cần bằng $1$. Giới hạn Poisson của P1, cho tổng của $n$ biến Bernoulli với tham số $\lambda/n$, là một ví dụ. Lévy và Khinchin đã mô tả tất cả các phân phối này [@gnedenkokolmogorov1954]: hàm đặc trưng là $e^{\psi(t)}$ với
$$ \psi(t) = i b t - \frac{\sigma^2 t^2}{2} + \int_{\mathbb{R} \setminus \{0\}} \big( e^{itx} - 1 - itx \mathbf{1}\{\lvert x \rvert \le 1\} \big) \, \nu(dx) , $$ {#eq:lind-levy-khinchin}
trong đó $b \in \mathbb{R}$, $\sigma^2 \ge 0$, và $\nu$ là một độ đo với $\int \min(1, x^2) \, \nu(dx) < \infty$. Phần chuẩn là $\sigma^2$, và $\nu$ mô tả các bước nhảy. Với phân phối ổn định đối xứng có chỉ số $\alpha < 2$, $\sigma^2 = 0$ và $\nu(dx) = c \lvert x \rvert^{-\alpha - 1} dx$, như @eq:lind-pareto-chf gợi ý. Chương 12 gặp quá trình Poisson, có các số gia mang phân phối Poisson, và Tập P4 nghiên cứu các quá trình có số gia khả phân vô hạn.

::: check chk:lind-stable
1. Trong @ex:lind-symmetric-pareto với $\alpha = 1$, phân phối giới hạn của $S_n / n$ là gì? $S_n / n$ có hội tụ hầu chắc chắn không?
2. Chứng minh rằng tổng của hai biến ổn định đối xứng độc lập có cùng chỉ số $\alpha$ và các hằng số $c_1$ và $c_2$ là ổn định đối xứng với hằng số $c_1 + c_2$.
3. Phân phối mũ có khả phân vô hạn không? Hãy dùng hàm đặc trưng $1/(1 - it)$ của nó.
:::

## Kiểm định Pearson và mô hình Gauss trong P2 {#sec:lind-link-p2 link=P2}

Trong P2, vectơ $N(\mu, \Sigma)$ của @def:lind-gaussian-vector là [[multivariate-normal-distribution|phân phối chuẩn nhiều chiều]], và $\Sigma$ là [[covariance-matrix|ma trận hiệp phương sai]] của nó. @prop:lind-pearson là cơ sở của [[goodness-of-fit-test|kiểm định độ phù hợp]] khi bình phương: ta bác bỏ mô hình $p$ ở mức $0.05$ khi $X^2$ vượt quá điểm $95\%$ của $\chi^2(k - 1)$, bằng $11.07$ với con xúc xắc. Trong $\mathbb{R}^d$, [[delta-method|phương pháp delta]] kết hợp @thm:lind-multivariate với một khai triển Taylor, và [[linear-regression-model|mô hình hồi quy tuyến tính]] dùng các vectơ Gauss và các phép chiếu của @prop:lind-pearson.
