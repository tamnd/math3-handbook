---
title: "Các điểm trên đường tròn đơn vị"
source: content/G24-olympiad-geometry/08-complex-coordinates/02-cxg-unit-circle.md
source_hash: "38c31916"
translator: agent
reviewed_by: ""
---

Nhiều hình vẽ Olympic có một đường tròn đi qua nhiều điểm. Hãy đặt tâm của nó tại 0 và lấy bán kính của nó làm đơn vị độ dài. Cách chọn tọa độ này không làm thay đổi đường thẳng, góc hay tỉ số nào. Trên đường tròn đơn vị, số phức liên hợp là một phân số: từ $\lvert a \rvert = 1$, ta được $a\overline{a} = 1$ theo @prop:plane-modulus-rules (a), nên
$$ \overline{a} = \frac{1}{a} . $$
Các đẳng thức của @sec:cxg-dictionary trở thành những đẳng thức đa thức ngắn. Trong mục này, các chữ $a$, $b$, $c$, $d$ luôn là các điểm của đường tròn đơn vị, còn $z$ có thể là điểm bất kỳ.

## Dây cung và tiếp tuyến

::: proposition prop:cxg-chord (Dây cung và tiếp tuyến) {lean="none: G24 không viết Lean"}
Cho $\lvert a \rvert = \lvert b \rvert = 1$.

(a) Nếu $a \ne b$ thì một điểm $Z$ nằm trên đường thẳng $AB$ khi và chỉ khi $z + ab\,\overline{z} = a + b$.

(b) Một điểm $Z$ nằm trên tiếp tuyến tại $A$ khi và chỉ khi $z + a^2\,\overline{z} = 2a$.
:::

::: proof
(a) Theo @prop:cxg-lines (c), $Z$ nằm trên $AB$ khi và chỉ khi $(z - a)/(b - a) = (\overline{z} - \overline{a})/(\overline{b} - \overline{a})$. Với $\overline{a} = 1/a$ và $\overline{b} = 1/b$, ta có
$$ \frac{\overline{z} - \overline{a}}{\overline{b} - \overline{a}} = \frac{(a\overline{z} - 1)/a}{(a - b)/(ab)} = \frac{-b(a\overline{z} - 1)}{b - a} . $$
Nhân cả hai vế với $b - a \ne 0$. Điều kiện trở thành $z - a = -ab\,\overline{z} + b$, và đây chính là phương trình trong phát biểu.

(b) Tiếp tuyến tại $A$ là đường thẳng đi qua $A$ và vuông góc với bán kính $OA$ (@thm:cir-tangent-radius). Điểm $A$ thỏa mãn phương trình, vì $a + a^2/a = 2a$. Với $Z \ne A$, điểm $Z$ nằm trên tiếp tuyến khi và chỉ khi $AZ \perp OA$. Theo @prop:cxg-lines (b), điều này có nghĩa là $(z - a)/a = -(\overline{z} - 1/a)/(1/a) = -(a\overline{z} - 1)$, tức là $z - a = -a^2\overline{z} + a$.
:::

Phần (b) là phần (a) với $b = a$: tiếp tuyến là dây cung có hai đầu đã nhập làm một. Đây không phải là một chứng minh, nhưng nó giúp ta nhớ công thức.

::: proposition prop:cxg-foot (Chân đường vuông góc) {lean="none: G24 không viết Lean"}
Cho $\lvert a \rvert = \lvert b \rvert = 1$ với $a \ne b$, và cho $Z$ là một điểm bất kỳ của mặt phẳng. Chân đường vuông góc kẻ từ $Z$ đến đường thẳng $AB$ là
$$ p = \tfrac12\bigl(a + b + z - ab\,\overline{z}\bigr) , $$
và ảnh đối xứng của $Z$ qua đường thẳng $AB$ là $2p - z = a + b - ab\,\overline{z}$.
:::

