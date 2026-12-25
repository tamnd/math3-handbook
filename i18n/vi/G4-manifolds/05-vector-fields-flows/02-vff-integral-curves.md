---
title: Đường cong tích phân
source: content/G4-manifolds/05-vector-fields-flows/02-vff-integral-curves.md
source_hash: "d26d2b23"
translator: agent
reviewed_by: ""
---

Một đường dòng của một trường trong $\mathbb{R}^n$ là một đường cong có vận tốc tại mỗi điểm của nó bằng trường tại điểm đó (@def:flow-line). Định nghĩa này dùng được nguyên vẹn trên một đa tạp, với vận tốc của @def:tgt-velocity.

::: definition def:vff-integral-curve (Đường cong tích phân)
Cho $X$ là một trường vectơ trơn trên $M$. Một **đường cong tích phân** của $X$ là một đường cong trơn $\gamma \colon J \to M$ trên một khoảng mở $J \subseteq \mathbb{R}$ sao cho
$$ \gamma'(t) = X_{\gamma(t)} \qquad \text{với mọi } t \in J . $$ {#eq:vff-integral-curve}
Nếu $0 \in J$, điểm $\gamma(0)$ là điểm xuất phát của nó.
:::

::: lean def:vff-integral-curve
:::

Trong một bản đồ $(U, (x^i))$, viết $\hat{\gamma}^i = x^i \circ \gamma$ cho các tọa độ của đường cong và $\hat{X}^i = X^i \circ \varphi^{-1}$ cho các thành phần của trường như các hàm trên $\varphi(U)$. Theo @def:tgt-velocity, $\gamma'(t) = \sum_i (\hat{\gamma}^i)'(t) \, \partial/\partial x^i$. Vậy chừng nào đường cong còn nằm trong $U$, @eq:vff-integral-curve là hệ phương trình vi phân
$$ (\hat{\gamma}^i)'(t) = \hat{X}^i\big( \hat{\gamma}^1(t), \dots, \hat{\gamma}^n(t) \big) , \qquad i = 1, \dots, n . $$ {#eq:vff-ode}
Một đường cong tích phân có điểm xuất phát $p$ là một nghiệm của bài toán giá trị ban đầu của @eq:vff-ode với $\hat{\gamma}(0) = \varphi(p)$, theo nghĩa của N1 (@def:solution-ivp).

::: example ex:vff-latitude (Các vĩ tuyến)
Các đường cong tích phân của trường quay $Z = (-y, x, 0)$ của @ex:vff-sphere-rotation là các vĩ tuyến. Với một điểm $p = (r\cos\alpha, r\sin\alpha, z_0)$ của $S^2$ với $r \ge 0$, đường cong
$$ \gamma(t) = \big( r\cos(\alpha + t), \ r\sin(\alpha + t), \ z_0 \big) $$
nằm trên $S^2$ và có vận tốc $(-r\sin(\alpha + t), r\cos(\alpha + t), 0) = Z_{\gamma(t)}$. Vận tốc của nó như một đường cong trong $S^2$ chính là vận tốc của nó trong $\mathbb{R}^3$, theo @prop:sie-tangent-subspace. Tại hai cực $r = 0$, và đường cong tích phân là hằng, như tại mọi không điểm của một trường. Hình (a) của @fig:vff-sphere-rotation vẽ trường dọc theo năm vĩ tuyến.
:::

::: figure fig:vff-sphere-rotation {fig=g4-vff-sphere-rotation width=1.0}
(a) Trường quay $(-y, x, 0)$ trên $S^2$ dọc theo năm vĩ tuyến, là các đường cong tích phân của nó. Hai cực là các không điểm của trường. (b) Dòng của trường này tại thời điểm $\pi/3$ dời một hình vuông nhỏ của mặt cầu dọc theo các vĩ tuyến. Nó là phép quay một góc $\pi/3$ quanh trục $z$.
:::

## Tồn tại và duy nhất

