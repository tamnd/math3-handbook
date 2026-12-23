---
title: "Bộ lọc tốt nhất chống nhiễu"
source: content/C6-signal-processing/04-filters/07-fltr-wiener.md
source_hash: "87d2fd36"
translator: agent
reviewed_by: ""
---

Nhiễu của một cảm biến lấp đầy mọi tần số, và tín hiệu cũng vậy. Không bộ lọc nào tách được chúng hoàn toàn. Ta tìm bộ lọc có đầu ra gần tín hiệu nhất về trung bình.

## Các tín hiệu tuân theo một phân phối ngẫu nhiên

::: definition def:fltr-wide-sense (Dãy dừng theo nghĩa rộng)
Một họ $(x[n])_{n \in \mathbb{Z}}$ gồm các biến ngẫu nhiên thực hoặc phức với $\mathbb{E}\, \lvert x[n] \rvert^2 < \infty$ là một **dãy dừng theo nghĩa rộng** nếu trung bình $m = \mathbb{E}\, x[n]$ không phụ thuộc vào $n$, và
$$ c_x[k] = \mathbb{E}\big[ (x[n+k] - m)\, \overline{(x[n] - m)} \big] $$ {#eq:fltr-autocovariance}
không phụ thuộc vào $n$ với mọi $k \in \mathbb{Z}$. Tín hiệu $c_x$ là [tự hiệp phương sai]{.idx} của nó.
:::

::: lean def:fltr-wide-sense
:::

Từ đây trở đi, mọi trung bình bằng $0$. Khi đó $c_x[k] = \mathbb{E}\big[ x[n+k]\, \overline{x[n]} \big]$, và $c_x[0]$ là công suất trung bình. Theo bất đẳng thức Cauchy-Schwarz, $\lvert c_x[k] \rvert \le c_x[0]$, và $c_x[-k] = \overline{c_x[k]}$.

Nhiễu trắng với phương sai $\sigma^2$ có $c_w = \sigma^2 \delta$. Ví dụ thứ hai của ta là tín hiệu của bản ghi có nhiễu trong phần đầu sách. Cho $w$ là nhiễu trắng với phương sai $1$, và cho
$$ x[n] = 0.9\, x[n-1] + \sqrt{0.19}\, w[n] , \qquad \text{tức là} \quad x[n] = \sqrt{0.19} \sum_{j \ge 0} 0.9^j\, w[n-j] . $$ {#eq:fltr-signal}
Khi đó $c_x[k] = 0.19 \sum_{j \ge 0} 0.9^{j}\, 0.9^{j+k} = 0.9^k$ với $k \ge 0$, nên $c_x[k] = 0.9^{\lvert k \rvert}$.

::: definition def:fltr-power-spectrum (Mật độ phổ công suất)
Cho $x$ dừng theo nghĩa rộng với $c_x \in \ell^1$. **Mật độ phổ công suất** của nó là hàm liên tục
$$ S_x(\omega) = \hat c_x(\omega) = \sum_{k \in \mathbb{Z}} c_x[k]\, e^{-ik\omega} . $$ {#eq:fltr-density}
:::

::: lean def:fltr-power-spectrum
:::

Tên gọi này có ba lý do. Thứ nhất, $S_x \ge 0$: với trung bình $0$, ta có
$$ \frac1N\, \mathbb{E}\, \Big\lvert \sum_{n=0}^{N-1} x[n]\, e^{-in\omega} \Big\rvert^2 = \sum_{\lvert k \rvert < N} \Big( 1 - \frac{\lvert k \rvert}{N} \Big)\, c_x[k]\, e^{-ik\omega} \;\longrightarrow\; S_x(\omega) \qquad (N \to \infty), $$ {#eq:fltr-mean-periodogram}
vì $c_x$ khả tổng. Vế trái không âm. Tại các ngăn, nó là trung bình của chu kỳ đồ (@def:fftp-periodogram), nên một chu kỳ đồ là một ước lượng của $S_x$.

Thứ hai, công suất trung bình là trung bình của mật độ: $c_x[0] = \frac{1}{2\pi} \int_{-\pi}^{\pi} S_x(\omega)\, d\omega$. Thứ ba, một bộ lọc $h \in \ell^1$ nhân mật độ với bình phương độ lợi của nó. Đầu ra $y = h * x$ dừng theo nghĩa rộng với $c_y = h * \tilde h * c_x$, trong đó $\tilde h[n] = \overline{h[-n]}$, và do đó
$$ S_y = \lvert \hat h \rvert^2\, S_x . $$ {#eq:fltr-filtered-density}

Nhiễu trắng có mật độ hằng $\sigma^2$. Với $c_x[k] = 0.9^{\lvert k \rvert}$, hai chuỗi hình học cho
$$ S_x(\omega) = \frac{0.19}{1.81 - 1.8 \cos \omega} , $$ {#eq:fltr-signal-density}
giảm từ $19$ tại $\omega = 0$ đến $\frac{1}{19}$ tại $\omega = \pi$.

## Hệ phương trình chuẩn

Ta quan sát một dãy $y$, và ta muốn biết một số khác $d[n]$. Chẳng hạn, $y = x + w$ là một bản ghi có nhiễu và $d = x$ là tín hiệu, hoặc $d[n] = y[n+1]$ là giá trị tiếp theo. Ta cho phép một tập hữu hạn $F$ các hệ số và ước lượng $d[n]$ bằng $\sum_{k \in F} h[k]\, y[n-k]$.

::: theorem thm:fltr-wiener (Bộ lọc tốt nhất với các hệ số cho trước) {lean="none: the Wiener-Hopf equations need wide-sense stationary processes with their correlations and the orthogonality principle in L^2 of a probability space, which Mathlib does not combine"}
Cho $y$ dừng theo nghĩa rộng, cho $\mathbb{E}\, \lvert d[n] \rvert^2 = P < \infty$, và giả sử $g[k] = \mathbb{E}\big[ d[n]\, \overline{y[n-k]} \big]$ không phụ thuộc vào $n$. Mọi trung bình bằng $0$. Cho $F \subset \mathbb{Z}$ hữu hạn. Các hệ số $h[k]$, $k \in F$, làm cho sai số $\mathbb{E}\, \big\lvert d[n] - \sum_{k \in F} h[k]\, y[n-k] \big\rvert^2$ nhỏ nhất có thể khi và chỉ khi
$$ \sum_{j \in F} c_y[k - j]\, h[j] = g[k] \qquad \text{với mọi } k \in F . $$ {#eq:fltr-wiener}
Các hệ số như vậy tồn tại, và sai số nhỏ nhất là $P - \sum_{k \in F} h[k]\, \overline{g[k]}$. Các hệ số là duy nhất nếu ma trận $(c_y[k-j])_{k, j \in F}$ xác định dương.
:::

Bộ lọc tốt nhất này là **bộ lọc Wiener** cho các hệ số trong $F$.

::: proof
Cố định $n$. Các biến ngẫu nhiên có bình phương trung bình hữu hạn lập thành một không gian Hilbert với tích trong $\langle u, v \rangle = \mathbb{E}\, [\overline{u}\, v]$. Các tổ hợp của các $y[n-k]$, $k \in F$, là một không gian con hữu hạn chiều. Vậy trong đó có đúng một điểm $\hat d$ gần $d[n]$ nhất, và $\hat d$ là điểm mà $d[n] - \hat d$ trực giao với mọi $y[n-k]$:
$$ \mathbb{E}\Big[ \Big( d[n] - \sum_{j \in F} h[j]\, y[n-j] \Big)\, \overline{y[n-k]} \Big] = 0 \qquad (k \in F). $$
Ở đây $\mathbb{E}\big[ y[n-j]\, \overline{y[n-k]} \big] = c_y[k - j]$, và đây là @eq:fltr-wiener.

Sai số trực giao với $\hat d$. Vậy bình phương trung bình của nó là $\mathbb{E}\big[ (d[n] - \hat d)\, \overline{d[n]} \big] = P - \sum_k h[k]\, \overline{g[k]}$, vì $\mathbb{E}\big[ y[n-k]\, \overline{d[n]} \big] = \overline{g[k]}$. Một ma trận xác định dương khả nghịch, nên khi đó các hệ số là duy nhất.
:::

Nếu $F$ gồm các số liên tiếp, ma trận này là một ma trận Toeplitz (@def:fftp-toeplitz). Với $L$ hệ số, có những phương pháp dùng khoảng $L^2$ phép tính [@golubvanloan2013, Section 4.7].

Cho $y = x + w$, trong đó $w$ là nhiễu trắng với phương sai $\sigma^2$, không tương quan với $x$. Khi đó $c_y = c_x + \sigma^2 \delta$, và với $d = x$ ta có $g = c_x$. Ma trận xác định dương, vì $\mathbb{E}\, \lvert \sum_k a_k\, y[n-k] \rvert^2 \ge \sigma^2 \sum_k \lvert a_k \rvert^2$. Nếu $0 \in F$, phương trình ứng với $k = 0$ cho một công thức ngắn cho sai số. Vế trái là $\sum_j c_x[-j]\, h[j] + \sigma^2 h[0]$, và $c_x[-j] = \overline{g[j]}$. Vậy
$$ \mathbb{E}\, \lvert x[n] - \hat x[n] \rvert^2 = c_x[0] - \sum_j h[j]\, \overline{g[j]} = \sigma^2\, h[0] . $$ {#eq:fltr-error-tap}

::: example ex:fltr-three-tap-wiener (Ba hệ số cho bản ghi có nhiễu)
Cho $c_x[k] = 0.9^{\lvert k \rvert}$, $\sigma^2 = 1$ và $F = \{-1, 0, 1\}$. Các phương trình là
$$ \begin{pmatrix} 2 & 0.9 & 0.81 \\ 0.9 & 2 & 0.9 \\ 0.81 & 0.9 & 2 \end{pmatrix} \begin{pmatrix} h[-1] \\ h[0] \\ h[1] \end{pmatrix} = \begin{pmatrix} 0.9 \\ 1 \\ 0.9 \end{pmatrix} . $$
Do đối xứng, $h[-1] = h[1]$. Hai hàng đầu trở thành $2.81\, h[1] + 0.9\, h[0] = 0.9$ và $1.8\, h[1] + 2\, h[0] = 1$. Nghiệm là $(0.225, 0.2975, 0.225)$, và sai số là $0.2975$.

Bản thân bản ghi có sai số $1$. Trung bình của ba mẫu kề nhau có sai số $0.38$. Tổng các hệ số của bộ lọc Wiener là $0.7475$ chứ không phải $1$. Điều này kéo ước lượng về phía trung bình $0$.
:::

Thêm hệ số thì lợi ích ngày càng ít:

| Hệ số | $\{0\}$ | $-1$ đến $1$ | $-2$ đến $2$ | $-4$ đến $4$ | $-10$ đến $10$ | $0$ đến $2$ |
| --- | --- | --- | --- | --- | --- | --- |
| Sai số | $0.5$ | $0.2975$ | $0.24608$ | $0.22206$ | $0.21796$ | $0.32983$ |

Cột cuối là một bộ lọc nhân quả, kém hơn bộ lọc đối xứng với ba hệ số.

Phép dự báo dùng cùng định lý này. Với tín hiệu @eq:fltr-signal không có nhiễu, cho $d[n] = x[n+1]$ và $F = \{0, \dots, L-1\}$. Khi đó $g[k] = c_x[k+1] = 0.9\, c_x[k]$, nên $h = (0.9, 0, \dots, 0)$. Dự báo tuyến tính tốt nhất là $0.9$ lần giá trị cuối cùng, và sai số là $1 - 0.81 = 0.19$.

## Cho phép mọi hệ số

Với mọi $k \in \mathbb{Z}$, các phương trình @eq:fltr-wiener trở thành một tích chập, $c_y * h = c_x$. Đối với các biến đổi, đây là một tích, và ta giải được nó tại từng tần số.

::: proposition prop:fltr-wiener-infinite (Bộ lọc Wiener với mọi hệ số) {lean="none: the Wiener filter with all taps needs the power spectra of two stationary processes and the Fourier series of their correlations, which Mathlib does not have"}
Cho $x$ và $w$ dừng theo nghĩa rộng với trung bình $0$, $c_x, c_w \in \ell^1$, và $\mathbb{E}\big[ x[n]\, \overline{w[k]} \big] = 0$ với mọi $n, k$. Cho $S_x + S_w > 0$ tại mọi tần số, và cho $y = x + w$. Có đúng một $h \in \ell^1$ với sai số $\mathbb{E}\, \lvert x[n] - (h * y)[n] \rvert^2$ nhỏ nhất. Đáp ứng và sai số của nó là
$$ \hat h = \frac{S_x}{S_x + S_w} , \qquad \frac{1}{2\pi} \int_{-\pi}^{\pi} \frac{S_x\, S_w}{S_x + S_w}\, d\omega . $$ {#eq:fltr-wiener-response}
:::

Chứng minh là @exr:fltr-wiener-infinite. Dãy sai số là $(\delta - h) * x - h * w$. Theo @eq:fltr-filtered-density, mật độ của nó là
$$ \lvert 1 - \hat h \rvert^2 S_x + \lvert \hat h \rvert^2 S_w = (S_x + S_w)\, \Big\lvert \hat h - \frac{S_x}{S_x + S_w} \Big\rvert^2 + \frac{S_x\, S_w}{S_x + S_w} . $$ {#eq:fltr-complete-square}
Chỉ số hạng đầu phụ thuộc vào $h$. Theo bổ đề Wiener (@thm:gelf-wiener), thương này là biến đổi của một dãy trong $\ell^1$, nên ta có thể làm cho số hạng này bằng $0$.

Nơi tín hiệu mạnh hơn nhiễu nhiều, $\hat h$ gần $1$. Nơi nhiễu mạnh hơn nhiều, nó gần $0$.

::: example ex:fltr-wiener-all (Mọi hệ số cho bản ghi có nhiễu)
Với @eq:fltr-signal-density và $S_w = 1$ ta được
$$ \hat h(\omega) = \frac{0.19}{2 - 1.8 \cos \omega} , \qquad h[k] = 0.217945 \cdot \rho^{\lvert k \rvert} , \quad \rho = \frac{2 - \sqrt{0.76}}{1.8} = 0.626789 . $$
Độ lợi giảm từ $0.95$ tại $\omega = 0$ đến $0.05$ tại $\omega = \pi$. Vì $S_w = 1$, sai số là trung bình của $\hat h$. Đó là $h[0] = \frac{0.19}{\sqrt{0.76}} = 0.217945$, như trong @eq:fltr-error-tap. Vậy 21 hệ số hầu như không mất gì, và không bộ lọc nào với các hệ số trong $\ell^1$ có sai số nhỏ hơn. @fig:fltr-wiener cho thấy bản ghi, đầu ra và các phổ.
:::

::: figure fig:fltr-wiener {fig=c6-fltr-wiener width=1}
(a) 150 mẫu của bản ghi có nhiễu và tín hiệu (đường mảnh sẫm màu). (b) Đầu ra của bộ lọc với 21 hệ số và tín hiệu. (c) Các mật độ của tín hiệu và của nhiễu, và đáp ứng của bộ lọc với mọi hệ số, trên thang lôgarit.
:::

Với một bộ lọc nhân quả dùng mọi mẫu trong quá khứ, các tần số không còn tách rời nhau. Wiener đã giải bài toán này bằng cách phân tích phổ thành thừa số. Chương 5 phân tích thành thừa số một phổ có hữu hạn hiệp phương sai.

::: check chk:fltr-wiener
1. Dãy $x[n] = \cos(\omega_0 n + \varphi)$ có pha ngẫu nhiên $\varphi$, phân phối đều trên $[0, 2\pi]$. Tìm trung bình và tự hiệp phương sai của nó. Nó có mật độ phổ công suất theo nghĩa của @def:fltr-power-spectrum không?
2. Nhiễu trắng với phương sai $1$ đi qua bộ lọc $(\frac12, \frac12)$. Tìm mật độ của đầu ra tại $0$ và tại $\pi$.
3. $\hat h$ trong @eq:fltr-wiener-response là gì nếu $x$ và $w$ có các phổ tỉ lệ với nhau, $S_w = 3 S_x$?
:::
