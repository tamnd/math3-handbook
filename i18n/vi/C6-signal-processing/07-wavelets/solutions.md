---
title: "Lời giải"
source: content/C6-signal-processing/07-wavelets/solutions.md
source_hash: "73e61f7d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wvlt-opening
1. $8 \cdot 7 = 56$.
2. $J$, nhiều nhất một hiệu ở mỗi bước.
3. Các hệ số có $j < 0$ và $k = 0$. Khi đó $\mathbf{1}_{[0, 1)}$ nằm trong nửa bên trái của khoảng của $\psi_{j, 0}$, và hệ số là $2^{j/2}$. Tổng bình phương là $\frac12 + \frac14 + \dots = 1 = \lVert f \rVert^2$.
:::

::: answer chk:wvlt-mra
1. Với $j \ge 2$.
2. $m_0(\omega) = 1$ khi $|\omega| < \frac\pi2$ và $0$ khi $\frac\pi2 < |\omega| \le \pi$. Vậy $h[n] = \sqrt2 \cdot \frac{1}{2\pi} \int_{-\pi/2}^{\pi/2} e^{in\omega} \, d\omega = \frac{1}{\sqrt2} \operatorname{sinc} \frac n2$.
3. Có: tổng bình phương là $1$, và $h[0] h[2] + h[1] h[3] = \frac14 - \frac14 = 0$. Nhưng tổng của các hệ số là $1$, nên không có hàm tỉ lệ nào với $\hat\varphi(0) \ne 0$ ứng với nó.
:::

::: answer chk:wvlt-basis
1. $g[n]$ với $-2 \le n \le 1$. Các hàm $\varphi(2x - n)$ sống trên $[\frac n2, \frac{n + 3}{2}]$, nên $\psi$ sống trên $[-1, 2]$.
2. $\int \psi = \hat\psi(0) = m_1(0) \, \hat\varphi(0)$, và $m_1(0) = -\overline{m_0(\pi)} = 0$ theo @eq:wvlt-sum.
3. $4 < |\xi| \le 8$.
:::

::: answer chk:wvlt-fast
1. Ít hơn $4LN = 4 \cdot 8 \cdot 1024 = 32768$.
2. $a[k] = h[-2k]$, nên $a[0] = h[0] = 0.4830$ và $a[-1] = h[2] = 0.2241$. $d[k] = g[-2k]$, nên $d[0] = g[0] = 0.8365$ và $d[1] = g[-2] = -0.1294$. Mọi giá trị khác bằng $0$.
3. $\tilde h$ có hệ số duy nhất $\tilde h[0] = 1$ và $\tilde g$ có hệ số duy nhất $\tilde g[1] = 1$. Chiều ngược lại dùng chính các bộ lọc đó: $h[0] = 1$ và $g[1] = 1$.
:::

::: answer chk:wvlt-cascade
1. Hàm hộp thỏa mãn phương trình tinh chỉnh, và biến đổi của nó liên tục với giá trị $1$ tại $0$. Vậy theo @eq:wvlt-iterate, tích là $\hat{\mathbf{1}}_{[0, 1)}(\xi) = \frac{1 - e^{-2\pi i\xi}}{2\pi i\xi}$.
2. $\varphi$ trên $[0, 5]$. Các hệ số $g[n]$ ứng với $-4 \le n \le 1$, nên $\psi$ sống trên $[-2, 3]$.
3. Danh sách $(1, 0, 0, 1)$, tức là giá trị $1$ trên $[0, \frac12)$ và trên $[\frac32, 2)$.
:::

::: answer chk:wvlt-moments
1. Hai. Thừa số $r$ của $m_0$ trong @eq:wvlt-factor khác $0$ tại $\pi$, nên cấp của không điểm đúng bằng $2$.
2. Ở đây $\alpha = 2$, vì có hai mômen. Thừa số là $2^{-5/2} = 0.177$.
3. Nhiều nhất $7$, vì $\psi$ sống trên một khoảng có độ dài $7$.
:::

