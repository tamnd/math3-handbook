---
title: "Định lý liên hợp"
source: content/G12-lie-groups/08-maximal-tori/04-mtor-conjugacy.md
source_hash: "1b0d809e"
translator: agent
reviewed_by: ""
---

Từ đây trở đi, $G$ là một nhóm Lie compact liên thông, và $T$ là một xuyến tối đại của $G$ với nhóm Weyl $W$.

::: theorem thm:mtor-conjugacy (Các xuyến tối đại liên hợp với nhau) {lean="none: chứng minh cần ánh xạ mũ của một nhóm Lie, mà Mathlib không có"}
Cho $G$ là một nhóm Lie compact liên thông và $T$ là một xuyến tối đại của $G$.

1. Mỗi phần tử của $G$ liên hợp với một phần tử của $T$.
2. Nếu $T'$ là một xuyến tối đại khác của $G$ thì $T' = gTg^{-1}$ với một $g \in G$ nào đó.
:::

Với $U(n)$, phần 1 là định lý phổ: mỗi ma trận unita có một cơ sở trực chuẩn gồm các vectơ riêng. Với $SO(m)$, nó là @prop:mtor-angles. Với trường hợp tổng quát, ta cần một chứng minh không dùng vectơ riêng. Ta xét mọi liên hợp cùng một lúc, với ánh xạ
$$ q \colon G/T \times T \to G , \qquad q(gT, t) = gtg^{-1} . $$ {#eq:mtor-q}
Cả hai vế có số chiều $\dim G$. Ta chứng minh rằng $q$ có bậc $|W|$. Một ánh xạ có bậc khác $0$ là toàn ánh.

::: proof
Nếu $T = G$ thì phần 1 đúng, và một xuyến tối đại $T'$ nằm trong $T$, nên $T' = T$. Điều này gồm cả nhóm tầm thường. Vậy cho $T \ne G$.

*Ánh xạ.* Với $s \in T$ ta có $(gs)t(gs)^{-1} = gtg^{-1}$, nên $q$ được định nghĩa tốt. Ánh xạ $G \times T \to G$, $(g, t) \mapsto gtg^{-1}$, là trơn, và $G \to G/T$ là một phép ngập (@thm:gsub-quotient), nên $q$ trơn. Các không gian $G/T \times T$ và $G$ compact và liên thông.

*Đạo hàm.* Lấy một tích vô hướng trên $\mathfrak{g}$ mà $\operatorname{Ad}(G)$ giữ nguyên (@thm:lhaa-averaging). Cho $\mathfrak{m}$ là phần bù trực giao của $\mathfrak{t}$. Vì $\operatorname{Ad}(T)$ giữ bất biến $\mathfrak{t}$, nó giữ bất biến $\mathfrak{m}$. Với $g$ cố định, ánh xạ $X \mapsto \frac{d}{ds}\big|_{s=0} g\exp(sX)T$ là một đẳng cấu từ $\mathfrak{m}$ đến không gian tiếp xúc của $G/T$ tại $gT$. Cho $X \in \mathfrak{m}$ và $H \in \mathfrak{t}$, và xét đường cong $(g\exp(sX)T, t\exp(sH))$. Ảnh của nó dưới $q$, nhân bên trái với $(gtg^{-1})^{-1}$, là
$$ g\big( t^{-1}\exp(sX)t \cdot \exp(sH) \cdot \exp(-sX) \big)g^{-1} . $$
Đạo hàm tại $s = 0$ là
$$ \operatorname{Ad}(g)\big( (\operatorname{Ad}(t^{-1}) - 1)X + H \big) . $$ {#eq:mtor-dq}
Vậy qua các phép đồng nhất này, $dq$ là một ánh xạ tuyến tính từ $\mathfrak{m} \oplus \mathfrak{t} = \mathfrak{g}$ vào chính nó. Ánh xạ $\operatorname{Ad}(g)$ trực giao, và $\det\operatorname{Ad}(g)$ liên tục trên nhóm liên thông $G$, nên nó bằng $1$. Phần còn lại giữ bất biến $\mathfrak{m}$ và là ánh xạ đồng nhất trên $\mathfrak{t}$. Do đó
$$ \det dq_{(gT, t)} = \det\big( (\operatorname{Ad}(t^{-1}) - 1)|_{\mathfrak{m}} \big) . $$ {#eq:mtor-jacobian}
Nó không phụ thuộc vào $g$.

*Các hướng.* Chọn các hướng của $\mathfrak{m}$ và của $\mathfrak{t}$, và cho $\mathfrak{g} = \mathfrak{m} \oplus \mathfrak{t}$ hướng của tổng. Các phép tịnh tiến trái mang chúng đến $T$ và đến $G$. Trên $G/T$, ta dùng đẳng cấu của $\mathfrak{m}$ với không gian tiếp xúc tại $gT$. Nó phụ thuộc vào $g$. Nếu ta thay $g$ bằng $gs$ với $s \in T$ thì
$$ gs\exp(uX)T = g\exp(u\operatorname{Ad}(s)X)T , $$
nên đẳng cấu thay đổi theo $\operatorname{Ad}(s)|_{\mathfrak{m}}$. Định thức của ánh xạ này là $1$ hoặc $-1$ và liên tục theo $s$. Vì $T$ liên thông, nó bằng $1$. Vậy hướng của không gian tiếp xúc tại $gT$ được định nghĩa tốt, và nó thay đổi liên tục vì $G \to G/T$ có các lát cắt địa phương trơn. Với các hướng này, dấu của $dq$ là dấu của @eq:mtor-jacobian.

*Dấu tại một phần tử sinh.* Cho $t$ là một phần tử sinh tôpô của $T$ (@thm:mtor-kronecker). Ánh xạ $\operatorname{Ad}(t^{-1})|_{\mathfrak{m}}$ trực giao, nên các trị riêng của nó có giá trị tuyệt đối $1$. Giả sử nó có trị riêng $1$, với $X \in \mathfrak{m}$. Khi đó $\operatorname{Ad}(t^k)X = X$ với mọi $k$, nên $\operatorname{Ad}(s)X = X$ với mọi $s \in T$, và $[H, X] = 0$ với mọi $H \in \mathfrak{t}$. Vì $\mathfrak{t}$ là abel tối đại (@prop:mtor-maximal), $X \in \mathfrak{t} \cap \mathfrak{m} = 0$. Giả sử nó có trị riêng $-1$. Khi đó $\operatorname{Ad}(t^{-2})$ có trị riêng $1$ trên $\mathfrak{m}$. Nhưng $t^2$ cũng là một phần tử sinh tôpô, nên điều này không thể xảy ra. Vậy mọi trị riêng đều không thực, và chúng đi thành các cặp $\mu, \bar\mu$. Do đó $\dim G/T$ chẵn, và
$$ \det dq_{(gT, t)} = \prod (\mu - 1)(\bar\mu - 1) = \prod |\mu - 1|^2 > 0 , $$ {#eq:mtor-positive}
trong đó tích lấy trên các cặp.

*Các nghịch ảnh của một phần tử sinh.* Cho $q(gT, s) = t$ với $s \in T$. Khi đó $g^{-1}tg = s \in T$, nên mọi lũy thừa của $t$ nằm trong $gTg^{-1}$. Nhóm này đóng, nên $T \subseteq gTg^{-1}$. Vì $T$ tối đại, hai nhóm bằng nhau, và $g \in N(T)$. Vậy các nghịch ảnh của $t$ là các điểm $(nT, n^{-1}tn)$ với $nT \in W$, và có $|W|$ điểm như vậy. Tại mỗi điểm, thành phần thứ hai lại là một phần tử sinh tôpô của $T$, nên dấu của $dq$ là $+1$ theo @eq:mtor-positive. Vậy $t$ là một giá trị chính quy của $q$, và @prop:drc-degree-count cho
$$ \deg q = |W| \ge 1 . $$ {#eq:mtor-degree}
Một ánh xạ không toàn ánh có bậc $0$. Vậy $q$ là toàn ánh, và đây là phần 1.

*Phần 2.* Cho $t'$ là một phần tử sinh tôpô của $T'$. Theo phần 1, $t' = gtg^{-1}$ với $t \in T$. Vậy $t' \in gTg^{-1}$, và do đó $T' \subseteq gTg^{-1}$. Vì $T'$ tối đại, $T' = gTg^{-1}$.
:::

[[degree-of-smooth-map|Bậc]] được định nghĩa bằng đối đồng điều bậc cao nhất của một đa tạp compact liên thông có định hướng. G4 phát biểu định lý cần dùng (@thm:drc-top-cohomology), và lấy một bước của chứng minh từ một cuốn sách. Phần còn lại của chứng minh ở đây là đầy đủ.

::: example ex:mtor-degree-two (Ánh xạ $S^2 \times S^1 \to S^3$)
Cho $G = SU(2)$ là nhóm các quaternion đơn vị, và $T$ là đường tròn gồm các $\cos\theta + \sin\theta\,\mathbf{i}$. Ánh xạ $gT \mapsto g\mathbf{i}g^{-1}$ đồng nhất $G/T$ với mặt cầu $S^2$ các quaternion đơn vị thuần ảo (@thm:gsub-quotient, @prop:gsub-orbit). Khi đó
$$ q(u, \theta) = \cos\theta + \sin\theta \; u . $$ {#eq:mtor-su2-map}
Mỗi $x \in S^3$ với $x \ne \pm1$ có hai nghịch ảnh $(u, \theta)$ và $(-u, -\theta)$. Cả hai được tính với dấu $+1$, nên bậc là $2 = |W|$. Các điểm $1$ và $-1$ có cả một mặt cầu các nghịch ảnh. @fig:mtor-degree cho thấy hai nghịch ảnh của một điểm.
:::

::: figure fig:mtor-degree {fig=g12-mtor-degree width=1.0}
Ánh xạ $q \colon S^2 \times S^1 \to S^3$. Bên trái: một điểm $u$ của $S^2$ và điểm đối của nó. Ở giữa: các góc $\theta$ và $-\theta$ trên đường tròn. Bên phải: phần của $S^3$ nằm trong không gian sinh bởi $1$, $\mathbf{i}$ và $\mathbf{j}$. Cặp $(u, \theta)$ và cặp $(-u, -\theta)$ có cùng ảnh $x$. Đường cong là ảnh của $\{u\} \times S^1$, chính là xuyến tối đại qua $x$.
:::

## Các hệ quả đầu tiên

::: corollary cor:mtor-exp-onto (Ánh xạ mũ là toàn ánh) {lean="none: Mathlib không có ánh xạ mũ của một nhóm Lie"}
Cho $G$ là một nhóm Lie compact liên thông. Khi đó $\exp \colon \mathfrak{g} \to G$ là toàn ánh.
:::

::: proof
Cho $x = gtg^{-1}$ với $t \in T$. Theo @thm:gexp-abelian, $t = \exp H$ với $H \in \mathfrak{t}$. Vậy $x = \exp(\operatorname{Ad}(g)H)$.
:::

::: corollary cor:mtor-center (Tâm) {lean="none: chứng minh cần tính liên hợp của các xuyến tối đại, mà thư viện này chưa phát biểu"}
Cho $G$ là một nhóm Lie compact liên thông. [[center-of-group|Tâm]] $Z(G)$ là giao của mọi xuyến tối đại của $G$.
:::

::: proof
Cho $z \in Z(G)$, và cho $T$ là một xuyến tối đại. Theo @thm:mtor-conjugacy, $z = gtg^{-1}$ với $t \in T$. Vì $z$ thuộc tâm, $t = g^{-1}zg = z$. Vậy $z \in T$. Đảo lại, cho $x$ nằm trong mọi xuyến tối đại, và cho $y \in G$. Khi đó $y$ nằm trong một xuyến tối đại. Nhóm này là abel và chứa $x$, nên $xy = yx$.
:::

Theo phần 2 của định lý, mọi xuyến tối đại của $G$ có cùng số chiều.

::: definition def:mtor-rank (Hạng)
Cho $G$ là một nhóm Lie compact liên thông. **Hạng của nhóm Lie compact** $G$ là số chiều của các xuyến tối đại của nó.
:::

::: lean def:mtor-rank
:::

Theo @ex:mtor-classical-tori, các nhóm $U(n)$, $SO(2n)$, $SO(2n + 1)$ và $Sp(n)$ có hạng $n$, và $SU(n)$ có hạng $n - 1$. Tích $T_1 \times T_2$ của các xuyến tối đại là một xuyến tối đại của $G_1 \times G_2$, nên các hạng cộng lại với nhau.

::: pitfall pit:mtor-hypotheses (Cả hai giả thiết đều cần)
*Liên thông.* Nhóm $O(2)$ compact, và xuyến tối đại của nó là $SO(2)$. Một phép phản xạ không nằm trong xuyến nào. *Compact.* Một xuyến trong $SL(2, \mathbb{R})$ là một nhóm compact. Các lũy thừa của $\operatorname{diag}(2, \frac12)$ không bị chặn, nên phần tử này không nằm trong xuyến nào.
:::

::: check chk:mtor-conjugacy
1. Tìm hạng của $SU(3) \times SO(4)$.
2. Cho $T \subset SO(3)$ là nhóm các phép xoay quanh trục $z$. Phép xoay góc $180^\circ$ quanh trục $z$ có bao nhiêu nghịch ảnh dưới $q$, và định thức trong @eq:mtor-jacobian ở đó là bao nhiêu?
3. Dùng @cor:mtor-center để chứng minh rằng tâm của $U(2)$ gồm các ma trận vô hướng.
:::
