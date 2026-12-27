---
title: "Lời giải"
source: content/N24-integral-equations/07-singular-equations/solutions.md
source_hash: "de199573"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:siec-opening
1. Tử số $At + C$ phải bằng 0 tại $t = -1$, nên $C = A = -2\alpha U$. Nghiệm là $-2\alpha U \sqrt{\frac{1 + x}{1 - x}}$. Tích phân của nghiệm này là $\pi C = -2\pi\alpha U$, nên hệ số lực nâng là $-2\pi\alpha$.
2. Chỉ khi $A = C = 0$, vì cả $C = -A$ lẫn $C = A$ đều cần thiết. Đây không phải là một nghiệm khi $\alpha U \ne 0$.
3. Theo biến $\frac xh$, nhân $\frac{dt}{x - t}$ không thay đổi. Vậy $\gamma$ là cùng một hàm của $\frac xh$. Lưu số được nhân với $h$. Bề rộng $2h$ trong định nghĩa của $C_L$ khử thừa số này, và $C_L = 2\pi\alpha$ như trước.
:::

::: answer chk:siec-constant
1. Với mọi $a \ne \pm 1$, vì $b = 1$ và điều kiện là $a^2 \ne 1$.
2. Ta có $S\tau = \tau$, nên $\varphi = \frac{\tau}{1 + i} = \frac{1 - i}{2} \, \tau$.
3. Nếu $aI + bS = \lambda I + K$ với một toán tử compact $K$, thì $S - \frac{\lambda - a}{b} I$ là compact. Nhưng $S$ tác động như phép nhân với 1 trên một không gian vô hạn chiều, và như phép nhân với $-1$ trên một không gian vô hạn chiều khác. Trên ít nhất một trong hai không gian ấy, $S - cI$ là một bội của toán tử đồng nhất với một thừa số khác 0, và một toán tử như thế không compact.
:::

::: answer chk:siec-regularizer
1. Hoán tử này bằng 0, vì một số giao hoán với $S$.
2. Ở đây $a^2 - b^2 = -t^2$, nên $B\varphi = -\frac{1}{t^2} (-tS\varphi) = \frac1t S\varphi$. Theo @eq:siec-commutator-t, ta có $S(t\psi) = tS\psi + 2\psi_{-1}$. Với $\psi = S\varphi$ và $\psi_{-1} = -\varphi_{-1}$, điều này cho $BA\varphi = \frac1t S(tS\varphi) = \varphi - \frac{2\varphi_{-1}}{t}$.
3. Hàm $e = \frac{1}{a^2 - b^2}$ phải bị chặn, để $B$ là một toán tử bị chặn. Hàm này cũng phải liên tục, để $[e, S]$ là compact. Vì $a^2 - b^2$ liên tục trên đường cong kín, cả hai điều đều đúng nếu hàm này không có không điểm.
:::

::: answer chk:siec-solvability
1. Ta có điều kiện $\int_\Gamma f(t) \psi(t) \, dt = 0$ với mỗi $\psi \in L^2(\Gamma)$ thỏa mãn $\psi(t) + \int_\Gamma k(\tau, t) \psi(\tau) \, d\tau = 0$.
2. Số hạng thứ nhất có các lũy thừa $t^n$ với $n \ge 0$, và số hạng thứ hai có các lũy thừa với $n \le -3$. Vậy $f_{-1} = f_{-2} = 0$ là điều kiện cần, và cũng là điều kiện đủ.
3. Ta có $\dim \ker A = 2 + 1 = 3$. Vậy có ba hằng số tự do, và $f$ thỏa mãn một điều kiện.
:::

::: answer chk:siec-interval
1. Các nghiệm là $\varphi(x) = \frac{T_4(x) + C}{\sqrt{1 - x^2}}$ với $C$ tùy ý.
2. Điều kiện @eq:siec-both-ends là $\int_{-1}^1 \frac{t + c}{\sqrt{1 - t^2}} \, dt = \pi c = 0$. Vậy chỉ với $c = 0$.
3. Hàm $\sqrt{1 - t^2}$ không phải là một bội của $\frac{1}{\sqrt{1 - t^2}}$, nên không thuộc hạt nhân. Hạt nhân chỉ nói rằng mọi nghiệm của $T\varphi = -x$ trong $\mathcal{L}$ là $\sqrt{1 - x^2} + \frac{C}{\sqrt{1 - x^2}}$. Khai triển $\sqrt{1 - t^2} = \frac{T_0 - T_2}{2\sqrt{1 - t^2}}$ cho $-\frac12 U_1 = -x$, đúng như phải có.
:::

::: answer chk:siec-logarithm
1. Nghiệm là $\varphi(t) = \frac{3 \, T_3(t)}{\sqrt{1 - t^2}}$. Độ dài là 2, nên đây là nghiệm duy nhất.
2. Khoảng này có độ dài 4, với $c = 2$ và $h = 2$. Với $x = 2 + 2u$, ta được $f = 2p + q + 2pT_1(u)$. Vậy điều kiện là $f_0 = 2p + q = 0$.
3. Toán tử $L$ biến $\frac{T_n}{\sqrt{1 - t^2}}$ thành $\frac1n T_n$, chứ không biến $T_n$ thành $\frac1n T_n$. Hai hàm này khác nhau. Công thức là một đẳng thức $L(wT_n) = \frac1n T_n$ với trọng $w = \frac{1}{\sqrt{1 - t^2}}$.
:::

::: answer chk:siec-hypersingular
1. Ta có $x\sqrt{1 - x^2} = \frac12 \sqrt{1 - x^2} \, U_1(x)$, nên kết quả là $\frac12 \cdot (-2) \, U_1(x) = -2x$.
2. Câu trả lời là “không”. Đạo hàm nhảy từ 1 đến $-1$ tại 0, nên không liên tục Hölder ở đó. Với $x = 0$, ta có $\int_{|t| > \varepsilon} \frac{1 - |t|}{t^2} \, dt - \frac2\varepsilon = -2 + 2\log\varepsilon$, và biểu thức này không có giới hạn.
3. Theo @eq:siec-hypersingular và phần 1, $\delta(x) = \frac1\kappa \sqrt{1 - x^2} \, \big( p_0 + \frac{p_1}{2} x \big)$. Hàm này không bao giờ âm khi và chỉ khi $|p_1| \le 2p_0$. Vậy chính áp suất có thể âm ở một đầu mút, khi $p_0 < |p_1| \le 2p_0$, mà vết nứt vẫn mở.
:::

## Bài tập

