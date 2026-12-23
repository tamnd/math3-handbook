---
title: "Các phương trình Laplace và Helmholtz"
source: content/N9-partial-differential-equations/11-fourier-fundamental/04-pfs-helmholtz.md
source_hash: "e67932b8"
translator: agent
reviewed_by: ""
---

## Nhiệt chảy mãi mãi

Một nguồn phát ra một đơn vị nhiệt trong mỗi đơn vị thời gian dẫn đến một nhiệt độ dừng nếu nhiệt có thể thoát đi. Ta cộng các tác động $K_{t-s}$ của mọi chớp nhiệt từ quá khứ.

::: proposition prop:pfs-laplace (Toán tử Laplace trong ba chiều trở lên) {lean="none: Mathlib has no fundamental solution of the Laplacian as a distribution and no time integral of the heat kernel"}
Cho $n \ge 3$.

1. Với $x \ne 0$, tích phân của nhân nhiệt theo thời gian là hàm $\Phi$ của @def:pgn-phi:
$$ \int_0^\infty K_t(x) \, dt = \frac{\Gamma(\frac n2 - 1)}{4\pi^{n/2}} \, |x|^{2-n} = \frac{1}{n(n - 2)\omega_n} \, |x|^{2-n} = \Phi(x) . $$ {#eq:pfs-laplace}
2. Trên $\mathbb{R}^n$ ta có $-\Delta\Phi = \delta$ theo nghĩa phân bố.
:::

Với phần 1, đặt $s = \frac{|x|^2}{4t}$. Khi đó $dt = -\frac{|x|^2}{4s^2} \, ds$, và $\int_0^\infty K_t(x) \, dt = \frac{|x|^{2-n}}{4\pi^{n/2}} \int_0^\infty s^{n/2 - 2} e^{-s} \, ds$. Tích phân cuối là $\Gamma(\frac n2 - 1)$, và nó hội tụ tại $s = 0$ khi và chỉ khi $n > 2$. Dạng thứ hai của hằng số suy ra từ $n\omega_n = 2\pi^{n/2}/\Gamma(\frac n2)$ và $\Gamma(\frac n2) = (\frac n2 - 1)\Gamma(\frac n2 - 1)$. Với phần 2, chú ý rằng $-\Delta K_t = -\partial_t K_t$. Vậy tích phân theo $t$ là giá trị tại $t = 0$, tức là $\delta$, trừ đi giá trị tại $\infty$, tức là $0$. @exr:pfs-laplace-proof trình bày lập luận này một cách chặt chẽ. N8 có phần 1 khi $n = 3$ (@eq:fpde-heat-newton), và @thm:pgn-newtonian chứa phần 2. @fig:pfs-laplace cho thấy thế vị đầy dần lên ra sao.

::: figure fig:pfs-laplace {fig=n9-pfs-laplace width=0.8}
Các tích phân $\int_0^T K_t(x) \, dt$ trong $\mathbb{R}^3$ theo $r = |x|$ với $T = \frac1{16}, \frac14, 1, 4$, và giới hạn $\Phi = \frac{1}{4\pi r}$ của chúng (nét đậm). Mỗi số $T$ đứng dưới đường cong của nó. Tại $r = 1$, giới hạn là $\frac{1}{4\pi} = 0.0796$. Tích phân đến $T = 4$ đạt $0.0576$ tại đó, vì nhiệt rời đi chậm.
:::

Trong $\mathbb{R}^2$, nhân chỉ giảm như $\frac{1}{4\pi t}$, và tích phân phân kỳ. Các hiệu thì hội tụ: với $x \ne 0$ và một vectơ đơn vị $e$, ta được $\int_0^\infty \big( K_t(x) - K_t(e) \big) \, dt = -\frac{1}{2\pi} \log|x| = \Phi(x)$.

## Dao động có một tần số

Một chiếc loa phát một âm. Ta tìm các nghiệm $U(x, t) = u(x) e^{-ikt}$ của phương trình sóng trong $\mathbb{R}^3$, với $k > 0$. Khi đó $U_{tt} = -k^2 U$, nên $-\Delta u - k^2 u = 0$ ở nơi không có nguồn.

::: definition def:pfs-helmholtz (Phương trình Helmholtz và điều kiện bức xạ)
Cho $k > 0$. Phương trình
$$ -\Delta u - k^2 u = f $$ {#eq:pfs-helmholtz}
trên một tập mở của $\mathbb{R}^3$ là **phương trình Helmholtz** với số sóng $k$. Cho $u$ thuộc lớp $C^1$ bên ngoài một hình cầu và $r = |x|$. **Điều kiện bức xạ Sommerfeld** là
$$ r \Big( \frac{\partial u}{\partial r}(x) - ik \, u(x) \Big) \to 0 \qquad \text{khi } r \to \infty , \text{ đều theo hướng } \frac{x}{r} . $$ {#eq:pfs-sommerfeld}
:::

::: lean def:pfs-helmholtz
:::

Ký hiệu $4\pi^2|\xi|^2 - k^2$ triệt tiêu trên một mặt cầu. Với dấu ngược lại, trong phương trình $-\Delta u + a^2 u = \delta$ với $a > 0$, ký hiệu không có không điểm, và N8 đã tìm ra nghiệm ôn hòa duy nhất $\frac{e^{-a|x|}}{4\pi|x|}$ (@prop:tdis-helmholtz). Nếu đặt $a = \mp ik$, ta được hai ứng viên:
$$ E_k(x) = \frac{e^{ik|x|}}{4\pi|x|} , \qquad \overline{E_k}(x) = \frac{e^{-ik|x|}}{4\pi|x|} . $$ {#eq:pfs-outgoing}
Với thừa số $e^{-ikt}$, hàm thứ nhất là $\frac{e^{ik(|x| - t)}}{4\pi|x|}$. Các đỉnh sóng của nó đi xa khỏi $0$ với tốc độ $1$ (@fig:pfs-helmholtz). Hàm thứ hai cho $e^{-ik(|x| + t)}$, có các đỉnh sóng đi về phía tâm. Một chiếc loa phát sóng ra ngoài. Với $E_k$ ta có $\partial_r E_k - ikE_k = -\frac1r E_k$, có độ lớn cỡ $\frac{1}{r^2}$. Với $\overline{E_k}$, cùng biểu thức đó xấp xỉ $-2ik\overline{E_k}$, có độ lớn cỡ $\frac1r$. Điều kiện @eq:pfs-sommerfeld giữ lại hàm thứ nhất và loại bỏ hàm thứ hai.

::: figure fig:pfs-helmholtz {fig=n9-pfs-helmholtz width=0.95}
Sóng đi ra với $k = 2\pi$, nên bước sóng là $1$. (a) Các giá trị $r \operatorname{Re} \big( E_k e^{-ikt} \big) = \frac{1}{4\pi} \cos k(r - t)$ tại các thời điểm $0$, $\frac18$ và $\frac14$: các đỉnh sóng đi ra ngoài. (b) Các giá trị $r|\partial_r u - iku|$ với $u = E_k$ và với $u = \overline{E_k}$. Giá trị thứ nhất là $\frac{1}{4\pi r}$ và dần tới $0$. Giá trị thứ hai dần tới $\frac{2k}{4\pi} = 1$.
:::

::: proposition prop:pfs-helmholtz (Nghiệm đi ra) {lean="none: Mathlib has no fundamental solution of the Helmholtz operator and no Green identity on balls for the radiation condition"}
Cho $k > 0$.

1. Ta có $-\Delta E_k - k^2 E_k = \delta$ trên $\mathbb{R}^3$.
2. Cho $f \in C_c^\infty(\mathbb{R}^3)$. Khi đó $u = E_k * f$ là nghiệm của phương trình Helmholtz @eq:pfs-helmholtz trên $\mathbb{R}^3$ và thỏa mãn điều kiện Sommerfeld @eq:pfs-sommerfeld.
3. Hàm $u$ này là hàm duy nhất thuộc lớp $C^2$ trên $\mathbb{R}^3$ vừa là nghiệm của @eq:pfs-helmholtz vừa thỏa mãn @eq:pfs-sommerfeld. Chỉ cần giả sử rằng $\int_{|x| = R} |\partial_r u - iku|^2 \, dS \to 0$ khi $R \to \infty$.
:::

::: proof
*Phần 1.* Ta dùng nhân sóng. Cho $\varphi \in C_c^\infty(\mathbb{R}^3)$ bằng $0$ khi $|x| \ge R$, và cho $\chi \in C_c^\infty(\mathbb{R})$ bằng $1$ trên $[-1, R + 1]$. Thử $\Box W = \delta$ bằng $\varphi(x) e^{ikt} \chi(t)$. Trên giá của $W$ ta có $|x| = t$. Nếu thêm vào đó $\varphi(x) \ne 0$ thì thời gian nằm trong $[0, R]$, và tại đó $\chi = 1$. Vậy
$$ \varphi(0) = \int_0^\infty \frac{1}{4\pi t} \int_{|x| = t} \big( -k^2\varphi - \Delta\varphi \big) e^{ikt} \, dS \, dt = \int_{\mathbb{R}^3} \frac{e^{ik|x|}}{4\pi|x|} \big( -\Delta\varphi - k^2\varphi \big) \, dx . $$

*Phần 2.* Phương trình suy ra từ @prop:lcvx-solve. Cho $f = 0$ bên ngoài $B(0, \rho)$, và cho $|x| \ge 2\rho$, $|y| \le \rho$ và $z = x - y$. Với các vectơ đơn vị $x' = \frac{x}{|x|}$ và $z' = \frac{z}{|z|}$, ta được
$$ (\partial_r - ik) E_k(x - y) = E_k(z) \Big( ik \, (x' \cdot z' - 1) - \frac{x' \cdot z'}{|z|} \Big) . $$
Ở đây $|z| \ge \frac{|x|}{2}$. Ngoài ra $|x' - z'| \le \frac{2|y|}{|x|}$ và $1 - x' \cdot z' = \frac12|x' - z'|^2 \le \frac{2\rho^2}{|x|^2}$. Vậy biểu thức không vượt quá $\frac{C}{|x|^2}$, với $C$ chỉ phụ thuộc vào $k$ và $\rho$. Ta nhân với $f(y)$ rồi lấy tích phân, và phép lấy đạo hàm đi vào dưới dấu tích phân.

*Phần 3.* Cho $w$ là hiệu của hai nghiệm, nên $\Delta w = -k^2 w$ trên $\mathbb{R}^3$. Theo @eq:pfs-sommerfeld hoặc theo giả thiết yếu hơn, $J(R) = \int_{|x| = R} |\partial_r w - ikw|^2 \, dS \to 0$.

Định lý divergence cho trường $\bar w \nabla w$ trên $B(0, R)$ cho
$$ \int_{|x| = R} \bar w \, \partial_r w \, dS = \int_{B(0, R)} \big( |\nabla w|^2 - k^2|w|^2 \big) \, dx . $$
Số này là thực. Vì $|a - ikb|^2 = |a|^2 + k^2|b|^2 - 2k \operatorname{Im}(a\bar b)$, ta tìm được $J(R) = \int_{|x| = R} (|\partial_r w|^2 + k^2|w|^2) \, dS$. Vậy $I(R) = \int_{|x| = R} |w|^2 \, dS$ không vượt quá $J(R)/k^2$, và nó dần tới $0$.

Cố định $x_0$, và gọi $M(r)$ là trung bình của $w$ trên mặt cầu $\partial B(x_0, r)$, với $M(0) = w(x_0)$. Theo @lem:plp-mean-derivative, $4\pi r^2 M'(r) = \int_{B(x_0, r)} \Delta w \, dx = -k^2 \int_0^r 4\pi s^2 M(s) \, ds$. Vậy $(r^2 M')' = -k^2 r^2 M$, tức là $(rM)'' = -k^2 (rM)$ khi $r > 0$. Khi $r \to 0$, ta có $rM \to 0$ và $(rM)' \to w(x_0)$. Do đó $rM(r) = w(x_0) \frac{\sin kr}{k}$. Theo bất đẳng thức Cauchy-Schwarz, $4\pi r^2|M(r)|^2 \le \int_{\partial B(x_0, r)} |w|^2 \, dS$. Ta lấy tích phân trên $R \le r \le R + \frac\pi k$, trong đó $\int \sin^2 kr \, dr = \frac{\pi}{2k}$:
$$ \frac{4\pi}{k^2} \cdot \frac{\pi}{2k} \, |w(x_0)|^2 \le \int_{R \le |x - x_0| \le R + \pi/k} |w|^2 \, dx \le \int_{R - |x_0|}^{R + \pi/k + |x_0|} I(r) \, dr . $$
Khoảng cuối có độ dài cố định và $I(r) \to 0$. Cho $R \to \infty$. Vậy $w(x_0) = 0$.
:::

Độ lớn ở vô cực không quyết định được. Hàm $\frac{\sin k|x|}{|x|}$ là nghiệm của phương trình không có nguồn và dần tới $0$. Nó là tổng của một sóng đi vào và một sóng đi ra.

::: check chk:pfs-helmholtz
1. Câu sau sai ở đâu: “Theo @eq:pfs-laplace, $\Delta\Phi = \delta$”?
2. Hàm $\frac{\cos k|x|}{4\pi|x|}$ là nghiệm của phương trình nào trên $\mathbb{R}^3$? Nó có phải là sóng đi ra không?
3. Phần 3 hỏng ở đâu với $-\Delta u = 0$, tức là $k = 0$? Trong trường hợp này, những $u$ nào thỏa mãn điều kiện?
:::
