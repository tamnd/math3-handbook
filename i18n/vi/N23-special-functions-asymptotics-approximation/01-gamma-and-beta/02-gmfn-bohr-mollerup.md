---
title: "Hai định lý về tính duy nhất"
source: content/N23-special-functions-asymptotics-approximation/01-gamma-and-beta/02-gmfn-bohr-mollerup.md
source_hash: "dbd758a7"
translator: agent
reviewed_by: ""
---

## Các hàm có lôgarit lồi

::: definition def:gmfn-log-convex (Hàm lồi loga) {lean="none: Mathlib không có tên cho tính chất này"}
Cho $I$ là một khoảng. Hàm $f \colon I \to (0, \infty)$ là một **hàm lồi loga** nếu $\ln f$ lồi trên $I$. Điều này có nghĩa là
$$ f\big( \lambda x + (1 - \lambda) y \big) \le f(x)^\lambda f(y)^{1 - \lambda} \qquad \text{với mọi } x, y \in I \text{ và } 0 \le \lambda \le 1 . $$ {#eq:gmfn-log-convex}
:::

Vế phải là một trung bình nhân có trọng số. Trung bình này không vượt quá trung bình cộng $\lambda f(x) + (1 - \lambda) f(y)$, theo tính lồi của hàm mũ (@prop:jensen-finite). Vậy một hàm lồi loga là hàm lồi. Mệnh đề đảo là sai: hàm $f(x) = x$ lồi trên $(0, \infty)$, còn $\ln x$ lõm.

Nếu $f$ khả vi hai lần trên một khoảng mở, thì $(\ln f)'' = (f'' f - f'^2) / f^2$. Vậy $f$ lồi loga khi và chỉ khi $f'' f \ge f'^2$, theo @prop:convex-second-derivative.

::: proposition prop:gmfn-gamma-log-convex (Hàm gamma là hàm lồi loga) {lean="none: liên kết với kết quả tương ứng của Mathlib sẽ có cùng với mô-đun Lean"}
Hàm $\Gamma$ lồi loga trên $(0, \infty)$.
:::

::: proof
Cho $x, y > 0$ và $0 < \lambda < 1$. Trong tích phân Euler ta tách hàm dưới dấu tích phân thành hai thừa số:
$$ \Gamma\big( \lambda x + (1 - \lambda) y \big) = \int_0^\infty \big( t^{x - 1} e^{-t} \big)^\lambda \big( t^{y - 1} e^{-t} \big)^{1 - \lambda} \, dt . $$
Ta áp dụng bất đẳng thức Hölder (@thm:lsp-holder) với các số mũ liên hợp $\frac1\lambda$ và $\frac{1}{1 - \lambda}$. Vế phải không vượt quá $\Gamma(x)^\lambda \Gamma(y)^{1 - \lambda}$. Với $\lambda = 0$ và $\lambda = 1$ thì không có gì phải chứng minh.
:::

## Định lý Bohr-Mollerup

Với $n \ge 1$ và $x > 0$ đặt
$$ L_n(x) = \frac{n^x \, n!}{x (x + 1) \cdots (x + n)} . $$ {#eq:gmfn-gauss-quotient}
Đây là phân thức trong công thức giới hạn của Gauss (@eq:gz-gauss). Chứng minh sau đây tìm lại phân thức này, chỉ từ tính lồi.

::: theorem thm:gmfn-bohr-mollerup (Bohr và Mollerup) {lean="none: liên kết với định lý tương ứng của Mathlib sẽ có cùng với mô-đun Lean"}
Cho $f \colon (0, \infty) \to (0, \infty)$ là một hàm lồi loga thỏa mãn $f(1) = 1$ và $f(x + 1) = x f(x)$ với mọi $x > 0$. Khi đó $f = \Gamma$ trên $(0, \infty)$.
:::

Đây là **định lý Bohr-Mollerup**. N5 có định lý này trong @exr:gz-bohr-mollerup. Ở đây chúng tôi trình bày chứng minh đầy đủ, vì chương này dùng định lý và các bất đẳng thức trong chứng minh của nó.

Kế hoạch như sau. Trên một khoảng giữa hai số nguyên, các hệ số góc của $\ln f$ nằm giữa hai hệ số góc chỉ do các giai thừa xác định. Ta lấy khoảng ấy ở xa về bên phải, nơi hai hệ số góc này gần như bằng nhau. Sau đó quy tắc $f(x + 1) = x f(x)$ đưa kết quả trở về $(0, 1]$. @fig:gmfn-chords cho thấy hai hệ số góc trong trường hợp đầu tiên, $n = 1$.

::: figure fig:gmfn-chords {fig=n23-gmfn-chords width=0.72}
Hàm $\ln \Gamma$ trên $[1, 3]$ (nét đậm) và hai đường thẳng kẹp nó trên $[2, 3]$. Đường thẳng phía dưới đi qua các điểm tại $1$ và $2$, và có hệ số góc $\ln 1 = 0$. Đường thẳng phía trên đi qua các điểm tại $2$ và $3$, và có hệ số góc $\ln 2$. Tại $x = 2.4$ các giá trị là $0$, $\ln \Gamma(2.4) = 0.2169$ và $0.4 \ln 2 = 0.2773$.
:::

::: proof
Đặt $g = \ln f$. Quy tắc cho $f(m) = (m - 1)!$ với mỗi số nguyên $m \ge 1$, và do đó $g(m + 1) - g(m) = \ln m$. Cố định $n \ge 1$ và $0 < x \le 1$.

*Hai hệ số góc.* Tất cả các điểm $n$, $n + 1$, $n + 1 + x$ và $n + 2$ đều dương. Các hệ số góc của các dây cung của hàm lồi $g$ tăng dần (@lem:mvt-three-chords), trước hết đối với các điểm $n < n + 1 < n + 1 + x$ và sau đó đối với $n + 1 < n + 1 + x \le n + 2$. Vậy
$$ \ln n \le \frac{g(n + 1 + x) - g(n + 1)}{x} \le \ln (n + 1) . $$
Với $x = 1$, bất đẳng thức thứ hai là một đẳng thức. Ta nhân với $x$, cộng $g(n + 1) = \ln n!$ và lấy hàm mũ:
$$ n^x \, n! \le f(n + 1 + x) \le (n + 1)^x \, n! . $$ {#eq:gmfn-two-slopes}

*Trở về $(0, 1]$.* Quy tắc, được dùng $n + 1$ lần, cho $f(n + 1 + x) = x (x + 1) \cdots (x + n) f(x)$. Ta chia cho tích này:
$$ L_n(x) \le f(x) \le L_n(x) \Big( 1 + \frac1n \Big)^x . $$ {#eq:gmfn-gauss-bounds}

*Giới hạn.* Vì $(1 + \frac1n)^x \to 1$ khi $n \to \infty$, các số $L_n(x)$ hội tụ, và $f(x) = \lim_{n \to \infty} L_n(x)$ với $0 < x \le 1$. Giới hạn này không phụ thuộc vào $f$. Hàm $\Gamma$ thỏa mãn tất cả các giả thiết, theo @prop:gmfn-gamma-log-convex, nên $f = \Gamma$ trên $(0, 1]$. Khi đó quy tắc cho $f = \Gamma$ trên $(1, 2]$, trên $(2, 3]$, và cứ thế tiếp tục.
:::

Chứng minh này cho ta nhiều hơn chính định lý. Ta có thể lấy $f = \Gamma$ trong @eq:gmfn-gauss-bounds.

::: corollary cor:gmfn-gauss-bounds (Các cận cho hàm gamma) {lean="none: Mathlib không có phát biểu với hai vế này"}
Với $0 < x \le 1$ và mỗi số nguyên $n \ge 1$,
$$ L_n(x) \le \Gamma(x) \le L_n(x) \Big( 1 + \frac1n \Big)^x . $$
:::

::: example ex:gmfn-gamma-half (Các cận cho giá trị tại một phần hai)
Lấy $x = \frac12$. Với $n = 1$, $L_1(\frac12) = \frac{1}{\frac12 \cdot \frac32} = \frac43$, và cận trên là $\frac43 \sqrt2 = 1.8856$. Với $n = 10$ các cận là $1.70928$ và $1.79270$, và với $n = 100$ các cận là $1.76584$ và $1.77465$. Giá trị chính xác là $\Gamma(\frac12) = \sqrt\pi = 1.7724539$. Hai cận khác nhau bởi thừa số $(1 + \frac1n)^{1/2} \approx 1 + \frac{1}{2n}$. Vậy 100 thừa số cho khoảng hai chữ số thập phân đúng. @sec:gmfn-computing có các phương pháp nhanh hơn.
:::

::: pitfall pit:gmfn-convex-not-enough (Tính lồi của chính hàm số là không đủ)
Chỉ riêng tính lồi của $f$ là không đủ. Đặt $f(x) = \Gamma(x) (1 + \varepsilon \sin 2\pi x)$ với $\varepsilon > 0$. Khi đó
$$ \frac{f''}{\Gamma} = \frac{\Gamma''}{\Gamma} \, (1 + \varepsilon \sin 2\pi x) + 4\pi \varepsilon \, \frac{\Gamma'}{\Gamma} \cos 2\pi x - 4\pi^2 \varepsilon \sin 2\pi x . $$
Với $\varepsilon = 0.005$ biểu thức này dương với mọi $x > 0$, như @exr:gmfn-digamma-shape chỉ ra. Vậy $f$ lồi, $f(1) = 1$ và $f(x + 1) = x f(x)$, nhưng $f \ne \Gamma$. Theo định lý, $\ln f$ không lồi. Trong một chứng minh dùng định lý này, hãy kiểm tra lôgarit.
:::

## Định lý Wielandt

Trong mặt phẳng phức không có tính lồi. Một cận thay chỗ cho tính chất này.

::: theorem thm:gmfn-wielandt (Wielandt) {lean="none: Mathlib không có định lý này"}
Cho $F$ là hàm chỉnh hình trên nửa mặt phẳng $\operatorname{Re} z > 0$ với $F(z + 1) = z F(z)$ trên nửa mặt phẳng đó, và giả sử $F$ bị chặn trong dải $1 \le \operatorname{Re} z < 2$. Khi đó $F(z) = F(1) \Gamma(z)$ với $\operatorname{Re} z > 0$.
:::

Kế hoạch là xét hiệu $v = F - F(1) \Gamma$. Giá trị của hiệu này tại 1 bằng 0, và nhờ vậy mọi cực điểm mà $\Gamma$ có đều mất đi. Vậy $v$ là hàm nguyên. Sau đó từ $v$ ta dựng một hàm nguyên bị chặn trên toàn mặt phẳng, và định lý Liouville kết thúc chứng minh. @fig:gmfn-strip cho thấy cận được chuyển từ dải này sang dải khác như thế nào.

::: figure fig:gmfn-strip {fig=n23-gmfn-strip width=0.8}
Dải $1 \le \operatorname{Re} z < 2$ của giả thiết (tô đậm) và các dải ở hai bên. Quy tắc $v(z) = v(z + 1)/z$ mang cận sang trái một bước. Trong dải $0 \le \operatorname{Re} z \le 1$, nửa đĩa $|z| < 1$ cần một lập luận riêng, vì $1/z$ lớn ở đó. Các chấm là các điểm $0, -1, -2$, nơi $\Gamma$ có cực điểm còn $v$ không có cực điểm.
:::

::: proof
*Một hiệu bị chặn.* Đặt $v(z) = F(z) - F(1) \Gamma(z)$ với $\operatorname{Re} z > 0$. Khi đó $v(z + 1) = z v(z)$ và $v(1) = 0$. Với $1 \le \operatorname{Re} z \le 2$ ta có $|\Gamma(z)| \le \int_0^\infty e^{-t} t^{\operatorname{Re} z - 1} \, dt = \Gamma(\operatorname{Re} z)$, và đại lượng này bị chặn, vì $\Gamma$ liên tục trên $[1, 2]$. Vậy có một số $M$ sao cho $|v(z)| \le M$ với $1 \le \operatorname{Re} z < 2$, và do tính liên tục thì cả với $\operatorname{Re} z = 2$.

*Hiệu là hàm nguyên.* Ta mở rộng $v$ từng bước. Giả sử $v$ chỉnh hình với $\operatorname{Re} z > -n$, trong đó $n \ge 0$ là một số nguyên, giả sử $v(1) = 0$, và giả sử $v(z + 1) = z v(z)$ với $\operatorname{Re} z > -n$. Với $\operatorname{Re} z > -n - 1$ và $z \ne 0$ đặt $w(z) = v(z + 1)/z$. Hàm $w$ chỉnh hình, và bằng $v$ với $\operatorname{Re} z > -n$ và $z \ne 0$. Tại điểm $z = 0$ tử số $v(z + 1)$ có giá trị $v(1) = 0$, nên $v(z + 1)/z$ vẫn bị chặn gần 0. Điểm kỳ dị này bỏ được (@thm:laur-riemann-removable). Vậy $v$ mở rộng thành một hàm chỉnh hình với $\operatorname{Re} z > -n - 1$, và quy tắc vẫn đúng trên miền đó theo định lý đồng nhất (@thm:cif-identity). Bằng quy nạp, $v$ mở rộng thành một hàm nguyên thỏa mãn $v(z + 1) = z v(z)$ với mọi $z \in \mathbb{C}$.

*Một cận với $0 \le \operatorname{Re} z \le 1$.* Nếu $|z| \ge 1$ trong dải này, thì $|v(z)| = |v(z + 1)| / |z| \le M$. Các điểm của dải với $|z| \le 1$ tạo thành một tập compact, và $v$ liên tục. Vậy $|v| \le M'$ trên dải $0 \le \operatorname{Re} z \le 1$ với một số $M'$ nào đó.

*Một tích tuần hoàn.* Đặt $S(z) = v(z) \, v(1 - z)$. Hàm $S$ là hàm nguyên. Nếu $0 \le \operatorname{Re} z \le 1$, thì ta cũng có $0 \le \operatorname{Re}(1 - z) \le 1$, nên $|S(z)| \le M'^2$ trên dải đó. Quy tắc tại $z$ là $v(z + 1) = z v(z)$, và quy tắc tại $-z$ là $v(1 - z) = -z v(-z)$. Vậy
$$ S(z + 1) = v(z + 1) \, v(-z) = z v(z) \, v(-z) = -v(z) \, v(1 - z) = -S(z) . $$
Do đó $|S|$ có chu kỳ 1, và $|S| \le M'^2$ trên $\mathbb{C}$. Theo định lý Liouville (@thm:cif-liouville), $S$ là hằng số. Khi đó phương trình $S(z + 1) = -S(z)$ cho $S = 0$.

*Kết thúc.* Nếu $v$ không đồng nhất bằng 0, thì các không điểm của các hàm nguyên $v(z)$ và $v(1 - z)$ là cô lập (@prop:cif-zeros-isolated), và các không điểm của tích của chúng cũng vậy. Nhưng $S = 0$ tại mọi điểm. Vậy $v = 0$, và $F = F(1) \Gamma$.
:::

Giả thiết đòi hỏi $F$ có một cận trong một dải có độ rộng 1, và cận ấy phải đúng với mọi $\operatorname{Im} z$. Hàm $G(z) = \Gamma(z) (1 + 0.1 \sin 2\pi z)$ thỏa mãn quy tắc với $\operatorname{Re} z > 0$, nhưng không bị chặn trong dải đó: @exr:gz-gamma-critical cho $|\Gamma(\frac12 + iy)| \sim \sqrt{2\pi} \, e^{-\pi |y|/2}$, và $|\sin 2\pi (\frac12 + iy)| = \sinh 2\pi |y|$. Vậy $|G(\frac32 + iy)| = |\frac12 + iy| \, |G(\frac12 + iy)|$ tăng như một hằng số nhân với $|y| e^{3\pi |y|/2}$.

::: example ex:gmfn-wielandt-euler (Hai tích phân Euler, được so sánh nhờ định lý)
Cố định $b$ với $\operatorname{Re} b > 0$. Với $\operatorname{Re} z > 0$ đặt $F(z) = B(z, b) \, \Gamma(z + b)$, trong đó $B$ là [[beta-function|hàm beta]]. Tích phân từng phần cho $B(z + 1, b) = \frac{z}{z + b} B(z, b)$, nên $F(z + 1) = z F(z)$. Với $1 \le \operatorname{Re} z < 2$ ta có $|B(z, b)| \le \int_0^1 (1 - t)^{\operatorname{Re} b - 1} \, dt = \frac{1}{\operatorname{Re} b}$. Thừa số $|\Gamma(z + b)| \le \Gamma(\operatorname{Re} z + \operatorname{Re} b)$ cũng bị chặn. Theo @thm:gmfn-wielandt, $F(z) = F(1) \Gamma(z)$. Vì $B(1, b) = \frac1b$ nên $F(1) = \frac{\Gamma(1 + b)}{b} = \Gamma(b)$. Kết quả là $B(z, b) = \Gamma(z) \Gamma(b) / \Gamma(z + b)$, tức là công thức của @prop:gz-beta-gamma, mà không cần tích phân kép nào. Hàm $B(z, b)$ chỉnh hình theo $z$: các tích phân trên $[\frac1n, 1 - \frac1n]$ là chỉnh hình (@prop:cif-integral-holomorphic), và hội tụ tới hàm này đều địa phương với $\operatorname{Re} z > 0$ (@thm:cif-weierstrass).
:::

::: check chk:gmfn-bohr-mollerup
1. Hàm $f(x) = 2^{x - 1} \Gamma(x)$ có lồi loga trên $(0, \infty)$ không? Giả thiết nào của @thm:gmfn-bohr-mollerup không được thỏa mãn?
2. Tính hai cận của @cor:gmfn-gauss-bounds với $x = 1$. Cận nào là giá trị chính xác?
3. Trong chứng minh của @thm:gmfn-wielandt, $v(1) = 0$ được dùng ở đâu?
:::
