---
title: "Rò rỉ và cửa sổ"
source: content/C6-signal-processing/03-discrete-fourier-transform/02-fftp-windows.md
source_hash: "7d998ed4"
translator: agent
reviewed_by: ""
---

Một âm kéo dài mãi mãi chỉ có một tần số. Bản ghi của ta chứa $N$ mẫu của nó, và chính phép cắt làm thay đổi phổ. Ta mô tả phép cắt như phép nhân với một tín hiệu thứ hai.

::: definition def:fftp-window (Cửa sổ)
Một **hàm cửa sổ** độ dài $N$ là một tín hiệu thực $w$ có $w[n] \ge 0$ với $0 \le n < N$, $w[n] = 0$ với mọi $n$ khác, và $\sum_n w[n] > 0$. Với $n = 0, \dots, N-1$, ta dùng

1. cửa sổ chữ nhật $r[n] = 1$;
2. **cửa sổ Hann** $w[n] = \frac12 - \frac12 \cos \frac{2\pi n}{N}$;
3. **cửa sổ Hamming** $w[n] = 0.54 - 0.46 \cos \frac{2\pi n}{N}$;
4. [cửa sổ Blackman]{.idx} $w[n] = 0.42 - 0.5 \cos \frac{2\pi n}{N} + 0.08 \cos \frac{4\pi n}{N}$;
5. **cửa sổ Kaiser** với tham số $\beta \ge 0$, $w[n] = I_0\big( \beta \sqrt{1 - (\tfrac{2n}{N} - 1)^2} \big) / I_0(\beta)$, trong đó $I_0(t) = \sum_{j \ge 0} \frac{(t/2)^{2j}}{(j!)^2}$.
:::

::: lean def:fftp-window
:::

Mọi cửa sổ trừ cửa sổ đầu tiên đều làm các mẫu ở hai đầu nhỏ dần đi. Mỗi cửa sổ thỏa mãn $w[n] = w[N - n]$ với $1 \le n \le N - 1$. Đây là dạng tuần hoàn của các cửa sổ, với $N$ chứ không phải $N - 1$ trong các phân số.

::: proposition prop:fftp-leakage (Sự rò rỉ) {lean="none: the leakage formulas are computations with the discrete time Fourier transform of a window and the Dirichlet kernel, which have no short proof from Mathlib"}
Cho $w$ là một hàm cửa sổ độ dài $N$.

(a) Biến đổi của $w[n]\, A \cos(\omega_0 n + \varphi)$ là $\frac A2 e^{i\varphi}\, \hat w(\omega - \omega_0) + \frac A2 e^{-i\varphi}\, \hat w(\omega + \omega_0)$.

