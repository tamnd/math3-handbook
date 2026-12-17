---
title: Chia đôi
source: content/S12-geometry-and-transformations/03-ruler-and-compass/04-ruc-bisectors.md
source_hash: "cec66f80"
translator: agent
reviewed_by: ""
---

Chia đôi một vật là cắt nó thành hai phần bằng nhau. Trong @sec:ruc-tools, bạn có thể nhân đôi một độ dài bằng compa, nhưng bạn không thể chia đôi nó. Trong mục này, bạn chia đôi một đoạn thẳng và chia đôi một góc. Cả hai phép dựng đều dùng hai cung có cùng bán kính.

## Trung điểm và đường trung trực

::: definition def:ruc-midpoint (Trung điểm)
**Trung điểm** của một đoạn thẳng $AB$ là điểm $M$ của đoạn thẳng đó có $AM = MB$.
:::

::: definition def:ruc-perpendicular-bisector (Đường trung trực)
**Đường trung trực** của một đoạn thẳng $AB$ là đường thẳng đi qua trung điểm của $AB$ và [[perpendicular|vuông góc]] với $AB$.
:::

Bạn có thể tìm trung điểm bằng các vạch chia của thước: đo $AB$, chia đôi con số, và đánh dấu điểm. Với thước và compa, bạn tìm được nó một cách chính xác, và đồng thời có được đường trung trực. @fig:ruc-perp-bisector cho thấy phép dựng.

::: figure fig:ruc-perp-bisector {fig=s12-ruc-perp-bisector width=0.6}
Các cung cùng bán kính tâm A và tâm B cắt nhau tại P và Q. Đường thẳng PQ cắt AB tại trung điểm M của nó và tạo thành góc vuông. Điểm R của đường thẳng PQ cách đều A và B.
:::

::: example ex:ruc-perp-bisector (Dựng đường trung trực và trung điểm)
Bước 1. Mở compa lớn hơn một nửa $AB$. Một lựa chọn tốt là khoảng hai phần ba $AB$.

Bước 2. Đặt mũi nhọn tại $A$, và vẽ một cung phía trên $AB$ và một cung phía dưới nó.

Bước 3. Giữ nguyên độ mở. Đặt mũi nhọn tại $B$, và vẽ các cung cắt các cung ở Bước 2. Gọi các giao điểm là $P$ ở phía trên và $Q$ ở phía dưới.

Bước 4. Vẽ đường thẳng $PQ$. Nó là đường trung trực của $AB$. Nó cắt $AB$ tại trung điểm $M$.
:::

Độ mở phải lớn hơn một nửa $AB$. Nếu nhỏ hơn, hai đường tròn không chạm tới nhau, như trong @fig:ruc-no-triangle (a). Nếu đúng bằng một nửa, chúng tiếp xúc nhau tại trung điểm, và bạn không có đường thẳng nào.

Vì sao đường thẳng $PQ$ chia đôi $AB$ và vuông góc với nó? Cả hai cung có cùng bán kính, nên $PA = PB$ và $QA = QB$. Mỗi điểm $P$ và $Q$ đều cách đều $A$ và $B$. Mệnh đề tiếp theo nói rằng các điểm có tính chất này chính là các điểm của đường trung trực.

::: proposition prop:ruc-equidistant (Các điểm cách đều A và B)
Cho $AB$ là một đoạn thẳng. Một điểm $P$ nằm trên đường trung trực của $AB$ khi và chỉ khi $PA = PB$.
:::

Cụm từ “khi và chỉ khi” cho ta hai khẳng định. Nếu $P$ nằm trên đường trung trực, thì $PA = PB$. Và nếu $PA = PB$, thì $P$ nằm trên đường trung trực. Chương 5 chứng minh cả hai khẳng định bằng các tam giác bằng nhau (@thm:cng-equidistant). Trong chương này, ta dùng mệnh đề đó, và bạn có thể kiểm tra nó trong @fig:ruc-perp-bisector. Hãy đo $RA$ và $RB$ với điểm $R$, hoặc với một điểm bất kỳ khác của đường thẳng $PQ$.

