---
title: Định lý liên tục Lévy
source: content/P3-probability-theory/06-characteristic-functions/05-chf-levy.md
source_hash: "028aae1c"
translator: agent
reviewed_by: ""
---

Cho $X_n$ có phân phối chuẩn $N(0, n)$. Theo @prop:chf-basic, hàm đặc trưng của nó là $\varphi_n(t) = e^{-nt^2/2}$. Chương trình Go liệt kê một số giá trị:

| $n$ | $\varphi_n(0.1)$ | $\varphi_n(0.3)$ | $\varphi_n(1)$ |
| --- | --- | --- | --- |
| $1$ | $0.9950$ | $0.9560$ | $0.6065$ |
| $10$ | $0.9512$ | $0.6376$ | $0.0067$ |
| $100$ | $0.6065$ | $0.0111$ | $0.0000$ |

Với mỗi $t \ne 0$ cố định, $\varphi_n(t) \to 0$, trong khi $\varphi_n(0) = 1$ với mọi $n$. Vậy các hàm đặc trưng hội tụ tại mọi điểm, nhưng giới hạn $g$, với $g(0) = 1$ và $g(t) = 0$ khi $t \ne 0$, không liên tục tại $0$. Theo phần 3 của @prop:chf-basic, $g$ không phải là một hàm đặc trưng. Thật ra các phân phối $N(0, n)$ không có dãy con nào hội tụ yếu (@prop:wconv-escape): một nửa khối lượng thoát ra $+\infty$ và một nửa thoát ra $-\infty$. @fig:chf-not-continuous vẽ các hàm $\varphi_n$ và các hàm mật độ của các phân phối đó với ba giá trị của $n$.

::: figure fig:chf-not-continuous {fig=p3-chf-not-continuous width=1.0 panels=2}
(a) Các hàm đặc trưng $e^{-nt^2/2}$ của $N(0, n)$ với $n = 1$, $10$ và $100$. Chúng dần tới $1$ tại $t = 0$ (dấu chấm) và tới $0$ ở mọi chỗ khác (nét đứt). (b) Các hàm mật độ của cùng các phân phối đó, chúng dẹt dần khi khối lượng thoát ra.
:::

Mục này chỉ ra rằng sự thoát khối lượng là điều duy nhất có thể đi sai. Khối lượng thoát ra xa làm $e^{itX_n}$ quay nhanh, nên $\varphi_n$ giảm nhanh gần $0$. Nếu giới hạn liên tục tại $0$ thì không có khối lượng nào thoát ra.

## Đuôi suy ra từ hàm đặc trưng

::: proposition prop:chf-tail-bound (Cận cho đuôi)
Cho $X$ có hàm đặc trưng $\varphi$, và cho $u > 0$. Khi đó $\frac{1}{u} \int_{-u}^{u} \big(1 - \varphi(t)\big) \, dt$ là số thực, và
$$ \mathbb{P}\big(\lvert X \rvert > 2/u\big) \le \frac{1}{u} \int_{-u}^{u} \big(1 - \varphi(t)\big) \, dt = 2 \, \mathbb{E}\Big[ 1 - \frac{\sin uX}{uX} \Big] , $$
trong đó $\frac{\sin uX}{uX}$ bằng $1$ khi $X = 0$.
:::

::: proof
Với $x \ne 0$ thực, theo @lem:chf-complex-exp,
$$ \frac{1}{u} \int_{-u}^{u} \big(1 - e^{itx}\big) \, dt = 2 - \frac{e^{iux} - e^{-iux}}{iux} = 2 - \frac{2 \sin ux}{ux} , $$
và với $x = 0$ cả hai vế đều bằng $0$. Hàm dưới dấu tích phân $1 - e^{itx}$ bị chặn bởi $2$ trên $[-u, u] \times \mathbb{R}$, nên định lý Fubini (@thm:fub-fubini) cho đẳng thức. Vì $\lvert \sin y \rvert \le \lvert y \rvert$, hàm $1 - \frac{\sin y}{y}$ không nhỏ hơn $0$. Với $\lvert y \rvert > 2$, nó không nhỏ hơn $1 - \frac{1}{\lvert y \rvert} > \frac12$. Vậy
$$ 2 \, \mathbb{E}\Big[ 1 - \frac{\sin uX}{uX} \Big] \ge 2 \cdot \tfrac12 \, \mathbb{P}(\lvert uX \rvert > 2) = \mathbb{P}(\lvert X \rvert > 2/u) . $$
:::

::: lean prop:chf-tail-bound
:::

Cận này thô, nhưng nó chỉ cần các giá trị của $\varphi$ trên $[-u, u]$. Với phân phối Cauchy chuẩn tắc, $\frac{1}{u} \int_{-u}^{u} (1 - e^{-\lvert t \rvert}) \, dt = 2 - 2(1 - e^{-u})/u$, và đuôi chính xác là $\mathbb{P}(\lvert X \rvert > 2/u) = 1 - \frac{2}{\pi} \arctan(2/u)$. Chương trình Go kiểm tra cận này bằng công thức Simpson:

