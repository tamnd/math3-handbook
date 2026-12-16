---
title: "Đường thẳng Euler"
source: content/S16-euclidean-geometry/09-centres-of-a-triangle/06-ctr-euler-line.md
source_hash: "78cf5fcd"
translator: agent
reviewed_by: ""
---

Bây giờ ta có bốn tâm của một tam giác: tâm đường tròn ngoại tiếp $O$, tâm đường tròn nội tiếp $I$, trọng tâm $G$ và trực tâm $H$. Hãy vẽ cẩn thận một tam giác và đánh dấu $O$, $G$ và $H$. Chúng có vẻ nằm trên một đường thẳng, với $G$ nằm giữa hai điểm kia (@fig:ctr-euler). Leonhard Euler đã tìm ra điều này vào những năm 1760 bằng một phép tính dài [@euler1767]. Với tam giác đồng dạng, chứng minh trở nên ngắn gọn.

::: theorem thm:ctr-euler-line (Đường thẳng Euler)
Cho tam giác $ABC$ không phải là tam giác đều. Khi đó tâm đường tròn ngoại tiếp $O$, trọng tâm $G$ và trực tâm $H$ của nó là ba điểm khác nhau nằm trên một đường thẳng, $G$ nằm giữa $O$ và $H$, và
$$ GH = 2\,OG . $$
Với tam giác đều, $O = G = H$.
:::

::: figure fig:ctr-euler {fig=s16-ctr-euler width=0.64}
Đường trung tuyến $AD$ đi qua $G$ với $AG = 2\,GD$. Điểm $H$ trên đường thẳng $OG$ với $GH = 2\,OG$ nằm trên đường cao kẻ từ $A$, vì hai tam giác tô màu $GAH$ và $GDO$ đồng dạng và $AH \parallel DO$.
:::

::: proof
Trường hợp tam giác đều là @ex:ctr-isosceles-centres. Bây giờ cho $ABC$ là một tam giác không đều, và $D$, $E$, $F$ là trung điểm của $BC$, $CA$, $AB$.

Trước hết, $O \ne G$. Giả sử $O = G$. Điểm $G$ nằm giữa $A$ và $D$, nên $G \ne D$, và đường thẳng $OD$ là đường thẳng $AD$. Đường thẳng $OD$ là đường trung trực của $BC$, nên $AD \perp BC$. Khi đó hai tam giác $ADB$ và $ADC$ bằng nhau theo trường hợp c.g.c, với $BD = DC$, cạnh chung $AD$ và các góc vuông tại $D$. Vậy $AB = AC$. Tương tự, $BA = BC$, và tam giác là tam giác đều, điều này sai.

Theo tiên đề thước thẳng, có một điểm $H'$ trên tia đối của tia $GO$ với $GH' = 2\,OG$. Vậy $G$ nằm giữa $O$ và $H'$. Ta chứng minh $H'$ nằm trên đường cao kẻ từ $A$.

Trước hết, giả sử $O$ không nằm trên đường thẳng $AD$. Khi đó $O \ne D$, và $H' \ne A$, vì nếu không thì đường thẳng $OG$ sẽ là đường thẳng $AD$. Trong hai tam giác $GAH'$ và $GDO$, các góc tại $G$ là hai góc đối đỉnh, nên chúng bằng nhau. Theo @thm:ctr-centroid, $GA = 2\,GD$, và $GH' = 2\,GO$ theo cách chọn $H'$. Theo trường hợp đồng dạng c.g.c (@thm:smr-sas), $\triangle GDO \sim \triangle GAH'$ với tỉ số 2. Vậy $\angle GAH' = \angle GDO$. Hai điểm $H'$ và $O$ nằm khác phía đối với đường thẳng $AD$, vì đoạn thẳng $OH'$ cắt nó tại $G$. Vậy đây là hai góc so le trong bằng nhau tạo bởi hai đường thẳng $AH'$ và $DO$ với đường thẳng $AD$, và $AH' \parallel DO$ (@thm:pll-alternate-parallel). Đường thẳng $DO$ vuông góc với $BC$, nên $AH'$ cũng vuông góc với $BC$ (@cor:pll-perp-to-parallel). Vậy $H'$ nằm trên đường cao kẻ từ $A$.

