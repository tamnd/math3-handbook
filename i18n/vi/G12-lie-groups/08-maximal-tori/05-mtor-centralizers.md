---
title: "Các tâm hóa tử và các lớp liên hợp"
source: content/G12-lie-groups/08-maximal-tori/05-mtor-centralizers.md
source_hash: "f074a688"
translator: agent
reviewed_by: ""
---

Những phần tử nào giao hoán với một xuyến $S \subseteq G$ cho trước? Chúng tạo thành tâm hóa tử $Z_G(S)$, một nhóm con đóng. Trong chứng minh dưới đây, một xuyến và thêm một phần tử được đặt chung vào một xuyến tối đại.

::: theorem thm:mtor-centralizer (Các tâm hóa tử của các xuyến) {lean="none: chứng minh cần tính liên hợp của các xuyến tối đại, mà thư viện này chưa phát biểu"}
Cho $G$ là một nhóm Lie compact liên thông, và cho $S \subseteq G$ là một xuyến.

1. Nếu $x \in G$ giao hoán với mỗi phần tử của $S$ thì một xuyến tối đại nào đó của $G$ chứa $S$ và $x$.
2. $Z_G(S)$ liên thông. Nó là hợp của các xuyến tối đại của $G$ chứa $S$.
3. Nếu $T$ là một xuyến tối đại thì $Z_G(T) = T$. Vậy chỉ phần tử đơn vị của $W$ giữ cố định mọi phần tử của $T$.
:::

::: proof
*Phần 1.* Cho $A$ là bao đóng của nhóm mà $S$ và $x$ sinh ra. Nó là một nhóm Lie abel compact, nhưng không nhất thiết liên thông. Thành phần đơn vị $A_0$ của nó là một xuyến, và chứa $S$. Nhóm thương $A/A_0$ hữu hạn, vì các lớp kề của $A_0$ mở. Hợp của các lớp kề $x^kA_0$ là một hợp hữu hạn các tập đóng, nên nó đóng. Nó chứa $S$ và $x$, nên nó là $A$. Do đó $A/A_0$ là nhóm cyclic, và lớp của $x$ sinh ra nó. Cho $m$ là cấp của nó. Vậy $x^m \in A_0$.

Cho $t_0$ là một phần tử sinh tôpô của $A_0$. Phần tử $t_0x^{-m}$ nằm trong xuyến $A_0$. Vì $\exp$ ánh xạ đại số Lie của $A_0$ lên $A_0$, có một $a \in A_0$ với $a^m = t_0x^{-m}$. Đặt $y = xa$. Khi đó $y^m = x^ma^m = t_0$. Cho $B$ là bao đóng của tập các lũy thừa của $y$. Nó chứa các lũy thừa của $t_0$, nên nó chứa $A_0$. Nói riêng $a \in B$, và vì vậy $x = ya^{-1} \in B$. Theo @thm:mtor-conjugacy, phần tử $y$ nằm trong một xuyến tối đại của $G$. Xuyến này đóng, nên nó chứa $B$, và cùng với đó chứa $S$ và $x$.

*Phần 2.* Theo phần 1, mỗi $x \in Z_G(S)$ nằm trong một xuyến tối đại chứa $S$. Một xuyến tối đại chứa $S$ là abel, nên nó nằm trong $Z_G(S)$. Nó liên thông và chứa $e$. Một hợp của các tập liên thông có một điểm chung là liên thông.

*Phần 3.* Xuyến tối đại duy nhất chứa $T$ là $T$. Nếu $nT \in W$ giữ cố định mọi phần tử của $T$ thì $n \in Z_G(T) = T$.
:::

Với một phần tử của $G$, tâm hóa tử có thể có nhiều hơn một thành phần.

::: example ex:mtor-centralizer-so3 (Một tâm hóa tử không liên thông)
Cho $s = \operatorname{diag}(-1, -1, 1) \in SO(3)$, phép xoay góc $180^\circ$ quanh trục $z$. Một phép quay giao hoán với $s$ khi và chỉ khi nó giữ bất biến các không gian riêng của $s$, là mặt phẳng $z = 0$ và trục $z$. Vậy $Z_G(s)$ là nhóm $N(T)$ của @ex:mtor-weyl-su2. Nó đẳng cấu với $O(2)$ và có hai thành phần. Trong định lý, $S$ là một xuyến, còn nhóm $\{I, s\}$ thì không.
:::

## Các phần tử liên hợp của xuyến

::: proposition prop:mtor-conjugate-in-t (Phép liên hợp trong một xuyến tối đại) {lean="none: chứng minh cần tính liên hợp của các xuyến tối đại, mà thư viện này chưa phát biểu"}
Cho $s, t \in T$ liên hợp với nhau trong $G$. Khi đó có một $w \in W$ với $t = ws$.
:::

