---
title: Tính đúng đắn
source: content/F2-logic/06-first-order-deduction/05-fnd-soundness.md
source_hash: "334cfc2d"
translator: agent
reviewed_by: ""
---

Các quy tắc của chương này được chọn sao cho chúng giữ chân lý. Mục này chứng minh điều đó. Chứng minh là chứng minh của @thm:psc-soundness với các cấu trúc và phép gán thay cho các phép gán chân trị, cộng thêm một trường hợp cho mỗi quy tắc mới. Các trường hợp của ${\forall}\mathrm{I}$ và ${\exists}\mathrm{E}$ cho thấy điều kiện biến riêng dùng để làm gì.

::: theorem thm:fnd-soundness (Tính đúng đắn cho logic bậc nhất)
Với mỗi tập $\Gamma$ các công thức và mỗi công thức $\varphi$ của một ngôn ngữ bậc nhất: nếu $\Gamma \vdash \varphi$, thì $\Gamma \models \varphi$.
:::

Đây là **định lý đúng đắn cho logic bậc nhất**. Quan hệ $\models$ là quan hệ của @def:fol-consequence: mỗi cấu trúc và mỗi phép gán thỏa mọi công thức của $\Gamma$ đều thỏa $\varphi$. Với một tập $T$ các câu và một câu $\sigma$, định lý nói rằng $T \vdash \sigma$ kéo theo mỗi mô hình của $T$ là một mô hình của $\sigma$.

::: proof
Với một phép suy dẫn $D$, cho $\mathrm{Open}(D)$ là tập các giả thiết mở của nó. Ta chứng minh khẳng định mạnh hơn rằng $\mathrm{Open}(D) \models \varphi$ với mỗi suy diễn bậc nhất $D$ có kết luận $\varphi$, bằng quy nạp trên phép suy dẫn (@lem:pnd-induction-derivations). Khi đó $\Gamma \vdash \varphi$ cho một phép suy dẫn với $\mathrm{Open}(D) \subseteq \Gamma$, và suy ra $\Gamma \models \varphi$.

Cố định một cấu trúc $\mathfrak{A}$ và một phép gán $s$ thỏa mỗi công thức của $\mathrm{Open}(D)$. Một giả thiết $\varphi$ được thỏa, vì nó mở trong $D$. Với các quy tắc của Chương 3, các trường hợp là các trường hợp trong chứng minh của @thm:psc-soundness, với “$\mathfrak{A}$ và $s$ thỏa” thay cho “giá trị dưới $v$ là $1$”. Các trường hợp mới như sau.

${\forall}\mathrm{E}$ và ${\exists}\mathrm{I}$. Các quy tắc này là hai phần của @cor:fol-instance được đọc như các quy tắc. Với ${\forall}\mathrm{E}$, giả thiết quy nạp cho $\mathfrak{A} \models \forall x \, \varphi [s]$, và phần thứ nhất cho $\mathfrak{A} \models \varphi[t/x] [s]$. Trường hợp ${\exists}\mathrm{I}$ dùng phần thứ hai theo cùng cách.

