---
title: Dạng vi phân trên đa tạp
source: content/G4-manifolds/08-forms-on-manifolds/02-dfm-forms.md
source_hash: "82f32fa3"
translator: agent
reviewed_by: ""
---

Một $1$-dạng trên một đa tạp là một trường đối vectơ, như trong Chương 7. Hình (a) của @fig:dfm-opening vẽ vi phân $df$ của một hàm trên mặt phẳng thành chồng các đường mức của nó. Giá trị $(df)_p(v)$ đếm số đường mà $v$ cắt qua. Một $2$-dạng đặt một $2$-tensor thay phiên lên mỗi không gian tiếp xúc. Hình (b) vẽ một dạng như vậy trên $S^2$ thành một trường các ô vuông nhỏ, mỗi ô có một chiều quay. Mục này làm cho hình ảnh đó trở nên chính xác.

## Phân thớ các tensor thay phiên

Cho $M$ là một đa tạp trơn $n$ chiều. Chương 7 đã dựng phân thớ $T^kT^*M$ có thớ tại $p$ là $T^k(T_p^*M)$. Bên trong mỗi thớ có các tensor thay phiên, $\Lambda^k(T_p^*M)$. Cho $\Lambda^kT^*M$ là hợp rời của các không gian này, cùng với phép chiếu xuống $M$.

