---
title: "Trọng tâm"
source: content/S16-euclidean-geometry/09-centres-of-a-triangle/04-ctr-centroid.md
source_hash: "057510a2"
translator: agent
reviewed_by: ""
---

Cắt một tam giác bằng bìa cứng và thử đặt nó thăng bằng trên đầu một cây bút chì. Có một điểm mà tại đó tấm bìa thăng bằng. Mục này tìm điểm đó bằng hình học.

::: definition def:ctr-median (Đường trung tuyến của tam giác)
Một **đường trung tuyến** của tam giác là đoạn thẳng nối một đỉnh với trung điểm của cạnh đối diện.
:::

Tam giác $ABC$ có ba đường trung tuyến. Trong mục này, $D$, $E$ và $F$ là trung điểm của $BC$, $CA$ và $AB$, nên các đường trung tuyến là $AD$, $BE$ và $CF$ (@fig:ctr-centroid). Trong thống kê, số trung vị của một dãy số là một khái niệm khác; trong tiếng Anh cả hai đều được gọi là *median*.

::: theorem thm:ctr-centroid (Ba đường trung tuyến đồng quy)
Ba đường trung tuyến của tam giác $ABC$ cùng đi qua một điểm $G$. Điểm này chia mỗi đường trung tuyến theo tỉ số $2 : 1$ tính từ đỉnh:
$$ AG = 2\,GD , \qquad BG = 2\,GE , \qquad CG = 2\,GF . $$
:::

::: figure fig:ctr-centroid {fig=s16-ctr-centroid width=0.57}
Các đường trung tuyến $AD$, $BE$ và $CF$ cùng đi qua $G$. Đường trung bình $FE$ song song với $BC$ và bằng nửa $BC$, và hai tam giác tô màu $GFE$ và $GCB$ đồng dạng với tỉ số $1 : 2$.
:::

::: proof
Điểm $E$ nằm giữa $A$ và $C$, và $F$ nằm giữa $A$ và $B$. Theo @lem:ctr-cevians-cross, hai đường trung tuyến $BE$ và $CF$ cắt nhau tại một điểm $G$ nằm giữa $B$ và $E$ và nằm giữa $C$ và $F$.

Theo định lý đường trung bình (@thm:pgm-midpoint), $FE \parallel BC$ và $FE = \tfrac{1}{2} BC$. So sánh hai tam giác $GFE$ và $GCB$. Hai góc $\angle FGE$ và $\angle CGB$ là hai góc đối đỉnh, nên chúng bằng nhau (@thm:prf-vertical-angles). Hai góc $\angle GFE$ và $\angle GCB$ là hai góc so le trong tạo bởi hai đường thẳng song song $FE$ và $BC$ với đường thẳng $CF$. Hai điểm $E$ và $B$ nằm khác phía đối với $CF$, vì đoạn thẳng $BE$ cắt $CF$ tại $G$. Vậy hai góc này bằng nhau (@thm:pll-parallel-alternate). Theo trường hợp g.g (@thm:smr-aa), $\triangle GFE \sim \triangle GCB$, và tỉ số đồng dạng là
$$ \frac{GE}{GB} = \frac{GF}{GC} = \frac{FE}{CB} = \frac{1}{2} . $$
Vậy $BG = 2\,GE$ và $CG = 2\,GF$. Nói riêng, $G$ là điểm của đoạn thẳng $BE$ với $BG = \tfrac{2}{3} BE$.

Bây giờ làm tương tự với hai đường trung tuyến $BE$ và $AD$. Chúng cắt nhau tại một điểm $G'$ của đoạn thẳng $BE$ với $BG' = 2\,G'E$, nên $BG' = \tfrac{2}{3} BE$. Theo tiên đề thước thẳng (@def:prf-axiom-ruler), chỉ có một điểm của đoạn thẳng $BE$ cách $B$ một khoảng $\tfrac{2}{3} BE$. Vậy $G' = G$, đường trung tuyến $AD$ đi qua $G$, và lập luận tương tự cho $AG = 2\,GD$.
:::

::: definition def:ctr-centroid (Trọng tâm)
Điểm $G$ mà ba đường trung tuyến cùng đi qua là trọng tâm của tam giác.
:::

Chứng minh đã tìm ra $G$ là điểm nằm ở hai phần ba quãng đường từ mỗi đỉnh đến trung điểm của cạnh đối diện. Khi đã biết một đường trung tuyến, sự kiện này xác định vị trí của $G$ trên nó mà không cần hai đường trung tuyến kia.

::: remark rem:ctr-balance (Vì sao tấm bìa thăng bằng tại trọng tâm)
Cắt tấm bìa tam giác thành những dải mỏng song song với $BC$. Theo định lý Thales ở Chương 6, đường trung tuyến $AD$ cắt mỗi dải tại trung điểm của nó (@exr:ctr-median-strips). Vậy mỗi dải thăng bằng trên đường trung tuyến, và cả tam giác thăng bằng trên đường thẳng $AD$. Tương tự, nó thăng bằng trên $BE$ và trên $CF$, nên nó thăng bằng tại điểm $G$ nằm trên cả ba đường thẳng. Archimedes đã đưa ra lập luận này trong cuốn sách của ông về sự cân bằng của các hình phẳng [@heath1897]. Trong N2, cũng điểm này xuất hiện dưới dạng khối tâm, được tính bằng tích phân.
:::

::: example ex:ctr-median-numbers (Độ dài trên một đường trung tuyến)
Trong tam giác $ABC$, đường trung tuyến $AD$ dài 12 cm. Khi đó $AG = 8$ cm và $GD = 4$ cm. Nếu $BG = 7$ cm thì đường trung tuyến $BE$ dài $7 + 3.5 = 10.5$ cm.
:::

::: example ex:ctr-centroid-coordinates (Trọng tâm trong tọa độ)
Cho $A = (0, 0)$, $B = (6, 0)$ và $C = (0, 9)$. Trung điểm của $BC$ là $D = (3, 4.5)$. Điểm nằm ở hai phần ba quãng đường từ $A$ đến $D$ là $G = (2, 3)$. Các tọa độ của nó là trung bình cộng các tọa độ của ba đỉnh: $\tfrac{1}{3}(0 + 6 + 0) = 2$ và $\tfrac{1}{3}(0 + 0 + 9) = 3$. @exr:ctr-centroid-mean cho thấy điều này đúng với mọi tam giác.
:::

::: check chk:ctr-centroid
1. Đường trung tuyến $CF$ của một tam giác dài 9 cm. Tính $CG$ và $GF$.
2. Trong chứng minh của @thm:ctr-centroid, định lý nào cho $FE \parallel BC$?
3. Vì sao hai đường trung tuyến $BE$ và $CF$ cắt nhau?
4. Các đỉnh của một tam giác là $(1, 2)$, $(5, 2)$ và $(3, 8)$. Tìm trọng tâm của nó.
:::
