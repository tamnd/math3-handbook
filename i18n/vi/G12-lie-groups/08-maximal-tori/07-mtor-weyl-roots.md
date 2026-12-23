---
title: "Hai nhóm Weyl"
source: content/G12-lie-groups/08-maximal-tori/07-mtor-weyl-roots.md
source_hash: "9e383438"
translator: agent
reviewed_by: ""
---

Bây giờ có hai nhóm tác động trên $i\mathfrak{t}$. Một nhóm là $W = N(T)/T$, đến từ nhóm $G$. Nhóm kia được sinh bởi các phép phản xạ $s_\alpha$ với $\alpha \in \Phi$. Với một hệ nghiệm, A9 gọi nó là [[weyl-group|nhóm Weyl]]. Theo @thm:mtor-su2-root, nhóm thứ nhất chứa nhóm thứ hai.

Các gương $\{ H \in i\mathfrak{t} : \alpha(H) = 0 \}$ cắt $i\mathfrak{t}$ thành các mảnh. Các thành phần liên thông của $\{ H : \alpha(H) \ne 0 \text{ với mọi } \alpha \in \Phi \}$ là các [[weyl-chamber|buồng]] của $i\mathfrak{t}$. Mỗi buồng được cho bởi dấu của các số $\alpha(H)$, nên nó lồi. Nếu $G$ là một xuyến thì không có gương nào, và $i\mathfrak{t}$ là buồng duy nhất.

::: theorem thm:mtor-weyl-roots (Hai nhóm Weyl trùng nhau) {lean="none: phát biểu dùng các nghiệm của một nhóm Lie compact, mà thư viện này chưa định nghĩa"}
Cho $T$ là một xuyến tối đại của một nhóm Lie compact liên thông $G$.

1. $W$ được sinh bởi các phép phản xạ $s_\alpha$ với $\alpha \in \Phi$.
2. Với hai buồng $C$ và $C'$ của $i\mathfrak{t}$ có đúng một $w \in W$ với $wC = C'$. Vậy $|W|$ là số các buồng.
3. $W$ tầm thường khi và chỉ khi $G$ là một xuyến.
:::

::: proof
*So sánh với A9.* Cho $W'$ là nhóm mà các $s_\alpha$ sinh ra. Ta chứng minh rằng $W'$ tác động bắc cầu trên các buồng. Nếu $\Phi$ rỗng thì có một buồng. Nếu không, cho $\mathfrak{g} = \mathfrak{z} \oplus \mathfrak{s}$ như trong @prop:mtor-roots-a9. Mọi nghiệm bằng $0$ trên $\mathfrak{z}$, và mỗi $\alpha^\vee$ nằm trong $i\mathfrak{t}_{\mathfrak{s}}$, vì nó là một móc. Vậy $W'$ giữ cố định mỗi điểm của $i\mathfrak{z}$, và mỗi buồng là tổng của $i\mathfrak{z}$ và một buồng của $i\mathfrak{t}_{\mathfrak{s}}$. A9 làm việc trong không gian thực $E$ sinh bởi các nghiệm của $\mathfrak{s}_{\mathbb{C}}$, với tích vô hướng của @thm:rtsp-euclidean. Ứng với $\gamma \in E$ là phần tử $H \in i\mathfrak{t}_{\mathfrak{s}}$ với $\alpha(H) = (\gamma, \alpha)$ với mọi $\alpha \in \Phi$. Đây là một đẳng cấu, vì các nghiệm sinh ra không gian đối ngẫu của $i\mathfrak{t}_{\mathfrak{s}}$ (@thm:rtsp-euclidean, phần 1). Nó đưa các buồng của @def:rsys-chamber đến các buồng của $i\mathfrak{t}_{\mathfrak{s}}$, và phép phản xạ của $\alpha$ trong $E$ đến $s_\alpha$. Theo @thm:wgrp-regular, nhóm $W'$ bắc cầu trên các buồng.

