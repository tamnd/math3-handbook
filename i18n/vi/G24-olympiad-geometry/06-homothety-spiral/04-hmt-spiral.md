---
title: "Phép đồng dạng xoắn"
source: content/G24-olympiad-geometry/06-homothety-spiral/04-hmt-spiral.md
source_hash: "37118a92"
translator: agent
reviewed_by: ""
---

Một phép vị tự giữ nguyên phương của mỗi đường thẳng. Để biến một đoạn thẳng thành một đoạn thẳng không song song với nó, ta thực hiện một phép quay trước, rồi đến một phép vị tự có cùng tâm, và ta dùng số phức.

Ta đồng nhất điểm $(x, y)$ với số phức $x + iy$, như trong S23. Số phức của một điểm được viết bằng chữ thường ứng với tên điểm: $a$ cho $A$, $o$ cho $O$. Ta đo góc bằng độ, như trong Chương 1, nên một acgumen của một số phức được xác định theo môđun $360^\circ$ (@prop:polar-equal).

## Định nghĩa

::: definition def:hmt-spiral (Phép đồng dạng xoắn) {lean="none: G24 không viết Lean; phép biến hình này là một phép quay, rồi đến AffineMap.homothety có cùng tâm"}
Cho $O$ là một điểm, $k > 0$ là một số thực và $\theta$ là một góc, và đặt $w = k(\cos\theta + i\sin\theta)$. Giả sử $w \ne 1$. *Phép đồng dạng xoắn* có tâm $O$, tỉ số đồng dạng $k$ và góc $\theta$ biến mỗi điểm $Z$ thành điểm $Z'$ với
$$ z' = o + w(z - o) . $$
:::

Phép biến hình này còn được gọi là phép vị tự quay. Theo @prop:polar-rotate-about, để có nó, ta thực hiện phép quay quanh $O$ một góc $\theta$ trước, rồi đến phép vị tự có tâm $O$ và tỉ số $k$. G2 chỉ dùng tên gọi phép đồng dạng xoắn cho $k \ne 1$, trong phần sau @thm:ipl-similarity-fixed-point. Ta cho phép $k = 1$, nên các phép quay khác phép đồng nhất cũng là phép đồng dạng xoắn. Với $\theta = 0^\circ$ và $\theta = 180^\circ$, ta được các phép vị tự có tỉ số lần lượt là $k$ và $-k$. Tâm là điểm duy nhất được giữ nguyên, vì $z' = z$ có nghĩa là $(w - 1)(z - o) = 0$.

Từ công thức, ta có $z' - y' = w(z - y)$ với mọi điểm $Y$ và $Z$. Vậy phép biến hình này nhân mọi độ dài với $k$ và quay mọi đoạn thẳng một góc $\theta$.

