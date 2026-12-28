---
title: "Hệ thức Euler"
source: content/G24-olympiad-geometry/05-triangle-circles/04-tcc-euler-relation.md
source_hash: "21976f6f"
translator: agent
reviewed_by: ""
---

Đường thẳng Euler chứa $O$ và $H$, nhưng thường không chứa $I$. Vì vậy ta cần một ý tưởng khác để tìm khoảng cách từ $O$ đến $I$. Phương tích của $I$ đối với đường tròn ngoại tiếp $\Gamma$ là $\lvert OI \rvert^2 - R^2$. Dây cung của $\Gamma$ đi qua $I$ dọc theo đường phân giác kẻ từ $A$ có hai đầu là $A$ và $L$ (@fig:tcc-euler-relation). Tam giác vuông $AFI$ cho $\lvert IA \rvert$, và @sec:tcc-excentral cho $\lvert IL \rvert$.

::: figure fig:tcc-euler-relation {fig=g24-tcc-euler-relation width=0.5}
Dây cung $AL$ của đường tròn ngoại tiếp đi qua $I$, và đường thẳng $AL$ đi tiếp đến $I_a$. Đường tròn nét đứt có tâm $L$ đi qua $B$, $C$, $I$ và $I_a$.
:::

::: theorem thm:tcc-euler-relation (Hệ thức Euler) {lean="none: G24 không viết Lean; chứng minh dùng phương tích của một điểm"}
Trong mọi tam giác, ta có

(a) $\lvert OI \rvert^2 = R^2 - 2Rr$;

(b) $\lvert OI_a \rvert^2 = R^2 + 2R r_a$, và với $I_b$ và $I_c$ cũng vậy;

(c) $R \ge 2r$, và đẳng thức xảy ra khi và chỉ khi tam giác đều.
:::

::: proof
Theo @prop:tcc-exradius (a) và @cor:tcc-incentre-excentre (b), các điểm $A$, $I$, $L$, $I_a$ nằm theo thứ tự đó trên tia phân giác gốc $A$. Khoảng cách từ $A$ đến $I$, $L$, $I_a$ lần lượt là $(s - a)/\cos \tfrac{A}{2}$, $(2s - a) / (2 \cos \tfrac{A}{2})$ và $s / \cos \tfrac{A}{2}$. Tam giác vuông $AFI$ có cạnh góc vuông $r$ đối diện với góc $\tfrac{A}{2}$, nên $\lvert IA \rvert = r / \sin \tfrac{A}{2}$. Theo cùng cách đó, $\lvert I_a A \rvert = r_a / \sin \tfrac{A}{2}$. Theo @ex:tcc-ii-a, $\lvert IL \rvert = \lvert I_a L \rvert = 2R \sin \tfrac{A}{2}$.

(a) Đường thẳng $AI$ cắt $\Gamma$ tại $A$ và $L$, và $I$ nằm giữa hai điểm này. Theo @prop:rax-power, các độ dài đại số $\overline{IA}$ và $\overline{IL}$ trái dấu, và ta có
$$ \lvert OI \rvert^2 - R^2 = \overline{IA} \cdot \overline{IL} = - \frac{r}{\sin \frac{A}{2}} \cdot 2R \sin \tfrac{A}{2} = -2Rr . $$

(b) Bây giờ $A$ và $L$ nằm cùng phía đối với $I_a$, nên tích là số dương:
$$ \lvert OI_a \rvert^2 - R^2 = \overline{I_a A} \cdot \overline{I_a L} = \frac{r_a}{\sin \frac{A}{2}} \cdot 2R \sin \tfrac{A}{2} = 2R r_a . $$

(c) Theo (a), $R(R - 2r) = \lvert OI \rvert^2 \ge 0$, và $R > 0$, nên $R \ge 2r$. Đẳng thức xảy ra khi và chỉ khi $O = I$. Trong một tam giác đều, các tâm trùng nhau (@ex:ctr-isosceles-centres). Ngược lại, giả sử $O = I$. Khi đó $O$ cách mỗi đường thẳng chứa cạnh một khoảng $r > 0$, nên không cạnh nào là đường kính. Theo @thm:cir-chord-perp (b), chân đường vuông góc kẻ từ $O$ đến một cạnh là trung điểm của cạnh đó. Vì vậy theo @thm:pyt-similar, một nửa mỗi cạnh bằng $\sqrt{R^2 - r^2}$, và ba cạnh bằng nhau.
:::

Các số của tam giác có các cạnh $13$, $14$, $15$ cho phép ta kiểm tra (a): ở đó $R = \tfrac{65}{8}$ và $r = 4$, nên $\lvert OI \rvert^2 = \tfrac{4225}{64} - 65 = \tfrac{65}{64}$. Theo (b), mọi tâm đường tròn bàng tiếp đều nằm ngoài $\Gamma$.

::: check chk:tcc-euler-relation
1. Cho một tam giác có $R = 5$ và $r = 2$. Tìm $\lvert OI \rvert$.
2. Có tam giác nào có $R = 3$ và $r = 2$ không?
3. Cho một tam giác vuông có hai cạnh góc vuông là $3$ và $4$. Tìm $R$, $r$ và $\lvert OI \rvert$, rồi kiểm tra lại đáp số bằng tọa độ.
:::