::: solution exr:siec-second-kind
1. Ta có $S\tau = \tau$. Vậy $\varphi = c\tau$ cho $3c = 1$, và $\varphi = \frac\tau3$. Theo @thm:siec-constant, đây là nghiệm duy nhất, vì $1 \ne 4$.
2. Ta có $\operatorname{Re} \tau = \frac12 \big( \tau + \frac1\tau \big)$, và $S\frac1\tau = -\frac1\tau$. Trên $\tau$, toán tử là phép nhân với 3, và trên $\frac1\tau$, toán tử là phép nhân với $-1$. Vậy $\varphi = \frac\tau6 - \frac{1}{2\tau}$.
3. Với $b \ne \pm 1$. Các hàm $\tau^n$ trực giao trong $L^2(\Gamma)$. Toán tử $I + bS$ nhân các hàm này với $1 + b$ khi $n \ge 0$ và với $1 - b$ khi $n < 0$. Vậy nghịch đảo có chuẩn $\max \big( \frac{1}{|1 + b|}, \frac{1}{|1 - b|} \big)$.
:::

::: solution exr:siec-excluded
1. Đây là phần 2 của @thm:siec-constant với $a = b = 1$. Vì $S\tau = \tau$, phương trình có nghiệm: $\varphi = \frac\tau2 + \psi$ với $S\psi = -\psi$. Viết theo chuỗi Fourier, $\psi = \sum_{n < 0} \psi_n \tau^n$ với $\sum |\psi_n|^2 < \infty$. Nghiệm có vô hạn hằng số tự do.
2. Ta có $S\frac1\tau = -\frac1\tau \neq \frac1\tau$, nên điều kiện $Sf = f$ không được thỏa mãn. Ta cũng thấy điều này một cách trực tiếp: $\varphi + S\varphi = 2P_+\varphi$ không có lũy thừa $\tau^n$ nào với $n < 0$.
3. Toán tử $(1 + \delta)I + S$ nhân $\tau$ với $2 + \delta$ và nhân $\frac1\tau$ với $\delta$. Vậy $\varphi = \frac{\tau}{2 + \delta} + \frac{\varepsilon}{\delta\tau}$. Khi $\delta \to 0$, số hạng thứ hai tăng không bị chặn. Nếu $\frac\varepsilon\tau$ là một sai số trong dữ kiện $f = \tau$, thì nghiệm là vô dụng khi $\delta$ nhỏ hơn nhiều so với $\varepsilon$.
:::

::: solution exr:siec-first-density
1. Theo @eq:siec-two-integrals, cách thứ nhất cho $\frac1\pi \int_{-1}^1 \frac{dt}{\sqrt{1 - t^2}} + x \cdot 0 = 1$. Cách thứ hai cho $T \big( \frac{T_1}{\sqrt{1 - t^2}} \big) = U_0 = 1$.
2. Ta có $t^2 = \frac12 (T_0 + T_2)$, nên biến đổi là $\frac12 U_1 = x$. Ta cũng có $t^3 = \frac14 (3T_1 + T_3)$, nên biến đổi là $\frac14 (3U_0 + U_2) = \frac14 (3 + 4x^2 - 1) = x^2 + \frac12$.
3. Theo phần 2 và phần 1, $T \big( \frac{t^3 - t/2}{\sqrt{1 - t^2}} \big) = x^2$. Theo phần 1 của @thm:siec-finite-hilbert, mọi nghiệm trong $\mathcal{L}$ là
$$ \varphi(x) = \frac{x^3 - \frac12 x + C}{\sqrt{1 - x^2}} , \qquad C \in \mathbb{C} . $$
:::

::: solution exr:siec-constant-density
1. Với $\varepsilon$ nhỏ,
$$ \int_{-1}^{x - \varepsilon} \frac{dt}{t - x} + \int_{x + \varepsilon}^1 \frac{dt}{t - x} = \log\frac{\varepsilon}{1 + x} + \log\frac{1 - x}{\varepsilon} = \log\frac{1 - x}{1 + x} . $$
Vậy $(T1)(x) = \frac1\pi \log\frac{1 - x}{1 + x}$. Hàm này tiến tới $+\infty$ khi $x \to -1$ và tới $-\infty$ khi $x \to 1$, như một lôgarit. Mật độ 1 không tiến tới 0 ở các đầu mút, và đây là lôgarit trong phần 2 của @prop:plem-ends.
2. Ta có $\lVert 1 \rVert_{\mathcal{L}}^2 = \int_{-1}^1 \sqrt{1 - t^2} \, dt = \frac\pi2$ và $\int_{-1}^1 1 \, dt = 2$. Vậy @eq:siec-hilbert-norm nói rằng $\lVert T1 \rVert_{\mathcal{L}}^2 = \frac\pi2 - \frac4\pi$. Sau khi nhân với $\pi^2$,
$$ \int_{-1}^1 \Big( \log\frac{1 - x}{1 + x} \Big)^2 \sqrt{1 - x^2} \, dx = \frac{\pi^3}{2} - 4\pi = 2.936768 . $$
Một công thức cầu phương cho cùng con số này.
:::

::: solution exr:siec-hilbert-kernel
1. Giá trị trung bình của $\sin 2s$ bằng 0. Theo @eq:siec-hilbert-fourier, $\mathcal{H}\cos 2s = -\sin 2s$. Vậy $\varphi(s) = -\cos 2s + c$ với một hằng số $c$ tùy ý, và theo @ex:siec-hilbert-equation, không có nghiệm nào khác trong $L^2(-\pi, \pi)$.
2. Hàm $\sin^2 s = \frac12 - \frac12 \cos 2s$ có giá trị trung bình $\frac12 \ne 0$. Vậy không có nghiệm. Hàm $\sin^2 s - \frac12 = -\frac12 \cos 2s$ có giá trị trung bình 0. Từ $\mathcal{H}\sin 2s = \cos 2s$, ta được $\varphi(s) = -\frac12 \sin 2s + c$.
3. Đặt $\varphi = p\cos 2s + q\sin 2s$. Khi đó $\varphi + \mathcal{H}\varphi = (p + q)\cos 2s + (q - p)\sin 2s$. Vậy $q = \frac12$, $p = -\frac12$, và $\varphi(s) = \frac12 (\sin 2s - \cos 2s)$. Trên các hàm $e^{ins}$, toán tử $I + \mathcal{H}$ là phép nhân với $1 \pm i$ khi $n \ne 0$ và với 1 khi $n = 0$. Không số nào trong các số này bằng 0, nên đây là nghiệm duy nhất.
:::