::: answer chk:wvlt-daubechies
1. $B_3(y) = 1 + 3y + 6y^2$. Tại $y = \frac12$ nó bằng $4$, và $\frac18 \cdot 4 + \frac18 \cdot 4 = 1$.
2. $10$ hệ số, và khi đó $\psi$ sống trên một khoảng có độ dài $9$.
3. $m_0$ của nó có một không điểm cấp $1$ tại $\pi$. Phần 2 nói rằng có một bộ lọc tốt với $2p$ hệ số. Nó không nói rằng mọi bộ lọc đều tốt.
:::

::: answer chk:wvlt-lifting
1. Với $M = 1$. Không: hai vị trí có tổng $M$, và theo chứng minh, khoảng cách của chúng lẻ, nên $M$ lẻ.
2. $d = o - e$ và $s = \frac12 (e + o)$. Đây là biến đổi Haar với các thừa số khác.
3. Các số hiệu chỉnh là $\lfloor \frac64 \rfloor = 1$ và $\lfloor \frac44 \rfloor = 1$, nên các mẫu chẵn là $3$ và $4$. Các dự đoán là $\lfloor \frac72 \rfloor = 3$ và $4$, nên $x = (3, 5, 4, 4)$.
:::

::: answer chk:wvlt-image
1. Loại thứ hai và loại thứ ba, vì cả hai có thừa số $\psi_{j, k}(x)$.
2. $\frac{N}{64}$.
:::

## Lời giải

::: solution exr:wvlt-haar-four
Bước đầu cho $a = \frac{1}{\sqrt2} (8, 6)$ và $d = \frac{1}{\sqrt2} (-4, 4) = (-2\sqrt2, 2\sqrt2)$. Bước thứ hai cho trung bình $\frac{8 + 6}{2} = 7$ và hiệu $\frac{8 - 6}{2} = 1$. Các năng lượng là $49 + 1 + 8 + 8 = 66 = 4 + 36 + 25 + 1$.
:::

::: solution exr:wvlt-rebuild
Các trung bình của bước đầu là $\frac{6 - 2}{\sqrt2} = 2\sqrt2$ và $\frac{6 + 2}{\sqrt2} = 4\sqrt2$. Với các hiệu $\sqrt2$ và $0$, bản ghi là $(2 + 1, 2 - 1, 4, 4) = (3, 1, 4, 4)$. Năng lượng của nó là $42 = 36 + 4 + 2$.
:::

::: solution exr:wvlt-count
Vì $\int \psi = 0$, một hệ số bằng $0$ nếu bước nhảy $x_0$ không nằm bên trong giá của $\psi_{j, k}$. Giá của $\psi$ có độ dài $L - 1$, nên $2^j x_0 - k$ phải nằm trong một khoảng mở có độ dài $L - 1$. Điều này đúng với nhiều nhất $L - 1$ số nguyên $k$. Vậy có nhiều nhất $10(L - 1)$ hệ số, tức là $10$, $30$ và $70$.
:::

::: solution exr:wvlt-haar-step
Với một cặp, $\frac{(u + v)^2}{2} + \frac{(u - v)^2}{2} = u^2 + v^2$, và với $|\cdot|^2$ điều này cũng đúng cho các số phức. Tổng trên mọi cặp cho năng lượng. Tổng và hiệu của hai công thức @eq:wvlt-haar-step cho @eq:wvlt-haar-back. Vậy ánh xạ tuyến tính này giữ nguyên chuẩn và là đơn ánh. Nó là toàn ánh: với $a, d \in \ell^2(\mathbb{Z})$ cho trước, định nghĩa $x$ bằng @eq:wvlt-haar-back. Khi đó $x \in \ell^2(\mathbb{Z})$ theo cùng đẳng thức ấy, và @eq:wvlt-haar-step đưa nó đến $(a, d)$.
:::

