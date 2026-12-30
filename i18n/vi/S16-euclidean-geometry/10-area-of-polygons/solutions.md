---
title: "Lời giải"
source: content/S16-euclidean-geometry/10-area-of-polygons/solutions.md
source_hash: "01355d7e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ara-axioms
1. Tiên đề 7 (d) cho các diện tích 16 cm² và 12 cm², và (c) cộng chúng lại, vì các mảnh không chồng lên nhau: 28 cm².
2. Có. Mỗi tam giác là một miền tam giác, và hai tam giác gặp nhau nhiều nhất tại một đỉnh chung.
3. Sự bằng nhau đã được định nghĩa cho tam giác ở Chương 2. Với hai đa giác bằng nhau, diện tích bằng nhau được suy ra: cùng một cách cắt thành tam giác dùng được cho cả hai, và (b) và (c) làm phần còn lại.
:::

::: answer chk:ara-formulas
1. Diện tích là $10 \cdot 4 = 40$ cm², và chiều cao ứng với cạnh 6 cm là $40 / 6 \approx 6.67$ cm.
2. $\tfrac12 (7 + 13) h = 60$, nên $h = 6$ cm.
3. $A$ và $D$ nằm khác phía đối với đường thẳng $BC$, theo @lem:pgm-convex và @lem:pgm-diagonals.
:::

::: answer chk:ara-same-base
1. Tam giác có đáy $AB$, và chiều cao của nó là khoảng cách từ $P$ đến đường thẳng $AB$, tức là chiều cao $h$ của hình bình hành. Vậy diện tích của nó là $\tfrac12 \cdot AB \cdot h$.
2. $PQ \parallel AB$, hoặc $P = Q$ (@thm:ara-same-base-converse).
3. Phần (c): đường chéo $BD$ cắt tứ giác lồi thành hai tam giác không chồng lên nhau.
:::

::: answer chk:ara-proofs
1. Mỗi tam giác 15 cm² (@prop:ara-median).
2. $\tfrac13 \cdot \tfrac12 = \tfrac16$, theo @prop:ara-common-angle.
3. $9 - 2 - 3 = 4$ cm, theo @prop:ara-viviani.
:::

::: answer chk:ara-polygons
1. $8 - 2 = 6$ tam giác.
2. $\tfrac12 \cdot 30 \cdot 4 = 60$ cm² (@prop:ara-inradius).
3. Hình vuông có các góc $(0, 0)$ và $(4, 4)$ có diện tích 16. Bỏ đi tam giác có các cạnh góc vuông 1 và 4 tại $(0, 4)$ và tam giác có các cạnh góc vuông 3 và 1 tại $(4, 4)$: $16 - 2 - 1.5 = 12.5$.
:::

::: answer chk:ara-bolyai
1. Cắt ngang cạnh dài thành hai hình chữ nhật có các cạnh 4 cm và 2 cm, rồi đặt hình này lên trên hình kia. Hình vuông có cạnh 4 cm.
2. 10 cm và 3 cm.
3. Các diện tích 4 cm² và 5 cm² khác nhau, mà các miền tương đương cắt ghép có diện tích bằng nhau (@prop:ara-equal-area).
:::

## Bài tập

::: solution exr:ara-numbers
(a) $12 \cdot 5 = 60$ cm². (b) $\tfrac12 \cdot 9 \cdot 4 = 18$ cm². (c) $\tfrac12 (8 + 14) \cdot 6 = 66$ cm². (d) $\tfrac12 \cdot 10 \cdot 24 = 120$ cm² theo @prop:ara-diagonals. Hai đường chéo của một hình thoi vuông góc với nhau và cắt nhau tại trung điểm của mỗi đường, nên cạnh là $\sqrt{5^2 + 12^2} = 13$ cm, và chiều cao là $120 / 13 \approx 9.23$ cm.
:::

::: solution exr:ara-which-part
(a) Tiên đề 7 (b). (b) Tiên đề 7 (d). (c) Tiên đề 7 (c), với (d) cho các mảnh. (d) @thm:ara-triangle. (e) @thm:ara-same-base.
:::

::: solution exr:ara-heights
Diện tích là $\tfrac12 \cdot 14 \cdot 12 = 84$ cm². Theo @cor:ara-heights, chiều cao ứng với cạnh 13 là $168 / 13 \approx 12.92$ cm, và chiều cao ứng với cạnh 15 là $168 / 15 = 11.2$ cm.
:::

::: solution exr:ara-grid
Hình chữ nhật có các góc $(1, 1)$ và $(7, 6)$ có diện tích 30. Nằm ngoài tứ giác là bốn tam giác và hình vuông đơn vị tại $(1, 5)$. Các tam giác có các cạnh góc vuông 6 và 1 ở phía dưới, 4 và 1 ở bên phải, 4 và 1 ở phía trên, và 1 và 4 ở bên trái. Chúng có diện tích $3 + 2 + 2 + 2 + 1 = 10$, nên tứ giác có diện tích 20. Kiểm tra: đường chéo từ $(1, 1)$ đến $(6, 6)$ cho hai tam giác có diện tích 12,5 và 7,5, chẳng hạn tính bằng @exr:ara-shoelace.
:::

