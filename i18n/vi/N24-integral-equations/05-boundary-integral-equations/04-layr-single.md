---
title: "Lớp đơn"
source: content/N24-integral-equations/05-boundary-integral-equations/04-layr-single.md
source_hash: "b252a3b6"
translator: agent
reviewed_by: ""
---

Hàm thứ hai trong biểu diễn Green có nhân $\Phi(x - y)$, không có đạo hàm. Với $\psi \in C(\Gamma)$, **thế vị lớp đơn** (single layer potential) là
$$ S_0\psi(x) = \int_\Gamma \Phi(x - y) \, \psi(y) \, ds(y) = \frac{1}{2\pi} \int_\Gamma \log \frac{1}{|x - y|} \, \psi(y) \, ds(y) , \qquad x \in \mathbb{R}^2 . $$ {#eq:layr-single}
Đó là thế vị của các điện tích trên $\Gamma$ có mật độ $\psi$ trên mỗi đơn vị độ dài, và $\int_\Gamma \psi \, ds$ là tổng điện tích. Với $x \in \Gamma$, tích phân hội tụ tuyệt đối, vì lôgarit là hàm khả tích. Ta viết $S_0\psi$ cho hàm trong mặt phẳng và cũng cho hạn chế của hàm này trên $\Gamma$.

Bản thân thế vị này liên tục khi đi qua $\Gamma$. Đạo hàm theo pháp tuyến của nó thì có bước nhảy. Trung bình của hai giới hạn của đạo hàm theo pháp tuyến chứa toán tử
$$ (K'\psi)(x) = \int_\Gamma \frac{\partial \Phi(x - y)}{\partial n(x)} \, \psi(y) \, ds(y) = \int_\Gamma \frac{(y - x) \cdot n(x)}{2\pi |x - y|^2} \, \psi(y) \, ds(y) , \qquad x \in \Gamma . $$ {#eq:layr-adjoint}
Nhân của toán tử này là $k(y, x)$, nên $K'$ là toán tử $K^{\mathsf T}$ của @def:fdet-weak. Toán tử này compact trên $C(\Gamma)$ và trên $L^2(\Gamma)$, và theo @eq:fdet-transpose,
$$ \int_\Gamma (K\varphi) \, \psi \, ds = \int_\Gamma \varphi \, (K'\psi) \, ds \qquad \text{với } \varphi, \psi \in C(\Gamma) . $$ {#eq:layr-pairing}
Trong công thức này không có liên hợp phức. Với $\varphi = 1$ và $K1 = -\frac12$, ta được một công thức mà ta thường dùng:
$$ \int_\Gamma K'\psi \, ds = - \frac12 \int_\Gamma \psi \, ds . $$ {#eq:layr-adjoint-charge}

::: theorem thm:layr-single-jump (Thế vị lớp đơn và đạo hàm theo pháp tuyến của nó) {lean="none: thư viện không có thế vị của các lớp và không có các hệ thức bước nhảy"}
Cho $\psi \in C(\Gamma)$.

1. Hàm $S_0\psi$ liên tục trong mặt phẳng và điều hòa trong $\Omega$ và trong $\Omega'$. Toán tử $S_0$ trên $C(\Gamma)$ là compact.
2. Khi $|x| \to \infty$,
$$ S_0\psi(x) = - \frac{1}{2\pi} \Big( \int_\Gamma \psi \, ds \Big) \log |x| + O \Big( \frac{1}{|x|} \Big) , \qquad \nabla S_0\psi(x) = - \frac{1}{2\pi} \Big( \int_\Gamma \psi \, ds \Big) \frac{x}{|x|^2} + O \Big( \frac{1}{|x|^2} \Big) . $$ {#eq:layr-single-infinity}
3. Hàm $S_0\psi$ có đạo hàm theo pháp tuyến từ phía trong và từ phía ngoài theo nghĩa của @def:layr-normal-derivative, và
$$ \partial_n^{\mathrm{in}} S_0\psi = K'\psi + \tfrac12 \psi , \qquad \partial_n^{\mathrm{ex}} S_0\psi = K'\psi - \tfrac12 \psi . $$ {#eq:layr-single-jump}
:::

::: proof
*Phần 1.* Với $\delta > 0$, đặt $\Phi_\delta(x) = \frac{1}{2\pi} \log \frac{1}{\max(|x|, \delta)}$. Hàm này liên tục trong mặt phẳng, và $\int_\Gamma \Phi_\delta(x - y) \, \psi(y) \, ds(y)$ cũng là một hàm liên tục của $x$. Ta chỉ ra rằng tích phân này hội tụ đều đến $S_0\psi$ khi $\delta \to 0$. Gọi $x_0$ là một điểm của $\Gamma$ có khoảng cách nhỏ nhất đến $x$, và gọi $t_0$ và $\tau$ là các tham số của $x_0$ và $y$ với $|\tau - t_0| \le \pi$. Theo @eq:layr-near và phần 1 của @lem:layr-tube, $|x - y| \ge \frac12 |x_0 - y| \ge \frac{|\tau - t_0|}{2C}$. Hiệu của $\Phi$ và $\Phi_\delta$ tại $x - y$ khác 0 chỉ khi $|x - y| < \delta$, và khi đó $|\tau - t_0| < 2C\delta$. Vậy
$$ \int_\Gamma |\Phi - \Phi_\delta|(x - y) \, ds(y) \le \frac{C}{2\pi} \int_{-2C\delta}^{2C\delta} \log \frac{2C\delta}{|\tau|} \, d\tau = \frac{2C^2 \delta}{\pi} , $$
và cận này tiến tới 0. Điều này chứng minh rằng tích phân hội tụ và $S_0\psi$ liên tục. Bên ngoài $\Gamma$, hàm $S_0\psi$ điều hòa với cùng lý do như $D\varphi$. Nhân $\Phi(x - y)$ trên $\Gamma$ có kỳ dị yếu, vì lôgarit nhỏ hơn mọi lũy thừa âm. Vậy $S_0$ compact trên $C(\Gamma)$, theo @thm:fdet-weak-compact.

*Phần 2.* Cho $|y| \le \rho$ với mọi $y \in \Gamma$, và cho $|x| \ge 2\rho$. Khi đó $|x - \sigma y| \ge \frac12 |x|$ với $0 \le \sigma \le 1$. Vậy $\Phi(x - y) - \Phi(x) = - \int_0^1 y \cdot \nabla \Phi(x - \sigma y) \, d\sigma$ có môđun không vượt quá $\frac{\rho}{\pi |x|}$. Các đạo hàm cấp hai của $\Phi$ tại $z$ không vượt quá $\frac{1}{2\pi |z|^2}$ theo mỗi cặp hướng, nên $|\nabla \Phi(x - y) - \nabla \Phi(x)| \le \frac{2\rho}{\pi |x|^2}$. Ta nhân với $\psi(y)$ rồi lấy tích phân.

*Phần 3.* Ý tưởng là so sánh đạo hàm theo pháp tuyến với thế vị lớp kép có cùng mật độ, vì ta đã biết các giới hạn của thế vị ấy. Cho $x_0 \in \Gamma$ và $x = x_0 + s \, n(x_0)$ với $0 < |s| < \varepsilon_0$. Theo phần 4 của @lem:layr-tube, $x_0$ là điểm gần nhất của $\Gamma$. Nhân của $D\psi$ là $- \nabla \Phi(x - y) \cdot n(y)$, theo @eq:layr-dipole. Vậy
$$ n(x_0) \cdot \nabla S_0\psi(x) + D\psi(x) = \int_\Gamma \nabla \Phi(x - y) \cdot \big( n(x_0) - n(y) \big) \, \psi(y) \, ds(y) . $$ {#eq:layr-single-compare}
Nhân ở vế phải bị chặn. Thật vậy, $|\nabla \Phi(x - y)| = \frac{1}{2\pi |x - y|} \le \frac{1}{\pi |x_0 - y|}$ theo @eq:layr-near, và $|n(x_0) - n(y)| \le C |x_0 - y|$. Với $x = x_0$, vế phải là $(K'\psi)(x_0) + (K\psi)(x_0)$. Ta chỉ ra rằng vế phải tiến tới giá trị này khi $s \to 0$, đều theo $x_0$. Các điểm $y$ có $|y - x_0| < \eta$ đóng góp nhiều nhất $\frac C\pi \max |\psi|$ nhân với độ dài của phần này của $\Gamma$, cả đối với $x$ lẫn đối với $x_0$. Đóng góp này nhỏ khi $\eta$ nhỏ. Với $|y - x_0| \ge \eta$, ta có $|x - y| \ge \frac\eta2$, và nhân tại $x$ tiến tới nhân tại $x_0$ một cách đều, như ở bước 2 của chứng minh trước.

Theo @thm:layr-double-jump, $D\psi(x)$ tiến tới $(K\psi \mp \frac12 \psi)(x_0)$, đều theo $x_0$, với dấu $-$ khi $s < 0$ và dấu $+$ khi $s > 0$. Vậy $n(x_0) \cdot \nabla S_0\psi(x)$ tiến đều tới $K'\psi + K\psi - (K\psi \mp \frac12 \psi) = K'\psi \pm \frac12 \psi$, với dấu $+$ từ phía trong và dấu $-$ từ phía ngoài.
:::

Bốn giới hạn này gộp lại là **các hệ thức bước nhảy** (jump relations).

| | từ phía trong | từ phía ngoài | ngoài trừ trong |
| --- | --- | --- | --- |
| $D\varphi$ | $K\varphi - \frac12 \varphi$ | $K\varphi + \frac12 \varphi$ | $\varphi$ |
| $S_0\psi$ | $S_0\psi$ | $S_0\psi$ | $0$ |
| $\partial_n S_0\psi$ | $K'\psi + \frac12 \psi$ | $K'\psi - \frac12 \psi$ | $-\psi$ |

Ô cuối cùng của bảng là một định luật vật lý: thông lượng qua một lớp điện tích thay đổi một lượng bằng điện tích ấy. @fig:layr-single cho thấy hai hàng cuối của bảng với một mật độ cụ thể.

::: figure fig:layr-single {fig=n24-layr-single width=0.98}
Thế vị lớp đơn trên elip có các bán trục 2 và 1 với mật độ $\psi(x) = 1 + \frac14 x_1$, trên đường thẳng $x_2 = 0$. Bên trái: $S_0\psi$ liên tục và đồ thị của nó có hai điểm gãy. Bên phải: đạo hàm của $S_0\psi$ theo hướng $x_1$. Đạo hàm này giảm đột ngột một lượng $\psi = \frac12$ tại $x_1 = -2$ và một lượng $\psi = \frac32$ tại $x_1 = 2$.
:::

## Đồng nhất thức Green từ một phía

Nếu $\psi$ chỉ liên tục thì gradient của $S_0\psi$ không nhất thiết có mở rộng liên tục đến $\Gamma$. Đạo hàm theo pháp tuyến theo nghĩa của @def:layr-normal-derivative là đủ cho các đồng nhất thức tiếp theo, vì trước hết ta có thể chứng minh chúng trên các đường song song.

::: lemma lem:layr-parallel (Đồng nhất thức Green trên các đường song song) {lean="none: thư viện không có công thức Green cho một miền có biên là một đường cong kín"}
1. Cho $v$ điều hòa trong $\Omega$ và có đạo hàm theo pháp tuyến $\partial_n^{\mathrm{in}} v$. Khi đó
$$ \int_\Omega |\nabla v|^2 \, dx = \int_\Gamma \bar v \; \partial_n^{\mathrm{in}} v \, ds , \qquad \int_\Gamma \partial_n^{\mathrm{in}} v \, ds = 0 . $$ {#eq:layr-energy-inside}
2. Cho $v$ điều hòa trong $\Omega'$ và có đạo hàm theo pháp tuyến $\partial_n^{\mathrm{ex}} v$, và giả sử $|v(x)| \le \frac{A}{|x|}$ và $|\nabla v(x)| \le \frac{A}{|x|^2}$ khi $|x|$ lớn. Khi đó
$$ \int_{\Omega'} |\nabla v|^2 \, dx = - \int_\Gamma \bar v \; \partial_n^{\mathrm{ex}} v \, ds , \qquad \int_\Gamma \partial_n^{\mathrm{ex}} v \, ds = 0 . $$ {#eq:layr-energy-outside}
:::

::: proof
*Phần 1.* Công thức thứ hai đã có trong @thm:layr-representation. Để chứng minh công thức thứ nhất, ta dùng trường $G = \bar v \, \nabla v$. Độ phân kỳ của trường này là $\nabla \bar v \cdot \nabla v + \bar v \, \Delta v = |\nabla v|^2$. Theo @eq:layr-flux với $s < 0$,
$$ \int_{\Omega_s} |\nabla v|^2 \, dx = \int_\Gamma \bar v(y + s \, n(y)) \; n(y) \cdot \nabla v(y + s \, n(y)) \, (1 + s\kappa(y)) \, ds(y) . $$
Cho $s$ tăng tới 0. Vế phải hội tụ đến tích phân trong bổ đề, vì mọi thừa số đều hội tụ đều. Các tập $\Omega_s$ lớn dần, và hợp của chúng là $\Omega$. Theo @thm:mct-monotone, vế trái tiến tới $\int_\Omega |\nabla v|^2 \, dx$, và do đó tích phân này hữu hạn.

*Phần 2.* Cho $s > 0$, và lấy $R$ đủ lớn để $\Gamma$ và $\Gamma_s$ nằm bên trong đường tròn $|x| = R$. Giữa $\Gamma_s$ và đường tròn, ta dùng @prop:green-flux-form. Pháp tuyến $n$ trên $\Gamma_s$ hướng vào miền này, nên
$$ \int_{|x| < R , \, x \notin \Omega_s} |\nabla v|^2 \, dx = \int_{|x| = R} \bar v \, \nabla v \cdot \frac xR \, ds - \int_\Gamma \bar v(y + s \, n(y)) \; n(y) \cdot \nabla v(y + s \, n(y)) \, (1 + s\kappa(y)) \, ds(y) . $$
Tích phân trên đường tròn có môđun không vượt quá $2\pi R \cdot \frac{A}{R} \cdot \frac{A}{R^2}$, và tiến tới 0 khi $R \to \infty$. Sau đó ta cho $s$ giảm tới 0. Với công thức thứ hai, ta lấy trường $\nabla v$. Thông lượng của trường này qua đường tròn không vượt quá $2\pi R \cdot \frac{A}{R^2}$.
:::

Hệ quả thứ nhất nói về các hàm không có dòng chảy qua $\Gamma$. Nếu $\partial_n^{\mathrm{in}} v = 0$, thì $\nabla v = 0$ trong $\Omega$. Vì $\Omega$ liên thông, $v$ là hằng số trong $\Omega$. Nếu $\partial_n^{\mathrm{ex}} v = 0$ trong phần 2, thì $v$ là hằng số trong tập liên thông $\Omega'$. Hằng số ấy bằng 0, vì $v$ tiến tới 0 ở vô cực.

Bây giờ đặt $v = S_0\psi$. Theo @eq:layr-single-infinity, hàm này thỏa mãn giả thiết của phần 2 nếu tổng điện tích $\int_\Gamma \psi \, ds$ bằng 0. Với @eq:layr-single-jump, hai đồng nhất thức trở thành
$$ \int_\Omega |\nabla v|^2 \, dx = \int_\Gamma \bar v \, \big( K'\psi + \tfrac12 \psi \big) \, ds , \qquad \int_{\Omega'} |\nabla v|^2 \, dx = \int_\Gamma \bar v \, \big( \tfrac12 \psi - K'\psi \big) \, ds \quad \text{nếu } \int_\Gamma \psi \, ds = 0 . $$ {#eq:layr-energy-single}

::: example ex:layr-single-circle (Điện tích trên đường tròn đơn vị)
Cho $\Gamma$ là đường tròn đơn vị và $\psi(\theta) = \cos \theta$. Theo @ex:layr-disc-kernel, nhân của $K'$ là hằng số $-\frac{1}{4\pi}$, và tổng điện tích bằng 0. Vậy $K'\psi = 0$, và hai đạo hàm theo pháp tuyến là $\frac12 \cos\theta$ và $-\frac12 \cos\theta$.

Trong tọa độ cực, hàm điều hòa $\frac12 r \cos \theta$ có cùng đạo hàm theo pháp tuyến từ phía trong. Vậy $S_0\psi - \frac12 r \cos\theta$ là hằng số với $r < 1$. Tại $r = 0$, hiệu này bằng $-\frac{1}{2\pi} \int \log 1 \cdot \psi \, ds = 0$. Ở miền ngoài, $\frac{\cos\theta}{2r}$ có đúng đạo hàm theo pháp tuyến cần tìm và tiến tới 0. Vậy
$$ S_0\psi = \tfrac12 \, r \cos \theta \quad (r \le 1) , \qquad S_0\psi = \frac{\cos \theta}{2r} \quad (r \ge 1) . $$
Trên đường tròn, $S_0 \cos\theta = \frac12 \cos\theta$. Theo @eq:layr-energy-single, năng lượng bằng $\int_0^{2\pi} \frac12 \cos^2\theta \, d\theta = \frac\pi2$, một nửa ở miền trong và một nửa ở miền ngoài.
:::

::: check chk:layr-single
1. Cho $\Gamma$ là đường tròn đơn vị và $\psi = 1$. Khi đó $S_0\psi = 0$ ở miền trong và $S_0\psi = - \log|x|$ ở miền ngoài. Hãy kiểm tra hai công thức cho đạo hàm theo pháp tuyến.
2. Hàm $v(x) = \log|x|$ điều hòa ở bên ngoài đường tròn đơn vị, và bằng 0 trên đường tròn. Tính hai vế của công thức thứ nhất trong @eq:layr-energy-outside. Vì sao ở đây không có mâu thuẫn?
3. Hai mật độ khác nhau $\psi$ và $\chi$ có các thế vị $S_0\psi$ và $S_0\chi$ bằng nhau trong $\Omega$ và trong $\Omega'$. Có thể xảy ra như vậy không?
:::
