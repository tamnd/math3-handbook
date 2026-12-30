---
title: Định lý giới hạn trung tâm
source: content/P3-probability-theory/06-characteristic-functions/07-chf-clt.md
source_hash: "6128a014"
translator: agent
reviewed_by: ""
---

Cho các bước $X_k$ độc lập và có phân phối đều trên $[-\sqrt{3}, \sqrt{3}]$, với trung bình $0$ và phương sai $1$. Theo @prop:chf-table và @prop:chf-basic, một bước có hàm đặc trưng $\varphi(t) = \sin(\sqrt{3} t) / (\sqrt{3} t)$. Tổng chuẩn hóa $Z_n = (X_1 + \cdots + X_n)/\sqrt{n}$ có hàm đặc trưng $\varphi_n(t) = \varphi(t/\sqrt{n})^n$. Chương trình Go tính nó:

| $n$ | $\varphi_n(1)$ | $\varphi_n(2)$ | khoảng cách lớn nhất tới $e^{-t^2/2}$ trên $[0, 4]$ |
| --- | --- | --- | --- |
| $1$ | $0.56986$ | $-0.09149$ | $0.26053$ |
| $2$ | $0.58997$ | $0.06787$ | $0.06747$ |
| $5$ | $0.60026$ | $0.11193$ | $0.02340$ |
| $20$ | $0.60500$ | $0.12982$ | $0.00551$ |
| $100$ | $0.60623$ | $0.13425$ | $0.00109$ |
| giới hạn | $0.60653$ | $0.13534$ | |

Hàng giới hạn là $e^{-1/2}$ và $e^{-2}$, các giá trị của hàm đặc trưng chuẩn tắc. Khoảng cách giảm như $1/n$: nhân với $n$, nó bằng $0.110$ khi $n = 20$ và $0.109$ khi $n = 100$. Lý do nằm ở chuỗi Taylor của $\varphi$. Phân phối này đối xứng với $\mathbb{E} X^4 = 9/5$, nên $\varphi(s) = 1 - s^2/2 + 3s^4/40 + O(s^6)$ và $\log \varphi(s) = -s^2/2 - s^4/20 + O(s^6)$. Khi đó $n \log \varphi(t/\sqrt{n}) = -t^2/2 - t^4/(20n) + O(1/n^2)$, và khoảng cách gần bằng $e^{-t^2/2} t^4 / (20n)$. Giá trị này lớn nhất tại $t = 2$, nơi nó bằng $16 e^{-2} / (20n) = 0.108/n$. @fig:chf-clt vẽ các hàm $\varphi(t/\sqrt{n})^n$ với bốn giá trị của $n$, cùng với giới hạn của chúng.

::: figure fig:chf-clt {fig=p3-chf-clt width=0.8}
Các hàm đặc trưng $\varphi(t/\sqrt{n})^n$ của các tổng chuẩn hóa của $n$ bước có phân phối đều, với $n = 1$, $2$, $5$ và $20$, so với hàm đặc trưng chuẩn tắc $e^{-t^2/2}$ (nét đứt). Ngay khi $n = 5$, các đường cong đã gần nhau.
:::

## Chứng minh định lý giới hạn trung tâm

Tập P1 đã phát biểu định lý giới hạn trung tâm (@thm:clt) và phác thảo chứng minh của nó bằng hàm đặc trưng, ở đó được ký hiệu là $\psi$. Bây giờ mọi thành phần đều đã được chứng minh: khai triển bậc hai (@cor:chf-second-order), các tích (@lem:chf-power-gap), hàm đặc trưng chuẩn (@prop:chf-table) và định lý liên tục (@thm:chf-levy-continuity).

::: theorem thm:chf-clt (Định lý giới hạn trung tâm)
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối, với trung bình $m$ và phương sai $\sigma^2$, trong đó $0 < \sigma^2 < \infty$. Đặt $S_n = X_1 + \cdots + X_n$. Khi đó $(S_n - nm)/(\sigma \sqrt{n}) \Rightarrow Z$ với $Z$ chuẩn tắc, và các hàm phân phối hội tụ đều trên $\mathbb{R}$. Điều này chứng minh @thm:clt.
:::

::: proof
Đặt $Y_k = (X_k - m)/\sigma$. Các biến này độc lập cùng phân phối, $\mathbb{E} Y_k = 0$ và $\mathbb{E} Y_k^2 = 1$. Gọi $\varphi$ là hàm đặc trưng của chúng. Biến $Z_n = (S_n - nm)/(\sigma \sqrt{n}) = (Y_1 + \cdots + Y_n)/\sqrt{n}$ có hàm đặc trưng $\varphi(t/\sqrt{n})^n$, theo @prop:chf-sum và @prop:chf-basic.

Cố định $t$. Theo @cor:chf-second-order, $\varphi(t/\sqrt{n}) = 1 - t^2/(2n) + r_n$ với $n r_n \to 0$. Với $n \ge t^2/2$, số $1 - t^2/(2n)$ nằm trong $[0, 1]$, và $\lvert \varphi(t/\sqrt{n}) \rvert \le 1$. Theo @lem:chf-power-gap,
$$ \Big\lvert \varphi(t/\sqrt{n})^n - \Big(1 - \frac{t^2}{2n}\Big)^n \Big\rvert \le n \lvert r_n \rvert \to 0 . $$
Theo @lem:clt-exp-limit với $c_n = -t^2/2$, $(1 - t^2/(2n))^n \to e^{-t^2/2}$. Vậy $\varphi_{Z_n}(t) \to e^{-t^2/2}$ với mỗi $t$. Giới hạn này liên tục, và theo @prop:chf-table nó là hàm đặc trưng của $Z$. Theo @thm:chf-levy-continuity, $Z_n \Rightarrow Z$.

