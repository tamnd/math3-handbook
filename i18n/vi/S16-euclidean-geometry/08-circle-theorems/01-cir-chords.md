---
title: "Dây cung và tâm"
source: content/S16-euclidean-geometry/08-circle-theorems/01-cir-chords.md
source_hash: "9c99af20"
translator: agent
reviewed_by: ""
---

Chương 1 đã cho định nghĩa chính xác của đường tròn: đường tròn tâm $O$ bán kính $r > 0$ là tập hợp mọi điểm $P$ với $OP = r$. Trong chương này, “đường tròn” có nghĩa là một đường tròn tâm $O$ bán kính $r$, trừ khi ta nói khác. Một đoạn thẳng $OP$ với $P$ nằm trên đường tròn cũng được gọi là một bán kính, nên từ này chỉ cả đoạn thẳng lẫn độ dài $r$ của nó. Một điểm $X$ nằm *bên trong* đường tròn nếu $OX < r$, và nằm *bên ngoài* đường tròn nếu $OX > r$.

::: definition def:cir-chord (Dây cung và góc ở tâm)
Một **dây cung** của đường tròn là một đoạn thẳng có hai đầu mút nằm trên đường tròn. Một dây cung đi qua tâm là một đường kính. Nếu dây cung $AB$ không phải là đường kính thì góc $\angle AOB$ có đỉnh ở tâm là **góc ở tâm** của nó.
:::

Trong @fig:cir-chord (a), $AB$ là một dây cung và $\angle AOB$ là góc ở tâm của nó. Một đường kính $AB$ không có góc ở tâm theo nghĩa của ta, vì $A$, $O$ và $B$ thẳng hàng.

::: figure fig:cir-chord {fig=s16-cir-chord width=0.85}
(a) Dây cung $AB$, góc ở tâm $\angle AOB$ của nó, và trung điểm $M$ của nó. Đường thẳng $OM$ vuông góc với $AB$. (b) Điểm $X$ nằm giữa $A$ và $B$ thì nằm bên trong đường tròn. Điểm $Y$ nằm ngoài đoạn, phía bên kia $B$, thì nằm bên ngoài đường tròn.
:::

## Các điểm của một dây cung

Hình vẽ cho thấy một dây cung nằm bên trong đường tròn của nó. Bổ đề đầu tiên chứng minh điều đó, và nó cũng cho ta biết các điểm khác của đường thẳng $AB$ nằm ở đâu. Nhiều sự kiện về vị trí trong chương này quy về bổ đề này.

::: lemma lem:cir-inside (Các điểm của một dây cung)
Cho $A$ và $B$ là hai điểm của một đường tròn, và $X$ là một điểm của đường thẳng $AB$ khác $A$ và $B$. Nếu $X$ nằm giữa $A$ và $B$ thì $X$ nằm bên trong đường tròn. Nếu $X$ không nằm giữa $A$ và $B$ thì $X$ nằm bên ngoài đường tròn.
:::

::: proof
Trước hết giả sử $AB$ là một đường kính. Khi đó $O$ là trung điểm của $AB$. Đặt một thước thẳng dọc theo đường thẳng $AB$ với $O$ ở số 0 (@def:prf-axiom-ruler), sao cho $A$ và $B$ ở các số $-r$ và $r$. Một điểm $X$ ở số $x$ nằm giữa $A$ và $B$ khi và chỉ khi $-r < x < r$ (@prop:prf-between-numbers), tức là khi $OX = |x| < r$.

Bây giờ giả sử $AB$ không phải là đường kính, như trong @fig:cir-chord (b). Tam giác $OAB$ có $OA = OB = r$. Hai góc ở đáy $\angle OAB$ và $\angle OBA$ của nó bằng nhau theo @thm:cgr-base-angles, và chúng là góc nhọn theo @cor:pll-one-obtuse.

Cho $X$ nằm giữa $A$ và $B$. Hai góc $\angle OXA$ và $\angle OXB$ kề bù, nên một trong hai góc ít nhất bằng $90^\circ$. Đặt tên các điểm sao cho đó là $\angle OXB$. Khi đó trong tam giác $OXB$, góc tại $X$ lớn hơn góc nhọn tại $B$, nên theo @thm:iso-larger-side (b), cạnh $OB$ đối diện với $X$ dài hơn cạnh $OX$ đối diện với $B$. Vậy $OX < r$.

