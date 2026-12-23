---
title: "Điểm liên hợp"
source: content/G8-riemannian-geometry/05-jacobi-fields/04-jac-conjugate.md
source_hash: "a7ebf635"
translator: agent
reviewed_by: ""
---

::: definition def:jac-conjugate (Điểm liên hợp)
Cho $\gamma \colon [0, b] \to M$ là một đường trắc địa không phải là đường cong hằng, và cho $p = \gamma(0)$ và $0 < t_0 \le b$. Điểm $\gamma(t_0)$ là một **điểm liên hợp dọc theo một đường trắc địa**, liên hợp với $p$ dọc theo $\gamma$, nếu có một trường Jacobi $J \ne 0$ dọc theo $\gamma$ với $J(0) = 0$ và $J(t_0) = 0$. Bội của nó là số chiều của không gian các trường này. **Quỹ tích liên hợp** của $p$ là tập các điểm liên hợp đầu tiên trên mọi đường trắc địa từ $p$.
:::

*Bội không quá $n - 1$.* Các trường Jacobi với $J(0) = 0$ tạo thành một không gian có số chiều $n$, ứng với cách chọn $J'(0)$. Trường $t\gamma'(t)$ thuộc không gian đó và chỉ triệt tiêu tại $0$. Vậy các trường cũng triệt tiêu tại $t_0$ tạo thành một không gian con thực sự. Theo @exr:jac-two-zeros, chúng vuông góc với $\gamma'$.

::: example ex:jac-sphere (Mặt cầu và các không gian mô hình khác)
Trên $S^n$, $n \ge 2$, các trường với $J(0) = 0$ và $J \perp \gamma'$ là $\sin t \, E(t)$ với $E$ song song. Tất cả chúng triệt tiêu tại $t = \pi$, và không trường nào triệt tiêu trước đó. Vậy điểm liên hợp đầu tiên là $-p$, với bội $n - 1$, bội lớn nhất có thể. Quỹ tích liên hợp của $p$ là một điểm. Trong $\mathbb{R}^n$ và $\mathbb{H}^n$, các hàm $t$ và $\sinh t$ không có không điểm nào sau $0$, và không có điểm liên hợp.
:::

## Các giá trị tới hạn của ánh xạ mũ

::: theorem thm:jac-conjugate-critical (Điểm liên hợp)
1. Cho $v \in \mathcal{E}_p$ với $v \ne 0$ và $\gamma(t) = \exp_p(tv)$. Điểm $\gamma(1)$ liên hợp với $p$ dọc theo $\gamma$ khi và chỉ khi $d(\exp_p)_v$ không khả nghịch. Bội của nó là $\dim \ker d(\exp_p)_v$. Vậy các điểm liên hợp với $p$, dọc theo mọi đường trắc địa từ $p$, là các giá trị tới hạn của $\exp_p$.
2. Dọc theo một đường trắc địa $\gamma \colon [0, b] \to M$ chỉ có hữu hạn điểm liên hợp của $\gamma(0)$.
:::

::: proof
1. Theo @prop:jac-dexp, $w \in \ker d(\exp_p)_v$ khi và chỉ khi trường Jacobi với $J(0) = 0$ và $J'(0) = w$ có $J(1) = 0$. Vậy $w \mapsto J$ là một đẳng cấu từ hạt nhân đến không gian trong @def:jac-conjugate. Tại $v = 0$, đạo hàm là ánh xạ đồng nhất, nên $0$ không phải là điểm tới hạn.

