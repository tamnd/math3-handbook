---
title: "Bài tập"
source: content/N24-integral-equations/06-cauchy-plemelj/exercises.md
source_hash: "e5bf5a51"
translator: agent
reviewed_by: ""
---

::: exercise exr:plem-square {level=1}
Cho $\Gamma$ là đường tròn đơn vị.

1. Tìm $\Phi$, $\Phi^+$, $\Phi^-$ và $S\varphi$ với $\varphi(\tau) = \tau^2$.
2. Làm như vậy với $\varphi(\tau) = (\operatorname{Re} \tau)^2$.
:::

::: exercise exr:plem-inverse {level=1}
Cho $\Gamma$ là một đường cong kín thuộc lớp $C^2$ có 0 thuộc miền trong $D$, và $\varphi(\tau) = \frac1\tau$.

1. Tính $S\varphi$ từ @eq:plem-subtracted.
2. Hàm $S\varphi$ là gì nếu 0 thuộc miền ngoài của $\Gamma$?
:::

::: exercise exr:plem-segment-value {level=1}
Cho $-1 < x < 1$.

1. Tính $\int_{-1}^1 \frac{t - x}{(t - x)^2 + \varepsilon^2} \, dt$ và cho $\varepsilon \to 0$. So sánh với $\operatorname{PV} \int_{-1}^1 \frac{dt}{t - x}$ trong @eq:plem-log-principal.
2. Tính $\operatorname{PV} \int_{-1}^1 \frac{t}{t - x} \, dt$.
3. Điều gì xảy ra với $\int \frac{dt}{t - x}$ nếu ta bỏ đi khoảng từ $x - \varepsilon$ đến $x + \varepsilon^2$?
:::

::: exercise exr:plem-ray {level=1}
1. Cho $\log z$ là nhánh ở ngoài tia $[0, \infty)$ có phần ảo nằm giữa 0 và $2\pi$. Tia này chạy từ 0 đến $\infty$. Tính bước nhảy của $\log z$, tức là giới hạn từ bên trái trừ đi giới hạn từ bên phải.
2. Tính bước nhảy của lôgarit chính trên tia từ $-\infty$ đến 0.
3. Dùng phần 1 để giải thích thừa số $-\frac{1}{2\pi i}$ trong số hạng thứ nhất của @eq:plem-end-log.
:::

::: exercise exr:plem-small-circle {level=2}
Trong bài tập này, bạn chứng minh $S1 = 1$ theo một cách khác. Cho $t = \gamma(s)$ là một điểm của đường cong kín $\Gamma$ thuộc lớp $C^2$, và cho $\varepsilon$ nhỏ. Gọi $\Gamma_\varepsilon$ là phần của $\Gamma$ có $|\tau - t| > \varepsilon$, và $c_\varepsilon$ là một cung của đường tròn $|\tau - t| = \varepsilon$. Cung này dẫn từ điểm cuối của $\Gamma_\varepsilon$ đến điểm đầu của $\Gamma_\varepsilon$ và chạy ở bên phải $\Gamma$.

1. Chỉ ra rằng đường cong kín gồm $\Gamma_\varepsilon$ và $c_\varepsilon$ có chỉ số 1 đối với $t$. *Gợi ý: So sánh chỉ số này với chỉ số của $\Gamma$ đối với một điểm $z_\rho(s)$ có $\rho > 0$ nhỏ.*
2. Tính giới hạn của $\int_{c_\varepsilon} \frac{d\tau}{\tau - t}$ khi $\varepsilon \to 0$, và suy ra $S1 = 1$.
3. Cho $\Gamma$ là biên của một hình vuông. Giá trị chính $\operatorname{PV} \int_\Gamma \frac{d\tau}{\tau - t}$ bằng bao nhiêu nếu $t$ là một đỉnh?
:::

::: exercise exr:plem-unequal {level=2}
Cho $\Gamma$ là đường tròn đơn vị, $\varphi(\tau) = \operatorname{Re} \tau$ và $t = e^{is}$. Ta bỏ đi một phần của $\Gamma$ và xét giới hạn của $\int \frac{\varphi(\tau)}{\tau - t} \, d\tau$ khi $\varepsilon \to 0$.

1. Bỏ đi các góc nằm giữa $s - \varepsilon$ và $s + 3\varepsilon$. Tìm giới hạn.
2. Bỏ đi các góc nằm giữa $s - \varepsilon$ và $s + \varepsilon^2$. Với những $s$ nào thì giới hạn tồn tại?
3. Bây giờ cho $\Gamma$ là một đường cong kín bất kỳ thuộc lớp $C^2$ và $\varphi \in C^\alpha(\Gamma)$. Chỉ ra rằng ta được giá trị chính nếu ta bỏ đi hai cung có độ dài bằng nhau ở hai phía của $t$.
:::

