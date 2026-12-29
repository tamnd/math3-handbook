---
title: "Từ điển hình học và số phức"
source: content/G24-olympiad-geometry/08-complex-coordinates/01-cxg-dictionary.md
source_hash: "19b92d74"
translator: agent
reviewed_by: ""
---

Tọa độ biến một hình vẽ thành các phương trình, nhưng trong tọa độ, một phép quay cần một sin và một côsin cho mỗi điểm. Với số phức, một phép quay chỉ là một phép nhân. Mục này chuyển những từ cơ bản của hình học thành các đẳng thức giữa các số phức và số phức liên hợp của chúng.

## Điểm là số phức

Như trong Chương 6, điểm $(x, y)$ là số phức $x + iy$, và số phức của một điểm được viết bằng chữ thường ứng với tên điểm: $a$ cho $A$, $z$ cho $Z$. Ta đo góc bằng độ. Với một góc $\theta$, ta viết $e^{i\theta} = \cos\theta + i\sin\theta$. S23 dùng ký hiệu này với radian (@def:moivre-exp-i-theta), và các quy tắc của nó (@prop:moivre-exp-rules) cũng đúng với độ. Khoảng cách là $\lvert AB \rvert = \lvert a - b \rvert$. Bảng dưới đây gồm những cách chuyển không cần chứng minh: ba dòng đầu là các trung bình cộng của vectơ, và dòng cuối là @prop:polar-rotate-about.

| Hình vẽ | Số phức |
| --- | --- |
| trung điểm của $AB$ | $\tfrac12(a + b)$ |
| trọng tâm của $ABC$ | $\tfrac13(a + b + c)$ |
| $ABCD$ là hình bình hành | $a + c = b + d$, với $A$, $B$, $C$ không thẳng hàng |
| ảnh của $Z$ qua phép quay góc $\theta$ ngược chiều kim đồng hồ quanh $O$ | $o + e^{i\theta}(z - o)$ |

Một số phức $q$ là số thực khi và chỉ khi $q = \overline{q}$, và một số phức $q \ne 0$ là số thuần ảo khi và chỉ khi $q = -\overline{q}$ (@prop:cx-conj-rules (a) và (d)). Hai phép kiểm tra này là lý do để số phức liên hợp có mặt trong mệnh đề tiếp theo. Mệnh đề đó dựa trên thương trong @eq:hmt-arg của Chương 6: với $Y \ne Z$ và $U \ne V$, mỗi acgumen của $(v - u)/(z - y)$ đồng dư với $\measuredangle(YZ, UV)$.

::: proposition prop:cxg-lines (Song song, vuông góc, thẳng hàng) {lean="none: G24 không viết Lean"}
Cho $A \ne B$ và $C \ne D$.

(a) Hai đường thẳng $AB$ và $CD$ song song hoặc trùng nhau khi và chỉ khi
$$ \frac{a - b}{c - d} = \frac{\overline{a} - \overline{b}}{\overline{c} - \overline{d}} . $$

(b) Hai đường thẳng $AB$ và $CD$ vuông góc với nhau khi và chỉ khi
$$ \frac{a - b}{c - d} = -\frac{\overline{a} - \overline{b}}{\overline{c} - \overline{d}} . $$

(c) Một điểm $Z$ nằm trên đường thẳng $AB$ khi và chỉ khi
$$ \frac{z - a}{b - a} = \frac{\overline{z} - \overline{a}}{\overline{b} - \overline{a}} . $$
:::

::: proof
Đặt $q = (a - b)/(c - d) = (b - a)/(d - c)$. Số này khác 0, và $\overline{q}$ là vế phải của (a) theo @prop:cx-conj-rules. Theo @eq:hmt-arg, mỗi acgumen $\theta$ của $q$ thỏa mãn $\measuredangle(CD, AB) \equiv \theta$.

(a) Đẳng thức nói rằng $q$ là số thực, tức là $\theta \equiv 0$. Theo @prop:dan-laws (iii), điều này đúng khi và chỉ khi hai đường thẳng song song hoặc trùng nhau.

(b) Đẳng thức nói rằng $q$ là số thuần ảo, tức là $\theta \equiv 90^\circ$. Theo @prop:dan-laws (iv), điều này đúng khi và chỉ khi hai đường thẳng vuông góc với nhau.