::: solution exr:siec-commutator-powers
1. Theo @eq:siec-commutator-kernel, nhân là $\frac{t - \tau}{\pi i(\tau - t)} = -\frac{1}{\pi i}$. Vậy
$$ [\tau, S]\varphi = -\frac{1}{\pi i} \int_\Gamma \varphi(\tau) \, d\tau . $$
Đây là một hằng số. Trên đường tròn đơn vị, $\int_\Gamma \varphi \, d\tau = 2\pi i\varphi_{-1}$, nên hằng số này là $-2\varphi_{-1}$ như trong @eq:siec-commutator-t.
2. Ta có $\frac{t^m - \tau^m}{\tau - t} = -\sum_{j=0}^{m-1} t^j \tau^{m-1-j}$. Vậy
$$ [a, S]\varphi = -\frac{1}{\pi i} \sum_{j=0}^{m-1} t^j \int_\Gamma \tau^{m-1-j} \varphi(\tau) \, d\tau . $$
Kết quả là một đa thức theo $t$ có bậc nhỏ hơn $m$, nên số chiều không vượt quá $m$. Trên đường tròn đơn vị, tích phân bằng $2\pi i\varphi_{j-m}$, và $[a, S]\varphi = -2\sum_{j=0}^{m-1} \varphi_{j-m} t^j$. Các số $\varphi_{-m}, \ldots, \varphi_{-1}$ là tùy ý. Vậy ảnh là không gian mọi đa thức có bậc nhỏ hơn $m$, và số chiều của ảnh là $m$.
3. Ta có $\frac1t - \frac1\tau = \frac{\tau - t}{t\tau}$, nên nhân là $\frac{1}{\pi i \, t\tau}$. Do đó $[a, S]\varphi = \frac{1}{\pi i t} \int_\Gamma \frac{\varphi(\tau)}{\tau} \, d\tau$. Đây là một bội của $\frac1t$, và trên đường tròn đơn vị, nó là $\frac{2\varphi_0}{t}$.
:::

::: solution exr:siec-two-regularizers
1. Cho $B_1$ và $B_2$ là các toán tử chính quy hóa. Khi đó
$$ B_1 - B_2 = B_1(I - AB_2) + (B_1A - I)B_2 . $$
Cả hai số hạng đều là tích của một toán tử bị chặn và một toán tử compact, nên đều là compact (@prop:fred-ideal).
2. Các toán tử $(B + K)A - I = (BA - I) + KA$ và $A(B + K) - I = (AB - I) + AK$ là compact.
3. Công thức trong phần 1 với $B_1 = B'$ và $B_2 = B$ chỉ dùng tính compact của $I - AB$ và $B'A - I$. Vậy $B' - B$ là compact, và theo phần 2, $B'$ là một toán tử chính quy hóa.
4. Định nghĩa là đối xứng theo $A$ và $B$, nên $A$ là một toán tử chính quy hóa của $B$, và $B$ là một toán tử Fredholm. Theo @thm:fred-index-stable, $BA = I + (BA - I)$ có cùng chỉ số với $I$, và chỉ số này bằng 0. Vậy $\operatorname{ind} B + \operatorname{ind} A = 0$. Với toán tử thứ nhất của ví dụ, $\operatorname{ind} A = 1$ và $B = \frac{1}{4t} \big( (1 + t)I - (1 - t)S \big)$. Phép nhân với $\frac{1}{4t}$ khả nghịch, nên $B$ có cùng chỉ số với $(1 + t)I - (1 - t)S$. Đây là toán tử thứ hai, và chỉ số của nó là $-1$.
:::

::: solution exr:siec-one-end
1. Với $f = 1$, ta cần $T \big( \sqrt{\frac{1 + t}{1 - t}} \big) = T \big( \frac{1 + t}{\sqrt{1 - t^2}} \big) = U_{-1} + U_0 = 1$. Vậy $\varphi_1(x) = -\sqrt{\frac{1 - x}{1 + x}}$.
2. Cũng như vậy, $T \big( \sqrt{\frac{1 - t}{1 + t}} \big) = -1$, và @eq:siec-bounded-left cho $\varphi_2(x) = \sqrt{\frac{1 + x}{1 - x}}$. Mọi nghiệm có dạng $\frac{x + C}{\sqrt{1 - x^2}}$, với $C = -1$ và $C = 1$ trong hai trường hợp. Tích phân bằng $\pi C$, nên nghiệm có tích phân bằng 0 là $\frac{x}{\sqrt{1 - x^2}}$.
3. Theo phần 3 của @exr:siec-first-density, các nghiệm là $\frac{x^3 - \frac12 x + C}{\sqrt{1 - x^2}}$, và tử số phải bằng 0 tại $x = 1$. Vậy $C = -\frac12$, và $x^3 - \frac12 x - \frac12 = (x - 1) \big( x^2 + x + \frac12 \big)$. Do đó
$$ \varphi_1(x) = -\sqrt{\frac{1 - x}{1 + x}} \, \Big( x^2 + x + \frac12 \Big) . $$
4. Điều kiện @eq:siec-both-ends là $\int_{-1}^1 \frac{t^2 + c}{\sqrt{1 - t^2}} \, dt = \pi \big( \frac12 + c \big) = 0$, nên $c = -\frac12$. Các nghiệm với số $c$ này là $\frac{x^3 - x + C}{\sqrt{1 - x^2}}$. Với $C = 0$, ta được $\varphi(x) = -x\sqrt{1 - x^2}$. Kết quả này khớp với công thức thứ hai của @eq:siec-chebyshev với $n = 2$, vì $x^2 - \frac12 = \frac12 T_2$ và $x = \frac12 U_1$.
:::

::: solution exr:siec-lift
1. Trong @eq:siec-wing-lift, đặt $t = \cos\theta$. Khi đó $\sqrt{\frac{1 + t}{1 - t}} \, dt$ trở thành $(1 + \cos\theta) \, d\theta$ trên $(0, \pi)$, và
$$ C_L = 2\int_0^\pi (1 + \cos\theta) \Big( \alpha - \sum_{n \ge 0} c_n \cos n\theta \Big) d\theta = 2\pi \Big( \alpha - c_0 - \frac{c_1}{2} \Big) . $$
2. Ta có $w'(x) = \beta(1 - 3x^2) = \beta \big( {-\frac12} - \frac32 T_2(x) \big)$. Vậy $c_0 = -\frac\beta2$, $c_1 = 0$, và $C_L = 2\pi \big( \alpha + \frac\beta2 \big)$. Nghiệm bị chặn ở cả hai mép nếu @eq:siec-both-ends đúng với $f = -2U(\alpha - w')$. Điều này có nghĩa là $\alpha - c_0 = 0$, nên $\alpha = -\frac\beta2$. Với góc này, lực nâng bằng 0. Khi đó vế phải của @eq:siec-wing là $-3\beta U \, T_2$, nên $\gamma(x) = 6\beta U x \sqrt{1 - x^2}$. Với $\beta > 0$, nửa sau của cánh đẩy lên, và nửa trước đẩy xuống.
3. Với $\gamma_1 = 2\alpha U \frac{1 - x}{\sqrt{1 - x^2}}$, ta có $\int x\gamma_1 \, dx = 2\alpha U \int_0^\pi (\cos\theta - \cos^2\theta) \, d\theta = -\pi\alpha U$. Lưu số là $2\pi\alpha U$. Vậy $x_* = -\frac12$.
4. Nghiệm của @eq:siec-wing với điều kiện ở mép sau phụ thuộc tuyến tính vào vế phải. Vậy $\gamma = \gamma_1 + \gamma_w$, trong đó $\gamma_1$ là nghiệm cho tấm phẳng với góc $\alpha$, còn $\gamma_w$ ứng với $\alpha = 0$ và không phụ thuộc vào $\alpha$. Theo phần 3, $\int \big( x + \frac12 \big) \gamma_1 \, dx = 0$, và chỉ còn lại $\int \big( x + \frac12 \big) \gamma_w \, dx$.
:::