${\forall}\mathrm{I}$. Cho $D$ kết thúc bằng ${\forall}\mathrm{I}$ từ một phép suy dẫn $D'$ của $\varphi$, nên $\mathrm{Open}(D) = \mathrm{Open}(D')$. Cho $a \in A$. Theo điều kiện biến riêng, $x$ không tự do trong $\gamma \in \mathrm{Open}(D')$ nào, nên $s$ và $s(x \mid a)$ trùng nhau trên $\operatorname{FV}(\gamma)$, và @thm:fol-coincidence cho $\mathfrak{A} \models \gamma [s(x \mid a)]$. Giả thiết quy nạp cho $D'$ với phép gán $s(x \mid a)$ cho $\mathfrak{A} \models \varphi [s(x \mid a)]$. Điều này đúng với mỗi $a$, nên $\mathfrak{A} \models \forall x \, \varphi [s]$. @fig:fnd-soundness-step cho thấy bước này.

${\exists}\mathrm{E}$. Cho $D$ kết thúc bằng ${\exists}\mathrm{E}$ từ một phép suy dẫn $D_1$ của $\exists x \, \varphi$ và một phép suy dẫn $D_2$ của $\psi$ trong đó bước này rút bỏ $\varphi$. Theo giả thiết quy nạp cho $D_1$, $\mathfrak{A} \models \exists x \, \varphi [s]$, nên $\mathfrak{A} \models \varphi [s(x \mid a)]$ với một $a \in A$ nào đó. Mỗi giả thiết mở khác $\gamma$ của $D_2$ đều mở trong $D$, và $x$ không tự do trong nó, nên @thm:fol-coincidence cho $\mathfrak{A} \models \gamma [s(x \mid a)]$. Giả thiết quy nạp cho $D_2$ với phép gán $s(x \mid a)$ cho $\mathfrak{A} \models \psi [s(x \mid a)]$. Vì $x$ không tự do trong $\psi$, @thm:fol-coincidence cho $\mathfrak{A} \models \psi [s]$.

${=}\mathrm{I}$. $t^{\mathfrak{A}}[s] = t^{\mathfrak{A}}[s]$, nên $\mathfrak{A} \models t = t \, [s]$.

${=}\mathrm{E}$. Giả thiết quy nạp cho $\mathfrak{A} \models t = u \, [s]$ và $\mathfrak{A} \models \varphi[t/x] [s]$. Cho $b = t^{\mathfrak{A}}[s]$, cũng bằng $u^{\mathfrak{A}}[s]$. Theo @thm:fol-substitution, được dùng hai lần,
$$ \mathfrak{A} \models \varphi[t/x] [s] \iff \mathfrak{A} \models \varphi [s(x \mid b)] \iff \mathfrak{A} \models \varphi[u/x] [s] . $$
Vậy $\mathfrak{A} \models \varphi[u/x] [s]$.
:::

::: lean thm:fnd-soundness
:::

::: figure fig:fnd-soundness-step {fig=f2-fnd-soundness-step width=0.9}
Trường hợp ${\forall}\mathrm{I}$ trong chứng minh của @thm:fnd-soundness. Bên trái: bước từ $\varphi$ tới $\forall x \, \varphi$ với các giả thiết mở $\Gamma$, và điều kiện biến riêng ở bên dưới. Bên phải: phép gán $s$ thỏa $\Gamma$; vì $x$ không tự do trong $\Gamma$, $s(x \mid a)$ cũng vậy (tính trùng khớp). Giả thiết quy nạp cho $\varphi$ dưới $s(x \mid a)$ với mỗi $a$, và mệnh đề cho $\forall$ cho $\forall x \, \varphi$ dưới $s$.
:::

Hai trường hợp có biến riêng sẽ hỏng khi không có điều kiện, và chúng phải hỏng, vì @fig:fnd-faulty-forall và @ex:fnd-exists-faulty cho các kết luận sai. Trong trường hợp ${\forall}\mathrm{I}$, một giả thiết mở $\gamma$ có $x$ tự do có thể đúng dưới $s$ và sai dưới $s(x \mid a)$, và khi đó giả thiết quy nạp không nói gì về $s(x \mid a)$. Trong trường hợp ${\exists}\mathrm{E}$, kết luận $\psi$ đúng dưới $s(x \mid a)$ với một nhân chứng $a$, và khi $x$ tự do trong $\psi$ điều này không nói gì về $s$.

## Chứng minh rằng không có phép suy dẫn

Tính đúng đắn biến một câu hỏi về mọi phép suy dẫn thành một câu hỏi về một cấu trúc.

::: corollary cor:fnd-countermodel (Phản mô hình)
Nếu một cấu trúc $\mathfrak{A}$ và một phép gán $s$ thỏa mỗi công thức của $\Gamma$ và không thỏa $\varphi$, thì $\Gamma \nvdash \varphi$. Đặc biệt, $\nvdash \bot$.
:::

::: proof
Nếu $\Gamma \vdash \varphi$, thì $\Gamma \models \varphi$ theo @thm:fnd-soundness, và $\mathfrak{A}$ và $s$ sẽ thỏa $\varphi$. Với $\nvdash \bot$, lấy một cấu trúc bất kỳ và một phép gán bất kỳ.
:::

::: lean cor:fnd-countermodel
:::

Các ví dụ của chương này cho ba cách dùng. Thứ nhất, $P(x) \nvdash \forall x \, P(x)$: trong cấu trúc của @fig:fnd-faulty-forall với $s(x) = 0$, giả thiết đúng và kết luận sai. Thứ hai, $\exists x \, P(x) \wedge \exists x \, Q(x) \nvdash \exists x \, (P(x) \wedge Q(x))$, nhờ cấu trúc với $P = \{0\}$ và $Q = \{1\}$ của @sec:fnd-exists. Thứ ba, $\forall y \, \exists x \, R(x, y) \nvdash \exists x \, \forall y \, R(x, y)$, nhờ @fig:fnd-exchange. Trong mỗi trường hợp, một lần tìm phép suy dẫn thất bại chỉ là một gợi ý, còn phản mô hình mới là chứng minh.

Chiều ngược lại của @thm:fnd-soundness là định lý đầy đủ của Gödel, chủ đề của Chương 7: nếu $\Gamma \models \varphi$, thì $\Gamma \vdash \varphi$. Với định lý này, một công thức hoặc có một phép suy dẫn hoặc có một phản mô hình. Khác với trường hợp mệnh đề, không có thuật toán nào quyết định được trường hợp nào xảy ra, và chỉ có các phép suy dẫn là liệt kê được bằng một chương trình.

::: check chk:fnd-soundness
1. Bước nào của trường hợp ${\exists}\mathrm{E}$ hỏng với phép suy dẫn của @ex:fnd-exists-faulty?
2. Cho một cấu trúc và một phép gán chỉ ra $\exists x \, P(x) \nvdash P(x)$.
3. Trong trường hợp ${=}\mathrm{E}$, vì sao $t$ và $u$ phải thế được cho $x$ trong $\varphi$?
:::