Cho $X$ nằm trên đường thẳng $AB$ nhưng không nằm giữa $A$ và $B$. Trong ba điểm của một đường thẳng, có một điểm nằm giữa hai điểm kia (@prop:prf-between-numbers), nên $A$ nằm giữa $X$ và $B$, hoặc $B$ nằm giữa $A$ và $X$. Đặt tên các điểm sao cho $B$ nằm giữa $A$ và $X$. Hai góc $\angle OBA$ và $\angle OBX$ kề bù, nên $\angle OBX = 180^\circ - \angle OBA$, và góc này lớn hơn $90^\circ$. Trong tam giác $OBX$, cạnh $OX$ đối diện với góc tù, nên nó là cạnh dài nhất, theo @cor:iso-longest-side. Vậy $OX > OB = r$.
:::

::: corollary cor:cir-line-twice (Một đường thẳng cắt đường tròn tối đa hai lần)
Một đường thẳng và một đường tròn có nhiều nhất hai điểm chung.
:::

::: proof
Giả sử ba điểm của một đường thẳng nằm trên đường tròn. Một trong ba điểm nằm giữa hai điểm kia. Theo @lem:cir-inside, nó nằm bên trong đường tròn, nên nó không nằm trên đường tròn. Đây là một mâu thuẫn.
:::

## Đường vuông góc kẻ từ tâm

Trong @fig:cir-chord (a), đường thẳng nối tâm với trung điểm của dây cung trông như vuông góc với dây. Đúng là như vậy.

::: theorem thm:cir-chord-perp (Đường vuông góc kẻ từ tâm chia đôi dây cung)
Cho $AB$ là một dây cung của đường tròn tâm $O$, và $M$ là trung điểm của $AB$.

(a) Đường trung trực của $AB$ đi qua $O$.

(b) Nếu $AB$ không phải là đường kính thì đường thẳng $OM$ vuông góc với $AB$, và $M$ là chân đường vuông góc kẻ từ $O$ đến đường thẳng $AB$.
:::

::: proof
(a) Ta có $OA = OB = r$. Vậy $O$ cách đều $A$ và $B$, và theo @thm:iso-perp-bisector nó nằm trên đường trung trực của $AB$.

(b) Trước hết, $O$ không nằm trên đường thẳng $AB$. Nếu nó nằm trên đó thì $O$ là một điểm của đường thẳng với $OA = OB$, và điểm duy nhất như vậy là trung điểm $M$. (Một điểm của đường thẳng nằm ngoài đoạn, phía bên kia $A$ hay phía bên kia $B$, thì gần một đầu hơn đầu kia.) Khi đó $AB$ là một đường kính. Vậy $O \ne M$. Đường trung trực của $AB$ đi qua $M$ và, theo (a), đi qua $O$, nên nó là đường thẳng $OM$. Vậy $OM \perp AB$. Theo @thm:pll-perpendicular-exists, chỉ có một đường thẳng qua $O$ vuông góc với đường thẳng $AB$, nên chân của nó là $M$.
:::

Nói bằng lời: đường vuông góc kẻ từ tâm đến một dây cung cắt dây tại trung điểm của nó, và đường thẳng nối tâm với trung điểm của một dây cung thì vuông góc với dây đó.

::: example ex:cir-chord-length (Độ dài của một dây cung)
Một đường tròn có bán kính 10 cm, và một dây cung $AB$ cách tâm 6 cm. Gọi $M$ là chân đường vuông góc kẻ từ $O$ đến $AB$. Theo @thm:cir-chord-perp, $M$ là trung điểm của $AB$. Tam giác $OMB$ vuông tại $M$, nên theo định lý Pythagore (Chương 7), $MB^2 = 10^2 - 6^2 = 64$. Vậy $MB = 8$ cm và $AB = 16$ cm.
:::

## Đường tròn đi qua ba điểm

Người ta tìm thấy dưới đất một mảnh của một chiếc đĩa tròn bị vỡ. Để vẽ lại cả chiếc đĩa, ta cần tâm của nó. Đánh dấu ba điểm $A$, $B$ và $C$ trên mép của mảnh vỡ. Theo @thm:cir-chord-perp (a), tâm nằm trên đường trung trực của $AB$ và trên đường trung trực của $BC$. Tâm là giao điểm của hai đường thẳng này (@fig:cir-three-points). Mệnh đề tiếp theo cho thấy cách này luôn dùng được.

::: proposition prop:cir-three-points (Một đường tròn đi qua ba điểm)
Cho $A$, $B$ và $C$ là ba điểm không thẳng hàng. Có đúng một đường tròn đi qua $A$, $B$ và $C$. Tâm của nó là giao điểm của các đường trung trực của $AB$ và $BC$.
:::

