---
title: Dùng hai tam giác bằng nhau
source: content/S16-euclidean-geometry/02-congruent-triangles/06-cgr-using.md
source_hash: "4e322443"
translator: agent
reviewed_by: ""
---

Bây giờ ta có ba trường hợp: c.g.c, g.c.g và c.c.c. Phần lớn các chứng minh trong các chương sau dùng chúng theo cùng một cách. Để chứng minh hai đoạn thẳng hay hai góc bằng nhau, hãy tìm hai tam giác chứa chúng, chỉ ra rằng hai tam giác bằng nhau, rồi đọc ra các yếu tố cần tìm.

::: remark rem:cgr-method (Một phương pháp chứng minh bằng hai tam giác bằng nhau)
1. Tìm hai tam giác chứa hai yếu tố mà bạn muốn chứng minh bằng nhau. Đánh dấu chúng trên hình.
2. Viết phép tương ứng giữa các đỉnh. Hai yếu tố bạn cần phải là hai yếu tố tương ứng.
3. Tìm ba cặp yếu tố bằng nhau tạo thành c.g.c, g.c.g hoặc c.c.c. Nêu lý do cho mỗi cặp: giả thiết, cạnh chung, hai góc đối đỉnh, một sự kiện đã chứng minh trước đó.
4. Phát biểu hai tam giác bằng nhau, với các đỉnh theo đúng thứ tự tương ứng, và nêu trường hợp.
5. Đọc ra các yếu tố bạn cần.
:::

Một cạnh chung của hai tam giác thì bằng chính nó. Sự kiện đơn giản này cho một trong ba cặp trong nhiều chứng minh, như trong @cor:cgr-isosceles-half. Hai ví dụ tiếp theo dùng các hình của @fig:cgr-examples.

::: figure fig:cgr-examples {fig=s16-cgr-examples width=0.83}
(a) Một hình cánh diều $ABCD$ có $AB = AD$ và $CB = CD$, và đường chéo $AC$ của nó. (b) Một tam giác $ABC$ có $AB = AC$, các điểm $D$ trên $AB$ và $E$ trên $AC$ với $AD = AE$, và các đoạn thẳng $BE$ và $CD$.
:::

::: example ex:cgr-kite
Trong @fig:cgr-examples (a), $AB = AD$ và $CB = CD$. Chứng minh rằng $\angle ABC = \angle ADC$, và đường chéo $AC$ là tia phân giác của góc $\angle BAD$.

Hai góc $\angle ABC$ và $\angle ADC$ nằm trong hai tam giác $ABC$ và $ADC$. Phép tương ứng là $A \to A$, $B \to D$, $C \to C$, để $B$ và $D$ tương ứng với nhau.

| Khẳng định | Lý do |
| --- | --- |
| 1. $AB = AD$ | giả thiết |
| 2. $BC = DC$ | giả thiết |
| 3. $CA = CA$ | cùng một đoạn thẳng |
| 4. $\triangle ABC \cong \triangle ADC$ | c.c.c, @thm:cgr-sss, với 1, 2 và 3 |
| 5. $\angle ABC = \angle ADC$ | các yếu tố tương ứng của 4 |
| 6. $\angle BAC = \angle DAC$ | các yếu tố tương ứng của 4 |

Hàng 6 nói rằng $AC$ là tia phân giác của $\angle BAD$. Tương tự, $\angle BCA = \angle DCA$, nên $AC$ cũng là tia phân giác của $\angle BCD$.
:::

Một chứng minh cũng có thể viết thành câu văn. Nó phải nêu cùng các lý do, nhưng có thể gộp các bước và bỏ số thứ tự. Ví dụ tiếp theo dùng cách viết này. Hai tam giác trong đó chồng lên nhau, nên khó nhìn thấy hơn.

::: example ex:cgr-overlap
Trong @fig:cgr-examples (b), $AB = AC$ và $AD = AE$. Chứng minh rằng $BE = CD$.

Đoạn thẳng $BE$ là một cạnh của tam giác $ABE$, và $CD$ là một cạnh của tam giác $ACD$. Hai tam giác này chồng lên nhau, và chúng có chung góc tại $A$. Phép tương ứng là $A \to A$, $B \to C$, $E \to D$, để $BE$ tương ứng với $CD$.

Chứng minh. Trong hai tam giác $ABE$ và $ACD$, ta có $AB = AC$ và $AE = AD$, theo giả thiết. Góc $\angle BAE$ chính là góc $\angle CAD$, vì $E$ nằm trên tia $AC$ và $D$ nằm trên tia $AB$. Góc này xen giữa hai cặp cạnh. Vậy theo c.g.c, $\triangle ABE \cong \triangle ACD$, và hai cạnh tương ứng $BE$ và $CD$ bằng nhau.
:::

## Hai trường hợp không đúng

Ta còn nghĩ đến hai bộ ba yếu tố khác: hai cạnh và một góc không xen giữa (c.c.g), và ba góc (g.g.g). Cả hai đều không phải là trường hợp bằng nhau.

