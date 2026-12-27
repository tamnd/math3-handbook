---
title: "Tính duy nhất"
source: content/N23-special-functions-asymptotics-approximation/10-laplace-transform/02-lopc-uniqueness.md
source_hash: "2b0a251b"
translator: agent
reviewed_by: ""
---

## Các không điểm lập thành một cấp số cộng

Một hàm chỉnh hình không đồng nhất bằng 0 có thể có vô hạn không điểm, nhưng các không điểm này không có điểm giới hạn nào trong miền của hàm. Một biến đổi phải tuân theo một quy tắc mạnh hơn nhiều. Nếu một biến đổi triệt tiêu tại $s_0 + \ell$, $s_0 + 2\ell$, $s_0 + 3\ell$ và cứ thế tiếp tục, với cùng một bước $\ell > 0$, thì biến đổi ấy bằng 0 ở mọi nơi, và hàm của nó bằng 0 hầu khắp nơi. @fig:lopc-lerch cho thấy các điểm này.

::: figure fig:lopc-lerch {fig=n23-lopc-lerch width=0.95}
Trái: mặt phẳng của $s$ với điểm $s_0$ và các điểm $s_0 + n\ell$, trong đó $n = 1, \dots, 6$. Biến đổi hội tụ trong nửa mặt phẳng được tô màu. Phải: ánh xạ $x = e^{-\ell t}$ đưa nửa đường thẳng $t \ge 0$ về khoảng $(0, 1]$, với $t = \infty$ ứng với $x = 0$. Hàm $e^{-n\ell t}$ trở thành lũy thừa $x^n$, ở đây với $n = 1, 2, 3, 6$.
:::

::: theorem thm:lopc-lerch (Lerch) {lean="none: Mathlib không có định lý duy nhất nào cho biến đổi Laplace của các hàm khả tích địa phương"}
Cho $f$ khả tích địa phương trên $[0, \infty)$, giả sử biến đổi $F$ của $f$ hội tụ tại $s_0 \in \mathbb{C}$, và cho $\ell > 0$. Nếu
$$ F(s_0 + n\ell) = 0 \qquad \text{với } n = 1, 2, 3, \dots , $$
thì $f(t) = 0$ với hầu hết mọi $t \ge 0$.
:::

Ý tưởng nằm ở một phép thế. Với $x = e^{-\ell t}$, các giá trị $F(s_0 + n\ell)$ trở thành các mômen của một hàm trên $[0, 1]$. Nếu $f$ chỉ khả tích địa phương thì hàm này có thể xấu. Vì vậy trước hết ta chuyển sang tích phân $\Phi$, một hàm liên tục và có giới hạn tại vô cực.

::: proof
Đặt $\Phi(t) = \int_0^t e^{-s_0 u} f(u) \, du$ như trong @eq:lopc-phi. Hàm này liên tục trên $[0, \infty)$, và $\Phi(t) \to F(s_0)$ khi $t \to \infty$. Theo @eq:lopc-by-parts với $s - s_0 = n\ell$,
$$ 0 = F(s_0 + n\ell) = n\ell \int_0^\infty e^{-n\ell t} \, \Phi(t) \, dt \qquad (n \ge 1) . $$
Ta thế $x = e^{-\ell t}$, nên $dx = -\ell x \, dt$, và đặt
$$ g(x) = \Phi\Big( {-\frac{\ln x}{\ell}} \Big) \quad (0 < x \le 1) , \qquad g(0) = F(s_0) . $$
Khi đó $g$ liên tục trên $[0, 1]$, kể cả tại 0, và
$$ \int_0^1 x^{n-1} g(x) \, dx = 0 \qquad (n = 1, 2, 3, \dots) . $$
Vậy mọi mômen của $g$ bằng 0. Các lũy thừa là thực, nên điều này đúng cho phần thực và cho phần ảo của $g$. Theo @prop:sw-moments, cả hai phần đều bằng 0. Do đó $\Phi(t) = 0$ với mọi $t \ge 0$.

Theo định lý Lebesgue (@thm:ldiff-ftc), $\Phi'(t) = e^{-s_0 t} f(t)$ với hầu hết mọi $t$. Vì $\Phi = 0$ và $e^{-s_0 t} \ne 0$, ta được $f(t) = 0$ với hầu hết mọi $t$.
:::

Đây là **định lý Lerch**. Sự hội tụ tại $s_0$ cho ta giá trị của $g$ tại 0, và phần còn lại là việc của các mômen. Các mômen xác định một hàm liên tục, theo định lý Weierstrass về xấp xỉ bằng đa thức.

::: corollary cor:lopc-unique (Một biến đổi xác định hàm của nó) {lean="none: Mathlib không có định lý duy nhất nào cho biến đổi Laplace của các hàm khả tích địa phương"}
Cho $f$ và $g$ khả tích địa phương trên $[0, \infty)$. Giả sử có một số thực $a$ sao cho cả hai biến đổi hội tụ với $s > a$ thực và bằng nhau ở đó. Khi đó $f = g$ hầu khắp nơi. Nếu ngoài ra $f$ và $g$ liên tục phải tại mỗi điểm của $[0, \infty)$, thì $f(t) = g(t)$ với mọi $t \ge 0$.
:::

