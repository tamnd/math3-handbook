---
title: "Lời giải"
source: content/N23-special-functions-asymptotics-approximation/10-laplace-transform/solutions.md
source_hash: "9145d877"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lopc-opening
1. Đối với $e^{3t}$, cả hai số đều bằng 3. Đối với $e^{-t^2}$, cả hai đều là $-\infty$, vì $e^{-t^2 - st}$ khả tích với mỗi $s$. Đối với $e^{t^2}$, cả hai đều là $\infty$: với $s$ thực, hàm dưới dấu tích phân $e^{t^2 - st}$ tiến tới $\infty$, nên tích phân không hội tụ tại số thực $s$ nào, và khi đó không hội tụ tại số phức $s$ nào, theo @thm:lopc-abscissa.
2. Tại 3, vì $3 > 2$. Các điểm $2$ và $1 + 5i$ có phần thực không lớn hơn phần thực của $s_0$, và ta không biết gì ở đó.
3. Biến đổi là $F(s) = s \int_0^\infty e^{-st} \Phi(t) \, dt$ với $\Phi(t) = \int_0^t \frac{\sin u}{u} \, du$. Vì $\Phi$ bị chặn và có giới hạn $\frac\pi2$, số $F(s)$ là một trung bình của $\Phi$ với một mật độ dịch về phía $t$ lớn. Vậy $F(s) \to \frac\pi2$ khi $s \to 0+$. Đây cũng là giá trị $F(0)$.
:::

::: answer chk:lopc-uniqueness
1. Có. Ta áp dụng định lý cho $f - g$ với $\ell = 2$ và $s_0 = 2$. Biến đổi của $f - g$ hội tụ tại 2 theo @thm:lopc-abscissa, và bằng 0 tại $4, 6, 8, \dots$
2. Không. Hàm này bằng 0 tại $1, 2, 3, \dots$ và không đồng nhất bằng 0. Một biến đổi hội tụ với $s > 0$ và bằng 0 tại các điểm này thì đồng nhất bằng 0.
3. Hàm $\Phi$ được lập với $s_0$. Chứng minh cần $\Phi(t)$ bị chặn và có giới hạn khi $t \to \infty$, để hàm trên $[0, 1]$ liên tục tại 0. Nếu biến đổi chỉ hội tụ tại $s_0 + \ell$, ta có thể lấy điểm này thay cho $s_0$, và định lý lại đúng. Vậy giả thiết này không làm mất tính tổng quát.
:::

::: answer chk:lopc-rules
1. Thừa số $e^{-t}$ dịch $s$, và thừa số $t$ cho $-\frac{d}{ds}$. Vậy biến đổi là $-\frac{d}{ds} \big( (s + 1)^2 + 1 \big)^{-1/2} = (s + 1) \big( (s + 1)^2 + 1 \big)^{-3/2}$.
2. Giá trị $(f * f)(t)$ là độ dài của tập các $u \in [0, 1)$ với $t - u \in [0, 1)$. Độ dài này là $t$ với $0 \le t \le 1$, là $2 - t$ với $1 \le t \le 2$ và là 0 với $t \ge 2$. Biến đổi là $\big( \frac{1 - e^{-s}}{s} \big)^2$.
3. Cho $F$ là một biến đổi hội tụ tại một số thực $s_0 > 0$. Theo @eq:lopc-by-parts, $F(s) = w \, \mathcal{L}\Phi(w)$ với $w = s - s_0$. Hàm $\Phi$ liên tục với $\Phi(0) = 0$, nên phần 2 của @prop:lopc-limits cho $F(s) \to 0$ khi $s \to +\infty$. Nhưng $\frac{s}{s + 1} \to 1$.
:::

::: answer chk:lopc-inversion
1. Giới hạn là 0 tại $t = -1$, là $\frac12$ tại $t = 0$, là $1$ tại $t = \frac12$ và là $\frac12$ tại $t = 1$.
2. Ta lấy $c > 0$. Tại $s = -1$, thặng dư của $\frac{e^{st}}{s^2 (s + 1)}$ là $e^{-t}$. Tại 0, thặng dư là hệ số của $s$ trong $e^{st} (1 + s)^{-1}$, tức là $t - 1$. Vậy $f(t) = e^{-t} + t - 1$.
3. Với $t < 0$, thừa số $e^{st}$ tăng về bên trái. Về bên phải, thừa số ấy tắt dần, và ở đó $F$ chỉnh hình. Nếu $F$ tiến tới 0 trên các cung lớn ở bên phải, ta được 0. Điều này phù hợp với $f(t) = 0$ khi $t < 0$.
:::

::: answer chk:lopc-post-widder
1. Theo @eq:lopc-widder-moments với $j = 1$, $L_n f(t) = t \, \frac{n + 1}{n} = t + \frac tn$. Số hạng đầu tiên của sai số trong @eq:lopc-widder-error là $\frac1n (t \cdot 1 + 0) = \frac tn$, và ở đây số hạng ấy là toàn bộ sai số.
2. Ta có $L_n f(t) \to 0$ với $t < 1$ và $L_n f(t) \to 1$ với $t > 1$, đều trên các tập compact không chứa 1. Định lý không nói gì tại $t = 1$.
3. Theo @eq:lopc-widder-kernel, $|L_n f(t)| \le M$, vì $k_n$ có tích phân bằng 1. Với $s = \frac nt$, đây là $|F^{(n)}(s)| \le M n! \, s^{-n-1}$. Ước lượng trực tiếp cho cùng kết quả: $\int_0^\infty t^n e^{-st} M \, dt = M n! \, s^{-n-1}$.
:::

