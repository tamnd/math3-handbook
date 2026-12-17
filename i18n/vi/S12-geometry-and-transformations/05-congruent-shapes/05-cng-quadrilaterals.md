---
title: Hai hình bằng nhau trong tứ giác
source: content/S12-geometry-and-transformations/05-congruent-shapes/05-cng-quadrilaterals.md
source_hash: "969f5f1f"
translator: agent
reviewed_by: ""
---

Trong S7 bạn đã gặp họ các tứ giác: [[parallelogram|hình bình hành]], [[rectangle|hình chữ nhật]], [[rhombus|hình thoi]], [[kite|hình cánh diều]] và [[square|hình vuông]]. Bạn đã tìm ra các tính chất về cạnh, góc và [[diagonal|đường chéo]] của chúng bằng cách gấp giấy và đo. Bây giờ một đường chéo chia mỗi hình thành hai tam giác, và các trường hợp bằng nhau chứng minh các tính chất đó.

## Hình bình hành

Trong S7, @prop:shp-para-opposite nói rằng các cạnh đối của một hình bình hành bằng nhau, và các góc đối của nó cũng vậy. Lý do ở đó là cắt dọc theo một đường chéo và xoay một nửa. Bây giờ ta có một chứng minh.

::: theorem thm:cng-parallelogram (Cạnh, góc và đường chéo của hình bình hành)
Cho $ABCD$ là một hình bình hành.

1. Các cạnh đối của nó bằng nhau: $AB = CD$ và $BC = DA$.
2. Các góc đối của nó bằng nhau: $\angle A = \angle C$ và $\angle B = \angle D$.
3. Hai đường chéo của nó cắt nhau tại trung điểm của mỗi đường.
:::

@fig:cng-parallelogram cho thấy hai bước của chứng minh.

::: figure fig:cng-parallelogram {fig=s12-cng-parallelogram width=0.8}
(a) Đường chéo $AC$ chia hình bình hành thành các tam giác $ABC$ và $CDA$. Một cung và hai cung chỉ hai cặp góc so le trong. (b) Hai đường chéo cắt nhau tại $M$, và mỗi đường bị chia thành hai nửa bằng nhau.
:::

::: proof
Phần 1 và 2. Đường chéo $AC$ cắt hai đường thẳng song song $AB$ và $DC$. Theo @thm:apl-alternate, $\angle BAC = \angle DCA$. Nó cũng cắt hai đường thẳng song song $AD$ và $BC$, nên $\angle BCA = \angle DAC$. Các tam giác $ABC$ và $CDA$ có cạnh chung $AC$ và các góc bằng nhau ở hai đầu của nó. Theo @thm:cng-asa, $ABC \cong CDA$. Vậy $AB = CD$, $BC = DA$ và $\angle B = \angle D$. Góc $A$ là tổng của các góc $BAC$ và $CAD$, và góc $C$ là tổng của hai góc bằng chúng. Vậy $\angle A = \angle C$.

Phần 3. Gọi giao điểm của hai đường chéo là $M$. So sánh các tam giác $ABM$ và $CDM$. Theo Phần 1, $AB = CD$. Đường chéo $AC$ cho $\angle BAM = \angle DCM$, và đường chéo $BD$ cho $\angle ABM = \angle CDM$, cả hai đều theo @thm:apl-alternate. Theo @thm:cng-asa, $ABM \cong CDM$. Vậy $AM = CM$ và $BM = DM$.
:::

Mệnh đề đảo của Phần 1 cũng đúng. Nếu một tứ giác $ABCD$ có $AB = CD$ và $BC = DA$, thì $ABC \cong CDA$ theo @thm:cng-sss. Vậy $\angle BAC = \angle DCA$, và @thm:apl-parallel-test cho $AB \parallel DC$. Tương tự $AD \parallel BC$, nên $ABCD$ là một hình bình hành.

Có một dấu hiệu thứ hai nhận biết hình bình hành, chỉ dùng một cặp cạnh.

::: proposition prop:cng-para-test (Một cặp cạnh đối song song và bằng nhau)
Nếu một tứ giác $ABCD$ có $AB = DC$ và $AB \parallel DC$, thì nó là một hình bình hành.
:::

::: proof
Đường chéo $AC$ cắt hai đường thẳng song song $AB$ và $DC$, nên $\angle BAC = \angle DCA$ theo @thm:apl-alternate. Các tam giác $ABC$ và $CDA$ có $AB = CD$, cạnh chung $AC$, và các góc bằng nhau xen giữa chúng. Theo @thm:cng-sas, $ABC \cong CDA$. Vậy $\angle BCA = \angle DAC$. Đây là các góc so le trong tạo bởi các đường thẳng $BC$ và $AD$ với cát tuyến $AC$. Theo @thm:apl-parallel-test, $AD \parallel BC$.
:::

