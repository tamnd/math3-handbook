---
title: "Điểm Gergonne và các ứng dụng đầu tiên"
source: content/G24-olympiad-geometry/04-ceva-menelaus/04-cev-uses.md
source_hash: "c838ead2"
translator: agent
reviewed_by: ""
---

S16 chứng minh rằng các đường trung tuyến, các đường phân giác và các đường cao đồng quy, mỗi trường hợp bằng một ý tưởng riêng. Định lý Ceva cho một chứng minh chung cho cả ba, và cho cả các đường thẳng trong @fig:cev-opening (d). Trong mỗi trường hợp, ta tính ba tỉ số, kiểm tra rằng tích bằng $1$, và loại trừ khả năng ba đường thẳng song song.

## Bốn bộ ba đường cevian

::: proposition prop:cev-centres (Bốn bộ ba đường đồng quy) {lean="none: G24 không viết Lean; mỗi phần là một tích của ba tỉ số"}
Trong một tam giác $ABC$:

(a) ba đường trung tuyến cùng đi qua một điểm;

(b) các đường phân giác của ba góc cùng đi qua một điểm;

(c) nếu không có góc nào vuông thì ba đường cao cùng đi qua một điểm, và khi có một góc tù thì hai trong ba chân đường cao nằm ngoài các cạnh;

(d) nếu đường tròn nội tiếp tiếp xúc với $BC$, $CA$, $AB$ tại $X$, $Y$, $Z$ thì các đường thẳng $AX$, $BY$, $CZ$ cùng đi qua một điểm.
:::

::: proof
Trong (a), (b) và (d), các chân nằm bên trong các cạnh. Khi đó, nếu tích bằng $1$ thì có một điểm chung nằm bên trong tam giác, theo nhận xét sau @ex:cev-positions.

(a) Mỗi tỉ số bằng $1$.

(b) Mọi điểm khác $A$ của tia phân giác của góc $A$ đều nằm bên trong góc $BAC$. Theo @lem:ctr-crossbar, tia này cắt cạnh $BC$ tại một điểm $D$ nằm giữa $B$ và $C$. Theo @thm:smr-angle-bisector, $\overline{BD}/\overline{DC} = \lvert AB \rvert / \lvert AC \rvert = c/b$, trong đó $a$, $b$, $c$ là độ dài các cạnh đối diện với $A$, $B$, $C$. Theo cùng cách đó, hai tỉ số còn lại là $a/c$ và $b/a$, và tích bằng $1$.

(c) Gọi $D$ là chân đường cao kẻ từ $A$, và đặt $u = (C - B)/a$. Ánh xạ $X \mapsto (X - B) \cdot u$ là một cái thước trên đường thẳng $BC$. Vectơ $A - D$ vuông góc với $u$, nên ánh xạ này nhận cùng một giá trị tại $D$ và $A$. Theo @thm:dot-cosine,
$$ \overline{BD} = (A - B) \cdot u = c \cos B , \qquad \overline{DC} = (C - A) \cdot u = b \cos C . $$
Không có góc nào vuông, nên cả hai độ dài đại số đều khác $0$, và $\overline{BD}/\overline{DC} = c \cos B / (b \cos C)$. Hoán vị vòng quanh các chữ cái, ta được hai tỉ số còn lại là $a \cos C / (c \cos A)$ và $b \cos A / (a \cos B)$. Tích bằng $1$. Hai đường cao không song song, vì chúng vuông góc với hai đường thẳng chứa cạnh, mà hai đường thẳng này cắt nhau. Vậy theo @thm:cev-ceva, các đường cao cùng đi qua một điểm. Nếu góc $A$ tù thì $\cos A < 0$, và các tỉ số tại $E$ và $F$ đều âm. Vậy $E$ và $F$ nằm ngoài các cạnh, còn $D$ nằm bên trong cạnh.

(d) Theo @thm:ctr-incentre, các tiếp điểm nằm trên các cạnh. Chúng không phải là đỉnh: nếu $X = B$ thì $IB \perp BC$, nhưng góc $IBC$ bằng một nửa góc $B$, nên nó nhỏ hơn $90^\circ$. Các trường hợp khác cũng tương tự. Hai tiếp tuyến kẻ từ $A$ tiếp xúc với đường tròn nội tiếp tại $Y$ và $Z$, nên $\lvert AY \rvert = \lvert AZ \rvert$ theo @thm:cir-equal-tangents. Theo cùng cách đó, $\lvert BZ \rvert = \lvert BX \rvert$ và $\lvert CX \rvert = \lvert CY \rvert$. Vậy
$$ \frac{\lvert BX \rvert}{\lvert XC \rvert} \cdot \frac{\lvert CY \rvert}{\lvert YA \rvert} \cdot \frac{\lvert AZ \rvert}{\lvert ZB \rvert} = \frac{\lvert BX \rvert \, \lvert CY \rvert \, \lvert AZ \rvert}{\lvert CX \rvert \, \lvert AY \rvert \, \lvert BZ \rvert} = 1 . $$
Ba tỉ số đại số đều dương, nên đây chính là tích trong @eq:cev-ceva.
:::

Nếu góc $C$ vuông thì chứng minh của (c) không còn dùng được nguyên như vậy: chân đường cao kẻ từ $A$ và chân đường cao kẻ từ $B$ đều là $C$ (@lem:dan-foot (b)), nên không áp dụng được định lý Ceva. Khi đó các đường cao kẻ từ $A$ và $B$ là các đường thẳng $AC$ và $BC$, và cả ba đường cao đều đi qua $C$.

::: definition def:cev-gergonne (Điểm Gergonne) {lean="none: G24 không viết Lean; điểm này được định nghĩa bằng phần (d) của mệnh đề"}
Điểm chung của các đường thẳng $AX$, $BY$, $CZ$ trong @prop:cev-centres (d) được gọi là **điểm Gergonne** của tam giác $ABC$.
:::

::: check chk:cev-uses
1. Trong tam giác có $a = 6$, $b = 5$, $c = 4$, tìm $\overline{BD}/\overline{DC}$ với $AD$ là đường phân giác.
2. Cho một tam giác có góc $A$ tù. Có bao nhiêu chân đường cao nằm bên trong các cạnh? Điều này có phù hợp với @ex:cev-positions không?
3. Vì sao chứng minh của (c) không dùng được trong một tam giác có góc vuông?
:::