(c) Với $Z = A$, cả hai vế đều bằng 0. Với $Z \ne A$, hai đường thẳng $AZ$ và $AB$ có điểm chung $A$, nên chúng song song hoặc trùng nhau khi và chỉ khi chúng trùng nhau, tức là khi $Z$ nằm trên $AB$. Bây giờ áp dụng (a) cho hai cặp điểm $A$, $Z$ và $A$, $B$.
:::

Mỗi mẫu số trong mệnh đề là hiệu của hai điểm khác nhau. Một công thức có $c - d$ ở mẫu số không có nghĩa khi $C = D$, và một lời giải phải xét riêng trường hợp đó.

## Góc định hướng và thương

Acgumen của $q = (c - b)/(a - b)$ là một góc theo môđun $360^\circ$, còn $\measuredangle ABC$ chỉ được xác định theo môđun $180^\circ$. Phần (b) dưới đây là dạng mà ta dùng nhiều nhất: nó khử môđun của thương và khử cả phần $180^\circ$ dư ra trong cùng một bước.

::: proposition prop:cxg-angle (Góc định hướng và thương) {lean="none: G24 không viết Lean; Mathlib có góc định hướng của hai vectơ trong Mathlib/Geometry/Euclidean/Angle/Oriented, theo môđun 360 độ"}
Cho $A \ne B$ và $C \ne B$, và đặt $q = (c - b)/(a - b)$.

(a) Mỗi acgumen $\theta$ của $q$ thỏa mãn $\measuredangle ABC \equiv \theta$.

(b) Với mỗi $x$ thỏa mãn $x \equiv \measuredangle ABC$, ta có $q/\overline{q} = e^{2ix}$.

(c) Cho $D \ne E$ và $F \ne E$, và đặt $r = (f - e)/(d - e)$. Khi đó $\measuredangle ABC \equiv \measuredangle DEF$ khi và chỉ khi $q/\overline{q} = r/\overline{r}$, tức là khi và chỉ khi $q/r$ là số thực.

(d) Giả sử $A$, $B$, $C$ không thẳng hàng, và gọi $\theta$ là acgumen của $q$ với $-180^\circ < \theta < 180^\circ$. Khi đó $\angle ABC = \lvert\theta\rvert$. Ngoài ra, $\theta > 0$ khi $A$, $B$, $C$ chạy theo chiều kim đồng hồ, và $\theta < 0$ khi chúng chạy ngược chiều kim đồng hồ.
:::

::: proof
(a) Đây là @eq:hmt-arg cho hai đường thẳng $BA$ và $BC$.

(b) Viết $q = \lvert q \rvert e^{i\theta}$. Khi đó $\overline{q} = \lvert q \rvert e^{-i\theta}$, và $q/\overline{q} = e^{2i\theta}$ theo @prop:polar-quotient. Theo (a), $x - \theta$ là một bội của $180^\circ$, nên $2x - 2\theta$ là một bội của $360^\circ$, và $e^{2ix} = e^{2i\theta}$.

(c) Lấy $x \equiv \measuredangle ABC$ và $y \equiv \measuredangle DEF$. Theo (b) và @prop:polar-equal, $q/\overline{q} = r/\overline{r}$ khi và chỉ khi $2x - 2y$ là một bội của $360^\circ$, tức là $x \equiv y$. Đẳng thức $q/\overline{q} = r/\overline{r}$ chính là $q/r = \overline{q}/\overline{r} = \overline{q/r}$, nên nó nói rằng $q/r$ là số thực.

(d) Đặt $u = a - b$ và $v = c - b$, nên $q = v\overline{u}/\lvert u \rvert^2$. Với $u = u_1 + iu_2$ và $v = v_1 + iv_2$, ta có
$$ v\overline{u} = (u_1 v_1 + u_2 v_2) + i(u_1 v_2 - u_2 v_1) . $$
Phần thực là tích vô hướng của hai vectơ $\overrightarrow{BA}$ và $\overrightarrow{BC}$. Vậy $\cos\angle ABC = \operatorname{Re} q / \lvert q \rvert = \cos\theta$, và $\angle ABC = \lvert\theta\rvert$, vì cả hai đều thuộc $[0^\circ, 180^\circ]$. Phần ảo $u_1 v_2 - u_2 v_1$ là số $pv - qu$ của @def:dan-orientation cho bộ ba $B$, $A$, $C$. Nó dương khi và chỉ khi $B$, $A$, $C$ chạy ngược chiều kim đồng hồ, tức là khi $A$, $B$, $C$ chạy theo chiều kim đồng hồ (@lem:dan-orientation (a)). Dấu của nó là dấu của $\sin\theta$, và do đó là dấu của $\theta$.
:::