::: proof
Cho $t = gsg^{-1}$. Xuyến $T$ chứa $s$, nên $T \subseteq Z_G(s)$. Với $u \in T$, phần tử $g^{-1}ug$ giao hoán với $g^{-1}tg = s$. Vậy cũng có $g^{-1}Tg \subseteq Z_G(s)$. Cho $K$ là thành phần đơn vị của $Z_G(s)$. Nó là một nhóm Lie compact liên thông. Cả hai xuyến liên thông, nên cả hai nằm trong $K$. Chúng tối đại trong $G$, nên chúng tối đại trong $K$. Theo @thm:mtor-conjugacy cho nhóm $K$, có một $h \in K$ với
$$ h(g^{-1}Tg)h^{-1} = T . $$ {#eq:mtor-two-tori}
Đặt $n = gh^{-1}$. Từ @eq:mtor-two-tori ta được $nTn^{-1} = g(h^{-1}Th)g^{-1} = g(g^{-1}Tg)g^{-1} = T$, nên $n \in N(T)$. Vì $h$ giao hoán với $s$, ta có $nsn^{-1} = gsg^{-1} = t$.
:::

Chứng minh cũng đúng cho một tập $M \subseteq T$ thay cho $s$: nếu $gMg^{-1} \subseteq T$ thì một $n \in N(T)$ nào đó có $nmn^{-1} = gmg^{-1}$ với mọi $m \in M$. Ở đây $K$ là thành phần đơn vị của $Z_G(M)$.

::: corollary cor:mtor-classes (Không gian các lớp liên hợp) {lean="none: chứng minh cần tính liên hợp của các xuyến tối đại, mà thư viện này chưa phát biểu"}
Mỗi lớp liên hợp của $G$ gặp $T$ theo một quỹ đạo của $W$. Ánh xạ đưa quỹ đạo $Wt$ đến lớp của $t$ là một phép đồng phôi từ $T/W$ lên không gian các [[conjugacy-class|lớp liên hợp]] của $G$.
:::

::: proof
Mệnh đề thứ nhất là @thm:mtor-conjugacy cùng với @prop:mtor-conjugate-in-t. Vậy ánh xạ là một song ánh. Cả hai không gian có tôpô thương. Phép nhúng của $T$ vào $G$ liên tục, nên ánh xạ liên tục. Cho $F \subseteq T$ đóng và bất biến dưới $W$. Hợp của các lớp gặp $F$ là ảnh của tập compact $G \times F$ dưới $(g, t) \mapsto gtg^{-1}$. Vậy nó compact, và nó đóng trong $G$. Do đó ánh xạ đưa các tập đóng đến các tập đóng, và nghịch đảo của nó liên tục.
:::

Vậy một hàm trên $G$ là hằng trên các lớp liên hợp cũng chính là một hàm trên $T$ mà $W$ giữ nguyên. Với $SO(3)$, không gian $T/W$ là đoạn $0 \le \theta \le \pi$ các góc. Đầu trái của nó là phần tử $e$ thuộc tâm. Đầu phải của nó là lớp các phép xoay góc $180^\circ$, chúng không thuộc tâm.

::: example ex:mtor-su3-triangle (Tam giác của $SU(3)$)
Cho $t = \operatorname{diag}(e^{i\theta_1}, e^{i\theta_2}, e^{i\theta_3}) \in SU(3)$. Nhóm Weyl hoán vị ba phần tử. Ta khẳng định rằng mỗi lớp có đúng một cách mô tả bằng các góc với
$$ \theta_1 \ge \theta_2 \ge \theta_3 \ge \theta_1 - 2\pi , \qquad \theta_1 + \theta_2 + \theta_3 = 0 . $$ {#eq:mtor-alcove}
Viết mọi số thực $\theta$ mà $e^{i\theta}$ là một phần tử của $t$ thành một dãy không tăng $(\theta_i)_{i \in \mathbb{Z}}$, mỗi số lặp lại số lần bằng số lần phần tử đó xuất hiện. Khi đó $\theta_{i+3} = \theta_i - 2\pi$. Các bộ ba thỏa mãn các bất đẳng thức là ba số hạng liền nhau của dãy này. Nếu ta đi sang phải một vị trí, $\theta_i$ được thay bằng $\theta_i - 2\pi$, nên tổng giảm $2\pi$. Tổng là một bội của $2\pi$, vì $\det t = 1$. Vậy đúng một trong các bộ ba này có tổng $0$.

Các điều kiện @eq:mtor-alcove mô tả một tam giác trong mặt phẳng $\theta_1 + \theta_2 + \theta_3 = 0$. Tại một đỉnh, hai trong ba bất đẳng thức là đẳng thức. Các đỉnh là
$$ (0, 0, 0) , \qquad \big( \tfrac{2\pi}3, \tfrac{2\pi}3, -\tfrac{4\pi}3 \big) , \qquad \big( \tfrac{4\pi}3, -\tfrac{2\pi}3, -\tfrac{2\pi}3 \big) . $$ {#eq:mtor-corners}
Với $\omega = e^{2\pi i/3}$, chúng ứng với $I$, $\omega I$ và $\omega^2I$. Vậy với $SU(3)$, các đỉnh là các phần tử của tâm (@fig:mtor-su3). Ví dụ về $SO(3)$ cho thấy đây không phải là một quy tắc cho mọi nhóm.
:::

::: figure fig:mtor-su3 {fig=g12-mtor-su3 width=0.95}
Không gian $T/W$ của $SU(3)$ trong mặt phẳng các góc có tổng $0$. Không kể biên, hình lục giác có một điểm cho mỗi phần tử của $T$. Nó gồm sáu ảnh của tam giác được tô đậm, mỗi ảnh ứng với một phần tử của $W$. Bên phải là tam giác này với ba đỉnh của nó. Chấm ở giữa là lớp của $\operatorname{diag}(\omega, 1, \omega^2)$, và trên các cạnh có hai trị riêng bằng nhau.
:::

::: check chk:mtor-centralizers
1. Tìm tâm hóa tử của xuyến $S = \{ \operatorname{diag}(z, z, 1) \}$ trong $U(3)$.
2. Điểm nào của tam giác @eq:mtor-alcove là lớp các phần tử của $SU(3)$ có vết $0$?
3. $\operatorname{diag}(i, 1)$ và $\operatorname{diag}(1, i)$ có liên hợp với nhau trong $U(2)$ không? Trong một nhóm $G = T$ là một xuyến, khi nào hai phần tử liên hợp với nhau?
:::
