---
title: "Biểu diễn thực và biểu diễn quaternion"
source: content/G12-lie-groups/06-representations-su2/08-sutw-types.md
source_hash: "492c3cc4"
translator: agent
reviewed_by: ""
---

Các phép quay của $\mathbb{R}^3$ là các ma trận thực. Ta có thể chọn một cơ sở của $\mathbb{C}^2$ trong đó mọi phần tử của $SU(2)$ cũng là các ma trận thực không? Không: một nhóm compact gồm các ma trận thực $2 \times 2$, sai khác một phép liên hợp, nằm trong $O(2)$, và nhóm này có số chiều $1$, còn $SU(2)$ có số chiều $3$. Với các biểu diễn khác, ta dùng các dạng song tuyến tính.

::: definition def:sutw-type (Kiểu)
Cho $V$ là một biểu diễn phức bất khả quy của một nhóm $G$ có số chiều hữu hạn. **Kiểu của biểu diễn tự đối ngẫu** $V$ là

- *thực*, nếu có một dạng song tuyến tính đối xứng bất biến $b \ne 0$ trên $V$;
- *quaternion*, nếu có một dạng song tuyến tính thay phiên bất biến $b \ne 0$ trên $V$.

Nếu không có dạng song tuyến tính bất biến $b \ne 0$ nào thì $V$ không tự đối ngẫu, và nó có kiểu *phức*.
:::

::: lean def:sutw-type
:::

Ở đây $b$ bất biến nếu $b(gv, gw) = b(v, w)$. Một $b$ bất biến cũng là một $G$-ánh xạ $V \to V^*$, $v \mapsto b(v, \cdot)$. Đối ngẫu $V^*$ cũng bất khả quy. Theo @prop:sutw-schur, một ánh xạ $b \ne 0$ là song ánh, nên $V \cong V^*$ là [tự đối ngẫu]{.idx}, và $b$ là duy nhất sai khác một hằng số nhân. Dạng $b'(v, w) = b(w, v)$ cũng bất biến, nên $b' = cb$, và $b'' = b$ cho $c = \pm1$. Do đó mỗi $V$ có đúng một kiểu.

::: proposition prop:sutw-structure (Ý nghĩa của các kiểu) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $G$ là một nhóm Lie compact và $V$ bất khả quy.

1. $V$ có kiểu thực đúng khi có một cơ sở của $V$ trong đó mọi $g$ là các ma trận thực.
2. $V$ có kiểu quaternion đúng khi có một ánh xạ phản tuyến tính $J \colon V \to V$ (tức là $J(cv) = \bar cJv$) giao hoán với $G$ và có $J^2 = -1$. Khi đó $\dim V$ chẵn.
:::