::: answer chk:lopc-monotone
1. Số 2 cho khối lượng 2 tại điểm 0. Hàm $\frac1s$ cho độ đo Lebesgue, và $\frac{e^{-s}}{s}$ cho độ đo Lebesgue trên $[1, \infty)$. Vậy $\mu$ có khối lượng 2 tại 0 và mật độ 1 trên $(0, 1)$ và 2 trên $(1, \infty)$.
2. Không. Đạo hàm cấp hai là $\frac{6s^2 - 2}{(1 + s^2)^3}$, và âm với $s < \frac{1}{\sqrt3}$. Ngoài ra, hàm này là biến đổi của $\sin t$, một hàm đổi dấu, và độ đo là duy nhất.
3. Đối với $F(s + 1)$, độ đo là $e^{-t} \, d\mu(t)$. Đối với $e^{-s} F(s)$, độ đo là $\mu$ dịch sang phải 1 đơn vị.
:::

::: answer chk:lopc-operational
1. Theo @prop:lopc-fractional, kết quả là $I^1 f(t) = t$.
2. Ở đây $g(t) = t$, $g(0) = 0$ và $g' = 1$. Vậy $f(t) = \frac{1}{\sqrt\pi} \int_0^t (t - u)^{-1/2} \, du = 2 \sqrt{\frac t\pi}$.
3. Các không điểm của $Q = s^2 + 3s + 2$ là $-1$ và $-2$, với $Q'(-1) = 1$ và $Q'(-2) = -1$. Với $P(-1) = 2$ và $P(-2) = 1$, hàm cần tìm là $2e^{-t} - e^{-2t}$.
:::

::: answer chk:lopc-heat
1. Ta cần $\frac{3}{2\sqrt t} = 1$, nên $t = \frac94$.
2. Khi $s \to 0$, ta có $F(s) = 1 - \sqrt s + O(s)$. Số hạng $1 = s^{1 - 1}$ cho 0. Số hạng $-s^{1/2}$ có $\lambda = \frac32$ và cho $-\frac{1}{\Gamma(-1/2)} t^{-3/2} = \frac{1}{2\sqrt\pi} \, t^{-3/2}$.
3. Giả thiết 1 không đúng: $e^{\sqrt s}$ không bị chặn khi $s \to +\infty$. Một biến đổi tiến tới 0 khi $s \to +\infty$ (theo @eq:lopc-by-parts và @prop:lopc-limits), nên $F$ không phải là một biến đổi.
:::

::: answer chk:lopc-talbot
1. Các cực điểm là $\pm 2i$, và $z = st$ cho $\pm 6i$. Ta cần $0.3268 \, N > 6$, nên $N \ge 20$, vì $N$ chẵn.
2. Đường lấy tích phân cắt trục thực tại $0.1708 \, \frac Nt$. Với $t = 1$, ta cần $0.1708 \, N > 2$, nên $N \ge 12$. Với cực điểm tại 50, ta sẽ cần $N \ge 294$, và các sai số làm tròn sẽ rất lớn. Tốt hơn là tính biến đổi ngược của $F(s + 50)$, tức là $e^{-50t} f(t)$, rồi nhân kết quả với $e^{50t}$.
3. Ở bên trái, $|e^{-s}|$ tăng. Với $t < 1$, tích $e^{st} \frac{e^{-s}}{s}$ tăng như $e^{(1 - t) |\operatorname{Re} s|}$ về bên trái, và tích phân trên một đường có hai đầu ở bên trái không có liên hệ gì với $f(t)$. Hàm $F$ không bị chặn trong nửa mặt phẳng bên trái, còn việc biến dạng đường thẳng cần một cận.
:::

::: answer chk:lopc-link-response
1. Các cực điểm của $H(s) = \frac{3}{(s + 1)^2 + 9}$ là $-1 \pm 3i$. Với $\tau = \frac\pi3$, cả hai đều cho $e^{-\pi/3} e^{\pm i\pi} = -e^{-\pi/3}$. Các mẫu là $h[n] = e^{-n\pi/3} \sin n\pi = 0$. Vậy hai số hạng triệt tiêu nhau, và hệ rời rạc hoàn toàn không thấy dao động.
2. Các cực điểm là $\pm i$. Đầu vào bị chặn $x(t) = \sin t$ cho $Y(s) = \frac{1}{(s^2 + 1)^2}$ và $y(t) = \frac12 (\sin t - t \cos t)$, một hàm không bị chặn.
:::

## Bài tập