::: solution exr:ara-perimeter
(a) Chẳng hạn $1 \times 11$, $3 \times 9$ và $5 \times 7$, với các diện tích 11, 27 và 35 cm². Các cạnh là $x$ và $12 - x$, và $x (12 - x) = 36 - (x - 6)^2$, nên hình vuông có cạnh 6 cm có diện tích lớn nhất, bằng 36 cm².

(b) Chẳng hạn $0.24 \times 100$: diện tích là 24 cm², và chu vi là 200,48 cm.
:::

::: solution exr:ara-parallelogram-point
Gọi $h$ là chiều cao của hình bình hành ứng với đáy $AB$. Đường vuông góc với đường thẳng $AB$ đi qua $P$ cắt các đường thẳng $AB$ và $DC$, và $P$ nằm giữa hai giao điểm đó, nên các khoảng cách $x$ và $y$ từ $P$ đến hai đường thẳng này thỏa mãn $x + y = h$. Hai tam giác $PAB$ và $PCD$ có các đáy $AB = CD$ và các chiều cao $x$ và $y$. Vậy tổng diện tích của chúng là $\tfrac12 \cdot AB \cdot (x + y) = \tfrac12 \cdot AB \cdot h$, bằng một nửa diện tích hình bình hành.
:::

::: solution exr:ara-butterfly
Hai tam giác $ABD$ và $ABC$ có cùng đáy $AB$, và $D$ và $C$ nằm trên một đường thẳng song song với $AB$. Theo @thm:ara-same-base, chúng có diện tích bằng nhau. Tam giác thứ nhất gồm $ABO$ và $AOD$, tam giác thứ hai gồm $ABO$ và $BOC$. Trừ đi diện tích của $ABO$ (@prop:ara-parts).
:::

::: solution exr:ara-varignon
Trong tam giác $ABD$, đoạn $DP$ là một đường trung tuyến, nên $\operatorname{area}(APD) = \tfrac12 \operatorname{area}(ABD)$. Trong tam giác $APD$, đoạn $PS$ là một đường trung tuyến, nên $\operatorname{area}(APS) = \tfrac12 \operatorname{area}(APD) = \tfrac14 \operatorname{area}(ABD)$. Tương tự, $\operatorname{area}(CRQ) = \tfrac14 \operatorname{area}(CDB)$, và hai góc tại $A$ và $C$ có tổng diện tích bằng một phần tư $\operatorname{area}(ABCD)$, vì đường chéo $BD$ cắt $ABCD$ thành $ABD$ và $CDB$. Đường chéo $AC$ cho kết quả tương tự với hai góc tại $B$ và $D$. Bốn góc chiếm một nửa diện tích, nên $PQRS$ có nửa còn lại.
:::

::: solution exr:ara-midpoint-triangle
Đường trung tuyến $CF$ cho $\operatorname{area}(AFC) = \tfrac12 \operatorname{area}(ABC)$. Trong tam giác $AFC$, đoạn $FE$ là một đường trung tuyến, nên $\operatorname{area}(AFE) = \tfrac14 \operatorname{area}(ABC)$. Tương tự, mỗi tam giác $BDF$ và $CED$ có diện tích bằng một phần tư. Bốn tam giác lấp đầy $ABC$ mà không chồng lên nhau, nên $DEF$ có một phần tư còn lại.
:::

::: solution exr:ara-dart
Gọi $O$ là giao điểm của đường thẳng $BD$ với $AC$. Với chỗ lõm tại $D$, điểm $D$ nằm trong tam giác $ABC$ và nằm giữa $B$ và $O$. Tứ giác là tam giác $ABC$ bỏ đi tam giác $ADC$, nên theo @prop:ara-parts diện tích của nó là $\tfrac12 \cdot AC \cdot BO - \tfrac12 \cdot AC \cdot DO = \tfrac12 \cdot AC \cdot BD$.
:::

::: solution exr:ara-divide
(a) Hai tam giác có cùng chiều cao kẻ từ $A$, nên tỉ số diện tích của chúng là $2 : 3$ (@lem:smr-same-height).

(b) Tam giác nhỏ có một nửa diện tích, nên $(AD / AB)^2 = \tfrac12$ theo @thm:smr-area-ratio, và $AD = 10 / \sqrt2 = 5\sqrt2 \approx 7.07$ cm.

(c) $(AD / AB)^2 = \tfrac13$, nên $AD = AB / \sqrt3 \approx 0.577 \cdot AB$.
:::