::: solution exr:wvlt-haar-error
Trên một khoảng $I$ có độ dài $\delta = 2^{-j}$, với $m$ là giá trị trung bình của $f$,
$$ \int_I |f - m|^2 = \frac{1}{2\delta} \int_I \int_I |f(x) - f(y)|^2 \, dx \, dy \le \frac{K^2}{2\delta} \int_I \int_I |x - y|^2 \, dx \, dy = \frac{K^2}{2\delta} \cdot \frac{\delta^4}{6} = \frac{K^2 \delta^3}{12} . $$
Có $\frac1\delta$ khoảng, nên tổng không vượt quá $\frac{K^2 \delta^2}{12}$. Với $f(x) = Kx$, bất đẳng thức là một đẳng thức. Với bước nhảy tại $\frac13$, bình phương của sai số là tổng bình phương ở các tỉ lệ $i \ge j$, tức là $\frac19 \cdot 2 \cdot 2^{-j}$. Vậy sai số là $\frac{\sqrt2}{3} \, 2^{-j/2}$. Một bước nhảy làm cho sai số chỉ giảm như căn bậc hai của $2^{-j}$.
:::

::: solution exr:wvlt-spline
Biến đổi của B-spline này là lũy thừa bậc ba của biến đổi của hàm hộp, nên $\hat\varphi(\xi) = \big( \frac{1 + e^{-i\pi\xi}}{2} \big)^3 \hat\varphi(\frac\xi2)$ và $m_0(\omega) = \big( \frac{1 + e^{-i\omega}}{2} \big)^3$. Không điểm tại $\pi$ có cấp $3$. Bộ lọc là $h = \frac{\sqrt2}{8} (1, 3, 3, 1)$, và
$$ \varphi(x) = \tfrac14 \big( \varphi(2x) + 3 \varphi(2x - 1) + 3 \varphi(2x - 2) + \varphi(2x - 3) \big) . $$
Các bản dời không trực chuẩn, vì $\cos^6 \frac\omega2 + \sin^6 \frac\omega2 = 1 - \frac34 \sin^2 \omega$ không bằng $1$ với mọi $\omega$.
:::

::: solution exr:wvlt-orthogonal-hat
Ở đây $F(\xi) = \frac13 (2 + \cos 2\pi\xi)$ dương và có chu kỳ $1$. Vậy
$$ \hat\varphi_\perp(\xi) = \frac{m_0(\pi\xi) \, \hat\varphi(\xi/2)}{\sqrt{F(\xi)}} = m_0(\pi\xi) \, \sqrt{\frac{F(\xi/2)}{F(\xi)}} \, \hat\varphi_\perp\big( \tfrac\xi2 \big) . $$
Với $\omega = \pi\xi$, hàm mới là $m_\perp(\omega) = \big( \frac{1 + e^{-i\omega}}{2} \big)^2 \sqrt{\frac{2 + \cos \omega}{2 + \cos 2\omega}}$. Nó trơn và có chu kỳ $2\pi$, nên các hệ số Fourier của nó cho một bộ lọc trong $\ell^2(\mathbb{Z})$. Với $c = \cos \omega$ và $2 + \cos 2\omega = 1 + 2c^2$,
$$ |m_\perp(\omega)|^2 + |m_\perp(\omega + \pi)|^2 = \frac{(1 + c)^2 (2 + c) + (1 - c)^2 (2 - c)}{4 (1 + 2c^2)} = \frac{4 + 8c^2}{4 + 8c^2} = 1 . $$
:::

::: solution exr:wvlt-check-four
Tổng của các hệ số là $\frac{8}{4\sqrt2} = \sqrt2$. Bình phương của bốn số trong ngoặc là $4 + 2\sqrt3$, $12 + 6\sqrt3$, $12 - 6\sqrt3$ và $4 - 2\sqrt3$, với tổng $32$, và $(4\sqrt2)^2 = 32$. Với $k = 1$, các số trong ngoặc cho $(1 + \sqrt3)(3 - \sqrt3) + (3 + \sqrt3)(1 - \sqrt3) = 2\sqrt3 - 2\sqrt3 = 0$. Với $k$ lớn hơn, bộ lọc và bản dời của nó không gặp nhau. Tiếp theo, $4\sqrt2 \, g$ có tại $n = -2, -1, 0, 1$ các giá trị $1 - \sqrt3$, $-3 + \sqrt3$, $3 + \sqrt3$, $-1 - \sqrt3$. Tổng của chúng là $0$, và
$$ -2 (1 - \sqrt3) - (-3 + \sqrt3) + (-1 - \sqrt3) = 0 . $$
Trên một đoạn dốc $x[n] = \alpha n + \beta$, ta được $d[k] = \sum_n g[n] \, (\alpha n + 2\alpha k + \beta) = 0$.
:::

