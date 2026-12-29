---
title: "Định lý Stewart"
source: content/G24-olympiad-geometry/07-lengths-sines/04-lgt-stewart.md
source_hash: "d3ffdb66"
translator: agent
reviewed_by: ""
---

Bổ đề tỉ số cho biết một đường cevian cắt cạnh tại điểm nào. Nhiều khi ta còn cần độ dài của đường cevian. Định lý côsin cho độ dài này, nhưng với một công thức chung cho mọi đường cevian, ta không phải làm lại phép tính mỗi lần.

## Định lý

::: theorem thm:lgt-stewart (Định lý Stewart) {lean="none: G24 không viết Lean; chứng minh là một phép tính với vectơ"}
Cho $D$ là một điểm của đường thẳng $BC$ của tam giác $ABC$, và đặt $d = \lvert AD \rvert$. Với các độ dài đại số trên đường thẳng $BC$, ta có
$$ b^2 \, \overline{BD} + c^2 \, \overline{DC} = \overline{BC} \, \bigl( d^2 + \overline{BD} \cdot \overline{DC} \bigr) . $$ {#eq:lgt-stewart-directed}
Nếu $D$ nằm giữa $B$ và $C$, với $m = \lvert BD \rvert$ và $n = \lvert DC \rvert$, thì đẳng thức này trở thành
$$ b^2 m + c^2 n = a \bigl( d^2 + mn \bigr) . $$ {#eq:lgt-stewart}
:::

Đây là **định lý Stewart**. @fig:lgt-stewart cho thấy các độ dài. Dạng với độ dài đại số đúng với mọi điểm của đường thẳng $BC$, kể cả $D = B$ và $D = C$. Tại hai điểm này, nó lần lượt trở thành $c^2 = c^2$ và $b^2 = b^2$.

::: figure fig:lgt-stewart {fig=g24-lgt-stewart width=0.7}
Đường cevian $AD$ có độ dài $d$ chia cạnh $BC$ có độ dài $a$ thành hai phần $m$ và $n$.
:::

::: proof
Lấy chiều từ $B$ đến $C$ làm chiều dương của đường thẳng $BC$, nên $\overline{BC} = a$. Viết $D = B + s(C - B)$. Khi đó $\overline{BD} = sa$ và $\overline{DC} = (1 - s)a$ (@lem:rax-directed-rules). Đặt $\mathbf{u} = B - A$ và $\mathbf{v} = C - A$. Khi đó $D - A = (1 - s)\mathbf{u} + s\mathbf{v}$ và $\lvert \mathbf{v} - \mathbf{u} \rvert^2 = a^2$, nên $2\,\mathbf{u} \cdot \mathbf{v} = b^2 + c^2 - a^2$. Vậy ta có
$$ d^2 = (1 - s)^2 c^2 + s^2 b^2 + s(1 - s)(b^2 + c^2 - a^2) = (1 - s)c^2 + s b^2 - s(1 - s)a^2 . $$
Nhân hai vế với $a$ và chuyển vế số hạng cuối. Ta được $sa\,b^2 + (1 - s)a\,c^2 = a\bigl(d^2 + sa \cdot (1 - s)a\bigr)$, chính là @eq:lgt-stewart-directed. Khi $D$ nằm giữa $B$ và $C$, ba độ dài đại số là $m$, $n$ và $a$.
:::

Nếu $D$ nằm trên phần kéo dài của $BC$ về phía $C$ thì $\overline{DC} = -n$, và @eq:lgt-stewart-directed trở thành $b^2 m - c^2 n = a(d^2 - mn)$. Một chứng minh bằng định lý côsin phải xét riêng hai vị trí này, còn với vectơ thì không cần chia trường hợp.

## Đường trung tuyến và đường phân giác

Với trung điểm $M$ của $BC$, thay $m = n = a/2$ vào @eq:lgt-stewart. Ta được $b^2 + c^2 = 2\lvert AM \rvert^2 + a^2/2$, chính là định lý Apollonius (@thm:cop-apollonius).

::: corollary cor:lgt-bisector (Độ dài đường phân giác) {lean="none: G24 không viết Lean; hệ quả là định lý Stewart cùng với tỉ số của đường phân giác"}
Cho đường phân giác của góc $A$ cắt $BC$ tại $D$, và đặt $s = \tfrac12 (a + b + c)$. Khi đó
$$ \lvert AD \rvert^2 = bc \Bigl( 1 - \frac{a^2}{(b + c)^2} \Bigr) = \frac{4bc\,s(s - a)}{(b + c)^2} . $$
:::

::: proof
Theo @thm:smr-angle-bisector, $m = ac/(b + c)$ và $n = ab/(b + c)$. Khi đó $b^2 m + c^2 n = abc$ và $mn = a^2 bc/(b + c)^2$. Thay vào @eq:lgt-stewart và chia hai vế cho $a$, ta được $bc = \lvert AD \rvert^2 + a^2 bc/(b + c)^2$. Với dạng thứ hai, ta có $(b + c)^2 - a^2 = (b + c - a)(b + c + a) = 4(s - a)s$.
:::

::: example ex:lgt-cevians-13 (Ba đường cevian của một tam giác)
Cho tam giác $ABC$ có $a = 14$, $b = 15$, $c = 13$. Tìm độ dài của đường trung tuyến, đường phân giác và đường cao kẻ từ $A$.
:::

*Từ hình vẽ đến ý tưởng.* Mỗi đường cevian có chân ở một vị trí đã biết trên $BC$. Đó là trung điểm, điểm cho bởi định lý đường phân giác, và chân đường cao. Định lý Stewart chỉ cần hai phần $m$ và $n$.

::: proof
Đường trung tuyến: $m = n = 7$, và $225 \cdot 7 + 169 \cdot 7 = 14(d^2 + 49)$ cho $d^2 = 148$, nên $d = 2\sqrt{37}$. Đường phân giác: $b + c = 28$ và $a^2/(b + c)^2 = 1/4$, nên @cor:lgt-bisector cho $d^2 = 195 \cdot \tfrac34 = 146.25$ và $d = \tfrac32 \sqrt{65}$. Đường cao: đặt $m = \overline{BD}$ và $n = \overline{DC}$ với $D$ là chân đường cao, nên $m + n = 14$ trong mọi trường hợp. Khi đó $c^2 - m^2 = b^2 - n^2$, nên $n - m = 56/14 = 4$, $m = 5$ và $n = 9$. Cả hai giá trị đều dương, nên $D$ nằm bên trong cạnh. Định lý Stewart cho $225 \cdot 5 + 169 \cdot 9 = 14(d^2 + 45)$, nên $d^2 = 144$ và $d = 12$. Kết quả này phù hợp với $\sqrt{c^2 - m^2} = \sqrt{169 - 25}$.
:::

::: check chk:lgt-stewart
1. Cho tam giác có $a = 6$, $b = 4$, $c = 5$, và cho điểm $D$ của cạnh $BC$ với $\lvert BD \rvert = 2$. Tìm $\lvert AD \rvert$.
2. Trong tam giác đó, cho điểm $E$ của đường thẳng $BC$ nằm trên phần kéo dài về phía $C$ với $\lvert CE \rvert = 2$. Tìm $\lvert AE \rvert$ bằng @eq:lgt-stewart-directed.
3. Với những tam giác nào thì đường phân giác kẻ từ $A$ dài bằng đường trung tuyến kẻ từ $A$?
:::