Cho $(U, (x^i))$ là một bản đồ. Tại mỗi $p \in U$, các đối vectơ $dx^1|_p, \dots, dx^n|_p$ tạo thành cơ sở đối ngẫu của các vectơ tọa độ (@eq:tgt-df-coordinates). Vậy theo @prop:dfm-wedge-basis, các tensor $dx^I|_p$ tạo thành một cơ sở của $\Lambda^k(T_p^*M)$, và mỗi $\alpha \in \Lambda^k(T_p^*M)$ bằng $\sum_I \alpha_I \, dx^I|_p$, với
$$ \alpha_I = \alpha\Big( \frac{\partial}{\partial x^{i_1}}\Big|_p, \dots, \frac{\partial}{\partial x^{i_k}}\Big|_p \Big) . $$ {#eq:dfm-components}
Trong một bản đồ thứ hai $(\tilde{x}^j)$, @eq:tgt-covector-change viết mỗi $d\tilde{x}^j$ thành một tổ hợp của các $dx^i$. Lấy tích ngoài của $k$ đối vectơ như vậy và khai triển theo @eq:dfm-wedge-det:
$$ d\tilde{x}^J = \sum_I \det\Big( \frac{\partial \tilde{x}^{j_a}}{\partial x^{i_b}} \Big)_{a, b = 1}^{k} \, dx^I . $$ {#eq:dfm-basis-change}
Các hệ số là các định thức con cấp $k \times k$ của ma trận Jacobi, tức là các hàm trơn trên phần giao. Như trong @sec:vbd-constructions, các khung $(dx^I)$ cho $\Lambda^kT^*M$ cấu trúc của một phân thớ vectơ trơn hạng $\binom{n}{k}$, với các định thức con làm hàm chuyển. Nó là một phân thớ con của $T^kT^*M$, và $\Lambda^1T^*M = T^*M$.

::: definition def:dfm-k-form (Dạng vi phân)
Một **dạng vi phân trên đa tạp** $M$, bậc $k$, hay một $k$-dạng, là một lát cắt trơn $\omega$ của $\Lambda^kT^*M$: một $k$-tensor thay phiên $\omega_p$ trên $T_pM$ tại mỗi điểm $p$, trơn theo $p$. Một $0$-dạng là một hàm trơn. Ta viết $\Omega^k(M)$ cho không gian vectơ các $k$-dạng trên $M$.
:::

Vậy một $k$-dạng là một trường tensor hiệp biến thay phiên cấp $k$ (@def:tlie-tensor-field). Trong một bản đồ, nó là
$$ \omega = \sum_{I} \omega_I \, dx^I = \sum_{i_1 < \dots < i_k} \omega_{i_1 \dots i_k} \, dx^{i_1} \wedge \dots \wedge dx^{i_k} , $$ {#eq:dfm-form-coordinates}
với các thành phần @eq:dfm-components, và $\omega$ trơn khi và chỉ khi các thành phần của nó trơn trong mỗi bản đồ của một tập bản đồ. Vì $\Lambda^k(T_p^*M) = 0$ với $k > n$, không có dạng khác không nào có bậc lớn hơn $n$. Các dạng bậc $n$ là các dạng bậc cao nhất, và trong một bản đồ mỗi dạng như vậy có dạng $f \, dx^1 \wedge \dots \wedge dx^n$.

Các phép toán của @sec:dfm-alternating thực hiện tại từng điểm. Với $\alpha \in \Omega^k(M)$ và $\beta \in \Omega^l(M)$, tích ngoài $(\alpha \wedge \beta)_p = \alpha_p \wedge \beta_p$ là một $(k + l)$-dạng. Theo @eq:dfm-wedge, các thành phần của nó trong một bản đồ là tổng của các tích những thành phần của $\alpha$ và $\beta$, nên nó trơn. Với một hàm $f$, $f \wedge \beta = f \beta$. Với tích ngoài, tổng $\Omega(M) = \bigoplus_k \Omega^k(M)$ là một đại số, và các quy tắc 1 đến 3 đúng trong đại số đó. Với một trường vectơ $X$, phép nhân trong $(i_X \omega)_p = i_{X_p} \omega_p$ là một $(k - 1)$-dạng, với $i_X(\omega)(X_2, \dots, X_k) = \omega(X, X_2, \dots, X_k)$.

## Các dạng trên mặt cầu

Mặt cầu có một $2$-dạng đo diện tích. Với $p \in S^2$ và $v, w \in T_pS^2 = p^\perp$, đặt
$$ \omega_p(v, w) = \det(p, v, w) = p \cdot (v \times w) . $$ {#eq:dfm-area-form}
Dạng này thay phiên và song tuyến tính theo $v$ và $w$. Với một cặp trực chuẩn $v$, $w$, vectơ $v \times w$ bằng $\pm p$, nên $\omega_p(v, w) = \pm 1$. Dấu là $+$ khi $(v, w)$ quay ngược chiều kim đồng hồ nhìn từ bên ngoài, đó là chiều quay của các ô vuông trong @fig:dfm-opening. Vậy $\omega_p(v, w)$ là diện tích của hình bình hành dựng trên $v$ và $w$, mang dấu này. Ta gọi $\omega$ là dạng diện tích của $S^2$. Theo @ex:dfm-oriented-plane với $\mathbf{n} = p$, $\omega$ là thu hẹp của $2$-dạng
$$ \Phi = x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy $$ {#eq:dfm-area-form-r3}
của $\mathbb{R}^3$ lên các vectơ tiếp xúc với $S^2$.

::: example ex:dfm-area-spherical (Dạng diện tích trong tọa độ cầu)
Lấy tọa độ cầu $x = \sin\varphi \cos\theta$, $y = \sin\varphi \sin\theta$, $z = \cos\varphi$, với $0 < \varphi < \pi$ và $\theta$ trong một khoảng có độ dài $2\pi$. Các vectơ tọa độ là
$$ \partial_\varphi = (\cos\varphi \cos\theta, \ \cos\varphi \sin\theta, \ -\sin\varphi) , \qquad \partial_\theta = (-\sin\varphi \sin\theta, \ \sin\varphi \cos\theta, \ 0) . $$
Tích có hướng của chúng là $\partial_\varphi \times \partial_\theta = \sin\varphi \, p$. Vậy $\omega(\partial_\varphi, \partial_\theta) = \sin\varphi$ theo @eq:dfm-area-form, và theo @eq:dfm-components
$$ \omega = \sin\varphi \, d\varphi \wedge d\theta . $$ {#eq:dfm-area-spherical}
Thành phần này dương, nên bản đồ $(\varphi, \theta)$ quay cùng chiều với các ô vuông của @fig:dfm-opening. Ô $\pi/3 \le \varphi \le \pi/2$, $\pi/6 \le \theta \le \pi/3$ của @fig:dfm-area-form là một hình chữ nhật trong bản đồ. Diện tích của nó trên mặt cầu là $\int_{\pi/6}^{\pi/3} \int_{\pi/3}^{\pi/2} \sin\varphi \, d\varphi \, d\theta = \frac{\pi}{6} \cdot \frac12 = \frac{\pi}{12}$, theo công thức diện tích mặt của N2. Archimedes cho cùng một số: dải nằm giữa các độ cao $0$ và $\frac12$ có diện tích $2\pi \cdot \frac12$, và ô này chiếm phần $\frac{1}{12}$ của dải.
:::

::: figure fig:dfm-area-form {fig=g4-dfm-area-form width=1.0}
Dạng diện tích của $S^2$ trong hai bản đồ. (a) Ô $\pi/3 \le \varphi \le \pi/2$, $\pi/6 \le \theta \le \pi/3$ trên mặt cầu, từ xích đạo lên tới vĩ độ $30^\circ$, với các vectơ tọa độ $\partial_\varphi$ và $\partial_\theta$ tại một góc. (b) Ô đó trong bản đồ $(\varphi, \theta)$, vẽ với $\theta$ theo chiều ngang và $\varphi$ theo chiều dọc, là một hình chữ nhật; diện tích của nó là tích phân của $\sin\varphi$ trên ô, $\pi/12 \approx 0.2618$. (c) Ô đó trong bản đồ chiếu nổi từ cực bắc, phần của hình vành khăn $1 \le r \le \sqrt3$ nằm giữa các góc $\pi/6$ và $\pi/3$; tích phân của $4/(1 + u^2 + v^2)^2$ trên phần này cũng bằng $\pi/12$.
:::

Trong bản đồ chiếu nổi $(u, v) = \varphi_N(x, y, z)$ của @eq:smf-stereographic, cùng dạng đó là
$$ \omega = -\frac{4}{(1 + u^2 + v^2)^2} \, du \wedge dv , $$ {#eq:dfm-area-stereo}
như @ex:dfm-stereo-pullback chứng minh. Mật độ $4/(1 + u^2 + v^2)^2$ lớn gần gốc tọa độ, ảnh của cực nam, và nhỏ ở xa, nơi bản đồ nén vùng gần cực bắc. Dấu là $-$: nhìn từ bên ngoài mặt cầu, bản đồ quay theo chiều kim đồng hồ.

## Các dạng trên mặt xuyến

Trên mặt xuyến $T^2 = S^1 \times S^1$, hai bản đồ góc của @ex:smf-torus sai khác nhau một phép tịnh tiến theo bội của $2\pi$. Vậy các vi phân $d\theta$ và $d\varphi$ của hai góc không phụ thuộc vào bản đồ. Chúng là hai $1$-dạng trên toàn bộ $T^2$, mặc dù $\theta$ và $\varphi$ không phải là hàm trên $T^2$. Tích ngoài của chúng
$$ d\theta \wedge d\varphi $$
là một $2$-dạng trên $T^2$ khác $0$ tại mọi điểm. Mỗi $2$-dạng trên $T^2$ bằng $f \, d\theta \wedge d\varphi$ với một hàm trơn $f$ trên $T^2$, vì $\Lambda^2$ của một không gian $2$ chiều có số chiều $1$. Mỗi $1$-dạng bằng $a \, d\theta + b \, d\varphi$ với các hàm trơn $a$ và $b$. Hình (c) của @fig:dfm-opening vẽ $d\theta \wedge d\varphi$ trên hình vuông có các cạnh đối diện được dán với nhau: mỗi ô nhỏ có cùng diện tích và cùng chiều quay.

## Các dạng không cần không gian bao quanh

Một dạng sống trên các không gian tiếp xúc, nên nó không cần một không gian bao quanh đa tạp. Hai ví dụ từ Chương 1 cho thấy điều này.

::: example ex:dfm-projective (Các dạng trên mặt phẳng xạ ảnh)
Cho $\pi \colon S^2 \to \mathbb{R}P^2$ gửi $p$ tới đường thẳng $[p]$ (@def:smf-real-projective-space), và cho $a(p) = -p$ là ánh xạ xuyên tâm đối. Gần mỗi điểm, $\pi$ là một vi phôi, và $\pi \circ a = \pi$. Vậy một $k$-dạng trên $\mathbb{R}P^2$ cũng chính là một $k$-dạng $\eta$ trên $S^2$ có cùng giá trị tại $p$ và tại $-p$. Ở đây vectơ $v$ tại $p$ ứng với $da_p(v) = -v$ tại $-p$, nên điều kiện có dạng $\eta_{-p}(-v_1, \dots, -v_k) = \eta_p(v_1, \dots, v_k)$.

Dạng diện tích không qua được phép thử này: $\omega_{-p}(-v, -w) = \det(-p, -v, -w) = -\omega_p(v, w)$. Vậy $\omega$ không đến từ một dạng trên $\mathbb{R}P^2$. Dạng $z \, \omega$ thì qua được, vì thừa số $z$ cũng đổi dấu. $1$-dạng $x \, dy - y \, dx$ cũng qua được: tại $-p$ trên $-v$ nó cho $(-x)(-v^2) - (-y)(-v^1) = x v^2 - y v^1$. Vậy $\mathbb{R}P^2$ mang $2$-dạng của $z \, \omega$, dạng này bằng $0$ trên ảnh của xích đạo. Chương 9 chỉ ra rằng mỗi $2$-dạng trên $\mathbb{R}P^2$ đều có một không điểm, vì $\mathbb{R}P^2$ không định hướng được.
:::

::: example ex:dfm-so3 (Các dạng trên nhóm quay)
Các phần tử $R_{ij}$ của một ma trận quay là các hàm trơn trên $SO(3)$ (@thm:smf-so3), nên các vi phân $dR_{ij}$ của chúng là các $1$-dạng trên $SO(3)$. Tại phần tử đơn vị, không gian tiếp xúc là không gian các ma trận phản đối xứng
$$ \hat{a} = \begin{pmatrix} 0 & -a_3 & a_2 \\ a_3 & 0 & -a_1 \\ -a_2 & a_1 & 0 \end{pmatrix} , \qquad a \in \mathbb{R}^3 , $$
và $dR_{ij}|_I(\hat{a}) = \hat{a}_{ij}$. Vậy $dR_{32}$, $dR_{13}$ và $dR_{21}$ nhận các giá trị $a_1$, $a_2$ và $a_3$ tại $I$. Chúng tạo thành cơ sở đối ngẫu của $\hat{e}_1, \hat{e}_2, \hat{e}_3$, và $3$-dạng $dR_{32} \wedge dR_{13} \wedge dR_{21}$ có giá trị $\det(a, b, c)$ trên $(\hat{a}, \hat{b}, \hat{c})$ tại $I$. Nó khác $0$ tại $I$, nên theo tính liên tục nó khác $0$ gần $I$. Chương 12 chuyển dạng này từ $I$ tới mọi điểm bằng các phép tịnh tiến trái, và thu được một $3$-dạng trên $SO(3)$ khác $0$ tại mọi điểm.
:::

## Các dạng của N2 {#sec:dfm-forms-link-n2 link=N2}

N2 đã định nghĩa một [[differential-form|dạng vi phân]] bậc $k$ trên một tập mở $U \subseteq \mathbb{R}^n$ là một biểu thức $\sum_I a_I \, dx_I$ (@def:k-form), với tích ngoài của @def:wedge-product. Một tập mở là một đa tạp với một bản đồ, ánh xạ đồng nhất. Trong bản đồ đó, @eq:dfm-form-coordinates chính là biểu thức của N2, với $dx_i$ được viết là $dx^i$. Vậy các dạng của N2 là các dạng của @def:dfm-k-form trên các tập mở của $\mathbb{R}^n$, và [[wedge-product|tích ngoài]] của N2 là tích ngoài của mục này. N2 đọc các ký hiệu $dx_I$ như những ký hiệu hình thức; ở đây $dx^I|_p$ là một tensor thay phiên trên $T_pU = \mathbb{R}^n$, giá trị của nó trên các vectơ là một định thức con của ma trận của chúng. Điều mới trên một đa tạp là phép đổi bản đồ @eq:dfm-basis-change, điều mà N2 đã gặp dưới dạng phép kéo lùi bởi một phép đổi biến.

::: check chk:dfm-forms
1. Viết $2$-dạng $dx \wedge dy$ trên $\mathbb{R}^2$ trong tọa độ cực $x = r \cos t$, $y = r \sin t$, theo @eq:dfm-basis-change.
2. Tại điểm $p = (0, 0, 1)$ của $S^2$, tính $\omega_p(e_1, e_2)$ và $\omega_p(e_2, e_1)$.
3. $1$-dạng $z \, dz$ trên $S^2$ có đến từ một dạng trên $\mathbb{R}P^2$ không?
:::