(b) Với cửa sổ chữ nhật,
$$ \hat r(\omega) = \sum_{n=0}^{N-1} e^{-in\omega} = e^{-i\omega (N-1)/2}\, \frac{\sin(N\omega/2)}{\sin(\omega/2)} , $$ {#eq:fftp-kernel}
với giá trị $N$ tại các bội của $2\pi$.

(c) Cho $x[n] = A e^{2\pi i pn/N}$ với $0 \le n < N$, trong đó $A \ne 0$ và vị trí $p \in [0, N)$. Nếu $p$ là số nguyên thì $X[p] = AN$ và mọi $X[k]$ khác bằng $0$. Nếu $p$ không phải số nguyên thì với mọi $k$
$$ \lvert X[k] \rvert = \lvert A \rvert\, \frac{\lvert \sin \pi p \rvert}{\lvert \sin(\pi (k - p)/N) \rvert} > 0 . $$ {#eq:fftp-leak}
:::

::: proof
(a) Viết côsin thành $\frac12 e^{i(\omega_0 n + \varphi)} + \frac12 e^{-i(\omega_0 n + \varphi)}$. Một thừa số $e^{i\omega_0 n}$ trong tín hiệu thay $\omega$ bằng $\omega - \omega_0$ trong tổng $\sum_n w[n]\, e^{-in\omega}$.

(b) Tổng cấp số nhân bằng $\frac{1 - e^{-iN\omega}}{1 - e^{-i\omega}}$. Đưa $e^{-iN\omega/2}$ ra khỏi tử số và $e^{-i\omega/2}$ ra khỏi mẫu số.

(c) Theo @prop:fftp-bins, $X[k] = A\, \hat r(\omega)$ tại $\omega = \frac{2\pi(k-p)}{N}$. Ở đó $\lvert \sin(N\omega/2) \rvert = \lvert \sin \pi(k-p) \rvert = \lvert \sin \pi p \rvert$. Với $p$ nguyên, số này bằng $0$, và $\hat r(\omega) = 0$ trừ khi $k = p$. Trong trường hợp còn lại, tử số dương, và mẫu số cũng dương vì $0 < \lvert k - p \rvert < N$.
:::

Với $N = 2m + 1$ lẻ, thương trong @eq:fftp-kernel là [[dirichlet-kernel|nhân Dirichlet]] bậc $m$ của N8. Một âm nằm đúng trên một ngăn cho một phần tử, còn một âm nằm giữa hai ngăn cho một giá trị trong mọi ngăn. Hiệu ứng này là sự **rò rỉ phổ**. Theo @eq:fftp-leak, các giá trị rò rỉ chỉ giảm như $\frac{1}{\lvert k - p \rvert}$. Trong bản ghi 440 Hz của ta, ngăn 100 vẫn cho biên độ $0.0066$, dù nó cách xa hơn 340 Hz.

Theo phần (a), hình dạng của phần trải ra chính là biến đổi $\hat w$ của cửa sổ, dời đến tần số của âm. Vậy một cửa sổ có biến đổi tốt hơn thì rò rỉ ít hơn. Bướu ở giữa của $\lvert \hat w \rvert$ là [búp chính]{.idx} của nó, và các bướu nhỏ hơn là các [búp phụ]{.idx}. Với các cửa sổ côsin, ta không cần tính tổng nào mới.

::: proposition prop:fftp-cosine-windows (Các cửa sổ côsin) {lean="none: the transform of a cosine window as a sum of moved Dirichlet kernels and the decay of its side lobes need computations that Mathlib does not give as a short proof"}
Cho $w[n] = a_0 - a_1 \cos \frac{2\pi n}{N} + a_2 \cos \frac{4\pi n}{N} - \dots + (-1)^J a_J \cos \frac{2\pi J n}{N}$ với $0 \le n < N$, trong đó $2J < N$.

(a) Biến đổi là một tổng các bản sao đã dời của @eq:fftp-kernel:
$$ \hat w(\omega) = a_0\, \hat r(\omega) + \sum_{j=1}^{J} \frac{(-1)^j a_j}{2} \Big( \hat r\big(\omega - \tfrac{2\pi j}{N}\big) + \hat r\big(\omega + \tfrac{2\pi j}{N}\big) \Big) . $$ {#eq:fftp-cosine}

(b) $\hat w\big(\frac{2\pi k}{N}\big) = 0$ với các số nguyên $k$ có $J < k < N - J$.

(c) Nếu $x$ là một bản ghi độ dài $N$ thì biến đổi của $x[n]\, w[n]$ tại ngăn $k$ là $a_0 X[k] + \sum_{j=1}^{J} \frac{(-1)^j a_j}{2} (X[k - j] + X[k + j])$, với các chỉ số lấy modulo $N$.
:::

Bạn chứng minh điều này trong @exr:fftp-hann, trước hết cho cửa sổ Hann. Ở đó (c) nói rằng biến đổi có cửa sổ là $\frac12 X[k] - \frac14 X[k-1] - \frac14 X[k+1]$. Ba bản sao trong $\hat w$ có các búp phụ với dấu đan nhau. Xa tâm, chúng gần như triệt tiêu nhau, và các búp phụ của cửa sổ Hann giảm như $\frac{1}{\lvert k \rvert^3}$. Cái giá phải trả là một búp chính rộng gấp đôi. @fig:fftp-windows cho thấy bốn trong số các cửa sổ và biến đổi của chúng.

::: figure fig:fftp-windows {fig=c6-fftp-windows width=1}
Các cửa sổ chữ nhật, Hann, Blackman và Kaiser ($\beta = 8.6$) độ dài 64 (các hình nhỏ) và độ lớn của biến đổi của chúng theo đêxiben so với đỉnh $\hat w(0)$. Trục ngang là khoảng cách đến đỉnh tính theo ngăn. Các đường nét đứt đánh dấu các búp phụ cao nhất.
:::

Bảng dưới đây có bốn số đo cho cả năm cửa sổ với $N = 64$. Độ rộng là khoảng cách giữa hai không điểm, hoặc hai điểm thấp nhất, ở hai bên đỉnh. Búp phụ là giá trị lớn nhất bên ngoài búp chính. Một âm nằm chính giữa hai ngăn hiện ra quá thấp, và cột "độ hụt" cho biết thấp đi bao nhiêu. Cột cuối là $N \sum_n w[n]^2 / \big(\sum_n w[n]\big)^2$, tức [băng thông nhiễu]{.idx}: đó là thừa số mà theo đó cửa sổ làm yếu một âm nằm trên một ngăn so với nhiễu trắng (@exr:fftp-noise-bandwidth).

| Cửa sổ | Độ rộng theo ngăn | Búp phụ | Độ hụt | Băng thông nhiễu |
| --- | --- | --- | --- | --- |
| chữ nhật | 2 | $-13.25$ dB | $-3.92$ dB | 1.00 |
| Hann | 4 | $-31.47$ dB | $-1.42$ dB | 1.50 |
| Hamming | 4 | $-42.45$ dB | $-1.75$ dB | 1.36 |
| Blackman | 6 | $-58.11$ dB | $-1.10$ dB | 1.73 |
| Kaiser, $\beta = 8.6$ | 5.83 | $-63.37$ dB | $-1.11$ dB | 1.72 |

Các số đêxiben là so với $\hat w(0)$. Mỗi hàng sau hàng đầu trả giá cho các búp phụ thấp bằng một búp chính rộng. Cửa sổ Kaiser có một tham số cho sự đánh đổi này: $\beta$ lớn hơn thì các búp phụ thấp xuống và búp chính rộng ra.

::: example ex:fftp-weak-tone (Một âm yếu bên cạnh một âm mạnh)
Hãy cộng vào âm 440 Hz một âm 550 Hz có biên độ $0.01$, tức là $-40$ dB so với âm thứ nhất. Nó có vị trí $70.4$. Khi không có cửa sổ, riêng âm mạnh đã cho $0.0200$ tại ngăn 70, gấp đôi âm yếu. Trong @fig:fftp-weak-tone, tổng của hai âm cho $0.0125$ tại ngăn 70 và $0.0237$ tại ngăn 71. Có một chỗ lõm ở ngăn 70 và một chỗ nhô ở ngăn 71, nhưng chỗ nhô đó thấp hơn phần rò rỉ ở ngăn 67.

Với cửa sổ Hann, âm mạnh chỉ rò rỉ $0.00011$ vào ngăn 70. Tổng cho $0.0091$ ở đó, tức là $-40.8$ dB, còn tại các ngăn 65 và 75 các giá trị là $0.0004$ và $0.0001$. Âm yếu đứng tách hẳn ra. Biên độ đọc được của nó hơi thấp vì $70.4$ không phải là một ngăn.
:::

::: figure fig:fftp-weak-tone {fig=c6-fftp-weak-tone width=1}
Hai âm của @ex:fftp-weak-tone trong 1024 mẫu: các biên độ tại các ngăn từ 40 đến 90, theo đêxiben so với biên độ 1. Chấm rỗng và đường nét đứt: cửa sổ chữ nhật. Chấm đặc và đường liền: cửa sổ Hann. Âm yếu ở vị trí $70.4$ (đường chấm chấm) chỉ nổi lên với cửa sổ Hann.
:::

::: pitfall pit:fftp-periodic-window (Hai dạng của mỗi cửa sổ)
Nhiều chương trình trả về $\frac12 - \frac12 \cos \frac{2\pi n}{N-1}$ khi bạn yêu cầu một cửa sổ Hann độ dài $N$. Dạng đó đối xứng trong bản ghi và được làm ra cho các bộ lọc. Trong một phổ, nó phá vỡ @prop:fftp-cosine-windows: hằng số 1 với $N = 64$ cho $-45.2$ dB tại ngăn 2 so với ngăn 0, trong khi dạng tuần hoàn cho đúng giá trị $0$. Hãy tìm một tùy chọn có tên như `periodic`.
:::

::: check chk:fftp-windows
1. Một âm nằm đúng trên ngăn 10 của một bản ghi có $N = 64$. Những ngăn nào khác không với cửa sổ chữ nhật, và những ngăn nào khác không với cửa sổ Hann? Âm đó là $e^{2\pi i \cdot 10 n/64}$.
2. Hai âm có biên độ bằng nhau và cách nhau $1.5$ ngăn. Bạn sẽ thử cửa sổ nào trong bảng trước tiên, và vì sao?
3. Tính $\hat w(0)$ và $\sum_n w[n]^2$ cho cửa sổ Hann. Chúng cho băng thông nhiễu nào?
:::
