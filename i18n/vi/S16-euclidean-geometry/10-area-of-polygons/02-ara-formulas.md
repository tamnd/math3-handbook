---
title: "Hình bình hành, tam giác và hình thang"
source: content/S16-euclidean-geometry/10-area-of-polygons/02-ara-formulas.md
source_hash: "10acac1b"
translator: agent
reviewed_by: ""
---

Mục này chứng minh ba công thức của S7, Chương 7, từ Tiên đề 7. Các chứng minh chỉ dùng Chương 1 đến Chương 5. Chúng không dùng tam giác đồng dạng, định lý Thales hay định lý Pythagore, vì các chứng minh của những sự kiện đó ở Chương 6 và Chương 7 đã dùng các công thức mà ta chứng minh ở đây.

## Đáy và chiều cao

Cho $ABCD$ là một hình bình hành, và lấy cạnh $AB$ làm đáy. Cạnh đối $DC$ nằm trên một đường thẳng song song với $AB$. Theo @cor:pgm-parallel-segments, mọi đoạn thẳng vuông góc với đường thẳng $AB$ và có hai đầu mút nằm trên hai đường thẳng đó đều có cùng độ dài. Độ dài này là chiều cao của hình bình hành ứng với đáy $AB$. Nó là khoảng cách từ một điểm bất kỳ của đường thẳng $DC$ đến đường thẳng $AB$ (@def:iso-distance-to-line).

Với một tam giác $ABC$ có đáy $AB$, chiều cao là khoảng cách từ đỉnh đối diện $C$ đến đường thẳng $AB$. Chân đường vuông góc có thể nằm ngoài đoạn $AB$, khi tam giác có một góc tù tại $A$ hoặc tại $B$. Mỗi cạnh đều có thể làm đáy, nên một tam giác có ba chiều cao.

## Hình bình hành

::: theorem thm:ara-parallelogram (Diện tích hình bình hành)
Một hình bình hành có đáy $b$ và chiều cao $h$ có diện tích $bh$.
:::

::: proof
Cho $ABCD$ là hình bình hành có đáy $AB = b$. Nếu góc tại $A$ của nó là góc vuông thì nó là một hình chữ nhật, và Tiên đề 7 (d) cho diện tích $bh$. Nếu không, một trong hai góc tại $A$ và $B$ là góc nhọn, và ta đặt tên các đỉnh sao cho góc tại $A$ là góc nhọn, như ở @fig:ara-parallelogram.

Gọi $D'$ và $C'$ là chân các đường vuông góc kẻ từ $D$ và $C$ đến đường thẳng $AB$. Các đoạn $DD'$ và $CC'$ có độ dài $h$, và chúng song song với nhau, vì cả hai đều vuông góc với đường thẳng $AB$ (@thm:pll-alternate-parallel). Vậy $D'C'CD$ là một hình bình hành có các góc vuông tại $D'$ và $C'$, tức là một hình chữ nhật, và cạnh $D'C'$ của nó bằng $DC = AB = b$ (@thm:pgm-properties). Các tam giác vuông $AD'D$ và $BC'C$ có $AD = BC$ (@thm:pgm-properties) và $DD' = CC' = h$, nên chúng bằng nhau theo trường hợp cạnh huyền-cạnh góc vuông (@thm:iso-rhs). Theo Tiên đề 7 (b), chúng có cùng diện tích; gọi diện tích đó là $t$.

