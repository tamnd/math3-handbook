---
title: "Định lý đổi mới cho một mật độ"
source: content/N24-integral-equations/01-volterra-equations/09-volt-renewal.md
source_hash: "20b4e88a"
translator: agent
reviewed_by: ""
---

Ta trở lại các bóng đèn, lần này với một tuổi thọ bất kỳ có mật độ và có kỳ vọng hữu hạn. Trong mục này $f$ là một hàm đo được trên $(0, \infty)$ với
$$ f \ge 0 , \qquad \int_0^\infty f(t) \, dt = 1 , \qquad \mu = \int_0^\infty t f(t) \, dt < \infty . $$ {#eq:volt-life}
Vậy $\mu > 0$ là kỳ vọng của tuổi thọ.

::: definition def:volt-renewal-density (Mật độ đổi mới) {lean="none: Mathlib không có lý thuyết đổi mới"}
**Mật độ đổi mới** của $f$ là nhân giải $h$ của $f$, tức là hàm duy nhất trong $L^1_{\mathrm{loc}}$ thỏa mãn $h = f + f * h$.
:::

Phép lặp trong chứng minh của @prop:volt-convolution-resolvent cho $h = f + f * f + f * f * f + \cdots$, hội tụ trong $L^1(0, T)$ với mỗi $T$. Số hạng $f^{*n}$ là mật độ của tổng của $n$ tuổi thọ độc lập, tức là mật độ của thời điểm xảy ra lần thay thứ $n$. Tích phân của $h$ trên một khoảng là số trung bình các lần thay trong khoảng đó.

Ta muốn tìm giới hạn của $h$. Định lý Paley-Wiener không áp dụng được cho $f$, vì $1 - \hat f(0) = 1 - \int f = 0$. Ý tưởng là khử không điểm này bằng một phép chia. Đặt
$$ G(t) = \int_t^\infty f(s) \, ds , \qquad t \ge 0 . $$ {#eq:volt-tail}
Đây là xác suất để một bóng đèn sáng lâu hơn $t$. Theo định lý Tonelli, $\int_0^\infty G(t) \, dt = \int_0^\infty s f(s) \, ds = \mu$. Vậy $G \in L^1$, vì kỳ vọng hữu hạn.

::: theorem thm:volt-renewal (Định lý đổi mới cho một mật độ) {lean="none: Mathlib không có lý thuyết đổi mới"}
Cho $f$ thỏa mãn @eq:volt-life, và gọi $h$ là mật độ đổi mới của $f$.

1. Có một hàm $p \in L^1(0, \infty)$ với $\int_0^\infty p(t) \, dt = \frac1\mu$ và
$$ h(t) = p(t) + \int_0^t p(s) \, ds \quad \text{với hầu khắp } t > 0 . $$ {#eq:volt-renewal}
2. Với mỗi $\ell > 0$, ta có $\int_t^{t + \ell} h(s) \, ds \to \frac{\ell}{\mu}$ khi $t \to \infty$.
3. Cho $f$ bị chặn, và lấy phiên bản của $h$ sao cho $h = f + f * h$ đúng tại mọi $t > 0$. Khi đó $h(t) - f(t) \to \frac1\mu$ khi $t \to \infty$. Vậy $h(t) \to \frac1\mu$ khi và chỉ khi $f(t) \to 0$.
:::

::: proof
*Một nhân không còn không điểm.* Với $\operatorname{Re} z \ge 0$ và $z \ne 0$, định lý Fubini cho
$$ \hat G(z) = \int_0^\infty f(s) \, \frac{1 - e^{-zs}}{z} \, ds = \frac{1 - \hat f(z)}{z} . $$
Vậy $z \hat G(z) = 1 - \hat f(z)$, kể cả khi $z = 0$. Đặt $c = f - G$. Hàm này thuộc $L^1$, và
$$ 1 - \hat c(z) = 1 - \hat f(z) + \hat G(z) = (1 + z) \, \hat G(z) \qquad (\operatorname{Re} z \ge 0) . $$ {#eq:volt-renewal-factor}

*Không có không điểm nào.* Ta có $1 + z \ne 0$ và $\hat G(0) = \mu > 0$. Giả sử $\operatorname{Re} z \ge 0$, $z \ne 0$ và $\hat G(z) = 0$. Khi đó $\hat f(z) = 1$, và phần thực của đẳng thức này là
$$ \int_0^\infty f(t) \, \big( 1 - \operatorname{Re} e^{-zt} \big) \, dt = 0 . $$
Hàm dưới dấu tích phân không âm, vì $|e^{-zt}| \le 1$. Vậy $f(t) = 0$ với hầu khắp $t$ có $\operatorname{Re} e^{-zt} \ne 1$. Viết $z = x + iy$. Phương trình $e^{-xt} \cos yt = 1$ với $t > 0$ đòi hỏi $x = 0$ và $yt \in 2\pi\mathbb{Z}$. Với $z \ne 0$, tập các $t$ như vậy nhiều nhất là đếm được. Vậy $f = 0$ hầu khắp nơi, và điều này mâu thuẫn với $\int f = 1$.

*Hàm $p$.* Theo @thm:volt-paley-wiener, nhân giải $q$ của $c$ thuộc $L^1$, và $(1 - \hat c)(1 + \hat q) = 1$ với $\operatorname{Re} z \ge 0$. Đặt $p = f + f * q \in L^1$. Khi đó
$$ \hat p(z) = \hat f(z) \, (1 + \hat q(z)) = \frac{\hat f(z)}{(1 + z) \, \hat G(z)} . $$ {#eq:volt-renewal-p}
Tại $z = 0$, đẳng thức này nói rằng $\int_0^\infty p = \hat p(0) = \frac1\mu$.

*Phần 1.* Đặt $H(t) = p(t) + \int_0^t p(s) \, ds$. Với $\operatorname{Re} z > 0$, biến đổi của $\int_0^t p = (1 * p)(t)$ là $\frac{\hat p(z)}{z}$. Vậy
$$ \hat H(z) = \frac{1 + z}{z} \, \hat p(z) = \frac{\hat f(z)}{z \, \hat G(z)} = \frac{\hat f(z)}{1 - \hat f(z)} . $$
Với $c_0 > 0$, ta có $\int_0^\infty e^{-c_0 t} f(t) \, dt < 1$. Vậy phần 3 của @prop:volt-convolution-resolvent nói rằng $\hat h = \hat f / (1 - \hat f)$ với $\operatorname{Re} z \ge c_0$. Hai biến đổi bằng nhau, và do đó $h = H$ hầu khắp nơi.

*Phần 2.* Đặt $P(t) = \int_0^t p(s) \, ds$, nên $P(t) \to \frac1\mu$. Khi đó $\int_t^{t+\ell} h = P(t + \ell) - P(t) + \int_t^{t + \ell} P(s) \, ds$. Hiệu tiến tới 0, và tích phân cuối tiến tới $\frac\ell\mu$.

*Phần 3.* Trước hết ta chỉ ra rằng $f * q$ liên tục và tiến tới 0. Cho $\varepsilon > 0$, và cho $q_0$ là một hàm bậc thang bằng 0 ngoài $(0, A)$ với $\lVert q - q_0 \rVert_1 < \varepsilon$. Khi đó
$$ |(f * q)(t)| \le \varepsilon \sup f + \sup |q_0| \int_{t - A}^t f(s) \, ds \qquad (t > A) , $$
và tích phân cuối tiến tới 0 vì $f$ khả tích. Vậy $f * q \to 0$. Tương tự, $f * q_0$ liên tục, vì $\int_0^t f$ liên tục, và $f * q$ là giới hạn đều của các hàm như vậy. Cùng lập luận ấy trên $(0, T)$ cho thấy $f * w$ liên tục trên khoảng này với mỗi $w \in L^1(0, T)$. Đặt $H = f + f * q + P$ tại mọi $t > 0$. Các hàm $H - f = f * q + P$ và $f * H$ liên tục, và chúng bằng nhau hầu khắp nơi, vì $H = h$ hầu khắp nơi và $h = f + f * h$. Vậy $H = f + f * H$ tại mọi $t$, và $H$ là phiên bản nói trong khẳng định. Bây giờ $H(t) - f(t) = (f * q)(t) + P(t) \to \frac1\mu$.
:::

Một mật độ bị chặn không nhất thiết tiến tới 0. Chẳng hạn, cho $f$ có giá trị 1 trên các khoảng có độ dài $4^{-n}$ ở gần $n = 1, 2, 3, \dots$, và phần khối lượng còn lại nằm trên $(0, \frac12)$. Kỳ vọng là hữu hạn. Vậy $h - f$ có giới hạn, còn $h$ thì không. Trong các tích phân của phần 2, các đỉnh xuất hiện muộn gần như không đóng góp gì.

::: example ex:volt-renewal-lamps (Tất cả các bước cho các bóng đèn)
Đặt $f(t) = t e^{-t}$, với $\mu = 2$. Khi đó $G(t) = (1 + t) e^{-t}$ và $\hat G(z) = \frac{1}{1 + z} + \frac{1}{(1 + z)^2} = \frac{2 + z}{(1 + z)^2}$. Vậy $1 - \hat c(z) = \frac{2 + z}{1 + z}$, không có không điểm nào với $\operatorname{Re} z \ge 0$. Nghịch đảo của hàm này là $1 - \frac{1}{2 + z}$, nên $q(t) = -e^{-2t}$. Theo @eq:volt-renewal-p
$$ \hat p(z) = \frac{1}{(1 + z)(2 + z)} , \qquad p(t) = e^{-t} - e^{-2t} , \qquad \int_0^\infty p(t) \, dt = 1 - \frac12 = \frac12 . $$
Bây giờ $h(t) = p(t) + \int_0^t p = \big( e^{-t} - e^{-2t} \big) + \big( \frac12 - e^{-t} + \frac12 e^{-2t} \big) = \frac12 (1 - e^{-2t})$. Đây là hàm của @sec:volt-opening.
:::

@fig:volt-renewal cho thấy ba phân phối có cùng kỳ vọng. Phân phối cuối cùng gần với một tuổi thọ không đổi, và lúc đầu tốc độ thay thế ứng với nó có các dao động mạnh.

::: figure fig:volt-renewal {fig=n24-volt-renewal width=0.8}
Mật độ đổi mới $h$ cho một tuổi thọ là tổng của $n$ biến mũ độc lập cường độ $\frac n2$. Kỳ vọng là 2 với mỗi $n$. Với $n = 1$, tốc độ thay thế là hằng số (nét đứt).
:::

*Phân phối không có mật độ.* Nếu mọi giá trị của tuổi thọ nằm trên một lưới $\{d, 2d, 3d, \dots\}$, thì mọi lần thay cũng rơi vào lưới này. *Định lý Blackwell*, được phát biểu ở đây và trong P4 (@thm:renw-blackwell), nói rằng đây là ngoại lệ duy nhất. Với mỗi phân phối khác có kỳ vọng $\mu \le \infty$, số trung bình các lần thay trong $(t, t + \ell]$ tiến tới $\frac\ell\mu$, trong đó $\frac{\ell}{\infty} = 0$. Phần 2 ở trên là trường hợp của một mật độ với kỳ vọng hữu hạn.

::: check chk:volt-renewal
1. Đặt $f(t) = \lambda e^{-\lambda t}$ với $\lambda > 0$. Tính $G$, $c$, $q$ và $p$ khi $\lambda = 1$, và tính $h$ với mỗi $\lambda$.
2. Chứng minh dùng giả thiết tuổi thọ có mật độ ở chỗ nào? Điều gì xảy ra với $\hat f(z) = 1$ nếu tuổi thọ luôn bằng 2 và $\hat f(z)$ được thay bằng $e^{-2z}$?
3. Một bóng đèn sáng từ 1 đến 3 đơn vị thời gian, với mật độ $\frac12$ trên khoảng này. Giới hạn của $h$ là gì?
:::
