---
title: "Một chiều"
source: content/N12-spectral-theory/12-scattering/06-scat-one-dimension.md
source_hash: "42640d97"
translator: agent
reviewed_by: ""
---

Cho $V$ thực và bị chặn với $\int (1 + |x|) |V(x)| \, dx < \infty$, và $H = -\frac{d^2}{dx^2} + V$ trên $H^2(\mathbb{R})$, tự liên hợp theo @thm:krel-kato-rellich. Cố định $k > 0$. Ở xa, $V$ nhỏ, nên các nghiệm của
$$ -u'' + V u = k^2 u $$ {#eq:scat-ode}
trông như các tổ hợp của $e^{ikx}$ và $e^{-ikx}$. Định thức Wronski $W(f, g) = f g' - f' g$ của hai nghiệm là hằng số, vì $W' = f g'' - f'' g = 0$ theo @eq:scat-ode, và $W(e^{ikx}, e^{-ikx}) = -2ik$.

::: definition def:scat-coefficients (Các nghiệm Jost và các hệ số)
Các **nghiệm Jost** là các nghiệm $f_\pm(x, k)$ của @eq:scat-ode với $f_\pm - e^{\pm ikx} \to 0$ và $f_\pm' \mp ik e^{\pm ikx} \to 0$ khi $x \to \pm\infty$. Viết $f_+ = a \overline{f_-} + b f_-$. **Hệ số truyền qua** là $t(k) = 1/a$, và **hệ số phản xạ** là $r(k) = b/a$.
:::

Các nghiệm Jost tồn tại và duy nhất. Hàm $f_+$ là nghiệm của phương trình Volterra $f_+(x) = e^{ikx} - \int_x^\infty \frac{\sin k(x - y)}{k} V(y) f_+(y) \, dy$, giải được bằng phép lặp vì $V \in L^1$ [@teschl2014]. Vì $V$ thực nên $\overline{f_-}$ là một nghiệm với $\overline{f_-} \approx e^{ikx}$ tại $-\infty$, và $W(\overline{f_-}, f_-) = -2ik \ne 0$, nên $f_-$ và $\overline{f_-}$ lập thành một cơ sở, do đó $a$, $b$ tồn tại. Nghiệm $\psi = t f_+ = \overline{f_-} + r f_-$ thỏa mãn
$$ \psi(x) \approx e^{ikx} + r(k) e^{-ikx} \quad (x \to -\infty) , \qquad \psi(x) \approx t(k) e^{ikx} \quad (x \to \infty) . $$
Một sóng $e^{ikx}$ đi tới từ bên trái; phần $t$ của nó đi qua và phần $r$ quay lại.

::: proposition prop:scat-unitarity (Bảo toàn xác suất)
Ta có $|a| \ge 1$, nên $t$ và $r$ được xác định, và $|r(k)|^2 + |t(k)|^2 = 1$.
:::

::: proof
Tại $+\infty$, $W(\overline{f_+}, f_+) = W(e^{-ikx}, e^{ikx}) = 2ik$; định thức Wronski là hằng số, nên đẳng thức này đúng ở mọi nơi. Ta cũng có $\overline{f_+} = \bar a f_- + \bar b \overline{f_-}$. Vì $W(f, f) = 0$ và $W(f_-, \overline{f_-}) = 2ik$,
$$ 2ik = W(\bar a f_- + \bar b \overline{f_-}, \, a \overline{f_-} + b f_-) = 2ik \, (|a|^2 - |b|^2) . $$
Do đó $|a|^2 = 1 + |b|^2 \ge 1$, và chia cho $|a|^2$ thì được $1 = |t|^2 + |r|^2$.
:::

Tương tác điểm $H_\alpha$ của @prop:krel-delta là trường hợp $V = \alpha \delta$. Các nghiệm của nó là các tổ hợp của $e^{\pm ikx}$ ở mỗi phía của $0$, liên tục tại $0$, với $u'(0+) - u'(0-) = \alpha u(0)$. Do đó $f_+ = e^{ikx}$ khi $x > 0$, $f_- = e^{-ikx}$ khi $x < 0$, và định nghĩa trên áp dụng được.

::: proposition prop:scat-delta (Tương tác điểm)
Với $H_\alpha$, ta có $t(k) = \dfrac{2ik}{2ik - \alpha}$ và $r(k) = \dfrac{\alpha}{2ik - \alpha}$.
:::

::: proof
Đặt $\psi = e^{ikx} + r e^{-ikx}$ khi $x < 0$ và $\psi = t e^{ikx}$ khi $x > 0$. Tính liên tục cho $1 + r = t$. Điều kiện bước nhảy cho $ikt - ik(1 - r) = \alpha t$. Với $r = t - 1$, điều này trở thành $t (2ik - \alpha) = 2ik$, và khi đó $r = t - 1 = \alpha / (2ik - \alpha)$. Vì $\alpha$ và $k$ thực nên $2ik - \alpha \ne 0$.
:::

::: example ex:scat-delta (Rào thế delta)
Theo @prop:scat-delta, $|t|^2 = \frac{4k^2}{4k^2 + \alpha^2} = \frac{E}{E + \alpha^2/4}$ ở năng lượng $E = k^2$, với cả hai dấu của $\alpha$, và $|r|^2 = \frac{\alpha^2}{4k^2 + \alpha^2}$ (@fig:scat-delta). Các sóng chậm bị phản xạ, các sóng nhanh đi qua, và một nửa đi qua tại $E = \alpha^2/4$. Công thức của $t$ thác triển được lên $k \in \mathbb{C}$, với một cực điểm tại $k = -i\alpha/2$. Với $\alpha < 0$, cực điểm nằm tại $i|\alpha|/2$, nơi $e^{ikx} = e^{-|\alpha| x/2}$ tắt dần: đó là trạng thái liên kết của @ex:krel-delta-bound-state (@exr:scat-pole-bound).
:::

::: figure fig:scat-delta {fig=n12-scat-delta width=0.95}
Các đại lượng $|t(k)|^2$ (nét liền) và $|r(k)|^2$ (nét đứt) của tương tác điểm với $\alpha = 1$, theo $k$. Hai đường cắt nhau tại $k = \frac12$, nơi năng lượng là $\alpha^2/4$, và tổng của chúng bằng $1$.
:::

::: example ex:scat-square-well (Giếng vuông)
Cho $V = -V_0$ trên $(-a, a)$ và $0$ ở nơi khác, với $V_0 > 0$, và $q = \sqrt{k^2 + V_0}$. Ghép khớp $u$ và $u'$ tại $\pm a$, như trong @alg:scat-transfer, ta được
$$ |t(k)|^{-2} = 1 + \frac{V_0^2 \sin^2 (2qa)}{4 k^2 q^2} . $$
Vậy giếng trong suốt, tức là $|t| = 1$, đúng khi $2qa = n\pi$, nghĩa là tại các năng lượng $E_n = \frac{n^2 \pi^2}{4a^2} - V_0 > 0$, khi bề rộng giếng bằng một số nguyên lần nửa bước sóng (@fig:scat-square-well). Giữa các năng lượng đó $|t|^2$ hạ xuống, và khi $k \to 0$ nó dần tới $0$ trừ khi $\sin 2qa = 0$ ở đó.
:::

::: figure fig:scat-square-well {fig=n12-scat-square-well width=0.95}
Đại lượng $|t|^2$ của giếng vuông với $V_0 = 5$ và $a = 1$, theo năng lượng $E = k^2$. Các chấm đánh dấu các năng lượng trong suốt $E_2 = 4.87$, $E_3 = 17.21$ và $E_4 = 34.48$.
:::

::: proposition prop:scat-reflectionless (Một giếng không phản xạ)
Với $V = -2 \operatorname{sech}^2 x$ và mọi $k > 0$,
$$ f_+(x, k) = e^{ikx} \, \frac{k + i \tanh x}{k + i} , \qquad r(k) = 0 , \qquad t(k) = \frac{k + i}{k - i} . $$
:::

::: proof
Đặt $u = e^{ikx} (k + i \tanh x)$. Khi đó $u' = ik u + i e^{ikx} \operatorname{sech}^2 x$ và, với $(\operatorname{sech}^2 x)' = -2 \operatorname{sech}^2 x \tanh x$,
$$ u'' = -k^2 u - 2k e^{ikx} \operatorname{sech}^2 x - 2i e^{ikx} \operatorname{sech}^2 x \tanh x = -k^2 u - 2 \operatorname{sech}^2 x \, u . $$
Do đó $u$ là nghiệm của @eq:scat-ode. Khi $x \to \infty$, $\tanh x \to 1$ và $\operatorname{sech}^2 x \to 0$, nên $u / (k + i)$ có dáng điệu tiệm cận của $f_+$. Khi $x \to -\infty$, $\tanh x \to -1$, và $g = f_+ - \frac{k - i}{k + i} \overline{f_-}$ là một nghiệm với $g, g' \to 0$ tại $-\infty$. Viết $g = c_1 \overline{f_-} + c_2 f_-$; khi đó hàm $c_1 e^{ikx} + c_2 e^{-ikx}$ và đạo hàm của nó dần tới $0$, điều này buộc $c_1 = c_2 = 0$. Vậy $a = \frac{k - i}{k + i}$ và $b = 0$.
:::

::: example ex:scat-sech (Giếng sech²)
Giếng $-2 \operatorname{sech}^2 x$ không phản xạ gì ở bất kỳ năng lượng nào, và $|t| = 1$. Nó vẫn có tác động: $t$ có pha $2 \arctan(1/k)$, nên một bó sóng truyền qua đến sớm hơn một bó sóng tự do. Tại $k = i$, công thức cho $f_+(x, i) = \frac12 \operatorname{sech} x$, một hàm riêng với trị riêng $k^2 = -1$, tại cực điểm của $t$. Các giếng $-a \operatorname{sech}^2 x$ với $a \ne n(n + 1)$ thì có phản xạ (@fig:scat-reflectionless). Phép phân tích thành nhân tử đằng sau công thức này là @exr:scat-factorization, và @prop:scat-sech-bound-state cho thấy $-1$ là trị riêng duy nhất.
:::

::: figure fig:scat-reflectionless {fig=n12-scat-reflectionless width=0.95}
Đại lượng $|t(k)|^2$ của các giếng $-a \operatorname{sech}^2 x$ theo $k$, được tính bằng các ma trận truyền trên $[-20, 20]$, với $a = 1$ (nét đứt), $a = 2$ (nét liền) và $a = 2.5$ (nét chấm). Với $a = 2$, nó bằng $1$ tại mọi $k$.
:::

::: proposition prop:scat-sech-bound-state (Trạng thái liên kết của giếng sech²)
Cho $H = -\frac{d^2}{dx^2} - 2 \operatorname{sech}^2 x$ trên $H^2(\mathbb{R})$. Khi đó $-1$ là trị riêng duy nhất của $H$, nó đơn, và không gian riêng của nó được sinh bởi $\operatorname{sech} x$.
:::

::: proof
Đặt $A = \frac{d}{dx} + \tanh x$, nên $A^* = -\frac{d}{dx} + \tanh x$. Vì $(\tanh x)' = \operatorname{sech}^2 x = 1 - \tanh^2 x$, một phép tính trực tiếp cho $A^* A = H + 1$ và $A A^* = H_0 + 1$ (hiểu theo đạo hàm yếu, đẳng thức đầu với $u \in H^2$ và đẳng thức sau trên $H^2 = \{ v \in H^1 : A^* v \in H^1 \}$, vì $\tanh x$ trơn và có các đạo hàm bị chặn). Do $(\operatorname{sech} x)' = -\operatorname{sech} x \tanh x$, ta có $A \operatorname{sech} x = 0$, nên $H \operatorname{sech} x = -\operatorname{sech} x$, và $\operatorname{sech} x \in H^2$. Bây giờ cho $Hu = Eu$ với $u \in H^2$. Khi đó $Au \in H^1$ và $A^* (Au) = (H + 1) u = (E + 1) u \in H^1$, nên $(Au)' = \tanh x \, Au - (E + 1) u \in H^1$ và $Au \in H^2$. Khi đó đẳng thức $A A^* (Au) = (E + 1) Au$ cho $H_0 (Au) = E \, Au$. Phổ của $H_0$ thuần túy liên tục tuyệt đối (@prop:spub-laplacian), nên $H_0$ không có trị riêng và $Au = 0$. Khi đó $(u \cosh x)' = \cosh x \, Au = 0$, nên $u \in \mathbb{C} \operatorname{sech} x$, và $E = -1$ vì $u \ne 0$.
:::

Pha của $t$ còn đếm số trạng thái liên kết. Levinson tìm ra cách đếm này cho các bài toán xuyên tâm [@levinson1949b]; trên đường thẳng, nó được phát biểu như sau.

::: theorem thm:scat-levinson (Định lý Levinson)
Gọi $N$ là số trị riêng âm của $H$, và cho $\arg t$ liên tục trên $(0, \infty)$ với $\arg t(k) \to 0$ khi $k \to \infty$. Nếu $t(k) \to 0$ khi $k \to 0$ thì $\arg t(0+) = \pi (N - \frac12)$; nếu không thì $\arg t(0+) = \pi N$.
:::

Với tương tác điểm, $\arg t(0+)$ bằng $\frac\pi2$ khi $\alpha < 0$ và bằng $-\frac\pi2$ khi $\alpha > 0$; với $-2 \operatorname{sech}^2 x$, nơi $t(0) = -1$, nó bằng $\pi$.

::: check chk:scat-one-dimension
1. Tìm $|t(1)|^2$ của tương tác điểm với $\alpha = 2$.
2. Kiểm tra rằng $W(e^{ikx}, e^{-ikx}) = -2ik$.
:::
