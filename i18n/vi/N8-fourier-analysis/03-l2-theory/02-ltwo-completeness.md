---
title: "Một chứng minh thứ hai cho tính đầy đủ"
source: content/N8-fourier-analysis/03-l2-theory/02-ltwo-completeness.md
source_hash: "854be698"
translator: agent
reviewed_by: ""
---

Gọi $\mathcal{T}_N$ là không gian các đa thức lượng giác bậc không quá $N$, sinh bởi các vectơ trực chuẩn $e_{-N}, \dots, e_N$. Với $f \in L^2(\mathbb{T})$, tổng riêng $S_N f = \sum_{|n| \le N} \langle e_n, f \rangle e_n$ là hình chiếu trực giao của $f$ lên $\mathcal{T}_N$. Vậy $f - S_N f$ trực giao với $\mathcal{T}_N$, và với mọi $P \in \mathcal{T}_N$, định lý Pythagoras cho
$$ \lVert f - P \rVert_2^2 = \lVert f - S_N f \rVert_2^2 + \lVert S_N f - P \rVert_2^2 , \qquad \lVert f \rVert_2^2 = \sum_{|n| \le N} |\hat f(n)|^2 + \lVert f - S_N f \rVert_2^2 . $$ {#eq:ltwo-projection}
Đẳng thức thứ nhất nói rằng $S_N f$ là xấp xỉ tốt nhất của $f$ trong $\mathcal{T}_N$. Đẳng thức thứ hai cho bất đẳng thức Bessel $\sum_n |\hat f(n)|^2 \le \lVert f \rVert_2^2$ (@prop:hilb-bessel, và @prop:cip-bessel trong A2). Dấu bằng xảy ra đúng khi $\lVert f - S_N f \rVert_2 \to 0$.

N7 đã có giới hạn này từ tính trù mật của các đa thức lượng giác, vốn đến từ định lý Stone-Weierstrass. Chương 2 cho trực tiếp một đa thức lượng giác gần $f$: trung bình Fejér $\sigma_N f$ của @def:fejr-cesaro-mean nằm trong $\mathcal{T}_N$, theo @eq:fejr-fejer-mean.

::: theorem thm:ltwo-parseval-fejer (Đẳng thức Parseval từ các trung bình Fejér)
Cho $f \in L^2(\mathbb{T})$.

1. $\lVert f - S_N f \rVert_2 \le \lVert f - \sigma_N f \rVert_2$, và cả hai dần tới $0$.
2. $\lVert f \rVert_2^2 = \sum_{n \in \mathbb{Z}} |\hat f(n)|^2$.
3. Nếu $\hat f(n) = 0$ với mọi $n$, thì $f = 0$ hầu khắp nơi. Vậy hệ $(e_n)_{n \in \mathbb{Z}}$ đầy đủ trong $L^2(\mathbb{T})$.
:::

::: proof
Phần 1: bất đẳng thức là đẳng thức thứ nhất của @eq:ltwo-projection với $P = \sigma_N f$. Phần 2 của định lý Fejér (@thm:fejr-fejer), với $p = 2$, cho $\lVert f - \sigma_N f \rVert_2 \to 0$. Phần 2 suy ra từ phần 1 và đẳng thức thứ hai của @eq:ltwo-projection. Phần 3 suy ra từ phần 2.
:::

::: lean thm:ltwo-parseval-fejer
:::

Chứng minh chỉ cần các nhân Fejér là nhân tốt (@def:fejr-good-kernel), điều mà @prop:fejr-fejer-formula chứng tỏ. Mục 8.7 của A2 đã vẽ các tổng của $|c_k|^2$ cho sóng răng cưa, luôn nằm dưới $\frac{\pi^2}{12}$ (@fig:cip-bessel-bars), và để lại cho giải tích việc chứng minh rằng chúng đạt tới giá trị đó. Phần 2 chính là chứng minh ấy.

@fig:ltwo-fejer so sánh hai sai số với sóng vuông $f$. Bình phương sai số của $S_N f$ là năng lượng của các hệ số với $|n| > N$. Các hệ số của $f - \sigma_N f$ là $\frac{|n|}{N + 1} \hat f(n)$ với $|n| \le N$ và $\hat f(n)$ với $|n| > N$, nên sai số của nó lớn hơn.

::: figure fig:ltwo-fejer {fig=n8-ltwo-fejer width=0.95}
(a) Các sai số $\lVert f - S_N f \rVert_2$ (chấm) và $\lVert f - \sigma_N f \rVert_2$ (vòng tròn) với sóng vuông $f$ và $N = 1, \dots, 40$. Tại $N = 1$ chúng bằng $0.4352$ và $0.6262$. (b) Cũng các sai số đó nhân với $\sqrt N$, tới $N = 400$, dần tới $\frac{2}{\pi} \approx 0.6366$ và $\frac{2\sqrt2}{\pi} \approx 0.9003$.
:::

Vậy với sóng vuông, cả hai sai số đều giảm như $N^{-1/2}$, và trung bình Fejér mất một thừa số gần $\sqrt2$. Đổi lại, nó hội tụ đều với $f$ liên tục, điều mà $S_N f$ không làm được (@thm:fejr-divergent).

Tích trong cũng có một chuỗi. Đẳng thức Parseval cho $f$ là trường hợp $g = f$.

::: proposition prop:ltwo-polarized (Đẳng thức Parseval cho tích trong)
Cho $f, g \in L^2(\mathbb{T})$. Khi đó $\sum_n |\hat f(n)| \, |\hat g(n)| \le \lVert f \rVert_2 \lVert g \rVert_2$, và
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} \overline{f(\theta)} \, g(\theta) \, d\theta = \sum_{n \in \mathbb{Z}} \overline{\hat f(n)} \, \hat g(n) . $$ {#eq:ltwo-polarized}
:::

::: proof
Cận trên là bất đẳng thức Cauchy-Schwarz cho dãy, cùng với bất đẳng thức Bessel. Theo tính trực chuẩn, $\langle S_N f, S_N g \rangle = \sum_{|n| \le N} \overline{\hat f(n)} \hat g(n)$. Theo phần 1 của @thm:ltwo-parseval-fejer, $S_N f \to f$ và $S_N g \to g$ trong $L^2(\mathbb{T})$. Tích trong liên tục, theo bất đẳng thức Cauchy-Schwarz, nên vế trái dần tới $\langle f, g \rangle$.
:::

::: lean prop:ltwo-polarized
:::

@exr:ltwo-polarized suy ra @eq:ltwo-polarized từ @eq:ltwo-parseval bằng phân cực hóa, như phần 4 của @thm:hilb-parseval làm.

::: check chk:ltwo-completeness
1. Vì sao $\lVert f - S_N f \rVert_2$ là một hàm giảm theo $N$?
2. Dùng @eq:ltwo-polarized để tính $\frac{1}{2\pi} \int_{-\pi}^{\pi} |\theta| \operatorname{sign} \theta \, d\theta$ từ các hệ số. Vì sao đáp số là hiển nhiên mà không cần đến chúng?
3. Chứng minh của @thm:ltwo-parseval-fejer dùng tính chất nào của nhân Fejér mà nhân Dirichlet không có?
:::
