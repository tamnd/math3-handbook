---
title: "Mặt và điểm gãy"
source: content/N24-integral-equations/05-boundary-integral-equations/09-layr-surfaces.md
source_hash: "6da16e1f"
translator: agent
reviewed_by: ""
---

Mặt phẳng thuận tiện cho hình vẽ và cho chương trình, nhưng phần lớn các bài toán của vật lý ở trong không gian. Ở đó, bốn phương trình vẫn như cũ, với một nghiệm cơ bản khác. Ta nêu những gì thay đổi và chứng minh chúng. Trong nửa sau, đường cong có các điểm gãy. Ở đó phương trình vẫn dùng được, nhưng $K$ không còn compact.

## Một mặt trong không gian

Cho $\Omega \subset \mathbb{R}^3$ là một tập mở, bị chặn và liên thông, gọi $\Gamma$ là biên của $\Omega$, và gọi $\Omega'$ là phần bù của $\Omega \cup \Gamma$. Ta giả sử rằng $\Omega'$ liên thông và $\Gamma$ là một [mặt kín lớp $C^2$]{.idx}. Điều này có nghĩa là mỗi điểm của $\Gamma$ có một lân cận $U$ và một hàm thực $h$ thuộc lớp $C^2$ trên $U$ với $\nabla h \ne 0$, sao cho trong $U$
$$ \Omega = \{ h < 0 \} , \qquad \Gamma = \{ h = 0 \} , \qquad \Omega' = \{ h > 0 \} . $$
Vectơ $n = \nabla h / |\nabla h|$ là pháp tuyến đơn vị của $\Gamma$ hướng ra khỏi $\Omega$. Theo @thm:implicit-function, ở gần mỗi điểm của mình, $\Gamma$ là đồ thị của một hàm lớp $C^2$ trên một mảnh của mặt phẳng tiếp xúc. Ta viết $d\sigma$ cho phần tử diện tích. Nghiệm cơ bản và nhân của lớp kép bây giờ là
$$ \Phi(x) = \frac{1}{4\pi |x|} , \qquad \nabla \Phi(x) = - \frac{x}{4\pi |x|^3} , \qquad k(x, y) = \frac{\partial \Phi(x - y)}{\partial n(y)} = \frac{(x - y) \cdot n(y)}{4\pi |x - y|^3} . $$ {#eq:layr-surface-kernel}
Một phép tính trực tiếp cho thấy $\Phi$ điều hòa với $x \ne 0$. Ta định nghĩa $D\varphi$, $S_0\psi$, $K$ và $K'$ bằng các công thức của @sec:layr-double và @sec:layr-single, với hàm $\Phi$ này và với $d\sigma$ thay cho $ds$. Các đạo hàm theo pháp tuyến từ một phía được định nghĩa như trong @def:layr-normal-derivative.

Trong mặt phẳng, ta đã dùng các đường song song và định lý Green cho mỗi đường. Trong không gian, cách ngắn hơn là dùng một thừa số trơn bằng 0 ở gần $\Gamma$. Khi đó ta chỉ cần phép đổi biến $x = y + s \, n(y)$.

::: lemma lem:layr-surface-tube (Lân cận của một mặt) {lean="none: thư viện không có mặt kín trong không gian cùng với diện tích và pháp tuyến"}
Có các số $C \ge 1$ và $\varepsilon_0 > 0$ với các tính chất sau.

1. Với $x, y \in \Gamma$, ta có $|(x - y) \cdot n(y)| \le C |x - y|^2$ và $|n(x) - n(y)| \le C |x - y|$. Các điểm của $\Gamma$ nằm trong một hình cầu bán kính $\rho$ có diện tích không vượt quá $C\rho^2$.
2. Cho $0 < |s| < \varepsilon_0$, $y \in \Gamma$ và $x = y + s \, n(y)$. Khi đó $y$ là điểm duy nhất của $\Gamma$ có khoảng cách nhỏ nhất đến $x$, và khoảng cách này là $|s|$. Ta có $x \in \Omega$ với $s < 0$ và $x \in \Omega'$ với $s > 0$. Mỗi điểm cách $\Gamma$ một khoảng nhỏ hơn $\varepsilon_0$ có dạng này, với đúng một cặp $(y, s)$.
3. Cho $G$ là một trường lớp $C^1$ trên $\Omega$ có độ phân kỳ không âm hoặc khả tích, và cho $n(y) \cdot G(y + s \, n(y)) \to g(y)$ đều trên $\Gamma$ khi $s \to 0$, $s < 0$. Khi đó $\int_\Omega \operatorname{div} G \, dx = \int_\Gamma g \, d\sigma$.
4. Cho $G$ là một trường lớp $C^1$ trên $\Omega'$ có độ phân kỳ không âm hoặc khả tích, với $|G(x)| \le A |x|^{-3}$ khi $|x|$ lớn, và cho $n(y) \cdot G(y + s \, n(y)) \to g(y)$ đều trên $\Gamma$ khi $s \to 0$, $s > 0$. Khi đó $\int_{\Omega'} \operatorname{div} G \, dx = - \int_\Gamma g \, d\sigma$.
:::

