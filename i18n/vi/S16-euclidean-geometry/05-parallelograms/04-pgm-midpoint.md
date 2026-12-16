---
title: Định lý đường trung bình
source: content/S16-euclidean-geometry/05-parallelograms/04-pgm-midpoint.md
source_hash: "bdbbb978"
translator: agent
reviewed_by: ""
---

Cho $ABC$ là một tam giác, và $M$ và $N$ là trung điểm của các cạnh $AB$ và $AC$. Đoạn thẳng $MN$ là một **đường trung bình** của tam giác. Mỗi tam giác có ba đường trung bình, mỗi đường ứng với một cặp cạnh. Hãy vẽ vài tam giác và đo: đường trung bình $MN$ luôn trông song song với $BC$ và bằng một nửa $BC$.

::: theorem thm:pgm-midpoint (Định lý đường trung bình)
Cho $M$ và $N$ là trung điểm của các cạnh $AB$ và $AC$ của tam giác $ABC$. Khi đó $MN \parallel BC$ và $MN = \tfrac{1}{2} BC$.
:::

Ý tưởng của chứng minh là nhân đôi đường trung bình. Kéo dài $MN$ về phía $N$ đến một điểm $P$ với $NP = MN$. Khi đó $MP$ gấp đôi $MN$, và ta chứng minh rằng $MBCP$ là một hình bình hành, để có $MP = BC$. @fig:pgm-midpoint (b) cho thấy phép dựng này. Chứng minh cần cẩn thận với các phía của đường thẳng, nên ta viết nó thành hai cột, và giải thích hàng 7 và 8 sau đó.

::: figure fig:pgm-midpoint {fig=s16-pgm-midpoint width=0.83}
(a) Đường trung bình $MN$ song song với $BC$ và bằng một nửa $BC$. (b) Chứng minh: $P$ nằm trên tia $MN$ với $NP = MN$. Hai tam giác $AMN$ và $CPN$ bằng nhau, và hai tam giác $MBC$ và $CPM$ cũng vậy.
:::

::: proof
| Khẳng định | Lý do |
| --- | --- |
| 1. Có một điểm $P$ với $N$ nằm giữa $M$ và $P$ và $NP = NM$ | tiên đề thước thẳng, @def:prf-axiom-ruler |
| 2. $AN = CN$ và $\angle ANM = \angle CNP$ | $N$ là trung điểm của $AC$; hai góc đối đỉnh, @thm:prf-vertical-angles |
| 3. $\triangle ANM \cong \triangle CNP$ | c.g.c, @def:cgr-axiom-sas, với 2 và $NM = NP$ |
| 4. $CP = AM = MB$ và $\angle NAM = \angle NCP$ | các phần tương ứng của 3; $M$ là trung điểm của $AB$ |
| 5. $M$ và $P$ nằm ở hai phía khác nhau của đường thẳng $AC$ | đoạn thẳng $MP$ cắt đường thẳng $AC$ tại $N$, Tiên đề 3 (a), @def:prf-axiom-plane |
| 6. $AB \parallel CP$ | theo 4 và 5, $\angle MAC$ và $\angle PCA$ là hai góc so le trong bằng nhau, @thm:pll-alternate-parallel |
| 7. $B$ và $P$ nằm ở hai phía khác nhau của đường thẳng $MC$ | xem bên dưới |
| 8. $\angle BMC = \angle PCM$ | hai góc so le trong tạo bởi cát tuyến $MC$ với hai đường thẳng song song $AB$ và $CP$, với 7, @thm:pll-parallel-alternate |
| 9. $\triangle MBC \cong \triangle CPM$ | c.g.c, với $MB = CP$ từ 4, 8, và cạnh chung $MC$ |
| 10. $BC = PM$ và $\angle BCM = \angle PMC$ | các phần tương ứng của 9 |
| 11. $MP \parallel BC$ | theo 7 và 10, $\angle PMC$ và $\angle BCM$ là hai góc so le trong bằng nhau, @thm:pll-alternate-parallel |
| 12. $MN \parallel BC$ và $MN = \tfrac{1}{2} MP = \tfrac{1}{2} BC$ | $N$ nằm trên đường thẳng $MP$ và là trung điểm của $MP$; 10 và 11 |
:::