2. Ta có thể giả sử $|\gamma'| = 1$. Cho $E_1, \dots, E_{n-1}$ là các trường song song dọc theo $\gamma$ tạo thành một cơ sở trực chuẩn của $\gamma'^\perp$ tại mỗi $t$. Gọi $J_c$ là trường Jacobi với $J_c(0) = 0$ và $J_c'(0) = E_c(0)$, và viết
$$ J_c(t) = \sum_a A_{ac}(t) \, E_a(t) . $$ {#eq:jac-matrix}
Ma trận $A$ cỡ $(n-1) \times (n-1)$ thỏa mãn $A'' + rA = 0$, $A(0) = 0$ và $A'(0) = 1$, với ma trận đối xứng $r = (\langle R_\gamma E_b, E_a \rangle)$. Với $w \in \mathbb{R}^{n-1}$, vectơ $A(t)w$ gồm các thành phần của trường với $J'(0) = \sum_c w_c E_c(0)$. Vậy $\gamma(t_0)$ liên hợp với $p$ khi và chỉ khi $\det A(t_0) = 0$, và bội là $m = \dim \ker A(t_0)$.

*Một đẳng thức.* Theo @lem:jac-wronskian, các phần tử của $A'^{\mathsf{T}} A - A^{\mathsf{T}} A'$ là hằng số, và tại $t = 0$ chúng triệt tiêu. Vậy
$$ A'^{\mathsf{T}} A = A^{\mathsf{T}} A' . $$ {#eq:jac-lagrange}

*Gần một điểm liên hợp.* Đặt $N = \ker A(t_0)$ và cho $w \in N$. Với mỗi $u$, @eq:jac-lagrange cho $\langle A'(t_0) w, A(t_0) u \rangle = \langle A(t_0) w, A'(t_0) u \rangle = 0$. Vậy $A'(t_0)$ biến $N$ vào phần bù trực giao của ảnh của $A(t_0)$. Nó đơn ánh trên $N$, vì $A(t_0)w = 0$ và $A'(t_0)w = 0$ buộc trường tương ứng bằng không. Cả hai không gian có số chiều $m$, nên $A'(t_0)$ biến $N$ lên toàn bộ phần bù này.

Lấy một cơ sở $w_1, \dots, w_{n-1}$ của $\mathbb{R}^{n-1}$ với $w_1, \dots, w_m \in N$. Khi $t \to t_0$, các vectơ $\frac{1}{t - t_0} A(t) w_i$ với $i \le m$ có giới hạn $A'(t_0) w_i$, và các vectơ $A(t) w_i$ với $i > m$ có giới hạn $A(t_0) w_i$. Các giới hạn này độc lập tuyến tính. Do đó
$$ \det A(t) = (t - t_0)^m h(t) , \qquad \lim_{t \to t_0} h(t) \ne 0 , $$ {#eq:jac-order}
và $\det A$ không có không điểm nào khác gần $t_0$. Gần $0$, ta có $A(t) = t(1 + O(t))$, nên không có không điểm nào với $t > 0$ nhỏ. Các không điểm của $\det A$ trong đoạn compact $[0, b]$ không có điểm giới hạn, nên chỉ có hữu hạn không điểm.
:::

## Điểm liên hợp và đường ngắn nhất

Chương 3 đã chứng tỏ rằng các đường trắc địa ngắn là đường ngắn nhất. Chương 7 sẽ chứng minh rằng một đường trắc địa không còn là đường ngắn nhất sau điểm liên hợp đầu tiên của nó. Nhưng một đường trắc địa cũng có thể thôi là đường ngắn nhất ở nơi không có điểm liên hợp nào.

::: example ex:jac-cylinder (Mặt trụ)
Mặt trụ $S^1 \times \mathbb{R}$ là phẳng. Vậy trong một khung song song, các trường Jacobi của nó là hàm afin của tham số, và không có điểm liên hợp. Cho $\gamma$ đi quanh mặt trụ và tạo góc $\alpha$ với các đường tròn, trong đó $|\alpha| < \frac{\pi}{2}$. Sau nửa vòng, ở độ dài $\pi/\cos\alpha$, nó gặp đường trắc địa có góc $\alpha$ đi quanh theo chiều kia (@fig:jac-cylinder). Hai đường có cùng độ dài. Sau điểm này, $\gamma$ không còn là đường ngắn nhất: hãy đi theo đường trắc địa kia đến điểm gặp nhau rồi theo $\gamma$. Đường đi này có một chỗ gãy, nên theo phần 2 của @cor:rgeo-shortest-is-geodesic có một đường ngắn hơn.
:::

::: figure fig:jac-cylinder {fig=g8-jac-cylinder width=0.8}
Hai đường cong ngắn nhất từ $p$ đến $q$ trên mặt trụ bán kính $1$. Điểm $q$ nằm trên đường sinh đối diện, cao hơn $1.6$. Mỗi đường cong có độ dài $\sqrt{\pi^2 + 1.6^2} = 3.526$. Các đường trắc địa gần một trong hai đường này không tụ lại tại $q$, nên $q$ không liên hợp với $p$.
:::

::: example ex:jac-spheroid (Xích đạo của một ellipsoid tròn xoay)
Trên ellipsoid tròn xoay với các bán trục $1, 1, c$, xích đạo là một đường trắc địa có độ dài $2\pi$, và $K = 1/c^2$ dọc theo nó (@ex:rcur-spheroid). Phương trình $f'' + f/c^2 = 0$ có nghiệm $c \sin(t/c)$. Vậy điểm liên hợp đầu tiên ở độ dài $c\pi$. Với $c = \frac{1}{2}$, đó là một phần tư xích đạo. Với $c = 2$, đó là cả một vòng, nhưng sau nửa vòng thì nửa kia của xích đạo cũng ngắn như vậy.
:::

## Hình bao trong trường hợp hai chiều

Cho $n = 2$, và cho $\gamma_\alpha$ là đường trắc địa có tốc độ đơn vị từ $p$, tạo góc $\alpha$ với một hướng cố định. Khi đó $J_\alpha = \partial_\alpha \gamma_\alpha(t)$ là một trường Jacobi với $J_\alpha(0) = 0$ và $|J_\alpha'(0)| = 1$. Giả sử không điểm đầu tiên $\rho(\alpha) > 0$ của nó tồn tại với mỗi $\alpha$. Tại một không điểm, $J_\alpha' \ne 0$, nên $\rho$ trơn theo định lý hàm ẩn. Quỹ tích liên hợp là đường cong $c(\alpha) = \gamma_\alpha(\rho(\alpha))$, và
$$ c'(\alpha) = J_\alpha(\rho(\alpha)) + \rho'(\alpha) \, \gamma_\alpha'(\rho(\alpha)) = \rho'(\alpha) \, \gamma_\alpha'(\rho(\alpha)) . $$ {#eq:jac-envelope}
Vậy quỹ tích liên hợp tiếp xúc với mỗi đường trắc địa $\gamma_\alpha$: nó là hình bao của các đường trắc địa từ $p$ (@fig:jac-conjugate). Ở nơi $\rho'$ đổi dấu, $c$ quay ngược lại và có một điểm lùi. Do đó các điểm lùi ứng với các hướng mà tại đó $\rho$ có cực đại ngặt hoặc cực tiểu ngặt.

::: figure fig:jac-conjugate {fig=g8-jac-conjugate width=1.0}
Các đường trắc địa từ một điểm của ellipsoid với các bán trục $1$, $1.2$ và $1.5$, nhìn từ phía đối diện. (a) Mỗi đường trắc địa được vẽ đến điểm liên hợp đầu tiên của nó. Đường cong đậm là quỹ tích liên hợp, với bốn điểm lùi. (b) Độ dài $\rho(\alpha)$ đến điểm liên hợp. Nó có hai cực đại và hai cực tiểu.
:::

Trên một ellipsoid có ba trục khác nhau, quỹ tích liên hợp của mỗi điểm không phải là điểm rốn có đúng bốn điểm lùi. Itoh và Kiyohara đã chứng minh điều này [@itohkiyohara2004]. @exr:jac-four-cusps kiểm tra nó bằng số.

::: check chk:jac-conjugate
1. Tìm các điểm liên hợp của $p$ dọc theo một đường tròn lớn của $S^n$ có độ dài $5\pi$, cùng với các bội.
2. Cho $\exp_p$ là một vi phôi từ $B_\rho(0)$ lên ảnh của nó. Một điểm của hình cầu này có thể liên hợp với $p$ dọc theo một tia trong nó không?
3. Với số chiều $2$, quỹ tích liên hợp là gì nếu $\rho(\alpha)$ là hằng số?
:::
