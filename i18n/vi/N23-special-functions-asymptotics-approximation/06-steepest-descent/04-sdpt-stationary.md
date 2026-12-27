---
title: "Pha dừng"
source: content/N23-special-functions-asymptotics-approximation/06-steepest-descent/04-sdpt-stationary.md
source_hash: "54e47cf9"
translator: agent
reviewed_by: ""
---

## Không có điểm dừng

Cho $\varphi$ là một hàm thực, và xét $\int_a^b g \, e^{ix\varphi} \, dt$ với $x > 0$ lớn. Với $\varphi(t) = t$, bổ đề Riemann-Lebesgue (@thm:ftr-riemann-lebesgue) nói rằng tích phân tiến tới 0. Nhanh đến mức nào? Nếu $\varphi'$ không có không điểm thì phép tích phân từng phần trả lời câu hỏi này, và chỉ có các đầu mút là đáng kể.

::: proposition prop:sdpt-endpoints (Không có điểm dừng) {lean="none: Mathlib có tích phân từng phần, không có khai triển này"}
1. Cho $a < b$ là các số thực. Cho $\varphi$ là hàm thực và $g$ là hàm phức, cả hai đều trơn trên $[a, b]$, và giả sử $\varphi' \ne 0$ trên $[a, b]$. Đặt $g_0 = g$ và $g_{k+1} = - \big( \frac{g_k}{\varphi'} \big)'$. Khi đó với mỗi $N \ge 1$ và mỗi $x > 0$
$$ \int_a^b g \, e^{ix\varphi} \, dt = \sum_{k=0}^{N-1} \frac{1}{(ix)^{k+1}} \Big[ \frac{g_k}{\varphi'} \, e^{ix\varphi} \Big]_a^b + \frac{1}{(ix)^N} \int_a^b g_N \, e^{ix\varphi} \, dt . $$ {#eq:sdpt-endpoints}
2. Cho $\varphi$ là một hàm thực trơn trên $\mathbb{R}$, cho $g$ trơn với giá compact, và giả sử $\varphi' \ne 0$ trên giá của $g$. Khi đó $\int g \, e^{ix\varphi} \, dt = O(x^{-N})$ khi $x \to \infty$ với mỗi $N$.
:::

::: proof
1. Vì $e^{ix\varphi} = \frac{1}{ix\varphi'} \big( e^{ix\varphi} \big)'$, tích phân từng phần cho
$$ \int_a^b g_k \, e^{ix\varphi} \, dt = \frac{1}{ix} \Big[ \frac{g_k}{\varphi'} \, e^{ix\varphi} \Big]_a^b + \frac{1}{ix} \int_a^b g_{k+1} \, e^{ix\varphi} \, dt . $$
Ta dùng công thức này lần lượt với $k = 0, 1, \dots, N - 1$.
2. Hàm $\frac{g}{\varphi'}$, được đặt bằng 0 ở ngoài giá của $g$, trơn trên $\mathbb{R}$ với giá compact. Vậy mỗi $g_k$ trơn với giá compact. Cùng phép tích phân từng phần đó không có số hạng nào ở hai đầu, và tích phân bằng $(ix)^{-N} \int g_N \, e^{ix\varphi} \, dt$.
:::

Số hạng dư trong @eq:sdpt-endpoints có môđun không vượt quá $x^{-N} \int_a^b |g_N| \, dt$. Vậy tổng này là một khai triển theo các lũy thừa của $\frac1x$ với các hệ số dao động theo $x$. Chẳng hạn $\int_0^1 e^{ixt} \, dt = \frac{e^{ix} - 1}{ix}$ không có số hạng nào khác.

## Một điểm dừng

Một điểm $c$ có $\varphi'(c) = 0$ là một điểm dừng của pha $\varphi$. Ở gần điểm này, sóng $e^{ix\varphi}$ không dao động trên một khoảng có độ dài cỡ $\frac{1}{\sqrt x}$, như @fig:sdpt-fresnel cho thấy. Vậy ta chờ đợi một số hạng cỡ $\frac{1}{\sqrt x}$, lớn hơn các số hạng của các đầu mút.

::: figure fig:sdpt-fresnel {fig=n23-sdpt-fresnel width=0.95}
Bên trái: hàm $\cos(100 t^2)$ trên $[0, 1]$. Bên phải: tích phân $\int_0^u \cos(100 t^2) \, dt$ như một hàm của $u$. Tích phân này đạt được giá trị của nó trên nhịp đầu tiên, và sau đó dao động quanh mức nét đứt $\frac12 \sqrt{\frac{\pi}{200}} = 0.0627$.
:::

Ta bắt đầu với pha $\pm \frac{y^2}2$.

::: lemma lem:sdpt-quadratic (Một pha bậc hai) {lean="none: Mathlib có biến đổi của hàm Gauss với tham số phức nhưng không có khai triển nào thuộc loại này"}
Cho $h \colon \mathbb{R} \to \mathbb{C}$ trơn với giá compact, và cho $\sigma = 1$ hoặc $\sigma = -1$. Khi đó với mỗi $N \ge 1$ và $x > 0$
$$ \int_{-\infty}^\infty h(y) \, e^{i\sigma x y^2/2} \, dy = e^{i\sigma\pi/4} \sqrt{\frac{2\pi}{x}} \; \Big( \sum_{k=0}^{N-1} \frac{1}{k!} \Big( \frac{i\sigma}{2x} \Big)^k h^{(2k)}(0) + R_N \Big) , $$ {#eq:sdpt-quadratic}
trong đó $|R_N| \le \frac{1}{N!} \big( \frac{2\pi^2}{x} \big)^N \int_{-\infty}^{\infty} \xi^{2N} |\hat h(\xi)| \, d\xi$ với biến đổi Fourier $\hat h(\xi) = \int h(y) \, e^{-2\pi i y \xi} \, dy$.
:::

Tích phân của $e^{ixy^2/2}$ trên $\mathbb{R}$ không hội tụ tuyệt đối. Vì vậy ta chứng minh một công thức cho $e^{-sy^2/2}$ với $s > 0$, và cuối cùng mới chuyển đến $s = -i\sigma x$.

::: proof
*Một công thức với* $\operatorname{Re} s > 0$. Cho $s > 0$. Theo @thm:ftr-gaussian với $\delta = \frac{s}{2\pi}$, hàm $e^{-sy^2/2}$ có biến đổi Fourier $\sqrt{\frac{2\pi}{s}} \, e^{-2\pi^2 \xi^2/s}$, và đây là một hàm chẵn. Vì $h$ là biến đổi của $\xi \mapsto \hat h(-\xi)$ (@thm:ftr-inversion), công thức nhân @thm:ftr-multiplication cho
$$ \int_{-\infty}^\infty h(y) \, e^{-sy^2/2} \, dy = \sqrt{\frac{2\pi}{s}} \int_{-\infty}^\infty \hat h(\xi) \, e^{-2\pi^2 \xi^2/s} \, d\xi . $$ {#eq:sdpt-quadratic-s}
Với $\operatorname{Re} s > 0$, ta cũng có $\operatorname{Re} \frac1s > 0$, và các hàm dưới dấu tích phân có môđun không vượt quá $|h|$ và $|\hat h|$. Cả hai hàm này đều khả tích, vì $h$ và $\hat h$ là các hàm Schwartz (@thm:ftr-schwartz-invariant). Theo @lem:gmfn-parameter, dùng trên cả hai nửa đường thẳng, cả hai vế chỉnh hình với $\operatorname{Re} s > 0$, trong đó căn lấy theo nhánh chính. Theo [[identity-theorem|định lý đồng nhất]], hai vế bằng nhau trên miền này.

*Giới hạn.* Hai cận này cũng đúng với $\operatorname{Re} s \ge 0$, $s \ne 0$. Theo định lý hội tụ bị trội, cả hai vế của @eq:sdpt-quadratic-s liên tục trên tập này, nên hai vế bằng nhau tại $s = -i\sigma x$. Tại đó $\frac1s = \frac{i\sigma}{x}$ và $\sqrt{\frac{2\pi}s} = e^{i\sigma\pi/4} \sqrt{\frac{2\pi}{x}}$.

*Khai triển.* Với $v$ thực, ta có $\big| e^{iv} - \sum_{k<N} \frac{(iv)^k}{k!} \big| \le \frac{|v|^N}{N!}$. Ta dùng bất đẳng thức này với $v = -\frac{2\pi^2 \sigma \xi^2}x$ dưới dấu tích phân chứa $\hat h$. Sai số không vượt quá cận đã nêu cho $R_N$. Theo @thm:ftr-inversion và phép lấy đạo hàm dưới dấu tích phân, $h^{(2k)}(0) = \int (2\pi i \xi)^{2k} \, \hat h(\xi) \, d\xi = (-4\pi^2)^k \int \xi^{2k} \hat h(\xi) \, d\xi$. Vậy số hạng thứ $k$ là
$$ \frac{1}{k!} \Big( \frac{-2\pi^2 i \sigma}{x} \Big)^k \int \xi^{2k} \, \hat h(\xi) \, d\xi = \frac{1}{k!} \Big( \frac{i\sigma}{2x} \Big)^k h^{(2k)}(0) . $$
:::

Một pha tổng quát trở thành pha bậc hai theo một biến mới. Kết quả là **khai triển pha dừng**.

::: theorem thm:sdpt-stationary (Pha dừng) {lean="none: dựa trên lem:sdpt-quadratic"}
Cho $\varphi \colon \mathbb{R} \to \mathbb{R}$ trơn, và cho $g \colon \mathbb{R} \to \mathbb{C}$ trơn với giá compact. Giả sử $c$ là không điểm duy nhất của $\varphi'$ trong giá của $g$. Giả sử $\varphi''(c) \ne 0$, và gọi $\sigma = \pm 1$ là dấu của $\varphi''(c)$. Khi đó có các số $a_k$ sao cho khi $x \to +\infty$
$$ \int_{-\infty}^\infty g(t) \, e^{ix\varphi(t)} \, dt \sim e^{ix\varphi(c) + i\sigma\pi/4} \sqrt{\frac{2\pi}{x \, |\varphi''(c)|}} \; \sum_{k=0}^\infty a_k x^{-k} , \qquad a_0 = g(c) , \quad a_1 = iA . $$ {#eq:sdpt-stationary}
Ở đây $A$ là số trong @eq:sdpt-correction.
:::

::: proof
*Biến mới.* Theo công thức Taylor với phần dư dạng tích phân,
$$ \varphi(t) - \varphi(c) = \frac{\sigma}{2} (t - c)^2 \, \psi(t) , \qquad \psi(t) = 2\sigma \int_0^1 (1 - s) \, \varphi'' \big( c + s(t - c) \big) \, ds . $$
Hàm $\psi$ trơn, và $\psi(c) = |\varphi''(c)| > 0$. Vậy $y(t) = (t - c) \sqrt{\psi(t)}$ trơn ở gần $c$, với $\varphi = \varphi(c) + \frac{\sigma y^2}2$ và $y'(c) = \sqrt{|\varphi''(c)|} > 0$. Gọi $J$ là một khoảng compact chứa $c$ ở phần trong, mà trên đó $y$ được xác định và $y' > 0$.

*Hai phần.* Gọi $\chi$ là một hàm trơn với $0 \le \chi \le 1$, bằng 1 ở gần $c$ và bằng 0 ở ngoài một tập con compact của phần trong của $J$ (@exr:tay-bump). Khi đó $g = \chi g + (1 - \chi) g$. Trên giá của $(1 - \chi) g$, hàm $\varphi'$ không có không điểm. Vậy theo phần 2 của @prop:sdpt-endpoints, phần này của tích phân là $O(x^{-N})$ với mỗi $N$. Trong phần còn lại, ta đổi biến $y = y(t)$. Với
$$ h(y) = \frac{\chi(t) g(t)}{y'(t)} , \qquad \text{và } h(y) = 0 \text{ với } y \notin y(J) , $$ {#eq:sdpt-h}
hàm $h$ trơn với giá compact (@thm:inverse-function, @rem:inv-ck), và
$$ \int \chi g \, e^{ix\varphi} \, dt = e^{ix\varphi(c)} \int_{-\infty}^\infty h(y) \, e^{i\sigma x y^2/2} \, dy . $$
@lem:sdpt-quadratic cho khai triển với $a_k = \sqrt{|\varphi''(c)|} \, \frac{1}{k!} \big( \frac{i\sigma}2 \big)^k h^{(2k)}(0)$. Vì $h(0) = g(c)/\sqrt{|\varphi''(c)|}$, ta được $a_0 = g(c)$.

*Số $a_1$.* Ta có $a_1 = i\sigma A'$ với $A' = \frac12 \sqrt{|\varphi''(c)|} \, h''(0)$. Cho $\sigma = 1$. Trên $J$, hàm $\varphi$ nhỏ nhất tại $c$, và cùng phép đổi biến đó trong một tích phân thực cho
$$ \int_J \chi g \, e^{-x\varphi} \, dt = e^{-x\varphi(c)} \int_{-\infty}^\infty h(y) \, e^{-xy^2/2} \, dy = e^{-x\varphi(c)} \sqrt{\frac{2\pi}{x}} \Big( h(0) + \frac{h''(0)}{2x} + O \Big( \frac1{x^2} \Big) \Big) , $$
theo @cor:sdpt-interior cho hàm $\frac{y^2}2$. Ta cũng dùng hệ quả này cho vế trái. Các hệ số của một khai triển là duy nhất (@prop:asxp-unique), nên $A' = A$. Nếu $\sigma = -1$ thì $-\varphi$ có cùng $y$ và cùng $h$. Vậy $A' = A(-\varphi) = -A(\varphi)$, và ta lại có $a_1 = i\sigma A' = iA$.
:::

Công thức này khớp với một quy tắc hình thức: thay $x$ bằng $-ix$ trong @eq:sdpt-interior. Khi đó $\frac Ax$ trở thành $\frac{iA}{x}$, và $(-i\varphi_2)^{-1/2}$ trở thành $e^{i\sigma\pi/4} |\varphi_2|^{-1/2}$. Số số hạng có được phụ thuộc vào độ trơn. Để có sai số $O(x^{-N})$ trong biểu thức trong ngoặc, chỉ cần $g$ có $2N + 2$ đạo hàm liên tục và $\varphi$ có $2N + 5$ đạo hàm liên tục. Nếu $\varphi'$ có nhiều không điểm đơn trong giá của $g$, ta tách $g$ thành các phần, mỗi phần ứng với một không điểm, và các số hạng cộng lại với nhau.

## Điểm dừng tại một đầu mút

::: corollary cor:sdpt-half (Một nửa điểm dừng) {lean="none: dựa trên các tích phân Fresnel, chưa có trong Mathlib"}
Cho $\varphi$ là hàm thực và $g$ là hàm phức, cả hai đều trơn trên $[c, b]$. Giả sử $\varphi'(c) = 0$, $\varphi''(c) \ne 0$ có dấu $\sigma$, và $\varphi' \ne 0$ trên $(c, b]$. Khi đó, khi $x \to +\infty$,
$$ \int_c^b g \, e^{ix\varphi} \, dt = \frac12 \, e^{ix\varphi(c) + i\sigma\pi/4} \sqrt{\frac{2\pi}{x \, |\varphi''(c)|}} \; g(c) + O \Big( \frac1x \Big) . $$ {#eq:sdpt-half}
Điều này cũng đúng với $\int_b^c$, trong đó $b < c$, nếu $\varphi' \ne 0$ trên $[b, c)$.
:::

::: proof
Phép thế $t \mapsto 2c - t$ đưa trường hợp thứ hai về trường hợp thứ nhất. Ở gần $c$, dấu của $\varphi'(t)$ là $\sigma$ với $t > c$, nên $\sigma\varphi' > 0$ trên $(c, b]$. Vậy hàm $\psi$ của chứng minh trước dương trên $[c, b]$, và $y = (t - c) \sqrt{\psi(t)} = \sqrt{2\sigma(\varphi - \varphi(c))}$ trơn trên $[c, b]$ với $y'(c) > 0$ và $y' = \frac{\sigma\varphi'}{y} > 0$ trên $(c, b]$. Đặt $Y = y(b)$ và $h(y) = \frac{g(t)}{y'(t)}$ trên $[0, Y]$. Khi đó $h(y) = h(0) + y \, k(y)$ với một hàm trơn $k$, và
$$ \int_c^b g \, e^{ix(\varphi - \varphi(c))} \, dt = h(0) \int_0^Y e^{i\sigma x y^2/2} \, dy + \int_0^Y k(y) \, y \, e^{i\sigma x y^2/2} \, dy . $$
Vì $y \, e^{i\sigma xy^2/2} = \frac{1}{i\sigma x} \big( e^{i\sigma xy^2/2} \big)'$, tích phân cuối có môđun không vượt quá $\frac1x \big( |k(0)| + |k(Y)| + \int_0^Y |k'| \, dy \big)$. Trong tích phân thứ nhất, ta thay cận trên $Y$ bằng $\infty$. Tích phân từng phần cho
$$ \Big| \int_Y^\infty e^{i\sigma xy^2/2} \, dy \Big| = \Big| \Big[ \frac{e^{i\sigma x y^2/2}}{i\sigma xy} \Big]_Y^\infty + \int_Y^\infty \frac{e^{i\sigma x y^2/2}}{i\sigma xy^2} \, dy \Big| \le \frac{2}{xY} . $$
Theo các tích phân Fresnel (@prop:res-fresnel) và phép thế $y = r \sqrt{2/x}$, ta có $\int_0^\infty e^{i\sigma xy^2/2} \, dy = \frac12 \sqrt{\frac{2\pi}{x}} \, e^{i\sigma\pi/4}$. Với $h(0) = g(c)/\sqrt{|\varphi''(c)|}$, đây là @eq:sdpt-half.
:::

::: example ex:sdpt-fresnel (Một tích phân Fresnel)
Đối với $\int_0^1 \cos(100 t^2) \, dt$, ta lấy $x = 100$, $\varphi(t) = t^2$ và $g = 1$, rồi lấy phần thực. @cor:sdpt-half cho $\frac12 \sqrt{\frac{2\pi}{200}} \cos\frac\pi4 = 0.0626657$. Tích phân là $0.0601125$. Sai số có cỡ $\frac1x$ và đến từ đầu mút 1. Ở đây $\int_0^1 = \int_0^\infty - \int_1^\infty$, và một lần tích phân từng phần cho
$$ -\int_1^\infty e^{ixt^2} \, dt = \frac{e^{ix}}{2ix} + O \Big( \frac{1}{x^2} \Big) \qquad \text{với phần thực } \frac{\sin x}{2x} + O \Big( \frac{1}{x^2} \Big) . $$
Với $x = 100$, số hạng thêm vào là $\frac{\sin 100}{200} = -0.0025318$, và tổng là $0.0601339$.
:::

::: pitfall pit:sdpt-order (Các đầu mút có thể lớn hơn một số hạng hiệu chỉnh)
Trong @thm:sdpt-stationary, các số hạng hiệu chỉnh có độ lớn tương đối $\frac1x$. Điều này cần một hàm $g$ bằng 0 ở gần các đầu mút. Trên một khoảng mà $g$ khác 0 ở hai đầu, các đầu mút cho các số hạng có độ lớn tương đối $\frac{1}{\sqrt x}$. Các số hạng này lớn hơn số hạng hiệu chỉnh $\frac{iA}x$. Vậy trước hết hãy cộng các số hạng của @eq:sdpt-endpoints.
:::

::: check chk:sdpt-stationary
1. Tích phân $\int_0^1 e^{ixt} \, dt$ có cỡ nào, và tích phân $\int_{-1}^1 e^{ixt^2} \, dt$ có cỡ nào?
2. Tìm số hạng chính của $\int_{-\infty}^\infty g(t) \, e^{ix \cos t} \, dt$ nếu $g$ trơn với giá nằm trong $(-1, 1)$.
3. Chứng minh của @lem:sdpt-quadratic dùng tính trơn của $h$ ở chỗ nào?
:::
