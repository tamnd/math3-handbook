---
title: "Khoảng"
source: content/N24-integral-equations/07-singular-equations/05-siec-interval.md
source_hash: "ff9a364b"
translator: agent
reviewed_by: ""
---

Ta trở lại với cánh máy bay. Một khoảng có các đầu mút, và ở đó công thức $S^2 = I$ sai. Mật độ có thể tăng ở các đầu mút, và trong Mục 7.1 ta đã thấy rằng phải cho phép nó tăng. Các đa thức Chebyshev giải phương trình một cách trọn vẹn.

## Biến đổi Hilbert hữu hạn

Một hàm $\varphi$ trên $(-1, 1)$ là *liên tục Hölder địa phương* nếu trên mỗi khoảng $[-r, r]$ với $r < 1$, hàm này thỏa mãn một điều kiện Hölder, với một số mũ và một hằng số có thể phụ thuộc vào $r$. Nếu một hàm như thế còn khả tích, thì **biến đổi Hilbert hữu hạn** của $\varphi$ là
$$ (T\varphi)(x) = \frac1\pi \operatorname{PV} \int_{-1}^1 \frac{\varphi(t)}{t - x} \, dt \qquad (-1 < x < 1) . $$ {#eq:siec-finite-hilbert}
Giá trị chính này tồn tại. Ở gần $x$, ta có $|\varphi(t) - \varphi(x)| \le M|t - x|^\alpha$, nên phần có hiệu này lấy tích phân được, và tích phân của $\frac{1}{t - x}$ trên $\varepsilon < |t - x| < \delta$ bằng 0. Theo ký hiệu của Chương 6, $T = iS$ với cung $[-1, 1]$. Trên đường thẳng thực, cũng nhân ấy cho biến đổi Hilbert với dấu ngược lại, $T = -H$.

Phép đổi biến $t = \cos\theta$ là tự nhiên, vì $\frac{dt}{\sqrt{1 - t^2}}$ trở thành $-d\theta$. Ta gắn với $\varphi$ hàm chẵn
$$ h(\theta) = \varphi(\cos\theta) \, |\sin\theta| , \qquad -\pi < \theta < \pi . $$ {#eq:siec-even}

::: lemma lem:siec-circle (Từ khoảng sang đường tròn) {lean="none: dựa trên các tích phân theo nghĩa giá trị chính, mà thư viện không có"}
Cho $\varphi$ khả tích và liên tục Hölder địa phương trên $(-1, 1)$. Khi đó với $0 < \theta_0 < \pi$,
$$ \sin\theta_0 \, (T\varphi)(\cos\theta_0) = -\frac{1}{2\pi} \operatorname{PV} \int_{-\pi}^\pi h(\theta) \cot \frac{\theta - \theta_0}{2} \, d\theta . $$ {#eq:siec-to-circle}
Nếu $h$ thuộc $C^\alpha$ và có chu kỳ $2\pi$, thì vế phải là $-(\mathcal{H}h)(\theta_0)$ với toán tử $\mathcal{H}$ của @eq:siec-hilbert-kernel.
:::

::: proof
Từ $\cos\theta_0 - \cos\theta = 2 \sin\frac{\theta + \theta_0}{2} \sin\frac{\theta - \theta_0}{2}$ và từ công thức sin của một hiệu,
$$ \cot \frac{\theta - \theta_0}{2} - \cot \frac{\theta + \theta_0}{2} = \frac{\sin\theta_0}{\sin\frac{\theta - \theta_0}{2} \sin\frac{\theta + \theta_0}{2}} = \frac{2\sin\theta_0}{\cos\theta_0 - \cos\theta} . $$ {#eq:siec-cot-difference}
Đặt $t = \cos\theta$ và $x = \cos\theta_0$ trong @eq:siec-finite-hilbert. Khi đó $\varphi(t) \, dt$ trở thành $h(\theta) \, d\theta$ trên $(0, \pi)$. Phần bỏ ra đối xứng quanh $x$ trở thành một phần bỏ ra từ $\theta_0 - \varepsilon_1$ đến $\theta_0 + \varepsilon_2$ với $\frac{\varepsilon_1}{\varepsilon_2} \to 1$, vì hàm cosin có đạo hàm khác 0 tại $\theta_0$. Như trong phần 3 của @prop:plem-principal-value, giới hạn này bằng giới hạn ứng với một phần bỏ ra đối xứng. Vậy
$$ \begin{aligned} \sin\theta_0 \, (T\varphi)(\cos\theta_0) &= \frac1\pi \operatorname{PV} \int_0^\pi h(\theta) \, \frac{\sin\theta_0}{\cos\theta - \cos\theta_0} \, d\theta \\ & = -\frac{1}{2\pi} \operatorname{PV} \int_0^\pi h(\theta) \Big( \cot \frac{\theta - \theta_0}{2} - \cot \frac{\theta + \theta_0}{2} \Big) d\theta . \end{aligned} $$
Trong số hạng thứ hai, thay $\theta$ bằng $-\theta$. Vì $h$ là hàm chẵn và cotang là hàm lẻ, số hạng này trở thành tích phân của $h(\theta) \cot\frac{\theta - \theta_0}{2}$ trên $(-\pi, 0)$.
:::

Các đa thức Chebyshev loại một thỏa mãn $T_n(\cos\theta) = \cos n\theta$ (@def:sw-chebyshev-polynomial). Các *đa thức loại hai* được cho bởi
$$ U_n(\cos\theta) = \frac{\sin (n + 1)\theta}{\sin\theta} \quad (n \ge 0) , \qquad U_{-1} = 0 . $$ {#eq:siec-second-kind-polynomial}
Vậy $U_0 = 1$, $U_1(x) = 2x$, và từ $\sin(n + 2)\theta + \sin n\theta = 2 \cos\theta \sin(n + 1)\theta$ ta được $U_{n+1} = 2xU_n - U_{n-1}$. Do đó $U_n$ là một đa thức bậc $n$, chẳng hạn $U_2(x) = 4x^2 - 1$.

::: proposition prop:siec-chebyshev (Biến đổi Hilbert hữu hạn của các đa thức Chebyshev) {lean="none: thư viện có các đa thức T và U, nhưng không có tích phân theo nghĩa giá trị chính"}
Với $-1 < x < 1$,
$$ \begin{aligned} \frac1\pi \operatorname{PV} \int_{-1}^1 \frac{T_n(t)}{\sqrt{1 - t^2}} \, \frac{dt}{t - x} &= U_{n-1}(x) \quad (n \ge 0) , \\ \frac1\pi \operatorname{PV} \int_{-1}^1 \sqrt{1 - t^2} \, U_{n-1}(t) \, \frac{dt}{t - x} &= -T_n(x) \quad (n \ge 1) . \end{aligned} $$ {#eq:siec-chebyshev}
:::

::: proof
Với $\varphi = \frac{T_n}{\sqrt{1 - t^2}}$, ta có $h(\theta) = \cos n\theta$. Theo @lem:siec-circle và @eq:siec-hilbert-fourier, $\sin\theta_0 \, (T\varphi)(\cos\theta_0) = \sin n\theta_0$, và đây là công thức thứ nhất. Với $\varphi = \sqrt{1 - t^2} \, U_{n-1}$, ta có $h(\theta) = \sin n\theta \, \sin\theta = \frac12 \big( \cos (n-1)\theta - \cos (n+1)\theta \big)$. Vậy $\sin\theta_0 \, (T\varphi)(\cos\theta_0) = \frac12 \big( \sin (n - 1)\theta_0 - \sin (n + 1)\theta_0 \big) = -\cos n\theta_0 \, \sin\theta_0$.
:::

Với $n = 0$ và $n = 1$, công thức thứ nhất là @eq:siec-two-integrals. @fig:siec-chebyshev cho thấy trường hợp $n = 3$.

::: figure fig:siec-chebyshev {fig=n24-siec-chebyshev width=0.95}
Bên trái: mật độ $\frac{T_3(t)}{\sqrt{1 - t^2}}$. Bên phải: biến đổi Hilbert hữu hạn của nó, $U_2(x) = 4x^2 - 1$. Mật độ không bị chặn ở các đầu mút, còn biến đổi là một đa thức.
:::

## Mọi nghiệm

Không gian mật độ nào là thích hợp? Các hàm $\frac{T_n}{\sqrt{1 - t^2}}$ phải thuộc không gian ấy, mà chúng không thuộc $L^2(-1, 1)$. Gọi $\mathcal{L}$ là không gian các hàm đo được trên $(-1, 1)$ với
$$ \lVert \varphi \rVert_{\mathcal{L}}^2 = \int_{-1}^1 |\varphi(t)|^2 \sqrt{1 - t^2} \, dt = \int_0^\pi |h(\theta)|^2 \, d\theta < \infty . $$ {#eq:siec-weighted}
Công thức thứ hai là phép đổi biến $t = \cos\theta$. Vậy $\varphi \mapsto h$ là một phép đẳng cự từ $\mathcal{L}$ lên $L^2(0, \pi)$. Phép này biến $\frac{T_n}{\sqrt{1 - t^2}}$ thành $\cos n\theta$ và biến $U_{n-1}$ thành $\sin n\theta$. Các cosin với $n \ge 0$ cũng như các sin với $n \ge 1$ đều là hệ trực giao đầy đủ trong $L^2(0, \pi)$, vì một hàm chẵn hoặc lẻ trên $(-\pi, \pi)$ có chuỗi Fourier như thế. Do đó mỗi $\varphi \in \mathcal{L}$ có hai khai triển,
$$ \varphi(t) = \frac{1}{\sqrt{1 - t^2}} \sum_{n=0}^\infty a_n T_n(t) = \sum_{n=1}^\infty b_n U_{n-1}(t) , \qquad \lVert \varphi \rVert_{\mathcal{L}}^2 = \pi |a_0|^2 + \frac\pi2 \sum_{n=1}^\infty |a_n|^2 = \frac\pi2 \sum_{n=1}^\infty |b_n|^2 . $$ {#eq:siec-expansions}
Các tổng hội tụ trong $\mathcal{L}$, và
$$ a_0 = \frac1\pi \int_{-1}^1 \varphi(t) \, dt . $$ {#eq:siec-mean}
Không gian này chứa $L^2(-1, 1)$, vì trọng không vượt quá 1. Theo bất đẳng thức Cauchy-Schwarz cho $h$, $\int_{-1}^1 |\varphi| \, dt \le \sqrt\pi \, \lVert \varphi \rVert_{\mathcal{L}}$. Vậy mọi hàm thuộc $\mathcal{L}$ đều khả tích.

Theo @prop:siec-chebyshev, toán tử bị chặn duy nhất $T$ trên $\mathcal{L}$ trùng với @eq:siec-finite-hilbert trên các tổng hữu hạn là
$$ T \Big( \frac{1}{\sqrt{1 - t^2}} \sum_{n=0}^\infty a_n T_n \Big) = \sum_{n=1}^\infty a_n U_{n-1} . $$ {#eq:siec-extended}
Với một $\varphi \in \mathcal{L}$ tổng quát, ta *định nghĩa* $T\varphi$ bằng công thức này. Bổ đề tiếp theo cho thấy rằng đây là giá trị chính mỗi khi $\varphi$ liên tục Hölder ở bên trong khoảng.

::: lemma lem:siec-principal-value (Định nghĩa trùng với giá trị chính) {lean="none: dựa trên các tích phân theo nghĩa giá trị chính, mà thư viện không có"}
Cho $\varphi \in \mathcal{L}$ liên tục Hölder địa phương trên $(-1, 1)$. Khi đó @eq:siec-finite-hilbert là một hàm liên tục Hölder địa phương của $x$, và hàm này bằng @eq:siec-extended với hầu hết mọi $x$.
:::

::: proof
Với $\varphi \in \mathcal{L}$, ta thác triển $h$ thành một hàm chẵn. Công thức
$$ \sin\theta_0 \, (T\varphi)(\cos\theta_0) = -(\mathcal{H}h)(\theta_0) \quad \text{trong } L^2(0, \pi) $$ {#eq:siec-extended-circle}
đúng với toán tử @eq:siec-extended: cả hai vế đều phụ thuộc liên tục vào $\varphi$, và chúng trùng nhau với mỗi $\frac{T_n}{\sqrt{1 - t^2}}$. Bây giờ cho $0 < r < r_1 < 1$, và cho $\eta$ là một hàm Lipschitz bằng 1 trên $[-r_1, r_1]$ và bằng 0 ở gần $\pm 1$. Ta chứng minh khẳng định trên $(-r, r)$ cho cả hai số hạng của $\varphi = \eta\varphi + (1 - \eta)\varphi$.

*Số hạng $\eta\varphi$.* Hàm $h$ của số hạng này bằng 0 ở gần 0 và ở gần $\pm\pi$, và thuộc $C^\alpha$ với chu kỳ $2\pi$, với một số $\alpha < 1$ nào đó. Vậy @lem:siec-circle và @eq:siec-extended-circle có cùng vế phải, và theo @thm:plem-privalov, vế này thuộc $C^\alpha$.

*Số hạng $(1 - \eta)\varphi$.* Gọi $\mathcal{L}_1$ là không gian mọi $\chi \in \mathcal{L}$ bằng 0 trên $(-r_1, r_1)$. Với $\chi \in \mathcal{L}_1$ và $|x| < r$, tích phân $\frac1\pi \int_{-1}^1 \frac{\chi(t)}{t - x} \, dt$ không có điểm kỳ dị. Tích phân này có đạo hàm bị chặn theo $x$, và có môđun không vượt quá $\frac{1}{\pi(r_1 - r)} \int |\chi| \, dt \le M \lVert \chi \rVert_{\mathcal{L}}$. Vậy tích phân này và toán tử @eq:siec-extended đều là các ánh xạ liên tục từ $\mathcal{L}_1$ vào $L^2(-r, r)$. Theo phần thứ nhất, chúng trùng nhau với các hàm Lipschitz $\chi$ thuộc $\mathcal{L}_1$ và bằng 0 ở gần $\pm 1$. Các hàm này trù mật trong $\mathcal{L}_1$. Vậy hai ánh xạ bằng nhau.
:::

::: theorem thm:siec-finite-hilbert (Phương trình cánh máy bay) {lean="none: dựa trên các tích phân theo nghĩa giá trị chính, mà thư viện không có"}
1. Toán tử $T$ biến $\mathcal{L}$ lên $\mathcal{L}$. Hạt nhân của nó được sinh bởi $\frac{1}{\sqrt{1 - t^2}}$. Với $\varphi \in \mathcal{L}$,
$$ \lVert T\varphi \rVert_{\mathcal{L}}^2 = \lVert \varphi \rVert_{\mathcal{L}}^2 - \frac1\pi \Big| \int_{-1}^1 \varphi(t) \, dt \Big|^2 . $$ {#eq:siec-hilbert-norm}
2. Với $f \in \mathcal{L}$, các nghiệm của $T\varphi = f$ trong $\mathcal{L}$ là
$$ \varphi(x) = \frac{1}{\sqrt{1 - x^2}} \Big( C - T \big( \sqrt{1 - t^2} \, f \big)(x) \Big) , \qquad C = \frac1\pi \int_{-1}^1 \varphi(t) \, dt , $$ {#eq:siec-hilbert-general}
với $C \in \mathbb{C}$ tùy ý.
3. Giả sử $f$ thỏa mãn một điều kiện Hölder trên $[-1, 1]$. Khi đó các nghiệm liên tục Hölder địa phương, và $T\varphi = f$ đúng theo nghĩa giá trị chính tại mỗi $x \in (-1, 1)$. Có đúng một nghiệm bị chặn ở gần $x = 1$, và nghiệm này tiến tới 0 tại đó. Đó là
$$ \varphi_1(x) = -\sqrt{\frac{1 - x}{1 + x}} \; T \Big( \sqrt{\frac{1 + t}{1 - t}} \, f \Big)(x) , \qquad \int_{-1}^1 \varphi_1 \, dt = -\int_{-1}^1 \sqrt{\frac{1 + t}{1 - t}} \, f(t) \, dt . $$ {#eq:siec-bounded-right}
Có đúng một nghiệm bị chặn ở gần $x = -1$, và nghiệm này tiến tới 0 tại đó. Đó là
$$ \varphi_2(x) = -\sqrt{\frac{1 + x}{1 - x}} \; T \Big( \sqrt{\frac{1 - t}{1 + t}} \, f \Big)(x) , \qquad \int_{-1}^1 \varphi_2 \, dt = \int_{-1}^1 \sqrt{\frac{1 - t}{1 + t}} \, f(t) \, dt . $$ {#eq:siec-bounded-left}
4. Cho $f$ như trong phần 3. Có một nghiệm bị chặn ở gần cả hai đầu mút khi và chỉ khi
$$ \int_{-1}^1 \frac{f(t)}{\sqrt{1 - t^2}} \, dt = 0 . $$ {#eq:siec-both-ends}
Khi đó nghiệm này là $\varphi(x) = -\sqrt{1 - x^2} \; T \Big( \dfrac{f}{\sqrt{1 - t^2}} \Big)(x)$.
:::

::: proof
Các phần 1 và 2 là một phép tính với hai khai triển. Trong phần 3, ta đưa một nhân tử $1 - t$ qua toán tử $T$.

*Phần 1.* Nếu $f = \sum_{n \ge 1} b_n U_{n-1} \in \mathcal{L}$, thì hàm $\varphi$ với $a_n = b_n$ khi $n \ge 1$ và với $a_0$ bất kỳ thuộc $\mathcal{L}$, và $T\varphi = f$. Không có nghiệm nào khác, do tính duy nhất của các hệ số. Các chuẩn có trong @eq:siec-expansions, và $\pi |a_0|^2 = \frac1\pi |\int\varphi|^2$ theo @eq:siec-mean.

*Phần 2.* Gọi $Rf = \frac{1}{\sqrt{1 - t^2}} \sum_{n \ge 1} b_n T_n$ là nghiệm có $a_0 = 0$. Với các tổng hữu hạn $f$, công thức thứ hai của @eq:siec-chebyshev nói rằng
$$ \sqrt{1 - x^2} \, (Rf)(x) = -T \big( \sqrt{1 - t^2} \, f \big)(x) . $$
Phép nhân với $\sqrt{1 - t^2}$ bị chặn trên $\mathcal{L}$, và $R$ cũng như $T$ cũng bị chặn. Vậy công thức đúng với mọi $f \in \mathcal{L}$. Nghiệm tổng quát là $Rf$ cộng với $\frac{C}{\sqrt{1 - x^2}}$, và $a_0 = C$.

*Phần 3, bên trong khoảng.* Giả sử $f$ có số mũ Hölder $\alpha < 1$. Hàm $h$ của mật độ $\sqrt{1 - t^2} \, f$ là $f(\cos\theta) \sin^2\theta$. Hàm này thuộc $C^\alpha$ và có chu kỳ $2\pi$. Vậy $T(\sqrt{1 - t^2} f)$ liên tục Hölder địa phương theo @lem:siec-principal-value, và $\varphi$ trong @eq:siec-hilbert-general cũng vậy. Cũng theo bổ đề ấy, cả hai vế của $T\varphi = f$ đều là hàm liên tục, với $T\varphi$ hiểu theo nghĩa giá trị chính. Chúng bằng nhau hầu khắp nơi, nên bằng nhau ở mọi nơi.

*Phần 3, đầu mút 1.* Đặt $u(t) = \sqrt{\frac{1 + t}{1 - t}} \, f(t)$. Khi đó $u \in \mathcal{L}$, và $\sqrt{1 - t^2} \, f(t) = (1 - t) \, u(t)$. Vì $\frac{1 - t}{t - x} = \frac{1 - x}{t - x} - 1$,
$$ T \big( \sqrt{1 - t^2} \, f \big)(x) = (1 - x) \, (Tu)(x) - \frac1\pi \int_{-1}^1 u(t) \, dt . $$
Ta thay công thức này vào @eq:siec-hilbert-general:
$$ \varphi(x) = -\sqrt{\frac{1 - x}{1 + x}} \, (Tu)(x) + \frac{1}{\sqrt{1 - x^2}} \Big( C + \frac1\pi \int_{-1}^1 u(t) \, dt \Big) . $$ {#eq:siec-split-end}
Ta chỉ ra rằng số hạng thứ nhất tiến tới 0 khi $x \to 1$. Với mật độ $u$, ta có $h(\theta) = (1 + \cos\theta) f(\cos\theta)$, vì $\sqrt{\frac{1 + \cos\theta}{1 - \cos\theta}} = \frac{1 + \cos\theta}{\sin\theta}$ trên $(0, \pi)$. Vậy $h$ thuộc $C^\alpha$ và có chu kỳ $2\pi$, và $\mathcal{H}h$ thuộc $C^\alpha$ theo @thm:plem-privalov. Vì $h$ là hàm chẵn, $\mathcal{H}h$ là hàm lẻ, nên $|(\mathcal{H}h)(\theta_0)| \le M|\theta_0|^\alpha$. Theo @lem:siec-circle, với $x = \cos\theta_0$,
$$ -\sqrt{\frac{1 - x}{1 + x}} \, (Tu)(x) = \frac{1 - \cos\theta_0}{\sin\theta_0} \cdot \frac{(\mathcal{H}h)(\theta_0)}{\sin\theta_0} = \frac{(\mathcal{H}h)(\theta_0)}{1 + \cos\theta_0} \to 0 \quad (\theta_0 \to 0) . $$ {#eq:siec-end-value}
Vậy $\varphi$ bị chặn ở gần 1 khi và chỉ khi biểu thức trong ngoặc ở @eq:siec-split-end bằng 0. Điều này cho @eq:siec-bounded-right.

*Phần 3, đầu mút $-1$.* Nếu $\varphi$ là nghiệm của $T\varphi = f$, thì $\varphi(-x)$ là nghiệm của phương trình với vế phải $-f(-x)$. Phép đổi này đổi chỗ hai đầu mút và cho @eq:siec-bounded-left.

*Phần 4.* Một nghiệm bị chặn ở gần cả hai đầu mút vừa là $\varphi_1$ vừa là $\varphi_2$. Hai nghiệm $\varphi_1$ và $\varphi_2$ bằng nhau khi và chỉ khi các tích phân của chúng bằng nhau. Hiệu của hai tích phân là
$$ \int_{-1}^1 \bigg( \sqrt{\frac{1 - t}{1 + t}} + \sqrt{\frac{1 + t}{1 - t}} \bigg) f(t) \, dt = 2 \int_{-1}^1 \frac{f(t)}{\sqrt{1 - t^2}} \, dt . $$
Nếu hiệu này bằng 0, đặt $v = \frac{f}{\sqrt{1 - t^2}} \in \mathcal{L}$. Từ $\frac{1 + t}{t - x} = \frac{1 + x}{t - x} + 1$ và $\int v = 0$, ta được $Tu = T((1 + t)v) = (1 + x) \, Tv$, và @eq:siec-bounded-right trở thành công thức trong phần 4.
:::

Một số vế phải có bước nhảy, chẳng hạn với một cánh có cánh tà (@exr:siec-flap). Đối với đầu mút 1, chứng minh chỉ cần điều kiện Hölder ở gần đầu mút này. Giả sử $f \in \mathcal{L}$ thỏa mãn một điều kiện Hölder trên $[1 - \varepsilon, 1]$. Viết $f = f_1 + f_2$, trong đó $f_1$ là Hölder trên $[-1, 1]$ và $f_2 = 0$ ở gần 1. Với $f_2$, hàm $u$ bằng 0 ở gần 1. Vậy $Tu$ bị chặn ở gần 1, và số hạng thứ nhất trong @eq:siec-split-end tiến tới 0. Do đó có đúng một nghiệm bị chặn ở gần 1, và tích phân của nghiệm này vẫn là $-\int_{-1}^1 \sqrt{\frac{1 + t}{1 - t}} \, f(t) \, dt$.

Có thể thấy bốn kiểu dáng điệu ở các đầu mút trong @fig:siec-ends.

::: figure fig:siec-ends {fig=n24-siec-ends width=0.95}
Bên trái: ba nghiệm của $T\varphi = 1$. Một nghiệm bị chặn ở đầu mút phải, một nghiệm ở đầu mút trái, và một nghiệm không bị chặn ở đầu mút nào. Không có nghiệm nào bị chặn ở cả hai đầu mút, vì $\int \frac{dt}{\sqrt{1 - t^2}} \ne 0$. Bên phải: với $T\varphi = x$, một nghiệm, $-\sqrt{1 - x^2}$, bị chặn ở cả hai đầu mút, còn mọi nghiệm khác không bị chặn ở đầu mút nào.
:::

Vậy toán tử $T$ trên $\mathcal{L}$ là một toán tử Fredholm có chỉ số 1. Nếu ta chỉ nhận các nghiệm bị chặn ở một đầu mút cho trước, thì có đúng một nghiệm với mỗi hàm Hölder $f$, và đây là chỉ số 0. Nếu ta đòi hỏi một nghiệm bị chặn ở cả hai đầu mút, thì có một điều kiện đối với $f$, như với chỉ số $-1$. Dáng điệu ở các đầu mút là một phần của bài toán, không phải là một chi tiết phụ.

::: pitfall pit:siec-same-equation (Nghiệm chỉ dùng cho một đầu mút)
Ba công thức trong định lý không phải là ba cách viết cùng một hàm. Một chương trình dùng @eq:siec-bounded-left để tính cánh máy bay sẽ cho một nghiệm đúng của phương trình tích phân, và một lực nâng sai: với tấm phẳng là $-2\pi\alpha$ thay cho $2\pi\alpha$. Một phép thử thay kết quả vào phương trình tích phân không thể phát hiện lỗi này.
:::

## Cánh cong

Cho cánh là đường cong mỏng $y = w(x)$, $-1 \le x \le 1$, có hệ số góc nhỏ. Không khí chảy dọc theo cánh, nên vận tốc thẳng đứng tại cánh là $U w'(x)$. Dòng khí cho $\alpha U$, và các xoáy cho $-\frac{1}{2\pi} \operatorname{PV} \int \frac{\gamma(t)}{x - t} \, dt$. Viết theo $T$, phương trình @eq:siec-airfoil trở thành
$$ T\gamma = -2U \big( \alpha - w'(x) \big) . $$ {#eq:siec-wing}
Với điều kiện tại mép sau, nghiệm là $\varphi_1$, và @eq:siec-bounded-right cho lực nâng mà không cần biết nghiệm:
$$ C_L = \frac1U \int_{-1}^1 \gamma(t) \, dt = 2 \int_{-1}^1 \sqrt{\frac{1 + t}{1 - t}} \, \big( \alpha - w'(t) \big) \, dt . $$ {#eq:siec-wing-lift}
Trọng này lớn ở gần $t = 1$. Vậy hình dạng ở gần mép sau có ảnh hưởng lớn nhất. Đây là lý do vì sao phi công thay đổi lực nâng bằng các cánh tà ở mép sau. @exr:siec-flap tính một trường hợp.

::: example ex:siec-camber (Một cánh cong)
Cho $w(x) = \frac\beta2 (1 - x^2)$ với một số nhỏ $\beta > 0$. Cánh là một cung cao nhất ở giữa, với hệ số góc $w'(x) = -\beta x$. Vậy $T\gamma = -2U(\alpha + \beta x)$. Theo @prop:siec-chebyshev, $T \big( \frac{1 - x}{\sqrt{1 - x^2}} \big) = -1$ và $T(\sqrt{1 - x^2}) = -x$. Cả hai hàm đều tiến tới 0 tại 1. Vậy nghiệm là
$$ \gamma(x) = 2U \Big( \alpha \sqrt{\frac{1 - x}{1 + x}} + \beta \sqrt{1 - x^2} \Big) , \qquad C_L = 2\pi \Big( \alpha + \frac\beta2 \Big) . $$ {#eq:siec-camber}
Độ cong của cánh cho lực nâng cả khi $\alpha = 0$. Khi đó nghiệm bị chặn ở cả hai mép, và dòng chảy cũng êm ở mép trước. Với $\alpha = -\frac\beta2$, lực nâng bằng 0.
:::

## Một chương trình

@prop:siec-chebyshev cũng là một thuật toán. Nếu $f = \sum_{k \ge 0} b_k U_k$, thì $\varphi = \frac{1}{\sqrt{1 - x^2}} \sum_k b_k T_{k+1}$ là một nghiệm. Mỗi $T_{k+1}$ bằng 1 tại đầu mút 1. Vì thế ta trừ đi $\sum_k b_k$, và tử số bằng 0 tại đầu mút này.

::: algorithm alg:siec-airfoil (Phương trình cánh máy bay bằng các đa thức Chebyshev)
Đầu vào: hàm `f` và số hệ số `n`. Hàm `Sines` tính $b_0, \ldots, b_{n-1}$ theo $b_{k} = \frac{2}{n+1} \sum_{j=1}^n f(\cos\theta_j) \sin\theta_j \sin (k + 1)\theta_j$ với $\theta_j = \frac{\pi j}{n + 1}$. Đầu ra: các hệ số $d_0, \ldots, d_n$ của nghiệm $\varphi = \frac{1}{\sqrt{1 - x^2}} \sum_k d_k T_k$ của $T\varphi = f$ bị chặn tại $x = 1$. Tích phân của nghiệm là $\pi d_0$. Đây là hàm `Airfoil` của gói `examples/N24/singular`.

```go file=examples/N24/singular/singular.go region=airfoil
d := make(Density, n+1)
for k, b := range Sines(f, n) {
    d[k+1] = b
    d[0] -= b
}
return d
```
:::

Không cần giải hệ tuyến tính nào. Với một đa thức $f$ có bậc nhỏ hơn $n$, kết quả là chính xác nếu không kể sai số làm tròn. Với $f(x) = e^x$, @eq:siec-bounded-right cho tích phân $-\int \sqrt{\frac{1 + t}{1 - t}} \, e^t \, dt = -5.7529629497$. Một công thức cầu phương tính giá trị chính trong @eq:siec-bounded-right cho $\varphi_1(0.5) = -1.9397615415$. Các sai số của chương trình là:

| $n$ | sai số của tích phân | sai số của $\varphi_1(0.5)$ |
|---|---|---|
| 2 | $5.7 \cdot 10^{-1}$ | $3.9 \cdot 10^{-1}$ |
| 4 | $1.0 \cdot 10^{-2}$ | $2.1 \cdot 10^{-3}$ |
| 6 | $8.1 \cdot 10^{-5}$ | $1.6 \cdot 10^{-5}$ |
| 8 | $3.5 \cdot 10^{-7}$ | $2.5 \cdot 10^{-7}$ |
| 10 | $9.4 \cdot 10^{-10}$ | $1.8 \cdot 10^{-10}$ |

Thêm hai hệ số cho thêm khoảng hai chữ số. Nhân tử kỳ dị $\frac{1}{\sqrt{1 - x^2}}$ là một phần của công thức, và các đa thức chỉ xấp xỉ tử số trơn.

::: check chk:siec-interval
1. Tìm mọi nghiệm của $T\varphi = U_3$ trong $\mathcal{L}$.
2. Với những số $c$ nào thì $T\varphi = x + c$ có một nghiệm bị chặn ở cả hai đầu mút?
3. Vì sao không có mâu thuẫn giữa $T(\sqrt{1 - t^2}) = -x$ và hạt nhân $\frac{1}{\sqrt{1 - t^2}}$?
:::