Hàm phân phối chuẩn $\Phi$ liên tục, nên theo @prop:wconv-cdf, $\mathbb{P}(Z_n \le x) \to \Phi(x)$ với mọi $x$. Theo định lý Pólya (@prop:clt-polya), sự hội tụ là đều.
:::

::: lean thm:chf-clt
:::

Chứng minh chỉ cần mômen bậc hai. Chứng minh bằng hàm sinh mômen trong P1 cần $M$ hữu hạn gần $0$, và điều đó không đúng, chẳng hạn, với phân phối có hàm mật độ $c/(1 + \lvert x \rvert^5)$, một phân phối có phương sai hữu hạn. Các bước không nhất thiết có cùng phân phối: chương sau chứng minh định lý Lindeberg bằng cùng các công cụ, dùng cận đầy đủ của @cor:chf-second-order.

## Giới hạn Poisson

Hàm đặc trưng cũng xử lý được các giới hạn không phải là phân phối chuẩn. P1 đã chứng minh định lý giới hạn Poisson (@thm:poisson-limit) bằng một phép tính trực tiếp với các khối lượng xác suất. Đây là một chứng minh ngắn bằng hàm đặc trưng.

::: proposition prop:chf-poisson-limit (Giới hạn Poisson)
Cho $X_n$ có phân phối nhị thức với các tham số $n$ và $p_n$, trong đó $n p_n \to \lambda > 0$. Khi đó $X_n \Rightarrow X$, trong đó $X$ có phân phối Poisson với trung bình $\lambda$.
:::

::: proof
Cố định $t$, và đặt $w_n = p_n (e^{it} - 1)$, nên $\lvert w_n \rvert \le 2 p_n$. Hàm đặc trưng của $X_n$ là $(1 + w_n)^n$, theo @prop:chf-table. Ở đây $1 + w_n = 1 - p_n + p_n e^{it}$ có môđun không quá $1$, và $e^{w_n}$ cũng vậy, vì $\lvert e^{w_n} \rvert = e^{p_n(\cos t - 1)}$. Theo @lem:chf-power-gap,
$$ \big\lvert (1 + w_n)^n - e^{n w_n} \big\rvert \le n \lvert e^{w_n} - 1 - w_n \rvert \le n \lvert w_n \rvert^2 \le 4 n p_n^2 \to 0 . $$
Bước ở giữa dùng $\lvert e^w - 1 - w \rvert \le \lvert w \rvert^2 \sum_{k \ge 2} 1/k! \le \lvert w \rvert^2$ khi $\lvert w \rvert \le 1$, điều này đúng với $n$ lớn vì $p_n \to 0$. Ngoài ra $e^{n w_n} = e^{n p_n (e^{it} - 1)} \to e^{\lambda(e^{it} - 1)}$. Vậy các hàm đặc trưng hội tụ tới hàm đặc trưng của phân phối Poisson, và @thm:chf-levy-continuity hoàn tất chứng minh.
:::

::: lean prop:chf-poisson-limit
:::

::: example ex:chf-poisson-numbers (Phân phối nhị thức so với phân phối Poisson)
Lấy $p_n = 2/n$, nên $\lambda = 2$. Chương trình Go tính khoảng cách lớn nhất giữa hai hàm đặc trưng trên $[-\pi, \pi]$, và tổng $\sum_k \lvert b_k - q_k \rvert$ của các khoảng cách giữa các khối lượng nhị thức $b_k$ và các khối lượng Poisson $q_k$:

| $n$ | khoảng cách lớn nhất giữa các hàm đặc trưng | $\sum_k \lvert b_k - q_k \rvert$ |
| --- | --- | --- |
| $10$ | $0.08352$ | $0.10440$ |
| $100$ | $0.00744$ | $0.00914$ |
| $1000$ | $0.00074$ | $0.00090$ |

Cả hai khoảng cách đều giảm như $1/n$. Cận $4 n p_n^2 = 16/n$ của chứng minh là đúng nhưng lớn hơn khoảng hai mươi lần. Cột thứ nhất không bao giờ lớn hơn cột thứ hai: $\lvert \sum_k (b_k - q_k) e^{itk} \rvert \le \sum_k \lvert b_k - q_k \rvert$. Một lưới trên $[-\pi, \pi]$ là đủ, vì cả hai hàm đặc trưng đều có chu kỳ $2\pi$.
:::

::: check chk:chf-clt
1. Trong chứng minh của @thm:chf-clt, giả thiết $\sigma^2 > 0$ được dùng ở đâu?
2. Cho các bước là các dấu $\pm 1$ cân đối. Viết $\varphi_n(t)$ cho $Z_n = S_n / \sqrt{n}$ và tìm giới hạn của nó một cách trực tiếp, dùng $\cos s = 1 - s^2/2 + O(s^4)$.
3. Dùng khai triển $\log \varphi_n(t) \approx -t^2/2 - t^4/(20n)$ của ví dụ mở đầu để dự đoán $e^{-1/2} - \varphi_{100}(1)$, và so sánh với bảng.
:::