::: solution exr:siec-log-outside
1. Cả hai vế đều là hàm chẵn của $x$, nên ta cho $x > 1$. Ta có thể lấy đạo hàm dưới dấu tích phân. Theo @eq:plem-inverse-root, tích phân $\int_{-1}^1 \frac{1}{\sqrt{1 - t^2}} \frac{dt}{t - x}$ bằng $2\pi i \cdot \frac{i}{2\sqrt{x^2 - 1}} = -\frac{\pi}{\sqrt{x^2 - 1}}$. Vậy đạo hàm của vế trái là $-\frac{1}{\sqrt{x^2 - 1}}$, và đây là đạo hàm của $-\log \big( x + \sqrt{x^2 - 1} \big)$. Do đó hai vế khác nhau một hằng số. Khi $x \to \infty$, ta có $\log|x - t| = \log x + O(\frac1x)$, nên vế trái là $-\log x + O(\frac1x)$. Vế phải là $\log 2 - \log(2x) + o(1) = -\log x + o(1)$. Vậy hằng số này bằng 0.
2. Với $x = 1 + d$, ta có $x + \sqrt{x^2 - 1} = 1 + \sqrt{2d} + O(d)$. Vậy thế vị là $\log 2 - \sqrt{2d} + O(d)$. Trên dải, thế vị là hằng số. Ở ngoài dải, thế vị giảm với hệ số góc vô hạn tại đầu mút, và ở đó điện trường là vô hạn.
3. Đẳng thức $x + \sqrt{x^2 - 1} = 2$ cho $x^2 - 1 = (2 - x)^2$, nên $x = \frac54$. Elip có các bán trục $a = \frac54$ và $b = \sqrt{a^2 - 1} = \frac34$. Theo @eq:layr-ellipse-capacity, dung lượng của elip này là $\frac{a + b}{2} = 1$. Với $z$ phức, thế vị là $\log 2 - \log|z + \sqrt{z^2 - 1}|$, và tập $|z + \sqrt{z^2 - 1}| = R$ là elip có các tiêu điểm $\pm 1$ và có $a + b = R$. Vậy elip này là tập các điểm mà tại đó thế vị bằng 0. Nếu ta chuyển điện tích từ dải ra elip này, sao cho thế vị ở ngoài không đổi, thì elip mang mật độ cân bằng của nó, với hằng số bằng 0. Theo @eq:layr-capacity, điều này có nghĩa là dung lượng bằng 1.
:::

::: solution exr:siec-capacity
1. Dung lượng tiến tới $\frac h2$. Độ dài là $\ell = 2h$, nên giới hạn này là $\frac\ell4$, như trong @eq:siec-interval-capacity. Dung lượng bằng 1 khi $\ell = 4$.
2. Phần tử độ dài là $ds = \sqrt{a^2\sin^2 t + b^2\cos^2 t} \, dt$. Vậy điện tích $\psi_0 \, ds$ là $\frac{dt}{2\pi}$, trên nửa trên ($0 < t < \pi$) cũng như trên nửa dưới. Với $|dx| = a\sin t \, dt = \sqrt{a^2 - x^2} \, dt$, hai nửa cộng lại cho mật độ
$$ 2 \cdot \frac{1}{2\pi\sqrt{a^2 - x^2}} = \frac{1}{\pi\sqrt{a^2 - x^2}} . $$
Mật độ này không phụ thuộc vào $b$, và nó là mật độ cân bằng của khoảng $[-a, a]$.
3. Ở đây $a = 2$, và dung lượng là $\frac{2 + b}{2} = 1 + \frac b2 \ne 1$. Vậy $S_0\psi = 1$ có đúng một nghiệm, với mỗi $b > 0$. Với $V = -\frac{1}{2\pi} \log \big( 1 + \frac b2 \big)$, nghiệm là $\psi = \frac{\psi_0}{V}$. Tổng điện tích của nghiệm là $\frac1V = -\frac{2\pi}{\log(1 + b/2)}$, tức là xấp xỉ $-\frac{4\pi}{b}$ khi $b$ nhỏ. Phương trình của dải mỏng có đúng một nghiệm với mỗi vế phải, nhưng gần với một phương trình không có tính chất này, và nghiệm của nó lớn.
:::

::: solution exr:siec-finite-end
1. Viết $\varphi(t) = \varphi(0) + \varphi'(0) t + g(t)$ với $|g(t)| \le Mt^{1 + \alpha}$. Khi đó
$$ \int_\varepsilon^1 \frac{\varphi(t)}{t^2} \, dt = \varphi(0) \Big( \frac1\varepsilon - 1 \Big) - \varphi'(0) \log\varepsilon + \int_\varepsilon^1 \frac{g(t)}{t^2} \, dt . $$
Tích phân cuối hội tụ. Vậy phần hữu hạn là $-\varphi(0) + \int_0^1 \frac{g(t)}{t^2} \, dt$. Với $\varphi = 1$ và với $\varphi = 1 + t$, ta có $g = 0$, và cả hai phần hữu hạn đều bằng $-1$.
2. Với $\varphi = 1$, tích phân mới là $\frac12 \int_0^{1/2} \frac{du}{u^2}$. Ta có $\frac12 \int_\varepsilon^{1/2} \frac{du}{u^2} = \frac{1}{2\varepsilon} - 1$, và phần hữu hạn của tích phân này là $-1$ như trước. Với $\varphi(t) = t$, giá trị cũ là phần hữu hạn của $\int_0^1 \frac{dt}{t}$, và phần này bằng 0. Tích phân mới là $\int_0^{1/2} \frac{du}{u}$ với $\int_\varepsilon^{1/2} \frac{du}{u} = -\log 2 - \log\varepsilon$, nên phần hữu hạn của nó là $-\log 2$. Lôgarit phụ thuộc vào đơn vị độ dài, và quy tắc đổi biến thông thường là sai.
3. Hai phần hữu hạn có các số hạng $-\frac{\varphi(0)}{\varepsilon} + \varphi'(0) \log\varepsilon$ và $-\frac{\varphi(0)}{\varepsilon} - \varphi'(0) \log\varepsilon$, vì đạo hàm của $\varphi(-t)$ tại 0 là $-\varphi'(0)$. Trong tổng, các lôgarit triệt tiêu, và chỉ còn lại $-\frac{2\varphi(0)}{\varepsilon}$. Đây là @eq:siec-finite-part. Vậy tại một điểm trong, đơn vị độ dài không có ảnh hưởng.
:::