*Chỉ $e$ giữ bất biến một buồng.* Đây là bước mới. Cho $u \in W$ với $uC = C$ với một buồng $C$, và cho $m$ là cấp của $u$. Lấy $v_0 \in C$, và đặt
$$ v = \frac1m\big( v_0 + uv_0 + \dots + u^{m-1}v_0 \big) . $$ {#eq:mtor-average}
Vì $C$ lồi, $v \in C$. Vậy $uv = v$ và $\alpha(v) \ne 0$ với mọi $\alpha \in \Phi$. Cho $S$ là bao đóng của $\{ \exp(isv) : s \in \mathbb{R} \}$. Nó là một xuyến trong $T$. Một phần tử của $G$ giao hoán với $S$ khi và chỉ khi nó giao hoán với mọi $\exp(isv)$. Vậy đại số Lie của $Z_G(S)$ gồm các $X \in \mathfrak{g}$ với $[v, X] = 0$. Theo @eq:mtor-root-spaces, phức hóa của nó là $\mathfrak{t}_{\mathbb{C}}$, vì không nghiệm nào bằng $0$ tại $v$. Vậy đại số Lie của $Z_G(S)$ là $\mathfrak{t}$. Theo @thm:mtor-centralizer, nhóm $Z_G(S)$ liên thông, và do đó $Z_G(S) = T$. Cho $u = nT$. Khi đó $n\exp(isv)n^{-1} = \exp(is\,uv) = \exp(isv)$, nên $n \in Z_G(S) = T$. Điều này có nghĩa là $u = e$.

*Các phần 1, 2 và 3.* Cho $w \in W$ và cho $C$ là một buồng. Nhóm $W$ hoán vị các nghiệm, nên $wC$ là một buồng. Có một $w' \in W'$ với $w'wC = C$. Theo bước vừa rồi, $w'w = e$, nên $w = w'^{-1} \in W'$. Đây là phần 1. Phần 2 suy ra từ hai bước trên. Nếu $G$ không phải là một xuyến thì có một nghiệm $\alpha$, và $s_\alpha \ne e$ nằm trong $W$.
:::

Vậy các kết quả của A9 về các nhóm Weyl đúng cho $W$. Chọn một buồng $C$. Các nghiệm nhận giá trị dương trên $C$ được gọi là các nghiệm dương $\Phi^+$, và trong số đó, những nghiệm không phải là tổng của hai nghiệm dương tạo thành một [[root-system-base|cơ sở nghiệm]] $\{\alpha_1, \dots, \alpha_\ell\}$. Các phép phản xạ $s_{\alpha_1}, \dots, s_{\alpha_\ell}$ sinh ra $W$ (@thm:wgrp-generated). Mỗi quỹ đạo của $W$ trong $i\mathfrak{t}$ gặp buồng đóng $\overline{C}$ tại một điểm (@prop:wgrp-fundamental-domain).

::: example ex:mtor-weyl-orbit (Quỹ đạo của một điểm)
Cho $G = SU(3)$, và cho $H = \operatorname{diag}(a, b, c)$ với $a + b + c = 0$. Quỹ đạo $WH$ gồm các ma trận đường chéo với cùng các phần tử theo thứ tự bất kỳ. Nếu $a, b, c$ khác nhau thì nó có sáu điểm. Nếu đúng hai trong số chúng bằng nhau thì $H$ nằm trên một gương và quỹ đạo có ba điểm. Với $H = 0$, nó có một điểm. @fig:mtor-weyl cho thấy một quỹ đạo và ba gương. Mỗi buồng trong sáu buồng chứa đúng một trong sáu điểm của quỹ đạo.

Nhóm $SO(5)$ có bốn gương $\theta_1 = 0$, $\theta_2 = 0$, $\theta_1 = \theta_2$ và $\theta_1 = -\theta_2$ trong mặt phẳng, nên nó có tám buồng. Chúng ứng với tám phép đổi của các góc trong Mục 8.1. $W$ là nhóm đối xứng của một hình vuông.
:::

::: figure fig:mtor-weyl {fig=g12-mtor-weyl width=0.6}
Mặt phẳng $i\mathfrak{t}$ của $SU(3)$ với các gương của ba cặp nghiệm. Sáu điểm là các ảnh của một $H$ dưới $W$. Buồng được tô đậm là $\theta_1 > \theta_2 > \theta_3$. Hình lục giác nét đứt nối các điểm kề nhau, và mỗi cạnh của nó vuông góc với một gương.
:::

::: example ex:mtor-inverse (Các phần tử liên hợp với nghịch đảo của chúng)
Theo @prop:mtor-conjugate-in-t, các phần tử $t$ và $t^{-1}$ của $T$ liên hợp với nhau trong $G$ khi và chỉ khi $wt = t^{-1}$ với một $w \in W$ nào đó. Với một phần tử sinh tôpô $t$, điều này nói rằng $w$ tác động như $-1$ trên $i\mathfrak{t}$. Vậy mỗi phần tử của $G$ liên hợp với nghịch đảo của nó khi và chỉ khi $-1$ nằm trong $W$. Với $SO(5)$ và $Sp(n)$, điều này đúng, nhờ phép đổi mọi dấu. Với $SU(3)$ thì không: không hoán vị nào đưa $\operatorname{diag}(3, -1, -2)$ đến $\operatorname{diag}(-3, 1, 2)$.
:::

Chứng minh tương tự dùng được cho các phần tử của đại số Lie. Cho $H, H' \in i\mathfrak{t}$ với $\operatorname{Ad}(g)H = H'$. Dùng bao đóng của $\{ \exp(isH) \}$ làm tập $M$ trong nhận xét sau @prop:mtor-conjugate-in-t. Khi đó $wH = H'$ với một $w \in W$ nào đó. Theo @prop:mtor-maximal và @thm:mtor-conjugacy, mỗi $X \in \mathfrak{g}$ liên hợp với một phần tử của $\mathfrak{t}$. Vậy các quỹ đạo của $G$ trên $\mathfrak{g}$ tương ứng với các điểm của buồng đóng $\overline{C}$.

::: check chk:mtor-weyl-roots
1. $SO(4)$ có bao nhiêu buồng? Liệt kê các phần tử của nhóm Weyl của nó.
2. Quỹ đạo của $\operatorname{diag}(1, 1, -2)$ dưới nhóm Weyl của $SU(3)$ có bao nhiêu điểm? Những phần tử nào của $W$ giữ cố định điểm này?
3. Tìm $W$ với $G = SU(2) \times SU(2) \times U(1)$ và mô tả các buồng.
:::