::: solution exr:lopc-power
1. Theo @eq:lopc-power với $\alpha = a + 1$, biến đổi của $t^a$ là $\Gamma(a + 1) \, s^{-a-1}$ với $\operatorname{Re} s > 0$, với nhánh chính. Thừa số $e^{bt}$ thay $s$ bằng $s - b$. Vậy
$$ \mathcal{L}\{t^a e^{bt}\}(s) = \frac{\Gamma(a + 1)}{(s - b)^{a + 1}} \qquad (\operatorname{Re} s > \operatorname{Re} b) . $$
2. Cho $s > 0$ và $|a| < \frac12$. Đạo hàm của $t^a e^{-st}$ theo $a$ là $t^a \ln t \, e^{-st}$, và môđun của đạo hàm này không vượt quá $(t^{-1/2} + t^{1/2}) \, |{\ln t}| \, e^{-st}$, một hàm khả tích. Vậy ta có thể lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative). Tại $a = 0$
$$ \int_0^\infty e^{-st} \ln t \, dt = \frac{d}{da} \Big( \Gamma(a + 1) \, e^{-(a + 1) \ln s} \Big) \Big|_{a=0} = \frac{\Gamma'(1) - \ln s}{s} = -\frac{\gamma + \ln s}{s} , $$
trong đó $\gamma = -\Gamma'(1)$ là hằng số Euler.
:::

::: solution exr:lopc-periodic
1. Đặt $\sigma = \operatorname{Re} s > 0$. Tích phân của $|f(t)| e^{-\sigma t}$ trên $[nP, (n+1)P]$ là $e^{-nP\sigma} \int_0^P |f(t)| e^{-\sigma t} \, dt$, và tổng theo $n$ là hữu hạn. Vậy biến đổi hội tụ tuyệt đối, và cũng cách tách ấy đối với $e^{-st} f(t)$ cho $F(s) = \sum_{n \ge 0} e^{-nPs} \int_0^P e^{-st} f(t) \, dt$. Chuỗi cấp số nhân có tổng $\frac{1}{1 - e^{-Ps}}$.
2. Ở đây $\int_0^2 e^{-st} f(t) \, dt = \frac{1 - e^{-s}}{s} - e^{-s} \, \frac{1 - e^{-s}}{s} = \frac{(1 - e^{-s})^2}{s}$. Vậy
$$ F(s) = \frac{(1 - e^{-s})^2}{s (1 - e^{-2s})} = \frac{1 - e^{-s}}{s (1 + e^{-s})} = \frac1s \tanh \frac s2 . $$
Ta được $s F(s) \to 1 = f(0+)$ khi $s \to \infty$, như @prop:lopc-limits nói. Khi $s \to 0+$, giới hạn là 0. Đây là giá trị trung bình của $f$ trên một chu kỳ, dù $f$ không có giới hạn tại $\infty$.
:::

::: solution exr:lopc-damped
*Bằng các quy tắc.* Ta có $s^2 + 2s + 5 = (s + 1)^2 + 4$. Biến đổi của $\frac12 \sin 2t$ là $\frac{1}{s^2 + 4}$, và thừa số $e^{-t}$ thay $s$ bằng $s + 1$. Vậy $f(t) = \frac12 e^{-t} \sin 2t$.

*Bằng thặng dư.* Các cực điểm là $-1 \pm 2i$. Trên các cung với $R \to \infty$, hàm này là $O(R^{-2})$. Tại $a = -1 + 2i$, thặng dư của $\frac{e^{st}}{s^2 + 2s + 5}$ là $\frac{e^{at}}{2a + 2} = \frac{e^{-t} e^{2it}}{4i}$. Thặng dư kia là liên hợp của thặng dư này. Tổng là $2 \operatorname{Re} \frac{e^{-t} e^{2it}}{4i} = \frac12 e^{-t} \sin 2t$.
:::

::: solution exr:lopc-half-integral
1. Ta có $I^{1/2} f(t) = \frac{c}{\sqrt\pi} \int_0^t (t - u)^{-1/2} \, du = 2c \sqrt{\frac t\pi}$.
2. Ta có $I^{1/2} \{ t^{-1/2} \} = \frac{1}{\sqrt\pi} \int_0^t (t - u)^{-1/2} u^{-1/2} \, du = \frac{1}{\sqrt\pi} \, \Gamma\big( \tfrac12 \big)^2 = \sqrt\pi$, theo phép thế $u = tw$ và @prop:gz-beta-gamma.
3. Theo phần 2, $f(t) = \frac{1}{\sqrt{\pi t}}$, và theo @thm:lopc-abel-equation, không có nghiệm nào khác. Theo phần 1, $I^{1/2}$ của một hằng số $c \ne 0$ không bao giờ là hằng số. Tích phân cấp một nửa của một hàm tại $t$ phụ thuộc vào toàn bộ quá khứ, và quá khứ bắt đầu tại 0.
:::

::: solution exr:lopc-bessel-more
1. Vì $J_1 = -J_0'$ và $J_0(0) = 1$, @eq:lopc-derivative-rule cho
$$ \mathcal{L}J_1(s) = 1 - \frac{s}{\sqrt{s^2 + 1}} . $$
Ước lượng của @ex:lopc-bessel cho thấy $|J_1| \le 1$, nên biến đổi hội tụ với $\operatorname{Re} s > 0$. Theo @eq:lopc-derivative
$$ \mathcal{L}\{t J_0(t)\}(s) = -\frac{d}{ds} (s^2 + 1)^{-1/2} = \frac{s}{(s^2 + 1)^{3/2}} . $$
2. Với $s = 1$, tích phân thứ nhất là $2^{-3/2} = 0.353553$ và tích phân thứ hai là $1 - \frac{1}{\sqrt2} = 0.292893$.
3. Biến đổi của tích chập là $\frac{1}{\sqrt{s^2 + 1}} - \frac{s}{s^2 + 1}$. Vậy theo @cor:lopc-unique, tích phân là $J_0(t) - \cos t$.
:::

::: solution exr:lopc-beta
Đặt $h = t^a * t^b$. Các biến đổi của $t^a$ và $t^b$ hội tụ tuyệt đối với $s > 0$, nên theo @thm:lopc-convolution và @exr:lopc-power
$$ \mathcal{L}h(s) = \frac{\Gamma(a + 1) \, \Gamma(b + 1)}{s^{a + b + 2}} . $$
Vì $a + b + 1 > -1$, đây là biến đổi của $\frac{\Gamma(a+1) \Gamma(b+1)}{\Gamma(a+b+2)} \, t^{a+b+1}$. Với $t > 0$, phép thế $u = tw$ cho
$$ h(t) = \int_0^t (t - u)^a u^b \, du = t^{a + b + 1} \int_0^1 (1 - w)^a w^b \, dw . $$
Vậy $h$ là một hằng số nhân với $t^{a+b+1}$. Theo @cor:lopc-unique, hai hàm bằng nhau hầu khắp nơi, và do đó hai hằng số bằng nhau:
$$ \int_0^1 (1 - w)^a w^b \, dw = \frac{\Gamma(a + 1) \, \Gamma(b + 1)}{\Gamma(a + b + 2)} . $$
Chứng minh dùng tích phân Euler của hàm gamma, định lý về tích chập, vốn dựa trên định lý Fubini, và định lý Lerch. Chứng minh không dùng công thức nào về hàm Beta.
:::

::: solution exr:lopc-delay
1. Trên $[0, 1]$, vế phải $-y(t - 1)$ đã biết, và $y(t) = y(0) - \int_0^t y(u - 1) \, du$. Với $y$ trên $[0, 1]$, ta tìm được $y$ trên $[1, 2]$ theo cùng cách, và cứ thế tiếp tục. Điều này chứng minh sự tồn tại và tính duy nhất. Đặt $b_n = \max |y|$ trên $[n - 1, n]$. Khi đó $b_0 = 1$ và $b_{n+1} \le |y(n)| + b_n \le 2b_n$, nên $b_n \le 2^n$. Với $t \in [n - 1, n]$ và $n \ge 1$, ta được $|y(t)| \le 2^n \le 2^{t+1}$.
2. Theo phần 1, biến đổi hội tụ với $s > \ln 2$. Hàm $y(t - 1)$ bằng 1 trên $[0, 1)$, và với $t \ge 1$, hàm này là $y$ dịch sang phải 1 đơn vị. Vậy phương trình cho
$$ s Y(s) - 1 = -\frac{1 - e^{-s}}{s} - e^{-s} \, Y(s) , \qquad Y(s) = \frac{s - 1 + e^{-s}}{s (s + e^{-s})} = \frac1s - \frac{1}{s (s + e^{-s})} . $$
Với $s > 1$, ta có $\frac{e^{-s}}{s} < 1$, và chuỗi cấp số nhân cho
$$ \frac{1}{s (s + e^{-s})} = \frac{1}{s^2} \cdot \frac{1}{1 + e^{-s}/s} = \sum_{n=0}^\infty (-1)^n \, \frac{e^{-ns}}{s^{n+2}} . $$
3. Hàm bằng $\frac{(t - n)^{n+1}}{(n + 1)!}$ với $t \ge n$, và bằng 0 với $t < n$, có biến đổi $\frac{e^{-ns}}{s^{n+2}}$. Các hàm này $\ge 0$ và tổng các biến đổi của chúng là hữu hạn, nên ta có thể lấy biến đổi từng số hạng (@thm:fub-tonelli và sự hội tụ bị trội). Theo @cor:lopc-unique
$$ y(t) = 1 - \sum_{0 \le n \le t} (-1)^n \, \frac{(t - n)^{n+1}}{(n + 1)!} . $$
Trên $[0, 1]$, đây là $1 - t$, và trên $[1, 2]$, đây là $1 - t + \frac12 (t - 1)^2$. Các giá trị là $y(2) = 1 - 2 + \frac12 = -\frac12$ và $y(3) = 1 - 3 + 2 - \frac16 = -\frac16$. Sai lệch đổi dấu: nước lúc trước quá nóng thì nay thành quá lạnh.
:::

::: solution exr:lopc-monotone-product
1. Trường hợp tổng là rõ ràng. Đối với tích, quy tắc Leibniz cho
$$ (-1)^n (F G)^{(n)} = \sum_{k=0}^n \binom nk \, (-1)^k F^{(k)} \, (-1)^{n-k} G^{(n-k)} \ge 0 . $$
2. Gọi $\mu_k$ là độ đo của $F_k$, và đặt $\mu = \sum_k \mu_k$. Đây là một độ đo Borel dương trên $[0, \infty)$, và theo định lý hội tụ đơn điệu, $\int e^{-st} \, d\mu(t) = \sum_k F_k(s) < \infty$ với mỗi $s > 0$. Theo @thm:lopc-bernstein, tổng này đơn điệu hoàn toàn.
3. Ta có $e^{1/s} = 1 + \sum_{n \ge 1} \frac{1}{n!} s^{-n}$, và mỗi số hạng đơn điệu hoàn toàn. Theo phần 2, tổng cũng vậy. Độ đo là tổng các độ đo của các số hạng: khối lượng 1 tại điểm 0, và mật độ
$$ \sum_{n=1}^\infty \frac{1}{n!} \cdot \frac{t^{n-1}}{(n - 1)!} \qquad (t > 0) . $$
Đây là $\frac{I_1(2\sqrt t)}{\sqrt t}$ với hàm Bessel biến dạng $I_1(z) = \sum_{m \ge 0} \frac{(z/2)^{2m+1}}{m! \, (m+1)!}$.
:::

::: solution exr:lopc-stable
1. Ta chứng minh bằng quy nạp theo $n$: với mọi hàm đơn điệu hoàn toàn $F$, hàm $G = F \circ \varphi$ thỏa mãn $(-1)^k G^{(k)} \ge 0$ với $0 \le k \le n$. Với $n = 0$, đây là $F \ge 0$. Giả sử khẳng định đúng với $n$. Ta có $-G' = (-F' \circ \varphi) \cdot \varphi'$. Hàm $-F'$ đơn điệu hoàn toàn, nên theo giả thiết quy nạp, $-F' \circ \varphi$ có các dấu đúng đến cấp $n$. Hàm $\varphi'$ có các dấu ấy với mọi cấp. Theo quy tắc Leibniz, như trong @exr:lopc-monotone-product, tích $-G'$ có các dấu đúng đến cấp $n$. Vậy $G$ có các dấu đúng đến cấp $n + 1$.
2. Đặt $\varphi(s) = s^a$ với $0 < a \le 1$. Khi đó $\varphi > 0$ và $\varphi'(s) = a s^{a-1}$. Các đạo hàm của $s^{a-1}$ có các dấu đan xen, vì các số mũ $a - 1, a - 2, \dots$ đều $\le 0$. Vậy $\varphi'$ đơn điệu hoàn toàn, và phần 1 với $F(s) = e^{-s}$ cho khẳng định. Với $a = \frac12$, công thức thứ nhất trong @eq:lopc-heat với $x = 1$ cho thấy $\mu$ có mật độ $\frac{1}{2\sqrt\pi} \, t^{-3/2} e^{-1/(4t)}$.
3. Với $a > 1$, đạo hàm cấp hai của $e^{-s^a}$ là $\big( a^2 s^{2a-2} - a(a - 1) s^{a-2} \big) e^{-s^a}$. Đạo hàm này âm nếu $a s^a < a - 1$, tức là với mọi $s > 0$ đủ nhỏ.
:::