::: solution exr:siec-not-onto
1. Với $\varphi \in L^2(-1, 1)$, gọi $\tilde\varphi$ là hàm trên $\mathbb{R}$ trùng với $\varphi$ trên $(-1, 1)$ và bằng 0 ở ngoài $(-1, 1)$. Với các hàm Lipschitz $\varphi$ bằng 0 ở gần $\pm 1$, hàm $T\varphi$ là hạn chế của $iS\tilde\varphi$ trên $(-1, 1)$. Theo phần 2 của @prop:plem-line, $S$ là unita trên $L^2(\mathbb{R})$, nên $\lVert T\varphi \rVert \le \lVert \varphi \rVert$. Các hàm này trù mật trong $L^2(-1, 1)$, và $T$ liên tục từ $\mathcal{L}$ vào $\mathcal{L}$. Do đó cận này đúng với mọi $\varphi \in L^2(-1, 1)$.
2. Theo @thm:siec-finite-hilbert, hạt nhân trong $\mathcal{L}$ được sinh bởi $\frac{1}{\sqrt{1 - t^2}}$. Hàm này không thuộc $L^2(-1, 1)$, vì $\int_{-1}^1 \frac{dt}{1 - t^2}$ phân kỳ. Vậy $T$ là đơn ánh trên $L^2(-1, 1)$. Các nghiệm của $T\varphi = 1$ trong $\mathcal{L}$ là $\frac{t + C}{\sqrt{1 - t^2}}$. Bình phương $\frac{|t + C|^2}{1 - t^2}$ khả tích ở gần 1 chỉ khi $C = -1$, và khả tích ở gần $-1$ chỉ khi $C = 1$. Vậy không có nghiệm nào thuộc $L^2(-1, 1)$.
3. Theo phần 4 của @thm:siec-finite-hilbert, có một nghiệm bị chặn ở gần cả hai đầu mút. Nghiệm này liên tục Hölder địa phương, nên bị chặn và thuộc $L^2(-1, 1)$.
4. Đặt $\lambda(f) = \int_{-1}^1 \frac{f(t)}{\sqrt{1 - t^2}} \, dt$, và cho $g \in L^2(-1, 1)$ thỏa mãn $\int_{-1}^1 fg \, dt = 0$ với mỗi đa thức $f$ có $\lambda(f) = 0$. Với mỗi đa thức $p$, đa thức $p - \frac{\lambda(p)}{\pi}$ có tính chất này, vì $\lambda(1) = \pi$. Vậy với $\kappa = \frac1\pi \int_{-1}^1 g \, dt$,
$$ \int_{-1}^1 p \, g \, dt = \kappa \, \lambda(p) , \qquad \int_{-1}^1 p(t) \Big( g(t) - \frac{\kappa}{\sqrt{1 - t^2}} \Big) dt = 0 \quad \text{với mọi } p . $$
Hàm trong ngoặc khả tích, và mỗi hàm liên tục trên $[-1, 1]$ là giới hạn đều của các đa thức. Vậy hàm trong ngoặc bằng 0 hầu khắp nơi, và $g = \frac{\kappa}{\sqrt{1 - t^2}}$. Hàm này thuộc $L^2(-1, 1)$ chỉ khi $\kappa = 0$. Vậy $g = 0$, và các đa thức này trù mật theo @prop:hilb-perp-perp. Ảnh của $T$ chứa chúng và không chứa 1. Vậy ảnh trù mật và không đóng. Mà ảnh của một toán tử Fredholm thì đóng.
:::

