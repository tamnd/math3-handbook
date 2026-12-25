---
title: "Tìm một hình dạng đã biết trong nhiễu"
source: content/C6-signal-processing/01-lti-systems/07-ltis-matched.md
source_hash: "ef2063e0"
translator: agent
reviewed_by: ""
---

Một máy radar phát một tín hiệu ngắn rồi chờ sóng dội của nó, vốn yếu và bị nhiễu che lấp. Máy thu biết hình dạng của tín hiệu, nhưng không biết thời điểm nó trở về. Bộ lọc nào làm cho sóng dội nổi rõ nhất?

## Tương quan của các tín hiệu

::: definition def:ltis-correlation (Tương quan)
Cho $x, y \in \ell^2$. **Tương quan chéo** của $x$ và $y$ là tín hiệu
$$ r_{xy}[k] = \sum_{n \in \mathbb{Z}} x[n+k]\, \overline{y[n]} . $$ {#eq:ltis-correlation}
**Tự tương quan** của $x$ là $r_x = r_{xx}$.
:::

::: lean def:ltis-correlation
:::

Tổng hội tụ tuyệt đối theo bất đẳng thức Cauchy-Schwarz, và $\lvert r_{xy}[k] \rvert \le \lVert x \rVert_2 \lVert y \rVert_2$. Viết theo tích trong, $r_{xy}[k] = \langle S^k y, x \rangle$: dời $y$ đi $k$ bước rồi so sánh nó với $x$.

Một tương quan là một tích chập với một tín hiệu đảo ngược: với $\tilde y[n] = \overline{y[-n]}$ ta có $r_{xy} = x * \tilde y$. Biến đổi của $\tilde y$ là $\overline{\hat y}$.

::: proposition prop:ltis-autocorrelation (Tự tương quan) {lean="none: thư viện này chỉ có phần (a), chưa có biến đổi của hàm tự tương quan và cận của nó"}
Cho $x \in \ell^2$.

(a) $r_x[0] = \lVert x \rVert_2^2$ và $r_x[-k] = \overline{r_x[k]}$.

(b) Với mọi $k$, $r_x[k] = \frac{1}{2\pi} \int_{-\pi}^{\pi} \lvert \hat x(\omega) \rvert^2\, e^{ik\omega}\, d\omega$. Nếu $x \in \ell^1$ thì $r_x \in \ell^1$ và biến đổi của nó là $\lvert \hat x \rvert^2$.

(c) $\lvert r_x[k] \rvert \le r_x[0]$. Nếu $x \ne 0$ thì bất đẳng thức là ngặt với mọi $k \ne 0$.
:::

@exr:ltis-autocorrelation yêu cầu chứng minh. Mệnh đề tương ứng trên đường thẳng là @prop:plch-autocorrelation. Theo (c), một tín hiệu khớp với chính nó nhất khi dời đi $0$ bước. Khớp hơn bao nhiêu thì tùy vào tín hiệu.

## Nhiễu trắng

::: definition def:ltis-white-noise (Nhiễu trắng)
**Nhiễu trắng** với phương sai $\sigma^2 > 0$ là một họ biến ngẫu nhiên $(w[n])_{n \in \mathbb{Z}}$, thực hoặc phức, với $\mathbb{E}\, \lvert w[n] \rvert^2 = \sigma^2$, $\mathbb{E}\, w[n] = 0$, và
$$ \mathbb{E}\big[ w[n]\, \overline{w[k]} \big] = 0 \quad \text{với } n \ne k . $$ {#eq:ltis-white}
:::

::: lean def:ltis-white-noise
:::

Với các biến thực, @eq:ltis-white nói rằng $w[n]$ và $w[k]$ [[uncorrelated|không tương quan]] (@def:covariance). Các biến độc lập có trung bình $0$ và cùng phương sai là một ví dụ.

Với $h$ hữu hạn, đầu ra tại thời điểm $n$ là tổng $\sum_k h[k]\, w[n-k]$. Khi ta khai triển bình phương, chỉ các số hạng có hai thời điểm bằng nhau mới có trung bình khác $0$, như trong @thm:variance-of-sum. Vậy
$$ \mathbb{E}\, \lvert (h * w)[n] \rvert^2 = \sigma^2 \sum_k \lvert h[k] \rvert^2 = \sigma^2\, \lVert h \rVert_2^2 . $$ {#eq:ltis-noise-gain}
Với $h \in \ell^2$, các tổng riêng lấy theo $\lvert k \rvert \le K$ là một dãy Cauchy theo trung bình bình phương, cũng nhờ công thức này. Vậy tổng hội tụ theo trung bình bình phương (@thm:lsp-riesz-fischer), và @eq:ltis-noise-gain đúng. Từ đây trở đi $h * w$ có nghĩa như vậy. Trung bình cộng của ba số kề nhau nhân phương sai với $\frac13$, các trọng số $\frac14, \frac12, \frac14$ nhân nó với $\frac38$, và bộ lọc đệ quy nhân nó với $\frac{1}{19}$.

## Bộ lọc tốt nhất

Cho bản ghi là $s + w$, một tín hiệu đã biết cộng nhiễu trắng. Trong đầu ra $h * s + h * w$ ta muốn phần tín hiệu tại thời điểm $0$ lớn so với nhiễu.

::: theorem thm:ltis-matched-filter (Bộ lọc phối hợp) {lean="none: Mathlib has no white noise as a family of random variables with the expectation of a convolution, so the bound and its case of equality have no statement there"}
Cho $s \in \ell^2$ với $s \ne 0$, và cho $w$ là nhiễu trắng với phương sai $\sigma^2$. Với mọi $h \in \ell^2$ mà $h \ne 0$,
$$ \frac{\lvert (h * s)[0] \rvert^2}{\mathbb{E}\, \lvert (h * w)[0] \rvert^2} \le \frac{\lVert s \rVert_2^2}{\sigma^2} . $$ {#eq:ltis-matched-bound}
Đẳng thức xảy ra khi và chỉ khi $h[n] = c\, \overline{s[-n]}$ với mọi $n$, với một hằng số $c \ne 0$.
:::

::: proof
Với $\tilde s[n] = \overline{s[-n]}$ ta có $(h * s)[0] = \sum_k h[k]\, s[-k] = \sum_k \overline{\tilde s[k]}\, h[k] = \langle \tilde s, h \rangle$. Theo bất đẳng thức Cauchy-Schwarz, $\lvert (h * s)[0] \rvert^2 \le \lVert \tilde s \rVert_2^2\, \lVert h \rVert_2^2 = \lVert s \rVert_2^2\, \lVert h \rVert_2^2$. Theo @eq:ltis-noise-gain, mẫu số là $\sigma^2 \lVert h \rVert_2^2 > 0$. Chia hai vế ta được @eq:ltis-matched-bound. Bất đẳng thức Cauchy-Schwarz trở thành đẳng thức đúng khi $h$ là một bội của $\tilde s$, và bội này khác $0$ vì $h \ne 0$.
:::

Bộ lọc với $h = \tilde s$, hoặc một bội của nó, là **bộ lọc phối hợp** của $s$. Đầu ra của nó với một bản ghi $y$ là tương quan $r_{ys} = y * \tilde s$.

Nếu tín hiệu đến muộn $k_0$ bước thì thời điểm nên nhìn là $k_0$. Với một tín hiệu có các mẫu $s[0], \dots, s[M]$, bộ lọc phối hợp cần đến tương lai. Bộ lọc $h[n] = \overline{s[M-n]}$ là nhân quả và cho cùng đầu ra, muộn hơn $M$ bước.

::: algorithm alg:ltis-matched (Tìm một hình dạng đã biết bằng tương quan)
Đầu vào: một bản ghi thực $y[0], \dots, y[K-1]$ có chứa $A\,s$ tại một vị trí chưa biết, với $A > 0$ và một hình dạng thực $s[0], \dots, s[M]$ khác $0$, $M < K$.
1. với $k = 0, 1, \dots, K - 1 - M$: đặt $c[k] = \sum_{n=0}^{M} y[k+n]\, s[n]$
2. cho $k_0$ là số $k$ đầu tiên mà tại đó $c[k]$ lớn nhất
3. trả về vị trí $k_0$ và độ lớn $c[k_0] / \sum_n s[n]^2$
:::

Tại vị trí đúng, trung bình của $c[k] / \sum_n s[n]^2$ là $A$. Hàm `Find` trong `examples/C6/lti/` làm theo thuật toán này.

## Mã Barker

Một máy phát có công suất đỉnh bị giới hạn, nên năng lượng phải đến từ một tín hiệu dài. Nhưng một xung dài có chiều cao không đổi có tự tương quan rộng: với mười ba mẫu có giá trị $1$, $r[k] = 13 - \lvert k \rvert$. Khi đó các vị trí kề bên vị trí đúng khớp gần tốt bằng chính vị trí đúng. [Mã Barker]{.idx} độ dài 13 [@barker1953] có các dấu $s = (+, +, +, +, +, -, -, +, +, -, +, -, +)$. Tự tương quan của nó là $13$ tại $0$. Với $1 \le \lvert k \rvert \le 12$, nó bằng $0$ khi $k$ lẻ và bằng $1$ khi $k$ chẵn, như @fig:ltis-barker cho thấy.

::: figure fig:ltis-barker {fig=c6-ltis-barker width=1}
(a) Mã Barker độ dài 13. (b) Tự tương quan của nó, với đỉnh $13$ và mọi giá trị khác bằng $0$ hoặc $1$. Các đường chấm là $13 - \lvert k \rvert$, tự tương quan của một xung gồm 13 mẫu bằng nhau. (c) Một bản ghi với nhiễu trắng có độ lệch chuẩn $1$, chứa mã tại thời điểm $90$. (d) Tương quan của bản ghi với mã. Giá trị lớn nhất của nó là $16.2$ tại thời điểm $90$.
:::

Một xung chỉ có một mẫu với cùng chiều cao có năng lượng $1$. Vậy theo @thm:ltis-matched-filter, tỉ số tốt nhất của mã lớn gấp $13$ lần, tức là được lợi $10 \log_{10} 13 = 11.14$ [[decibel|đêxiben]].

::: example ex:ltis-barker (Một mã Barker trong nhiễu)
Bản ghi của @fig:ltis-barker có 200 mẫu nhiễu phân phối chuẩn với $\sigma = 1$, và mã với chiều cao $1$ bắt đầu tại thời điểm $90$. Tương quan có giá trị lớn nhất $16.23$ tại $k = 90$, và giá trị lớn thứ hai là $9.42$. Thuật toán trả về độ lớn $16.23/13 = 1.25$, còn độ lớn thật là $1$.

Trên 5000 bản ghi tạo ra theo cùng cách, thuật toán tìm đúng chỗ trong $79.4$ phần trăm số bản ghi. Khi thay mã bằng một xung một mẫu có chiều cao $1$, tỉ lệ này là $5.1$ phần trăm. Giá trị tại chỗ đúng có trung bình $13$ và độ lệch chuẩn $\sqrt{13} \approx 3.6$. Trong khoảng một phần năm số bản ghi, giá trị lớn nhất trong 187 giá trị khác cao hơn nó.
:::

Người ta chưa biết mã nào dài hơn thuộc loại này [@borwein2014] (@exr:ltis-barker-report).

::: check chk:ltis-matched
1. Tính tự tương quan của $(1, 1, -1)$.
2. Nhiễu trắng với phương sai $4$ đi qua bộ lọc $(1, 1, 1, 1)$. Phương sai của đầu ra là bao nhiêu?
3. Tìm bộ lọc phối hợp nhân quả của $s = (1, 2, i)$ tại các thời điểm $0, 1, 2$, và giá trị đầu ra của nó tại thời điểm $2$ khi đầu vào là $s$.
:::