Các định lý của N3 cho các nghiệm của @eq:vff-ode. Chúng cần một điều kiện Lipschitz trên toàn $\mathbb{R}^n$, nên trước hết ta cắt trường.

::: lemma lem:vff-cutoff (Cắt một trường) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $F \colon W \to \mathbb{R}^n$ trơn trên một tập mở $W \subseteq \mathbb{R}^n$, và cho $\bar{B}$ là một quả cầu đóng trong $W$. Có một ánh xạ trơn $\tilde{F} \colon \mathbb{R}^n \to \mathbb{R}^n$ bằng $F$ trên $\bar{B}$, triệt tiêu bên ngoài một tập con compact của $W$, và là [[lipschitz-map|ánh xạ Lipschitz]] trên $\mathbb{R}^n$.
:::

::: proof
Lấy một quả cầu đóng lớn hơn $\bar{B}'$ trong $W$ có cùng tâm, và một hàm trơn $\beta$ bằng $1$ trên $\bar{B}$ và bằng $0$ bên ngoài $\bar{B}'$, như trong chứng minh của @lem:tgt-bump. Đặt $\tilde{F} = \beta F$ trên $W$ và $\tilde{F} = 0$ bên ngoài $W$. Đạo hàm của nó liên tục và triệt tiêu bên ngoài $\bar{B}'$, nên nó bị chặn bởi một số $L$ nào đó. Theo bất đẳng thức giá trị trung bình của N2, $|\tilde{F}(\mathbf{x}) - \tilde{F}(\mathbf{y})| \le L |\mathbf{x} - \mathbf{y}|$.
:::

::: theorem thm:vff-integral-curves (Đường cong tích phân)
Cho $X$ là một trường vectơ trơn trên $M$ và $p \in M$.

1. Có một $\varepsilon > 0$ và một đường cong tích phân $\gamma \colon (-\varepsilon, \varepsilon) \to M$ của $X$ với $\gamma(0) = p$.
2. Hai đường cong tích phân của $X$ trùng nhau tại một thời điểm thì trùng nhau trên phần giao của các miền xác định của chúng.
3. Có đúng một đường cong tích phân $\gamma_p \colon J_p \to M$ với $\gamma_p(0) = p$ mà miền xác định $J_p$ của nó chứa miền xác định của mọi đường cong tích phân xuất phát tại $p$. Mỗi đường cong như vậy là một thu hẹp của $\gamma_p$.
:::

::: proof
1. Lấy một bản đồ $(U, \varphi)$ tại $p$ và một quả cầu đóng $\bar{B}$ tâm $\varphi(p)$ trong $\varphi(U)$. Cắt trường $\hat{X} = (\hat{X}^1, \dots, \hat{X}^n)$ theo @lem:vff-cutoff, được một ánh xạ Lipschitz $\tilde{X}$ bằng $\hat{X}$ trên $\bar{B}$. Theo @thm:cmap-picard-lindelof trên $[0, 1]$, và trên $[-1, 0]$ sau phép thế $t \mapsto -t$, bài toán $\mathbf{y}' = \tilde{X}(\mathbf{y})$, $\mathbf{y}(0) = \varphi(p)$, có một nghiệm trên $[-1, 1]$. Nghiệm này liên tục, nên nó nằm trong quả cầu mở $B$ khi $|t| < \varepsilon$, với một $\varepsilon > 0$ nào đó. Ở đó nó là nghiệm của @eq:vff-ode. Nghiệm thuộc lớp $C^1$, nên $\hat{X}(\mathbf{y}(t))$ thuộc lớp $C^1$, nên $\mathbf{y}$ thuộc lớp $C^2$, và cứ thế: $\mathbf{y}$ trơn. Đường cong $\gamma = \varphi^{-1} \circ \mathbf{y}$ là đường cong tích phân cần tìm.
2. Cho $\gamma_1$ và $\gamma_2$ là các đường cong tích phân trên $J_1$ và $J_2$ trùng nhau tại thời điểm $t_0$. Cho $S$ là tập các $t \in J_1 \cap J_2$ với $\gamma_1(t) = \gamma_2(t)$. Nó chứa $t_0$. Nó đóng trong $J_1 \cap J_2$, vì $M$ Hausdorff. Nó mở: nếu $\gamma_1(t_1) = \gamma_2(t_1) = q$, lấy một bản đồ tại $q$ và một trường đã cắt $\tilde{X}$ như trong mục 1. Gần $t_1$, cả hai đường cong nằm trong quả cầu mà trên đó $\tilde{X} = \hat{X}$, nên cả hai đều là nghiệm của $\mathbf{y}' = \tilde{X}(\mathbf{y})$ với cùng giá trị tại $t_1$. Tính duy nhất trong @thm:cmap-picard-lindelof cho $\gamma_1 = \gamma_2$ gần $t_1$. Khoảng $J_1 \cap J_2$ liên thông, nên $S = J_1 \cap J_2$.
3. Cho $J_p$ là hợp của các miền xác định của mọi đường cong tích phân xuất phát tại $p$. Nó là một khoảng mở, vì là hợp của các khoảng mở chứa $0$. Với $t \in J_p$, đặt $\gamma_p(t) = \gamma(t)$ với một đường cong $\gamma$ bất kỳ như vậy có miền xác định chứa $t$. Theo mục 2, giá trị này không phụ thuộc vào cách chọn $\gamma$. Gần mỗi $t$, $\gamma_p$ trùng với một đường cong tích phân, nên nó là một đường cong tích phân.
:::

