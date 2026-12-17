---
title: Đường vuông góc, các góc đặc biệt và đường song song
source: content/S12-geometry-and-transformations/03-ruler-and-compass/05-ruc-perpendiculars.md
source_hash: "99f0fa0c"
translator: agent
reviewed_by: ""
---

Ở S7, bạn đã vẽ đường vuông góc và đường song song bằng ê ke, và vẽ góc bằng thước đo góc. Bây giờ bạn vẽ chúng bằng thước và compa, với đường trung trực và tam giác đều.

## Đường vuông góc tại một điểm của đường thẳng

Bạn có một đường thẳng và một điểm $P$ nằm trên nó. Bạn muốn có đường thẳng qua $P$ vuông góc với đường thẳng thứ nhất. @fig:ruc-perpendiculars (a) cho thấy phép dựng.

::: figure fig:ruc-perpendiculars {fig=s12-ruc-perpendiculars width=0.95}
(a) Một đường tròn tâm là điểm P của đường thẳng cắt đường thẳng đó tại A và B. Các cung tâm A và tâm B cắt nhau tại C, và đường thẳng PC vuông góc với đường thẳng đã cho. (b) Một cung tâm là điểm P nằm ngoài đường thẳng cắt đường thẳng đó tại A và B. Các cung tâm A và tâm B cắt nhau tại D ở phía bên kia, và đường thẳng PD gặp đường thẳng đã cho theo một góc vuông tại F.
:::

::: example ex:ruc-perp-at-point (Đường vuông góc tại một điểm của đường thẳng)
Bước 1. Vẽ một đường tròn tâm $P$ cắt đường thẳng hai lần. Gọi các giao điểm là $A$ và $B$.

Bước 2. Mở compa rộng hơn $PA$. Vẽ các cung bán kính này tâm $A$ và tâm $B$ cắt nhau tại một điểm $C$ phía trên đường thẳng.

Bước 3. Vẽ đường thẳng $PC$.
:::

Vì sao cách này đúng: $PA = PB$, vì cả hai đều là bán kính của đường tròn ở Bước 1. Vì vậy $P$ là trung điểm của $AB$. Ngoài ra $CA = CB$, vì các cung ở Bước 2 có cùng một bán kính. Theo @prop:ruc-equidistant, cả $P$ và $C$ đều nằm trên đường trung trực của $AB$. Vì vậy đường thẳng $PC$ là đường trung trực đó, và nó vuông góc với đường thẳng $AB$ tại $P$.

## Đường vuông góc từ một điểm nằm ngoài đường thẳng

Bây giờ điểm $P$ không nằm trên đường thẳng. Bạn muốn có đường thẳng qua $P$ vuông góc với đường thẳng thứ nhất. Chân $F$ của nó là điểm của đường thẳng gần $P$ nhất, và độ dài $PF$ là khoảng cách từ $P$ đến đường thẳng.

::: example ex:ruc-perp-from-point (Đường vuông góc từ một điểm nằm ngoài đường thẳng)
Bước 1. Vẽ một cung tâm $P$ cắt đường thẳng hai lần. Gọi các giao điểm là $A$ và $B$.

Bước 2. Vẽ các cung cùng bán kính tâm $A$ và tâm $B$ cắt nhau tại một điểm $D$ ở phía bên kia của đường thẳng.

Bước 3. Vẽ đường thẳng $PD$. Nó gặp đường thẳng thứ nhất theo một góc vuông, tại chân $F$.
:::

Lý do giống như trước. $PA = PB$, vì là bán kính của cung ở Bước 1, và $DA = DB$, theo Bước 2. Vì vậy $P$ và $D$ đều nằm trên đường trung trực của $AB$, và đường thẳng $PD$ là đường trung trực đó. @fig:ruc-perpendiculars (b) cho thấy kết quả.

Chương 1 cho thấy tại một điểm của một đường thẳng chỉ có một đường vuông góc với đường thẳng đó. Chương 2 cho thấy từ một điểm chỉ có một đường vuông góc với một đường thẳng. Vì vậy mỗi phép dựng cho đường vuông góc duy nhất.

## Các góc đặc biệt

Với các phép dựng của chương này, bạn có thể tạo một số góc một cách chính xác, không cần thước đo góc. @fig:ruc-special-angles cho thấy ba trong số đó.

::: figure fig:ruc-special-angles {fig=s12-ruc-special-angles width=0.95}
(a) Góc của tam giác đều ABC cho 60 độ. (b) Tia phân giác AD của góc này cho 30 độ. (c) Tia phân giác AD của một góc vuông cho 45 độ.
:::