::: solution exr:lopc-widder-power
1. Theo @eq:lopc-widder-kernel và @eq:lopc-widder-moments
$$ L_n f(t) = \int_0^\infty k_n(v) \, (tv)^k \, dv = \frac{(n + k)!}{n! \, n^k} \, t^k . $$
2. Thừa số là $\frac{13!}{10! \cdot 1000} = \frac{11 \cdot 12 \cdot 13}{1000} = 1.716$. Giá trị này lớn hơn giá trị đúng 72 phần trăm.
3. Thừa số là $\prod_{j=1}^k (1 + \frac jn) = 1 + \frac{k(k+1)}{2n} + O(n^{-2})$. Công thức @eq:lopc-widder-error có số hạng $\frac1n \big( k + \frac12 k(k - 1) \big) t^k$, và đó là cùng một số hạng. Với $k = 3$, sai số tương đối là khoảng $\frac6n$, nên $n$ phải khoảng 600. Số $n$ đầu tiên có sai số dưới 1 phần trăm là $n = 602$.
:::

::: solution exr:lopc-never-absolute
1. Theo @thm:lopc-abscissa, chỉ cần chỉ ra sự hội tụ với mỗi $s$ thực. Phép thế $w = e^{t^2}$, với $dw = 2t \, w \, dt$ và $t = \sqrt{\ln w}$, cho
$$ \int_0^T e^{-st} f(t) \, dt = \int_1^{e^{T^2}} \psi(w) \cos w \, dw , \qquad \psi(w) = w^{-1/2} e^{-s \sqrt{\ln w}} . $$
Đạo hàm của $\ln \psi$ là $-\frac{1}{2w} \Big( 1 + \frac{s}{\sqrt{\ln w}} \Big)$. Đạo hàm này âm ngay khi $\sqrt{\ln w} > |s|$. Ngoài ra $\psi(w) \to 0$ khi $w \to \infty$, vì $\sqrt{\ln w} = o(\ln w)$. Vậy $\psi$ giảm về 0 kể từ một điểm $w_1$ nào đó. Theo định lý giá trị trung bình thứ hai (@prop:bv-second-mean-value), $\big| \int_A^B \psi(w) \cos w \, dw \big| \le 2 \psi(A) + 2 \psi(B)$ với $w_1 \le A < B$, và cận này tiến tới 0 khi $A \to \infty$. Vậy tích phân hội tụ. Hoành độ hội tụ là $-\infty$, và $F$ là hàm nguyên.
2. Cùng phép thế ấy với $s = c$ biến tích phân thành $\int_1^\infty \psi(w) \, |{\cos w}| \, dw$. Ta có $|{\cos w}| \ge \cos^2 w = \frac12 + \frac12 \cos 2w$. Tích phân $\int_1^\infty \psi(w) \cos 2w \, dw$ hội tụ như trong phần 1. Nhưng $\int_1^\infty \psi(w) \, dw = \infty$, vì $\psi(w) \ge w^{-3/4}$ với $w$ lớn. Vậy tích phân là $\infty$ với mỗi $c$ thực.
:::