::: proof
Cho $\langle \, , \rangle$ là một tích vô hướng bất biến và $b \ne 0$ là một dạng song tuyến tính bất biến. Định nghĩa $J$ bởi $b(v, w) = \langle Jv, w \rangle$. Vì tích vô hướng phản tuyến tính ở vị trí thứ nhất, $J(cv) = \bar cJv$. Vì cả hai dạng bất biến, $J$ giao hoán với $G$. Vậy $J^2$ là một $G$-ánh xạ tuyến tính, và $J^2 = c$ với $c \in \mathbb{C}$. Cho $b(w, v) = \varepsilon b(v, w)$ với $\varepsilon = \pm1$. Khi đó
$$ \bar c\,|v|^2 = \langle J(Jv), v \rangle = b(Jv, v) = \varepsilon\,b(v, Jv) = \varepsilon\,|Jv|^2 . $$ {#eq:sutw-structure}
Vậy $c$ là thực và có dấu $\varepsilon$. Ta chia $b$ cho $\sqrt{|c|}$ và được $J^2 = \varepsilon$.

Nếu $\varepsilon = 1$ thì $V_{\mathbb{R}} = \{v : Jv = v\}$ là một không gian thực mà $G$ giữ bất biến. Mỗi $v$ là $\frac12(v + Jv) + i\,\frac{1}{2i}(v - Jv)$ với cả hai số hạng $v + Jv$ và $\frac1i(v - Jv)$ nằm trong $V_{\mathbb{R}}$, và $V_{\mathbb{R}} \cap iV_{\mathbb{R}} = 0$. Vậy một cơ sở của $V_{\mathbb{R}}$ là một cơ sở của $V$, và trong cơ sở đó các ma trận là thực. Đảo lại, các ma trận thực của một nhóm compact bảo toàn một tích vô hướng thực (@thm:lhaa-averaging), và mở rộng song tuyến tính phức của nó đối xứng và bất biến.

Nếu $\varepsilon = -1$ thì $J$ là ánh xạ của phần 2. Đảo lại, từ $J$ với $J^2 = -1$ ta được dạng bất biến $b(v, w) = \langle Jv, w \rangle \ne 0$. Nó đối xứng hoặc thay phiên, và @eq:sutw-structure cho $\varepsilon = -1$. Một dạng thay phiên không suy biến chỉ tồn tại trong số chiều chẵn.
:::

Trong phần 2, $V$ là một không gian vectơ trên các quaternion, với $J$ là phép nhân với $j$.

::: proposition prop:sutw-types ($SU(2)$ và $SO(3)$) {lean="none: phát biểu dùng các biểu diễn V_m của SU(2), mà thư viện này chưa định nghĩa"}
$V_m$ có kiểu thực nếu $m$ chẵn, và có kiểu quaternion nếu $m$ lẻ. Vậy mọi biểu diễn bất khả quy của $SO(3)$ có kiểu thực.
:::

::: proof
Theo @thm:sutw-clebsch-gordan, dạng $b(p, q) = \Omega^m\big( p(z)q(w) \big)$ trên $V_m$ bất biến và khác $0$. Việc đổi chỗ $z$ và $w$ đổi dấu $\Omega$. Vậy $b(q, p) = (-1)^mb(p, q)$.
:::

Với $m = 2l$, không gian $V_{2l}$ là $\mathcal{H}_l$, và các đa thức điều hòa thực là dạng thực.

## Chỉ số

::: theorem thm:sutw-indicator (Tích phân của $\chi(g^2)$) {lean="none: chứng minh cần tính trực giao của các đặc trưng cho các nhóm compact, mà Mathlib không có"}
Cho $G$ là một nhóm Lie compact với độ đo $dg$ có tổng khối lượng $1$, và cho $V$ là một biểu diễn phức bất khả quy có số chiều hữu hạn. Khi đó
$$ \int_G \chi_V(g^2) \, dg = \begin{cases} 1 & \text{với kiểu thực,} \\ 0 & \text{với kiểu phức,} \\ -1 & \text{với kiểu quaternion.} \end{cases} $$ {#eq:sutw-indicator}
:::

::: proof
Theo @eq:sutw-squares $\chi_V(g^2) = \chi_{\operatorname{Sym}^2 V}(g) - \chi_{\Lambda^2 V}(g)$. Theo @eq:lhaa-trace, tích phân của đặc trưng của một biểu diễn là số chiều của không gian các vectơ bất biến của nó. Vậy tích phân là $s - a$ với $s = \dim(\operatorname{Sym}^2 V)^G$ và $a = \dim(\Lambda^2 V)^G$. Đây là một số thực. Vì $\chi_{V^*} = \overline{\chi_V}$, tích phân đối với $V^*$ cũng như vậy. Các phần tử của $\operatorname{Sym}^2 V^*$ và $\Lambda^2 V^*$ là các dạng song tuyến tính đối xứng và thay phiên trên $V$. Vì $b$ là duy nhất sai khác một hằng số nhân, cặp $(s, a)$ đối với $V^*$ là $(1, 0)$, $(0, 0)$ hoặc $(0, 1)$.
:::

Định lý bao gồm cả các nhóm hữu hạn, khi đó tích phân là một giá trị trung bình. Với $V_m$ ta có $\chi_m(d(t)^2) = \sum_j e^{2i(m-2j)t}$, và @eq:sutw-integration với $\sin^2 t = \frac12(1 - \cos 2t)$ cho $(-1)^m$, đúng như phải thế.

::: example ex:sutw-types (Giá trị $0$)
Mọi $V_m$ tự đối ngẫu, nên giá trị $0$ cần một nhóm khác. Với $G = U(1)$ và $V = \mathbb{C}$ cùng tác động của $e^{it}$, tích phân là $\frac{1}{2\pi}\int_0^{2\pi} e^{2it}dt = 0$. Với $G = SU(3)$ và $V = \mathbb{C}^3$, vô hướng $\omega = e^{2\pi i/3}$ thuộc $G$. Nó nhân mỗi dạng song tuyến tính với $\omega^2 \ne 1$, nên không dạng $b \ne 0$ nào bất biến. @fig:sutw-types tập hợp ba trường hợp.
:::

::: figure fig:sutw-types {fig=g12-sutw-types width=1.0}
Ba kiểu với dạng bất biến, ánh xạ $J$, giá trị của tích phân và các ví dụ.
:::

::: check chk:sutw-types
1. Biểu diễn của $SU(2)$ có số chiều $4$ có kiểu nào? Biểu diễn có số chiều $5$ có kiểu nào?
2. Cho $V$ có kiểu quaternion. $V \oplus V$ có một cơ sở trong đó mọi $g$ là các ma trận thực không?
3. Tìm kiểu của biểu diễn $e^{it} \mapsto e^{ikt}$ của $U(1)$ với mỗi $k \in \mathbb{Z}$.
:::