::: proof
Biến đổi của $f - g$ hội tụ với $s > a$ và bằng 0. Ta áp dụng @thm:lopc-lerch với $s_0 = a + 1$ và $\ell = 1$. Vậy $f = g$ bên ngoài một tập $N$ có độ đo 0. Mỗi khoảng $(t, t + \varepsilon)$ chứa những điểm nằm ngoài $N$, nên tính liên tục phải cho $f(t) = g(t)$ với mọi $t \ge 0$.
:::

Điều này lấp chỗ trống của N4. Cuốn ấy nói rằng hai hàm liên tục có cấp mũ và có cùng một biến đổi tại mọi $s$ đủ lớn thì bằng nhau, và phát biểu điều này mà không chứng minh. Hệ quả trên mạnh hơn: các hàm không cần bị chặn bởi một hàm mũ, và chỉ cần các biến đổi trùng nhau tại các điểm $a + 1, a + 2, a + 3, \dots$ và hội tụ tại $a + 1$. Vậy bước cuối cùng của phương pháp, bước tra bảng, là an toàn.

## Một phương pháp tính tích phân

Tính duy nhất cũng giúp tính các tích phân. Nếu một tích phân phụ thuộc một tham số $t$, ta lấy biến đổi theo $t$. Nếu kết quả có trong bảng thì ta biết tích phân.

::: example ex:lopc-cosine-integral (Một tích phân có tham số)
Đặt
$$ f(t) = \int_0^\infty \frac{\cos tx}{1 + x^2} \, dx \qquad (t \ge 0) . $$
Theo định lý hội tụ bị trội (@thm:mct-dominated), $f$ liên tục, và $|f(t)| \le \frac\pi2$. Cho $s > 0$. Hàm $\frac{e^{-st} \cos tx}{1 + x^2}$ khả tích trên góc phần tư $t, x > 0$, nên ta có thể đổi thứ tự lấy tích phân (@thm:fub-fubini). Với $\mathcal{L}\{\cos xt\} = \frac{s}{s^2 + x^2}$, ta được
$$ F(s) = \int_0^\infty \frac{s}{(s^2 + x^2)(1 + x^2)} \, dx . $$
Với $s \ne 1$, phép phân tích thành phân thức đơn giản theo $x^2$ cho
$$ F(s) = \frac{s}{s^2 - 1} \int_0^\infty \Big( \frac{1}{1 + x^2} - \frac{1}{s^2 + x^2} \Big) dx = \frac{s}{s^2 - 1} \cdot \frac\pi2 \Big( 1 - \frac1s \Big) = \frac\pi2 \cdot \frac{1}{s + 1} . $$
Đây là biến đổi của $\frac\pi2 e^{-t}$, với mọi $s > 1$. Cả hai hàm đều liên tục. Theo @cor:lopc-unique, $f(t) = \frac\pi2 e^{-t}$ với mỗi $t \ge 0$.
:::

## Những gì định lý loại trừ

Định lý nói rằng một số hàm của $s$ không phải là biến đổi. Hàm $\sin \pi s$ bằng 0 tại $1, 2, 3, \dots$, nên không có tích $G(s) \sin \pi s$ nào là một biến đổi, nếu $G$ chỉnh hình trong một nửa mặt phẳng $\operatorname{Re} s > a$ và không đồng nhất bằng 0. Hàm $e^{-s^2}$ không có không điểm nào, nhưng cũng không phải là một biến đổi, vì một lý do khác. Theo @eq:lopc-by-parts, một biến đổi là $O(|s|)$ trên mỗi đường thẳng $\operatorname{Re} s = c$ nằm trong nửa mặt phẳng của biến đổi ấy. Môđun của $e^{-s^2}$ tại $s = c + iy$ là $e^{y^2 - c^2}$, và đại lượng này tăng nhanh hơn nhiều.

::: pitfall pit:lopc-vertical-zeros (Hướng của bước là quan trọng)
Hàm $f = 1$ trên $[0, 1]$ và $f = 0$ trên $(1, \infty)$ có biến đổi $F(s) = \frac{1 - e^{-s}}{s}$. Biến đổi này triệt tiêu tại $2\pi i n$ với $n = 1, 2, 3, \dots$, trong khi $f \ne 0$. Đây không phải là mâu thuẫn, vì bước $2\pi i$ không phải là một số dương. Với một bước ảo, phép thế $x = e^{-\ell t}$ cuộn nửa đường thẳng quanh một đường tròn.
:::

::: check chk:lopc-uniqueness
1. Các biến đổi của $f$ và $g$ hội tụ tại $s = 1$, và $F(n) = G(n)$ với mọi số nguyên chẵn $n \ge 2$. Có phải $f = g$ hầu khắp nơi không?
2. Có hay không một hàm $f$ khả tích địa phương sao cho $F(s) = \frac{\sin \pi s}{s^2 + 1}$ với mọi $s > 0$ thực?
3. Chỗ nào trong chứng minh dùng việc biến đổi hội tụ tại $s_0$, chứ không chỉ tại $s_0 + \ell, s_0 + 2\ell, \dots$?
:::