::: solution exr:wvlt-lifting
Cho trước $x$, với hai nửa $e$ và $o$, và cho $d = o - P(e)$ và $s = e + U(d)$. Khi đó $s - U(d) = e$ và $d + P(e) = o$. Vậy @eq:wvlt-lifting-back trả lại $x$, và ánh xạ là đơn ánh. Với một cặp $(s, d)$ bất kỳ, định nghĩa $e = s - U(d)$, rồi $o = d + P(e)$, và cho $x$ là dãy có hai nửa này. Khi đó $o - P(e) = d$ và $e + U(d) = s$, nên ánh xạ là toàn ánh. Lập luận này không dùng gì về $P$ và $U$ ngoài việc chúng là các ánh xạ. Nếu chúng đưa số nguyên đến số nguyên thì mọi dãy theo cả hai chiều vẫn là dãy số nguyên.
:::

::: solution exr:wvlt-lifting-filters
Các hệ số ứng với chi tiết là $v[0] = -\frac12$, $v[1] = 1$, $v[2] = -\frac12$. Trong $s[k]$, mẫu $x[2k]$ có thừa số $1 - \frac18 - \frac18 = \frac34$, các mẫu $x[2k \pm 1]$ có $\frac14$, và $x[2k \pm 2]$ có $-\frac18$. Vậy $u = (-\frac18, \frac14, \frac34, \frac14, -\frac18)$ với $-2 \le n \le 2$. Với $x[n] = \alpha n + \beta$, trung bình của hai mẫu kề bên $x[2k + 1]$ là $x[2k + 1]$, nên $d = 0$. Khi đó @eq:wvlt-lifting-five-three cho $s[k] = x[2k]$.
:::

::: solution exr:wvlt-symmetric
1. Cho $h[N_1]$ và $h[N_2]$ là hệ số khác không đầu tiên và cuối cùng. Do tính đối xứng, $N_1 + N_2 = M$ và $h[N_1] = h[N_2]$. Nếu $N_1 = N_2$ thì hệ số duy nhất là $\sqrt2$, mâu thuẫn với $\sum_n h[n]^2 = 1$. Nếu $N_2 - N_1 = 2k > 0$ thì tổng @eq:wvlt-cmf-taps với $k$ này có số hạng duy nhất $h[N_1] h[N_2] = h[N_1]^2 \ne 0$, mâu thuẫn. Vậy $N_2 - N_1$ lẻ, và $M$ cũng lẻ.
2. Cho $M = 2K + 1$. Khi đó $o[k] = h[2k + 1] = h[2(K - k)] = e[K - k]$. Vì $e$ thực, $\hat o(\omega) = e^{-iK\omega} \, \overline{\hat e(\omega)}$, nên $|\hat o| = |\hat e|$. Bây giờ $\hat h(\omega) = \hat e(2\omega) + e^{-i\omega} \hat o(2\omega)$, và tại $\omega + \pi$ số hạng thứ hai đổi dấu. Vậy
$$ 2 = |\hat h(\omega)|^2 + |\hat h(\omega + \pi)|^2 = 2 |\hat e(2\omega)|^2 + 2 |\hat o(2\omega)|^2 = 4 |\hat e(2\omega)|^2 . $$
3. Nếu hệ số khác không đầu tiên và cuối cùng của $e$ ở hai vị trí khác nhau thì tích của chúng là một hệ số Fourier khác không, với chỉ số khác không, của hàm hằng $|\hat e|^2$. Vậy $e$ có một hệ số khác không, và nó là $\pm\frac{1}{\sqrt2}$. Theo phần 2, $o$ có một hệ số khác không với cùng giá trị. Vì tổng của $h$ là $\sqrt2$, cả hai là $\frac{1}{\sqrt2}$.
:::

