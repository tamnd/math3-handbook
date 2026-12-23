---
title: "Định lý virial"
source: content/N12-spectral-theory/10-schrodinger-operators/07-schr-virial.md
source_hash: "1b54b304"
translator: agent
reviewed_by: ""
---

Cho $U(\theta)$ là nhóm co giãn của @prop:ston-dilation trên $L^2(\mathbb{R}^3)$, $(U(\theta) f)(x) = e^{3\theta/2} f(e^\theta x)$, và cho $\psi_\theta = U(\theta) \psi$. Với một hàm Borel $G$, $U(\theta) M_G U(\theta)^{-1} = M_{G(e^\theta \cdot)}$, theo tính toán ở phần 3 của @prop:ston-dilation. Nén một vectơ riêng đã chuẩn hóa $\psi$ của hiđrô theo hệ số $s = e^\theta$ làm năng lượng của nó đổi thành $E(s) = \langle \psi_\theta, H \psi_\theta \rangle = s^2 T + s \langle \psi, V \psi \rangle$, trong đó $T = \lVert \nabla \psi \rVert^2$ là động năng. Vì $\psi$ là một vectơ riêng nên $E$ dừng tại $s = 1$ (@fig:schr-virial).

::: figure fig:schr-virial {fig=n12-schr-virial width=0.95}
Năng lượng $E(s)$ của một vectơ riêng được co giãn theo hệ số $s$. (a) Trạng thái cơ bản của hiđrô: $E(s) = \frac{s^2}{4} - \frac{s}{2}$, với phần động năng $\frac{s^2}{4}$ và phần thế năng $-\frac s2$ vẽ bằng nét đứt, và giá trị nhỏ nhất $-\frac14$ tại $s = 1$. (b) Trạng thái cơ bản của dao động tử $-\frac{d^2}{dx^2} + x^2$: $E(s) = \frac{s^2}{2} + \frac{1}{2s^2}$, với giá trị nhỏ nhất $1$ tại $s = 1$.
:::