| $u$ | $0.1$ | $0.5$ | $1$ | $2$ |
| --- | --- | --- | --- | --- |
| đuôi Cauchy | $0.0318$ | $0.1560$ | $0.2952$ | $0.5000$ |
| cận Cauchy | $0.0967$ | $0.4261$ | $0.7358$ | $1.1353$ |
| đuôi chuẩn | $0.0000$ | $0.0001$ | $0.0455$ | $0.3173$ |
| cận chuẩn | $0.0033$ | $0.0803$ | $0.2888$ | $0.8037$ |

Với $u$ nhỏ, cận này khoảng ba lần đuôi Cauchy. Các đuôi của phân phối chuẩn giảm nhanh hơn nhiều so với cận cho thấy, nhưng cận vẫn dần tới $0$ khi $u \to 0$, và đó là tất cả những gì chứng minh tiếp theo cần. @fig:chf-tail-bound cho thấy phần diện tích tạo ra cận này, và so sánh đuôi Cauchy với cận của nó.

::: figure fig:chf-tail-bound {fig=p3-chf-tail-bound width=1.0 panels=2}
(a) Hàm $1 - e^{-\lvert t \rvert}$ của phân phối Cauchy chuẩn tắc, với phần diện tích trên $[-1, 1]$ được tô đậm. Chia cho $u = 1$, diện tích bằng $2/e = 0.7358$. (b) Đuôi Cauchy $\mathbb{P}(\lvert X \rvert > 2/u)$ (nét liền) và cận của nó (nét đứt), với $0 < u \le 2$.
:::

## Định lý liên tục

::: theorem thm:chf-levy-continuity (Định lý liên tục Lévy)
Cho $\mu_n$ là các phân phối trên $\mathbb{R}$ với các hàm đặc trưng $\varphi_n$.

1. Nếu $\mu_n \Rightarrow \mu$, thì $\varphi_n(t) \to \varphi_\mu(t)$ với mọi $t$ thực.
2. Nếu $\varphi_n(t)$ hội tụ tới một giới hạn $g(t)$ với mọi $t$ thực, và $g$ liên tục tại $0$, thì $g$ là hàm đặc trưng của một phân phối $\mu$, và $\mu_n \Rightarrow \mu$.
:::

::: lean thm:chf-levy-continuity
:::

Ta gọi kết quả này là **định lý liên tục Lévy**. Nó biến hội tụ yếu, một phát biểu về mọi hàm liên tục bị chặn, thành sự hội tụ của một hàm duy nhất theo $t$.

::: proof
1. Với $t$ cố định, các hàm $x \mapsto \cos tx$ và $x \mapsto \sin tx$ bị chặn và liên tục. Theo @def:wconv-weak, các tích phân của chúng hội tụ, nên $\varphi_n(t) \to \varphi_\mu(t)$.

2. Bước 1: tính chặt. Vì $\varphi_n(0) = 1$, ta có $g(0) = 1$. Cho $\varepsilon > 0$. Vì $g$ liên tục tại $0$, có $u > 0$ sao cho $\lvert 1 - g(t) \rvert \le \varepsilon/4$ khi $\lvert t \rvert \le u$. Khi đó $\frac{1}{u} \big\lvert \int_{-u}^{u} (1 - g) \big\rvert \le \frac{\varepsilon}{2}$. Trên $[-u, u]$, $\lvert 1 - \varphi_n \rvert \le 2$ và $1 - \varphi_n \to 1 - g$ tại mỗi điểm. Theo định lý hội tụ bị chặn (@cor:mct-bounded), $\frac{1}{u} \int_{-u}^{u} (1 - \varphi_n) \to \frac{1}{u} \int_{-u}^{u} (1 - g)$. Vậy có $N$ sao cho, với $n \ge N$, theo @prop:chf-tail-bound,
$$ \mu_n\big(\{ x : \lvert x \rvert > 2/u \}\big) \le \frac{1}{u} \int_{-u}^{u} (1 - \varphi_n) \le \varepsilon . $$
Mỗi phân phối trong hữu hạn phân phối $\mu_1, \ldots, \mu_{N-1}$ đều có $\mu_n(\{ \lvert x \rvert > a \}) \to 0$ khi $a \to \infty$. Chọn $a \ge 2/u$ đủ lớn để $\mu_n(\{ \lvert x \rvert > a \}) \le \varepsilon$ cũng đúng với các $n$ này. Khi đó $\mu_n([-a, a]) \ge 1 - \varepsilon$ với mọi $n$. Vì $\varepsilon$ tùy ý, dãy này chặt (@def:wconv-tight).

