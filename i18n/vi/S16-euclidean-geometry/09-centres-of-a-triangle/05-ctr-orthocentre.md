---
title: "Trực tâm và các nếp gấp giấy"
source: content/S16-euclidean-geometry/09-centres-of-a-triangle/05-ctr-orthocentre.md
source_hash: "a0933992"
translator: agent
reviewed_by: ""
---

Bây giờ ta trở lại với tam giác giấy ở đầu chương. Trước hết, ta đặt tên cho các đường thẳng mà các nếp gấp tạo ra.

::: definition def:ctr-altitude (Đường cao của tam giác)
Một **đường cao** của tam giác là đường thẳng đi qua một đỉnh và vuông góc với đường thẳng chứa cạnh đối diện.
:::

Theo @thm:pll-perpendicular-exists, mỗi đỉnh có đúng một đường cao. Chân của nó trên đường thẳng đối diện là chân đường vuông góc kẻ từ đỉnh, như ở Chương 4. Trong S7, chiều cao của một tam giác là một độ dài, khoảng cách từ một đỉnh đến đường thẳng chứa cạnh đối diện. Đường cao là đường thẳng, còn chiều cao là độ dài của đoạn nằm trên nó từ đỉnh đến chân.

## Các nếp gấp là các đường cao

Gấp tờ giấy qua đỉnh $A$ sao cho cạnh $BC$ chồng lên chính nó, và gọi $P$ là giao điểm của nếp gấp với đường thẳng $BC$. Nếp gấp đặt phần của đường thẳng $BC$ ở một bên nếp gấp lên phần ở bên kia. Vậy nó đặt góc giữa nếp gấp và tia $PB$ lên góc giữa nếp gấp và tia $PC$, và hai góc này bằng nhau. Chúng là hai góc kề bù, nên tổng của chúng bằng $180^\circ$, và mỗi góc bằng $90^\circ$. Nếp gấp là đường thẳng qua $A$ vuông góc với $BC$: nó là đường cao kẻ từ $A$.

Vậy câu hỏi ở phần mở đầu là: ba đường cao của một tam giác có đồng quy không? Phương pháp của @rem:ctr-method không áp dụng ngay được, vì ta không biết tính chất nào mô tả các điểm của một đường cao, như tính chất cách đều mô tả đường trung trực. Thay vào đó, ta biến các đường cao thành các đường trung trực của một tam giác lớn hơn (@fig:ctr-orthocentre).

::: theorem thm:ctr-orthocentre (Ba đường cao đồng quy)
Ba đường cao của tam giác $ABC$ cùng đi qua một điểm $H$.
:::

::: figure fig:ctr-orthocentre {fig=s16-ctr-orthocentre width=0.64}
Các đường thẳng qua $A$, $B$, $C$ song song với các cạnh đối diện tạo thành tam giác $A'B'C'$. Các điểm $A$, $B$, $C$ là trung điểm các cạnh của nó, nên các đường cao của $ABC$, vẽ nét đứt, là các đường trung trực của $A'B'C'$. Chúng cùng đi qua $H$.
:::

::: proof
Qua mỗi đỉnh của $ABC$, vẽ đường thẳng song song với cạnh đối diện; theo tiên đề song song (@def:pll-axiom-parallel), có đúng một đường như vậy. Gọi các đường này là $a'$ qua $A$, $b'$ qua $B$ và $c'$ qua $C$. Hai đường thẳng $b'$ và $c'$ cắt nhau. Nếu chúng song song thì $CA \parallel b' \parallel c' \parallel AB$, và theo @cor:pll-transitive hai đường thẳng $CA$ và $AB$ song song, nhưng chúng cắt nhau tại $A$. Gọi $A'$ là giao điểm của $b'$ và $c'$. Tương tự, $c'$ và $a'$ cắt nhau tại $B'$, và $a'$ và $b'$ cắt nhau tại $C'$.

