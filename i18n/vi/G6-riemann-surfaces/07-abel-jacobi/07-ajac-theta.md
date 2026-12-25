---
title: "Hàm theta Riemann"
source: content/G6-riemann-surfaces/07-abel-jacobi/07-ajac-theta.md
source_hash: "15818c59"
translator: agent
reviewed_by: ""
---

Một hàm chỉnh hình trên một xuyến $\mathbb{C}^g/\Lambda$ là hằng. Mục này dựng từ ma trận chu kỳ một hàm trên $\mathbb{C}^g$ chỉ thay đổi bởi các thừa số đơn giản dưới tác động của $\Lambda$.

## Chuỗi

::: definition def:ajac-theta (Hàm theta Riemann)
Cho $Z$ là một ma trận phức đối xứng cỡ $g \times g$ có phần ảo xác định dương. **Hàm theta Riemann** của $Z$ là
$$ \theta(z, Z) = \sum_{n \in \mathbb{Z}^g} \exp\big( \pi i \, n^{\mathsf T} Z n + 2 \pi i \, n^{\mathsf T} z \big) \qquad (z \in \mathbb{C}^g) . $$ {#eq:ajac-theta}
:::

::: lean def:ajac-theta
:::

Theo @prop:ajac-symmetric và @prop:ajac-positive, mỗi ma trận chu kỳ của một mặt giống $g \geq 1$ đều được phép. Với $g = 1$, $Z = (\tau)$ và $z = 0$, ta được $\theta(0, \tau) = \sum_n e^{\pi i n^2 \tau}$. Hàm theta của N5 (@def:gz-theta) có một đối số thực $t > 0$ và là giá trị trên trục ảo: $\sum_n e^{- \pi n^2 t} = \theta(0, it)$. Vậy $t$ ở đó là $-i\tau$ ở đây.

::: proposition prop:ajac-theta-converges (Sự hội tụ) {lean="none: thư viện này chỉ có trường hợp giống bằng 1"}
Chuỗi @eq:ajac-theta hội tụ tuyệt đối và đều trên mỗi tập con compact của $\mathbb{C}^g$. Vậy $\theta(z, Z)$ là một hàm chỉnh hình của $z \in \mathbb{C}^g$.
:::

::: proof
Cho $\lambda > 0$ là trị riêng nhỏ nhất của $\operatorname{Im} Z$, và cho $|\operatorname{Im} z_i| \leq \eta$ với mọi $i$. Giá trị tuyệt đối của một số hạng là $\exp( - \pi \, n^{\mathsf T} (\operatorname{Im} Z) \, n - 2 \pi \, n^{\mathsf T} \operatorname{Im} z )$. Nó không vượt quá $\prod_{i=1}^g t(|n_i|)$ với $t(m) = e^{- \pi \lambda m^2 + 2 \pi \eta m}$, vì $n^{\mathsf T} (\operatorname{Im} Z) \, n \geq \lambda \sum_i n_i^2$. Thương $t(m + 1)/t(m) = e^{- \pi \lambda (2m + 1) + 2 \pi \eta}$ dần tới $0$, nên $\sum_m t(m)$ hội tụ. Tổng của các tích trên $n \in \mathbb{Z}^g$ là $\big( \sum_{m \in \mathbb{Z}} t(|m|) \big)^g < \infty$. Cận này không phụ thuộc vào $z$, và giới hạn đều của các hàm chỉnh hình là chỉnh hình theo từng biến và liên tục.
:::

Chứng minh cũng cho một cận của sai số của một tổng hữu hạn. Các số hạng có một $|n_i| > N$ nào đó có tổng với giá trị tuyệt đối không vượt quá
$$ 2 g \, T \Big( 1 + 2 \sum_{m=1}^N t(m) + 2T \Big)^{g-1} , \qquad T = \frac{t(N+1)}{1 - r} , \quad r = \frac{t(N+2)}{t(N+1)} , $$ {#eq:ajac-theta-tail}
nếu $r < 1$. Thật vậy, các thương $t(m+1)/t(m)$ giảm dần, nên $\sum_{m > N} t(m) \leq T$. Có $g$ cách chọn một chỉ số $i$ với $|n_i| > N$, và thừa số $2$ đếm hai dấu của $n_i$.

::: algorithm alg:ajac-theta (Chuỗi theta cắt cụt) {lean="none: cận sai số cho tổng cắt cụt cần một cận đuôi Gauss theo giá trị riêng nhỏ nhất của phần ảo của ma trận chu kỳ, mà Mathlib không có"}
Đầu vào: $Z$ và $z$ như trong @eq:ajac-theta, một số $\lambda > 0$ không lớn hơn trị riêng nhỏ nhất của $\operatorname{Im} Z$, và $N \geq 0$.

Đầu ra: tổng trên $|n_i| \leq N$, và một cận cho khoảng cách từ tổng đó tới $\theta(z, Z)$, hoặc $\infty$ nếu $N$ quá nhỏ để có cận.

1. Đặt $S = 0$. Với mỗi $n \in \{-N, \dots, N\}^g$, cộng $\exp(\pi i \, n^{\mathsf T} Z n + 2 \pi i \, n^{\mathsf T} z)$ vào $S$.
2. Đặt $\eta = \max_i |\operatorname{Im} z_i|$ và tính $r$ từ @eq:ajac-theta-tail.
3. Nếu $r \geq 1$, trả về $S$ và $\infty$. Nếu không, trả về $S$ và số @eq:ajac-theta-tail.
:::

Với $Z = i$, $z = 0$ và $N = 3$, hàm `Theta` của gói `periodmatrix` cho $\theta(0, i) = 1 + 2 e^{-\pi} + 2 e^{-4\pi} + 2 e^{-9\pi} + \cdots = 1.0864348112\ldots$ với một cận dưới $10^{-21}$ cho các số hạng bị bỏ đi. Giá trị chính xác là $\pi^{1/4}/\Gamma(3/4)$. Ta không chứng minh điều này, nhưng phép kiểm thử của gói so sánh hai số đó.

## Dáng điệu dưới tác động của dàn

::: proposition prop:ajac-theta-periodicity (Tính tựa tuần hoàn)
Với $m \in \mathbb{Z}^g$ và $z \in \mathbb{C}^g$, ta có $\theta(-z, Z) = \theta(z, Z)$, $\theta(z + m, Z) = \theta(z, Z)$ và
$$ \theta(z + Zm, Z) = \exp\big( - \pi i \, m^{\mathsf T} Z m - 2 \pi i \, m^{\mathsf T} z \big) \, \theta(z, Z) . $$ {#eq:ajac-quasi-periodicity}
Hàm $\theta(\cdot, Z)$ không đồng nhất bằng $0$.
:::

::: proof
Thay $n$ bằng $-n$ cho công thức thứ nhất. Công thức thứ hai đúng vì $e^{2 \pi i \, n^{\mathsf T} m} = 1$. Với công thức thứ ba, tính đối xứng của $Z$ cho $n^{\mathsf T} Z n + 2 n^{\mathsf T} (z + Zm) = (n + m)^{\mathsf T} Z (n + m) + 2 (n + m)^{\mathsf T} z - m^{\mathsf T} Z m - 2 m^{\mathsf T} z$. Nhân với $\pi i$, lấy hàm mũ và lấy tổng theo $n + m$ thay cho $n$. Với khẳng định cuối, lấy tích phân @eq:ajac-theta từng số hạng trên $z \in [0, 1]^g$. Chỉ còn lại số hạng $n = 0$, và tích phân bằng $1$.
:::

::: lean prop:ajac-theta-periodicity
:::

Thừa số trong @eq:ajac-quasi-periodicity không bao giờ bằng $0$. Vậy tập các không điểm của $\theta(\cdot, Z)$ bất biến dưới $\Lambda = \mathbb{Z}^g + Z\mathbb{Z}^g$, và nó được xác định tốt trong $\mathbb{C}^g/\Lambda$.

## Giống 1

::: proposition prop:ajac-theta-zero (Không điểm khi giống bằng 1) {lean="none: chứng minh cần nguyên lý acgumen trên một hình bình hành chu kỳ, mà Mathlib không có"}
Cho $\operatorname{Im} \tau > 0$. Các không điểm của $\theta(z, \tau)$ là các điểm của $\frac{1}{2}(1 + \tau) + \mathbb{Z} + \tau\mathbb{Z}$, và chúng là không điểm đơn.
:::

::: proof
*Một không điểm.* Tại $z = \frac{1}{2}(1 + \tau)$, số hạng có chỉ số $n$ là $\exp(\pi i n^2 \tau + \pi i n (1 + \tau)) = (-1)^n e^{\pi i \tau n(n + 1)}$. Chỉ số $-1-n$ cho cùng số đó với dấu ngược lại. Vậy tổng bằng $0$.

*Số không điểm.* Cho $P$ là một hình bình hành với các đỉnh $c$, $c + 1$, $c + 1 + \tau$, $c + \tau$ và không có không điểm nào trên biên. Một $c$ như vậy tồn tại, vì $\theta$ không đồng nhất bằng $0$ và chỉ có hữu hạn không điểm trong một tập bị chặn. Đặt $\Theta(z) = \theta'(z, \tau)/\theta(z, \tau)$, trong đó dấu phẩy chỉ đạo hàm theo $z$. Theo @prop:ajac-theta-periodicity, $\Theta(z + 1) = \Theta(z)$ và $\Theta(z + \tau) = \Theta(z) - 2 \pi i$. Trong $\int_{\partial P} \Theta \, dz$, hai cạnh theo hướng $\tau$ triệt tiêu nhau, và hai cạnh còn lại cho $\int_c^{c+1} (\Theta(z) - \Theta(z + \tau)) \, dz = 2 \pi i$. Theo nguyên lý acgumen (@thm:argp-argument-principle), $\theta$ có đúng một không điểm trong $P$, và đó là không điểm đơn. Mỗi lớp modulo $\mathbb{Z} + \tau\mathbb{Z}$ có một điểm trong hình bình hành nửa mở, nên mọi không điểm lập thành một lớp.
:::

@fig:ajac-theta cho thấy không điểm khi $\tau = i$. Bây giờ hàm $z \mapsto \theta(z - a - \frac{1}{2}(1 + \tau), \tau)$ có các không điểm tại $a + \Lambda$. Cho $a_1, \dots, a_n$ và $b_1, \dots, b_n$ là các số phức với $\sum_k a_k = \sum_k b_k$. Khi đó
$$ f(z) = \prod_{k=1}^n \frac{\theta(z - a_k - \frac{1}{2}(1 + \tau), \tau)}{\theta(z - b_k - \frac{1}{2}(1 + \tau), \tau)} $$ {#eq:ajac-theta-quotient}
tuần hoàn dưới $z \mapsto z + 1$, và dưới $z \mapsto z + \tau$ nó nhận thừa số $\exp(2 \pi i \sum_k (a_k - b_k)) = 1$. Vậy $f$ là một hàm eliptic có ước $\sum_k ([a_k] - [b_k])$, nếu các điểm $[a_k]$ khác các điểm $[b_k]$. Đây là hàm của định lý Abel trong trường hợp giống $1$. Nếu một tổng $\sum_k (a_k - b_k)$ là một phần tử khác không của $\Lambda$, trước hết ta thay đổi $a_1$ một lượng bằng phần tử này.

::: figure fig:ajac-theta {fig=g6-ajac-theta width=0.72}
Hàm $|\theta(z, i)|$ trên hai đường thẳng nằm ngang. Trên đường thẳng $z = s$ (nét đứt), hàm không có không điểm. Trên đường thẳng $z = s + \frac{i}{2}$ (liền nét), hàm có một không điểm tại $s = \frac{1}{2}$, tức là điểm $\frac{1}{2}(1 + i)$, và một không điểm tại mỗi phép tịnh tiến của điểm này theo một số nguyên.
:::

## Định lý của Riemann về các không điểm

Cho $X$ có giống $g \geq 1$, một cơ sở đồng điều chính tắc với cơ sở chuẩn hóa $\omega_1, \dots, \omega_g$, ma trận chu kỳ $Z$ và điểm gốc $p_0$. Với $e \in \mathbb{C}^g$, xét $\theta(A(p) - e, Z)$ như một hàm của $p \in X$. Hàm này đa trị, vì $A(p)$ chỉ được xác định sai khác $\Lambda$. Các không điểm của nó và bội của chúng được xác định tốt nhờ @eq:ajac-quasi-periodicity. Ta phát biểu kết quả sau của Riemann mà không chứng minh [@riemann1857; @mumford1983].

*Định lý triệt tiêu Riemann.* Có một $\kappa \in \mathbb{C}^g$, phụ thuộc vào cơ sở đồng điều và vào $p_0$, với tính chất sau. Với mỗi $e \in \mathbb{C}^g$, hoặc $\theta(A(p) - e, Z) = 0$ với mọi $p \in X$, hoặc $\theta(A(p) - e, Z)$ có đúng $g$ không điểm $p_1, \dots, p_g$, tính cả bội, và
$$ A(p_1) + \dots + A(p_g) = e + \kappa \bmod \Lambda . $$ {#eq:ajac-riemann-vanishing}

Vậy các không điểm của một hàm giải bài toán nghịch đảo @eq:ajac-inversion với $x = e + \kappa$, trừ các giá trị $e$ thuộc loại thứ nhất. Trong trường hợp giống $1$, điều này suy ra từ @prop:ajac-theta-zero. Ở đó $X = \mathbb{C}/\Lambda$ và $A(p) = p - p_0$, trường hợp thứ nhất không xảy ra, và không điểm duy nhất có $A(p) = e + \frac{1}{2}(1 + \tau)$, nên $\kappa = \frac{1}{2}(1 + \tau)$. @exr:ajac-riemann-zeros suy ra số không điểm và @eq:ajac-riemann-vanishing cho một mặt được cắt mở dọc theo các đường cong trơn, nếu không có không điểm nào nằm trên các đường cong này.

::: check chk:ajac-theta
1. Tính thừa số mà $\theta(z, \tau)$ thay đổi khi thay $z$ bằng $z + 1 + 2\tau$.
2. Tại sao chuỗi @eq:ajac-theta phân kỳ tại $z = 0$ khi $g = 1$ và $\tau$ thực?
3. Cho $\tau = i$. Tìm $e$ sao cho $\theta(z - e, i)$ bằng $0$ tại $z = 0$, và viết một hàm trên $\mathbb{C}/(\mathbb{Z} + i\mathbb{Z})$ có ước $2[\frac{1}{2}] - 2[0]$ dưới dạng một thương của các hàm theta.
:::