Với @prop:ruc-equidistant, phép dựng đã được giải thích. Các điểm $P$ và $Q$ đều nằm trên đường trung trực. Hai điểm khác nhau xác định một đường thẳng, nên đường thẳng $PQ$ là đường trung trực.

Có một cách thứ hai để thấy đường trung trực. Vẽ $AB$ trên giấy mỏng, và gấp tờ giấy sao cho $A$ rơi vào $B$. Nếp gấp là một đường thẳng, và nó là đường trung trực của $AB$. Chương 4 nghiên cứu những nếp gấp như vậy dưới dạng phép lật qua một đường thẳng.

## Tia phân giác của một góc

::: definition def:ruc-angle-bisector (Tia phân giác)
**Tia phân giác** của một góc là tia xuất phát từ đỉnh của góc và chia góc đó thành hai góc bằng nhau.
:::

@fig:ruc-angle-bisector cho thấy cách dựng nó.

::: figure fig:ruc-angle-bisector {fig=s12-ruc-angle-bisector width=0.55}
Một cung tâm là đỉnh O cắt hai cạnh tại A và B. Các cung cùng bán kính tâm A và tâm B cắt nhau tại C. Tia OC chia góc thành hai góc bằng nhau.
:::

::: example ex:ruc-angle-bisector (Dựng tia phân giác của một góc)
Bước 1. Vẽ một cung tâm $O$ cắt cả hai cạnh. Gọi các giao điểm là $A$ và $B$.

Bước 2. Chọn một độ mở, đặt mũi nhọn tại $A$, và vẽ một cung ở bên trong góc.

Bước 3. Giữ nguyên độ mở. Đặt mũi nhọn tại $B$, và vẽ cắt cung ở Bước 2. Gọi giao điểm là $C$.

Bước 4. Vẽ tia từ $O$ qua $C$. Đó là tia phân giác.
:::

Vì sao cách này đúng? Hãy xét các tam giác $OAC$ và $OBC$. Chúng có $OA = OB$, từ cung ở Bước 1. Chúng có $AC = BC$, từ các cung ở Bước 2 và 3. Và chúng có chung cạnh $OC$. Vì vậy hai tam giác có cùng ba cạnh. Chương 5 chứng minh rằng những tam giác như vậy có các góc bằng nhau. Vì vậy góc $AOC$ bằng góc $COB$, và tia $OC$ chia đôi góc.

Tia phân giác cũng có một tính chất về khoảng cách. Bạn có thể thấy nó bằng @prop:ruc-equidistant. Các điểm $O$ và $C$ đều cách đều $A$ và $B$. Vì vậy đường thẳng $OC$ là đường trung trực của đoạn thẳng $AB$. Tia phân giác và đường trung trực của $AB$ nằm trên cùng một đường thẳng.

::: pitfall pit:ruc-bisect-arms (Hai cạnh phải có cùng độ dài)
Một học sinh vẽ một góc có một cạnh dài 3 cm và một cạnh dài 5 cm. Bạn ấy nối hai đầu mút với nhau rồi nối đỉnh với trung điểm của đoạn thẳng đó. Tia này không chia đôi góc. Cách đó chỉ đúng khi hai cạnh được vẽ có cùng độ dài. Đó là lý do Bước 1 cắt cả hai cạnh bằng một cung, ở cùng khoảng cách tính từ $O$.
:::

Với tia phân giác, bạn có thể chia đôi mọi góc mà bạn dựng được. Sau đó bạn có thể chia đôi lần nữa, nên từ $60^\circ$ bạn được $30^\circ$ và rồi $15^\circ$. @sec:ruc-perpendiculars dùng điều này.

::: check chk:ruc-bisectors
1. Một đoạn thẳng $AB$ dài 8 cm. Bán kính 3 cm có dùng được cho Bước 1 của @ex:ruc-perp-bisector không? Bán kính 5 cm thì sao?
2. Điểm $P$ có $PA = 7$ cm và $PB = 7$ cm. $P$ nằm ở đâu?
3. Một góc bằng $84^\circ$. Bạn được những góc nào khi chia đôi nó một lần, rồi chia đôi một nửa?
:::