::: proof
Điểm $P$ nằm trên $AB$ theo @prop:cxg-chord (a), vì
$$ p + ab\,\overline{p} = \tfrac12\Bigl(a + b + z - ab\,\overline{z} + ab\Bigl(\frac1a + \frac1b + \overline{z} - \frac{z}{ab}\Bigr)\Bigr) = a + b . $$
Tiếp theo, $2(z - p) = z - a - b + ab\,\overline{z}$, và số phức liên hợp của nó là $\overline{z} - 1/a - 1/b + z/(ab) = 2(z - p)/(ab)$. Ngoài ra, $\overline{a - b} = (b - a)/(ab)$. Vậy thương $s = (z - p)/(a - b)$ thỏa mãn $\overline{s} = -s$. Nếu $z \ne p$ thì $ZP \perp AB$ theo @prop:cxg-lines (b), nên $P$ là chân đường vuông góc. Nếu $z = p$ thì $Z$ nằm trên $AB$ và chính nó là chân đường vuông góc. Ảnh đối xứng của $Z$ qua $AB$ là điểm $2p - z$, vì $P$ là trung điểm của đoạn thẳng nối $Z$ với ảnh của nó.
:::

Điểm $Z$ không cần nằm trên đường tròn: công thức đúng với mọi điểm của mặt phẳng. Chỉ hai đầu của dây cung phải nằm trên đường tròn.

## Hai dây cung và hai tiếp tuyến