Hàng 7 dùng @lem:prf-ray-one-side ba lần. Điểm $M$ nằm trên đường thẳng $MC$, và $B$ nằm trên tia đối của tia $MA$, nên $B$ nằm ở phía bên kia của đường thẳng $MC$ so với $A$. Điểm $C$ nằm trên đường thẳng $MC$, và $N$ nằm trên tia $CA$, nên $N$ nằm cùng phía với $A$. Cuối cùng, $M$ nằm trên đường thẳng $MC$, và $P$ nằm trên tia $MN$, nên $P$ nằm cùng phía với $N$, tức là cùng phía với $A$. Vậy $P$ và $B$ nằm ở hai phía khác nhau. Một hình vẽ cho thấy điều này ngay lập tức. Chứng minh không được lấy điều đó từ hình vẽ, vì hình vẽ của một chứng minh sai cũng trông đúng, như trong @pit:cgr-all-isosceles.

Hàng 8 là hàng duy nhất dùng Tiên đề 6. Vậy định lý đường trung bình là một định lý của hình học Euclid, và nó cần tiên đề song song. Trong @exr:pgm-midpoint-parallelogram, bạn đưa ra một chứng minh dùng @thm:pgm-tests (d). Chứng minh đó giả thiết rằng $MBCP$ lồi, và giả thiết này gánh phần việc của hàng 7 và 8.

::: example ex:pgm-pond
Một cái ao nằm giữa hai cột mốc $B$ và $C$, nên ta không thể đo $BC$ bằng thước dây. Chọn một điểm $A$ mà từ đó có thể đi đến cả hai cột mốc trên mặt đất khô. Đo $AB$ và $AC$, và đánh dấu trung điểm $M$ và $N$ của chúng. Đo $MN$. Nếu $MN = 23$ m thì $BC = 46$ m theo @thm:pgm-midpoint.
:::

Mệnh đề đảo của định lý đường trung bình bắt đầu từ một đường thẳng song song thay vì một trung điểm thứ hai.

::: theorem thm:pgm-midpoint-converse (Mệnh đề đảo của định lý đường trung bình)
Cho $M$ là trung điểm của cạnh $AB$ của tam giác $ABC$. Đường thẳng qua $M$ song song với $BC$ cắt cạnh $AC$ tại trung điểm của nó.
:::

::: proof
Gọi $N$ là trung điểm của $AC$. Theo @thm:pgm-midpoint, đường thẳng $MN$ song song với $BC$. Đường thẳng đã cho cũng song song với $BC$ và đi qua $M$. Điểm $M$ không nằm trên đường thẳng $BC$, nên theo Tiên đề 6 (@def:pll-axiom-parallel) chỉ có một đường thẳng qua $M$ song song với $BC$. Vậy đường thẳng đã cho là đường thẳng $MN$, và nó cắt $AC$ tại $N$.
:::

Chứng minh này theo khuôn mẫu của @thm:pll-parallel-alternate: dựng đối tượng có tính chất cần có, rồi dùng một tiên đề về tính duy nhất để chứng tỏ rằng đó chính là đối tượng ta đã bắt đầu.

Ba đường trung bình của một tam giác chia nó thành bốn tam giác. Theo định lý đường trung bình, mỗi đường trung bình bằng một nửa một cạnh, nên bốn tam giác nhỏ có cùng ba cạnh, và theo trường hợp c.c.c chúng bằng nhau (@exr:pgm-medial). Tam giác ở giữa là tam giác trung bình, và chu vi của nó bằng một nửa chu vi của $ABC$.

::: check chk:pgm-midpoint
1. Các cạnh của một tam giác là 6, 8 và 11. Ba đường trung bình của nó dài bao nhiêu?
2. Trong tam giác $ABC$, $M$ là trung điểm của $AB$, và đường thẳng qua $M$ song song với $BC$ cắt $AC$ tại $X$. Nếu $AC = 9$, hãy tính $AX$.
3. Trong chứng minh của @thm:pgm-midpoint, tại sao hàng 6 có thể dùng @thm:pll-alternate-parallel, định lý không cần Tiên đề 6, trong khi hàng 8 cần @thm:pll-parallel-alternate?
:::