::: proof
*Phần 1.* Ở gần mỗi điểm của mình, sau một phép quay, $\Gamma$ là đồ thị của một hàm $q$ lớp $C^2$ có các đạo hàm bị chặn trên một hình tròn. Hữu hạn mảnh như vậy phủ $\Gamma$, và có $\eta > 0$ sao cho hai điểm của $\Gamma$ cách nhau một khoảng nhỏ hơn $\eta$ thì cùng nằm trong một mảnh. Trong một mảnh, $x = (x', q(x'))$ và $y = (y', q(y'))$, còn $n(y)$ là $\pm(-\nabla q(y'), 1)$ chia cho độ dài của vectơ này. Vậy $|(x - y) \cdot n(y)| \le |q(x') - q(y') - \nabla q(y') \cdot (x' - y')|$, và theo công thức Taylor, vế phải không vượt quá một bội của $|x' - y'|^2 \le |x - y|^2$. Hàm $n$ có các đạo hàm bị chặn theo $y'$. Từ đó ta được cận thứ hai. Nếu $|x - y| \ge \eta$, thì cả hai cận đúng với $C = \frac2\eta$. Các điểm $y$ của một mảnh nằm trong một hình cầu bán kính $\rho$ có $y'$ thuộc một hình tròn bán kính $\rho$, và phần tử diện tích là một bội bị chặn của $dy'$.

*Phần 2.* Cho $2|s|C < 1$. Với $y' \in \Gamma$, phần 1 cho
$$ |x - y'|^2 = |y - y'|^2 + 2s \, n(y) \cdot (y - y') + s^2 \ge s^2 + (1 - 2|s|C) \, |y - y'|^2 . $$
Vậy $y$ là điểm gần nhất duy nhất. Điểm này được xác định bởi $x$, và sau đó $s$ được xác định bởi $x - y = s \, n(y)$. Đạo hàm của $h(y + s \, n(y))$ theo $s$ tại $s = 0$ là $|\nabla h(y)| > 0$. Vậy $y + s \, n(y)$ thuộc $\Omega$ với $s < 0$ nhỏ. Đoạn thẳng gồm các điểm này với $-\varepsilon_0 < s < 0$ liên thông và không cắt $\Gamma$, nên cả đoạn thẳng nằm trong $\Omega$. Với $s > 0$, tương tự, đoạn thẳng nằm trong $\Omega'$. Ngược lại, cho $y$ là một điểm gần $x$ nhất, với khoảng cách nhỏ hơn $\varepsilon_0$. Các đạo hàm của $|x - \cdot|^2$ dọc theo $\Gamma$ bằng 0 tại $y$, nên $x - y$ là một bội của $n(y)$.

*Phép đổi biến.* Cho $y = p(w)$ là một trong các mảnh của $\Gamma$ với tham số $w \in \mathbb{R}^2$. Các đạo hàm của $p(w) + s \, n(p(w))$ theo $w_1$, $w_2$ và $s$ có định thức là một đa thức theo $s$ với các hệ số liên tục. Tại $s = 0$, định thức này là $\pm|\partial_1 p \times \partial_2 p|$, vì $n$ là một vectơ đơn vị trực giao với $\partial_1 p$ và $\partial_2 p$. Vậy sau khi ta lấy $\varepsilon_0$ nhỏ hơn, hàm ngược có các đạo hàm liên tục, theo @thm:inverse-function. Áp dụng @thm:cvar-change-of-variables trên hữu hạn mảnh rời nhau của $\Gamma$, ta được
$$ dx = J(y, s) \, ds \, d\sigma(y) \qquad \text{với } J(y, s) \to 1 \text{ đều theo } y \text{ khi } s \to 0 . $$
Hàm $s(x)$ thuộc lớp $C^1$, và $|s(x)|$ là khoảng cách đến $\Gamma$. Một khoảng cách thay đổi không quá $|x - x'|$, nên $|\nabla s| \le 1$. Đạo hàm của $s$ theo hướng của $n(y)$ bằng 1. Vậy $\nabla s(x) = n(y)$ tại $x = y + s \, n(y)$.

*Phần 3.* Cho $\chi \colon \mathbb{R} \to [0, 1]$ là một hàm không giảm thuộc lớp $C^1$, với $\chi = 0$ trên $(-\infty, \frac12]$ và $\chi = 1$ trên $[1, \infty)$. Với $0 < \varepsilon < \varepsilon_0$, đặt $\lambda(x) = \chi(-s(x)/\varepsilon)$ tại các điểm của $\Omega$ cách $\Gamma$ một khoảng nhỏ hơn $\varepsilon_0$, và $\lambda = 1$ tại các điểm khác của $\Omega$. Trường $\lambda G$, được mở rộng bằng 0, thuộc lớp $C^1$ trong $\mathbb{R}^3$ và bằng 0 bên ngoài một hình cầu. Tích phân của $\partial_i (\lambda G_i)$ theo $x_i$ bằng 0, nên $\int \operatorname{div}(\lambda G) \, dx = 0$. Vì $\operatorname{div}(\lambda G) = \lambda \operatorname{div} G + \nabla\lambda \cdot G$, ta được
$$ \int_\Omega \lambda \operatorname{div} G \, dx = \int_\Gamma \int_{-\varepsilon}^{-\varepsilon/2} \frac1\varepsilon \, \chi' \Big( \! - \frac s\varepsilon \Big) \, n(y) \cdot G(y + s \, n(y)) \, J(y, s) \, ds \, d\sigma(y) . $$
Khi $\varepsilon \to 0$, vế phải tiến tới $\int_\Gamma g \, d\sigma$, vì tích phân của $\frac1\varepsilon \chi'(-\frac s\varepsilon)$ theo $s$ bằng 1. Ở vế trái, $\lambda$ tăng đến 1. Vậy vế trái tiến tới $\int_\Omega \operatorname{div} G \, dx$ theo @thm:mct-monotone hoặc theo @thm:mct-dominated.

*Phần 4.* Bây giờ $\lambda(x) = \chi(s(x)/\varepsilon) \, \chi(2 - \varepsilon|x|)$, trong đó thừa số thứ nhất bằng 1 tại các điểm cách $\Gamma$ một khoảng ít nhất là $\varepsilon_0$. Thừa số thứ hai bằng 1 với $|x| \le \frac1\varepsilon$ và bằng 0 với $|x| \ge \frac{3}{2\varepsilon}$. Gradient của thừa số này không vượt quá $\varepsilon \max \chi'$. Số hạng chứa gradient này không vượt quá một hằng số nhân với $\varepsilon \cdot \varepsilon^3 \cdot \varepsilon^{-3} = \varepsilon$. Phần còn lại giống như ở phần 3, trong đó bây giờ $\nabla\lambda$ có hướng của $+n$.
:::

Phần 1 nói rằng $\Gamma$ là một trong các không gian của @sec:fdet-alternative với $d = 2$. Vậy @eq:fdet-ball-integral đúng, và với một hằng số $C_1$, ta có
$$ \int_{|y - x_0| < \rho} \frac{d\sigma(y)}{|y - x_0|} \le C_1 \rho \qquad \text{với } x_0 \in \Gamma , \; \rho > 0 . $$ {#eq:layr-surface-ball}

::: theorem thm:layr-surface (Bốn bài toán trong không gian) {lean="none: thư viện không có thế vị của các lớp và không có phương trình tích phân trên một mặt"}
Cho $\Gamma$ là một mặt kín lớp $C^2$ như trên, và cho $\varphi, \psi, f, g \in C(\Gamma)$.

1. Các toán tử $K$, $K'$ và $S_0$ là compact trên $C(\Gamma)$. Tích phân của $k(x, y)$ theo $y \in \Gamma$ bằng $-1$ với $x \in \Omega$, bằng $-\frac12$ với $x \in \Gamma$ và bằng 0 với $x \in \Omega'$.
2. Hàm $S_0\psi$ liên tục trong $\mathbb{R}^3$, và các hệ thức bước nhảy @eq:layr-double-jump và @eq:layr-single-jump đúng.
3. Với $|x|$ lớn, các hàm $|S_0\psi(x)|$ và $|D\varphi(x)|$ không vượt quá $\frac{A}{|x|}$, và gradient của chúng không vượt quá $\frac{A}{|x|^2}$. Nếu $S_0\psi = 0$ trên $\Gamma$, thì $\psi = 0$.
4. *Miền trong.* Phương trình $(K - \frac12)\varphi = f$ có đúng một nghiệm, và $D\varphi$ giải bài toán Dirichlet. Phương trình $(K' + \frac12)\psi = g$ có nghiệm khi và chỉ khi $\int_\Gamma g \, d\sigma = 0$, và $S_0\psi$ giải bài toán Neumann. Hạt nhân của $K + \frac12$ gồm các hằng số, và hạt nhân của $K' + \frac12$ gồm các bội của một hàm $\psi_0$ với $\int_\Gamma \psi_0 \, d\sigma = 1$.
5. *Miền ngoài.* Phương trình $(K' - \frac12)\psi = g$ có đúng một nghiệm. Hàm $S_0\psi$ là hàm điều hòa duy nhất trong $\Omega'$ có đạo hàm theo pháp tuyến từ phía ngoài bằng $g$ và tiến tới 0 ở vô cực. Cho $z \in \Omega$. Phương trình
$$ \big( K + \tfrac12 \big) \varphi + \Phi(\cdot - z) \int_\Gamma \varphi \, d\sigma = f $$ {#eq:layr-surface-exterior}
có đúng một nghiệm. Hàm $u = D\varphi + \Phi(\cdot - z) \int_\Gamma \varphi \, d\sigma$ là hàm điều hòa duy nhất trong $\Omega'$ có các giá trị biên $f$ và tiến tới 0 ở vô cực.
:::

::: proof
Kế hoạch như sau: ta đi lại các Mục 5.2 đến 5.6 và chứng minh mỗi bước có dùng số chiều 2.

*Phần 1.* Theo phần 1 của @lem:layr-surface-tube, môđun của các nhân của $K$ và $K'$ không vượt quá $\frac{C}{4\pi|x - y|}$, còn $\Phi(x - y) = \frac{1}{4\pi |x - y|}$. Cả ba nhân liên tục với $x \ne y$. Vậy chúng có kỳ dị yếu với số mũ $1 < 2$, và ta có thể áp dụng @thm:fdet-weak-compact.

Để tính tích phân, cho $x \in \mathbb{R}^3$, và cho $\chi$ như trong chứng minh của bổ đề. Trường $G_r(y) = \chi(|y - x|/r) \, \nabla_y \Phi(x - y)$ thuộc lớp $C^1$ trong $\mathbb{R}^3$, và với $\rho = |y - x|$, độ phân kỳ của trường này là $- \frac{1}{4\pi \rho^2 r} \, \chi'(\rho/r)$. Gọi $a(\rho)$ là diện tích của tập các vectơ đơn vị $\omega$ sao cho $x + \rho\omega \in \Omega$. Theo phần 3 của bổ đề và công thức tọa độ cực (@thm:cvar-polar),
$$ \int_\Gamma \chi \Big( \frac{|y - x|}{r} \Big) \, k(x, y) \, d\sigma(y) = - \int_{1/2}^1 \frac{a(r\tau)}{4\pi} \, \chi'(\tau) \, d\tau . $$
Khi $\rho \to 0$, $a(\rho)$ tiến tới $4\pi$ với $x \in \Omega$ và tiến tới 0 với $x \in \Omega'$. Với $x \in \Gamma$, hàm này tiến tới $2\pi$. Thật vậy, các hình cầu mở bán kính $\varepsilon < \varepsilon_0$ quanh $x \mp \varepsilon \, n(x)$ lần lượt nằm trong $\Omega$ và trong $\Omega'$, và các hướng $\omega$ với $|\omega \cdot n(x)| \le \frac{\rho}{2\varepsilon}$ có diện tích tiến tới 0. Cho $r \to 0$. Vế trái tiến tới tích phân của $k(x, y)$ theo định lý hội tụ bị trội, vì $k(x, \cdot)$ khả tích.

*Phần 2, lớp kép.* Cho $x \notin \Gamma$, gọi $x_0$ là một điểm của $\Gamma$ gần $x$ nhất, và đặt $\delta = |x - x_0|$ và $r = |x_0 - y|$. Khi đó $|x - y| \ge \delta$, và $|x - y| \ge \frac r2$ theo @eq:layr-near, vì chứng minh của bất đẳng thức ấy ở đây cũng đúng. Vậy $3|x - y| \ge \delta + r$, và
$$ |k(x, y)| \le \frac{27}{4\pi} \cdot \frac{\delta + C r^2}{(\delta + r)^3} \le \frac{3\delta}{(\delta + r)^3} + \frac{3C}{r} . $$
Ta lấy tích phân trên $\Gamma$. Tích phân của số hạng thứ hai bị chặn, theo @eq:layr-surface-ball. Với số hạng thứ nhất, ta chia $\Gamma$ thành phần $r < \delta$, có diện tích không vượt quá $C\delta^2$, và các lớp vỏ $2^j\delta \le r < 2^{j+1}\delta$, có diện tích không vượt quá $C 4^{j+1} \delta^2$. Các phần này cho nhiều nhất
$$ 3\delta \Big( \frac{C\delta^2}{\delta^3} + \sum_{j \ge 0} \frac{C 4^{j+1} \delta^2}{8^j \delta^3} \Big) = 3C(1 + 8) = 27C . $$
Vậy tích phân của $|k(x, y)|$ theo $y$ không vượt quá một số $M$ với mọi $x$. Đó là bước 1 trong chứng minh của @thm:layr-double-jump. Các bước 2 và 3 chỉ dùng số này, tính liên tục của nhân bên ngoài đường chéo, và bổ đề Gauss. Các bước ấy vẫn đúng mà không cần thay đổi gì.

*Phần 2, lớp đơn.* Đặt $\Phi_\delta(x) = \frac{1}{4\pi \max(|x|, \delta)}$. Hiệu $\Phi - \Phi_\delta$ tại $x - y$ chỉ khác 0 nếu $|x - y| < \delta$. Khi đó $r < 2\delta$, và hiệu này không vượt quá $\frac{1}{4\pi|x - y|} \le \frac{1}{2\pi r}$. Theo @eq:layr-surface-ball, tích phân của hiệu không vượt quá $C_1 \delta$. Vậy $S_0\psi$ là giới hạn đều của các hàm liên tục. Với đạo hàm theo pháp tuyến, ta dùng @eq:layr-single-compare. Nhân ở vế phải bây giờ không vượt quá
$$ \frac{|n(x_0) - n(y)|}{4\pi |x - y|^2} \le \frac{C r}{\pi r^2} = \frac{C}{\pi r} . $$
Nhân này không bị chặn, nhưng theo @eq:layr-surface-ball, các điểm với $r < \eta$ đóng góp không quá một hằng số nhân với $\eta$. Phần còn lại của chứng minh vẫn như cũ.

*Phần 3.* Các cận suy ra từ $\Phi(x - y) \le \frac{1}{2\pi|x|}$ và $|\nabla\Phi(x - y)| \le \frac{1}{\pi |x|^2}$ với $|x| \ge 2 \max_\Gamma |y|$. Nhân của $D$ và gradient của nhân này còn nhỏ hơn, với một thừa số cỡ $\frac{1}{|x|}$.

Ta cần một [nguyên lý cực đại]{.idx} trong không gian. Cho $W$ là một tập mở và bị chặn, và cho $v$ là một hàm thực, liên tục trên bao đóng của $W$ và điều hòa trong $W$. Với $\varepsilon > 0$, toán tử Laplace của hàm $v + \varepsilon|x|^2$ bằng $6\varepsilon > 0$. Tại một điểm cực đại trong $W$, mọi đạo hàm cấp hai theo hướng của các trục sẽ không dương. Vậy hàm này đạt giá trị lớn nhất trên biên, và cho $\varepsilon \to 0$, ta được điều tương tự cho $v$. Nói riêng, $v = 0$ nếu $v = 0$ trên biên. Điều này cũng đúng với một hàm trong $\Omega'$ bằng 0 trên $\Gamma$ và tiến tới 0 ở vô cực: ta dùng phần của $\Omega'$ nằm trong một hình cầu lớn.

Nếu $S_0\psi = 0$ trên $\Gamma$, thì $S_0\psi = 0$ trong $\Omega$ và trong $\Omega'$ theo nguyên lý này. Vậy cả hai đạo hàm theo pháp tuyến bằng 0, và hiệu $\psi$ của chúng bằng 0.

*Các đồng nhất thức Green.* Cho $v$ điều hòa trong $\Omega$ với $\partial_n^{\mathrm{in}} v = g$. Áp dụng các phần 3 và 4 của @lem:layr-surface-tube cho trường $\bar v \nabla v$, ta được công thức thứ nhất trong @eq:layr-energy-inside, và với $v$ trong $\Omega'$ có các cận của phần 3 thì ta được công thức thứ nhất trong @eq:layr-energy-outside. Trường $\nabla v$ trong $\Omega$ cho $\int_\Gamma g \, d\sigma = 0$. Với $\nabla v$ trong $\Omega'$, đẳng thức này không đúng, vì cận $|x|^{-2}$ quá yếu.

*Phần 4.* Cho $K'\psi = \frac12\psi$ và $v = S_0\psi$. Theo phần 3, $v$ thỏa mãn các cận ở vô cực với mỗi $\psi$. Vậy ta không cần bước về tổng điện tích. Như trong chứng minh của @thm:layr-dirichlet, $\partial_n^{\mathrm{ex}} v = 0$, nên $v$ là hằng trên tập liên thông $\Omega'$ và tiến tới 0. Do đó $v = 0$ trên $\Gamma$ và trong $\Omega$, và $\psi = 0$. Định lý luân phiên cho nghiệm của $(K - \frac12)\varphi = f$. Chứng minh của @thm:layr-neumann vẫn đúng nguyên vẹn, với @eq:layr-pairing và $K1 = -\frac12$. Chứng minh ấy dùng tính liên thông của $\Omega$.

*Phần 5.* Phương trình thứ nhất có đúng một nghiệm, vì hạt nhân của $K' - \frac12$ chỉ gồm hàm 0. Bây giờ cho $\varphi$ là nghiệm của @eq:layr-surface-exterior với $f = 0$. Ta nhân phương trình với $\psi_0$ và lấy tích phân. Số hạng thứ nhất cho 0, và số hạng thứ hai cho $S_0\psi_0(z) \int_\Gamma \varphi \, d\sigma$. Hàm $S_0\psi_0$ là hằng trong $\Omega$ và trên $\Gamma$, vì đạo hàm theo pháp tuyến từ phía trong của hàm này bằng 0. Hằng số ấy khác 0 theo phần 3. Vậy $\int_\Gamma \varphi \, d\sigma = 0$ và $(K + \frac12)\varphi = 0$. Khi đó $\varphi$ là hằng, và hằng số này bằng 0. Nhân của @eq:layr-surface-exterior có kỳ dị yếu, nên định lý luân phiên cho đúng một nghiệm với mỗi $f$. Hàm $u$ là duy nhất theo nguyên lý cực đại.

Còn phải chỉ ra rằng bài toán Neumann ngoài chỉ có một nghiệm tiến tới 0. Gọi $w$ là hiệu của hai nghiệm. Hàm $w$ là nghiệm của bài toán Dirichlet ngoài ứng với các giá trị biên của chính nó. Vậy $w$ có dạng của $u$, và thỏa mãn các cận của phần 3. Theo đồng nhất thức Green, $\int_{\Omega'} |\nabla w|^2 \, dx = 0$, nên $w$ là hằng trong $\Omega'$, và hằng số này bằng 0.
:::

Bảng dưới đây so sánh hai trường hợp. Nhân của $K$ khác nhau vì số chiều khác nhau. Mọi khác biệt còn lại đến từ độ lớn của $\Phi$ ở vô cực.

| | đường cong trong mặt phẳng | mặt trong không gian |
| --- | --- | --- |
| $\Phi(x)$ | $\frac{1}{2\pi} \log\frac{1}{\lvert x \rvert}$ | $\frac{1}{4\pi \lvert x \rvert}$ |
| nhân của $K$ | liên tục | không vượt quá $\frac{C}{\lvert x - y \rvert}$ |
| $S_0\psi$ ở vô cực | chỉ bị chặn nếu $\int \psi = 0$ | tiến tới 0 |
| điều kiện để nghiệm ở miền ngoài là duy nhất | $u$ bị chặn | $u$ tiến tới 0 |
| $S_0\psi = 0$ trên $\Gamma$ | chỉ có $\psi = 0$ nếu $c(\Gamma) \ne 1$ | chỉ có $\psi = 0$ |
| Neumann ngoài, $u \to 0$ | chỉ khi $\int g = 0$ | với mỗi $g$ |

::: example ex:layr-ball (Một hình cầu dẫn điện trong một điện trường)
Cho $\Gamma$ là mặt cầu bán kính $r$ quanh 0. Với $x, y \in \Gamma$, ta có $(x - y) \cdot n(y) = - \frac{|x - y|^2}{2r}$, như trên một đường tròn. Vậy $k(x, y) = - \frac{1}{8\pi r |x - y|}$, và
$$ K = K' = - \frac{1}{2r} \, S_0 . $$ {#eq:layr-ball}
Thế vị của mật độ 1 bằng $r$ trên mặt cầu, vì $K1 = -\frac12$. Vậy $\psi_0 = \frac{1}{4\pi r^2}$, và một điện tích đơn vị trên hình cầu có thế vị $\frac{1}{4\pi r}$.

Bây giờ ta đặt hình cầu không mang điện tích vào điện trường đều $E e_3$ có thế vị $-E x_3$. Các điện tích trong hình cầu di chuyển cho đến khi toàn bộ thế vị $-E x_3 + u$ là hằng trên $\Gamma$. Ta lấy hằng số 0. Với một hình cầu không mang điện tích, điều này đúng, vì mật độ dưới đây có tích phân bằng 0. Vậy $u$ giải bài toán Dirichlet ngoài với $f = E x_3$, và $u \to 0$ ở vô cực. Hàm $\frac{x_3}{|x|^3} = - \partial_3 \frac{1}{|x|}$ điều hòa, nên
$$ u(x) = E \, r^3 \, \frac{x_3}{|x|^3} . $$
Ở bên trong, $u = E x_3$ triệt tiêu điện trường. Với $x_3 = |x| \cos\theta$, đạo hàm theo pháp tuyến từ phía trong là $E \cos\theta$ và từ phía ngoài là $-2E \cos\theta$. Gọi $\psi$ là hiệu $3E \cos\theta$. Khi đó $w = u - S_0\psi$ liên tục và tiến tới 0, và hai đạo hàm theo pháp tuyến của $w$ bằng nhau. Theo @eq:layr-energy-inside và @eq:layr-energy-outside, tổng năng lượng của $w$ trong $\Omega$ và $\Omega'$ bằng 0. Vậy $w = 0$ và $u = S_0\psi$. Do đó
$$ \psi = 3E \cos\theta , \qquad K'\psi = - \tfrac12 E \cos\theta = - \tfrac16 \psi . $$
Tại các cực, điện trường ở phía ngoài là $3E$, gấp ba lần điện trường khi không có hình cầu, và không phụ thuộc vào kích thước của hình cầu. Như trong @eq:layr-two-energies, phần $\lambda + \frac12 = \frac13$ của năng lượng của $u$ nằm ở bên trong.
:::

Trên một đường tròn, trị riêng của $\cos\theta$ là 0. Trên một mặt cầu, trị riêng ấy là $-\frac16$. Theo @eq:layr-ball và phần 3 của định lý, 0 không phải là trị riêng của $K$ trên mặt cầu. Một toán tử compact có tính chất này không có hạng hữu hạn, và ở đây $K$ tự liên hợp, nên $K$ có vô hạn trị riêng khác 0. Các đa thức điều hòa thuần nhất bậc $l$ cho trị riêng $-\frac{1}{2(2l + 1)}$. Mọi số này đều âm, nên các cặp $\pm\lambda$ là nét riêng của mặt phẳng.

## Điểm gãy

Ta trở lại mặt phẳng và cho $\Gamma$ là một [đa giác]{.idx}, tức là một đường cong kín đơn gồm hữu hạn đoạn thẳng. Tại một đỉnh $P$, gọi $\alpha_P$ là góc ở bên trong $\Omega$, với $0 < \alpha_P < 2\pi$ và $\alpha_P \ne \pi$. Hai điểm của cùng một cạnh có $(x - y) \cdot n(y) = 0$. Vậy cạnh chứa $x$ không đóng góp gì vào nhân, và toàn bộ khó khăn nằm ở gần đỉnh.

Xét một góc vuông có hai cạnh nằm trên hai nửa trục dương và $\Omega$ nằm giữa hai cạnh. Cho $x = (u, 0)$ và $y = (0, v)$. Pháp tuyến hướng ra ngoài tại $y$ là $(-1, 0)$, nên
$$ k(x, y) = - \frac{u}{2\pi (u^2 + v^2)} , \qquad \int_0^\infty k(x, y) \, dv = - \frac14 . $$ {#eq:layr-corner}
Khi $u \to 0$, đồ thị của môđun của nhân càng lúc càng cao và hẹp, còn tích phân của nhân vẫn như cũ (@fig:layr-corner). Tích phân này bằng $-\frac{1}{2\pi}$ nhân với góc nhìn cạnh kia từ $x$. Tại một đỉnh có góc $\alpha$, góc nhìn này tiến tới $\pi - \alpha$ khi $x \to P$, và được tính là âm với $\alpha > \pi$.

::: figure fig:layr-corner {fig=n24-layr-corner width=0.98}
Một đỉnh của hình vuông đơn vị. Bên trái: từ $x = (u, 0)$, ta nhìn cạnh trên trục thẳng đứng dưới một góc tiến tới $\frac\pi2$ khi $u \to 0$. Bên phải: hàm $-k(x, y)$ của $y = (0, v)$ với $u = .4$, $.2$ và $.1$. Các diện tích dưới ba đường cong với $0 \le v \le 1$ là .189, .219 và .234, và chúng tiến tới $\frac14$.
:::

**Các hệ thức bước nhảy.** Ta áp dụng @prop:green-flux-form cho chính đa giác, với trường $G_r$ trong chứng minh của @lem:layr-gauss, vốn trơn ở gần $x$. Phần còn lại của chứng minh ấy vẫn như cũ. Với $x = P$, một đường tròn nhỏ quanh $P$ có phần góc $\alpha_P$ nằm trong $\Omega$, nên $a(\rho) = \alpha_P$ với $\rho$ nhỏ. Do đó giá trị tại một đỉnh là $-\frac{\alpha_P}{2\pi}$ thay cho $-\frac12$, và $K1$ không liên tục. Ta sửa toán tử tại các đỉnh:
$$ (\widetilde K\varphi)(x) = (K\varphi)(x) \; \text{ nếu } x \text{ không phải là đỉnh} , \qquad (\widetilde K\varphi)(P) = (K\varphi)(P) + \Big( \frac{\alpha_P}{2\pi} - \frac12 \Big) \varphi(P) . $$ {#eq:layr-corner-operator}
Khi đó $\widetilde K1 = -\frac12$ tại mọi điểm. Tích phân của $|k(x, y)|$ trên một cạnh bằng $\frac{1}{2\pi}$ nhân với góc nhìn cạnh ấy từ $x$, và không vượt quá $\frac12$. Vậy một đa giác có $m$ cạnh có cận $M = \frac m2$ trong @eq:layr-kernel-integral, với mọi $x \in \mathbb{R}^2$.

Ta chỉ ra rằng $\widetilde K\varphi$ liên tục với $\varphi \in C(\Gamma)$. Tại một điểm không phải là đỉnh, điều này đúng, vì nhân bằng 0 trên cạnh chứa điểm ấy và liên tục trên mỗi cạnh khác. Cho $P$ là một đỉnh, và với $x \in \Gamma$, đặt
$$ W(x) = \int_\Gamma k(x, y) \, \big( \varphi(y) - \varphi(P) \big) \, ds(y) . $$
Từ $\widetilde K1 = -\frac12$, ta được $W(x) = (\widetilde K\varphi)(x) + \frac12 \varphi(P)$, kể cả với $x = P$, vì ở đó số hạng thêm vào ứng với $\varphi - \varphi(P)$ bằng 0. Cho $\varepsilon > 0$, và chọn $\eta > 0$ sao cho $|\varphi(y) - \varphi(P)| \le \varepsilon$ với $|y - P| < \eta$. Các điểm $y$ này đóng góp nhiều nhất $M\varepsilon$ vào $W(x)$ và vào $W(P)$. Với $|y - P| \ge \eta$, nhân $k(x, y)$ tiến tới $k(P, y)$ đều theo $y$ khi $x \to P$ trên $\Gamma$. Vậy $|W(x) - W(P)| \le 3M\varepsilon$ nếu $x$ đủ gần $P$. Do đó $\widetilde K\varphi$ liên tục tại $P$.

Bây giờ ta lấy các bước 2 và 3 trong chứng minh của @thm:layr-double-jump, trong đó $x_0$ là một điểm gần nhất của $\Gamma$ và có thể là một đỉnh. Các bước này chỉ dùng cận $M$, tính liên tục của nhân với $x \ne y$ trên mỗi cạnh, bổ đề Gauss và tính liên tục của $\widetilde K\varphi$. Chúng cho
$$ (D\varphi)^{\mathrm{in}} = \widetilde K\varphi - \tfrac12\varphi , \qquad (D\varphi)^{\mathrm{ex}} = \widetilde K\varphi + \tfrac12\varphi . $$
Viết theo chính $K$, hai giới hạn tại một đỉnh là $K\varphi - (1 - \frac{\alpha_P}{2\pi})\varphi$ và $K\varphi + \frac{\alpha_P}{2\pi}\varphi$. Bước nhảy vẫn là $\varphi$, nhưng hai phần của bước nhảy không còn bằng nhau.

**Toán tử không compact.** Cho $\alpha_P = \frac\pi2$, và lấy các tọa độ như trên. Với $\varepsilon > 0$ nhỏ, cho $\varphi_\varepsilon$ là một hàm liên tục có các giá trị trong $[0, 1]$. Hàm này bằng 1 tại các điểm $(0, v)$ với $\varepsilon^{3/2} \le v \le \varepsilon^{1/2}$. Hàm này bằng 0 tại $P$, trên cạnh thứ nhất, tại các điểm $(0, v)$ với $v \ge 2\varepsilon^{1/2}$ và trên mọi cạnh khác. Khi đó $(\widetilde K\varphi_\varepsilon)(P) = 0$. Tại $x = (\varepsilon, 0)$,
$$ (\widetilde K\varphi_\varepsilon)(x) \le - \frac{1}{2\pi} \Big( \arctan \varepsilon^{-1/2} - \arctan \varepsilon^{1/2} \Big) \to - \frac14 . $$
Vậy các hàm $\widetilde K\varphi_\varepsilon$ không đồng liên tục, mặc dù $\lVert \varphi_\varepsilon \rVert = 1$. Theo @thm:asc-arzela-ascoli, $\widetilde K$ không compact. Các góc khác cho cùng kết quả với $\frac{|\pi - \alpha|}{2\pi}$ thay cho $\frac14$.

Số $\frac14$ nhỏ hơn $\frac12$, và nhờ vậy phương trình vẫn dùng được.

::: proposition prop:layr-square (Hình vuông) {lean="none: thư viện không có thế vị của các lớp"}
Cho $\Gamma$ là biên của một hình vuông. Khi đó $\frac12 - \widetilde K$ là một toán tử Fredholm với chỉ số 0 trên $C(\Gamma)$. Toán tử này khả nghịch, và $u = D\varphi$ với $(\widetilde K - \frac12)\varphi = f$ giải bài toán Dirichlet trong hình vuông với mỗi $f \in C(\Gamma)$.
:::

::: proof
Kế hoạch như sau: ta tách $\widetilde K$ thành một phần ở gần các đỉnh có chuẩn nhỏ hơn $\frac12$ và một phần compact. Từ đó ta được chỉ số. Sau đó ta chỉ ra rằng hạt nhân bằng 0.

*Phép tách.* Cho các cạnh có độ dài 1, cho $0 < \rho < \frac18$, và cho $\omega \colon \Gamma \to [0, 1]$ là một hàm liên tục. Cho $\omega$ bằng 1 tại các điểm cách một đỉnh nào đó một khoảng không quá $\rho$, và bằng 0 tại các điểm cách mọi đỉnh một khoảng ít nhất là $2\rho$. Ta viết
$$ \widetilde K = \omega \widetilde K \omega + L , \qquad L = (1 - \omega) \widetilde K + \omega \widetilde K (1 - \omega) , $$
trong đó $\omega$ là ký hiệu của phép nhân với hàm này.

*Toán tử $L$ là compact.* Cho $x$ nằm trên một cạnh và $y$ nằm trên một cạnh khác. Nếu $1 - \omega(x) \ne 0$ hoặc $1 - \omega(y) \ne 0$, thì $|x - y| \ge \rho$. Trên tập này, hàm $\frac{(x - y) \cdot n(y)}{2\pi|x - y|^2}$ bị chặn và liên tục đều theo $x$, với $y$ trên một cạnh cố định. Nếu $x$ và $y$ nằm trên cùng một cạnh, thì nhân bằng 0. Đây cũng là giới hạn của hàm ấy khi $x$ đi qua một đỉnh để đến cạnh chứa $y$. Tại một đỉnh $P$, số hạng thêm vào trong @eq:layr-corner-operator có thừa số $1 - \omega(P) = 0$. Vậy với $\lVert\varphi\rVert \le 1$, các hàm $L\varphi$ bị chặn và đồng liên tục, và $L$ là compact theo @thm:asc-arzela-ascoli.

*Chuẩn của $\omega\widetilde K\omega$.* Cho $x$ là một điểm cách đỉnh $P$ một khoảng $u$ với $0 < u < 2\rho$. Các điểm $y$ trên cạnh kia của góc tại $P$ đóng góp nhiều nhất $\frac14 \lVert\varphi\rVert$, theo @eq:layr-corner. Mọi điểm $y$ khác với $\omega(y) \ne 0$ và $k(x, y) \neq 0$ nằm ở gần các đỉnh khác. Các điểm này có $|x - y| \ge 1 - 4\rho \ge \frac12$ và tổng độ dài không vượt quá $12\rho$, nên đóng góp nhiều nhất $\frac{12\rho}{\pi} \lVert\varphi\rVert \le 4\rho \lVert\varphi\rVert$. Tại $x = P$, nhân bằng 0 trên cả hai cạnh của góc, và số hạng thêm vào là $-\frac14\varphi(P)$. Vậy $\lVert\omega\widetilde K\omega\rVert \le \frac14 + 4\rho$. Với $\rho = \frac{1}{32}$, số này là $\frac38 < \frac12$.

*Chỉ số.* Toán tử $B = \frac12 - \omega\widetilde K\omega$ khả nghịch theo chuỗi Neumann. Vậy $\frac12 - \widetilde K = B(I - B^{-1}L)$, trong đó $B^{-1}L$ là compact (@prop:fred-ideal). Theo @prop:fred-solvability, đối chiều của ảnh của $I - B^{-1}L$ bằng số chiều của hạt nhân của toán tử này. Điều tương tự đúng với $\frac12 - \widetilde K$.

*Hạt nhân.* Cho $\widetilde K\varphi = \frac12\varphi$. Nhân là thực, nên ta có thể giả sử rằng $\varphi$ là hàm thực. Đặt $M = \max|\varphi|$, và giả sử rằng $M > 0$ và $\varphi(x) = M$ tại một điểm $x$ nào đó; nếu không, ta lấy $-\varphi$. Hình vuông là lồi, nên $-2k(x, y) \ge 0$. Trước hết giả sử $x$ không phải là đỉnh. Khi đó
$$ -M = -2(\widetilde K\varphi)(x) = \int_\Gamma \big( {-2k(x, y)} \big) \, \varphi(y) \, ds(y) $$
là một trung bình của $\varphi$ với một trọng số dương trên ba cạnh còn lại. Vậy $\varphi = -M$ trên ba cạnh đóng này. Bây giờ lấy một điểm $x'$ ở bên trong cạnh đối diện. Ta có $\varphi(x') = -M$, và theo cùng lập luận ấy cho $-\varphi$, hàm $\varphi$ bằng $M$ trên hai cạnh kề với cạnh đối diện. Đây là một mâu thuẫn. Nếu $x = P$ là một đỉnh, thì
$$ -M = -2(\widetilde K\varphi)(P) = \tfrac12 \varphi(P) + \int_\Gamma \big( {-2k(P, y)} \big) \, \varphi(y) \, ds(y) \ge \tfrac12 M - \tfrac12 M = 0 , $$
vì trọng số trong tích phân có tổng bằng $\frac12$. Đây cũng là một mâu thuẫn. Vậy $\varphi = 0$.

Do đó $\frac12 - \widetilde K$ là đơn ánh và toàn ánh. Theo hệ thức bước nhảy, $D\varphi$ là nghiệm của bài toán Dirichlet.
:::

Chứng minh chỉ dùng tính lồi cho phần hạt nhân. Phép tách dùng được cho mỗi đa giác, và là một trường hợp đặc biệt của một định lý tổng quát hơn nhiều. Ta phát biểu định lý này mà không chứng minh.

**Định lý Radon.** Cho $\Gamma$ là một đa giác có các góc $\alpha_1, \dots, \alpha_m$, tất cả đều khác 0 và khác $2\pi$. Đối với chuẩn cực đại trên $C(\Gamma)$, khoảng cách từ $\widetilde K$ đến tập các toán tử compact là
$$ \inf \big\{ \lVert \widetilde K - L \rVert : L \text{ compact trên } C(\Gamma) \big\} = \max_j \frac{|\pi - \alpha_j|}{2\pi} < \frac12 . $$ {#eq:layr-radon}
Vậy $\widetilde K - \lambda$ là một toán tử Fredholm với chỉ số 0 với mỗi $\lambda$ có môđun lớn hơn số này, nói riêng là với $\lambda = \pm\frac12$. Radon chứng minh điều này năm 1919 cho mọi đường cong có độ quay bị chặn và không có điểm lùi [@radon1919]. Trên các đường cong này, hướng của tiếp tuyến là một hàm có biến phân bị chặn, và số nói trên bằng $\frac{1}{2\pi}$ nhân với bước nhảy lớn nhất của hướng. Cuốn sách [@kral1980] tiếp tục lý thuyết này trong mọi số chiều.

**Định lý Verchota.** Cho $\Omega$ là một miền Lipschitz bị chặn: ở gần mỗi điểm biên, sau một phép quay, $\Omega$ là tập nằm phía trên đồ thị của một hàm $q$ với $|q(s) - q(t)| \le A|s - t|$. Cho $\Gamma$ liên thông. Các tích phân của $K$ và $K'$ hội tụ với hầu hết $x \in \Gamma$ theo nghĩa giá trị chính, tức là giới hạn của tích phân trên $|x - y| > \varepsilon$ khi $\varepsilon \to 0$. Chúng xác định các toán tử bị chặn trên $L^2(\Gamma)$. Các toán tử $K - \frac12$ và $K' - \frac12$ khả nghịch trên $L^2(\Gamma)$, và $K' + \frac12$ khả nghịch trên tập các hàm của $L^2(\Gamma)$ có tích phân bằng 0. Verchota chứng minh điều này năm 1984 [@verchota1984]. Tính bị chặn của $K$ và $K'$ trên $L^2(\Gamma)$ dựa vào định lý của Coifman, McIntosh và Meyer về các tích phân Cauchy dọc theo các đường cong Lipschitz. Phần mở đầu của [@chandlerwildespence2021] trình bày ngắn gọn các kết quả này.

Tại một đỉnh, mật độ $\varphi$ liên tục, nhưng nói chung không trơn. Vậy quy tắc với các bước bằng nhau của @alg:layr-dirichlet mất đi sự hội tụ nhanh. Mục 12.6 dùng các lưới mịn ở gần đỉnh.

::: check chk:layr-surfaces
1. Cho $\Gamma$ là mặt cầu đơn vị và $f = 1$. Giải @eq:layr-surface-exterior với $z = 0$. Hàm $u$ là hàm nào?
2. Trong không gian, ta có thể bỏ bước nào trong chứng minh của @thm:layr-dirichlet, và vì sao?
3. Một đa giác có một đỉnh với góc trong $\frac{3\pi}{2}$. Tại đó $K1$ có giá trị nào? Bao nhiêu phần của $\varphi$ bị trừ đi trong giới hạn từ phía trong, và bao nhiêu phần được cộng thêm từ phía ngoài?
:::