::: solution exr:ara-pentagon
Qua $D$ vẽ đường thẳng song song với đường chéo $CE$, và gọi $F$ là giao điểm của nó với đường thẳng $BC$, nằm ở phía bên kia của $C$. Hai tam giác $CDE$ và $CFE$ có cùng đáy $CE$ và có đỉnh trên nằm trên một đường thẳng song song với đáy, nên chúng có cùng diện tích (@thm:ara-same-base). Vậy ngũ giác có diện tích bằng tứ giác $ABFE$. Bây giờ áp dụng @ex:ara-quad-to-triangle cho $ABFE$: qua $F$ vẽ đường thẳng song song với $BE$, và gọi $G$ là giao điểm của nó với đường thẳng $AB$. Tam giác $AGE$ có diện tích bằng ngũ giác.
:::

::: solution exr:ara-hexagon
Mỗi tam giác đều có cạnh 6 cm có chiều cao $\sqrt{36 - 9} = 3\sqrt3$ cm và diện tích $\tfrac12 \cdot 6 \cdot 3\sqrt3 = 9\sqrt3$ cm². Lục giác có diện tích $54\sqrt3 \approx 93.5$ cm². Khoảng cách từ $O$ đến mỗi cạnh là chiều cao $3\sqrt3$ cm, và @prop:ara-inradius cho $\tfrac12 \cdot 36 \cdot 3\sqrt3 = 54\sqrt3$ cm².
:::

::: solution exr:ara-opposite-sides
Diện tích bằng nhau trên đáy $AB$ cho chiều cao bằng nhau: $PP' = QQ'$, trong đó $P'$ và $Q'$ là chân các đường vuông góc trên đường thẳng $AB$. Đoạn $PQ$ cắt đường thẳng $AB$ tại một điểm $K$ (Tiên đề 3). Nếu $P' = K$ thì $PK$ vuông góc với $AB$, nên cũng có $Q' = K$, và $PK = QK$. Nếu không, hai tam giác vuông $PP'K$ và $QQ'K$ có hai góc đối đỉnh bằng nhau tại $K$ và $PP' = QQ'$, nên chúng bằng nhau theo trường hợp g.g.c (@thm:pll-aas), và $PK = QK$.
:::

::: hint exr:ara-equal-thirds
Hai tam giác $PCA$ và $PCB$ có chung cạnh $CP$. Dùng @exr:ara-opposite-sides với $CP$ làm đáy.
:::

::: solution exr:ara-equal-thirds
Đường thẳng $CP$ đi qua điểm $P$ nằm trong tam giác, nên nó tách $A$ khỏi $B$. Hai tam giác $CPA$ và $CPB$ có đáy $CP$ và diện tích bằng nhau, nên theo @exr:ara-opposite-sides đường thẳng $CP$ chia đôi $AB$: nó đi qua trung điểm của $AB$. Vậy $P$ nằm trên đường trung tuyến kẻ từ $C$. Tương tự, nó nằm trên các đường trung tuyến kẻ từ $A$ và $B$.
:::

::: hint exr:ara-fractions
Viết cả hai cạnh với mẫu số 12, và cắt hình vuông đơn vị thành các hình vuông có cạnh $\tfrac1{12}$.
:::

::: solution exr:ara-fractions
Hình vuông đơn vị gồm 144 hình vuông bằng nhau có cạnh $\tfrac1{12}$. Theo (b) và (c), chúng có diện tích bằng nhau, có tổng bằng 1, nên mỗi hình có diện tích $\tfrac1{144}$. Hình chữ nhật có các cạnh $\tfrac8{12}$ và $\tfrac{15}{12}$ gồm $8 \cdot 15 = 120$ hình vuông như thế, nên theo (c) diện tích của nó là $\tfrac{120}{144} = \tfrac56$.
:::

::: hint exr:ara-heron
Đặt $c = AB$, gọi $H$ là chân đường cao $h$ kẻ từ $C$, và đặt $x = AH$, lấy giá trị âm nếu $H$ nằm ở phía bên kia của $A$. Định lý Pythagore trong hai tam giác vuông cho $b^2 - x^2 = h^2 = a^2 - (c - x)^2$. Giải ra $x$, rồi viết $4c^2h^2$ thành hiệu hai bình phương, hai lần.
:::