Phương của một dây cung được cho bởi một tích. Với $a \ne b$ trên đường tròn, ta có $\overline{a - b} = (b - a)/(ab)$, nên
$$ \frac{a - b}{\overline{a - b}} = -ab . $$ {#eq:cxg-chord-direction}

::: proposition prop:cxg-chords-meet (Hai dây cung) {lean="none: G24 không viết Lean"}
Cho $a$, $b$, $c$, $d$ nằm trên đường tròn đơn vị với $a \ne b$ và $c \ne d$.

(a) Hai đường thẳng $AB$ và $CD$ song song hoặc trùng nhau khi và chỉ khi $ab = cd$.

(b) Nếu $ab \ne cd$ thì hai đường thẳng $AB$ và $CD$ cắt nhau tại đúng một điểm, đó là điểm
$$ z = \frac{ab(c + d) - cd(a + b)}{ab - cd} . $$
:::

::: proof
(a) Theo @prop:cxg-lines (a), hai đường thẳng song song hoặc trùng nhau khi và chỉ khi $(a - b)/\overline{(a - b)} = (c - d)/\overline{(c - d)}$. Theo @eq:cxg-chord-direction, điều này có nghĩa là $-ab = -cd$.

(b) Theo (a), hai đường thẳng không song song và không trùng nhau, nên chúng cắt nhau tại đúng một điểm $Z$. Theo @prop:cxg-chord (a), $z + ab\,\overline{z} = a + b$ và $z + cd\,\overline{z} = c + d$. Nhân phương trình thứ nhất với $cd$ và phương trình thứ hai với $ab$, rồi trừ vế theo vế. Các số hạng chứa $\overline{z}$ triệt tiêu, và $(ab - cd)z = ab(c + d) - cd(a + b)$.
:::

Khi $ab = cd$, hai đường thẳng trùng nhau khi và chỉ khi $\{a, b\} = \{c, d\}$, vì một đường thẳng cắt đường tròn tại nhiều nhất hai điểm. Vậy hai dây cung khác nhau với $ab = cd$ thì song song và không có điểm chung.

::: proposition prop:cxg-tangents-meet (Hai tiếp tuyến) {lean="none: G24 không viết Lean"}
Cho $a \ne b$ nằm trên đường tròn đơn vị. Hai tiếp tuyến tại $A$ và $B$ cắt nhau khi và chỉ khi $a + b \ne 0$, và khi đó chúng cắt nhau tại một điểm duy nhất
$$ t = \frac{2ab}{a + b} . $$
:::

::: proof
Một điểm chung $Z$ thỏa mãn $z + a^2\overline{z} = 2a$ và $z + b^2\overline{z} = 2b$ theo @prop:cxg-chord (b). Trừ vế theo vế, ta được $(a^2 - b^2)\overline{z} = 2(a - b)$, và sau khi chia cho $a - b \ne 0$, ta được $(a + b)\overline{z} = 2$. Nếu $a + b = 0$ thì không điểm nào thỏa mãn đẳng thức này, nên hai tiếp tuyến không có điểm chung. Nếu $a + b \ne 0$ thì $\overline{z} = 2/(a + b)$, và $z = 2/(1/a + 1/b) = 2ab/(a + b)$. Vậy có nhiều nhất một điểm chung. Điểm $t$ này đúng là một điểm chung: $t + a^2\overline{t} = (2ab + 2a^2)/(a + b) = 2a$, và tương tự với $b$.
:::

Khi $a + b = 0$, dây cung $AB$ là một đường kính, và hai tiếp tuyến song song với nhau. @fig:cxg-chord cho thấy các công thức của mục này trong một hình vẽ.

::: figure fig:cxg-chord {fig=g24-cxg-chord width=0.6}
Đường tròn đơn vị với dây cung $AB$ và chân $P$ của đường vuông góc kẻ từ một điểm $Z$ nằm bên ngoài đường tròn. Hai tiếp tuyến tại $A$ và $B$ cắt nhau tại $T = 2ab/(a + b)$.
:::

## Trực tâm

::: proposition prop:cxg-orthocentre (Trực tâm và tâm đường tròn chín điểm) {lean="none: G24 không viết Lean"}
Cho $ABC$ là một tam giác có đường tròn ngoại tiếp là đường tròn đơn vị. Khi đó trực tâm là $h = a + b + c$, tâm đường tròn chín điểm là $n = \tfrac12(a + b + c)$, và bán kính của đường tròn chín điểm là $\tfrac12$. Nếu góc tại $C$ vuông thì $h = c$.
:::

::: proof
Tâm đường tròn ngoại tiếp là $o = 0$, và phép cộng số phức là phép cộng vectơ. Vậy $h = a + b + c$ chính là @prop:tcc-ah-om. Theo @thm:tcc-nine-point, $N$ là trung điểm của $OH$, nên $n = \tfrac12 h$, và bán kính bằng một nửa bán kính đường tròn ngoại tiếp, mà bán kính này bằng 1. Nếu góc tại $C$ vuông thì $AB$ là một đường kính (@cor:cir-semicircle), nên $a + b = 0$ và $h = c$.
:::

Công thức này đúng cho cả tam giác nhọn, tam giác vuông và tam giác tù. @fig:cxg-orthocentre vẽ một tam giác tù, trong đó $H$ nằm bên ngoài đường tròn. @exr:cxg-nine-point chứng minh lại định lý đường tròn chín điểm, mỗi điểm chỉ cần một dòng.

::: figure fig:cxg-orthocentre {fig=g24-cxg-orthocentre width=0.55}
Một tam giác tù trên đường tròn đơn vị. Trực tâm $H = a + b + c$ nằm bên ngoài đường tròn. Đường tròn chín điểm, vẽ bằng nét đứt, có tâm $N = \tfrac12(a + b + c)$ và bán kính $\tfrac12$.
:::

::: check chk:cxg-unit-circle
1. Viết phương trình của đường thẳng đi qua $1$ và $i$. Điểm $\tfrac12(1 + i)$ có nằm trên đường thẳng này không?
2. Hai tiếp tuyến tại $1$ và $i$ cắt nhau tại đâu?
3. Cho tam giác có các đỉnh $1$, $i$, $-1$. Tìm $h$ và cho biết vì sao đáp số là một đỉnh.
:::
