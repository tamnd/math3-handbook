---
title: Định lý đổi biến
source: content/N2-multivariable-calculus/11-change-of-variables/02-cov-theorem.md
source_hash: "98ebccc2"
translator: agent
reviewed_by: ""
---

Một ánh xạ không tuyến tính kéo giãn các phần khác nhau của không gian theo những mức khác nhau. Nhưng gần một điểm $\mathbf{c}$, một ánh xạ $\boldsymbol{\Phi}$ thuộc lớp $C^1$ gần với xấp xỉ afin của nó $\mathbf{u} \mapsto \boldsymbol{\Phi}(\mathbf{c}) + J_{\boldsymbol{\Phi}}(\mathbf{c})(\mathbf{u} - \mathbf{c})$, và theo @thm:linear-change-volume ánh xạ afin này nhân thể tích với $|\det J_{\boldsymbol{\Phi}}(\mathbf{c})|$. Vậy một hình lập phương nhỏ gần $\mathbf{c}$ biến thành một tập cong nhỏ có thể tích xấp xỉ $|\det J_{\boldsymbol{\Phi}}(\mathbf{c})|$ lần thể tích của hình lập phương. Cắt một miền thành các hình lập phương nhỏ, cộng lại, và thừa số $|\det J_{\boldsymbol{\Phi}}|$ đi vào tích phân. Mục này làm cho lập luận đó chính xác.

## Vi phôi

::: definition def:diffeomorphism (Vi phôi)
Cho $U$ và $V$ là các tập mở trong $\mathbb{R}^n$. Một **vi phôi** từ $U$ lên $V$ là một song ánh $\boldsymbol{\Phi} \colon U \to V$ sao cho $\boldsymbol{\Phi}$ thuộc lớp $C^1$ trên $U$ và ánh xạ ngược $\boldsymbol{\Phi}^{-1}$ thuộc lớp $C^1$ trên $V$.
:::

::: lean def:diffeomorphism
:::

::: definition def:jacobian-determinant (Định thức Jacobi)
Cho $\boldsymbol{\Phi} \colon U \to \mathbb{R}^n$ khả vi tại $\mathbf{u}$. **Định thức Jacobi** của $\boldsymbol{\Phi}$ tại $\mathbf{u}$ là $\det J_{\boldsymbol{\Phi}}(\mathbf{u})$, định thức của ma trận Jacobi của nó (@def:jacobian-matrix). Khi $\boldsymbol{\Phi}$ biến $(u, v)$ thành $(x, y)$, ta cũng viết
$$ \frac{\partial(x, y)}{\partial(u, v)} = \det \begin{bmatrix} \partial x / \partial u & \partial x / \partial v \\ \partial y / \partial u & \partial y / \partial v \end{bmatrix} , $$
và tương tự với ba biến.
:::

::: lean def:jacobian-determinant
:::

Định thức Jacobi của một vi phôi không bao giờ bằng 0. Thật vậy $\boldsymbol{\Phi}^{-1}(\boldsymbol{\Phi}(\mathbf{u})) = \mathbf{u}$, nên quy tắc dây chuyền (@thm:chain-rule-rn) cho $J_{\boldsymbol{\Phi}^{-1}}(\boldsymbol{\Phi}(\mathbf{u})) \, J_{\boldsymbol{\Phi}}(\mathbf{u}) = I$, và định thức của hai thừa số có tích bằng 1. Ngược lại, định lý hàm ngược của Chương 8 (@thm:inverse-function) chỉ ra cách tìm các vi phôi. Cho $\boldsymbol{\Phi} \colon U \to \mathbb{R}^n$ thuộc lớp $C^1$ và đơn ánh, với định thức Jacobi không bao giờ bằng 0. Khi đó $V = \boldsymbol{\Phi}(U)$ là tập mở, và $\boldsymbol{\Phi}$ là một vi phôi từ $U$ lên $V$.

