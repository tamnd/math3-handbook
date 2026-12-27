---
title: "Biểu diễn Green"
source: content/N24-integral-equations/05-boundary-integral-equations/02-layr-green.md
source_hash: "7ae534c4"
translator: agent
reviewed_by: ""
---

Một hàm điều hòa bên trong một đường cong là tổng của hai tích phân trên đường cong. Một tích phân chứa các giá trị của hàm trên đường cong, và tích phân kia chứa đạo hàm theo pháp tuyến của hàm. Trước khi chứng minh điều này, ta xác định rõ đường cong là gì, và ta nghiên cứu mặt phẳng ở gần đường cong.

## Đường cong và lân cận của nó

Trong chương này, $\Gamma$ là một [đường cong kín lớp $C^2$]{.idx}. Đó là vết của một hàm $\gamma \colon \mathbb{R} \to \mathbb{R}^2$ thuộc lớp $C^2$ có chu kỳ $2\pi$, với $\gamma'(t) \ne 0$ với mọi $t$, và đơn ánh trên $[0, 2\pi)$. Theo định lý đường cong Jordan (@thm:jordan-curve), phần bù của $\Gamma$ gồm miền trong $\Omega$, là miền bị chặn, và miền ngoài $\Omega'$. Cả hai đều mở và liên thông đường, và $\Gamma$ là biên của mỗi miền.

Ta viết $T = \gamma'/|\gamma'|$ cho vectơ tiếp tuyến đơn vị và $n = (T_2, -T_1)$ cho pháp tuyến ở bên phải của vectơ này. Ta chọn chiều của tham số sao cho $n$ hướng ra ngoài $\Omega$; @lem:layr-tube chỉ ra rằng một trong hai chiều có tính chất này. Khi đó $\Omega$ nằm bên trái đường cong. Phần tử độ dài là $ds = |\gamma'(t)| \, dt$, và $|\Gamma|$ là độ dài của $\Gamma$. Ta viết $n(t)$ hoặc $n(x)$ cho pháp tuyến tại $x = \gamma(t)$, và cũng viết như vậy cho các hàm khác trên $\Gamma$.

Vì $n \cdot n = 1$, đạo hàm $n'(t)$ trực giao với $n(t)$. Vậy có một hàm liên tục $\kappa$ sao cho
$$ n'(t) = \kappa(t) \, |\gamma'(t)| \, T(t) , \qquad \gamma''(t) \cdot n(t) = - \kappa(t) \, |\gamma'(t)|^2 . $$ {#eq:layr-curvature}
Công thức thứ hai là đạo hàm của $\gamma' \cdot n = 0$. Số $\kappa(t)$ là độ cong, với dấu như trong @eq:cur-signed-curvature. Một đường tròn bán kính $r$ có $\kappa = \frac1r$, và $\kappa < 0$ ở những chỗ $\Omega$ bị lõm.

::: lemma lem:layr-tube (Lân cận của đường cong) {lean="none: thư viện không có định lý đường cong Jordan và không có các đường song song"}
Có các số $C \ge 1$ và $\varepsilon_0 > 0$ với các tính chất sau.

