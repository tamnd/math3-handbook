---
title: "Định lý ba đường thẳng"
source: content/N13-harmonic-analysis/02-interpolation-of-operators/02-hip-three-lines.md
source_hash: "10438806"
translator: agent
reviewed_by: ""
---

Gọi $S = \{ z \in \mathbb{C} : 0 \le \operatorname{Re} z \le 1 \}$, một dải đóng. Khi đi với một độ đo, như trong $S(\mu)$ và $S(\nu)$, chữ này vẫn chỉ các hàm đơn giản. Nguyên lý môđun cực đại chặn một hàm giải tích trên một miền bị chặn bởi các giá trị của nó trên biên. Dải này không bị chặn, nên chứng minh sau đây nhân hàm với một thừa số tiến tới $0$ ở vô cực.

::: theorem thm:hip-three-lines (Định lý ba đường thẳng)
Cho $F$ là một hàm liên tục và bị chặn trên $S$, chỉnh hình bên trong $S$. Với $0 \le x \le 1$ đặt $M_x = \sup_{y \in \mathbb{R}} |F(x + iy)|$. Khi đó
$$ M_x \le M_0^{1 - x} M_1^{x} \qquad (0 < x < 1) . $$ {#eq:hip-three-lines}
:::

::: proof
Cho $\delta > 0$, và đặt $m_0 = M_0 + \delta$ và $m_1 = M_1 + \delta$, để không số nào bằng $0$. Với $\varepsilon > 0$ đặt
$$ G(z) = F(z) \, m_0^{z - 1} m_1^{-z} , \qquad G_\varepsilon(z) = G(z) \, e^{\varepsilon (z^2 - 1)} . $$
Với $z = x + iy$ ta có $|m_0^{z-1} m_1^{-z}| = m_0^{x-1} m_1^{-x}$. Vậy $G$ bị chặn, chẳng hạn $|G| \le K$, và $|G| \le 1$ trên hai cạnh $x = 0$ và $x = 1$ của dải.

Tiếp theo, $\operatorname{Re}(z^2 - 1) = x^2 - 1 - y^2 \le -y^2$ trên $S$, nên $|G_\varepsilon(z)| \le |G(z)| \, e^{-\varepsilon y^2}$. Chọn $R$ với $K e^{-\varepsilon R^2} \le 1$. Khi đó $|G_\varepsilon| \le 1$ trên bốn cạnh của hình chữ nhật $0 \le x \le 1$, $|y| \le R$, và theo @cor:cif-maximum-boundary cũng ở bên trong nó. Với $|y| \ge R$, cận đó cũng đúng theo cách chọn $R$. Vậy $|G_\varepsilon| \le 1$ trên $S$ với mỗi $\varepsilon > 0$.

Với $z$ cố định, cho $\varepsilon \to 0$. Khi đó $|G(z)| \le 1$, tức là $|F(z)| \le m_0^{1-x} m_1^{x}$. Bây giờ cho $\delta \to 0$.
:::

::: lean thm:hip-three-lines
:::

Đây là **định lý ba đường thẳng** của Hadamard. Nó đúng với mỗi dải $a \le \operatorname{Re} z \le b$ sau phép thế $z \mapsto a + (b - a) z$. Vậy $x \mapsto \log M_x$ lồi trên $[0, 1]$, nếu $F$ khác $0$.

::: example ex:hip-three-lines (Hai hàm)
Cho $m_0, m_1 > 0$ và $F(z) = m_0^{1-z} m_1^{z}$. Khi đó $M_x = m_0^{1-x} m_1^x$, nên định lý cho cận tốt nhất trong các cận chỉ dùng $M_0$ và $M_1$.

Cho $F(z) = e^{3z^2 - 2z}$. Ở đây $M_x = e^{3x^2 - 2x}$, $M_0 = 1$ và $M_1 = e$. Định lý nói rằng $M_x \le e^x$. Tại $x = \frac13$ hai vế của @eq:hip-three-lines là $0.7165$ và $1.3956$. @fig:hip-three-lines cho thấy hai đường cong.
:::

::: figure fig:hip-three-lines {fig=n13-hip-three-lines width=0.7}
Cận trên đúng $M_x$ của $|e^{3z^2 - 2z}|$ trên đường thẳng $\operatorname{Re} z = x$, theo thang lôgarit. Đường cong $\log M_x = 3x^2 - 2x$ lồi và nằm dưới dây cung của nó từ $x = 0$ đến $x = 1$.
:::

## Độ tăng nào được phép

Định lý sai nếu không có điều kiện về độ tăng của $F$. Lấy $F(z) = e^{-i e^{\pi i z}}$. Với $z = x + iy$ ta có $-i e^{\pi i z} = e^{-\pi y} (\sin \pi x - i \cos \pi x)$, nên
$$ |F(x + iy)| = \exp\big( e^{-\pi y} \sin \pi x \big) . $$ {#eq:hip-bad-growth}
Trên hai cạnh của dải ta có $|F| = 1$. Trên đường thẳng $x = \frac12$ độ lớn của nó là $\exp(e^{\pi |y|})$ với $y < 0$.

::: proposition prop:hip-growth (Ba đường thẳng với độ tăng) {lean="none: Mathlib has the bounded case, and its Phragmen-Lindelof file has a strip version with other hypotheses"}
Cho $F$ là một hàm liên tục trên $S$ và chỉnh hình bên trong $S$. Giả sử có các hằng số $A \ge 0$ và $0 \le a < \pi$ với
$$ |F(x + iy)| \le \exp\big( A e^{a |y|} \big) \qquad (0 \le x \le 1, \ y \in \mathbb{R}) . $$ {#eq:hip-growth}
Nếu $|F| \le M_0$ trên $\operatorname{Re} z = 0$ và $|F| \le M_1$ trên $\operatorname{Re} z = 1$, thì @eq:hip-three-lines đúng.
:::

::: proof
Cho $G$ như trong chứng minh trước. Nó thỏa mãn @eq:hip-growth với một $A$ khác. Cho $a < b < \pi$, và đặt $G_\varepsilon(z) = G(z) \exp\big( {-2\varepsilon} \cos( b (z - \frac12) ) \big)$. Phần thực của $\cos(b(z - \frac12))$ là $\cos(b(x - \frac12)) \cosh(by) \ge \cos(\frac b2) \cosh(by)$, và $c = \cos \frac b2 > 0$ vì $b < \pi$. Vậy
$$ |G_\varepsilon(x + iy)| \le |G(x + iy)| \, e^{-2\varepsilon c \cosh(by)} \le \exp\big( A e^{a|y|} - \varepsilon c \, e^{b|y|} \big) . $$
Vế phải tiến tới $0$ khi $|y| \to \infty$, vì $b > a$, và $|G_\varepsilon| \le |G| \le 1$ trên hai cạnh của dải. Như trước, nguyên lý cực đại cho $|G_\varepsilon| \le 1$ trên $S$, và $\varepsilon \to 0$ cho $|G| \le 1$.
:::

Hàm của @eq:hip-bad-growth có $a = \pi$, nên ta không thể làm yếu $a < \pi$ thành $a \le \pi$. Ánh xạ $z \mapsto e^{i\theta z}$ đưa dải vào một hình quạt có góc $\theta$. Ở vô cực điều kiện này trở thành điều kiện của @prop:uncp-phragmen-lindelof.

::: check chk:hip-three-lines
1. Cho $F(z) = \frac{1}{1 + z}$. Tìm $M_x$, và kiểm tra rằng $\log M_x$ lồi.
2. Giả sử $F$ như trong định lý và $M_0 = 0$. Khi đó $F$ là hàm nào?
3. Trong hai hàm $e^{z^2}$ và $e^{-z^2}$, hàm nào bị chặn trên $S$? Có áp dụng được @prop:hip-growth cho hàm kia không?
:::