::: example ex:cov-polar-diffeomorphism (Tọa độ cực)
Ánh xạ tọa độ cực $\mathbf{P}(r, \theta) = (r\cos\theta, r\sin\theta)$ của @def:polar-map thuộc lớp $C^1$ và có định thức Jacobi bằng $r$ (@eq:chain-polar-jacobian). Trên dải mở $U = (0, \infty) \times (-\pi, \pi)$, nó là đơn ánh và $r > 0$. Vậy $\mathbf{P}$ là một vi phôi từ $U$ lên mặt phẳng bỏ đi nửa đường thẳng $\{ (x, 0) : x \le 0 \}$. Trên tập lớn hơn $[0, \infty) \times [-\pi, \pi]$, nó không là đơn ánh: mọi điểm với $r = 0$ đều biến thành gốc tọa độ, và $\theta = \pm\pi$ cho cùng những điểm.
:::

## Định lý

::: theorem thm:change-of-variables (Đổi biến)
Cho $U$ và $V$ là các tập mở trong $\mathbb{R}^n$, cho $\boldsymbol{\Phi} \colon U \to V$ là một vi phôi, và cho $D \subseteq U$ compact và đo được Jordan. Khi đó $\boldsymbol{\Phi}(D)$ compact và đo được Jordan, và với mỗi hàm $f$ liên tục trên $\boldsymbol{\Phi}(D)$,
$$ \int_{\boldsymbol{\Phi}(D)} f = \int_D (f \circ \boldsymbol{\Phi}) \, |\det J_{\boldsymbol{\Phi}}| . $$ {#eq:cov-formula}
:::

::: lean thm:change-of-variables
:::

Với hai biến, với $\boldsymbol{\Phi}(u, v) = (x, y)$, công thức có dạng
$$ \iint_{\boldsymbol{\Phi}(D)} f(x, y) \, dx \, dy = \iint_D f\big( x(u, v), y(u, v) \big) \left| \frac{\partial(x, y)}{\partial(u, v)} \right| du \, dv . $$
Cách dùng: viết các biến cũ thành hàm của các biến mới, tìm miền $D$ của các biến mới được biến lên miền lấy tích phân, và thay $dx \, dy$ bởi $|\partial(x, y)/\partial(u, v)| \, du \, dv$.

Với $n = 1$ và một hàm $\varphi$ tăng trên $[a, b]$, @eq:cov-formula là quy tắc đổi biến của N1. Với một hàm $\varphi$ giảm, ảnh của $[a, b]$ là $[\varphi(b), \varphi(a)]$, và giá trị tuyệt đối $|\varphi'| = -\varphi'$ bù cho các cận bị đảo ngược. Với nhiều biến, một miền không có điểm đầu và điểm cuối, nên giá trị tuyệt đối là dạng duy nhất có nghĩa.

Chứng minh dựa trên một ước lượng: một hình lập phương nhỏ biến thành một tập nằm trong một bản phóng to một chút của hình bình hành của đạo hàm. @fig:cov-small-box-image cho thấy một hình lập phương và ảnh của nó.

::: figure fig:cov-small-box-image {fig=n2-small-box-image width=0.9}
Ánh xạ $\boldsymbol{\Phi}(u, v) = (u^2 - v^2, \, 2uv)$. (a) Hình vuông $C = [1, 1.4] \times [0.4, 0.8]$ với tâm $\mathbf{c} = (1.2, 0.6)$, được cắt thành 16 hình vuông nhỏ. (b) Ảnh $\boldsymbol{\Phi}(C)$ được giới hạn bởi bốn cung parabol, và các hình vuông nhỏ biến thành các tập cong nhỏ. Hình bình hành nét đứt là $\boldsymbol{\Phi}(\mathbf{c}) + J_{\boldsymbol{\Phi}}(\mathbf{c})(C - \mathbf{c})$, ảnh qua xấp xỉ afin tại $\mathbf{c}$. Diện tích của nó là $\det J_{\boldsymbol{\Phi}}(\mathbf{c}) \cdot 0.16 = 7.2 \cdot 0.16 = 1.152$, và diện tích của $\boldsymbol{\Phi}(C)$ là $1.169$. Với các hình vuông nhỏ hơn, hai tập khớp nhau tốt hơn.
:::

::: lemma lem:cov-near-parallelogram (Hình lập phương nhỏ biến thành gần hình bình hành) {lean="none: chứng minh cần các cận đều của đạo hàm của một vi phôi trên một tập compact, và chứng minh này dài"}
Cho $\boldsymbol{\Phi} \colon U \to V$ là một vi phôi, cho $K \subseteq U$ compact, và cho $\varepsilon > 0$. Khi đó có một số $\delta > 0$ với tính chất sau. Nếu $C \subseteq K$ là một hình lập phương có tâm $\mathbf{c}$ và cạnh nhỏ hơn $\delta$, thì
$$ \boldsymbol{\Phi}(C) \subseteq \boldsymbol{\Phi}(\mathbf{c}) + J_{\boldsymbol{\Phi}}(\mathbf{c}) \big( (1 + \varepsilon)(C - \mathbf{c}) \big) , \qquad v\big( \boldsymbol{\Phi}(C) \big) \le (1 + \varepsilon)^n \, |\det J_{\boldsymbol{\Phi}}(\mathbf{c})| \, v(C) . $$
:::

Ở đây $C - \mathbf{c}$ là hình lập phương $C$ được dời đi sao cho tâm của nó là gốc tọa độ, và $(1 + \varepsilon)(C - \mathbf{c})$ là hình lập phương đó với mỗi cạnh được nhân với $1 + \varepsilon$.

::: proof
Các phần tử của $J_{\boldsymbol{\Phi}}(\mathbf{u})^{-1}$ là các hàm liên tục của $\mathbf{u}$, theo công thức ma trận nghịch đảo bằng phần bù đại số, nên chuẩn toán tử của $J_{\boldsymbol{\Phi}}(\mathbf{u})^{-1}$ bị chặn trên tập compact $K$ bởi một số $M$. Các phần tử của $J_{\boldsymbol{\Phi}}$ liên tục đều trên $K$. Vậy có một số $\delta > 0$ sao cho
$$ \lVert J_{\boldsymbol{\Phi}}(\mathbf{u}) - J_{\boldsymbol{\Phi}}(\mathbf{c}) \rVert \le \frac{\varepsilon}{M \sqrt{n}} \qquad \text{với } \mathbf{u}, \mathbf{c} \text{ thuộc } K \text{ mà } \lVert \mathbf{u} - \mathbf{c} \rVert < \sqrt{n} \, \delta . $$
Cho $C$ có cạnh $s < \delta$, viết $T = J_{\boldsymbol{\Phi}}(\mathbf{c})$, và đặt
$$ \mathbf{g}(\mathbf{u}) = T^{-1} \big( \boldsymbol{\Phi}(\mathbf{u}) - \boldsymbol{\Phi}(\mathbf{c}) \big) - (\mathbf{u} - \mathbf{c}) . $$
Khi đó $\mathbf{g}(\mathbf{c}) = \mathbf{0}$ và $D\mathbf{g}(\mathbf{u}) = T^{-1} \big( J_{\boldsymbol{\Phi}}(\mathbf{u}) - T \big)$, có chuẩn toán tử không quá $M \cdot \varepsilon / (M\sqrt{n}) = \varepsilon / \sqrt{n}$ trên $C$. Một điểm $\mathbf{u}$ của $C$ thỏa mãn $\lVert \mathbf{u} - \mathbf{c} \rVert \le \sqrt{n} \, s/2$, và hình lập phương là tập lồi, nên bất đẳng thức giá trị trung bình (@thm:mean-value-inequality) cho $\lVert \mathbf{g}(\mathbf{u}) \rVert \le \varepsilon s / 2$. Mỗi tọa độ của $\mathbf{u} - \mathbf{c}$ nằm trong $[-s/2, s/2]$, nên mỗi tọa độ của
$$ T^{-1} \big( \boldsymbol{\Phi}(\mathbf{u}) - \boldsymbol{\Phi}(\mathbf{c}) \big) = (\mathbf{u} - \mathbf{c}) + \mathbf{g}(\mathbf{u}) $$
nằm trong $[-(1 + \varepsilon)s/2, (1 + \varepsilon)s/2]$. Nghĩa là $T^{-1}(\boldsymbol{\Phi}(\mathbf{u}) - \boldsymbol{\Phi}(\mathbf{c}))$ nằm trong $(1 + \varepsilon)(C - \mathbf{c})$. Áp dụng $T$ và cộng thêm $\boldsymbol{\Phi}(\mathbf{c})$ để được bao hàm thức. Tập $\boldsymbol{\Phi}(C)$ đo được Jordan theo @lem:cov-lipschitz-content-zero, như trong chứng minh của định lý dưới đây. Một phép tịnh tiến không làm thay đổi thể tích, nên @thm:linear-change-volume cho cận của thể tích.
:::

::: proof (Chứng minh @thm:change-of-variables)
*$\boldsymbol{\Phi}(D)$ đo được Jordan.* Ảnh của một tập compact qua một ánh xạ liên tục là compact. Ánh xạ $\boldsymbol{\Phi}$ liên tục và có ánh xạ ngược liên tục, nên nó biến các điểm trong của $D$ thành các điểm trong của $\boldsymbol{\Phi}(D)$, và $\partial \boldsymbol{\Phi}(D) = \boldsymbol{\Phi}(\partial D)$. Tập $\partial D$ có thể tích không và nằm trong tập compact $D$, nên ảnh của nó có thể tích không theo phần 2 của @lem:cov-lipschitz-content-zero.

*Một bất đẳng thức với $f \ge 0$.* Vì $D$ compact và $U$ mở, có một số $r > 0$ sao cho tập $K$ gồm các điểm cách $D$ không quá $r$ nằm trong $U$. Tập $K$ compact. Đặt $h = (f \circ \boldsymbol{\Phi}) |\det J_{\boldsymbol{\Phi}}|$ trên $D$ và $h = 0$ ngoài $D$, và cho $B$ là một cận trên của $f$ trên $\boldsymbol{\Phi}(D)$. Cho $\varepsilon > 0$. Hàm $|\det J_{\boldsymbol{\Phi}}|$ liên tục đều trên $K$, nên với các hình lập phương nhỏ $C$ trong $K$, nó thay đổi ít hơn $\varepsilon$ trên $C$.

Chia $\mathbb{R}^n$ thành một lưới các hình lập phương có cạnh $s$ nhỏ, và gọi $C_1, \dots, C_m$ là các hình lập phương gặp $D$. Với $s$ nhỏ, chúng nằm trong $K$ và thỏa mãn @lem:cov-near-parallelogram. Ảnh của chúng phủ $\boldsymbol{\Phi}(D)$, và hai ảnh giao nhau trong một tập có thể tích không. Cho $f_{\boldsymbol{\Phi}(D)}$ bằng $f$ trên $\boldsymbol{\Phi}(D)$ và bằng 0 ở chỗ khác. Trên $\boldsymbol{\Phi}(C_i)$, hàm này không vượt quá $M_i$, giá trị lớn nhất của $f \circ \boldsymbol{\Phi}$ trên $C_i \cap D$. Với @prop:volume-additive và bổ đề,
$$ \int_{\boldsymbol{\Phi}(D)} f = \sum_{i=1}^m \int_{\boldsymbol{\Phi}(C_i)} f_{\boldsymbol{\Phi}(D)} \le (1 + \varepsilon)^n \sum_{i=1}^m M_i \, |\det J_{\boldsymbol{\Phi}}(\mathbf{c}_i)| \, v(C_i) . $$
Tại một điểm $\mathbf{u}$ của $C_i \cap D$ mà tại đó $f \circ \boldsymbol{\Phi}$ nhận giá trị $M_i$, ta có $|\det J_{\boldsymbol{\Phi}}(\mathbf{c}_i)| \le |\det J_{\boldsymbol{\Phi}}(\mathbf{u})| + \varepsilon$, nên $M_i |\det J_{\boldsymbol{\Phi}}(\mathbf{c}_i)| \le \sup_{C_i} h + \varepsilon B$. Do đó tổng ở vế phải không vượt quá $\sum_i (\sup_{C_i} h) \, v(C_i) + \varepsilon B \, v(Q)$, trong đó $Q$ là một hộp chứa $K$. Đây là một tổng trên của $h$ cộng một số hạng nhỏ. Khi $s \to 0$, các hình lập phương gặp $\partial D$ có tổng thể tích dần tới 0, như trong chứng minh của @lem:cov-lipschitz-content-zero, và trên các hình lập phương khác $h$ liên tục đều. Vậy các tổng trên dần tới $\int_D h$, như trong chứng minh của @thm:continuous-integrable-box. Cho $s \to 0$ rồi $\varepsilon \to 0$:
$$ \int_{\boldsymbol{\Phi}(D)} f \le \int_D (f \circ \boldsymbol{\Phi}) \, |\det J_{\boldsymbol{\Phi}}| . $$ {#eq:cov-half}

*Bất đẳng thức ngược lại.* Áp dụng @eq:cov-half cho vi phôi $\boldsymbol{\Phi}^{-1} \colon V \to U$, tập compact đo được Jordan $\boldsymbol{\Phi}(D)$, và hàm $F = (f \circ \boldsymbol{\Phi}) |\det J_{\boldsymbol{\Phi}}|$ trên $D$, hàm này liên tục và không âm:
$$ \int_D F \le \int_{\boldsymbol{\Phi}(D)} (F \circ \boldsymbol{\Phi}^{-1}) \, |\det J_{\boldsymbol{\Phi}^{-1}}| . $$
Tại một điểm $\mathbf{x} = \boldsymbol{\Phi}(\mathbf{u})$, hàm dưới dấu tích phân ở vế phải là $f(\mathbf{x}) \, |\det J_{\boldsymbol{\Phi}}(\mathbf{u})| \, |\det J_{\boldsymbol{\Phi}^{-1}}(\mathbf{x})| = f(\mathbf{x})$, vì hai định thức có tích bằng 1. Vậy $\int_D F \le \int_{\boldsymbol{\Phi}(D)} f$, và cùng với @eq:cov-half đây là @eq:cov-formula.

*Dấu bất kỳ.* Một hàm $f$ liên tục trên tập compact $\boldsymbol{\Phi}(D)$ bị chặn dưới bởi một số $-B$ nào đó. Áp dụng công thức cho $f + B \ge 0$ và cho hằng số $B$, rồi trừ đi.
:::

Chứng minh trên là đầy đủ, trừ một điểm mà ta chỉ phác họa: các tổng trên của $h$ trên các lưới hình lập phương dần tới $\int_D h$. @exr:cov-full-proof yêu cầu bạn hoàn thiện điểm này và các chi tiết khác.

## Những cạnh không quan trọng

Tọa độ cực biến hình chữ nhật $[0, R] \times [0, 2\pi]$ lên hình tròn bán kính $R$, nhưng ánh xạ này không phải là vi phôi. Toàn bộ cạnh $r = 0$ biến thành gốc tọa độ, và các cạnh $\theta = 0$ và $\theta = 2\pi$ biến thành cùng một đoạn thẳng. Những điểm xấu này nằm trên cạnh của hình chữ nhật, một tập có thể tích không, và chúng không gây hại.

::: corollary cor:cov-boundary (Đổi biến với một cạnh xấu)
Cho $U \subseteq \mathbb{R}^n$ mở, cho $\boldsymbol{\Phi} \colon U \to \mathbb{R}^n$ thuộc lớp $C^1$, và cho $D \subseteq U$ compact và đo được Jordan. Giả sử $\boldsymbol{\Phi}$ là đơn ánh trên phần trong của $D$ và $\det J_{\boldsymbol{\Phi}} \ne 0$ ở đó. Khi đó $\boldsymbol{\Phi}(D)$ đo được Jordan, và @eq:cov-formula đúng với mỗi $f$ liên tục trên $\boldsymbol{\Phi}(D)$.
:::

::: proof
Gọi $W$ là phần trong của $D$. Theo định lý hàm ngược, $\boldsymbol{\Phi}$ là một vi phôi từ $W$ lên tập mở $\boldsymbol{\Phi}(W)$. Vậy các điểm của $\boldsymbol{\Phi}(W)$ là điểm trong của $\boldsymbol{\Phi}(D)$, và $\partial \boldsymbol{\Phi}(D) \subseteq \boldsymbol{\Phi}(\partial D)$, tập này có thể tích không theo @lem:cov-lipschitz-content-zero. Vậy $\boldsymbol{\Phi}(D)$ đo được Jordan.

Với mỗi $k$, gọi $D_k$ là hợp của các hình lập phương của lưới cạnh $2^{-k}$ nằm trong $W$. Nó compact và đo được Jordan, và theo định lý, áp dụng cho vi phôi trên $W$,
$$ \int_{\boldsymbol{\Phi}(D_k)} f = \int_{D_k} (f \circ \boldsymbol{\Phi}) \, |\det J_{\boldsymbol{\Phi}}| . $$
Một hình lập phương của lưới gặp $D$ nhưng không nằm trong $W$ thì gặp $\partial D$. Vậy $D \setminus D_k$ nằm trong các hình lập phương gặp $\partial D$, mà tổng thể tích của chúng dần tới 0 khi $k \to \infty$. Ảnh của chúng có tổng thể tích cũng dần tới 0, theo ước lượng trong chứng minh của @lem:cov-lipschitz-content-zero. Cả hai hàm dưới dấu tích phân đều bị chặn, nên hai vế dần tới hai vế của @eq:cov-formula.
:::

::: lean cor:cov-boundary
:::

## Một ví dụ

Định lý hữu ích nhất khi miền có một mô tả đơn giản theo các biến mới, ngay cả khi hàm dưới dấu tích phân không trở nên đơn giản hơn.

::: example ex:cov-hyperbolas (Một miền giữa các hypebol)
Cho $E$ là miền trong góc phần tư thứ nhất nằm giữa các hypebol $xy = 1$ và $xy = 2$ và giữa các đường thẳng $y = x$ và $y = 2x$. Theo các biến mới $u = xy$ và $v = y/x$, nó là hình vuông $D = [1, 2]^2$. Giải ra các biến cũ: $uv = y^2$ và $u/v = x^2$, nên
$$ \boldsymbol{\Phi}(u, v) = \big( \sqrt{u/v}, \ \sqrt{uv} \big) , $$
là một vi phôi từ góc phần tư mở $u, v > 0$ lên góc phần tư mở $x, y > 0$, với ánh xạ ngược $(x, y) \mapsto (xy, y/x)$. Tìm định thức Jacobi của ánh xạ ngược và dùng sự kiện hai định thức có tích bằng 1 thì dễ hơn:
$$ \frac{\partial(u, v)}{\partial(x, y)} = \det \begin{bmatrix} y & x \\ -y/x^2 & 1/x \end{bmatrix} = \frac{y}{x} + \frac{y}{x} = 2v , \qquad \frac{\partial(x, y)}{\partial(u, v)} = \frac{1}{2v} . $$
Vậy diện tích của $E$ là $\iint_D \frac{1}{2v} \, du \, dv = \frac12 \ln 2$, và
$$ \iint_E xy \, dA = \int_1^2 \int_1^2 \frac{u}{2v} \, du \, dv = \frac32 \cdot \frac12 \ln 2 = \frac34 \ln 2 \approx 0.520 . $$
:::

::: pitfall pit:cov-covering-twice
Ánh xạ phải là đơn ánh, ít nhất trên phần trong của $D$. Ánh xạ tọa độ cực biến $[0, 1] \times [0, 4\pi]$ lên hình tròn đơn vị, nhưng nó phủ hình tròn hai lần, và $\iint r \, dr \, d\theta = 2\pi$ trên hình chữ nhật này bằng hai lần diện tích hình tròn. Giá trị tuyệt đối cũng quan trọng. Không có nó, một ánh xạ đảo ngược định hướng, chẳng hạn $(u, v) \mapsto (v, u)$, sẽ cho diện tích âm.
:::

::: check chk:cov-theorem
1. Tìm $\partial(x, y)/\partial(u, v)$ với $x = u^2 - v^2$, $y = 2uv$.
2. Tính $\iint_E \frac{y}{x} \, dA$ với miền $E$ của @ex:cov-hyperbolas.
3. Với ánh xạ $\Phi(u) = u^2$ trên $[-1, 1]$, công thức sẽ cho $\int_{[0,1]} f = \int_{-1}^1 f(u^2) \, 2|u| \, du$. Kiểm tra rằng điều này sai với $f = 1$, và cho biết giả thiết nào không thỏa mãn.
:::
