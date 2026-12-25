---
title: "Các đại lượng bảo toàn"
source: content/N9-partial-differential-equations/02-transport-characteristics/05-pfo-continuity.md
source_hash: "3decfefd"
translator: agent
reviewed_by: ""
---

Phương trình vận chuyển mang các giá trị đi: số $u$ không đổi trên quỹ đạo của một hạt. Một mật độ thì hành xử khác. Nếu các hạt dồn lại gần nhau, mật độ tăng lên, dù không có hạt nào được thêm vào. Đại lượng không đổi là tổng khối lượng.

Cho $\rho(x, t)$ là mật độ của một chất di chuyển với vận tốc $b(x)$. Định luật cân bằng của N2 cho [[continuity-equation|phương trình liên tục]]
$$ \rho_t + \operatorname{div}(\rho b) = 0 . $$ {#eq:pfo-continuity}
Theo quy tắc lấy đạo hàm của tích, phương trình này là $\rho_t + b \cdot \nabla \rho = -(\operatorname{div} b) \rho$. Vậy nó là một phương trình vận chuyển có nguồn, và hai phương trình trùng nhau khi và chỉ khi $(\operatorname{div} b) \rho = 0$. Dọc theo quỹ đạo của một hạt, $z(t) = \rho(\varphi_t(\xi), t)$ thỏa mãn
$$ z' = -(\operatorname{div} b)(\varphi_t(\xi)) \, z . $$ {#eq:pfo-density-ode}
Một dòng tỏa ra làm mật độ nhỏ đi.

[[liouville-formula|Công thức Liouville]] cho nghiệm một dạng hình học. Cho $J_t(\xi) = \det D\varphi_t(\xi)$ là định thức Jacobi của dòng. Nó cho biết một thể tích nhỏ tại $\xi$ đã tăng lên bao nhiêu vào thời điểm $t$, và
$$ J_t(\xi) = \exp \int_0^t (\operatorname{div} b)(\varphi_s(\xi)) \, ds > 0 . $$ {#eq:pfo-jacobian}

::: proposition prop:pfo-continuity (Mật độ được một dòng mang đi) {lean="none: needs the Liouville formula for the Jacobian of a flow, which Mathlib does not have"}
Cho $b \colon \mathbb{R}^n \to \mathbb{R}^n$ thuộc lớp $C^2$, cho mọi nghiệm cực đại của $x' = b(x)$ tồn tại với mọi thời gian, và cho $\rho_0 \in C^1(\mathbb{R}^n)$. Khi đó @eq:pfo-continuity có đúng một nghiệm $\rho$ lớp $C^1$ trên $\mathbb{R}^n \times [0, \infty)$ với $\rho(x, 0) = \rho_0(x)$, cụ thể là
$$ \rho(x, t) = \rho_0\big( \varphi_{-t}(x) \big) \, J_{-t}(x) , \qquad J_{-t}(x) = \det D\varphi_{-t}(x) . $$ {#eq:pfo-density}
Nếu $A \subseteq \mathbb{R}^n$ đo được và $\rho_0$ khả tích trên $A$ thì
$$ \int_{\varphi_t(A)} \rho(x, t) \, dx = \int_A \rho_0(\xi) \, d\xi \qquad (t \ge 0) . $$ {#eq:pfo-mass}
:::

::: proof
Tính duy nhất. Cho $\rho$ là một nghiệm. Theo @eq:pfo-density-ode và @eq:pfo-jacobian
$$ \rho(\varphi_t(\xi), t) = \rho_0(\xi) \exp \Big( -\int_0^t (\operatorname{div} b)(\varphi_s(\xi)) \, ds \Big) = \frac{\rho_0(\xi)}{J_t(\xi)} . $$ {#eq:pfo-density-along}
Vì $\varphi_{-t} \circ \varphi_t$ là ánh xạ đồng nhất, quy tắc dây chuyền cho $J_{-t}(\varphi_t(\xi)) J_t(\xi) = 1$. Với $x = \varphi_t(\xi)$, đây chính là @eq:pfo-density.

Sự tồn tại. Theo @cor:dep-ck với $k = 2$, ánh xạ $(t, \xi) \mapsto \varphi_t(\xi)$ thuộc lớp $C^2$. Vậy $J_{-t}(x)$, một đa thức theo các đạo hàm cấp một, thuộc lớp $C^1$ theo $(x, t)$, và hàm @eq:pfo-density thuộc lớp $C^1$. Hàm này có giá trị $\rho_0$ tại $t = 0$ và thỏa mãn @eq:pfo-density-along. Lấy đạo hàm @eq:pfo-density-along theo $t$: tại điểm $(\varphi_t(\xi), t)$ ta được $\rho_t + b \cdot \nabla \rho = -(\operatorname{div} b) \rho$. Mọi điểm với $t \ge 0$ đều có dạng này.

Khối lượng. Ánh xạ $\varphi_t$ là một vi phôi $C^1$ của $\mathbb{R}^n$ với $J_t > 0$. Theo @thm:cvar-change-of-variables và @eq:pfo-density-along,
$$ \int_{\varphi_t(A)} \rho(x, t) \, dx = \int_A \rho(\varphi_t(\xi), t) \, J_t(\xi) \, d\xi = \int_A \rho_0(\xi) \, d\xi . $$
:::

Vì sao ở đây $b$ thuộc lớp $C^2$, còn trong @thm:pfo-transport chỉ cần $C^1$? Nghiệm chứa một đạo hàm của dòng. Nếu $b$ chỉ thuộc lớp $C^1$ thì $J_t$ liên tục nhưng có thể không có đạo hàm theo $x$, và khi đó $\rho$ không nhất thiết thuộc lớp $C^1$. Công thức @eq:pfo-mass vẫn đúng cho hàm $\rho$ của @eq:pfo-density.

Tập $A$ di chuyển cùng với các hạt. Vậy @eq:pfo-mass nói rằng khối lượng của một đám mây không thay đổi trong khi hình dạng của nó thay đổi.

::: example ex:pfo-compress (Một dòng nén lại)
Cho $n = 1$ và $b(x) = -x$. Mọi hạt di chuyển về phía $0$, với $\varphi_t(\xi) = e^{-t}\xi$ và $J_t = e^{-t}$. Vậy
$$ \rho(x, t) = e^{t} \rho_0(e^{t} x) . $$
Phương trình vận chuyển với cùng $b$ có nghiệm $u(x, t) = g(e^t x)$, không có thừa số đó. Trong @fig:pfo-density, mật độ ban đầu là $\rho_0(x) = e^{-x^2}$. Đám mây giữa $-1$ và $1$ co lại thành khoảng từ $-e^{-t}$ đến $e^{-t}$, và khối lượng của nó vẫn bằng $\int_{-1}^{1} e^{-x^2} dx = 1.4936$.
:::

::: figure fig:pfo-density {fig=n9-pfo-density width=0.9}
Mật độ $\rho = e^t \rho_0(e^t x)$ của @ex:pfo-compress tại $t = 0$, $0.5$ và $1$. Các vùng tô đậm là khối lượng của các hạt xuất phát trong $[-1, 1]$. Mỗi vùng có diện tích $1.4936$.
:::

Nếu $\operatorname{div} b = 0$ thì $J_t = 1$: dòng bảo toàn thể tích (@prop:dep-volume), và mật độ cùng giá trị $u$ tuân theo cùng một phương trình. Một dòng như vậy được gọi là không nén được. Phép quay có trượt của @ex:pfo-shear là một dòng như vậy. Ở đó mọi tích phân $\int h(u(x, t)) \, dx$ trên $\mathbb{R}^n$ là hằng theo thời gian, khi nó tồn tại (@exr:pfo-square-integral).

::: check chk:pfo-continuity
1. Cho $b(x) = x$ trên $\mathbb{R}^3$. Tính $J_t$, và giải @eq:pfo-continuity.
2. Cho $n = 1$ và cho $\rho$ là một nghiệm với $\rho_0 > 0$. Chứng tỏ rằng $\int_{\varphi_t(\xi_1)}^{\varphi_t(\xi_2)} \rho \, dx$ là hằng, dùng @eq:pfo-continuity và đạo hàm của một tích phân có các cận di động.
3. Trường $b(x) = (x_2, -\sin x_1)$ trên $\mathbb{R}^2$ có không nén được không?
:::