1. Ta có $\frac1C |t - \tau| \le |\gamma(t) - \gamma(\tau)| \le C |t - \tau|$ nếu $|t - \tau| \le \pi$.
2. Ta có $|(x - y) \cdot n(y)| \le C |x - y|^2$ và $|n(x) - n(y)| \le C |x - y|$ với $x, y \in \Gamma$.
3. Hàm $F(t, s) = \gamma(t) + s \, n(t)$ là đơn ánh với $t \in [0, 2\pi)$ và $|s| < \varepsilon_0$, và các giá trị của hàm tạo thành một tập mở chứa $\Gamma$. Hàm ngược có các đạo hàm liên tục, trong đó $t$ được lấy theo môđun $2\pi$. Với một trong hai chiều của $\gamma$, ta có $F(t, s) \in \Omega$ khi $s < 0$ và $F(t, s) \in \Omega'$ khi $s > 0$, với mọi $t$.
4. Nếu $x = F(t, s)$ với $|s| < \varepsilon_0$, thì $\gamma(t)$ là điểm duy nhất của $\Gamma$ có khoảng cách nhỏ nhất đến $x$, và khoảng cách này bằng $|s|$.
5. Với $0 < |s| < \varepsilon_0$, [đường song song]{.idx} $\Gamma_s$ gồm các điểm $F(t, s)$ là một đường cong kín đơn lớp $C^1$. Pháp tuyến đơn vị của đường này tại $F(t, s)$ là $n(t)$, và phần tử độ dài của nó là $(1 + s \kappa(t)) \, ds(t)$. Nếu $s < 0$, miền trong $\Omega_s$ của $\Gamma_s$ là $\Omega$ bỏ đi các điểm $F(t, \sigma)$ có $s \le \sigma < 0$. Nếu $s > 0$, miền $\Omega_s$ là $\Omega$ thêm vào các điểm $F(t, \sigma)$ có $0 \le \sigma < s$.
:::

::: proof
*Phần 1.* Tỉ số $\frac{\gamma(t) - \gamma(\tau)}{t - \tau} = \int_0^1 \gamma'(\tau + \sigma (t - \tau)) \, d\sigma$ là một hàm liên tục của $(t, \tau)$ với $|t - \tau| \le \pi$, và có giá trị $\gamma'(t)$ khi $t = \tau$. Tỉ số này không bao giờ bằng 0, và không đổi khi ta cộng $2\pi$ vào cả hai biến cùng một lúc. Vậy môđun của tỉ số có một giá trị nhỏ nhất dương và một giá trị lớn nhất hữu hạn.

*Phần 2.* Cho $x = \gamma(t)$ và $y = \gamma(\tau)$ với $|t - \tau| \le \pi$. Theo công thức Taylor, $\gamma(t) - \gamma(\tau) - \gamma'(\tau)(t - \tau)$ có môđun không vượt quá $\frac12 \max |\gamma''| \, |t - \tau|^2$, và $\gamma'(\tau) \cdot n(\tau) = 0$. Từ đó và từ phần 1, ta được cận thứ nhất. Cận thứ hai suy ra từ $|n(t) - n(\tau)| \le \max |n'| \, |t - \tau|$ và phần 1. Ta lấy $C$ đủ lớn để mọi cận này đều đúng.

