---
title: "Các xuyến"
source: content/G12-lie-groups/08-maximal-tori/02-mtor-tori.md
source_hash: "9c42fcf3"
translator: agent
reviewed_by: ""
---

Ta gọi một nhóm Lie đẳng cấu với $U(1)^r$, với một $r \ge 0$ nào đó, là một xuyến. Theo @thm:gexp-abelian, đó là các nhóm Lie abel compact liên thông. Nhóm tầm thường là xuyến với $r = 0$.

## Các dàn và các đặc trưng

Cho $T$ là một xuyến với đại số Lie $\mathfrak{t}$ có số chiều $r$. Theo @thm:gexp-abelian, ánh xạ $\exp \colon \mathfrak{t} \to T$ là một đồng cấu lên $T$ với hạt nhân rời rạc. Với một nhóm các ma trận unita, các phần tử của $\mathfrak{t}$ có các trị riêng thuần ảo. Vậy tốt hơn là làm việc với không gian vectơ thực $i\mathfrak{t} \subset \mathfrak{t}_{\mathbb{C}}$, nơi các trị riêng là thực. Đặt
$$ X_*(T) = \{ H \in i\mathfrak{t} : \exp(2\pi iH) = e \} , \qquad X^*(T) = \{ \lambda \in i\mathfrak{t}^* : \lambda(H) \in \mathbb{Z} \text{ với mọi } H \in X_*(T) \} . $$ {#eq:mtor-lattices}
Ở đây $i\mathfrak{t}^*$ là không gian các ánh xạ tuyến tính $\lambda \colon \mathfrak{t}_{\mathbb{C}} \to \mathbb{C}$ có giá trị thực trên $i\mathfrak{t}$. Với $T = U(1)^r$, tập thứ nhất gồm các ma trận đường chéo với các phần tử nguyên. Vậy $X_*(T)$ có một cơ sở $H_1, \dots, H_r$ cũng là một cơ sở của $i\mathfrak{t}$, và $X^*(T)$ là tập các $\lambda$ với các giá trị nguyên $m_j = \lambda(H_j)$. Các phần tử của $X_*(T)$ là các [đối đặc trưng]{.idx} của $T$: một phần tử $H$ như vậy cho đồng cấu $e^{is} \mapsto \exp(isH)$ từ $U(1)$ vào $T$.

Cho $\chi \colon T \to U(1)$ là một đồng cấu liên tục. Nó trơn theo @thm:gexp-continuous-smooth, nên $\chi(\exp H) = e^{\lambda(H)}$ với $H \in \mathfrak{t}$, trong đó $\lambda$ là một ánh xạ tuyến tính có giá trị thuần ảo trên $\mathfrak{t}$. Ta mở rộng $\lambda$ thành một ánh xạ tuyến tính phức trên $\mathfrak{t}_{\mathbb{C}}$. Khi đó $\lambda$ thực trên $i\mathfrak{t}$. Với $H \in X_*(T)$, ta được $e^{2\pi i\lambda(H)} = \chi(e) = 1$, nên $\lambda \in X^*(T)$. Đảo lại, mỗi $\lambda \in X^*(T)$ cho một đồng cấu theo cách này. Ta viết nó là $e^\lambda$. Vậy
$$ e^\lambda(\exp H) = e^{\lambda(H)} \;\; (H \in \mathfrak{t}) , \qquad e^\lambda\Big( \exp\Big( 2\pi i \sum_j x_jH_j \Big) \Big) = e^{2\pi i(m_1x_1 + \dots + m_rx_r)} . $$ {#eq:mtor-character}
Các phần tử của $X^*(T)$ là các [trọng]{.idx} nguyên của $T$, và $e^{\lambda + \mu} = e^\lambda e^\mu$.

::: example ex:mtor-diagonal (Các ma trận đường chéo)
Cho $T$ là nhóm các ma trận đường chéo trong $U(n)$. Khi đó $i\mathfrak{t}$ gồm các ma trận đường chéo thực $H$, và ta viết $\theta_j(H)$ cho phần tử thứ $j$. Vậy $\exp(iH) = \operatorname{diag}(e^{i\theta_1}, \dots, e^{i\theta_n})$. $X_*(T)$ gồm các $H$ có các phần tử nguyên. $X^*(T)$ gồm các $m_1\theta_1 + \dots + m_n\theta_n$ với các số nguyên $m_j$. Với $SU(n)$, tổng các phần tử của $H$ là $0$. Khi đó $\theta_1 + \dots + \theta_n = 0$ trên $i\mathfrak{t}$, nên các số nguyên $m_j$ khác nhau có thể cho cùng một trọng.
:::

## Một phần tử sinh ra một xuyến

::: definition def:mtor-generator (Phần tử sinh tôpô)
Một phần tử $t$ của một xuyến $T$ là một **phần tử sinh tôpô** của $T$ nếu tập các lũy thừa $t^n$, $n \in \mathbb{Z}$, của nó trù mật trong $T$.
:::

::: lean def:mtor-generator
:::

::: theorem thm:mtor-kronecker (Định lý Kronecker) {lean="none: Mathlib không có định lý Kronecker cho các xuyến"}
Cho $T$ là một xuyến có số chiều $r$, và cho $t = \exp(2\pi i\sum_j x_jH_j)$ với $x \in \mathbb{R}^r$.

1. Phần tử $t$ là một phần tử sinh tôpô của $T$ khi và chỉ khi $e^\lambda(t) \ne 1$ với mỗi $\lambda \ne 0$ trong $X^*(T)$. Điều này đúng khi và chỉ khi các số $1, x_1, \dots, x_r$ độc lập tuyến tính trên $\mathbb{Q}$.
2. Các phần tử không phải là phần tử sinh tôpô tạo thành một tập có độ đo $0$ đối với độ đo Haar của $T$. Nói riêng, mỗi xuyến có một phần tử sinh tôpô, và các phần tử sinh tôpô trù mật.
:::

::: proof
*Phần 1.* Cho $S$ là bao đóng của tập các lũy thừa của $t$. Đây là một nhóm con đóng. Nếu $e^\lambda(t) = 1$ với $\lambda \ne 0$ thì $e^\lambda = 1$ trên $S$. Nhưng $e^\lambda$ không là hằng trên $T$, nên $S \ne T$.

Bây giờ cho $S \ne T$. Nhóm $T/S$ là một nhóm Lie abel compact liên thông (@cor:gsub-quotient-group), nên nó là một xuyến. Nó không tầm thường, nên nó đẳng cấu với $U(1)^k$ với $k \ge 1$, và nó có một đồng cấu liên tục vào $U(1)$ không là hằng. Hợp thành của đồng cấu này với $T \to T/S$ là một $e^\lambda$ với $\lambda \ne 0$ và $e^\lambda(t) = 1$.

Theo @eq:mtor-character, $e^\lambda(t) = 1$ có nghĩa là $m_1x_1 + \dots + m_rx_r$ là một số nguyên. Một hệ thức như vậy với các số nguyên $m_j$ không cùng bằng $0$ tồn tại khi và chỉ khi $1, x_1, \dots, x_r$ phụ thuộc tuyến tính trên $\mathbb{Q}$. Để thấy điều này, nhân một hệ thức hữu tỉ với một mẫu số chung. Trong hệ thức đó, không phải mọi $x_j$ đều có hệ số $0$.

*Phần 2.* Cho $\lambda \ne 0$. Ánh xạ $e^\lambda \colon T \to U(1)$ là toàn ánh, vì ảnh của nó liên thông và chứa nhiều hơn một điểm. Với $k = 1, 2, 3, \dots$ chọn $c_k$ với $e^\lambda(c_k) = e^{2\pi i/k}$. Các lớp kề $c_k\ker e^\lambda$ rời nhau, và chúng có cùng độ đo, vì độ đo của $T$ bất biến. Tổng khối lượng là $1$, nên $\ker e^\lambda$ có độ đo $0$. Tập $X^*(T)$ đếm được. Theo phần 1, tập đang xét là một hợp đếm được của các tập $\ker e^\lambda$ với $\lambda \ne 0$. Một tập mở không rỗng có độ đo dương (@thm:lhaa-haar), nên nó chứa một phần tử sinh tôpô.
:::

Với $r = 1$, đây là một sự kiện về đường tròn: các lũy thừa của $e^{2\pi ix}$ trù mật khi và chỉ khi $x$ vô tỉ. @fig:mtor-kronecker cho thấy tác dụng của một hệ thức ẩn.

::: figure fig:mtor-kronecker {fig=g12-mtor-kronecker width=1.0}
$200$ lũy thừa đầu tiên của $t$ trong xuyến $U(1)^2$, được vẽ thành một hình vuông có các cạnh đối được dán với nhau. Bên trái: $x = (\sqrt2, \sqrt3)$, một phần tử sinh tôpô. Bên phải: $x = (\sqrt2, \sqrt2 + \frac12)$. Ở đây $2x_1 - 2x_2$ là một số nguyên, nên các lũy thừa ở lại trên hai đường cong kín.
:::

Nếu $t$ là một phần tử sinh tôpô thì $t^k$ cũng vậy với mỗi $k \ne 0$, vì $1, kx_1, \dots, kx_r$ cũng độc lập. Ta sẽ dùng điều này với $k = 2$.

## Các xuyến tối đại

Cho $G$ là một nhóm Lie compact. Một xuyến trong $G$ là một nhóm con đóng của $G$ đồng thời là một xuyến.

::: definition def:mtor-maximal-torus (Xuyến tối đại)
Một **xuyến tối đại của nhóm compact** $G$ là một xuyến $T \subseteq G$ sao cho không xuyến nào trong $G$ chứa $T$, trừ chính $T$.
:::

::: lean def:mtor-maximal-torus
:::

::: proposition prop:mtor-maximal (Các xuyến tối đại và các đại số con abel tối đại) {lean="none: chứng minh cần ánh xạ mũ của một nhóm Lie, mà Mathlib không có"}
Cho $G$ là một nhóm Lie compact.

1. Nếu $\mathfrak{a}$ là một đại số con abel tối đại của $\mathfrak{g}$ thì $\exp\mathfrak{a}$ là một xuyến tối đại của $G$ với đại số Lie $\mathfrak{a}$.
2. Một xuyến $T \subseteq G$ là tối đại khi và chỉ khi $\mathfrak{t}$ là một đại số con abel tối đại của $\mathfrak{g}$.
3. Mỗi xuyến trong $G$ nằm trong một xuyến tối đại, và mỗi $X \in \mathfrak{g}$ nằm trong đại số Lie của một xuyến tối đại.
:::

::: proof
*Phần 1.* Theo @lem:gexp-commuting, tập $\exp\mathfrak{a}$ là một nhóm con abel, và nó liên thông. Bao đóng $A$ của nó là một nhóm abel compact liên thông, và là một nhóm Lie theo @thm:gsub-closed-subgroup. Vậy $A$ là một xuyến. Đại số Lie của nó là abel và chứa $\mathfrak{a}$. Vì $\mathfrak{a}$ tối đại, hai đại số này bằng nhau. Bây giờ $A = \exp\mathfrak{a}$ theo @thm:gexp-abelian, nên tập $\exp\mathfrak{a}$ vốn đã đóng. Nếu một xuyến $T'$ chứa $A$ thì đại số Lie của nó là abel và chứa $\mathfrak{a}$, nên nó là $\mathfrak{a}$. Do đó $T' = \exp\mathfrak{a} = A$.

*Các phần 2 và 3.* Nếu $\mathfrak{t}$ là abel tối đại thì $T = \exp\mathfrak{t}$ là một xuyến tối đại theo phần 1. Cho $T$ là một xuyến bất kỳ trong $G$. Trong các đại số con abel chứa $\mathfrak{t}$, lấy một đại số $\mathfrak{a}$ có số chiều lớn nhất. Nó là abel tối đại, và $T = \exp\mathfrak{t} \subseteq \exp\mathfrak{a}$. Đây là một xuyến tối đại. Nếu chính $T$ tối đại thì $T = \exp\mathfrak{a}$ và $\mathfrak{t} = \mathfrak{a}$. Với $X \in \mathfrak{g}$, dùng đại số con abel $\mathbb{R}X$ thay cho $\mathfrak{t}$.
:::

::: example ex:mtor-classical-tori (Các xuyến của các nhóm cổ điển)
Các nhóm sau là các xuyến tối đại:

- trong $U(n)$ và $SU(n)$, các ma trận đường chéo;
- trong $SO(2n)$ và $SO(2n + 1)$, các ma trận $R(\theta_1, \dots, \theta_n)$;
- trong $Sp(n)$, các ma trận đường chéo với các phần tử $e^{i\theta_1}, \dots, e^{i\theta_n}$ trong $\mathbb{C} \subset \mathbb{H}$.

Theo @prop:mtor-maximal, chỉ cần chứng minh rằng một ma trận $X \in \mathfrak{g}$ giao hoán với $\mathfrak{t}$ thì nằm trong $\mathfrak{t}$. Với $U(n)$ và $SU(n)$, cho $D \in \mathfrak{t}$ có các phần tử khác nhau. Một ma trận giao hoán với $D$ giữ bất biến các không gian riêng của nó, nên là ma trận đường chéo. Với $SO(m)$, cho $D \in \mathfrak{t}$ xoay các mặt phẳng tọa độ với các tốc độ khác nhau $\theta_j > 0$. Khi đó $X$ giữ bất biến các không gian riêng của $D^2$, là các mặt phẳng tọa độ, và với $m$ lẻ còn có trục cuối cùng. Một ma trận phản đối xứng $2 \times 2$ là đạo hàm của $R(\theta)$ nhân với một số, và một ma trận phản đối xứng $1 \times 1$ là $0$. Vậy $X \in \mathfrak{t}$. Với $Sp(n)$, cho $D$ có các phần tử $i\theta_j$ với các $\theta_j > 0$ khác nhau. Phần tử của $X$ ở hàng $p$ và cột $q$ là $a + b\mathbf{j}$ với $a, b \in \mathbb{C}$. Vì $\mathbf{j}i = -i\mathbf{j}$, phương trình $DX = XD$ nói rằng $\theta_pa = \theta_qa$ và $\theta_pb = -\theta_qb$. Vậy $b = 0$, và $a = 0$ với $p \ne q$.
:::

Móc của $\mathfrak{so}(3)$ là tích có hướng, nên hai phần tử giao hoán khi và chỉ khi chúng song song. Do đó các đại số con abel tối đại là các đường thẳng, và các xuyến tối đại của $SO(3)$ là các nhóm gồm các phép xoay quanh một trục. @fig:mtor-tori cho thấy ba xuyến trong số đó.

::: figure fig:mtor-tori {fig=g12-mtor-tori width=0.75}
Ba xuyến tối đại của $SO(3)$. Một phép xoay góc $\theta$ quanh vectơ đơn vị $u$ được vẽ là điểm $\theta u$ của một quả cầu bán kính $\pi$. Hai điểm đối nhau của mặt cầu là cùng một phép quay, nên mỗi đường kính là một đường cong kín. Một phép quay $g$ đưa xuyến của trục $u$ đến xuyến của trục $gu$.
:::

::: pitfall pit:mtor-four-group (Một nhóm giao hoán có thể không nằm trong xuyến nào)
Bốn ma trận $\operatorname{diag}(\pm1, \pm1, \pm1)$ với định thức $1$ tạo thành một nhóm con abel của $SO(3)$. Ba ma trận khác $I$ trong số đó là các phép xoay góc $180^\circ$ quanh ba trục tọa độ. Một xuyến tối đại của $SO(3)$ chứa đúng một phép xoay góc $180^\circ$. Vậy không xuyến nào chứa nhóm này, và các định lý dưới đây sai với các nhóm con giao hoán không liên thông.
:::

::: check chk:mtor-tori
1. $(e^i, e^{2i})$ có phải là một phần tử sinh tôpô của $U(1)^2$ không? $e^i$ có phải là một phần tử sinh tôpô của $U(1)$ không?
2. Tìm $X_*(T)$ và $X^*(T)$ với xuyến đường chéo của $SU(2)$.
3. Các xuyến tối đại của một nhóm hữu hạn, và của một xuyến, là gì?
:::