::: pitfall pit:cgr-ssa (c.c.g không phải là một trường hợp bằng nhau)
Hai cạnh và một góc không nằm giữa chúng không xác định một tam giác. Trong @fig:cgr-ssa, hai tam giác $ABC$ và $ABC'$ có chung cạnh $AB$, chung góc tại $A$, và $BC = BC'$. Nhưng chúng không bằng nhau: cạnh $AC$ dài hơn $AC'$. Đường tròn tâm $B$ bán kính $BC$ cắt tia gốc $A$ tại hai điểm, và mỗi điểm cho một tam giác. Vì vậy bạn không được dùng “c.c.g” trong chứng minh. Hãy kiểm tra rằng góc nằm giữa hai cạnh trước khi dùng c.g.c.
:::

::: figure fig:cgr-ssa {fig=s16-cgr-ssa width=0.57}
Hai tam giác $ABC$ và $ABC'$ có hai cạnh và một góc không xen giữa bằng nhau, nhưng chúng không bằng nhau.
:::

Ba góc cũng không đủ. Phóng to một tam giác với hệ số 2, như trong S12, Chương 6. Các góc giữ nguyên còn các cạnh gấp đôi, nên hai tam giác có các góc bằng nhau nhưng không bằng nhau. Các góc bằng nhau cho cùng một hình dạng, và Chương 6 chứng minh rằng hai hình đó đồng dạng. Chương 3 chứng minh trường hợp g.g.c: hai góc và một cạnh không xen giữa. Chương 4 chứng minh trường hợp cạnh huyền-cạnh góc vuông cho tam giác vuông: cạnh huyền và một cạnh khác. Trường hợp cạnh huyền-cạnh góc vuông là một trường hợp c.c.g dùng được, vì góc đã cho là góc vuông.

## Một chứng minh dựa vào hình vẽ

Các trường hợp đều đúng, và mỗi bước của chứng minh sau đều dùng một trường hợp đúng. Thế mà nó chứng minh một mệnh đề sai. Hãy tìm lỗi trước khi đọc phần cuối của mục lỗi hay gặp này.

::: pitfall pit:cgr-all-isosceles (Mọi tam giác đều cân)
Sau đây là một “chứng minh” rằng mọi tam giác $ABC$ đều có $AB = AC$. Hãy xem @fig:cgr-all-isosceles (a). Cho tia phân giác của góc $\angle A$ cắt đường trung trực của $BC$ tại $P$. Ở đây $D$ là trung điểm của $BC$, còn $E$ và $F$ là chân các đường vuông góc kẻ từ $P$ đến các đường thẳng $AB$ và $AC$.

1. Hai tam giác $AEP$ và $AFP$ có $\angle EAP = \angle FAP$, các góc vuông tại $E$ và $F$, và cạnh chung $AP$. Theo g.g.c (Chương 3), chúng bằng nhau, nên $AE = AF$ và $PE = PF$.
2. Hai tam giác $PDB$ và $PDC$ có $DB = DC$, các góc vuông tại $D$, và cạnh chung $PD$. Theo c.g.c, chúng bằng nhau, nên $PB = PC$.
3. Hai tam giác $PEB$ và $PFC$ có các góc vuông tại $E$ và $F$, $PB = PC$ và $PE = PF$. Theo trường hợp cạnh huyền-cạnh góc vuông (Chương 4), chúng bằng nhau, nên $EB = FC$.
4. Vậy $AB = AE + EB = AF + FC = AC$.

Lỗi nằm ở hình vẽ. Khi hình được vẽ chính xác, như trong @fig:cgr-all-isosceles (b), điểm $P$ nằm ngoài tam giác. Một chân đường vuông góc nằm trên cạnh của tam giác, còn chân kia nằm trên phần kéo dài của cạnh. Ở đây $F$ nằm giữa $A$ và $C$, nhưng $E$ nằm ngoài đoạn $AB$, về phía $B$. Vậy $AC = AF + FC$, còn $AB = AE - EB$. Các bước 1 đến 3 đúng, và bước 4 sai. Nếu $AB \ne AC$ thì điều này luôn xảy ra. Lý do dùng đến đường tròn: $P$ nằm trên đường tròn đi qua $A$, $B$ và $C$, và Chương 8 cung cấp các công cụ đó. Một chứng minh không được lấy từ hình vẽ việc điểm nào nằm giữa điểm nào. Mỗi khẳng định về quan hệ nằm giữa cần một lý do từ các tiên đề.
:::

::: figure fig:cgr-all-isosceles {fig=s16-cgr-all-isosceles width=0.9}
Chứng minh sai rằng mọi tam giác đều cân. (a) Hình như người ta thường vẽ, với $P$ nằm trong tam giác. (b) Cùng cách dựng đó được vẽ chính xác: $P$ nằm ngoài tam giác, phía dưới $BC$, $F$ nằm trên cạnh $AC$, và $E$ nằm trên đường thẳng $AB$, ngoài đoạn $AB$ về phía $B$.
:::

::: check chk:cgr-using
1. Trong @fig:cgr-examples (a), trường hợp nào cho thấy $\triangle ABC \cong \triangle ADC$, và cặp cạnh nào là cạnh chung?
2. Hai tam giác có $PQ = XY$, $QR = YZ$ và $\angle P = \angle X$. Bạn có thể kết luận rằng chúng bằng nhau không?
3. Trong chứng minh sai của @pit:cgr-all-isosceles, bước nào sai, và vì sao?
:::