::: solution exr:wvlt-six-taps
Với $y = \frac12 (1 - \cos \omega)$, ta được $B_3(y) = 1 + 3y + 6y^2 = \frac{19}{4} - \frac92 \cos \omega + \frac34 \cos 2\omega$. So sánh với $|r(\omega)|^2$ và dùng $r(0) = 1$:
$$ \alpha^2 + \beta^2 + \gamma^2 = \tfrac{19}{4} , \quad \beta (\alpha + \gamma) = -\tfrac94 , \quad \alpha\gamma = \tfrac38 , \quad \alpha + \beta + \gamma = 1 . $$
Với $\sigma = \alpha + \gamma$, phương trình thứ hai và phương trình cuối cho $\sigma (1 - \sigma) = -\frac94$, nên $\sigma = \frac{1 + \sqrt{10}}{2}$ hoặc $\frac{1 - \sqrt{10}}{2}$. Chỉ giá trị thứ nhất có $\alpha$, $\gamma$ thực với tích $\frac38$. Vì $\sigma^2 = \sigma + \frac94$,
$$ \alpha, \gamma = \frac{\sigma \pm \sqrt{\sigma^2 - 3/2}}{2} = \frac{1 + \sqrt{10} \pm \sqrt{5 + 2\sqrt{10}}}{4} , \qquad \beta = \frac{1 - \sqrt{10}}{2} . $$
Phương trình thứ nhất được suy ra, vì $\sigma^2 - \frac34 + (1 - \sigma)^2 = 2\sigma^2 - 2\sigma + \frac14 = \frac{19}{4}$. Bộ lọc là $h = \frac{\sqrt2}{8} \, (1, 3, 3, 1) * (\alpha, \beta, \gamma)$, chẳng hạn $h[0] = \frac{\sqrt2}{8} \alpha = 0.332671$. Các hệ số khác là các hệ số trong @eq:wvlt-longer.
:::

::: solution exr:wvlt-partition
Các phương trình $m_0(0) = 1$ và $m_0(\pi) = 0$ nói rằng $\sqrt2 \sum_k h[2k] = \sqrt2 \sum_k h[2k + 1] = 1$. Vậy
$$ S(x) = \sqrt2 \sum_k \sum_n h[n] \, \varphi(2x - 2k - n) = \sum_m \Big( \sqrt2 \sum_k h[m - 2k] \Big) \varphi(2x - m) = \sum_m \varphi(2x - m) = S(2x) . $$
Mọi tổng đều hữu hạn tại mỗi $x$. Hàm $S$ có chu kỳ $1$ và khả tích trên $[0, 1]$. Cho $c_l$ là các hệ số Fourier của nó. Hàm $S(2x)$ có hệ số $c_{l/2}$ tại $l$ chẵn và $0$ tại $l$ lẻ. Vậy $c_l = 0$ với $l$ lẻ, và $c_{2l} = c_l$ với mọi $l$. Mọi $l \ne 0$ là một lũy thừa của $2$ nhân với một số lẻ, nên $c_l = 0$. Do đó $S$ là hằng số $c_0 = \int_0^1 S = \int_{\mathbb{R}} \varphi = 1$.
:::

::: solution exr:wvlt-two-dimensions
Với $u, v \in L^2(\mathbb{R})$, cho $(u \otimes v)(x, y) = u(x) v(y)$. Theo định lý Fubini, $\langle u \otimes v, u' \otimes v' \rangle = \langle u, u' \rangle \langle v, v' \rangle$. Vậy tích của các hệ trực chuẩn là trực chuẩn. Cho $U_j$ là bao tuyến tính đóng của mọi $u \otimes v$ với $u, v \in V_j$. Nếu $B$ là một cơ sở trực chuẩn của $V_j$ thì các tích của các phần tử của nó là một cơ sở trực chuẩn của $U_j$, vì $u \otimes v$ là một giới hạn của các tổng hữu hạn của chúng.

