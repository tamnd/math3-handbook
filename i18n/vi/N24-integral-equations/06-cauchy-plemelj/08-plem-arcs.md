---
title: "Cung và các đầu mút"
source: content/N24-integral-equations/06-cauchy-plemelj/08-plem-arcs.md
source_hash: "0f8a5b41"
translator: agent
reviewed_by: ""
---

Đoạn thẳng của @sec:plem-opening không kín. Trong mục này, $\Gamma$ là một cung: vết của một hàm $\gamma \colon [0, \ell] \to \mathbb{C}$ thuộc lớp $C^2$, đơn ánh và có $\gamma' \ne 0$. Các đầu mút của cung là $a = \gamma(0)$ và $b = \gamma(\ell)$. Như trước, phía bên trái là phía của $i\gamma'(s)$, $C^\alpha(\Gamma)$ được cho bởi @def:plem-hoelder, và
$$ \Phi(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\tau)}{\tau - z} \, d\tau , \qquad (S\varphi)(t) = \frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{\varphi(\tau)}{\tau - t} \, d\tau \quad (t \in \Gamma, \; t \ne a, b) . $$
Bây giờ phần bù của $\Gamma$ liên thông, như ta sẽ chỉ ra trong chứng minh dưới đây, và $\Phi$ là một hàm chỉnh hình duy nhất ở đó. Điều gì xảy ra tại một điểm ở bên trong cung, và điều gì xảy ra tại các đầu mút?

::: proposition prop:plem-ends (Tích phân Cauchy trên một cung) {lean="none: mới; thư viện không có giá trị biên của tích phân Cauchy"}
Cho $\Gamma$ là một cung thuộc lớp $C^2$ từ $a$ đến $b$, và $0 < \alpha \le 1$.