::: solution exr:lopc-no-converse
1. Với $f(t) = \sin t$, ta có $s F(s) = \frac{s}{s^2 + 1} \to 0$, và $\sin t$ không có giới hạn.
2. Với $f(t) = t \sin t$, ta có $F(s) = -\frac{d}{ds} \frac{1}{s^2 + 1} = \frac{2s}{(s^2 + 1)^2}$. Vậy $s F(s) \to 0$, và $f$ không bị chặn.
3. Biến đổi hội tụ với $s > 0$. Phép thế $w = st$ cho $s F(s) = \int_0^\infty e^{-w} f\big( \frac ws \big) \, dw$. Khi $s$ giảm về 0, $f(\frac ws)$ tăng đến $M = \lim_{t \to \infty} f(t) \le \infty$ với mỗi $w > 0$, và mọi hàm này đều không nhỏ hơn $f(0)$. Theo định lý hội tụ đơn điệu (@thm:mct-monotone), $s F(s) \to M$. Vậy $M = L$. Một điều kiện Tauber, ở đây là $f$ không giảm, đảo được chiều của phát biểu.
:::

::: solution exr:lopc-abel-square
*Bằng biến đổi.* Vế trái là tích chập của $f$ và $t^{-1/2}$. Vậy $F(s) \, \sqrt{\frac\pi s} = \frac{2}{s^3}$ và $F(s) = \frac{2}{\sqrt\pi} \, s^{-5/2}$. Theo @eq:lopc-power
$$ f(t) = \frac{2}{\sqrt\pi} \cdot \frac{t^{3/2}}{\Gamma(\frac52)} = \frac{2}{\sqrt\pi} \cdot \frac{4}{3\sqrt\pi} \, t^{3/2} = \frac{8}{3\pi} \, t^{3/2} . $$