Bước 2: giới hạn. Theo @prop:wconv-tight-real, một dãy con $\mu_{n_k}$ hội tụ yếu tới một phân phối $\mu$. Theo phần 1, $\varphi_{n_k}(t) \to \varphi_\mu(t)$, nên $\varphi_\mu = g$. Nếu một dãy con khác hội tụ yếu tới một phân phối $\nu$, thì cũng như vậy $\varphi_\nu = g$. Theo @thm:chf-uniqueness, $\nu = \mu$. Vậy mọi dãy con hội tụ yếu đều có giới hạn $\mu$, và nửa sau của @prop:wconv-tight-real cho $\mu_n \Rightarrow \mu$.
:::

::: pitfall pit:chf-limit-not-cf (Giới hạn của các hàm đặc trưng không nhất thiết là một hàm đặc trưng)
Không thể bỏ điều kiện về $g$ tại $0$. Trong ví dụ mở đầu, $\varphi_n \to g$ tại mọi điểm, nhưng $g$ không liên tục tại $0$ và không phải là một hàm đặc trưng, và $\mu_n$ không hội tụ yếu. Chỉ cần liên tục tại một điểm duy nhất $0$: khi điều này đúng, chứng minh chỉ ra rằng $g$ là một hàm đặc trưng, và do đó liên tục tại mọi điểm.
:::

## Một ứng dụng đầu tiên: luật yếu số lớn

Các chứng minh trong chương này so sánh các tích của những số phức có môđun không quá $1$. Một bất đẳng thức làm được việc đó.

::: lemma lem:chf-power-gap (Tích của các số trong đĩa đơn vị)
Cho $a_1, \ldots, a_n$ và $b_1, \ldots, b_n$ là các số phức có môđun không quá $1$. Khi đó
$$ \Big\lvert \prod_{k=1}^{n} a_k - \prod_{k=1}^{n} b_k \Big\rvert \le \sum_{k=1}^{n} \lvert a_k - b_k \rvert . $$
Đặc biệt $\lvert a^n - b^n \rvert \le n \lvert a - b \rvert$ khi $\lvert a \rvert, \lvert b \rvert \le 1$.
:::

::: proof
Với $n = 1$ không có gì phải chứng minh. Đặt $A = \prod_{k < n} a_k$ và $B = \prod_{k < n} b_k$, chúng có môđun không quá $1$. Khi đó
$$ A a_n - B b_n = a_n (A - B) + B (a_n - b_n) , $$
nên $\lvert A a_n - B b_n \rvert \le \lvert A - B \rvert + \lvert a_n - b_n \rvert$. Dùng quy nạp theo $n$.
:::

::: lean lem:chf-power-gap
:::

::: example ex:chf-wlln (Luật yếu suy ra từ hàm đặc trưng)
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối, với $\mathbb{E} \lvert X_1 \rvert < \infty$ và $\mathbb{E} X_1 = m$. Đặt $\bar X_n = (X_1 + \cdots + X_n)/n$. Theo @prop:chf-basic và @prop:chf-sum, $\bar X_n$ có hàm đặc trưng $\varphi(t/n)^n$. Cố định $t$. Theo @thm:chf-moments với $n = 1$, $\varphi(s) = 1 + ims + o(s)$, và theo @prop:chf-taylor-bound, $e^{ims} = 1 + ims + O(s^2)$. Vậy $\lvert \varphi(t/n) - e^{imt/n} \rvert = o(1/n)$, và @lem:chf-power-gap cho
$$ \big\lvert \varphi(t/n)^n - e^{imt} \big\rvert \le n \, \big\lvert \varphi(t/n) - e^{imt/n} \big\rvert \to 0 . $$
Giới hạn $e^{imt}$ là hàm đặc trưng của khối lượng điểm tại $m$, và nó liên tục. Theo @thm:chf-levy-continuity, $\bar X_n \Rightarrow m$. Kết quả này yếu hơn luật mạnh (@prop:slaw-iid-truncation), nhưng chứng minh không cần phép cắt cụt. Với phân phối Cauchy trong ví dụ mở đầu của chương, $\varphi(t/n)^n = e^{-\lvert t \rvert}$ với mọi $n$, và các trung bình không ổn định.
:::

::: check chk:chf-levy
1. Cho $X_n$ có phân phối đều trên $[-n, n]$. Tìm $\lim \varphi_n(t)$ với mỗi $t$. $X_n$ có hội tụ theo phân phối không?
2. Cho $X_n$ là khối lượng điểm tại $1/n$. Chứng minh rằng $\varphi_n(t) \to 1$ với mỗi $t$, và gọi tên phân phối giới hạn.
3. Trong chứng minh của @thm:chf-levy-continuity, vì sao $\mu_n(\{ \lvert x \rvert > a \}) \to 0$ khi $a \to \infty$ đối với một phân phối đơn lẻ?
:::