::: exercise exr:plem-from-jump {level=2}
Cho $\Gamma$ là đường tròn đơn vị và $\varphi(t) = \frac{1}{(2t - 1)(t - 2)}$.

1. Tìm một hàm $\Phi$ chỉnh hình ở ngoài $\Gamma$, có các mở rộng liên tục lên $\Gamma$ từ cả hai phía với $\Phi^+ - \Phi^- = \varphi$, và tiến tới 0 tại $\infty$. Không tính tích phân nào. Vì sao chỉ có một hàm như vậy?
2. Tìm mọi hàm có cùng bước nhảy ấy mà $|\Phi(z)| \le B \, (1 + |z|)$ đúng ở ngoài $\Gamma$ với một số $B$ nào đó.
3. Có hàm nào như trong phần 1 mà cũng có $\Phi(0) = 0$ không?
:::

::: exercise exr:plem-double-pole {level=2}
Cho $\psi$ là một hàm trên $\mathbb{R}$ có hai đạo hàm liên tục và có giá compact.

1. Chỉ ra rằng $\displaystyle \lim_{\varepsilon \to 0+} \int_{-\infty}^\infty \frac{\psi(x)}{(x - i\varepsilon)^2} \, dx = \operatorname{PV} \int_{-\infty}^\infty \frac{\psi'(x)}{x} \, dx + \pi i \, \psi'(0)$.
2. Chỉ ra rằng giá trị chính trong phần 1 là giới hạn của $\int_{|x| > \varepsilon} \frac{\psi(x)}{x^2} \, dx - \frac{2\psi(0)}{\varepsilon}$.
3. Tính giới hạn trong phần 1 với $\psi(x) = e^{-x^2}$. Vì sao giới hạn này có thể âm?
:::

::: exercise exr:plem-transpose {level=2}
Cho $\varphi, \psi \in C^\alpha(\Gamma)$ với $0 < \alpha \le 1$.

1. Chứng minh @eq:plem-pairing mà không dùng các công thức bước nhảy. *Gợi ý: Dùng định lý Fubini trên tập mọi $(t, \tau)$ có $|\tau - t| > \varepsilon$, và dùng phần 4 của @prop:plem-principal-value khi lấy giới hạn.*
2. Chỉ ra rằng $\int_\Gamma S\varphi \, dt = -\int_\Gamma \varphi \, dt$ và $\int_\Gamma \varphi \, S\varphi \, dt = 0$.
:::

::: exercise exr:plem-conjugate {level=2}
Cho $\Gamma$ là đường tròn đơn vị, và cho $\varphi \in C^\alpha(\Gamma)$ nhận giá trị thực, $0 < \alpha < 1$. Đặt $m = \frac{1}{2\pi} \int_{-\pi}^\pi \varphi(e^{i\sigma}) \, d\sigma$.

1. Chỉ ra rằng $S\varphi = m + i\tilde\varphi$ với hàm thực
$$ \tilde\varphi(e^{is}) = \frac{1}{2\pi} \operatorname{PV} \int_{-\pi}^\pi \varphi(e^{i(s - u)}) \cot \frac u2 \, du . $$ {#eq:plem-conjugate-kernel}
2. Chỉ ra rằng $F = 2C\varphi - m$ chỉnh hình trong hình tròn đơn vị với các giá trị biên $\varphi + i\tilde\varphi$, và $F(0)$ là số thực. Vậy $\tilde\varphi$ là giá trị biên của hàm điều hòa liên hợp với hàm điều hòa có các giá trị biên $\varphi$.
3. Tính $\tilde\varphi$ với $\varphi(e^{is}) = \cos ns$, trong đó $n \ge 1$, và với $\varphi(e^{is}) = \frac{1}{2 - \cos s}$. *Gợi ý: Với hàm thứ hai, hãy xét $\frac{1 + rz}{1 - rz}$ với $r = 2 - \sqrt3$.*
:::

::: exercise exr:plem-lorentz {level=2}
Cho $\varphi(x) = \frac{1}{1 + x^2}$ trên đường thẳng.

1. Viết $\varphi$ dưới dạng $\Phi^+ - \Phi^-$ và chỉ ra rằng $H\varphi(x) = \frac{x}{1 + x^2}$.
2. Kiểm tra $\lVert H\varphi \rVert_2 = \lVert \varphi \rVert_2$ bằng cách tính cả hai tích phân, và tìm $H$ của $\frac{x}{1 + x^2}$.
3. Hàm $\varphi$ khả tích. Hàm $H\varphi$ có khả tích không?
:::

::: exercise exr:plem-residue-line {level=2}
Cho $F$ chỉnh hình trên một tập mở chứa nửa mặt phẳng trên đóng, và giả sử $|F(z)| \le \frac{B}{1 + |z|}$ với $\operatorname{Im} z \ge 0$. Trong bài tập này, bạn chứng minh @cor:plem-half-plane cho $F$ bằng thặng dư, mà không dùng @lem:plem-glue.

1. Lấy tích phân của $\frac{F(\tau)}{\tau - z}$ dọc theo biên của một nửa hình tròn lớn. Chỉ ra rằng $\frac{1}{2\pi i} \int_{-\infty}^\infty \frac{F(\tau)}{\tau - z} \, d\tau$ bằng $F(z)$ với $\operatorname{Im} z > 0$ và bằng 0 với $\operatorname{Im} z < 0$.
2. Gọi $u$ và $v$ là phần thực và phần ảo của $F$ trên đường thẳng. Chỉ ra rằng $Hu = v$ và $Hv = -u$.
3. Dùng $F(z) = \frac{1}{(z + i)^2}$ để tính $H$ của $\frac{x^2 - 1}{(1 + x^2)^2}$ và của $\frac{2x}{(1 + x^2)^2}$.
:::

::: exercise exr:plem-not-continuous {level=3}
Cho $\Gamma$ là đường tròn đơn vị, và với $|z| < 1$, đặt $f(z) = \log \log \frac{4}{1 - z}$ với các lôgarit chính.

1. Chỉ ra rằng $f$ chỉnh hình trong hình tròn. Chỉ ra rằng $v = \operatorname{Im} f$ có một mở rộng liên tục lên hình tròn đóng, và $u = \operatorname{Re} f$ không bị chặn ở gần $z = 1$.
2. Chỉ ra rằng $f$ có các giá trị biên trong $L^2(\Gamma)$, và các hệ số Fourier của chúng bằng 0 với $n < 0$.
3. Chỉ ra rằng $Sv = \frac1i (u - f(0))$. Vậy $S$ không biến $C(\Gamma)$ vào $C(\Gamma)$, thậm chí cũng không vào các hàm bị chặn.
4. Chỉ ra rằng tích phân Cauchy của mật độ liên tục $v$ không có giới hạn tại 1 từ phía trong.
:::

::: exercise exr:plem-not-lipschitz {level=3}
Cho $\Gamma$ là đường tròn đơn vị, và $f(z) = (1 - z) \log(1 - z)$ với lôgarit chính và $f(1) = 0$.

1. Cho $z = e^{is}$ với $0 < s < 2\pi$ và $r = 2 \sin \frac s2$. Chỉ ra rằng $1 - z = r e^{i(s - \pi)/2}$, và tính $u = \operatorname{Re} f$ và $v = \operatorname{Im} f$ theo $s$ và $r$.
2. Chỉ ra rằng $u$ liên tục Lipschitz trên $\Gamma$ còn $v$ thì không.
3. Chỉ ra rằng $Su = iv$. Vậy $S$ không biến $C^1(\Gamma)$ vào $C^1(\Gamma)$.
4. Cho $\varphi \in C^1(\Gamma)$ trên một đường cong kín bất kỳ thuộc lớp $C^2$. Chứng minh của @thm:plem-privalov cho điều gì về $|S\varphi(t) - S\varphi(t')|$?
:::

::: exercise exr:plem-bertrand-product {level=3}
Cho $\varphi, \psi \in C^\alpha(\Gamma)$ với $0 < \alpha < 1$.

1. Dùng toán tử $S$, viết cả hai vế của @eq:plem-poincare-bertrand với mật độ $\varphi(\tau) \psi(\tau_1)$. Chỉ ra rằng với các mật độ như thế, công thức này chính là
$$ S(\varphi \, S\psi + \psi \, S\varphi) = \varphi\psi + S\varphi \, S\psi . $$ {#eq:plem-tricomi}
2. Chứng minh @eq:plem-tricomi bằng các giá trị biên của $C\varphi$ và $C\psi$.
3. Phương trình nào của biến đổi Hilbert trên đường thẳng tương ứng với @eq:plem-tricomi? Kiểm tra phương trình đó với $\varphi = \psi = \frac{1}{1 + x^2}$ bằng @exr:plem-lorentz và @exr:plem-residue-line.
:::

::: exercise exr:plem-double-layer {level=3}
Cho $\varphi \in C^\alpha(\Gamma)$ nhận giá trị thực, $0 < \alpha \le 1$. Gọi $\nu(y)$ là vectơ pháp tuyến đơn vị tại $y \in \Gamma$ hướng ra miền ngoài, và $ds$ là độ dài trên $\Gamma$. Ta cũng coi các điểm của mặt phẳng là các vectơ trong $\mathbb{R}^2$. *Thế vị lớp kép* của $\varphi$ là
$$ W(x) = \int_\Gamma \frac{(x - y) \cdot \nu(y)}{2\pi \, |x - y|^2} \, \varphi(y) \, ds(y) , \qquad x \notin \Gamma . $$ {#eq:plem-double-layer}
Trong @eq:layr-double, hàm này được gọi là $D\varphi$, và pháp tuyến được gọi là $n$. Ta viết $W$ và $\nu$, vì ở đây $D$ là miền trong.

1. Chỉ ra rằng $W = -\operatorname{Re} C\varphi$.
2. Với $x \in \Gamma$, gọi $K\varphi(x)$ là tích phân trong @eq:plem-double-layer. Chỉ ra rằng nhân của tích phân này bị chặn, và $K\varphi = -\frac12 \operatorname{Re} S\varphi$.
3. Tìm các giới hạn của $W$ trên $\Gamma$ từ cả hai phía. Các giới hạn này là gì với $\varphi = 1$?
4. Tính $K\varphi$ trên elip $\gamma(s) = 2 \cos s + i \sin s$ với $\varphi(\tau) = \operatorname{Re} \tau$.
:::

::: exercise exr:plem-self-adjoint {level=4}
Cho $\Gamma$ là một đường cong kín thuộc lớp $C^2$, và $S^*$ là toán tử liên hợp của $S$ đối với tích vô hướng $\int_\Gamma \varphi \bar\psi \, ds$ của $L^2(\Gamma)$. Gọi $T(t)$ là vectơ tiếp tuyến đơn vị của $\Gamma$ tại $t$, viết như một số phức, tức là $d\tau = T(\tau) \, ds$. Giả sử $S^* = S$. Chỉ ra rằng $\Gamma$ là một đường tròn. Bạn có thể đi theo các bước sau.

1. Chỉ ra rằng $(S^* \psi)(t) = \frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{\overline{T(t)}}{\bar\tau - \bar t} \, \psi(\tau) \, ds(\tau)$ với $\psi \in C^\alpha(\Gamma)$.
2. Chỉ ra rằng $T(\tau) \, T(t) = \frac{\tau - t}{\bar\tau - \bar t}$ với mọi $t \ne \tau$ trên $\Gamma$.
3. Cho $t = 0$ và $T(0) = 1$. Viết $\tau = re^{i\beta}$ như một hàm của độ dài trên $\Gamma$, và chỉ ra rằng $\frac{\sin \beta}{r}$ là hằng số.
4. Hoàn thành chứng minh. Cũng chỉ ra rằng $S^* = S$ đúng với mỗi đường tròn.
:::

::: exercise exr:plem-compute-near {level=2 compute=true}
Cho $\Gamma$ là elip $\gamma(s) = 2 \cos s + i \sin s$ và $\varphi(\tau) = \frac{1}{\tau (\tau - 3)}$. Cho $t = \gamma(1)$, và cho $z$ là điểm ở miền trong, trên pháp tuyến, cách $t$ một khoảng $d$.

1. Tìm công thức tường minh của $C\varphi$ ở bên trong $\Gamma$.
2. Tính $C\varphi(z)$ với $d = 0.1$, $0.01$, $0.001$ bằng công thức hình thang với $n = 64$, $256$, $1024$ nút, khi không trừ $\varphi(t)$ và khi có trừ $\varphi(t)$. Cho biết các sai số.
3. Trừ thêm cả số hạng bậc nhất: viết $\varphi(\tau) = \varphi(t) + \varphi'(t)(\tau - t) + \varphi_2(\tau)$, trong đó $\varphi'$ là đạo hàm của hàm hữu tỉ này. Tích phân Cauchy của hai số hạng đầu là gì? Bây giờ các sai số lớn bao nhiêu, và vì sao?
:::

::: exercise exr:plem-lean {level=2 lean=true}
Cho $f \colon \mathbb{R} \to \mathbb{R}$ là một hàm chẵn. Chứng minh bằng Lean rằng $\int_{|x| > \varepsilon} \frac{f(x)}{x} \, dx = 0$ với mỗi $\varepsilon$, và do đó giá trị chính của $\frac1x$ thử với $f$ bằng 0.
:::

## Cùng trao đổi

1. Một người bạn nói: “Giá trị chính là một mẹo để gán một giá trị cho một tích phân không tồn tại.” Bạn sẽ trả lời thế nào? Hãy dùng các công thức bước nhảy.
2. Ta đã chứng minh $S^2 = I$ bằng các hàm chỉnh hình, mặc dù khẳng định này chỉ chứa một tích phân kỳ dị. Bạn có tìm được một chứng minh không dùng các hàm đó trên đường tròn không? Còn trên một đường cong khác thì sao?
3. Một hàm thực trên một đường cong kín được cho bằng các giá trị đo có sai số. Bạn muốn biết hàm này có thể là phần thực của một hàm chỉnh hình ở miền trong hay không. Đây có phải là một câu hỏi tốt không? Nếu hàm được đo có giá trị phức thì sao?