::: lean thm:vff-integral-curves
:::

Đường cong $\gamma_p$ là **đường cong tích phân cực đại** của $X$ xuất phát tại $p$. Cực đại nghĩa là nó không thể được kéo dài thành một đường cong tích phân trên một khoảng lớn hơn. Trong N2, một đường dòng chỉ cần thuộc lớp $C^1$, nhưng theo lập luận của mục 1, các đường dòng của một trường trơn là trơn.

## Dòng tuyến tính trên xuyến

Trên mặt xuyến, các đường cong tích phân của một trường hằng là các đường thẳng trong các bản đồ góc. Dáng điệu của chúng phụ thuộc vào hệ số góc, như trong @fig:vff-kronecker.

::: proposition prop:vff-kronecker (Dòng Kronecker) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $\alpha \in \mathbb{R}$, và cho $X = \partial/\partial u + \alpha \, \partial/\partial v$ trên mặt xuyến $T^2$ của @eq:smf-torus. Đường cong tích phân cực đại đi qua $\mathbf{x}(u_0, v_0)$ là
$$ \gamma(t) = \mathbf{x}(u_0 + t, \ v_0 + \alpha t) , \qquad t \in \mathbb{R} . $$ {#eq:vff-kronecker}

1. Nếu $\alpha = a/b$ với các số nguyên $a$ và $b > 0$, thì $\gamma(t + 2\pi b) = \gamma(t)$ với mọi $t$, và ảnh của $\gamma$ là một đường cong đóng.
2. Nếu $\alpha$ vô tỉ, thì $\gamma$ là đơn ánh, và ảnh của nó trù mật trong $T^2$.
:::

::: proof
Trong một bản đồ góc chứa $(u_0 + t, v_0 + \alpha t)$, đường cong có các tọa độ $u_0 + t$ và $v_0 + \alpha t$, với các đạo hàm $1$ và $\alpha$, chính là các thành phần của $X$. Vậy $\gamma$ là một đường cong tích phân, xác định trên toàn $\mathbb{R}$, và nó là cực đại.

1. Tại thời điểm $t + 2\pi b$, các góc đã tăng thêm $2\pi b$ và $2\pi a$, và $\mathbf{x}$ tuần hoàn với chu kỳ $2\pi$ theo mỗi góc.
2. Mặt xuyến tròn xoay vi phôi với $S^1 \times S^1 \subseteq \mathbb{C}^2$ qua $\mathbf{x}(u, v) \mapsto (e^{iu}, e^{iv})$. Qua ánh xạ này, $\gamma(2\pi s)$ trở thành $(e^{iu_0} e^{2\pi i s}, e^{iv_0} e^{2\pi i \alpha s})$. Đây là đường thẳng trù mật của @prop:sie-dense-line, nhân với điểm cố định $(e^{iu_0}, e^{iv_0})$. Phép nhân với một điểm cố định là một đồng phôi của $S^1 \times S^1$, nên nó giữ nguyên cả hai tính chất.
:::

Một dòng loại này là một **dòng Kronecker**, hay một **dòng tuyến tính trên xuyến**. Với $\alpha = 2/3$, đường cong khép lại sau khi $u$ quay ba vòng và $v$ quay hai vòng. Với $\alpha = \sqrt{2}$, nó không bao giờ khép lại, và khi $t$ tăng, nó đi tới gần mọi điểm của mặt xuyến.

::: figure fig:vff-kronecker {fig=g4-vff-kronecker width=1.0}
Các đường cong tích phân của $\partial/\partial u + \alpha \, \partial/\partial v$ trên mặt xuyến với các bán kính $2$ và $0.75$. (a) $\alpha = 2/3$, với $0 \le t \le 6\pi$: đường cong khép lại. (b) $\alpha = \sqrt{2}$, với $0 \le t \le 60$: đường cong không khép lại, và các vòng của nó trải khắp mặt.
:::

## Các đường cong thoát ra

Một đường cong tích phân không nhất thiết sống mãi mãi. Trên $M = \mathbb{R}$, lấy trường $X = x^2 \, \partial/\partial x$. Các đường cong tích phân của nó là nghiệm của $x' = x^2$. Với $x_0 \ne 0$, nghiệm với $x(0) = x_0$ là
$$ x(t) = \frac{x_0}{1 - x_0 t} , $$ {#eq:vff-escape}
vì đạo hàm của nó là $x_0^2/(1 - x_0 t)^2 = x(t)^2$. Với $x_0 > 0$, nó sống trên $(-\infty, 1/x_0)$, và $x(t) \to \infty$ khi $t \to 1/x_0$. Nó không thể được kéo dài qua $1/x_0$, vì nó không bị chặn gần thời điểm đó. Với $x_0 < 0$, nó sống trên $(1/x_0, \infty)$, và với $x_0 = 0$, nó là đường cong hằng trên $\mathbb{R}$. @fig:vff-escape vẽ các đường cong này.

::: figure fig:vff-escape {fig=g4-vff-escape width=0.7}
Các đường cong tích phân cực đại $x(t) = x_0/(1 - x_0 t)$ của $x^2 \, \partial/\partial x$ trên $\mathbb{R}$, với $x_0 = -2, -1, -\frac12, 0, \frac12, 1, 2$. Các đường cong với $x_0 > 0$ ra tới vô cùng tại các thời điểm $t = 1/x_0$, được vẽ bằng nét đứt. Các đường cong với $x_0 < 0$ đi từ $-\infty$ tại $t = 1/x_0 < 0$ và dần tới $0$.
:::

Trường $x^2 \, \partial/\partial x$ trơn trên toàn $\mathbb{R}$, nhưng nó tăng nhanh tới mức các đường cong của nó rời khỏi mọi tập bị chặn trong thời gian hữu hạn. Đa tạp $\mathbb{R}$ không compact, và @sec:vff-complete cho thấy đây chính là lý do.

::: check chk:vff-integral-curves
1. Tìm các đường cong tích phân của $\partial/\partial x + y \, \partial/\partial y$ trên $\mathbb{R}^2$.
2. Ảnh của đường cong @eq:vff-kronecker với $\alpha = -3/4$ có đóng không? Sau thời gian bao lâu nó quay về điểm xuất phát?
3. Trên $\mathbb{R}$, tìm đường cong tích phân cực đại của $x^2 \, \partial/\partial x$ đi qua $x_0 = -1$, và miền xác định của nó.
:::