Góc định hướng được tính từ các thương. Cho $Y \ne Z$ và $U \ne V$, và gọi $\varphi$ là một acgumen của $(v - u)/(z - y)$. Khi đó
$$ \measuredangle(YZ, UV) \equiv \varphi . $$ {#eq:hmt-arg}
Thật vậy, gọi $\alpha$ và $\beta$ lần lượt là acgumen của $z - y$ và $v - u$. Đường thẳng $YZ$ chứa $y$ và $y + \cos\alpha + i\sin\alpha$, nên góc nghiêng của nó đồng dư với $\alpha$ theo @lem:dan-direction (a). Theo cùng cách đó, góc nghiêng của $UV$ đồng dư với $\beta$, và $\beta - \alpha$ là một acgumen của thương (@prop:polar-quotient). Vậy thương là số thực khi và chỉ khi hai đường thẳng song song hoặc trùng nhau (@prop:dan-laws (iii)).

## Tâm ứng với hai đoạn thẳng

::: theorem thm:hmt-spiral-centre (Tâm của một phép đồng dạng xoắn) {lean="none: G24 không viết Lean; Mathlib không có tâm của một phép đồng dạng xoắn"}
Cho các điểm $A \ne B$ và $C \ne D$ sao cho hai đường thẳng $AB$ và $CD$ không song song và không trùng nhau, và gọi $X$ là giao điểm của chúng.

(a) Có đúng một phép đồng dạng xoắn $f$ biến $A$ thành $C$ và $B$ thành $D$. Tỉ số đồng dạng của nó là $\lvert CD \rvert / \lvert AB \rvert$, và góc của nó là một acgumen của $(d - c)/(b - a)$.

(b) Giả sử $A \ne C$ và $B \ne D$. Gọi $\Gamma_A$ là đường tròn $XAC$ nếu $X$ khác $A$ và $C$. Nếu $X = A$, gọi $\Gamma_A$ là đường tròn đi qua $A$ và $C$ và tiếp xúc với $AB$ tại $A$; nếu $X = C$, gọi $\Gamma_A$ là đường tròn đi qua $A$ và $C$ và tiếp xúc với $CD$ tại $C$. Đường tròn $\Gamma_B$ được xác định theo cùng cách đó từ $B$ và $D$. Khi đó tâm $O$ của $f$ nằm trên $\Gamma_A$ và trên $\Gamma_B$. Nếu hai đường tròn này cắt nhau tại hai điểm thì $O$ là điểm khác $X$. Nếu chúng tiếp xúc với nhau thì $O = X$.

(c) Nếu $A = C$ thì tâm là $A$. Nếu $B = D$ thì tâm là $B$.
:::

::: proof
(a) Một phép đồng dạng xoắn là một phép biến hình $z \mapsto wz + v$ với $v = (1 - w)o$. Nó biến $A$ thành $C$ và $B$ thành $D$ khi và chỉ khi $wa + v = c$ và $wb + v = d$. Trừ hai đẳng thức cho nhau, ta được $w = (d - c)/(b - a)$, và khi đó $v = c - wa$. Vậy có nhiều nhất một phép biến hình như thế. Theo @eq:hmt-arg, số $w$ này không phải là số thực, vì $AB$ và $CD$ không song song và không trùng nhau. Vậy $w \ne 0, 1$, và phép biến hình với $o = v/(1 - w)$ là một phép đồng dạng xoắn có $f(A) = C$ và $f(B) = D$. Tỉ số đồng dạng của nó là $\lvert w \rvert = \lvert CD \rvert / \lvert AB \rvert$, và góc của nó là một acgumen của $w$.

(c) Nếu $A = C$ thì $f$ giữ nguyên $A$, mà tâm là điểm duy nhất được $f$ giữ nguyên. Với $B$ cũng vậy.

(b) Gọi $\theta$ là góc của $f$; khi đó $\measuredangle(AB, CD) \equiv \theta$ theo @eq:hmt-arg. *Tâm khác cả bốn điểm đã cho.* Nếu $O = A$ thì $C = f(A) = A$. Nếu $O = C$ thì $f(C) = C = f(A)$, và $A = C$ vì $f$ biến hai điểm khác nhau thành hai điểm khác nhau. Theo cùng cách đó, $O \ne B, D$.

*Tâm nằm trên $\Gamma_A$.* Ta có $c - o = w(a - o)$ với $w$ không phải là số thực. Vậy $O$ không nằm trên đường thẳng $AC$, và $\measuredangle AOC \equiv \theta$ theo @eq:hmt-arg. Trước hết, xét trường hợp $X \ne A, C$. Khi đó $X$ không nằm trên $AC$: nếu $X$ nằm trên $AC$ thì đường thẳng $XA = AB$ chứa $C$, và $C = X$. Ngoài ra $\measuredangle AXC = \measuredangle(AB, CD) \equiv \theta \equiv \measuredangle AOC$, nên $O$ nằm trên đường tròn $XAC$ theo @thm:dan-concyclic. Tiếp theo, xét trường hợp $X = A$. Khi đó $CD$ và $CA$ là cùng một đường thẳng, nên $\measuredangle(AB, AC) \equiv \theta \equiv \measuredangle AOC$. Theo @prop:dan-tangent, đường thẳng $AB$ tiếp xúc với đường tròn $AOC$ tại $A$. Chỉ có một đường tròn đi qua $C$ và tiếp xúc với $AB$ tại $A$: tâm của nó nằm trên đường thẳng vuông góc với $AB$ tại $A$ (@thm:cir-tangent-radius) và trên đường trung trực của $AC$. Vậy đường tròn $AOC$ là $\Gamma_A$. Trường hợp $X = C$ được chứng minh tương tự với $\measuredangle(CD, CA) \equiv -\theta \equiv \measuredangle COA$. Vì $d - o = w(b - o)$ nên các bước như trên cho thấy $O$ nằm trên $\Gamma_B$.

*Hai đường tròn.* Cả hai đường tròn đều đi qua $X$. Đường tròn $\Gamma_A$ chỉ cắt đường thẳng $AB$ tại $A$ và $X$, vì một đường thẳng cắt một đường tròn tại nhiều nhất hai điểm (@cor:cir-line-twice), và một tiếp tuyến chỉ cắt đường tròn tại một điểm. Theo cùng cách đó, $\Gamma_B$ chỉ cắt $AB$ tại $B$ và $X$. Nếu $\Gamma_A = \Gamma_B$ thì $\{A, X\} = \{B, X\}$, nên $A = X = B$, điều này sai. Vậy hai đường tròn khác nhau và có nhiều nhất hai điểm chung. Nếu $O \ne X$ thì hai điểm chung này là $X$ và $O$.

Bây giờ xét trường hợp $O = X$. Khi đó $X$ khác $A$, $B$, $C$ và $D$, nên $\Gamma_A$ là đường tròn $OAC$ và $\Gamma_B$ là đường tròn $OBD$. Từ $c - o = w(a - o)$, ta được $(a - c)/(o - c) = (w - 1)/w$. Thương $(b - d)/(o - d)$ cũng bằng số này, nên $\measuredangle OCA \equiv \measuredangle ODB$ theo @eq:hmt-arg. Ngoài ra, $OA$, $AB$ và $OB$ là cùng một đường thẳng. Vậy theo @prop:dan-tangent, một đường thẳng $t$ đi qua $O$ tiếp xúc với $\Gamma_A$ khi và chỉ khi nó tiếp xúc với $\Gamma_B$. Tâm của cả hai đường tròn nằm trên đường thẳng đi qua $O$ và vuông góc với tiếp tuyến chung $t$ này. Nếu hai đường tròn có một điểm chung thứ hai $Z$ thì cả hai tâm cũng nằm trên đường trung trực của $OZ$. Đường trung trực này không đi qua $O$, nên nó và đường thẳng đi qua $O$ vuông góc với $t$ có nhiều nhất một điểm chung. Khi đó hai tâm trùng nhau, nên hai đường tròn cùng đi qua $O$ này trùng nhau, và điều này sai. Vậy hai đường tròn tiếp xúc với nhau tại $O$. Do đó chúng cắt nhau tại hai điểm khi và chỉ khi $O \ne X$, và (b) được chứng minh.
:::

Định lý này cho một cách dựng bằng thước thẳng và compa: dựng $X$ và hai đường tròn, rồi lấy điểm chung thứ hai của chúng (@fig:hmt-spiral). Trường hợp hai đường tròn tiếp xúc nhau có xảy ra, như @exr:hmt-spiral-numbers cho thấy.

::: figure fig:hmt-spiral {fig=g24-hmt-spiral width=0.6}
Phép đồng dạng xoắn biến $A$ thành $C$ và $B$ thành $D$. Hai đường thẳng $AB$ và $CD$ cắt nhau tại $X$. Hai đường tròn $XAC$ và $XBD$ cắt lại nhau tại tâm $O$, và hai tam giác $OAB$ và $OCD$ đồng dạng.
:::

## Phép đồng dạng xoắn thứ hai

::: proposition prop:hmt-second-spiral (Phép đồng dạng xoắn thứ hai) {lean="none: G24 không viết Lean; chứng minh là một phép tính với số phức"}
Cho $f$ là một phép đồng dạng xoắn có tâm $O$, với $f(A) = C$ và $f(B) = D$, trong đó $A \ne B$ và $O$ khác $A$ và $B$.

(a) Có một phép đồng dạng xoắn $g$ có tâm $O$ biến $A$ thành $B$ và $C$ thành $D$. Nếu $O$, $A$, $B$ không thẳng hàng thì hai tam giác $OAB$ và $OCD$ đồng dạng. Nếu $O$, $A$, $C$ không thẳng hàng thì hai tam giác $OAC$ và $OBD$ đồng dạng.

(b) Nếu $O$ nằm trên đường thẳng $AB$ thì $g$ là một phép vị tự, và hai đường thẳng $AC$ và $BD$ song song hoặc trùng nhau. Nếu $O$ không nằm trên đường thẳng $AB$ thì hai đường thẳng $AC$ và $BD$ cắt nhau tại một điểm $Y$, và $O$ nằm trên hai đường tròn ứng với $g$ trong @thm:hmt-spiral-centre (b). Khi $Y$ khác cả bốn điểm đã cho, đó là hai đường tròn $YAB$ và $YCD$.
:::

::: proof
(a) Gọi $w$ là số phức ứng với $f$; khi đó $c - o = w(a - o)$ và $d - o = w(b - o)$. Đặt $u = (b - o)/(a - o)$. Khi đó $d - o = wu(a - o) = u(c - o)$. Ở đây $u \ne 0$ vì $B \ne O$, và $u \ne 1$ vì $A \ne B$. Vậy $g(z) = o + u(z - o)$ là một phép đồng dạng xoắn với $g(A) = B$ và $g(C) = D$. Phép biến hình $f$ biến $O$, $A$, $B$ lần lượt thành $O$, $C$, $D$ và nhân mọi độ dài với tỉ số đồng dạng của nó. Vậy hai tam giác $OAB$ và $OCD$ đồng dạng theo @thm:smr-sss. Với $g$, lập luận này cho kết quả về $OAC$ và $OBD$.

(b) Số $u$ là số thực khi và chỉ khi $O$, $A$, $B$ thẳng hàng. Khi đó $g$ là một phép vị tự có tỉ số $u$, và nó biến đường thẳng $AC$ thành đường thẳng $BD$, nên hai đường thẳng này song song hoặc trùng nhau (@prop:hmt-image (b)). Bây giờ xét trường hợp $u$ không phải là số thực. Ta có $A \ne C$, vì $A \ne O$ và $f$ chỉ giữ nguyên $O$; tương tự, $B \ne D$. Vì $d - b = u(c - a)$ nên hai đường thẳng $AC$ và $BD$ không song song và không trùng nhau theo @eq:hmt-arg. Ngoài ra $A \ne B$, và $C \ne D$ vì $f$ biến hai điểm khác nhau thành hai điểm khác nhau. Bây giờ áp dụng @thm:hmt-spiral-centre (b) cho $g$ và hai đoạn thẳng $AC$ và $BD$.
:::

## Điểm Miquel là tâm của phép đồng dạng xoắn

@fig:hmt-miquel cho thấy bốn điểm, bốn đường thẳng đi qua chúng, và điểm Miquel của bốn đường thẳng này.

::: figure fig:hmt-miquel {fig=g24-hmt-miquel width=0.6}
Điểm Miquel $M$ của các đường thẳng $AB$, $CD$, $AC$, $BD$ nằm trên các đường tròn $XAC$, $XBD$, $YAB$, $YCD$. Nó là tâm của cả hai phép đồng dạng xoắn.
:::

::: proposition prop:hmt-miquel-spiral (Điểm Miquel là tâm của hai phép đồng dạng xoắn) {lean="none: G24 không viết Lean; định lý Miquel không có trong Mathlib"}
Cho bốn điểm $A$, $B$, $C$, $D$, trong đó không có ba điểm nào thẳng hàng. Giả sử hai đường thẳng $AB$ và $CD$ cắt nhau tại $X$, và hai đường thẳng $AC$ và $BD$ cắt nhau tại $Y$. Khi đó các đường thẳng $AB$, $CD$, $AC$, $BD$ tạo thành một tứ giác toàn phần. Điểm Miquel $M$ của nó là tâm của hai phép đồng dạng xoắn. Một phép biến $A$ thành $C$ và $B$ thành $D$, còn phép kia biến $A$ thành $B$ và $C$ thành $D$.
:::

::: proof
Trong bốn đường thẳng, có hai đường cắt nhau tại $X$ và hai đường cắt nhau tại $Y$; mỗi cặp còn lại cắt nhau tại một trong các điểm $A$, $B$, $C$, $D$. Không có ba đường nào cùng đi qua một điểm, vì trong bốn điểm $A$, $B$, $C$, $D$ không có ba điểm nào thẳng hàng. Vậy các đường thẳng này tạo thành một tứ giác toàn phần, với các tam giác $XAC$, $XBD$, $YAB$, $YCD$. Theo @thm:cyq-miquel, $M$ nằm trên bốn đường tròn ngoại tiếp của chúng và không phải là một đỉnh. Điểm $X$ khác $A$, $B$, $C$, $D$, nên @thm:hmt-spiral-centre (b) áp dụng được với hai đường tròn $XAC$ và $XBD$. Hai đường tròn này cắt nhau tại $X$ và tại $M \ne X$, nên chúng không tiếp xúc với nhau, và tâm là $M$. Lập luận tương tự với $Y$ và hai đường tròn $YAB$ và $YCD$ cho kết quả về phép đồng dạng xoắn thứ hai.
:::

::: check chk:hmt-spiral
1. Cho $A = 0$, $B = 2$, $C = 4 + 2i$, $D = 4 + 6i$. Tìm số $w$ và tâm $O$ của phép đồng dạng xoắn biến $A$ thành $C$ và $B$ thành $D$.
2. Trong câu 1, tìm $X$, và kiểm tra rằng $O$ nằm trên hai đường tròn $XAC$ và $XBD$.
3. Cho $A \ne B$ và $C \ne D$ với $AB \parallel CD$. Phép biến hình $z \mapsto wz + v$ nào biến $A$ thành $C$ và $B$ thành $D$? Khi nào nó là một phép đồng dạng xoắn?
:::