Với $U_{j + 1}$, ta lấy $B = \{\varphi_{j, k}\} \cup \{\psi_{j, k}\}$. Các tích $\varphi_{j, k} \otimes \varphi_{j, l}$ là một cơ sở của $U_j$, và ba loại khác là các hàm @eq:wvlt-plane ở tỉ lệ $j$. Vậy các hàm này là một cơ sở trực chuẩn của phần của $U_{j + 1}$ trực giao với $U_j$. Đặc biệt, mọi hàm @eq:wvlt-plane lập thành một hệ trực chuẩn.

Cho $Q_j$ là phép chiếu trực giao lên $U_j$. Khi đó $Q_j (u \otimes v) = P_j u \otimes P_j v$. Hàm này tiến đến $u \otimes v$ khi $j \to \infty$ và đến $0$ khi $j \to -\infty$, vì $P_j u \to u$ và $P_j u \to 0$. Các tổng hữu hạn của các tích trù mật trong $L^2(\mathbb{R}^2)$ và $\lVert Q_j \rVert \le 1$, nên cùng các giới hạn ấy đúng với mọi $f \in L^2(\mathbb{R}^2)$. Vậy $f = \lim_J (Q_J f - Q_{-J} f)$, và mỗi hiệu là một tổng trên các hàm @eq:wvlt-plane với $-J \le j < J$.
:::

::: hint exr:wvlt-cohen
1. Đặt $K' = \frac{1}{2\pi} K$ và $\Phi_n(\xi) = \prod_{j=1}^n m_0(2\pi\xi/2^j)$ trên $2^n K'$, và $0$ ở những chỗ khác. Tích này và $e^{-2\pi i k\xi}$ có chu kỳ $2^n$, và $2^n K'$ được ghép từ các mảnh của $[-2^{n - 1}, 2^{n - 1}]$, dời đi các bội của $2^n$. Vậy các tích phân là các tích phân của @eq:wvlt-finite-products. Trên tập compact $K'$, hàm liên tục $\Phi$ không có không điểm, nên ở đó $|\Phi| \ge c > 0$, và suy ra @eq:wvlt-domination. Với giới hạn $\Phi_n \to \Phi$, dùng việc $K$ chứa một lân cận của $0$.
2. Các số $\hat\varphi(\xi + k)$ là các hệ số Fourier của $\sum_l \varphi(x + l) \, e^{-2\pi i(x + l)\xi}$ trên $[0, 1]$. Theo đẳng thức Parseval, tổng bình phương của chúng liên tục theo $\xi$, nên nó là $1$ với mọi $\xi$. Vậy với mỗi $\xi \in [-\frac12, \frac12]$ có một $k$ với $\hat\varphi(\xi + k) \ne 0$, và $k$ này cũng dùng được cho một đoạn đóng quanh $\xi$. Tại $\xi = 0$ lấy $k = 0$. Hữu hạn đoạn trong số này phủ $[-\frac12, \frac12]$. Cắt chúng sao cho chúng chỉ chồng lên nhau tại các đầu mút và $0$ vẫn nằm bên trong mảnh có $k = 0$, rồi dời mỗi mảnh đi số $k$ của nó. Nếu $\hat\varphi(\xi) \ne 0$ thì không thừa số nào của tích bằng $0$.
3. Cho $\omega = \frac{2\pi}{3} (1 + 3k)$ là một điểm bất kỳ đồng dư với $\frac{2\pi}{3}$. Viết $1 + 3k = 2^a l$ với $l$ lẻ. Khi đó $2^{-(a + 1)} \omega = \frac{\pi l}{3}$ là một không điểm của $m_0$. Vậy $K$ không chứa điểm nào đồng dư với $\frac{2\pi}{3}$.
:::