::: solution exr:siec-power
1. Với $z \notin [-1, 1]$, số $\frac{z - 1}{z + 1}$ không thuộc $(-\infty, 0]$. Vậy với lũy thừa chính, $F$ chỉnh hình ở ngoài $[-1, 1]$, và $F(z) \to 1$ khi $|z| \to \infty$. Vì $\frac{z - 1}{z + 1} = 1 - \frac{2}{z + 1}$, phần ảo có cùng dấu với $\operatorname{Im} z$. Vậy các giới hạn từ phía trên (đây là phía bên trái) và từ phía dưới là $F^\pm = e^{\pm \pi i\mu} \rho$. Do đó $F^+ - F^- = 2i\sin(\pi\mu) \, \rho$. Gọi $\Phi$ là tích phân Cauchy của $\rho$. Hàm $F - 1 - 2i\sin(\pi\mu) \, \Phi$ không có bước nhảy trên $(-1, 1)$, và như trong @ex:plem-root, hàm này chỉnh hình trong mặt phẳng bỏ đi hai điểm $\pm 1$. Theo @prop:plem-ends, ở gần $\pm 1$, hàm này có cấp tăng không vượt quá cấp của $|z \mp 1|^{-|\mu|}$, sai khác một hằng số. Vì $|\mu| < 1$, các điểm kỳ dị là bỏ được. Hàm này tiến tới 0 ở vô cực, nên bằng 0. Vậy
$$ S\rho = \Phi^+ + \Phi^- = \frac{F^+ + F^- - 2}{2i\sin\pi\mu} = \frac{\cos(\pi\mu) \, \rho - 1}{i\sin\pi\mu} , $$
và $T = iS$ cho @eq:siec-power. Với $\mu = \frac14$ và $x = 0.3$, công thức cho $-0.557593$, và một công thức cầu phương tính giá trị chính cũng cho con số này.
2. Với $\varphi = C\rho$, ta được $\varphi + \lambda T\varphi = C\rho \, \big( 1 + \lambda\cot\pi\mu \big) - \frac{C\lambda}{\sin\pi\mu}$. Vậy ta cần $\lambda = -\tan\pi\mu$, tức là $\mu = -\frac1\pi \arctan\lambda$, và số này thuộc $(-\frac12, \frac12)$. Khi đó $C = -\frac{\sin\pi\mu}{\lambda} = \cos\pi\mu$. Nghiệm là
$$ \varphi(t) = \cos(\pi\mu) \, \Big( \frac{1 - t}{1 + t} \Big)^\mu , \qquad \lambda = -\tan\pi\mu . $$
3. Hàm tang có chu kỳ $\pi$. Vậy với $\mu' = \mu - 1$ khi $\mu > 0$ và $\mu' = \mu + 1$ khi $\mu < 0$, ta có $0 < |\mu'| < 1$, và $\cos(\pi\mu') \, \rho_{\mu'} = -\cos(\pi\mu) \, \rho_{\mu'}$ cũng là một nghiệm, trong đó $\rho_{\mu'} = \big( \frac{1 - t}{1 + t} \big)^{\mu'}$. Hiệu của hai nghiệm là $\cos(\pi\mu) \, (\rho + \rho_{\mu'})$. Với $\mu > 0$, ta có $\rho_{\mu'} = \rho \, \frac{1 + t}{1 - t}$, nên $\rho + \rho_{\mu'} = \frac{2\rho}{1 - t}$. Với $\mu < 0$, tổng này là $\frac{2\rho}{1 + t}$. Các hàm này là nghiệm của $\varphi + \lambda T\varphi = 0$.
4. Ở gần các đầu mút, các hàm này là lũy thừa của khoảng cách. Nghiệm thứ nhất có các số mũ $\pm\mu$ với $|\mu| < \frac12$, nên thuộc $L^2(-1, 1)$. Nghiệm thứ hai và nghiệm của phương trình thuần nhất có số mũ $-|\mu'| = |\mu| - 1 < -\frac12$ ở một đầu mút, nên không thuộc $L^2(-1, 1)$. Ở một đầu mút, nghiệm trong phần 2 tiến tới 0 như $d^{|\mu|}$, trong đó $d$ là khoảng cách, và ở đầu mút kia, nghiệm này tăng như $d^{-|\mu|}$. Số mũ phụ thuộc vào $\lambda$. Vậy dáng điệu ở các đầu mút không phải lúc nào cũng được mô tả bằng một căn bậc hai: điều đó là đặc thù của phương trình loại một, tức là giới hạn $|\lambda| \to \infty$.
:::

::: solution exr:siec-two-intervals
1. Hai khoảng có các tâm $\pm\frac{a + b}{2}$ và có nửa độ dài $h = \frac{b - a}{2}$. Ta đòi hỏi phương trình đúng tại các không điểm của $T_n$ trên cả hai khoảng. Với khoảng chứa điểm $x$, @prop:siec-log-chebyshev cho các tích phân. Với khoảng kia, ta dùng công thức $\int_{-1}^1 \frac{g(v)}{\sqrt{1 - v^2}} \, dv \approx \frac\pi n \sum_j g(v_j)$ với các không điểm $v_j$ của $T_n$. Đây là một hệ tuyến tính với $2n$ ẩn. Hàm `Pieces` của gói `examples/N24/singular` làm việc này. Với $n = 16$, hàm này cho

| $a$ | $b$ | $Q$ | $e^{-\pi/Q}$ | $\frac12 \sqrt{b^2 - a^2}$ |
|---|---|---|---|---|
| 1 | 2 | 21.84072596 | 0.8660254038 | 0.8660254038 |
| 0.5 | 1 | 3.75344908 | 0.4330127019 | 0.4330127019 |
| 1 | 3 | $-9.06472028$ | 1.4142135624 | 1.4142135624 |

Với một khoảng có độ dài $\ell$, ta có $Q = \frac{\pi}{\log(4/\ell)}$, và $e^{-\pi/Q} = \frac\ell4$ là dung lượng.

2. Bình phương của các dung lượng là $\frac34$, $\frac{3}{16}$ và 2. Công thức dự đoán là $c = \frac12 \sqrt{b^2 - a^2}$.
3. Cho $\varphi$ là hàm chẵn. Hai điểm $t$ và $-t$ cùng nhau cho $\log|x - t| + \log|x + t| = \log|x^2 - t^2|$. Với $s = t^2$ và $\chi(s) = \frac{\varphi(\sqrt s)}{2\sqrt s}$, phương trình với $f = 1$ trở thành
$$ -\frac1\pi \int_{a^2}^{b^2} \log|x^2 - s| \, \chi(s) \, ds = 1 \qquad (a^2 \le x^2 \le b^2) . $$
Vì $a > 0$, phép đổi biến là trơn, và $\chi$ vẫn có thể tăng như nghịch đảo của một căn bậc hai. Đây là phương trình Symm trên một khoảng có độ dài $\ell = b^2 - a^2$. Theo @thm:siec-symm, nghiệm của phương trình này có tích phân $\frac{\pi}{\log(4/\ell)}$, và $Q$ gấp đôi số này. Vậy $c = e^{-\pi/Q} = \big( \frac\ell4 \big)^{1/2} = \frac12 \sqrt{b^2 - a^2}$.
4. Nếu $\varphi(x)$ là nghiệm của phương trình với $f(x)$, thì $\varphi(-x)$ là nghiệm với $f(-x)$. Vậy phần chẵn của $\varphi$ ứng với phần chẵn của $f$, và phần lẻ ứng với phần lẻ.

*Các mật độ chẵn.* Theo phần 3, chúng là các nghiệm của phương trình Symm trên một khoảng có độ dài $b^2 - a^2$. Với $b^2 - a^2 \ne 4$, có đúng một nghiệm với mỗi hàm chẵn $f$ đang xét, và với $f = 0$, nghiệm này là 0. Với $b^2 - a^2 = 4$, hạt nhân có số chiều 1, và với $f = 1$ thì không có nghiệm.

*Các mật độ lẻ.* Phương trình là
$$ \frac1\pi \int_a^b \log\frac{x + t}{|x - t|} \, \varphi(t) \, dt = f(x) \qquad (a \le x \le b) . $$
Đạo hàm của nhân theo $x$ là $\frac{1}{x + t} + \frac{1}{t - x} = \frac{2t}{t^2 - x^2}$. Với $s = t^2$ và $\omega(s) = \varphi(\sqrt s)$, @eq:siec-log-derivative cho thấy rằng đạo hàm của vế trái tại $x$ là $\frac1\pi \operatorname{PV} \int_{a^2}^{b^2} \frac{\omega(s)}{s - x^2} \, ds$. Vậy với $f = 0$, @thm:siec-finite-hilbert trên khoảng $[a^2, b^2]$ cho $\omega(s) = C\omega_0(s)$ với $\omega_0(s) = \frac{1}{\sqrt{(s - a^2)(b^2 - s)}}$. Với mật độ này, vế trái của phương trình là một hằng số. Hằng số ấy bằng $C$ nhân với một số dương, vì $\frac{x + t}{|x - t|} > 1$. Vậy $C = 0$, và có nhiều nhất một nghiệm lẻ với mọi kích thước. Với $f(x) = x$, đạo hàm là 1, và $\omega(s) = \big( s - \frac{a^2 + b^2}{2} + C \big) \omega_0(s)$ cho đạo hàm này với mỗi $C$. Khi đó vế trái là $x$ cộng với một hằng số, và có một số $C$ làm cho hằng số này bằng 0. Vậy có một nghiệm lẻ với mọi kích thước.

Kết hợp lại: với $b^2 - a^2 \ne 4$, cả hai phương trình đều có đúng một nghiệm. Với $b^2 - a^2 = 4$, phương trình với $f = 1$ không có nghiệm. Phương trình với $f(x) = x$ vẫn có nghiệm, và ta có thể cộng thêm một bội bất kỳ của mật độ chẵn trong hạt nhân. Với $a = q$ và $b = q\sqrt5$, chương trình cho tổng điện tích ứng với $f = 1$:

| $q$ | 0.90 | 0.99 | 1.01 | 1.10 |
|---|---|---|---|---|
| $Q$ | 29.8176 | 312.5858 | $-315.7275$ | $-32.9618$ |

Với $f(x) = x$ và $q = 1.0001$, các điện tích trên hai khoảng là $-2.1166$ và $2.1166$, nên không có gì đặc biệt xảy ra. Tại chính $q = 1$, ma trận của hệ tuyến tính suy biến, nếu không kể sai số làm tròn.
:::

::: solution exr:siec-hilbert-schmidt
1. Theo @lem:siec-commutator, $[a, S]$ là một toán tử tích phân với một nhân bị chặn, cả khi ta lấy tích phân theo độ dài cung. Đường cong có độ dài hữu hạn, nên nhân thuộc $L^2(\Gamma \times \Gamma)$. Theo @thm:cst-hilbert-schmidt-kernel, toán tử này là một toán tử Hilbert-Schmidt.
2. Đặt $\sigma_n = 1$ khi $n \ge 0$ và $\sigma_n = -1$ khi $n < 0$, nên $St^n = \sigma_n t^n$. Các hàm $e_n = \frac{t^n}{\sqrt{2\pi}}$ lập thành một cơ sở trực chuẩn của $L^2(\Gamma)$. Vì $\sum_k |a_k| < \infty$, chuỗi của $a$ hội tụ đều, và
$$ [a, S]e_n = \sum_{k \in \mathbb{Z}} a_k (\sigma_n - \sigma_{n+k}) \, e_{n+k} , \qquad \lVert [a, S]e_n \rVert^2 = \sum_{k \in \mathbb{Z}} |a_k|^2 \, |\sigma_n - \sigma_{n+k}|^2 . $$
Số $|\sigma_n - \sigma_{n+k}|^2$ bằng 4 nếu $n$ và $n + k$ nằm ở hai phía khác nhau của chỗ trống giữa $-1$ và 0, và bằng 0 trong các trường hợp còn lại. Với $k$ cố định, trường hợp thứ nhất xảy ra với đúng $|k|$ số $n$. Mọi số hạng đều không âm, nên ta có thể lấy tổng theo $n$ trước, và ta được @eq:siec-hs-norm.
3. Đặt $a(t) = \sum_{j \ge 1} 2^{-j} t^{4^j}$. Chuỗi này hội tụ đều, nên $a$ liên tục, và $[a, S]$ là compact theo @lem:siec-commutator. Nhưng $\sum_k |k| \, |a_k|^2 = \sum_{j \ge 1} 4^j \cdot 4^{-j} = \infty$.
:::

::: solution exr:siec-one-zero
Ta viết $v_n \rightharpoonup 0$ nếu $\langle v_n, w \rangle \to 0$ với mỗi $w \in L^2(\Gamma)$. Giả sử $a(t_0)^2 = b(t_0)^2$. Khi đó $a + b$ hoặc $a - b$ bằng 0 tại $t_0$.

1. Tập $E$ gồm các điểm có $|a + b| < \varepsilon$ là tập mở và chứa $t_0$. Cho $\eta$ bằng $|E|^{-1/2}$ trên $E$, trong đó $|E|$ là tổng độ dài của $E$, và bằng 0 ở ngoài $E$. Các hệ số của $v_n = t^n\eta$ là các hệ số của $\eta$, dịch đi $n$ vị trí. Theo @eq:plem-circle, $Sv_n - v_n$ bằng $-2$ nhân với phần của $v_n$ gồm các lũy thừa âm. Vậy
$$ \lVert Sv_n - v_n \rVert^2 = 4 \cdot 2\pi \sum_{k < -n} |\eta_k|^2 \to 0 \qquad (n \to \infty) . $$
Mặt khác, $Av_n = (a + b)v_n + b(Sv_n - v_n)$. Số hạng thứ nhất có chuẩn không vượt quá $\varepsilon\lVert v_n \rVert = \varepsilon$, và số hạng thứ hai tiến tới 0. Ta cũng có $v_n \rightharpoonup 0$, vì $\langle v_n, w \rangle$ là một hệ số Fourier của hàm khả tích $\eta\bar w$, sai khác một thừa số, và các hệ số này tiến tới 0.
2. Gọi $M$ là hạt nhân của $A$. Toán tử $A$ là một đơn ánh từ $M^\perp$ lên ảnh của $A$. Ảnh này đóng, nên là một không gian Banach, và nghịch đảo bị chặn theo @thm:omap-bounded-inverse. Điều này cho $\lVert Au \rVert \ge c\lVert u \rVert$ với mọi $u \in M^\perp$, với một số $c > 0$ nào đó. Lấy các hàm $v_n$ ứng với $\varepsilon = \frac c2$. Gọi $Q$ là phép chiếu trực giao lên $M$. Vì $M$ hữu hạn chiều, $v_n \rightharpoonup 0$ kéo theo $Qv_n \to 0$. Vậy $u_n = v_n - Qv_n \in M^\perp$ có $\lVert u_n \rVert \to 1$, và $Au_n = Av_n$. Do đó $c \le \limsup \lVert Av_n \rVert \le \frac c2$, mâu thuẫn. Vậy nếu ảnh đóng thì $M$ vô hạn chiều.
3. Bây giờ $\eta$ bằng 0 tại các điểm có $|a - b| \ge \varepsilon$. Đặt $v_n = t^{-n}\eta$. Khi đó $Sv_n + v_n$ gấp đôi phần của $v_n$ gồm các lũy thừa có số mũ $n \ge 0$, và tiến tới 0. Từ $Av_n = (a - b)v_n + b(Sv_n + v_n)$, ta được cùng cận như trên, và phần còn lại không thay đổi.
4. Trên đường tròn đơn vị, $S$ có các nhân tử thực $\pm 1$ trong một cơ sở trực giao, nên $S^* = S$. Do đó $A^* = \bar a I + S\bar b = \bar a I + \bar b S - [\bar b, S]$, và toán tử cuối là compact theo @lem:siec-commutator. Hàm $\bar a + \bar b$ hoặc hàm $\bar a - \bar b$ bằng 0 tại $t_0$. Một toán tử compact $K$ biến $v_n \rightharpoonup 0$ thành $Kv_n \to 0$ (@prop:fred-weak-to-norm). Vậy các phần 1 và 3 cũng đúng với $A^*$: $\limsup \lVert A^*v_n \rVert \le \varepsilon$.

*Kết thúc chứng minh.* Giả sử ảnh $R$ của $A$ đóng. Theo các phần 2 và 3, $\ker A$ vô hạn chiều. Giả sử $R^\perp = \ker A^*$ hữu hạn chiều. Với $g \in R$, chọn $u \in M^\perp$ sao cho $Au = g$. Khi đó $\lVert u \rVert \le \frac1c \lVert g \rVert$ và
$$ \lVert g \rVert^2 = \langle Au, g \rangle = \langle u, A^*g \rangle \le \frac1c \, \lVert g \rVert \, \lVert A^*g \rVert . $$
Vậy $\lVert A^*g \rVert \ge c\lVert g \rVert$ với mọi $g \in R = (\ker A^*)^\perp$. Đây là cận của phần 2 cho $A^*$, và cũng lập luận ấy với $v_n$ cho một mâu thuẫn. Vậy $R^\perp$ cũng vô hạn chiều. Trong mỗi trường hợp, $A$ không phải là một toán tử Fredholm.
:::

::: solution exr:siec-flap
1. Hệ số góc có một bước nhảy tại $c$ và là hằng số ở gần mép sau. Vậy @eq:siec-wing-lift đúng, như ta đã thấy sau chứng minh của @thm:siec-finite-hilbert. Góc $\alpha$ cho $2\pi\alpha$. Cánh tà cho
$$ 2\delta \int_c^1 \sqrt{\frac{1 + t}{1 - t}} \, dt = 2\delta \int_0^{\theta_c} (1 + \cos\theta) \, d\theta = 2\delta(\theta_c + \sin\theta_c) . $$
2. Bề rộng là 2, nên $c = 1 - 0.4 = 0.6$ và $\theta_c = 0.9273$. Tỉ số của hai lực nâng là $\frac{\theta_c + \sin\theta_c}{\pi} = 0.5498$. Cánh tà chiếm 20 phần trăm bề rộng, và cho 55 phần trăm lực nâng.
3. Vế phải là $f(x) = 0$ với $x < c$ và $f(x) = -2$ với $x > c$, còn $f(c) = -1$. Giá trị đúng là $2 \big( \frac\pi3 + \frac{\sqrt3}{2} \big) = 3.826446$. Chương trình cho

| $n$ | lực nâng | sai số |
|---|---|---|
| 8 | 3.755519 | $-7.1 \cdot 10^{-2}$ |
| 16 | 4.018152 | $1.9 \cdot 10^{-1}$ |
| 32 | 3.821210 | $-5.2 \cdot 10^{-3}$ |
| 64 | 3.875233 | $4.9 \cdot 10^{-2}$ |
| 128 | 3.826103 | $-3.4 \cdot 10^{-4}$ |
| 256 | 3.838699 | $1.2 \cdot 10^{-2}$ |

Với $f(x) = e^x$, mười hệ số cho một sai số cỡ $10^{-9}$. Ở đây 256 hệ số cho hai chữ số. Hàm $f$ có một bước nhảy tại $c$, nên các hệ số $b_k$ của nó chỉ giảm như $\frac1k$. Các tổng trong chương trình cũng là một công thức cầu phương cho một hàm có bước nhảy. Với $n = 16$, 64 và 256, điểm $c$ nằm giữa hai nút, và sai số giảm như $\frac1n$. Với $n = 8$, 32 và 128, số $n + 1$ là một bội của 3, và $c = \cos\frac\pi3$ là một nút. Khi đó giá trị trung bình làm cho sai số nhỏ hơn nhiều, và sai số giảm như $\frac{1}{n^2}$. Vậy sai số phụ thuộc vào vị trí của các nút ở gần $c$. Với $f(c) = 0$ thay cho $-1$, chương trình cho 4.802717 khi $n = 8$. Một sai số làm tròn trong $\cos\frac\pi3$ quyết định nút này nằm ở phía nào của $c$, nên một chương trình phải xử lý nút này một cách cẩn thận. Tốt hơn là tính chính xác các tích phân cho $b_k$, hoặc dùng công thức trong phần 1.
:::

::: solution exr:siec-algebra-lean
Chứng minh của @eq:siec-product dùng việc $a$ và $b$ giao hoán với $S$, và việc $S^2 = 1$. Vậy $(a + bS)(a - bS) = a^2 - b^2 = (a - bS)(a + bS)$. Nếu $u$ là ảnh của $a^2 - b^2$ trong $\mathcal{A}$, thì $(a - bS)u^{-1}$ là một nghịch đảo từ bên phải, và $u^{-1}(a - bS)$ là một nghịch đảo từ bên trái. Trong một vành không nhất thiết giao hoán, ta phải chứng minh cả hai điều. Bổ đề `Algebra.commutes` nói rằng các phần tử của $R$ giao hoán với mọi phần tử của $\mathcal{A}$.

```lean
import Mathlib.Algebra.Algebra.Basic
import Mathlib.Tactic.Abel

theorem isUnit_add_mul {R A : Type*} [CommRing R] [Ring A] [Algebra R A]
    (a b : R) (S : A) (hS : S * S = 1) (h : IsUnit (a ^ 2 - b ^ 2)) :
    IsUnit (algebraMap R A a + algebraMap R A b * S) := by
  have key (c : R) : (algebraMap R A a + algebraMap R A c * S) *
      (algebraMap R A a - algebraMap R A c * S) = algebraMap R A (a ^ 2 - c ^ 2) := by
    have h1 : algebraMap R A c * S * algebraMap R A a =
        algebraMap R A a * (algebraMap R A c * S) := by
      rw [← Algebra.commutes]
    have h2 : algebraMap R A c * S * (algebraMap R A c * S) = algebraMap R A c ^ 2 := by
      rw [mul_assoc, ← mul_assoc S, ← Algebra.commutes c S, mul_assoc _ S S, hS, mul_one, sq]
    rw [add_mul, mul_sub, mul_sub, h1, h2, map_sub, map_pow, map_pow, sq (algebraMap R A a)]
    abel
  have key' := key (-b)
  rw [map_neg, neg_mul, sub_neg_eq_add, ← sub_eq_add_neg, neg_sq] at key'
  obtain ⟨u, hu⟩ := h.map (algebraMap R A)
  rw [isUnit_iff_exists_and_exists]
  refine ⟨⟨(algebraMap R A a - algebraMap R A b * S) * ↑u⁻¹, ?_⟩,
    ⟨↑u⁻¹ * (algebraMap R A a - algebraMap R A b * S), ?_⟩⟩
  · rw [← mul_assoc, key, ← hu, u.mul_inv]
  · rw [mul_assoc, key', ← hu, u.inv_mul]
```
:::
