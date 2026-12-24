---
title: "Các cộng hưởng"
source: content/N12-spectral-theory/12-scattering/07-scat-resonances.md
source_hash: "3c93599d"
translator: agent
reviewed_by: ""
---

Vì $f_+ = a \overline{f_-} + b f_-$ và $W(f_-, \overline{f_-}) = 2ik$, hệ số truyền qua là
$$ t(k) = \frac{2ik}{W(f_-(\cdot, k), f_+(\cdot, k))} . $$ {#eq:scat-t-wronskian}
Với $\operatorname{Im} k > 0$, phương trình Volterra vẫn xác định $f_\pm$, lúc này tắt dần tại $\pm\infty$, và vế phải thác triển $t$ sang đó. Một không điểm của định thức Wronski tại một $k$ như vậy làm cho $f_+$ là một bội của $f_-$, tức là một nghiệm tắt dần ở cả hai đầu, nên $k^2$ là một trị riêng của $H$. Vì $H$ tự liên hợp nên $k^2$ thực, do đó $k = i\kappa$ với $\kappa > 0$ và $k^2 = -\kappa^2 < 0$. Các cực điểm của $t$ trong nửa mặt phẳng trên là các trạng thái liên kết, giống như với tương tác điểm.

Nếu $V$ có giá compact thì phương trình Volterra chỉ chạy trên một khoảng bị chặn, $f_\pm$ là các hàm nguyên của $k$, và $t$ phân hình trong $\mathbb{C}$. Các cực điểm của nó trong nửa mặt phẳng dưới không có vectơ riêng: ở đó $f_+$ tăng tại $+\infty$. Chúng vẫn định hình sự tán xạ trên đường thẳng thực.

::: definition def:scat-resonance (Cộng hưởng tán xạ)
Cho $V$ có giá compact. Một **cộng hưởng tán xạ** của $H$ là một cực điểm $k$ của thác triển của $t$ với $\operatorname{Im} k < 0$.
:::

::: example ex:scat-two-barriers (Hai rào thế điểm)
Đặt các rào thế $\alpha \delta$ tại $0$ và tại $d$, với $\alpha > 0$, và cho $\beta = \alpha / (2ik)$. Xét các hệ số sóng phẳng $(A, B)$ của $u = A e^{ikx} + B e^{-ikx}$ ở ngay bên trái một rào thế tại $x_0$. Ở ngay bên phải rào đó, chúng trở thành
$$ M_{x_0} \begin{pmatrix} A \\ B \end{pmatrix} , \qquad M_{x_0} = \begin{pmatrix} 1 + \beta & \beta e^{-2ikx_0} \\ -\beta e^{2ikx_0} & 1 - \beta \end{pmatrix} , $$
theo điều kiện bước nhảy, như trong chứng minh của @prop:scat-delta. Ở đây $\det M_{x_0} = 1$. Một sóng từ bên trái có các hệ số $(1, r)$ ở xa về bên trái và $(t, 0)$ ở xa về bên phải, nên $t = 1 / M_{22}$ với $M = M_d M_0$, và
$$ t(k) = \frac{1}{(1 - \beta)^2 - \beta^2 e^{2ikd}} = \frac{(2ik)^2}{(2ik - \alpha)^2 - \alpha^2 e^{2ikd}} . $$ {#eq:scat-two-barriers}
Các cực điểm là nghiệm của $(2ik - \alpha)^2 = \alpha^2 e^{2ikd}$. Với $k \ne 0$ thực, vế trái có môđun $4k^2 + \alpha^2 > \alpha^2$. Với $\operatorname{Im} k > 0$, nó còn lớn hơn nữa trong khi vế phải nhỏ hơn, nên mọi cực điểm nằm trong nửa mặt phẳng dưới. Khi $\alpha \to \infty$, phương trình dần tới $e^{2ikd} = 1$, và các cực điểm tiến gần tới $k = n\pi/d$. Khai triển đến bậc hai theo $1/\alpha$ cho
$$ k_n = \frac{n\pi}{d + 2/\alpha} - i \, \frac{2 n^2 \pi^2}{\alpha^2 d^3} + O(\alpha^{-3}) . $$
Với $d = 1$ và $\alpha = 20$, phương pháp Newton cho $k_1 = 2.8619 - 0.0360i$, $k_2 = 5.7552 - 0.1330i$ và $k_3 = 8.6956 - 0.2664i$ (@fig:scat-poles, @exr:scat-resonance-strength).
:::

::: figure fig:scat-poles {fig=n12-scat-poles width=0.95}
Ba cực điểm đầu tiên của @eq:scat-two-barriers với $d = 1$ trong nửa mặt phẳng dưới, khi $\alpha$ tăng từ $3$ đến $60$. Các chấm đánh dấu $\alpha = 5, 10, 20, 40$. Khi $\alpha$ tăng, các cực điểm đi lên phía trục thực ở gần $n\pi$.
:::

Gần một cực điểm $k_n$ nằm sát trục thực, $|t|^2$ có một đỉnh nhọn (@fig:scat-resonance). Viết $k_n^2 = E_r - \frac{i}{2} \Gamma$. Vì $t$ có một cực điểm đơn tại đó và $E - k_n^2 \approx 2k_n (k - k_n)$, nên ở gần $E_r$
$$ |t(k)|^2 \approx \frac{P \, (\Gamma/2)^2}{(E - E_r)^2 + (\Gamma/2)^2} , $$ {#eq:scat-breit-wigner}
đó là đường cong Breit-Wigner, với độ cao $P \le 1$ và độ rộng $\Gamma$ ở nửa độ cao. Với hai rào thế bằng nhau, $P$ gần $1$. Một bó sóng có năng lượng gần $E_r$ được đặt giữa hai rào sẽ rò ra ngoài một cách chậm chạp: xác suất để nó ở bên trong giảm như $e^{-\Gamma t}$, vì $|e^{-itk_n^2}|^2 = e^{-\Gamma t}$. Các cộng hưởng mô tả chính những trạng thái sống lâu này ở giữa hai rào. Với $\alpha = 20$, cộng hưởng thứ nhất có $E_r = 8.189$ và $\Gamma = 0.412$, nên nó sống khoảng $1/\Gamma = 2.4$ đơn vị thời gian, trong khi một sóng tự do ở năng lượng đó đi qua khoảng giữa hai rào trong thời gian $d/(2k) = 0.17$.

::: figure fig:scat-resonance {fig=n12-scat-resonance width=0.95}
Đại lượng $|t(k)|^2$ của hai rào thế $20 \, \delta$ tại $0$ và $1$, theo $k$. Các đỉnh nằm gần $\operatorname{Re} k_n$ của @fig:scat-poles và rộng ra khi $n$ tăng, giống như $|\operatorname{Im} k_n|$.
:::

Với các thế giảm nhanh nhưng không có giá compact, và trong số chiều cao hơn, các cộng hưởng là các cực điểm của giải thức $R_H(z)$ đã được thác triển. Ở đây giải thức được xem như một toán tử giữa các không gian có trọng. Số cộng hưởng trong các hình tròn lớn, sự phân bố của chúng và ảnh hưởng của chúng lên sự tắt dần của sóng là chủ đề của cuốn sách của Dyatlov và Zworski [@dyatlovzworski2019].

::: check chk:scat-resonances
1. Tìm năng lượng và độ rộng của đỉnh thứ hai trong @fig:scat-resonance từ $k_2$.
2. Vì sao một cực điểm của $t$ trong nửa mặt phẳng dưới không thể là một trị riêng?
:::
