---
title: Cái thước và hai phía của một đường thẳng
source: content/S16-euclidean-geometry/01-what-is-a-proof/03-prf-ruler.md
source_hash: "3a3c6b01"
translator: agent
reviewed_by: ""
---

Một cái thước gắn các số lên một đường thẳng, và khoảng cách giữa hai vạch là hiệu của hai số của chúng. Tiên đề thứ hai của ta biến điều này thành một quy tắc của hình học. Nó nối hình học với các số thực, để ta dùng được toàn bộ đại số của các cuốn sách trước.

::: definition def:prf-axiom-ruler (Tiên đề 2: cái thước)
(a) Với hai điểm $A$ và $B$ bất kỳ, có một số $AB \ge 0$, gọi là khoảng cách từ $A$ đến $B$. Ta có $AB = BA$, và $AB = 0$ chỉ khi $A = B$.

(b) Các điểm của mỗi đường thẳng có thể được cho tương ứng với các số thực, mỗi điểm với một số và mỗi số với một điểm. Sự tương ứng này thỏa mãn: với hai điểm $P$ và $Q$ bất kỳ của đường thẳng, có các số $p$ và $q$,
$$ PQ = |p - q|. $$

(c) Với hai điểm phân biệt $A$ và $B$ của một đường thẳng, có thể chọn sự tương ứng sao cho $A$ ứng với số 0 và $B$ ứng với một số dương.
:::

Một sự tương ứng như trong (b) là một cái thước trên đường thẳng, và số của một điểm là tọa độ của nó trên thước này. Phần (c) nói rằng ta có thể đặt số 0 của thước tại bất kỳ điểm nào và quay thước theo chiều nào cũng được. @fig:prf-ruler cho thấy một cái thước với ba điểm.

::: figure fig:prf-ruler {fig=s16-prf-ruler width=1.0}
Một cái thước trên một đường thẳng. Các điểm $A$, $B$ và $C$ ứng với các số $-1$, $1.5$ và $4$, nên $AB = 2.5$, $BC = 2.5$ và $AC = 5$.
:::

## Nằm giữa

::: definition def:prf-between (Nằm giữa)
Điểm $B$ **nằm giữa** $A$ và $C$ nếu $A$, $B$ và $C$ là ba điểm phân biệt thẳng hàng và
$$ AB + BC = AC. $$
:::

Trong @fig:prf-ruler, $AB + BC = 2.5 + 2.5 = 5 = AC$, nên $B$ nằm giữa $A$ và $C$. Định nghĩa chỉ dùng khoảng cách, nhưng với một cái thước, nó trở thành một sự kiện về các số.

::: proposition prop:prf-between-numbers (Nằm giữa trên một cái thước)
Cho $A$, $B$ và $C$ là ba điểm phân biệt của một đường thẳng, ứng với các số $a$, $b$ và $c$ trên một cái thước. Khi đó $B$ nằm giữa $A$ và $C$ khi và chỉ khi $b$ nằm giữa $a$ và $c$, nghĩa là khi $a < b < c$ hoặc $c < b < a$.
:::

::: proof
Theo Tiên đề 2, $AB + BC = |a - b| + |b - c|$ và $AC = |a - c|$. Nếu $a < b < c$ thì $|a - b| + |b - c| = (b - a) + (c - b) = c - a = |a - c|$, và trường hợp $c < b < a$ cũng vậy, chỉ đổi dấu. Nếu $b$ không nằm giữa $a$ và $c$, chẳng hạn $b > a$ và $b > c$, thì $|a - b| + |b - c| = (b - a) + (b - c)$. Số này lớn hơn $|a - c|$, vốn bằng $c - a$ hoặc $a - c$, vì $b > c$ và $b > a$. Trường hợp $b < a$ và $b < c$ cũng vậy.
:::

Trong ba số khác nhau, có đúng một số nằm giữa hai số kia. Vì vậy mệnh đề cho ngay:

::: corollary cor:prf-one-between (Một điểm nằm giữa)
Trong ba điểm phân biệt thẳng hàng, có đúng một điểm nằm giữa hai điểm kia.
:::

Bây giờ ta định nghĩa được những hình tạo bởi các điểm của một đường thẳng.

::: definition def:prf-segment-ray (Đoạn thẳng và tia)
Cho $A$ và $B$ là hai điểm phân biệt. Đoạn thẳng $AB$ gồm $A$, $B$ và mọi điểm nằm giữa $A$ và $B$. Độ dài của nó là khoảng cách $AB$. Tia $AB$ gồm các điểm của đoạn thẳng $AB$ và mọi điểm $C$ sao cho $B$ nằm giữa $A$ và $C$. Điểm $A$ là gốc của tia. Hai tia $OA$ và $OB$ là **hai tia đối nhau** nếu $O$ nằm giữa $A$ và $B$.
:::