- $90^\circ$: dựng một đường vuông góc tại một điểm của một đường thẳng, như trong @ex:ruc-perp-at-point.
- $60^\circ$: dựng tam giác đều trên một đoạn thẳng $AB$, như trong @prop:ruc-equilateral. Theo Chương 2, mỗi góc của nó bằng $60^\circ$. Trong thực hành, bạn chỉ vẽ một cung tâm $A$ qua $B$ và một cung ngắn tâm $B$ cùng bán kính, rồi nối $A$ với giao điểm $C$.
- $30^\circ$: chia đôi một góc $60^\circ$.
- $45^\circ$: chia đôi một góc $90^\circ$.

Từ các góc này, bạn có thêm các góc khác bằng cách cộng, trừ và chia đôi. Hai góc $60^\circ$ đặt cạnh nhau tạo thành $120^\circ$. Một góc $60^\circ$ đặt cạnh góc $90^\circ$ tạo thành $150^\circ$. Chia đôi $30^\circ$ được $15^\circ$, và $60^\circ + 15^\circ = 75^\circ$.

::: example ex:ruc-75-triangle (Một tam giác có các góc 75 độ, 60 độ và 45 độ)
Dựng một tam giác có cạnh $AB$ dài 6 cm, một góc $60^\circ$ tại $A$ và một góc $45^\circ$ tại $B$, không dùng thước đo góc.

Bước 1. Vẽ $AB = 6$ cm trên một đường thẳng.

Bước 2. Tại $A$, dựng góc $60^\circ$ bằng các cung của tam giác đều trên $AB$.

Bước 3. Tại $B$, dựng đường vuông góc với $AB$, ở cùng phía với góc tại $A$. Sau đó chia đôi góc vuông giữa đường vuông góc và $BA$. Ta được góc $45^\circ$ tại $B$.

Bước 4. Hai cạnh mới cắt nhau tại $C$. Góc tại $C$ bằng $180^\circ - 60^\circ - 45^\circ = 75^\circ$.
:::

Không phải góc nào cũng tạo được theo cách này. Một góc $20^\circ$, bằng một phần ba của $60^\circ$, không thể dựng được bằng thước và compa. Chứng minh cần đến đại số vượt xa cuốn sách này, và phần ghi chú của chương này kể câu chuyện về nó.

## Đường song song qua một điểm

Bạn có một đường thẳng $l$ và một điểm $P$ không nằm trên nó. Bạn muốn có đường thẳng qua $P$ [[parallel|song song]] với $l$. @fig:ruc-parallel cho thấy một phép dựng bằng một góc được sao chép.

::: figure fig:ruc-parallel {fig=s12-ruc-parallel width=0.6}
Một đường thẳng qua P cắt l tại Q. Góc giữa l và QP tại Q được sao chép tại P, ở phía bên kia của P. Đường thẳng mới m tạo với đường thẳng QP các góc đồng vị bằng nhau, nên m song song với l.
:::

::: example ex:ruc-parallel (Đường song song qua một điểm)
Bước 1. Vẽ một đường thẳng bất kỳ qua $P$ cắt $l$. Gọi giao điểm là $Q$.

Bước 2. Tại $P$, sao chép góc giữa $l$ và $QP$ nằm tại $Q$, như trong @ex:ruc-copy-angle. Đặt bản sao ở phía bên kia của $P$ trên đường thẳng $QP$, ở cùng phía của $QP$ với góc tại $Q$.

Bước 3. Cạnh mới qua $P$ là một phần của một đường thẳng $m$. Nó song song với $l$.
:::

Vì sao cách này đúng: đường thẳng $QP$ cắt các đường thẳng $l$ và $m$. Góc tại $Q$ và bản sao của nó tại $P$ ở cùng một vị trí tại hai giao điểm. Chương 1 gọi chúng là các góc đồng vị. Chương đó cũng chứng minh rằng khi các góc đồng vị bằng nhau, hai đường thẳng song song. Chương 1 cũng cho thấy qua $P$ chỉ có một đường thẳng song song với $l$, nên $m$ là đường thẳng song song đó.

::: check chk:ruc-perpendiculars
1. Trong @ex:ruc-perp-at-point, vì sao $P$ là trung điểm của $AB$?
2. Làm thế nào để dựng một góc $120^\circ$? Và một góc $135^\circ$?
3. Trong @ex:ruc-parallel, góc tại $Q$ và bản sao của nó tại $P$ là loại góc gì?
:::
