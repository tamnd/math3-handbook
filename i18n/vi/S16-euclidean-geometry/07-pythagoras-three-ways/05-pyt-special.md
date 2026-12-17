---
title: "Các tam giác đặc biệt và các tam giác có cạnh nguyên"
source: content/S16-euclidean-geometry/07-pythagoras-three-ways/05-pyt-special.md
source_hash: "b95120e7"
translator: agent
reviewed_by: ""
---

Có hai tam giác vuông xuất hiện rất thường xuyên: nửa hình vuông và nửa tam giác đều. Các cạnh của chúng suy ra từ định lý Pythagore, và các góc của chúng suy ra từ các chương trước. Sau đó, mục này hỏi những tam giác vuông nào có các cạnh là số tự nhiên.

## Nửa hình vuông và nửa tam giác đều

Hai tam giác này được vẽ trong @fig:pyt-special.

::: proposition prop:pyt-special (Hai tam giác đặc biệt)
(a) Trong tam giác vuông có các góc $45^\circ$, $45^\circ$, $90^\circ$ và hai cạnh góc vuông bằng $s$, cạnh huyền bằng $s\sqrt2$.

(b) Trong tam giác vuông có các góc $30^\circ$, $60^\circ$, $90^\circ$ và cạnh huyền $2s$, cạnh góc vuông đối diện với góc $30^\circ$ bằng $s$, và cạnh góc vuông đối diện với góc $60^\circ$ bằng $s\sqrt3$.
:::

::: figure fig:pyt-special {fig=s16-pyt-special width=0.85}
(a) Đường chéo chia hình vuông cạnh $s$ thành hai tam giác có các góc $45^\circ$, $45^\circ$ và $90^\circ$. (b) Tam giác $ABC$ có góc $30^\circ$ tại $A$ và góc $60^\circ$ tại $B$, cùng với ảnh đối xứng $ACD$ của nó. Hai tam giác ghép lại thành tam giác đều $ABD$.
:::

::: proof
(a) Hai góc nhọn bằng nhau, nên hai cạnh góc vuông bằng nhau (@thm:iso-converse), và cả hai bằng $s$. Theo định lý Pythagore, cạnh huyền $c$ thỏa mãn $c^2 = s^2 + s^2 = 2s^2$, nên $c = s\sqrt2$.

(b) Cho góc vuông tại $C$, với $\angle A = 30^\circ$, $\angle B = 60^\circ$ và $AB = 2s$. Trên tia đối của tia $CB$, chọn điểm $D$ với $CD = CB$, như trong @fig:pyt-special (b). Hai tam giác $ACB$ và $ACD$ có cạnh chung $AC$, hai cạnh bằng nhau $CB = CD$ và các góc vuông tại $C$, nên chúng bằng nhau theo c.g.c. Vậy $AD = AB$, $\angle D = \angle B = 60^\circ$ và $\angle CAD = \angle CAB = 30^\circ$. Tam giác $ABD$ có các góc $60^\circ$ tại $A$, $B$ và $D$, nên nó là tam giác đều (@cor:iso-equilateral), và $BD = AB = 2s$. Vì $C$ là trung điểm của $BD$ nên $BC = s$. Cuối cùng $AC^2 = (2s)^2 - s^2 = 3s^2$, nên $AC = s\sqrt3$.
:::

Vậy các cạnh của tam giác thứ nhất tỉ lệ với $1 : 1 : \sqrt2$, và các cạnh của tam giác thứ hai tỉ lệ với $1 : \sqrt3 : 2$. Theo @thm:smr-aa, mọi tam giác có các góc này đều đồng dạng với hai tam giác trên, nên các tỉ số này đúng với tất cả chúng.

::: example ex:pyt-equilateral (Đường cao và diện tích của tam giác đều)
Tam giác đều cạnh $t$ có đường cao $\tfrac{\sqrt3}{2} t$. Đường cao chia nó thành hai tam giác có các góc $30^\circ$, $60^\circ$, $90^\circ$ và cạnh huyền $t$ (@prop:iso-apex-line), nên ta dùng @prop:pyt-special (b) với $2s = t$. Diện tích của nó là $\tfrac12 \cdot t \cdot \tfrac{\sqrt3}{2} t = \tfrac{\sqrt3}{4} t^2$. Với $t = 10$ cm, đường cao khoảng 8,66 cm và diện tích khoảng 43,3 cm².
:::