Phần (d) phù hợp với @prop:dan-signed. Với $A = 1$, $B = 0$, $C = 1 + i$, ta được $q = 1 + i$ và $\theta = 45^\circ$. Ba điểm này chạy theo chiều kim đồng hồ, và Chương 1 đã tìm được $\measuredangle ABC = 45^\circ$ cho chúng. Hãy chú ý thứ tự của các chữ cái: ta quay từ $BA$ đến $BC$ ngược chiều kim đồng hồ khi và chỉ khi đường đi $A$, $B$, $C$ rẽ theo chiều kim đồng hồ.

@fig:cxg-dictionary cho thấy ba phép kiểm tra của mục này. Hình bên trái là @prop:cxg-lines, hình ở giữa là @prop:cxg-angle, và hình bên phải là định lý tiếp theo.

::: figure fig:cxg-dictionary {fig=g24-cxg-dictionary width=0.95}
Bên trái: $AB \parallel CD$ làm cho thương $(a - b)/(c - d)$ là số thực. Ở giữa: acgumen của $(c - b)/(a - b)$ là góc quay từ $BA$ đến $BC$. Bên phải: trên một đường tròn, từ $C$ và từ $D$ ta nhìn $AB$ dưới hai góc định hướng bằng nhau, nên tỉ số của hai thương là số thực.
:::

## Bốn điểm trên một đường tròn

::: theorem thm:cxg-concyclic (Bốn điểm trên một đường tròn) {lean="none: G24 không viết Lean; Mathlib có tiêu chuẩn cùng nằm trên một đường tròn bằng góc định hướng trong Mathlib/Geometry/Euclidean/Angle/Sphere.lean"}
Cho $A$, $B$, $C$, $D$ là bốn điểm khác nhau. Chúng cùng nằm trên một đường tròn hoặc cùng nằm trên một đường thẳng khi và chỉ khi số
$$ k = \frac{(c - a)(d - b)}{(c - b)(d - a)} $$
là số thực.
:::

::: proof
Ta có $k = \dfrac{(a - c)/(b - c)}{(a - d)/(b - d)}$. Theo @prop:cxg-angle (c), áp dụng tại hai đỉnh $C$ và $D$, số $k$ là số thực khi và chỉ khi $\measuredangle BCA \equiv \measuredangle BDA$.

*Trường hợp 1: $C$ và $D$ không nằm trên đường thẳng $AB$.* Theo @thm:dan-concyclic, $\measuredangle ACB \equiv \measuredangle ADB$ khi và chỉ khi bốn điểm cùng nằm trên một đường tròn. Theo @prop:dan-laws (i), đây chính là điều kiện $\measuredangle BCA \equiv \measuredangle BDA$. Bốn điểm không thể cùng nằm trên một đường thẳng, vì $C$ không nằm trên $AB$.

*Trường hợp 2: $C$ nằm trên đường thẳng $AB$.* Khi đó $\measuredangle BCA \equiv 0$. Vậy $k$ là số thực khi và chỉ khi $\measuredangle BDA \equiv 0$, tức là khi $D$ nằm trên $AB$ (@prop:dan-laws (iii)), và khi đó cả bốn điểm nằm trên đường thẳng $AB$. Chúng không thể cùng nằm trên một đường tròn, vì một đường thẳng cắt một đường tròn tại nhiều nhất hai điểm. Nếu $D$ nằm trên $AB$, lập luận này vẫn đúng khi ta đổi vai trò của $C$ và $D$.
:::

Số $k$ được gọi là tỉ số kép, và Chương 11 nghiên cứu nó. Ở đây ta chỉ cần phép kiểm tra này. Trong định lý, bốn điểm phải khác nhau, vì mỗi thừa số là hiệu của hai điểm trong số đó.

::: check chk:cxg-dictionary
1. Cho $a = 0$, $b = 2$, $c = 1 + i$. Tính $q = (c - b)/(a - b)$ và $\measuredangle ABC$. Ba điểm $A$, $B$, $C$ có chạy theo chiều kim đồng hồ không?
2. Các điểm $1$, $i$, $-1$, $1 + 2i$ có cùng nằm trên một đường tròn không?
3. Vì sao phép kiểm tra của @thm:cxg-concyclic không dùng được khi $A = C$?
:::