::: solution exr:ara-heron
Từ $b^2 - x^2 = a^2 - (c - x)^2$ ta được $x = \frac{b^2 + c^2 - a^2}{2c}$. Khi đó
$$ \begin{aligned} 4c^2 h^2 &= 4b^2c^2 - (b^2 + c^2 - a^2)^2 = (2bc - b^2 - c^2 + a^2)(2bc + b^2 + c^2 - a^2) \\ &= \bigl(a^2 - (b - c)^2\bigr)\bigl((b + c)^2 - a^2\bigr) , \end{aligned} $$
biểu thức này bằng $(a - b + c)(a + b - c)(b + c - a)(a + b + c) = 16 (s - b)(s - c)(s - a) s$. Bình phương diện tích là $\tfrac14 c^2 h^2 = s(s - a)(s - b)(s - c)$. Với 13, 14, 15: $s = 21$, và $\sqrt{21 \cdot 8 \cdot 7 \cdot 6} = \sqrt{7056} = 84$, như ở @exr:ara-heights.
:::

::: hint exr:ara-cut-parallelogram
Ở mỗi bước, cạnh trên dịch sang trái 2 đơn vị.
:::

::: solution exr:ara-cut-parallelogram
(a) Các cạnh trên là từ $(5, 1)$ đến $(7, 1)$, rồi từ $(3, 1)$ đến $(5, 1)$, rồi từ $(1, 1)$ đến $(3, 1)$. Cạnh cuối cùng có chung đoạn từ $(1, 1)$ đến $(2, 1)$ với cạnh trên của hình chữ nhật, là đoạn từ $(0, 1)$ đến $(2, 1)$. Vậy chuỗi có ba hình bình hành, và ba bước của Trường hợp 1 dẫn đến hình chữ nhật.

(b) Hình bình hành có cạnh trên từ $(1, 1)$ đến $(3, 1)$ mất đi tam giác có các đỉnh $B$, $(2, 1)$ và $(3, 1)$ ở đầu bên phải. Dịch sang trái 2 đơn vị, tam giác này lấp đầy tam giác có các đỉnh $A$, $(0, 1)$ và $(1, 1)$, và các mảnh tạo thành hình chữ nhật.
:::

::: hint exr:ara-two-squares
Đặt các góc tại $(0, 0)$, $(4, 0)$, $(7, 0)$, sao cho $P = (3, 0)$. Quay mỗi tam giác vuông bị cắt ra một phần tư vòng quanh đỉnh trên của nó.
:::

::: solution exr:ara-two-squares
(a) Tổng diện tích là $9 + 16 = 25$ cm², nên theo @thm:ara-bolyai hai hình vuông tương đương cắt ghép với hình vuông có cạnh 5 cm.

(b) Hình vuông lớn có các góc $(0, 0)$ và $(4, 4)$, hình vuông nhỏ có các góc $(4, 0)$ và $(7, 3)$. Các đường cắt đi từ $P = (3, 0)$ đến $G = (0, 4)$ và đến $K = (7, 3)$, cả hai đều có độ dài 5 theo định lý Pythagore. Chúng cắt ra tam giác vuông $(0, 0)$, $P$, $G$ có các cạnh góc vuông 3 và 4 và tam giác vuông $P$, $(7, 0)$, $K$ có các cạnh góc vuông 4 và 3. Phép quay một phần tư vòng quanh $G$ đưa tam giác thứ nhất đến tam giác $G$, $(4, 4)$, $(4, 7)$, và phép quay một phần tư vòng quanh $K$ đưa tam giác thứ hai đến tam giác $K$, $(4, 3)$, $(4, 7)$. Cùng với mảnh ở giữa, chúng lấp đầy tứ giác $P K (4, 7) G$. Bốn cạnh của nó có độ dài 5, và đường chéo từ $P$ đến $(4, 7)$ có độ dài $\sqrt{50}$, nên các góc của nó tại $K$ và $G$ là góc vuông theo định lý Pythagore đảo (@thm:pyt-converse). Một hình thoi có một góc vuông là một hình vuông.
:::

::: hint exr:ara-shoelace
Tam giác nằm trong hình chữ nhật có các góc $(0, 0)$ và $(x_1, y_2)$. Bỏ đi ba tam giác vuông. Với phần thứ hai, trước hết hãy dịch chuyển tam giác sao cho một đỉnh nằm tại gốc tọa độ.
:::

::: solution exr:ara-shoelace
Ba tam giác vuông nằm ngoài $OPQ$ có các diện tích $\tfrac12 x_1 y_1$, $\tfrac12 x_2 y_2$ và $\tfrac12 (x_1 - x_2)(y_2 - y_1)$. Vậy
$$ \operatorname{area}(OPQ) = x_1 y_2 - \tfrac12 x_1 y_1 - \tfrac12 x_2 y_2 - \tfrac12 (x_1 y_2 - x_1 y_1 - x_2 y_2 + x_2 y_1) = \tfrac12 (x_1 y_2 - x_2 y_1) . $$
Dịch chuyển tam giác theo $(-2, -1)$ cho một tam giác bằng nó (c.c.c) có các đỉnh $(0, 0)$, $(5, 2)$ và $(2, 7)$, thỏa mãn các điều kiện. Diện tích của nó là $\tfrac12 (35 - 4) = 15.5$.
:::
