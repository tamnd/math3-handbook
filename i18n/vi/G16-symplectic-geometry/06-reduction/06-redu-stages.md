---
title: "Các mức khác và các giai đoạn"
source: content/G16-symplectic-geometry/06-reduction/06-redu-stages.md
source_hash: "3266b270"
translator: agent
reviewed_by: ""
---

Định lý của các mục trước rút gọn tại giá trị $0$ hoặc tại một giá trị trung tâm. Với một nhóm không giao hoán, phần lớn các giá trị không phải là trung tâm. Ta cũng hỏi điều gì xảy ra nếu ta chia theo hai bước, hoặc nếu ta lấy một phân thớ đối tiếp xúc tại một giá trị khác $0$.

## Một giá trị bất kỳ của ánh xạ mômen

Cho nhóm compact $G$ tác động lên $(M, \omega)$ với ánh xạ mômen đẳng biến $\mu$, và cho $\eta \in \mathfrak{g}^*$. Nếu $\eta$ không phải là trung tâm, thì $G$ không giữ nguyên mức $\mu^{-1}(\eta)$. Chỉ nhóm con ổn định $G_\eta$ đối với tác động đối phụ hợp mới giữ nguyên nó. Một thủ thuật đưa $\eta$ trở về $0$. Cho $\mathcal{O}$ là quỹ đạo đối phụ hợp của $\eta$ với dạng $\omega_{\mathcal{O}}$ của nó (@thm:momt-kks), và cho $\mathcal{O}^-$ là cùng đa tạp đó với dạng $-\omega_{\mathcal{O}}$. Phép bao hàm là một ánh xạ mômen đối với $\omega_{\mathcal{O}}$, nên ánh xạ đối của nó là một ánh xạ mômen đối với $-\omega_{\mathcal{O}}$. Khi đó $G$ tác động lên $M \times \mathcal{O}^-$ bởi $g(x, \zeta) = (gx, g \cdot \zeta)$, với ánh xạ mômen đẳng biến
$$ \nu(x, \zeta) = \mu(x) - \zeta . $$ {#eq:redu-shifted}

::: proposition prop:redu-shifting (Thủ thuật dịch chuyển) {lean="none: Mathlib has no moment maps and no coadjoint orbits"}
Cho $\mu^{-1}(\eta)$ khác rỗng. Nhóm $G_\eta$ tác động tự do lên $\mu^{-1}(\eta)$ khi và chỉ khi $G$ tác động tự do lên $\nu^{-1}(0)$. Trong trường hợp này $\mu^{-1}(\eta)/G_\eta$ là một đa tạp có số chiều $\dim M - \dim G - \dim G_\eta$, và nó có đúng một dạng $\omega_\eta$ mà dạng kéo lùi của nó lên $\mu^{-1}(\eta)$ là hạn chế của $\omega$. Ánh xạ $x \mapsto (x, \eta)$ cảm sinh một vi phôi symplectic từ $(\mu^{-1}(\eta)/G_\eta, \omega_\eta)$ đến $(M \times \mathcal{O}^-)//G$.
:::

::: proof
*Tính tự do.* Cho $\nu(x, \zeta) = 0$ và $\zeta = h \cdot \eta$. Nhóm con ổn định của $(x, \zeta)$ liên hợp với nhóm con ổn định của $h^{-1}(x, \zeta) = (h^{-1}x, \eta)$. Vậy ta xét một điểm $(x, \eta)$ với $\mu(x) = \eta$. Nếu $gx = x$, thì $g \cdot \eta = \mu(gx) = \eta$. Vậy nhóm con ổn định của $(x, \eta)$ trong $G$ là nhóm con ổn định của $x$ trong $G_\eta$.

*Thương.* Tại một điểm của $\mu^{-1}(\eta)$, nhóm con ổn định trong $G$ là tầm thường, nên $\mu$ là một phép ngập ở đó, và $\mu^{-1}(\eta)$ là một đa tạp con nhúng có số chiều $\dim M - \dim G$. Nhóm con đóng $G_\eta$ là một nhóm Lie compact (@thm:lgp-closed-subgroup và phần lời sau nó). Nó tác động tự do lên mức, nên @thm:redu-quotient cho đa tạp và số chiều.

*Ánh xạ.* Cho $j(x) = (x, \eta)$. Nó đưa $\mu^{-1}(\eta)$ vào $\nu^{-1}(0)$ và đưa các quỹ đạo của $G_\eta$ vào các quỹ đạo của $G$. Vậy nó cảm sinh một ánh xạ trơn $\bar j$ giữa các thương. Mỗi quỹ đạo trong $\nu^{-1}(0)$ chứa một điểm $(x, \eta)$, và hai điểm như vậy của cùng một quỹ đạo khác nhau bởi một phần tử của $G_\eta$. Vậy $\bar j$ là song ánh. Nếu $v$ tiếp xúc với $\mu^{-1}(\eta)$ và $(v, 0)$ tiếp xúc với một quỹ đạo của $G$, thì $(v, 0) = (\xi_M(x), \xi \cdot \eta)$ với một $\xi$ nào đó. Vậy $\xi \in \mathfrak{g}_\eta$, và $v$ tiếp xúc với quỹ đạo của $G_\eta$. Do đó $d\bar j$ là đơn ánh. Hai số chiều bằng nhau, vì $\dim\mathcal{O} = \dim G - \dim G_\eta$. Vậy $\bar j$ là một vi phôi.

*Dạng.* Dạng $\omega_{\mathcal{O}}$ bằng $0$ trên thành phần thứ hai không đổi, nên $j^*(\omega \oplus -\omega_{\mathcal{O}})$ là hạn chế của $\omega$. Vậy dạng kéo lùi của dạng rút gọn bởi $\bar j$ là dạng $\omega_\eta$ của mệnh đề, và nó là duy nhất như trong @lem:redu-basic-forms.
:::

Ta viết $M//_\eta G$ cho không gian rút gọn này. Với một $\eta$ trung tâm, quỹ đạo là một điểm, và ta trở lại @eq:redu-central-level.

::: example ex:redu-angular-momentum (Một mômen động lượng cho trước)
Cho $M = T^*\mathbb{R}^3$ với nhóm $SO(3)$ và $\mu(q, p) = q \times p$. Cho $\eta \ne 0$. Ở nơi $q \times p = \eta$, các vectơ $q$ và $p$ độc lập, nên chỉ $I$ giữ nguyên cả hai. Nhóm con ổn định $G_\eta$ gồm các phép quay quanh $\eta$. Vậy ta cố định ba số và chia cho một đường tròn, và số chiều là $6 - 3 - 1 = 2$. Chuyển động trong mặt phẳng trực giao với $\eta$ được mô tả bởi khoảng cách $r = \lvert q\rvert$ và động lượng của nó (@exr:redu-central-force).
:::

## Hai nhóm, nhóm này sau nhóm kia

Cho $G = G_1 \times G_2$ là một tích của các nhóm compact. Ánh xạ mômen của nó có hai thành phần $\mu = (\mu_1, \mu_2)$, là các ánh xạ mômen của $G_1$ và $G_2$. Tác động đối phụ hợp của $(g_1, g_2)$ lên $\mathfrak{g}_1^* \oplus \mathfrak{g}_2^*$ là $(g_1 \cdot \eta_1, g_2 \cdot \eta_2)$. Vì $\mu$ là đẳng biến, $\mu_2$ không thay đổi dưới $G_1$, và $\mu_1$ không thay đổi dưới $G_2$.

::: theorem thm:redu-stages (Rút gọn theo giai đoạn) {lean="none: Mathlib has no moment maps and no quotient manifolds"}
Cho $G = G_1 \times G_2$ tác động lên $(M, \omega)$ với ánh xạ mômen đẳng biến $\mu = (\mu_1, \mu_2)$. Cho $G_1$ tác động tự do lên $\mu_1^{-1}(0)$, cho $G$ tác động tự do lên $\mu^{-1}(0)$, và cho $\mu^{-1}(0)$ khác rỗng. Khi đó $G_2$ tác động lên $M_1 = M//G_1$ với một ánh xạ mômen đẳng biến $\bar\mu_2$ đến từ $\mu_2$. Nó tác động tự do lên $\bar\mu_2^{-1}(0)$, và
$$ (M//G_1)//G_2 \cong M//(G_1 \times G_2) $$ {#eq:redu-stages}
như các đa tạp symplectic.
:::

::: proof
Cho $\pi_1 \colon \mu_1^{-1}(0) \to M_1$ là phép chiếu và $\omega_1$ là dạng của $M_1$. Các tác động của $G_1$ và $G_2$ giao hoán, và $G_2$ giữ nguyên $\mu_1^{-1}(0)$. Vậy $G_2$ tác động lên $M_1$ với $g_2\pi_1(x) = \pi_1(g_2x)$. Tác động này trơn theo @cor:sie-characteristic, vì $G_2 \times \mu_1^{-1}(0) \to G_2 \times M_1$ là một phép ngập toàn ánh. Nó giữ nguyên $\omega_1$, vì $\pi_1^*\omega_1$ là hạn chế của $\omega$.

Hàm $\mu_2$ bất biến dưới $G_1$, nên $\mu_2 = \bar\mu_2 \circ \pi_1$ trên $\mu_1^{-1}(0)$ với một ánh xạ trơn $\bar\mu_2$. Với $\xi \in \mathfrak{g}_2$, ánh xạ $d\pi_1$ đưa $\xi_M$ đến $\xi_{M_1}$, nên
$$ \pi_1^*\bigl( \omega_1(\xi_{M_1}, \cdot) \bigr) = \omega(\xi_M, \cdot) = d\langle\mu_2, \xi\rangle = \pi_1^*\,d\langle\bar\mu_2, \xi\rangle $$
trên mức. Vì $\pi_1^*$ là đơn ánh, $\bar\mu_2$ là một ánh xạ mômen. Nó đẳng biến vì $\mu_2$ đẳng biến.

Nghịch ảnh của $\bar\mu_2^{-1}(0)$ dưới $\pi_1$ là $\mu^{-1}(0)$. Nếu $g_2\pi_1(x) = \pi_1(x)$ với một điểm $x$ của $\mu^{-1}(0)$, thì $g_2x = g_1x$ với một $g_1 \in G_1$ nào đó. Vậy $(g_1^{-1}, g_2)$ giữ nguyên $x$, và $g_2 = e$. Vậy tác động lên $\bar\mu_2^{-1}(0)$ là tự do.

Ánh xạ hợp $\mu^{-1}(0) \to \bar\mu_2^{-1}(0) \to M_1//G_2$ là một phép ngập toàn ánh, và các thớ của nó là các quỹ đạo của $G$. Vậy nó cảm sinh một vi phôi từ $M//G$ đến $M_1//G_2$. Các dạng kéo lùi của cả hai dạng rút gọn lên $\mu^{-1}(0)$ là hạn chế của $\omega$, nên vi phôi này giữ nguyên các dạng.
:::

Nếu $G$ tác động tự do lên $\mu^{-1}(0)$, thì không suy ra được rằng $G_1$ tác động tự do lên tập lớn hơn $\mu_1^{-1}(0)$. Vì vậy định lý đòi hỏi cả hai điều.

## Một từ trường từ một mức

Đường tròn $S^1 = \mathbb{R}/\mathbb{Z}$ tác động tự do lên một đa tạp $Q$. Cho $\xi_Q$ là trường của phần tử sinh $1 \in \mathbb{R}$, nên dòng của nó có chu kỳ $1$. Ánh xạ mômen trên $T^*Q$ là $\mu(q, p) = p(\xi_Q(q))$. Tại mức $0$, không gian rút gọn là $T^*B$ với $B = Q/S^1$. Nó là gì tại một mức $c \ne 0$?

Ở đây một *dạng liên thông* là một $1$-dạng $\alpha$ trên $Q$ bất biến dưới đường tròn và thỏa mãn $\alpha(\xi_Q) = 1$. Với một mêtric bất biến $\langle\cdot, \cdot\rangle$ trên $Q$, dạng $\alpha = \langle\xi_Q, \cdot\rangle/\langle\xi_Q, \xi_Q\rangle$ là một dạng như vậy. Theo công thức Cartan (@thm:dfm-cartan) $i_{\xi_Q}d\alpha = \mathcal{L}_{\xi_Q}\alpha - d(1) = 0$. Vậy $d\alpha$ là cơ sở, và
$$ d\alpha = \rho^*\beta $$ {#eq:redu-curvature}
với đúng một $2$-dạng đóng $\beta$ trên $B$, trong đó $\rho \colon Q \to B$ là phép chiếu (@lem:redu-basic-forms).

::: proposition prop:redu-magnetic (Số hạng từ) {lean="none: Mathlib has no symplectic form on a cotangent bundle"}
Cho $\alpha$ là một dạng liên thông trên $Q$ với $d\alpha = \rho^*\beta$. Với mỗi $c \in \mathbb{R}$, không gian rút gọn $T^*Q//_cS^1$ vi phôi symplectic với $T^*B$ mang dạng
$$ \omega_B - c\,\tau^*\beta , $$ {#eq:redu-magnetic}
trong đó $\omega_B = -d\lambda_B$ là dạng chính tắc và $\tau \colon T^*B \to B$ là phép chiếu.
:::

::: proof
Ánh xạ $A(q, p) = (q, p + c\,\alpha_q)$ là một vi phôi từ $\mu^{-1}(0)$ đến $\mu^{-1}(c)$, vì $\alpha(\xi_Q) = 1$. Nó giao hoán với đường tròn, vì $\alpha$ bất biến. Cho $\tau_Q \colon T^*Q \to Q$ là phép chiếu. Theo định nghĩa của dạng chính tắc bậc một $A^*\lambda = \lambda + c\,\tau_Q^*\alpha$, nên
$$ A^*\omega = \omega - c\,\tau_Q^*d\alpha = \omega - c\,\tau_Q^*\rho^*\beta $$ {#eq:redu-momentum-shift}
trên $\mu^{-1}(0)$. Ánh xạ $\Psi$ của @thm:redu-cotangent thỏa mãn $\Psi^*\omega_B = \omega$ trên $\mu^{-1}(0)$ và $\tau \circ \Psi = \rho \circ \tau_Q$. Vậy vế phải là $\Psi^*(\omega_B - c\,\tau^*\beta)$. Do đó $\Psi \circ A^{-1} \colon \mu^{-1}(c) \to T^*B$ có các quỹ đạo làm các thớ, và nó kéo lùi dạng @eq:redu-magnetic về hạn chế của $\omega$.
:::

Không gian rút gọn không phụ thuộc vào $\alpha$, nhưng sự đồng nhất nó với $T^*B$ thì có. Một dạng liên thông khác là $\alpha' = \alpha + \rho^*a$ với một $1$-dạng $a$ trên $B$, và $\beta' = \beta + da$. Hai phép đồng nhất khác nhau bởi ánh xạ $\bar p \mapsto \bar p - c\,a$ của $T^*B$. Vậy chỉ lớp của $\beta$ có ý nghĩa.

::: example ex:redu-magnetic-plane (Một hạt tích điện trong mặt phẳng)
Cho $Q = \mathbb{R}^2 \times S^1$ với các tọa độ $(x, y, \theta)$, $\theta \in \mathbb{R}/\mathbb{Z}$, và $\alpha = d\theta + \frac{b}{2}(x\,dy - y\,dx)$ với một hằng số $b$. Khi đó $\beta = b\,dx \wedge dy$. Với $h = \frac12(p_x^2 + p_y^2)$ và dạng @eq:redu-magnetic, các phương trình là
$$ x' = p_x , \quad y' = p_y , \quad p_x' = cb\,p_y , \quad p_y' = -cb\,p_x . $$ {#eq:redu-magnetic-motion}
Vận tốc quay với tốc độ góc không đổi $cb$, nên với $cb \ne 0$ các quỹ đạo là các đường tròn. Đây là chuyển động của một hạt có điện tích $c$ trong một từ trường không đổi $b$. Điện tích là giá trị của ánh xạ mômen của một đường tròn ẩn.
:::

::: check chk:redu-stages
1. Cho $G = SO(3)$ tác động tự do lên $\mu^{-1}(\eta)$ với $\eta \ne 0$. Số chiều $\dim M//_\eta G$ là bao nhiêu?
2. Trong @thm:redu-stages, cho $M_2 = M//G_2$. Bạn cần thêm giả thiết nào cho $M_2//G_1$?
3. Kiểm tra phương trình thứ ba của @eq:redu-magnetic-motion từ $\omega(X_h, \cdot) = dh$.
:::