::: hint exr:wvlt-symmetric-pairs
1. Vế trái của @eq:wvlt-two-filters là $(1 - y)^p B_p(y) + y^p B_p(1 - y)$. Một đa thức bậc $D$ theo $y$ cho $2D + 1$ hệ số của bộ lọc, nên có $2q + 1$ và $4p - 2q - 1$ hệ số. Vì $1 - y = \cos^2 \frac\omega2$ có một không điểm cấp $2$ tại $\pi$, $\psi$ có $2(p - q)$ mômen triệt tiêu, theo bộ lọc $g$ của nó lấy từ $\tilde h$, và $\tilde\psi$ có $2q$.
2. Dùng $\sin x = 2^n \sin \frac{x}{2^n} \prod_{j=1}^n \cos \frac{x}{2^j}$ với $x = \pi\xi$.
3. Giá trị lớn nhất của $(1 + 2y)(1 + 8y - 8y^2)$ trên $[0, 1]$ là $6.4862$, tại $y = 0.6526$. Nếu $y$ ứng với góc $\omega$ thì $4y(1 - y)$ ứng với $2\omega$. Vậy với $2^{n - 1} \le |\xi| < 2^n$, ta ghép $n$ thừa số $B_2$ đầu tiên thành từng cặp. Tích của chúng không vượt quá $C \cdot 6.5^{n/2} \le C' |\xi|^{1.351}$, và các thừa số còn lại có tích bị chặn. Các thừa số $1 - y$ cho $(\operatorname{sinc} \xi)^2 \le |\xi|^{-2}$.
4. Cắt cả hai tích tại $|\xi| \le 2^{n - 1}$. Phép quy nạp của @eq:wvlt-finite-products dùng được cho $\Phi_n \overline{\tilde\Phi_n}$ với @eq:wvlt-two-filters. Với $|\eta| \le \frac12$, cả hai giới hạn ít nhất là $(\operatorname{sinc} \eta)^2 \ge \frac{4}{\pi^2}$, nên $|\Phi_n \tilde\Phi_n| \le \frac{\pi^4}{16} |\Phi \tilde\Phi|$, và hàm này khả tích.
:::

::: solution exr:wvlt-compute
Gói `wavelet` tìm các không điểm của $B_p$ bằng một phép lặp. Từ mỗi không điểm $y$, nó lấy nghiệm của $z + \frac1z = 2 - 4y$ có $|z| \le 1$. Các sai số với độ chính xác kép là

| $p$ | $2$ | $4$ | $6$ | $8$ | $10$ |
| --- | --- | --- | --- | --- | --- |
| @eq:wvlt-cmf-taps | $2 \cdot 10^{-16}$ | $4 \cdot 10^{-16}$ | $1 \cdot 10^{-15}$ | $4 \cdot 10^{-15}$ | $9 \cdot 10^{-15}$ |
| mômen | $6 \cdot 10^{-17}$ | $9 \cdot 10^{-16}$ | $7 \cdot 10^{-14}$ | $1 \cdot 10^{-11}$ | $3 \cdot 10^{-9}$ |

Trong hàng cuối, các số $n^m$ tăng nhanh theo $p$. Với $p = 10$, số hạng lớn nhất $|n^9 g[n]|$ khoảng $6 \cdot 10^7$, dù tổng là $0$. Mỗi số hạng có sai số làm tròn tương đối gần $10^{-16}$, nên còn lại một sai số cỡ vài lần $10^{-9}$.
:::

::: solution exr:wvlt-lean
Bình phương của $\sqrt2$ là $2$, và phần còn lại là một đồng nhất thức đa thức.

```lean
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Ring

example (a b : ℝ) :
    ((a + b) / √2) ^ 2 + ((a - b) / √2) ^ 2 = a ^ 2 + b ^ 2 := by
  have h : √2 ^ 2 = (2 : ℝ) := Real.sq_sqrt (by norm_num)
  rw [div_pow, div_pow, h]
  ring
```
:::