Tứ giác $ABA'C$ có $AB \parallel CA'$ và $AC \parallel BA'$, nên nó là hình bình hành. Các cạnh đối của nó bằng nhau (@thm:pgm-properties), nên $BA' = AC$. Tương tự, $ACBC'$ là hình bình hành, và $BC' = AC$. Vậy hai điểm $A'$ và $C'$ của đường thẳng $b'$ đều cách $B$ một khoảng $AC$. Chúng là hai điểm khác nhau. Hai đường chéo $AA'$ và $BC$ của hình bình hành $ABA'C$ cắt nhau (@lem:pgm-convex và @lem:pgm-diagonals), nên đường thẳng $AA'$ không song song với $BC$. Vậy $A'$ không nằm trên đường thẳng $a'$, là đường chứa $C'$. Do đó $B$ là trung điểm của $A'C'$. Tương tự, $C$ là trung điểm của $A'B'$ và $A$ là trung điểm của $B'C'$. Ba điểm $A'$, $B'$, $C'$ không thẳng hàng, vì các đường thẳng $A'B'$ và $A'C'$ là $c'$ và $b'$, hai đường thẳng phân biệt.

Đường cao kẻ từ $B$ vuông góc với $CA$. Đường thẳng $A'C'$, tức là $b'$, song song với $CA$, nên đường cao kẻ từ $B$ cũng vuông góc với $A'C'$ (@cor:pll-perp-to-parallel). Nó đi qua trung điểm $B$ của $A'C'$, nên nó là đường trung trực của $A'C'$. Tương tự, các đường cao kẻ từ $A$ và từ $C$ là các đường trung trực của $B'C'$ và của $A'B'$. Theo @thm:ctr-circumcentre, áp dụng cho tam giác $A'B'C'$, ba đường thẳng này cùng đi qua một điểm.
:::

::: definition def:ctr-orthocentre (Trực tâm)
Điểm $H$ mà ba đường cao cùng đi qua là **trực tâm** của tam giác.
:::

Từ tiếng Hy Lạp *orthos* có nghĩa là thẳng hay đứng thẳng, như trong góc vuông. Chứng minh cho thấy nhiều hơn định lý: trực tâm của $ABC$ là tâm đường tròn ngoại tiếp của tam giác lớn hơn $A'B'C'$. Điều này trả lời câu hỏi ở đầu chương. Ba nếp gấp là ba đường cao, và chúng cùng đi qua trực tâm.

## Trực tâm nằm ở đâu?

Với tam giác nhọn, trực tâm nằm bên trong, như trong @fig:ctr-opening (a). Với tam giác vuông tại $C$, hai cạnh góc vuông $CA$ và $CB$ là hai đường cao, nên $H = C$. Với tam giác có góc tù tại $C$, trực tâm nằm bên ngoài, về phía sau $C$, như trong @fig:ctr-opening (b). Khi đó chân các đường cao kẻ từ $A$ và từ $B$ nằm trên phần kéo dài của các cạnh, và các nếp gấp giấy chỉ gặp nhau khi ta kéo dài chúng trên mặt bàn (@exr:ctr-obtuse-h).

::: pitfall pit:ctr-altitude-segments (Đường cao là đường thẳng, không phải đoạn thẳng)
Trong S7, đường cao được vẽ là đoạn thẳng từ một đỉnh đến chân. Với tam giác tù, ba đoạn thẳng này không có điểm chung: hai trong số chúng nằm ngoài tam giác và dừng lại ở chân của chúng. Định lý nói về các đường thẳng. Nếu bạn thay các đường thẳng bằng các đoạn thẳng thì khẳng định trở thành sai.
:::

::: example ex:ctr-isosceles-centres (Một tam giác cân)
Cho $AB = AC$, và $D$ là trung điểm của $BC$. Theo @cor:cgr-isosceles-half, đường thẳng $AD$ vuông góc với $BC$ và chia đôi $\angle A$. Vậy đường thẳng $AD$ đồng thời là đường trung tuyến kẻ từ $A$, đường cao kẻ từ $A$, đường phân giác của $\angle A$ và đường trung trực của $BC$. Bốn tâm $O$, $I$, $G$ và $H$ đều nằm trên đường thẳng này. Với tam giác đều, điều này đúng với mỗi đỉnh, và bốn tâm trùng nhau.
:::

::: check chk:ctr-orthocentre
1. Một tam giác vuông tại $B$. Trực tâm của nó nằm ở đâu?
2. Trong chứng minh của @thm:ctr-orthocentre, định lý nào cho $BA' = AC$?
3. Vì sao phương pháp của @rem:ctr-method không áp dụng ngay được cho các đường cao?
4. Một tam giác cân có $AB = AC = 5$ cm và $BC = 6$ cm. Trọng tâm của nó cách $BC$ bao xa?
:::