::: figure fig:cir-three-points {fig=s16-cir-three-points width=0.5}
Đường trung trực $m$ của $AB$ và đường trung trực $n$ của $BC$ cắt nhau tại $O$. Đường tròn tâm $O$ đi qua $B$ cũng đi qua $A$ và $C$.
:::

::: proof
Gọi $m$ và $n$ là các đường trung trực của $AB$ và $BC$.

Hai đường thẳng $m$ và $n$ cắt nhau. Giả sử chúng không cắt nhau, tức là $m \parallel n$. Đường thẳng $AB$ vuông góc với $m$, nên theo @cor:pll-perp-to-parallel nó cũng vuông góc với $n$. Đường thẳng $BC$ cũng vuông góc với $n$. Vậy hai đường thẳng $AB$ và $BC$ cùng vuông góc với $n$ và cùng đi qua $B$. Điểm $B$ không nằm trên $n$, vì $B$ không cách đều $B$ và $C$. Vậy theo @thm:pll-perpendicular-exists hai đường thẳng này trùng nhau, và $A$, $B$, $C$ thẳng hàng. Đây là một mâu thuẫn.

Gọi $O$ là giao điểm của $m$ và $n$. Theo @thm:iso-perp-bisector, $OA = OB$ và $OB = OC$. Vậy đường tròn tâm $O$ bán kính $OB$ đi qua cả ba điểm.

Chỉ có một đường tròn như vậy. Tâm của mọi đường tròn đi qua $A$, $B$ và $C$ cách đều $A$ và $B$, và cách đều $B$ và $C$, nên nó nằm trên $m$ và trên $n$. Hai đường thẳng phân biệt cắt nhau tại nhiều nhất một điểm (@thm:prf-lines-meet-once), nên tâm là $O$, và bán kính là $OB$.
:::

Vậy hai đường tròn phân biệt có nhiều nhất hai điểm chung: nếu chúng có ba điểm chung thì chúng là cùng một đường tròn. Chương 9 đặt tên cho đường tròn này, và chỉ ra rằng đường trung trực thứ ba cũng đi qua $O$.

## Các dây cung bằng nhau

Các dây cung có cùng độ dài thì cách đều tâm, và mệnh đề đảo cũng đúng.

::: proposition prop:cir-equal-chords (Các dây cung bằng nhau)
Cho $AB$ và $CD$ là hai dây cung của cùng một đường tròn, không dây nào là đường kính. Ba khẳng định sau là tương đương: (i) $AB = CD$; (ii) $\angle AOB = \angle COD$; (iii) hai dây cách đều tâm.
:::

::: proof
(i) và (ii). Hai tam giác $OAB$ và $OCD$ có $OA = OC$ và $OB = OD$, vì cả bốn đoạn đều là bán kính. Nếu $AB = CD$ thì theo c.c.c (@thm:cgr-sss) hai tam giác bằng nhau, và $\angle AOB = \angle COD$. Nếu $\angle AOB = \angle COD$ thì theo c.g.c chúng bằng nhau, và $AB = CD$.

(i) và (iii). Gọi $M$ và $N$ là trung điểm của $AB$ và $CD$. Theo @thm:cir-chord-perp, $OM$ và $ON$ là khoảng cách từ $O$ đến hai dây, và hai tam giác $OMB$ và $OND$ vuông tại $M$ và $N$. Hai cạnh huyền $OB$ và $OD$ của chúng bằng nhau. Nếu $AB = CD$ thì $MB = ND$, và theo trường hợp cạnh huyền-cạnh góc vuông (@thm:iso-rhs) hai tam giác bằng nhau, nên $OM = ON$. Nếu $OM = ON$ thì trường hợp cạnh huyền-cạnh góc vuông lại cho hai tam giác bằng nhau, nên $MB = ND$ và $AB = 2MB = 2ND = CD$.
:::

::: check chk:cir-chords
1. Một đường tròn có bán kính 13, và một dây cung có độ dài 24. Dây cung cách tâm bao xa?
2. Một học sinh nói rằng một đường thẳng có thể cắt một đường tròn tại ba điểm nếu đường tròn đủ lớn. Kết quả nào cho thấy điều này sai?
3. Hai dây cung của một đường tròn cùng cách tâm 4 cm, và một trong hai dây dài 9 cm. Dây kia dài bao nhiêu?
:::