*Phần 3.* Hàm $n$ thuộc lớp $C^1$, nên $F$ cũng thuộc lớp $C^1$. Theo @eq:layr-curvature,
$$ \partial_t F = (1 + s \kappa(t)) \, \gamma'(t) , \qquad \partial_s F = n(t) . $$ {#eq:layr-tube-derivative}
Cho $|s| \max |\kappa| < 1$. Khi đó hai vectơ này độc lập tuyến tính. Vậy theo @thm:inverse-function, ở gần mỗi điểm, $F$ là đơn ánh, các giá trị của $F$ lấp đầy một lân cận, và hàm ngược ở đó thuộc lớp $C^1$. Ta chỉ ra rằng $F$ là đơn ánh trên tập các điểm có $|s|$ đủ nhỏ. Nếu không như vậy, thì có $s_j, s_j' \to 0$ và $t_j, t_j' \in [0, 2\pi)$ với $F(t_j, s_j) = F(t_j', s_j')$ và $(t_j, s_j) \ne (t_j', s_j')$. Với một dãy con, $t_j \to t$ và $t_j' \to t'$ trong $[0, 2\pi]$, và khi đó $\gamma(t) = \gamma(t')$. Vậy $t = t'$ theo môđun $2\pi$, và với $j$ lớn, điều này mâu thuẫn với việc $F$ là đơn ánh ở gần $(t, 0)$.

Vậy $F$ là đơn ánh với $|s| < \varepsilon_0$, với một số $\varepsilon_0$ nào đó. Các điểm có $s < 0$ tạo thành một tập liên thông $A$, là ảnh của một hình chữ nhật, và các điểm có $s > 0$ cũng vậy, tạo thành một tập $A'$. Cả hai tập đều không cắt $\Gamma$, nên mỗi tập là tập con của $\Omega$ hoặc của $\Omega'$. Các điểm của $\Gamma$ là điểm biên của $\Omega$ và của $\Omega'$, và các giá trị của $F$ lấp đầy một lân cận của $\Gamma$. Vậy trong hai tập $A, A'$, một tập là tập con của $\Omega$ và tập kia là tập con của $\Omega'$. Nếu ta đổi chiều của $\gamma$, thì $n$ đổi dấu và hai tập đổi chỗ cho nhau.

*Phần 4.* Vì $\Gamma$ compact, có một điểm $\gamma(t')$ của $\Gamma$ gần $x$ nhất. Khoảng cách từ điểm này đến $x$ không vượt quá $|s| < \varepsilon_0$. Đạo hàm của $|x - \gamma|^2$ bằng 0 tại $t'$, nên $x - \gamma(t')$ trực giao với $\gamma'(t')$. Do đó $x = F(t', s')$, trong đó $|s'|$ là khoảng cách. Theo phần 3, $t' = t$ và $s' = s$.

*Phần 5.* Theo @eq:layr-tube-derivative, đạo hàm của $t \mapsto F(t, s)$ là một bội dương của $\gamma'(t)$. Vậy $\Gamma_s$ là một đường cong kín đơn lớp $C^1$ có vectơ tiếp tuyến $T(t)$ và có phần tử độ dài đã nêu. Cho $s < 0$, gọi $\Omega_s$ là tập trong bổ đề, và gọi $W_s$ là hợp của $\Omega'$, $\Gamma$ và các điểm $F(t, \sigma)$ có $s < \sigma < 0$. Khi đó mặt phẳng bỏ đi $\Gamma_s$ là hợp của hai tập rời nhau $\Omega_s$ và $W_s$. Tập $W_s$ mở, vì tập này là hợp của $\Omega'$ và các điểm $F(t, \sigma)$ có $s < \sigma < \varepsilon_0$. Hai tập này liên thông và có điểm chung, nên $W_s$ liên thông. Phần bù của $\Omega_s$ là hợp của $\Omega' \cup \Gamma$, một tập đóng, và tập compact gồm các điểm $F(t, \sigma)$ có $s \le \sigma \le 0$. Vậy $\Omega_s$ mở. Theo @thm:jordan-curve, mặt phẳng bỏ đi $\Gamma_s$ có đúng hai thành phần liên thông. Một thành phần là $W_s$, và thành phần này không bị chặn. Vậy thành phần kia, tức miền trong, là $\Omega_s$. Các điểm $F(t, s + \delta)$ với $\delta > 0$ nhỏ không thuộc $\Omega_s$, nên $n(t)$ hướng ra ngoài $\Omega_s$. Chứng minh cho $s > 0$ cũng như vậy, trong đó $\Omega$ và $\Omega'$ đổi chỗ cho nhau.
:::

@fig:layr-parallel cho thấy vì sao $s$ phải nhỏ. Trên elip có các bán trục 2 và 1, độ cong lớn nhất là $\frac{a}{b^2} = 2$, tại hai đầu của trục dài. Với $s < -\frac12$, thừa số $1 + s\kappa$ âm ở hai chỗ ấy, và đường cong $\Gamma_s$ tự cắt.

::: figure fig:layr-parallel {fig=n24-layr-parallel width=0.8}
Elip có các bán trục 2 và 1 và các đường song song với elip này ứng với $s = .3$, $s = -.3$ và $s = -.8$. Mỗi đoạn thẳng ngắn vuông góc với tất cả các đường này. Đường cong ứng với $s = -.8$ có bốn điểm nhọn và tự cắt.
:::

Có hai hệ quả được dùng trong mọi mục của chương này. Hệ quả thứ nhất là một công thức có thông lượng. Cho $G$ là một trường thuộc lớp $C^1$ trên một tập mở chứa $\Gamma_s$ và miền trong $\Omega_s$ của đường này. Theo @prop:green-flux-form và phần 5,
$$ \int_{\Omega_s} \operatorname{div} G \, dx = \int_\Gamma G(y + s \, n(y)) \cdot n(y) \, (1 + s \kappa(y)) \, ds(y) . $$ {#eq:layr-flux}
Mọi đường song song đều mang tham số của $\Gamma$, nên đây là một tích phân trên đường cong cố định $\Gamma$. Hệ quả thứ hai là một bất đẳng thức. Cho $x \in \mathbb{R}^2$, gọi $x_0$ là một điểm của $\Gamma$ có khoảng cách nhỏ nhất đến $x$, và cho $y \in \Gamma$. Khi đó $|x - x_0| \le |x - y|$, và do đó
$$ |x_0 - y| \le |x_0 - x| + |x - y| \le 2 \, |x - y| . $$ {#eq:layr-near}

## Nghiệm cơ bản

Một điện tích đơn vị đặt tại điểm 0 của mặt phẳng có thế vị
$$ \Phi(x) = \frac{1}{2\pi} \log \frac{1}{|x|} , \qquad x \ne 0 . $$ {#eq:layr-phi}
Hàm này được gọi là [nghiệm cơ bản]{.idx} của phương trình Laplace. Ta có $\nabla \Phi(x) = - \frac{x}{2\pi |x|^2}$, và $\Phi$ điều hòa với $x \ne 0$. Với $x \ne y$ và một vectơ đơn vị $n(y)$, quy tắc dây chuyền cho
$$ \frac{\partial \Phi(x - y)}{\partial n(y)} = - \nabla \Phi(x - y) \cdot n(y) = \frac{(x - y) \cdot n(y)}{2\pi |x - y|^2} . $$ {#eq:layr-dipole}
Đây là nhân @eq:layr-opening-kernel. Nhân này là thế vị của hai điện tích trái dấu ở gần nhau theo hướng của $n(y)$.

::: remark rem:layr-signs (Dấu)
Với cách chọn dấu này, $\Phi$ lớn và dương ở gần điện tích, và thông lượng của $\nabla \Phi$ đi ra khỏi một đường tròn quanh 0 bằng $-1$. Pháp tuyến $n$ hướng ra ngoài $\Omega$, kể cả khi ta làm việc ở miền ngoài. Một số sách chọn dấu ngược lại cho $\Phi$ hoặc cho $n$. Khi đó các số hạng $\pm \frac12 \varphi$ trong các mục tiếp theo đổi dấu. N8 và N9 dùng dấu của chương này, với $-\Delta\Phi = \delta$. N7 dùng nghiệm cơ bản của $\Delta$, tức là $-\Phi$.
:::

## Công thức biểu diễn

Trên $\Gamma$, đạo hàm theo pháp tuyến của một hàm điều hòa thường chỉ tồn tại dưới dạng một giới hạn từ một phía. Ta cần một tên gọi cho trường hợp tốt.

::: definition def:layr-normal-derivative (Đạo hàm theo pháp tuyến từ một phía) {lean="none: thư viện không có đường cong kín lớp C^2 và không có giới hạn tại biên dọc theo pháp tuyến của chúng"}
Cho $v$ điều hòa trong $\Omega$. Hàm $v$ có [đạo hàm theo pháp tuyến]{.idx} $g$ từ phía trong nếu $v$ có một mở rộng liên tục lên $\Omega \cup \Gamma$ và
$$ \lim_{s \to 0, \, s < 0} \; n(y) \cdot \nabla v(y + s \, n(y)) = g(y) \qquad \text{đều theo } y \in \Gamma . $$ {#eq:layr-normal-derivative}
Ta viết $\partial_n^{\mathrm{in}} v = g$. Nếu $v$ điều hòa trong $\Omega'$ và có một mở rộng liên tục lên $\Omega' \cup \Gamma$, và giới hạn với $s > 0$ tồn tại đều theo $y$, thì giới hạn ấy là đạo hàm theo pháp tuyến từ phía ngoài, $\partial_n^{\mathrm{ex}} v$. Pháp tuyến là như nhau trong cả hai trường hợp.
:::

Hàm $g$ liên tục, vì $g$ là giới hạn đều của các hàm liên tục. Nếu $v$ và $\nabla v$ có các mở rộng liên tục đến $\Gamma$, thì $\partial_n^{\mathrm{in}} v = n \cdot \nabla v$. Trong trường hợp này, ta nói rằng $v$ thuộc lớp $C^1$ đến tận $\Gamma$.

::: theorem thm:layr-representation (Biểu diễn Green) {lean="none: thư viện không có công thức Green cho một miền có biên là một đường cong kín"}
Cho $u$ điều hòa trong $\Omega$ và có đạo hàm theo pháp tuyến $\partial_n u = \partial_n^{\mathrm{in}} u$ từ phía trong. Khi đó
$$ \int_\Gamma \Big( \Phi(x - y) \, \partial_n u(y) - u(y) \, \frac{\partial \Phi(x - y)}{\partial n(y)} \Big) \, ds(y) = \begin{cases} u(x) & \text{với } x \in \Omega , \\ 0 & \text{với } x \in \Omega' . \end{cases} $$ {#eq:layr-representation}
Hơn nữa, $\int_\Gamma \partial_n u \, ds = 0$.
:::

::: proof
Với $x$ cố định, đặt $G(y) = \Phi(x - y) \, \nabla u(y) - u(y) \, \nabla_y \Phi(x - y)$. Cả $u$ và $y \mapsto \Phi(x - y)$ đều điều hòa với $y \in \Omega$, $y \neq x$. Vậy với các $y$ này, $\operatorname{div} G = \Phi \Delta u - u \Delta \Phi = 0$.

*Bên ngoài.* Cho $x \in \Omega'$ và $s < 0$. Trường $G$ thuộc lớp $C^1$ trên $\Omega$, và $\Omega$ chứa $\Gamma_s$ và $\Omega_s$. Vậy vế phải của @eq:layr-flux bằng 0. Khi $s \to 0$, theo giả thiết, hàm $u(y + s \, n(y))$ và thành phần pháp tuyến của $\nabla u(y + s \, n(y))$ hội tụ đều theo $y$. Các hàm $\Phi(x - y - s \, n(y))$ và các gradient của chúng cũng hội tụ đều, vì $x \notin \Gamma$. Giới hạn là @eq:layr-representation với giá trị 0.

*Bên trong.* Cho $x \in \Omega$ và lấy $r$ đủ nhỏ để hình tròn đóng bán kính $r$ quanh $x$ là tập con của $\Omega$. Với $|s|$ nhỏ, hình tròn này là tập con của $\Omega_s$. Ta dùng @prop:green-flux-form cho $\Omega_s$ bỏ đi hình tròn ấy. Kết quả này nói rằng thông lượng của $G$ qua $\Gamma_s$ bằng thông lượng của $G$ đi ra khỏi đường tròn $|y - x| = r$. Trên đường tròn, pháp tuyến là $\frac{y - x}{r}$. Ở đó $\Phi(x - y) = \frac{1}{2\pi} \log \frac1r$ là hằng số, và $\nabla_y \Phi(x - y) \cdot \frac{y - x}{r} = - \frac{1}{2\pi r}$. Vậy thông lượng bằng
$$ \frac{1}{2\pi} \log \frac1r \int_{|y - x| = r} \nabla u \cdot \frac{y - x}{r} \, ds(y) + \frac{1}{2\pi r} \int_{|y - x| = r} u(y) \, ds(y) = 0 + u(x) . $$
Tích phân thứ nhất bằng 0, theo @prop:green-flux-form cho hình tròn, vì $\operatorname{div} \nabla u = 0$, còn số hạng thứ hai bằng $u(x)$, theo @thm:harm-mean-value. Giới hạn $s \to 0$ được lấy như ở trên.

Khẳng định cuối cùng suy ra theo cùng cách từ @eq:layr-flux với trường $\nabla u$.
:::

Công thức chứa cả $u$ lẫn $\partial_n u$ trên $\Gamma$. Nhưng ta không thể chọn cả hai. Theo @cor:harm-uniqueness, các giá trị của $u$ trên $\Gamma$ xác định $u$ trong $\Omega$, nên chúng xác định $\partial_n u$. Vậy công thức này không giải một bài toán biên. Công thức cho ta biết nên dùng những hàm nào: các tích phân trên $\Gamma$ với $\Phi$ và với đạo hàm theo pháp tuyến của $\Phi$.

## Bổ đề Gauss

Với $u = 1$, công thức biểu diễn là một khẳng định chỉ về đường cong. Khẳng định này còn có trường hợp thứ ba.

::: lemma lem:layr-gauss (Gauss) {lean="none: thư viện không có định lý đường cong Jordan và không có thông lượng qua một đường cong kín"}
$$ \int_\Gamma \frac{\partial \Phi(x - y)}{\partial n(y)} \, ds(y) = \begin{cases} -1 & \text{với } x \in \Omega , \\ -\frac12 & \text{với } x \in \Gamma , \\ 0 & \text{với } x \in \Omega' . \end{cases} $$ {#eq:layr-gauss}
Với $x \in \Gamma$, hàm dưới dấu tích phân bị chặn, và đây là một tích phân thông thường.
:::

::: proof
Trường hợp thứ nhất và trường hợp thứ ba là @thm:layr-representation với $u = 1$. Cho $x \in \Gamma$. Theo phần 2 của @lem:layr-tube, hàm dưới dấu tích phân bị chặn bởi $\frac{C}{2\pi}$. Ta khử điểm kỳ dị của $\nabla_y \Phi(x - y) = - \frac{y - x}{2\pi |y - x|^2}$ bằng một thừa số. Cho $\chi \colon [0, \infty) \to [0, 1]$ thuộc lớp $C^1$ với $\chi = 0$ trên $[0, \frac12]$ và $\chi = 1$ trên $[1, \infty)$, và đặt
$$ G_r(y) = \chi \Big( \frac{|y - x|}{r} \Big) \, \nabla_y \Phi(x - y) , \qquad r > 0 . $$
Trường này thuộc lớp $C^1$ trên cả mặt phẳng. Ta dùng @eq:layr-flux cho trường này với $s < 0$ rồi cho $s \to 0$. Các tập $\Omega_s$ tăng tới $\Omega$, nên
$$ \int_\Gamma \chi \Big( \frac{|y - x|}{r} \Big) \frac{\partial \Phi(x - y)}{\partial n(y)} \, ds(y) = \int_\Omega \operatorname{div} G_r \, dy . $$
Vì $\Phi$ điều hòa, $\operatorname{div} G_r = \nabla \big( \chi(|y - x|/r) \big) \cdot \nabla_y \Phi(x - y) = - \frac{1}{2\pi \rho r} \, \chi'(\rho/r)$ với $\rho = |y - x|$. Gọi $a(\rho)$ là độ đo của tập các góc $\theta \in [0, 2\pi)$ sao cho $x + \rho (\cos \theta, \sin \theta) \in \Omega$. Trong tọa độ cực quanh $x$ (@thm:cvar-polar), vế phải là
$$ - \int_{r/2}^r \frac{a(\rho)}{2\pi} \, \chi' \Big( \frac{\rho}{r} \Big) \frac{d\rho}{r} = - \int_{1/2}^1 \frac{a(r \sigma)}{2\pi} \, \chi'(\sigma) \, d\sigma . $$ {#eq:layr-gauss-angle}
Ta chỉ ra rằng $a(\rho) \to \pi$ khi $\rho \to 0$. Cho $0 < \varepsilon < \varepsilon_0$. Theo phần 4 của @lem:layr-tube, khoảng cách từ $x - \varepsilon \, n(x)$ đến $\Gamma$ bằng $\varepsilon$. Vậy hình tròn mở bán kính $\varepsilon$ quanh điểm này không cắt $\Gamma$, và hình tròn ấy là tập con của $\Omega$. Tương tự, hình tròn quanh $x + \varepsilon \, n(x)$ là tập con của $\Omega'$. Một điểm $x + \rho \omega$ với $|\omega| = 1$ thuộc hình tròn thứ nhất nếu $\omega \cdot n(x) < - \frac{\rho}{2\varepsilon}$, và thuộc hình tròn thứ hai nếu $\omega \cdot n(x) > \frac{\rho}{2\varepsilon}$. Góc của các hướng $\omega$ còn lại lấp đầy một tập có độ đo tiến tới 0. Vậy $a(\rho) \to \pi$.

Khi $r \to 0$, vế phải của @eq:layr-gauss-angle tiến tới $- \frac12 \int_{1/2}^1 \chi'(\sigma) \, d\sigma = - \frac12$. Ở vế trái, thừa số $\chi$ tiến tới 1 tại mỗi $y \neq x$, và hàm dưới dấu tích phân bị chặn. Vậy vế trái tiến tới tích phân của bổ đề.
:::

Ba giá trị này có một hình ảnh đơn giản. Gọi $\theta$ là góc của vectơ $y - x$ với một hướng cố định, xem như một hàm liên tục của $t$ khi $y = \gamma(t)$ chạy trên một cung không chứa $x$. Đạo hàm của góc này là
$$ \theta'(t) = \frac{(y_1 - x_1) \, y_2'(t) - (y_2 - x_2) \, y_1'(t)}{|y - x|^2} = \frac{(y - x) \cdot n(y)}{|y - x|^2} \, |\gamma'(t)| , $$ {#eq:layr-angle}
vì $n \, |\gamma'| = (y_2', - y_1')$. Vậy tích phân của $\frac{\partial \Phi(x - y)}{\partial n(y)}$ trên một cung bằng $- \frac{1}{2\pi}$ nhân với góc nhìn cung ấy từ điểm $x$. Phần nào của cung được nhìn từ phía ngoài của nó thì được tính với dấu âm. Từ một điểm bên trong, góc nhìn cả đường cong là $2\pi$. Từ một điểm trên đường cong, góc nhìn là góc giữa hai hướng của tiếp tuyến, tức là $\pi$. Từ bên ngoài, các phần triệt tiêu nhau (@fig:layr-angle).

::: figure fig:layr-angle {fig=n24-layr-angle width=0.98}
Cùng một cung của một đường tròn được nhìn từ một điểm bên trong, từ một điểm trên đường tròn và từ một điểm bên ngoài. Góc nhìn lần lượt là $100^\circ$, $50^\circ$ và $27.4^\circ$. Cả đường tròn cho các góc $2\pi$, $\pi$ và $0$, trong đó phần được nhìn từ phía ngoài của nó được tính với dấu âm.
:::

::: check chk:layr-green
1. Cho $\Omega$ là hình tròn đơn vị, và cho $u(x) = x_1$. Các hàm $\partial_n u$ và $u$ trên $\Gamma$ là gì? Tính hai vế của @eq:layr-representation tại $x = 0$.
2. Cho $u$ điều hòa trong $\Omega$ và thuộc lớp $C^1$ đến tận $\Gamma$. Đạo hàm $\partial_n u$ có thể dương tại mọi điểm của $\Gamma$ hay không?
3. Một đường cong có một điểm gãy tại $x$, và ở gần $x$, miền $\Omega$ lấp đầy góc $\alpha$ thay cho góc $\pi$. Giá trị nào thay cho $-\frac12$ trong bổ đề Gauss?
:::