*Bằng định lý.* Phương trình là $I^{1/2} f = g$ với $g(t) = \frac{t^2}{\sqrt\pi}$, $g(0) = 0$ và $g'(u) = \frac{2u}{\sqrt\pi}$. Vậy
$$ f(t) = \frac{1}{\sqrt\pi} \int_0^t \frac{2u}{\sqrt\pi \, \sqrt{t - u}} \, du = \frac2\pi \, t^{3/2} \int_0^1 \frac{w}{\sqrt{1 - w}} \, dw = \frac2\pi \cdot \frac43 \, t^{3/2} . $$

*Kiểm tra.* Ta có $\frac{8}{3\pi} \int_0^t u^{3/2} (t - u)^{-1/2} \, du = \frac{8}{3\pi} \, t^2 \, \frac{\Gamma(\frac52) \Gamma(\frac12)}{\Gamma(3)} = \frac{8}{3\pi} \, t^2 \cdot \frac{3\pi}{8} = t^2$.
:::

::: solution exr:lopc-mittag-leffler
1. Theo công thức Stirling, chuỗi hội tụ tuyệt đối và đều trên mỗi $[0, T]$, nên $f$ liên tục. Theo @eq:lopc-power và các quy tắc cho $I^\alpha$, hoặc theo tích phân Beta, $I^\alpha \big\{ \frac{t^{\alpha n}}{\Gamma(\alpha n + 1)} \big\} = \frac{t^{\alpha(n+1)}}{\Gamma(\alpha(n + 1) + 1)}$. Sự hội tụ đều cho phép ta áp dụng $I^\alpha$ cho từng số hạng. Vậy $I^\alpha f = 1 - f$.

   Gọi $d$ là hiệu của hai nghiệm trên $[0, T]$. Khi đó $d = -I^\alpha d$, và theo @prop:lopc-fractional, $d = (-1)^n I^{n\alpha} d$ hầu khắp nơi. Theo @eq:lopc-fractional-bound, $\lVert d \rVert_1 \le \frac{T^{n\alpha}}{\Gamma(n\alpha + 1)} \lVert d \rVert_1$ với mọi $n$. Thừa số này tiến tới 0, nên $d = 0$ hầu khắp nơi.
2. Cho $s > 1$. Theo @eq:lopc-power, $\int_0^\infty e^{-st} \frac{t^{\alpha n}}{\Gamma(\alpha n + 1)} \, dt = s^{-\alpha n - 1}$, và $\sum_n s^{-\alpha n - 1} < \infty$. Vậy ta có thể lấy tích phân từng số hạng, và $F(s) = \frac1s \cdot \frac{1}{1 + s^{-\alpha}} = \frac{s^{\alpha - 1}}{1 + s^\alpha}$. Với $|\operatorname{Arg} s| < \pi$, ta có $|\operatorname{Arg} s^\alpha| < \alpha\pi < \pi$. Vậy $s^\alpha$ không bao giờ là $-1$, và hàm này chỉnh hình trong mặt phẳng có vết cắt. Theo phần 3, $f$ bị chặn, nên $F$ hội tụ với $\operatorname{Re} s > 0$, và định lý đồng nhất cho công thức ở đó.
3. Ta áp dụng @thm:lopc-large-time với $\eta \in (0, \frac\pi2)$ tùy ý. Định lý ấy chỉ cần $F$ hội tụ tại một điểm. Trong hình quạt đóng, $|\operatorname{Arg} s^\alpha| \le \alpha\pi$, nên $|1 + s^\alpha| \ge m > 0$ với một hằng số $m$, và $|F(s)| = O(|s|^{\alpha - 1})$. Đại lượng này tiến tới 0 khi $|s| \to \infty$. Với $|s| < 1$
$$ F(s) = \sum_{n=0}^\infty (-1)^n s^{\alpha(n + 1) - 1} , $$
và số hạng dư sau $n$ số hạng là $(-1)^n \frac{s^{\alpha(n+1) - 1}}{1 + s^\alpha}$, nhỏ một cách đều trong hình quạt. Vậy $\lambda_n = (n + 1)\alpha$ và
$$ f(t) \sim \sum_{n=0}^\infty \frac{(-1)^n}{\Gamma(1 - (n + 1)\alpha)} \, t^{-(n+1)\alpha} \qquad (t \to \infty) . $$
Số hạng đầu tiên là $\frac{t^{-\alpha}}{\Gamma(1 - \alpha)}$, và khác 0. Hàm $f$ liên tục trên $[0, \infty)$ và tiến tới 0, nên bị chặn.
4. Với $\alpha = \frac12$, biến đổi là $\frac{1}{\sqrt s (1 + \sqrt s)}$, và theo @ex:lopc-large-time, $f(t) = e^t \operatorname{erfc}(\sqrt t)$.
:::