Tiếp theo, giả sử $O$ nằm trên đường thẳng $AD$. Nếu $O \ne D$ thì đường thẳng $AD$ là đường thẳng $OD$, vuông góc với $BC$, nên đường thẳng $AD$ là đường cao kẻ từ $A$. Điểm $H'$ nằm trên đường thẳng $OG$, chính là đường thẳng $AD$. Nếu $O = D$ thì $G$ nằm giữa $D$ và $H'$ với $GH' = 2\,GD = GA$. Điểm $A$ cũng nằm trên tia gốc $G$ đối với tia $GD$, cách $G$ một khoảng $GA$, nên $H' = A$. Trong cả hai trường hợp, $H'$ nằm trên đường cao kẻ từ $A$.

Lập luận tương tự với các đường trung tuyến kẻ từ $B$ và từ $C$ cho thấy $H'$ nằm trên các đường cao kẻ từ $B$ và từ $C$. Vậy $H'$ nằm trên cả ba đường cao, và theo @thm:ctr-orthocentre, $H' = H$. Do đó $O$, $G$, $H$ nằm trên một đường thẳng, $G$ nằm giữa $O$ và $H$, và $GH = 2\,OG$.
:::

::: definition def:ctr-euler-line (Đường thẳng Euler)
Đường thẳng đi qua tâm đường tròn ngoại tiếp, trọng tâm và trực tâm của một tam giác không đều là **đường thẳng Euler** của tam giác.
:::

::: example ex:ctr-euler-right (Đường thẳng Euler của một tam giác vuông)
Cho tam giác $ABC$ vuông tại $C$. Khi đó $H = C$ (@sec:ctr-orthocentre), và $O$ là trung điểm $M$ của $AB$ (@prop:ctr-right-triangle). Đường thẳng Euler là đường trung tuyến $CM$, và $G$ là điểm của $CM$ với $CG = 2\,GM$. Với tam giác có các đỉnh $C = (0, 0)$, $B = (6, 0)$ và $A = (0, 9)$, ta được $H = (0, 0)$, $O = (3, 4.5)$ và $G = (2, 3)$. Từ $H$ đến $G$, các tọa độ tăng thêm 2 và 3, và từ $G$ đến $O$ tăng thêm 1 và 1,5, bằng một nửa và theo cùng hướng. Vậy $G$ nằm trên đoạn thẳng $HO$ và $GH = 2\,OG$.
:::

Tâm đường tròn nội tiếp thường không nằm trên đường thẳng Euler. Nếu $AB = AC$ thì nó nằm trên đường thẳng này (@exr:ctr-incentre-euler). Nếu ba cạnh khác nhau thì nó không nằm trên đó; ta không chứng minh điều này.

## Đường tròn chín điểm

Đường thẳng Euler còn chứa thêm một tâm nữa. Đánh dấu trung điểm $D$, $E$, $F$ của ba cạnh, chân của ba đường cao, và trung điểm của các đoạn thẳng $AH$, $BH$ và $CH$. Đó là chín điểm, và chúng cùng nằm trên một đường tròn (@fig:ctr-nine-point).

::: figure fig:ctr-nine-point {fig=s16-ctr-nine-point width=0.64}
Trung điểm các cạnh, chân các đường cao và trung điểm của $AH$, $BH$ và $CH$ cùng nằm trên một đường tròn. Tâm $N$ của nó là trung điểm của $OH$.
:::

::: remark rem:ctr-nine-point (Đường tròn chín điểm)
Với mọi tam giác, chín điểm nói trên cùng nằm trên một đường tròn, gọi là **đường tròn chín điểm**. Tâm $N$ của nó là trung điểm của $OH$, nằm trên đường thẳng Euler, và bán kính của nó là $\tfrac{1}{2} R$, bằng nửa bán kính đường tròn ngoại tiếp. @exr:ctr-nine-point hướng dẫn bạn chứng minh điều này bằng định lý đường trung bình. Năm 1822, Karl Feuerbach chứng minh thêm một sự kiện: đường tròn chín điểm tiếp xúc với đường tròn nội tiếp [@oconnor2010fe].
:::

::: check chk:ctr-euler-line
1. Trên đường thẳng Euler của một tam giác, $OG = 3$ cm. Tính $GH$ và $OH$.
2. Trong chứng minh của @thm:ctr-euler-line, ta dùng trường hợp đồng dạng nào, và cặp cạnh nào có tỉ số 2?
3. Vì sao chứng minh xét riêng trường hợp $O$ nằm trên đường thẳng $AD$?
4. Với tam giác đều, $O$, $G$ và $H$ nằm ở đâu?
:::