::: theorem thm:schr-virial (Định lý virial)
Cho $V \in C^1(\mathbb{R}^3 \setminus \{0\})$ là hàm thực, và giả sử $V$ và $G = x \cdot \nabla V$ đều thuộc $L^2(\mathbb{R}^3) + L^\infty(\mathbb{R}^3)$. Nếu $\psi \in H^2(\mathbb{R}^3)$ và $(-\Delta + V) \psi = \lambda \psi$ thì
$$ 2 \langle \psi, -\Delta \psi \rangle = \langle \psi, (x \cdot \nabla V) \psi \rangle . $$ {#eq:schr-virial}
:::

::: proof
Cho $H = -\Delta + V$ trên $H^2(\mathbb{R}^3)$, tự liên hợp theo @thm:krel-kato. Theo phần 3 của @prop:ston-dilation, $H_\theta = U(\theta) H U(\theta)^{-1} = e^{-2\theta} (-\Delta) + M_{V(e^\theta \cdot)}$ trên $U(\theta) H^2 = H^2$. Toán tử này tự liên hợp, và $H_\theta \psi_\theta = \lambda \psi_\theta$. Vậy
$$ \langle \psi_\theta, (H_\theta - H) \psi \rangle = \langle H_\theta \psi_\theta, \psi \rangle - \langle \psi_\theta, H \psi \rangle = \lambda \langle \psi_\theta, \psi \rangle - \lambda \langle \psi_\theta, \psi \rangle = 0 . $$
Ở đây $(H_\theta - H) \psi = (e^{-2\theta} - 1)(-\Delta \psi) + \big( V(e^\theta \cdot) - V \big) \psi$, và với $x \ne 0$
$$ V(e^\theta x) - V(x) = \int_0^\theta \frac{d}{ds} V(e^s x) \, ds = \int_0^\theta G(e^s x) \, ds . $$
Chia cho $\theta$ và cho $\theta \to 0$. Số hạng thứ nhất cho $-2 \langle \psi, -\Delta \psi \rangle$, vì $\psi_\theta \to \psi$. Với số hạng thứ hai, $\psi$ bị chặn (@lem:krel-sobolev-infinity) và các chuẩn của $G(e^s \cdot)$ trong $L^2 + L^\infty$ bị chặn với $|s| \le 1$, nên định lý Fubini (@thm:fub-fubini) cho
$$ \frac1\theta \big\langle \psi_\theta, \big( V(e^\theta \cdot) - V \big) \psi \big\rangle = \frac1\theta \int_0^\theta \langle \psi_\theta, G(e^s \cdot) \psi \rangle \, ds = \frac1\theta \int_0^\theta \langle \psi_{\theta - s}, G \psi_{-s} \rangle \, ds , $$
trong đó ta dùng $M_{G(e^s \cdot)} = U(s) M_G U(-s)$. Theo phần 3 của @prop:ston-dilation, $\Delta U(t) f = e^{2t} U(t) \Delta f$, nên $U(t) f \to f$ trong $H^2(\mathbb{R}^3)$ khi $t \to 0$. Theo @eq:krel-kato-bound áp dụng cho $G$, $G \psi_{-s} \to G \psi$ trong $L^2$, và giá trị trung bình dần tới $\langle \psi, G \psi \rangle$. Vậy $-2 \langle \psi, -\Delta \psi \rangle + \langle \psi, G \psi \rangle = 0$.
:::

::: corollary cor:schr-no-positive (Không có trị riêng không âm)
Cho $V \in C^1(\mathbb{R}^3 \setminus \{0\})$ là hàm thực và thuần nhất bậc $-\beta$, tức là $V(tx) = t^{-\beta} V(x)$ với $t > 0$, trong đó $0 < \beta < \frac32$. Khi đó mọi trị riêng của $-\Delta + V$ đều âm. Với một vectơ riêng $\psi$ có động năng $T = \langle \psi, -\Delta \psi \rangle$,
$$ \lambda \lVert \psi \rVert^2 = \Big( 1 - \frac2\beta \Big) T , \qquad \langle \psi, V \psi \rangle = -\frac2\beta \, T . $$ {#eq:schr-virial-homogeneous}
:::

::: proof
Với $M = \max_{S^2} |V|$, $|V(x)| \le M |x|^{-\beta}$. Hàm này bình phương khả tích trên $|x| < 1$ vì $2\beta < 3$, và bị chặn trên $|x| \ge 1$. Lấy đạo hàm $V(tx) = t^{-\beta} V(x)$ tại $t = 1$ thì được $x \cdot \nabla V = -\beta V$, nên @thm:schr-virial áp dụng được và cho $2T = -\beta \langle \psi, V \psi \rangle$. Khi đó $\lambda \lVert \psi \rVert^2 = T + \langle \psi, V \psi \rangle = (1 - 2/\beta) T$. Cuối cùng, $T = \int 4\pi^2 |\xi|^2 |\hat\psi(\xi)|^2 \, d\xi > 0$ với $\psi \ne 0$, và $1 - 2/\beta < 0$.
:::

Với $\frac32 \le \beta < 2$, thế không thuộc $L^2 + L^\infty$, và hệ quả này cần các phương pháp dạng của Chương 7: bất đẳng thức Hardy (@thm:krel-hardy) và định lý KLMN (@thm:krel-klmn) xác định $-\Delta + V$ như một tổng dạng.

Với hiđrô, $\beta = 1$: một vectơ riêng đã chuẩn hóa có trị riêng $E$ thì có $T = -E$ và $\langle \psi, V \psi \rangle = 2E$. Với $\psi_{n\ell m}$, điều này cho giá trị trung bình $\langle 1/r \rangle = 1/(2n^2)$ mà không cần tích phân nào. Hai đồng nhất thức này hợp thành **định lý virial lượng tử**, tương tự với định lý virial cho các trung bình theo thời gian của một quỹ đạo cổ điển.

Khi không có phép đổi tỉ lệ, ta có *định lý Kato về các trị riêng dương* [@reedsimon1978, Section XIII.13]: nếu hàm thực $V \in L^2 + L^\infty$ trên $\mathbb{R}^3$ liên tục ở ngoài một hình cầu và $|x| V(x) \to 0$ khi $|x| \to \infty$ thì $-\Delta + V$ không có trị riêng nào trong $(0, \infty)$. Không thể làm yếu điều kiện này thành $|V(x)| \le C/|x|$: von Neumann và Wigner đã tìm ra một thế dao động có độ lớn như vậy với một trị riêng dương.

::: check chk:schr-virial
1. Kiểm tra @eq:schr-virial cho $\psi = x_3 e^{-|x|/4}$, vectơ riêng của @ex:schr-hydrogen-states, bằng cách tính $\langle 1/r \rangle$ trong trạng thái đó.
2. Vì sao @cor:schr-no-positive không áp dụng được cho dao động tử $-\Delta + |x|^2$?
:::