::: solution exr:lopc-square-zero
1. Theo @thm:lopc-convolution, $F(s)^2 = 0$ với $\operatorname{Re} s \ge c$. Vậy $F(s) = 0$ ở đó, và theo @thm:lopc-lerch, $f = 0$ hầu khắp nơi.
2. Cho $g \ne 0$ là hàm liên tục có giá compact. Biến đổi $G$ của $g$ là hàm nguyên và không đồng nhất bằng 0, theo @thm:lopc-lerch. Từ $f * g = g$, ta được $F G = G$ với $\operatorname{Re} s > c$. Vậy $F(s) = 1$ trừ tại các điểm cô lập, và do tính liên tục, $F = 1$ với mọi $s > c$ thực. Nhưng một biến đổi tiến tới 0 khi $s \to +\infty$ (theo @eq:lopc-by-parts và @prop:lopc-limits). Vậy tích chập không có phần tử đơn vị trong các hàm. Phần tử đơn vị sẽ là khối lượng điểm tại 0.
:::

::: solution exr:lopc-hausdorff
*Điều kiện cần.* Nếu @eq:lopc-hausdorff đúng, thì
$$ d_{n,k} = \int_{[0,1]} x^n \sum_{j=0}^k (-1)^j \binom kj x^j \, d\mu(x) = \int_{[0,1]} x^n (1 - x)^k \, d\mu(x) \ge 0 . $$

*Kế hoạch cho chiều ngược lại.* Ta định nghĩa các khối lượng tại các điểm $\frac kN$ sao cho các mômen của chúng gần đúng. Các hàm phân phối của chúng có một dãy con hội tụ, và giới hạn cho $\mu$.

*Các khối lượng.* Với một đa thức $q(x) = \sum_i q_i x^i$, đặt $\Lambda(q) = \sum_i q_i c_i$. Đây là một phiếm hàm tuyến tính với $\Lambda(x^n (1 - x)^k) = d_{n,k} \ge 0$. Với $0 \le k \le N$, đặt
$$ m_{N,k} = \binom Nk d_{k,N-k} = \Lambda\Big( \binom Nk x^k (1 - x)^{N-k} \Big) \ge 0 , $$
và gọi $\mu_N$ là độ đo có các khối lượng $m_{N,k}$ tại các điểm $\frac kN$. Định lý nhị thức cho $\sum_k \binom Nk x^k (1 - x)^{N-k} = 1$, nên khối lượng toàn phần là $\Lambda(1) = c_0$.

*Các mômen của $\mu_N$.* Cho $1 \le i \le N$ và đặt $q_i(k) = \frac{k (k-1) \cdots (k - i + 1)}{N (N-1) \cdots (N - i + 1)}$. Vì $q_i(k) \binom Nk = \binom{N - i}{k - i}$ với $k \ge i$ và $q_i(k) = 0$ với $k < i$,
$$ \sum_{k=0}^N q_i(k) \binom Nk x^k (1 - x)^{N-k} = x^i \sum_{k=i}^N \binom{N-i}{k-i} x^{k-i} (1 - x)^{N-k} = x^i . $$
Ta áp dụng $\Lambda$ và được $\sum_k q_i(k) \, m_{N,k} = c_i$ một cách chính xác. Với $0 \le k \le N$, mỗi thừa số thỏa mãn $\big| \frac{k - j}{N - j} - \frac kN \big| = \frac{j (N - k)}{N (N - j)} \le \frac{j}{N - j}$ với $0 \le j < i$. Với $N$ lớn, mọi thừa số này có môđun không vượt quá 1. Vậy $|q_i(k) - (\frac kN)^i| \le \sum_{j<i} \frac{j}{N - j} \le \frac{i^2}{N - i}$, và
$$ \Big| \int_{[0,1]} x^i \, d\mu_N - c_i \Big| \le \frac{i^2}{N - i} \, c_0 \to 0 \qquad (N \to \infty) . $$

*Giới hạn.* Đặt $M_N(x) = \mu_N([0, x])$ với $0 \le x \le 1$, $M_N = 0$ với $x < 0$ và $M_N = c_0$ với $x > 1$. Theo @lem:opol-selection, một dãy con $M_{N_j}$ hội tụ tại mỗi điểm đến một hàm không giảm $M$ có giá trị trong $[0, c_0]$. Với $i \ge 1$, ta có $x^i = 1 - \int_x^1 i v^{i-1} \, dv$, và định lý Tonelli cho
$$ \int_{[0,1]} x^i \, d\mu_N = c_0 - \int_0^1 i v^{i-1} M_N(v) \, dv . $$
Gọi $\mu$ là độ đo Lebesgue-Stieltjes của $M(x+)$ (@thm:omeas-stieltjes). Độ đo này không có khối lượng ngoài $[0, 1]$, khối lượng toàn phần là $c_0$, và $\mu([0, v]) = M(v)$ trừ tại một tập đếm được các điểm. Vậy cũng công thức ấy đúng với $\mu$ và $M$. Theo định lý hội tụ bị trội, $\int x^i \, d\mu = \lim_j \int x^i \, d\mu_{N_j} = c_i$ với $i \ge 1$. Với $i = 0$, cả hai vế là $c_0$.