::: pitfall pit:pyt-half-angle (Nửa góc không phải là nửa cạnh)
Trong @prop:pyt-special (b), cạnh góc vuông đối diện với góc $30^\circ$ bằng nửa cạnh huyền. Từ đó không suy ra được cạnh góc vuông đối diện với góc $15^\circ$ bằng một phần tư cạnh huyền, hay cạnh góc vuông đối diện với góc $60^\circ$ dài gấp đôi cạnh đối diện với góc $30^\circ$. Nó dài gấp $\sqrt3 \approx 1.73$ lần. Độ dài không tỉ lệ với góc. Chương 4 đã nói cùng điều này sau @thm:iso-larger-side.
:::

## Bộ ba Pythagore

Tam giác có các cạnh 3, 4 và 5 có các cạnh là số tự nhiên. Tam giác có các cạnh 5, 12 và 13 cũng vậy. Ba số tự nhiên dương $x$, $y$, $z$ với $x^2 + y^2 = z^2$ được gọi là một bộ ba Pythagore. Theo @thm:pyt-converse, mỗi bộ ba cho một tam giác vuông, và sợi dây ở đầu chương dùng được với mọi bộ ba. Nếu $(x, y, z)$ là một bộ ba thì $(kx, ky, kz)$ cũng là một bộ ba với mỗi số tự nhiên $k \ge 1$, vì $(kx)^2 + (ky)^2 = k^2 (x^2 + y^2) = (kz)^2$. Vậy các bộ ba $(6, 8, 10)$ và $(9, 12, 15)$ không phải là bộ ba mới. Một bộ ba mà ba số của nó không có ước chung nào lớn hơn 1 được gọi là bộ ba nguyên thủy. Euclid đưa ra một quy tắc tạo các bộ ba, trong Quyển X của bộ *Cơ sở* [@heath1908].

::: proposition prop:pyt-euclid-formula (Công thức của Euclid)
Với các số tự nhiên $m > n \ge 1$, các số
$$ x = m^2 - n^2, \qquad y = 2mn, \qquad z = m^2 + n^2 $$
tạo thành một bộ ba Pythagore.
:::

::: proof
Các số này là số nguyên dương, vì $m > n$. Ta khai triển:
$$ x^2 + y^2 = m^4 - 2m^2n^2 + n^4 + 4m^2n^2 = m^4 + 2m^2n^2 + n^4 = (m^2 + n^2)^2 = z^2 . $$
:::

| $m$ | $n$ | $m^2 - n^2$ | $2mn$ | $m^2 + n^2$ |
| --- | --- | --- | --- | --- |
| 2 | 1 | 3 | 4 | 5 |
| 3 | 2 | 5 | 12 | 13 |
| 4 | 1 | 15 | 8 | 17 |
| 4 | 3 | 7 | 24 | 25 |
| 5 | 2 | 21 | 20 | 29 |
| 5 | 4 | 9 | 40 | 41 |
| 3 | 1 | 8 | 6 | 10 |

Dòng cuối là $2 \cdot (4, 3, 5)$, không nguyên thủy: khi $m$ và $n$ đều lẻ, cả ba số đều chẵn. Mệnh đề đảo của mệnh đề này cũng đúng. Mỗi bộ ba nguyên thủy với $y$ chẵn đều đến từ công thức của Euclid, với $m$ và $n$ không có ước chung và không cùng lẻ. @exr:pyt-all-triples phác thảo chứng minh, vốn thuộc về số học nhiều hơn là hình học.

::: example ex:pyt-triple-leg (Một bộ ba có một cạnh góc vuông cho trước)
Có tam giác vuông nào có các cạnh là số tự nhiên và một cạnh góc vuông bằng 20 không? Công thức của Euclid với $2mn = 20$, tức là $mn = 10$, cho $(m, n) = (5, 2)$ hay $(10, 1)$, và các bộ ba $(21, 20, 29)$ và $(99, 20, 101)$. Với $m^2 - n^2 = 20$, ta được $(m, n) = (6, 4)$ và bộ ba $(20, 48, 52)$, tức là $4 \cdot (5, 12, 13)$. Công thức không cho mọi bộ ba: $5 \cdot (3, 4, 5) = (15, 20, 25)$ cũng có cạnh góc vuông 20. Nó gấp 5 lần bộ ba $(3, 4, 5)$, bộ ba mà công thức có cho.
:::

::: check chk:pyt-special
1. Một hình vuông có đường chéo 10 cm. Tính cạnh của nó.
2. Trong một tam giác có các góc $30^\circ$, $60^\circ$ và $90^\circ$, cạnh ngắn nhất dài 7 cm. Tính hai cạnh còn lại.
3. Tìm bộ ba cho bởi công thức của Euclid với $m = 6$ và $n = 1$. Nó có nguyên thủy không?
:::