Một phép trượt cho ta một tứ giác như vậy. Trượt một đoạn thẳng $AB$ đến $DC$. Hai đoạn thẳng bằng nhau, và chúng song song hoặc nằm trên một đường thẳng. Nếu chúng không nằm trên một đường thẳng, @prop:cng-para-test cho thấy $ABCD$ là một hình bình hành.

## Hình chữ nhật, hình thoi, hình cánh diều và hình vuông

Hình chữ nhật có bốn góc vuông. Hai cạnh đối cùng vuông góc với một cạnh thứ ba, nên chúng song song theo @cor:apl-test-forms. Vậy hình chữ nhật là một hình bình hành, và @thm:cng-parallelogram đúng với nó.

::: proposition prop:cng-rectangle (Hai đường chéo của hình chữ nhật)
Hai đường chéo của một hình chữ nhật bằng nhau.
:::

::: proof
Cho $ABCD$ là một hình chữ nhật. So sánh các tam giác $ABC$ và $BAD$. Chúng có cạnh chung $AB$. Các góc tại $B$ và tại $A$ đều là góc vuông. Và $BC = AD$, vì hình chữ nhật là một hình bình hành. Theo @thm:cng-sas, $ABC \cong BAD$. Vậy $AC = BD$.
:::

::: proposition prop:cng-kite (Hai đường chéo của hình cánh diều)
Cho $ABCD$ là một hình cánh diều với $AB = AD$ và $CB = CD$. Khi đó đường thẳng $AC$ là đường trung trực của đường chéo $BD$. Vậy hai đường chéo cắt nhau theo một góc vuông, và $AC$ chia đôi $BD$.
:::

::: proof
Điểm $A$ cách đều $B$ và $D$. Theo @thm:cng-equidistant, $A$ nằm trên đường trung trực của $BD$. Điểm $C$ cũng vậy. Hai điểm khác nhau xác định một đường thẳng, nên đường thẳng $AC$ là đường trung trực đó.
:::

Hình thoi có bốn cạnh bằng nhau. Vậy nó là một hình cánh diều theo hai cách, với $AB = AD$ và $CB = CD$, và cả với $BA = BC$ và $DA = DC$. Theo @prop:cng-kite, mỗi đường chéo là đường trung trực của đường chéo kia. Ngoài ra, các cạnh đối của nó bằng nhau, nên hình thoi là một hình bình hành.

Hình vuông có bốn góc vuông và bốn cạnh bằng nhau. Vậy nó vừa là hình chữ nhật vừa là hình thoi, và nó có mọi tính chất ở trên. @fig:cng-special cho thấy ba trường hợp.

::: figure fig:cng-special {fig=s12-cng-special width=0.9}
Một hình chữ nhật có bốn nửa đường chéo bằng nhau, một hình thoi có hai đường chéo cắt nhau theo một góc vuông, và một hình cánh diều $ABCD$ với $AB = AD$ và $CB = CD$.
:::

::: pitfall pit:cng-converse (Một tính chất và mệnh đề đảo của nó)
Hai đường chéo của hình chữ nhật bằng nhau. Một bạn học sinh đọc ngược điều này: “một tứ giác có hai đường chéo bằng nhau là một hình chữ nhật”. Điều này sai. Hãy vẽ hai đoạn thẳng dài 6 cm cắt nhau theo một góc vuông tại trung điểm của một đoạn, cách một đầu của đoạn kia 1 cm. Bốn đầu mút tạo thành một hình cánh diều có hai đường chéo bằng nhau, và nó không có góc vuông nào. Mệnh đề đảo chỉ đúng với hình bình hành, như @exr:cng-rectangle-test cho thấy.
:::

::: example ex:cng-rhombus (Một đường chéo của hình thoi)
Một hình thoi $ABCD$ có các cạnh dài 5 cm, và đường chéo $AC$ dài 8 cm. Đường chéo $BD$ dài bao nhiêu?

Bước 1. Hai đường chéo cắt nhau tại một điểm $M$, theo một góc vuông, và chúng cắt nhau tại trung điểm của mỗi đường. Vậy $AM = 4$ cm.

Bước 2. Tam giác $ABM$ vuông tại $M$, với $AB = 5$ cm và $AM = 4$ cm. Vẽ $AM$, đường vuông góc với nó tại $M$, và một cung tròn bán kính 5 cm tâm $A$. Cung tròn cắt đường vuông góc tại $B$, và bạn đo được $BM = 3$ cm. Chương 9 tìm độ dài này bằng tính toán (@thm:pyth-theorem).

Bước 3. Vậy $BD = 2\,BM = 6$ cm.
:::

::: check chk:cng-quadrilaterals
1. Trong một hình bình hành $ABCD$, $AB = 7$ và $\angle A = 65^\circ$. Tìm $CD$ và $\angle C$.
2. Hai đường chéo của một hình bình hành dài 10 và 6. Bốn nửa đường chéo dài bao nhiêu?
3. Mọi hình thoi có phải là hình cánh diều không? Mọi hình cánh diều có phải là hình thoi không?
:::