*Tính duy nhất.* Cho $\mu$ và $\nu$ có cùng các mômen, với các hàm phân phối $M$ và $M'$ trên $[0, 1]$. Khi đó $M(1) = c_0 = M'(1)$, và công thức ở trên cho $\int_0^1 v^{i-1} (M - M')(v) \, dv = 0$ với mọi $i \ge 1$. Ta đặt $v = e^{-t}$ và $h(t) = (M - M')(e^{-t}) \, e^{-t}$. Khi đó $\int_0^\infty e^{-nt} h(t) \, dt = 0$ với $n = 0, 1, 2, \dots$, nên $h = 0$ hầu khắp nơi theo @thm:lopc-lerch. Do đó $M = M'$ hầu khắp nơi trên $[0, 1]$. Cả hai đều liên tục phải, nên bằng nhau, và $\mu = \nu$.
:::

::: solution exr:lopc-compute
Trong mặt phẳng có vết cắt, $\operatorname{Re} \sqrt s > 0$. Vậy $|e^{-\sqrt s}| \le 1$ và $|1 + \sqrt s| \ge 1$, $F$ chỉnh hình, và $F(s) \to 0$ khi $|s| \to \infty$ trong mỗi hình quạt $|\operatorname{Arg} s| \le \pi - \eta$.

*Phương pháp 1.* Quy tắc Talbot @eq:lopc-talbot-rule với $N = 24$ cho $f(1) = 0.1889403153$ và $f(100) = 0.000553183541$.

*Phương pháp 2.* Có thể ép vòng của @thm:lopc-large-time sát vào nửa trục âm. Ở phía trên trục, $\sqrt s = i\sqrt x$ với $s = -x$, và ở phía dưới, căn này là $-i\sqrt x$. Ở gần 0, hàm $F$ bị chặn, nên đường tròn nhỏ không cho gì trong giới hạn. Với $x = y^2$, ta được
$$ f(t) = \frac1\pi \int_0^\infty e^{-xt} \, \frac{\sin\sqrt x + \sqrt x \cos\sqrt x}{1 + x} \, dx = \frac2\pi \int_0^\infty e^{-ty^2} \, \frac{y (\sin y + y \cos y)}{1 + y^2} \, dy . $$
Hàm dưới dấu tích phân là một hàm chẵn của $y$, chỉnh hình với $|{\operatorname{Im} y}| < 1$, nên quy tắc hình thang trên đường thẳng hội tụ nhanh (@thm:eums-trapezoid-line). Bước $\frac{1}{20}$ với $t = 1$ và bước $\frac{1}{100}$ với $t = 100$ cho cùng các chữ số: $f(1) = 0.188940315309$ và $f(100) = 0.000553183541123$.

*Thời gian lớn.* Với $q = \sqrt s$, ta có $\frac{e^{-q}}{1 + q} = 1 - 2q + \frac52 q^2 - \frac83 q^3 + \cdots$. Các lũy thừa chẵn của $q$ cho 0. Các lũy thừa còn lại cho
$$ f(t) = \frac{1}{\sqrt\pi} \, t^{-3/2} - \frac{2}{\sqrt\pi} \, t^{-5/2} + O(t^{-7/2}) . $$
Tại $t = 100$, hai số hạng là $5.64190 \cdot 10^{-4}$ và $-1.12838 \cdot 10^{-5}$, với tổng $5.52906 \cdot 10^{-4}$. Sai số của tổng này, tức là xấp xỉ trừ giá trị, là $-2.8 \cdot 10^{-7}$.
:::

::: solution exr:lopc-lean
Ta lấy tích phân từng phần. Thừa số 1 trong tích phân ngoài là đạo hàm của $v - t$, và nguyên hàm này làm cho các số hạng biên bằng 0 ở cả hai đầu.

```lean
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic

open intervalIntegral

theorem double_integral (f : ℝ → ℝ) (hf : Continuous f) (t : ℝ) :
    ∫ v in (0 : ℝ)..t, (∫ u in (0 : ℝ)..v, f u) =
      ∫ u in (0 : ℝ)..t, (t - u) * f u := by
  have h := integral_mul_deriv_eq_deriv_mul (a := 0) (b := t)
    (u := fun v => ∫ u in (0 : ℝ)..v, f u) (v := fun v => v - t)
    (u' := f) (v' := fun _ => 1)
    (fun x _ => hf.integral_hasStrictDerivAt 0 x |>.hasDerivAt)
    (fun x _ => (hasDerivAt_id x).sub_const t)
    (hf.intervalIntegrable _ _) (continuous_const.intervalIntegrable _ _)
  simp only [mul_one, sub_self, mul_zero, integral_same, zero_mul, zero_sub] at h
  rw [h, ← integral_neg]
  congr 1
  ext u
  ring
```
:::