1. Cho $\varphi \in C^\alpha(\Gamma)$. Tại mỗi điểm của $\Gamma$ khác $a$ và $b$, hàm $\Phi$ có các giới hạn liên tục từ bên trái và từ bên phải, và $\Phi^\pm = \pm \frac12 \varphi + \frac12 S\varphi$.
2. Cho $\varphi \in C^\alpha(\Gamma)$. Ở gần $a$, hàm $\Phi(z) + \frac{\varphi(a)}{2\pi i} \log(z - a)$ có giới hạn khi $z \to a$, và ở gần $b$, hàm $\Phi(z) - \frac{\varphi(b)}{2\pi i} \log(z - b)$ có giới hạn khi $z \to b$. Ở đây các lôgarit là các nhánh liên tục ở ngoài $\Gamma$ trong một hình tròn nhỏ quanh $a$ và trong một hình tròn nhỏ quanh $b$. Ở ngoài hình tròn của mỗi lôgarit, ta cho lôgarit đó các giá trị bị chặn tùy ý. Vậy với mọi $z$ ở gần $\Gamma$
$$ \Phi(z) = -\frac{\varphi(a)}{2\pi i} \log(z - a) + \frac{\varphi(b)}{2\pi i} \log(z - b) + \text{một hàm bị chặn} . $$ {#eq:plem-end-log}
3. Cho $\varphi(t) = \psi(t) \, (t - a)^{-\gamma}$ với $\psi \in C^\alpha(\Gamma)$, $\psi(b) = 0$, $0 < \gamma < 1$ và một nhánh liên tục của lũy thừa trên $\Gamma \setminus \{a\}$. Ở gần $a$, gọi $(z - a)^{-\gamma}$ là nhánh liên tục ở ngoài $\Gamma$ có giới hạn từ bên trái là $(t - a)^{-\gamma}$. Nếu $\alpha < \gamma$, thì ở gần $a$
$$ \Phi(z) = \frac{\psi(a)}{2} \, (1 - i \cot \pi\gamma) \, (z - a)^{-\gamma} + O \big( |z - a|^{\alpha - \gamma} \big) . $$ {#eq:plem-end-power}
:::

Chữ $\gamma$ không có đối số là số mũ, còn $\gamma(s)$ là đường cong. Giả thiết $\alpha < \gamma$ không làm mất tính tổng quát, vì ta có thể lấy $\alpha$ nhỏ hơn. Điều kiện $\psi(b) = 0$ chỉ để tránh lôgarit tại $b$. Công thức ở gần $a$ không cần điều kiện này. Chú ý rằng
$$ \frac12 (1 - i \cot \pi\gamma) = \frac{1}{1 - e^{-2\pi i\gamma}} = \frac{e^{\pi i\gamma}}{2i \sin \pi\gamma} . $$ {#eq:plem-end-factor}

::: proof
Hàm $\gamma$ có một mở rộng thuộc lớp $C^2$ lên một khoảng lớn hơn một chút. Hàm $q$ trong chứng minh của @lem:plem-chord-arc khác 0 trên một tập compact, nên cũng khác 0 ở gần tập đó. Vậy $\gamma$ vẫn đơn ánh với $\gamma' \ne 0$ nếu khoảng lớn hơn này đủ nhỏ. Do đó các phần 1 và 2 của @lem:plem-chord-arc và @lem:plem-comparison đúng cho cung này và cho cung dài hơn, với cùng các chứng minh.

*Phần bù của $\Gamma$ liên thông.* Một điểm $z$ ở gần $\Gamma$ có một điểm gần nhất trên cung dài hơn, và điểm này không phải là đầu mút của cung dài hơn. Như trong phần 3 của @lem:plem-chord-arc, từ đó suy ra $z = z_\rho(s)$ với $|\rho|$ nhỏ và với $s$ ở bên trong khoảng lớn hơn. Gọi $R$ là tập mọi cặp $(s, \rho)$ như thế với $|\rho| < \rho_0$. Đó là một hình chữ nhật mở. Theo phần 2 của @lem:plem-chord-arc, $z_\rho(s)$ chỉ nằm trên $\Gamma$ nếu $\rho = 0$ và $0 \le s \le \ell$. Hình chữ nhật $R$ bỏ đi đoạn thẳng này là liên thông, nên ảnh $E$ của tập đó cũng liên thông. Tập $E$ không gặp $\Gamma$, và chứa mọi điểm ở gần $\Gamma$ mà không nằm trên $\Gamma$. Bây giờ cho $V$ là một thành phần liên thông của phần bù của $\Gamma$. Tập $V$ có một điểm biên, và điểm này nằm trên $\Gamma$. Vậy $V$ chứa các điểm của $E$, và do đó chứa cả $E$. Điều này đúng với mỗi thành phần, nên chỉ có một thành phần.

*Phần 1.* Một điểm $z$ ở gần một điểm trong của $\Gamma$ có điểm gần nhất trên $\Gamma$ là một điểm trong, nên $z = z_\rho(s)$ với $0 < s < \ell$. Cho $s$ thuộc một phần compact của $(0, \ell)$. Gọi $b_\rho(u)$ là hiệu trong @eq:plem-comparison với $\sigma = s + u$. Khi đó $|b_\rho| \le M$ theo @lem:plem-comparison, và
$$ \frac{1}{2\pi i} \int_\Gamma \frac{d\tau}{\tau - z} = \frac{1}{2\pi i} \int_{-s}^{\ell - s} \frac{du}{u - i\rho} + \frac{1}{2\pi i} \int_{-s}^{\ell - s} b_\rho(u) \, du . $$
Tích phân $\int_{-s}^{\ell - s} \frac{u + i\rho}{u^2 + \rho^2} \, du$ tiến tới $\log \frac{\ell - s}{s} \pm \pi i$ khi $\rho \to 0\pm$, đều đối với các $s$ này. Tích phân của $b_\rho$ tiến tới tích phân của $b_0$, và cũng đều: với mỗi $\eta > 0$, ta có $b_\rho \to b_0$ đều trên $|u| \ge \eta$, và phần có $|u| < \eta$ không vượt quá $2 \eta M$. Theo lập luận trong phần 2 của @prop:plem-principal-value, giá trị chính với $z = t$ cho $\log \frac{\ell - s}{s}$ và tích phân của $b_0$. Vậy mật độ 1 có các giới hạn $\pm \frac12 + \frac12 S1$. Với một mật độ tổng quát, ta tách $\varphi(t)$ ra như trong @eq:plem-nearest. Tích phân còn lại có một mật độ bằng 0 tại $t$, và @eq:plem-rate-integral đúng mà không cần thay đổi. Phần còn lại của chứng minh @thm:plem-sokhotski-plemelj vẫn như cũ.

*Phần 2.* Tích phân $L(z) = \int_\Gamma \frac{d\tau}{\tau - z}$ có đạo hàm $\int_\Gamma \frac{d\tau}{(\tau - z)^2} = \frac{1}{z - b} - \frac{1}{z - a}$. Gọi $\log(z - b)$ là một nhánh chỉnh hình trong một hình tròn quanh $a$ không chứa $b$. Trong hình tròn này, ở ngoài $\Gamma$, hàm $\log(z - b) - L(z)$ có đạo hàm $\frac{1}{z - a}$, nên là một nhánh của $\log(z - a)$ cộng với một hằng số. Với mật độ $\varphi(a)$, từ đó ta được khẳng định ở gần $a$.

Còn phải xét mật độ $\varphi_0 = \varphi - \varphi(a)$. Ta kéo dài cung một chút qua $a$ và đặt $\varphi_0 = 0$ trên đoạn mới. Vì $\varphi_0(a) = 0$, hàm mới thuộc $C^\alpha$ của cung dài hơn, và tích phân Cauchy $\Phi_0$ của hàm này vẫn như cũ. Nhưng bây giờ $a$ là một điểm trong. Theo phần 1, $\Phi_0$ có các giới hạn từ cả hai phía tại $a$, và hai giới hạn này bằng nhau vì bước nhảy là $\varphi_0(a) = 0$. Vậy $\Phi_0(z)$ có giới hạn khi $z \to a$.

Với $b$, ta chạy trên cung theo chiều ngược lại. Khi đó $\Phi$ đổi dấu. Ở ngoài hai hình tròn, $\Phi$ bị chặn ở gần $\Gamma$, vì các giới hạn trong phần 1 là đều trên các phần compact của cung. Từ đó ta được @eq:plem-end-log.

*Phần 3, lũy thừa thuần túy.* Cho $\eta$ là một hàm trên $\Gamma$ có đạo hàm liên tục theo tham số, bằng 1 ở gần $a$ và bằng 0 ở gần $b$. Trước hết cho $\psi = \eta$, và đặt $\lambda = \frac{1}{1 - e^{-2\pi i\gamma}}$. Nếu ta đi từ bên trái $\Gamma$ vòng quanh $a$ sang bên phải, thì acgumen của $z - a$ tăng thêm $2\pi$. Vậy $(z - a)^{-\gamma}$ có giới hạn $e^{-2\pi i\gamma} (t - a)^{-\gamma}$ từ bên phải. Do đó hàm $\lambda (z - a)^{-\gamma}$ có bước nhảy $\lambda (1 - e^{-2\pi i\gamma})(t - a)^{-\gamma} = (t - a)^{-\gamma}$. Theo phần 1, áp dụng cho các đoạn của $\Gamma$ không chứa $a$, $\Phi$ có cùng bước nhảy ấy ở gần $a$. Vậy $G(z) = \Phi(z) - \lambda (z - a)^{-\gamma}$ có một mở rộng liên tục lên một hình tròn nhỏ quanh $a$ bỏ đi điểm $a$, và theo @lem:plem-glue, mở rộng này chỉnh hình ở đó. Ta chỉ ra rằng $a$ là một điểm kỳ dị bỏ được. Vì $\frac{z - a}{\tau - z} = \frac{\tau - a}{\tau - z} - 1$, ta có
$$ (z - a) \, \Phi(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\eta(\tau) (\tau - a)^{1 - \gamma}}{\tau - z} \, d\tau - \frac{1}{2\pi i} \int_\Gamma \eta(\tau) (\tau - a)^{-\gamma} \, d\tau . $$ {#eq:plem-end-multiply}
Theo tham số, $\tau - a = \gamma(\sigma) - \gamma(0) = \sigma \, q(0, \sigma)$ với $q \ne 0$, nên mật độ $\eta(\tau)(\tau - a)^{1 - \gamma}$ thỏa mãn một điều kiện Hölder với số mũ $1 - \gamma$. Mật độ này bằng 0 tại $a$. Theo chứng minh của phần 2, tích phân thứ nhất có giới hạn khi $z \to a$, và giới hạn này là giá trị của tích phân tại $z = a$. Vậy $(z - a) \Phi(z) \to 0$, và ta cũng có $(z - a)^{1 - \gamma} \to 0$. Do đó $(z - a) G(z) \to 0$, và theo @thm:laur-riemann-removable, $G$ bị chặn ở gần $a$.

*Phần 3, phần còn lại.* Trong trường hợp tổng quát, ta viết $\psi = \psi(a) \eta + \chi$. Khi đó $\chi \in C^\alpha(\Gamma)$ và $\chi(a) = 0$, nên $|\chi(\tau)| \le B|\tau - a|^\alpha$, trong đó số $B$ có thể khác nhau ở mỗi chỗ. Ta chỉ ra rằng tích phân của $\frac{\omega(\tau)}{\tau - z}$ với mật độ $\omega(\tau) = \chi(\tau) (\tau - a)^{-\gamma}$ là $O(d^{\alpha - \gamma})$, trong đó $d = |z - a|$ nhỏ. Ta chia $\Gamma$ thành ba vùng.

- Với $|\tau - a| < \frac d2$, ta có $|\tau - z| \ge \frac d2$. Tích phân có môđun không vượt quá $\frac Bd \int_{|\tau - a| < d/2} |\tau - a|^{\alpha - \gamma} \, |d\tau| \le B d^{\alpha - \gamma}$.
- Với $|\tau - a| > 2d$, ta có $|\tau - z| \ge \frac12 |\tau - a|$. Tích phân có môđun không vượt quá $B \int_{|\tau - a| > 2d} |\tau - a|^{\alpha - \gamma - 1} \, |d\tau| \le B d^{\alpha - \gamma}$, vì $\alpha < \gamma$.
- Gọi $\Gamma_d$ là vùng $\frac d2 \le |\tau - a| \le 2d$. Ở đó $|\omega| \le B d^{\alpha - \gamma}$, và $|\omega(\tau) - \omega(\tau')| \le B d^{-\gamma} |\tau - \tau'|^\alpha$ theo quy tắc tích cho hiệu. Gọi $t$ là một điểm của $\Gamma$ gần $z$ nhất. Khi đó $|t - a| \le 2d$. Nếu $|t - a| < \frac d2$, thì $|\tau - z| \ge |t - z| \ge \frac d2$ với mọi $\tau \in \Gamma$, và tích phân có môđun không vượt quá $B d^{\alpha - \gamma}$. Nếu không, $t \in \Gamma_d$, và
$$ \int_{\Gamma_d} \frac{\omega(\tau)}{\tau - z} \, d\tau = \omega(t) \int_{\Gamma_d} \frac{d\tau}{\tau - z} + \int_{\Gamma_d} \frac{\omega(\tau) - \omega(t)}{\tau - z} \, d\tau . $$
Ở đây $|\tau - t| \le |\tau - z| + |z - t| \le 2|\tau - z|$. Vậy tích phân cuối cùng có môđun không vượt quá $B d^{-\gamma} \int_{\Gamma_d} |\tau - t|^{\alpha - 1} \, |d\tau| \le B d^{\alpha - \gamma}$. Tích phân của $\frac{d\tau}{\tau - z}$ trên $\Gamma_d$ bị chặn. Phần thực của tích phân này là lôgarit của tỉ số hai khoảng cách tính từ $z$, và hai khoảng cách đó nằm giữa $\frac d2$ và $3d$. Theo @lem:plem-comparison, hiệu giữa phần ảo của tích phân này và phần ảo của $\int \frac{du}{u - i\rho}$ trên một khoảng là một số bị chặn, và phần ảo sau có giá trị tuyệt đối không vượt quá $\pi$.

Kết hợp lại, ta được $\Phi(z) = \psi(a) \lambda (z - a)^{-\gamma} + O(1) + O(d^{\alpha - \gamma})$, và $O(1)$ nằm trong số hạng cuối.
:::

Vậy tại một đầu mút mà mật độ khác 0, $\Phi$ không bị chặn. @fig:plem-ends cho thấy hai kiểu tăng.

::: figure fig:plem-ends {fig=n24-plem-ends width=0.72}
Môđun của $\Phi(1 + iy)$ ở gần đầu mút 1 của đoạn $[-1, 1]$, theo khoảng cách $y$ đến đầu mút, với các mật độ 1 và $\frac{1}{\sqrt{1 - t^2}}$. Cả hai thang đều là thang lôgarit. Đường thứ nhất tăng như một lôgarit và đường thứ hai tăng như $y^{-1/2}$.
:::

## Các thừa số tại một đầu mút

Từ @eq:plem-end-power, ta đọc được các giới hạn ở cả hai phía của cung ở gần $a$. Ở bên trái, thừa số của $\psi(a) \, (t - a)^{-\gamma}$ là @eq:plem-end-factor. Ở bên phải, ta nhân thừa số đó với $e^{-2\pi i\gamma}$ và được $\lambda - 1$. Tổng của hai thừa số này là thừa số của $S\varphi$. Tại đầu mút $b$, cho $\varphi(t) = \psi(t) \, (t - b)^{-\gamma}$. Nếu ta chạy trên cung theo chiều ngược lại, thì $\Phi$ và $S\varphi$ đổi dấu, còn bên trái và bên phải đổi chỗ cho nhau.

| mật độ ở gần đầu mút | $\Phi^+$ (bên trái) | $\Phi^-$ (bên phải) | $S\varphi$ trên cung |
| --- | --- | --- | --- |
| $(t - a)^{-\gamma}$ tại đầu mút đầu $a$ | $\frac12 (1 - i \cot \pi\gamma)$ | $\frac12 (-1 - i \cot \pi\gamma)$ | $-i \cot \pi\gamma$ |
| $(t - b)^{-\gamma}$ tại đầu mút cuối $b$ | $\frac12 (1 + i \cot \pi\gamma)$ | $\frac12 (-1 + i \cot \pi\gamma)$ | $i \cot \pi\gamma$ |

Với $\gamma = \frac14$, ba thừa số tại $a$ là $\frac12 - \frac i2$, $-\frac12 - \frac i2$ và $-i$. Với $\gamma = \frac12$, ba thừa số này là $\frac12$, $-\frac12$ và 0. Vậy với $\gamma = \frac12$, hàm $S\varphi$ kỳ dị ít hơn $\varphi$ tại đầu mút. Trường hợp này là quan trọng nhất đối với các Chương 7 và 8.

::: example ex:plem-root (Mật độ có căn)
Cho $\Gamma = [-1, 1]$ và $\varphi(t) = \sqrt{1 - t^2}$. Gọi $\sqrt{z^2 - 1}$ là nhánh ở ngoài $[-1, 1]$ có dáng điệu như $z$ ở vô cực. Khi đó
$$ \Phi(z) = \frac i2 \big( z - \sqrt{z^2 - 1} \big) , \qquad (S\varphi)(x) = ix . $$ {#eq:plem-root}
Để chứng minh, gọi vế phải là $F(z)$. Từ bên trái, tức là từ phía trên, căn có giới hạn $i\sqrt{1 - x^2}$ tại $x \in (-1, 1)$, và từ phía dưới, căn có giới hạn $-i\sqrt{1 - x^2}$. Vậy $F^+ - F^- = \frac i2 \cdot (-2i) \sqrt{1 - x^2} = \varphi(x)$. Theo phần 1 của @prop:plem-ends, $F - \Phi$ có một mở rộng liên tục lên mặt phẳng bỏ đi $\pm 1$, và theo @lem:plem-glue, mở rộng này chỉnh hình ở đó. Hàm này bị chặn ở gần $\pm 1$, vì $F$ bị chặn ở đó và $\varphi(\pm 1) = 0$ trong phần 2. Vậy các điểm kỳ dị là bỏ được. Ở vô cực, $F(z) = \frac i2 \cdot \frac{1}{z + \sqrt{z^2 - 1}} \to 0$. Theo @thm:cif-liouville, $F - \Phi = 0$. Tổng $F^+ + F^-$ là $ix$.

Công thức cho $S\varphi$ nói rằng $\operatorname{PV} \int_{-1}^1 \frac{\sqrt{1 - t^2}}{t - x} \, dt = -\pi x$. Một chương trình tính tích phân cho $\Phi(0.5 \pm 0.1i) = \pm 0.38683 + 0.22138 i$, $\Phi(2) = 0.13397 i$ và $\Phi(-2) = -0.13397 i$, đúng như @eq:plem-root.
:::

::: example ex:plem-inverse-root (Mật độ có nghịch đảo của căn)
Cho $\varphi(t) = \frac{1}{\sqrt{1 - t^2}}$ trên $(-1, 1)$. Với cùng căn ấy, ta có
$$ \Phi(z) = \frac{i}{2 \sqrt{z^2 - 1}} , \qquad S\varphi = 0 . $$ {#eq:plem-inverse-root}
Chứng minh cũng như trên: bước nhảy của vế phải là $\frac i2 \cdot \frac{2}{i \sqrt{1 - x^2}} = \varphi(x)$. Ở gần mỗi đầu mút, hiệu của hai vế tăng không nhanh hơn $|z \mp 1|^{-1/2}$, theo phần 3 của @prop:plem-ends áp dụng cho $\varphi\eta$ với một hàm $\eta$ như trong chứng minh của mệnh đề đó. Vậy các điểm kỳ dị là bỏ được. Trên một đường cong kín, từ $S\varphi = 0$ suy ra $\varphi = S^2 \varphi = 0$. Trên một cung, phương trình $S\varphi = 0$ có nghiệm $\varphi$, nếu ta cho phép nghiệm không bị chặn tại các đầu mút.
:::

::: check chk:plem-arcs
1. Cho $\Gamma = [0, 1]$ và $\varphi(t) = t$. Hàm $\Phi$ có dáng điệu thế nào ở gần 0 và ở gần 1?
2. Với những $\gamma \in (0, 1)$ nào thì $\Phi^+$ và $\Phi^-$ có cùng môđun ở gần đầu mút $a$, nếu chỉ xét số hạng chính?
3. Cho $\varphi \in C^\alpha(\Gamma)$ thỏa mãn $S\varphi = \varphi$ tại mọi điểm trong của cung. Chỉ ra rằng $\varphi = 0$.
:::
