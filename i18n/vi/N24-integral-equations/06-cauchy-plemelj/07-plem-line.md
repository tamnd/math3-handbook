---
title: "Đường thẳng"
source: content/N24-integral-equations/06-cauchy-plemelj/07-plem-line.md
source_hash: "aa37a2e7"
translator: agent
reviewed_by: ""
---

Đường thẳng thực không phải là một đường cong kín, nhưng đơn giản hơn: đường thẳng không có độ cong. Nửa mặt phẳng trên ở bên trái đường thẳng này, nếu ta chạy trên đường thẳng từ $-\infty$ đến $\infty$. Câu hỏi mới là điều gì xảy ra ở vô cực. Ta lấy các mật độ trong $L^2(\mathbb{R})$ thỏa mãn một điều kiện Hölder:
$$ \varphi \in L^2(\mathbb{R}) , \qquad |\varphi(x) - \varphi(x')| \le N |x - x'|^\alpha \quad (x, x' \in \mathbb{R}) , $$ {#eq:plem-line-class}
với $0 < \alpha \le 1$ và một số $N$. Ta viết $\varphi \in L^2(\mathbb{R}) \cap C^\alpha(\mathbb{R})$. Một hàm như thế bị chặn: nếu $|\varphi(x)| = b$, thì $|\varphi| \ge \frac b2$ trên một khoảng quanh $x$, có độ dài chỉ phụ thuộc vào $b$, $N$ và $\alpha$ và tăng theo $b$, mà $\int |\varphi|^2$ hữu hạn. Vậy $\varphi$ cũng thỏa mãn một điều kiện Hölder với mỗi số mũ nhỏ hơn.

Với $z$ ở ngoài đường thẳng và $x \in \mathbb{R}$, đặt
$$ \Phi(z) = \frac{1}{2\pi i} \int_{-\infty}^\infty \frac{\varphi(\tau)}{\tau - z} \, d\tau , \qquad (S\varphi)(x) = \frac{1}{\pi i} \operatorname{PV} \int_{-\infty}^\infty \frac{\varphi(\tau)}{\tau - x} \, d\tau = \frac{1}{\pi i} \int_0^\infty \frac{\varphi(x + u) - \varphi(x - u)}{u} \, du . $$ {#eq:plem-line-integrals}
Giá trị chính có phần bỏ ra $|\tau - x| \le \varepsilon$. Mọi tích phân hội tụ tuyệt đối ở vô cực theo bất đẳng thức Cauchy-Schwarz, vì $\frac1u$ bình phương khả tích với $u > 1$. Tích phân cuối cùng hội tụ tại 0 theo @eq:plem-line-class. Hàm $\Phi$ chỉnh hình ở ngoài đường thẳng: trên $[-R, R]$, đây là @prop:cif-integral-holomorphic, và phần còn lại nhỏ, đều trên các tập compact gồm các điểm $z$.

::: proposition prop:plem-line (Các công thức bước nhảy trên đường thẳng) {lean="none: thư viện không có biến đổi Hilbert và không có giá trị biên của tích phân Cauchy"}
Cho $\varphi \in L^2(\mathbb{R}) \cap C^\alpha(\mathbb{R})$ với $0 < \alpha \le 1$.

1. Hàm $\Phi$ có các mở rộng liên tục từ nửa mặt phẳng trên và từ nửa mặt phẳng dưới lên đường thẳng. Các giá trị của hai mở rộng này trên đường thẳng là các hàm bị chặn, và
$$ \Phi^+ = \tfrac12 \varphi + \tfrac12 S\varphi , \qquad \Phi^- = -\tfrac12 \varphi + \tfrac12 S\varphi . $$ {#eq:plem-line-jump}
2. Ta có $S\varphi = i \, H\varphi$ hầu khắp nơi, trong đó $H$ là biến đổi Hilbert của @def:plch-hilbert. Vậy $S = iH$ mở rộng được thành một toán tử unita trên $L^2(\mathbb{R})$ với $S^2 = I$.
:::

::: proof
*Phần 1.* Ta có thể giả sử $\alpha < 1$. Cho $z = x + iy$ với $y > 0$, và $\tau = x + u$. Từ
$$ \frac{1}{\tau - z} = \frac{1}{u - iy} = \frac{u}{u^2 + y^2} + \frac{iy}{u^2 + y^2} $$ {#eq:plem-line-kernel}
ta được
$$ \Phi(x + iy) = \frac{1}{2\pi} \int_{-\infty}^\infty \frac{y \, \varphi(x + u)}{u^2 + y^2} \, du + \frac{1}{2\pi i} \int_0^\infty \big( \varphi(x + u) - \varphi(x - u) \big) \, \frac{u}{u^2 + y^2} \, du . $$ {#eq:plem-line-parts}
Vì $\int_{-\infty}^\infty \frac{y \, du}{u^2 + y^2} = \pi$, số hạng thứ nhất khác $\frac12 \varphi(x)$ không quá
$$ \frac{N}{2\pi} \int_{-\infty}^\infty \frac{y |u|^\alpha}{u^2 + y^2} \, du = \frac{N y^\alpha}{2\pi} \int_{-\infty}^\infty \frac{|v|^\alpha}{1 + v^2} \, dv . $$
Số hạng thứ hai chỉ khác $\frac12 (S\varphi)(x)$ ở thừa số $\frac{u}{u^2 + y^2}$ thay cho $\frac1u$, và $\frac1u - \frac{u}{u^2 + y^2} = \frac{y^2}{u(u^2 + y^2)}$. Với $u \le 1$, ta dùng $|\varphi(x + u) - \varphi(x - u)| \le N (2u)^\alpha$, và với $u \ge 1$, ta dùng bất đẳng thức Cauchy-Schwarz. Vậy hiệu có môđun không vượt quá
$$ \frac{2^\alpha N}{2\pi} \int_0^1 \frac{u^{\alpha - 1} y^2}{u^2 + y^2} \, du + \frac{y^2}{2\pi} \cdot 2 \lVert \varphi \rVert_2 \le B \, (y^\alpha + y^2) , $$
trong đó $B$ không phụ thuộc vào $x$. Phép thế $u = yv$ cho cận thứ nhất. Vậy $\Phi(x + iy) \to \frac12 \varphi(x) + \frac12 (S\varphi)(x)$ khi $y \to 0+$, đều theo $x$. Giới hạn này liên tục vì là giới hạn đều của các hàm liên tục, và mở rộng của $\Phi$ liên tục. Cũng theo hai bất đẳng thức ấy, hàm $S\varphi$ bị chặn. Với $y < 0$, số hạng thứ nhất trong @eq:plem-line-parts đổi dấu, còn số hạng thứ hai không thay đổi.

*Phần 2.* Cho $H_\varepsilon$ là toán tử của @prop:plch-principal-value. Với $\tau = x - y$, ta có
$$ H_\varepsilon \varphi(x) = \frac1\pi \int_{\varepsilon < |y| < 1/\varepsilon} \frac{\varphi(x - y)}{y} \, dy = -\frac1\pi \int_{\varepsilon < |\tau - x| < 1/\varepsilon} \frac{\varphi(\tau)}{\tau - x} \, d\tau \to -\frac1\pi \cdot \pi i \, (S\varphi)(x) = -i \, (S\varphi)(x) $$
với mỗi $x$. Theo @prop:plch-principal-value, $H_\varepsilon f \to Hf$ trong $L^2$ với $f \in L^1 \cap L^2$. Chứng minh của mệnh đề đó cho thấy rằng $H_\varepsilon$ là tích chập với một hàm khả tích có biến đổi Fourier bị chặn bởi 2. Vậy $\lVert H_\varepsilon f \rVert_2 \le 2 \lVert f \rVert_2$ với mọi $f \in L^2(\mathbb{R})$. Vì $L^1 \cap L^2$ trù mật, $H_\varepsilon f \to Hf$ trong $L^2$ với mỗi $f \in L^2(\mathbb{R})$. Một dãy con hội tụ hầu khắp nơi, nên $H\varphi = -i S\varphi$ hầu khắp nơi. Theo @thm:plch-hilbert-unitary, $H$ là unita với $H^2 = -I$. Vậy $iH$ là unita, và $(iH)^2 = I$.
:::

Qua biến đổi Fourier, $H$ là phép nhân với $-i \operatorname{sgn} \xi$, và do đó $S$ là phép nhân với $\operatorname{sgn} \xi$. Đây là cùng một bức tranh như trên đường tròn, nơi $S$ nhân các hệ số với 1 khi $n \ge 0$ và với $-1$ khi $n < 0$.

## Các công thức với $i0$

Cho $\psi \in L^2(\mathbb{R}) \cap C^\alpha(\mathbb{R})$, chẳng hạn một hàm khả vi liên tục có giá compact. Tích phân của $\frac{\psi(x)}{x - i\varepsilon}$ là $2\pi i \, \Phi(i\varepsilon)$ ứng với mật độ $\psi$. Vậy @eq:plem-line-jump tại điểm 0 nói rằng
$$ \lim_{\varepsilon \to 0+} \int_{-\infty}^\infty \frac{\psi(x)}{x \mp i\varepsilon} \, dx = \operatorname{PV} \int_{-\infty}^\infty \frac{\psi(x)}{x} \, dx \pm \pi i \, \psi(0) . $$ {#eq:plem-i-zero}
Các nhà vật lý viết điều này như một đẳng thức giữa các nhân:
$$ \frac{1}{x \mp i0} = \operatorname{PV} \frac1x \pm \pi i \, \delta(x) . $$ {#eq:plem-dirac}
Ở đây $\delta$ là [[dirac-delta-distribution|delta Dirac]]. Đẳng thức này có nghĩa là @eq:plem-i-zero đúng với mỗi hàm $\psi$ như thế, và không có nghĩa gì hơn. Hình vẽ của @eq:plem-line-kernel cho thấy cả hai số hạng. Phần thực của $\frac{1}{x - i\varepsilon}$ là hàm lẻ và trông như $\frac1x$ ở xa 0. Phần ảo là một đỉnh nhọn có diện tích $\pi$ (@fig:plem-line).

::: figure fig:plem-line {fig=n24-plem-line width=0.95}
Phần thực $\frac{x}{x^2 + \varepsilon^2}$ (bên trái) và phần ảo $\frac{\varepsilon}{x^2 + \varepsilon^2}$ (bên phải) của $\frac{1}{x - i\varepsilon}$ với $\varepsilon = 0.4$, $0.2$ và $0.1$.
:::

::: example ex:plem-gauss (Thử với một hàm Gauss)
Cho $\psi(x) = e^{-x^2}$. Khi đó $\frac{\psi(x)}{x}$ là hàm lẻ, nên giá trị chính của nó bằng 0, và $\psi(0) = 1$. Vậy
$$ \lim_{\varepsilon \to 0+} \int_{-\infty}^\infty \frac{e^{-x^2}}{x - i\varepsilon} \, dx = \pi i . $$
Với $\varepsilon = 0.1$, $0.01$ và $0.001$, một chương trình cho $2.81630 i$, $3.10646 i$ và $3.13805 i$, còn $\pi = 3.14159$. Sai số gần bằng $2 \sqrt\pi \, \varepsilon$.
:::

## Phần thực và phần ảo

::: corollary cor:plem-half-plane (Các hàm trong nửa mặt phẳng) {lean="none: dựa trên prop:plem-line"}
Cho $F$ liên tục và bị chặn với $\operatorname{Im} z \ge 0$ và chỉnh hình với $\operatorname{Im} z > 0$, trong đó $F(iy) \to 0$ khi $y \to \infty$. Giả sử $f(x) = F(x)$ trên đường thẳng thỏa mãn @eq:plem-line-class, và viết $f = u + iv$ với $u$ và $v$ thực. Khi đó $Sf = f$, và hầu khắp nơi
$$ Hu = v , \qquad Hv = -u . $$ {#eq:plem-conjugate-pair}
:::

::: proof
Gọi $\Phi$ là tích phân Cauchy của $f$. Đặt $G = F - \Phi$ trong nửa mặt phẳng trên và $G = -\Phi$ trong nửa mặt phẳng dưới. Trên đường thẳng, các giới hạn là $f - \Phi^+$ và $-\Phi^-$, và chúng bằng nhau theo @eq:plem-line-jump. Vậy $G$ liên tục trên mặt phẳng, và theo @lem:plem-glue, $G$ là hàm nguyên. Hàm $\Phi$ bị chặn với $|\operatorname{Im} z| \ge 1$ theo bất đẳng thức Cauchy-Schwarz, và với $0 < |\operatorname{Im} z| < 1$ theo các giới hạn đều của @prop:plem-line. Vậy $G$ bị chặn, và là hằng số theo @thm:cif-liouville. Cũng bất đẳng thức ấy cho $\Phi(iy) \to 0$ khi $y \to \infty$. Vậy hằng số này bằng 0. Do đó $\Phi = 0$ trong nửa mặt phẳng dưới, $\Phi^- = 0$ và $Sf = f$. Theo @prop:plem-line, $H(u + iv) = -i(u + iv) = v - iu$. Vì $H$ biến các hàm thực thành các hàm thực, ta có thể so sánh phần thực và phần ảo.
:::

Vậy phần thực của một hàm như thế trên đường thẳng xác định phần ảo. Trong vật lý, các phương trình này được gọi là các hệ thức tán sắc. Ở đó $F$ mô tả một vật liệu phản ứng thế nào với một sóng có tần số $x$. Hàm này chỉnh hình trong một nửa mặt phẳng, vì phản ứng không thể đến trước nguyên nhân.

::: check chk:plem-line
1. Biểu diễn $\lim_{\varepsilon \to 0+} \int_{-\infty}^\infty \frac{e^{-x^2}}{x - 1 + i\varepsilon} \, dx$ qua một giá trị chính.
2. Có hàm $\varphi \ne 0$ nào trong $L^2(\mathbb{R}) \cap C^1(\mathbb{R})$ nhận giá trị thực và có $S\varphi = \varphi$ không?
3. Vì sao ta cần @eq:plem-line-class với một điều kiện ở vô cực, chứ không chỉ điều kiện Hölder?
:::