Đặt một cái thước với $A$ ở số 0 và $B$ ở một số dương. Khi đó đoạn thẳng $AB$ là tập hợp các điểm có số từ 0 đến số của $B$, và tia $AB$ là tập hợp các điểm có số $\ge 0$. Hai tia đối nhau gốc $O$ hợp lại thành cả đường thẳng.

::: proposition prop:prf-midpoint (Mỗi đoạn thẳng có một trung điểm)
Với mọi đoạn thẳng $AB$, có đúng một điểm $M$ nằm giữa $A$ và $B$ với $AM = MB$. Đó là trung điểm của $AB$.
:::

::: proof
Theo Tiên đề 2 (c), đặt một cái thước trên đường thẳng $AB$ với $A$ ở số 0 và $B$ ở một số $b > 0$. Một điểm $M$ ứng với số $m$ nằm giữa $A$ và $B$ khi và chỉ khi $0 < m < b$, theo @prop:prf-between-numbers. Với $m$ như vậy, $AM = m$ và $MB = b - m$. Vậy $AM = MB$ nghĩa là $m = b - m$, tức là $m = \frac{b}{2}$. Số này nằm giữa 0 và $b$, nên trung điểm tồn tại, và không số nào khác thỏa mãn, nên chỉ có một trung điểm.
:::

Chứng minh này cho thấy phương pháp của mục này: đặt một cái thước lên đường thẳng, và biến câu hỏi thành một câu hỏi về các số.

## Hai phía của một đường thẳng

Một đường thẳng chia mặt phẳng thành hai phần. Muốn đi từ phần này sang phần kia, bạn phải cắt qua đường thẳng. Đó là tiên đề thứ ba.

::: definition def:prf-axiom-plane (Tiên đề 3: hai phía của một đường thẳng)
Các điểm không nằm trên một đường thẳng $\ell$ tạo thành hai tập hợp, gọi là hai phía của $\ell$, sao cho:

(a) nếu $P$ và $Q$ ở cùng một phía của $\ell$ thì đoạn thẳng $PQ$ không cắt $\ell$;

(b) nếu $P$ và $Q$ ở hai phía khác nhau của $\ell$ thì đoạn thẳng $PQ$ cắt $\ell$.
:::

Ở S14, một phía của một đường thẳng là một nửa mặt phẳng, cho bởi một bất phương trình như $y > 2x + 1$. Ở đây các phía đến từ một tiên đề, không có tọa độ. Mỗi điểm không nằm trên $\ell$ ở đúng một trong hai phía, như trong @fig:prf-sides.

::: figure fig:prf-sides {fig=s16-prf-sides width=0.49}
Đường thẳng $\ell$ và hai phía của nó. $P$ và $Q$ ở phía 1, và $PQ$ không cắt $\ell$. $R$ ở phía 2, và $PR$ cắt $\ell$ tại $X$.
:::

::: example ex:prf-sides-chain (Hai lần cắt qua đưa bạn trở lại)
Cho $A$ và $B$ ở hai phía khác nhau của một đường thẳng $\ell$, và $B$ và $C$ ở hai phía khác nhau của $\ell$. Ta chứng minh rằng $A$ và $C$ ở cùng một phía.

Chỉ có hai phía. $A$ không ở phía của $B$, nên $A$ ở phía còn lại. $C$ cũng không ở phía của $B$, nên $C$ ở chính phía còn lại đó. Vậy $A$ và $C$ ở cùng một phía của $\ell$, và theo Tiên đề 3 (a), đoạn thẳng $AC$ không cắt $\ell$.
:::

::: check chk:prf-ruler
1. Trên một cái thước, $P$ ứng với số $-3$ và $Q$ ứng với số $5$. Tìm $PQ$ và số của trung điểm của $PQ$.
2. $A$, $B$ và $C$ thẳng hàng, với $AB = 4$, $BC = 7$ và $AC = 3$. Điểm nào nằm giữa hai điểm kia?
3. $A$ có phải là một điểm của tia $AB$ không? $B$ có phải là một điểm của tia $BA$ không?
4. $P$ và $Q$ ở cùng một phía của $\ell$, còn $Q$ và $R$ ở hai phía khác nhau. Đoạn thẳng $PR$ có cắt $\ell$ không?
:::