Bây giờ xét hình thang $AC'CD$ trong hình vẽ. Đoạn $BC$ cắt nó thành hình bình hành $ABCD$ và tam giác $BC'C$. Đoạn $DD'$ cắt nó thành tam giác $AD'D$ và hình chữ nhật $D'C'CD$. Các mảnh không chồng lên nhau, nên Tiên đề 7 (c) cho
$$ \operatorname{area}(ABCD) + t = \operatorname{area}(AC'CD) = t + bh , $$
và $\operatorname{area}(ABCD) = bh$.
:::

::: figure fig:ara-parallelogram {fig=s16-ara-parallelogram width=0.9}
Hình bình hành $ABCD$ cùng với tam giác $BC'C$ tạo thành hình thang $AC'CD$, và hình chữ nhật $D'C'CD$ cùng với tam giác bằng nó $AD'D$ cũng vậy. (a) Một hình bình hành hơi nghiêng. (b) Một hình bình hành nghiêng nhiều: $D'$ nằm ở phía bên kia của $B$, hai tam giác chồng lên nhau, và chứng minh không thay đổi.
:::

Chứng minh này là hình ảnh cắt và di chuyển ở S7, được viết một cách cẩn thận. Ở đó, tam giác $AD'D$ được cắt ra và chuyển sang đầu kia. Hình ảnh đó chỉ dùng được khi $D'$ rơi vào giữa $A$ và $B$. Ở đây ta thêm một tam giác thay vì di chuyển một tam giác, và trường hợp ở @fig:ara-parallelogram (b) không cần làm gì thêm.

## Tam giác

::: theorem thm:ara-triangle (Diện tích tam giác)
Một tam giác có đáy $b$ và chiều cao ứng với đáy đó là $h$ có diện tích $\tfrac12 bh$.
:::

::: proof
Cho $ABC$ là tam giác có đáy $AB = b$, và gọi $M$ là trung điểm của $BC$. Kéo dài đường trung tuyến $AM$ qua $M$ đến điểm $D$ sao cho $MD = AM$ (Tiên đề 2), như ở @fig:ara-triangle (a). Hai đường chéo $AD$ và $BC$ của tứ giác $ABDC$ cắt nhau tại trung điểm $M$ của mỗi đường, nên $ABDC$ là một hình bình hành theo @thm:pgm-tests (c). Cạnh $CD$ của nó song song với $AB$, nên chiều cao của nó ứng với đáy $AB$ là khoảng cách từ $C$ đến đường thẳng $AB$, tức là $h$. Theo @thm:ara-parallelogram, diện tích của nó là $bh$.

Theo @lem:pgm-convex và @lem:pgm-diagonals, $A$ và $D$ nằm khác phía đối với đường thẳng $BC$, nên đường chéo $BC$ cắt hình bình hành thành hai tam giác $ABC$ và $DCB$ không chồng lên nhau. Hai tam giác này bằng nhau theo trường hợp c.c.c, vì $AB = DC$ và $AC = DB$ (@thm:pgm-properties) và $BC$ là cạnh chung. Theo Tiên đề 7 (b) và (c), mỗi tam giác có diện tích bằng một nửa diện tích hình bình hành, tức là $\tfrac12 bh$.
:::

::: figure fig:ara-triangle {fig=s16-ara-triangle width=0.85}
(a) Tam giác $ABC$ là một nửa của hình bình hành $ABDC$, có hai đường chéo cắt nhau tại trung điểm $M$ của mỗi đường. (b) Trong một tam giác có góc tù tại $B$, chiều cao ứng với đáy $AB$ rơi ra ngoài đoạn $AB$. Chứng minh hoàn toàn không dùng đến chân đường cao.
:::

Một tam giác có ba đáy và ba chiều cao, và định lý đúng với mỗi cặp. Ba biểu thức của cùng một số phải bằng nhau, và điều này cho một sự kiện về độ dài mà thoạt nhìn không liên quan gì đến diện tích.

::: corollary cor:ara-heights (Các cạnh và các chiều cao)
Trong một tam giác có các cạnh $a$, $b$, $c$ và các chiều cao ứng với các cạnh đó là $h_a$, $h_b$, $h_c$,
$$ a h_a = b h_b = c h_c . $$
Vậy cạnh dài nhất có chiều cao ngắn nhất.
:::

::: example ex:ara-heights (Ba chiều cao)
Một tam giác có các cạnh $AB = 10$, $BC = 8$ và $CA = 6$, tính bằng xentimét, và chiều cao kẻ từ $C$ đến $AB$ là $4.8$ cm. Diện tích của nó là $\tfrac12 \cdot 10 \cdot 4.8 = 24$ cm². Chiều cao ứng với cạnh $BC$ là $2 \cdot 24 / 8 = 6$ cm, và chiều cao ứng với cạnh $CA$ là $2 \cdot 24 / 6 = 8$ cm. Chiều cao ứng với $BC$ bằng cạnh $CA$, và chiều cao ứng với $CA$ bằng cạnh $BC$: tam giác có một góc vuông tại $C$.
:::

## Hình thang

::: theorem thm:ara-trapezoid (Diện tích hình thang)
Một hình thang có hai cạnh song song $a$ và $c$ và khoảng cách giữa chúng là $h$ có diện tích $\tfrac12 (a + c) h$.
:::

::: proof
Cho $ABCD$ là hình thang có $AB \parallel DC$, $AB = a$ và $DC = c$. Một hình thang có các cạnh không cắt nhau là một hình lồi; ta công nhận điều này từ hình vẽ. Vậy theo @lem:pgm-diagonals, đường chéo $AC$ cắt nó thành hai tam giác $ABC$ và $ACD$ không chồng lên nhau (@fig:ara-trapezoid). Tam giác $ABC$ có đáy $AB = a$, và chiều cao của nó là khoảng cách từ $C$ đến đường thẳng $AB$, tức là $h$. Tam giác $ACD$ có đáy $DC = c$, và chiều cao của nó là khoảng cách từ $A$ đến đường thẳng $DC$, cũng là $h$ (@cor:pgm-parallel-segments). Theo @thm:ara-triangle và Tiên đề 7 (c),
$$ \operatorname{area}(ABCD) = \tfrac12 ah + \tfrac12 ch = \tfrac12 (a + c) h . $$
:::

::: figure fig:ara-trapezoid {fig=s16-ara-trapezoid width=0.5}
Đường chéo $AC$ cắt hình thang thành hai tam giác có các đáy $a$ và $c$ và cùng chiều cao $h$.
:::

Một hình bình hành là một hình thang với $c = a$, và công thức cho $\tfrac12 (a + a) h = ah$. Một tam giác là trường hợp giới hạn $c = 0$, cho $\tfrac12 ah$. Thừa số $\tfrac12 (a + c)$ là trung bình cộng của hai cạnh song song. Nó cũng là độ dài đường trung bình của hình thang (@exr:pgm-trapezoid-midsegment), nên diện tích bằng đường trung bình nhân với chiều cao.

::: proposition prop:ara-diagonals (Hai đường chéo vuông góc)
Một tứ giác lồi có hai đường chéo vuông góc với độ dài $d_1$ và $d_2$ có diện tích $\tfrac12 d_1 d_2$. Đặc biệt, điều này đúng với mọi hình thoi và mọi hình cánh diều lồi.
:::

::: proof
Gọi $O$ là giao điểm của hai đường chéo $AC = d_1$ và $BD = d_2$ (@lem:pgm-diagonals). Đường chéo $AC$ cắt tứ giác thành hai tam giác $ABC$ và $ACD$ có chung đáy $AC$. Chiều cao của chúng ứng với đáy này là $BO$ và $OD$, vì $BD$ vuông góc với $AC$. Vậy diện tích là $\tfrac12 d_1 \cdot BO + \tfrac12 d_1 \cdot OD = \tfrac12 d_1 (BO + OD) = \tfrac12 d_1 d_2$.
:::

::: remark rem:ara-promise (Những lời hứa của Chương 6 và Chương 7)
Các chứng minh trong mục này chỉ dùng Tiên đề 7 và Chương 1 đến Chương 5, không gì hơn. Vậy chứng minh định lý Thales ở Chương 6, vốn dựa trên @thm:ara-triangle, giờ đây dựa trên các tiên đề. Điều tương tự đúng với các chứng minh của Euclid và Garfield ở Chương 7: bốn sự kiện mà @sec:pyt-euclid đã liệt kê là Tiên đề 7 (b), (c), (d) và @thm:ara-triangle, và chứng minh của Garfield thêm @thm:ara-trapezoid. Từ nay, ta có thể dùng tam giác đồng dạng và định lý Pythagore cùng với diện tích một cách tự do như trước.
:::

::: check chk:ara-formulas
1. Một hình bình hành có các cạnh 10 cm và 6 cm, và chiều cao ứng với cạnh 10 cm là 4 cm. Tìm diện tích của nó và chiều cao ứng với cạnh 6 cm.
2. Một hình thang có hai cạnh song song 7 cm và 13 cm và diện tích 60 cm². Hai cạnh song song cách nhau bao xa?
3. Trong chứng minh của @thm:ara-triangle, sự kiện nào cho thấy hai tam giác $ABC$ và $DCB$ không chồng lên nhau?
:::
