---
title: Các dấu hiệu nhận biết hình bình hành
source: content/S16-euclidean-geometry/05-parallelograms/02-pgm-tests.md
source_hash: "2d1eab5d"
translator: agent
reviewed_by: ""
---

@thm:pgm-properties bắt đầu từ một hình bình hành và chứng minh các sự kiện về nó. Các mệnh đề đảo của nó bắt đầu từ các sự kiện. Nếu một tứ giác có các cạnh đối bằng nhau thì nó có phải là hình bình hành không? Một mệnh đề đảo như vậy là một dấu hiệu nhận biết: nó cho phép ta chứng minh hai cặp đường thẳng song song từ các sự kiện về độ dài hoặc về góc. Từ @pit:prf-converse-used ta đã biết rằng một mệnh đề đảo cần chứng minh riêng.

::: theorem thm:pgm-tests (Các dấu hiệu nhận biết hình bình hành)
Một tứ giác $ABCD$ là hình bình hành nếu một trong các điều sau đúng:

(a) $ABCD$ lồi, và cả hai cặp cạnh đối bằng nhau: $AB = CD$ và $BC = DA$;

(b) $ABCD$ lồi, và cả hai cặp góc đối bằng nhau: $\angle A = \angle C$ và $\angle B = \angle D$;

(c) hai đường chéo cắt nhau tại trung điểm của mỗi đường: chúng cắt nhau tại một điểm $O$ với $AO = OC$ và $BO = OD$;

(d) $ABCD$ lồi, và có một cặp cạnh đối vừa song song vừa bằng nhau: $AB = CD$ và $AB \parallel DC$.
:::

@fig:pgm-tests cho thấy các tam giác mà chứng minh của (c) và (d) dùng đến.

::: figure fig:pgm-tests {fig=s16-pgm-tests width=0.83}
(a) Dấu hiệu (c): hai đường chéo cắt nhau tại trung điểm của mỗi đường, và hai tam giác $AOB$ và $COD$ bằng nhau. (b) Dấu hiệu (d): một cặp cạnh vừa song song vừa bằng nhau, và đường chéo $AC$ cho hai tam giác bằng nhau.
:::

::: proof
(c) Xem @fig:pgm-tests (a). Hai góc $\angle AOB$ và $\angle COD$ là hai góc đối đỉnh, nên chúng bằng nhau theo @thm:prf-vertical-angles. Với $AO = CO$ và $BO = DO$, trường hợp c.g.c (@def:cgr-axiom-sas) cho $\triangle AOB \cong \triangle COD$. Vậy $\angle OAB = \angle OCD$, tức là $\angle CAB = \angle ACD$. Đoạn thẳng $BD$ cắt đường thẳng $AC$ tại $O$, nên $B$ và $D$ nằm ở hai phía khác nhau của đường thẳng $AC$ theo Tiên đề 3 (a). Vậy $\angle CAB$ và $\angle ACD$ là hai góc so le trong tạo bởi cát tuyến $AC$ với hai đường thẳng $AB$ và $DC$, và chúng bằng nhau. Theo @thm:pll-alternate-parallel, $AB \parallel DC$. Tương tự, hai tam giác $AOD$ và $COB$ bằng nhau, và $AD \parallel BC$.

(a) Theo @lem:pgm-diagonals, $B$ và $D$ nằm ở hai phía khác nhau của đường thẳng $AC$. Theo trường hợp c.c.c (@thm:cgr-sss), với $AB = CD$, $BC = DA$ và cạnh chung $AC$, ta có $\triangle ABC \cong \triangle CDA$. Vậy $\angle BAC = \angle DCA$ và $\angle BCA = \angle DAC$. Đây là hai cặp góc so le trong bằng nhau, nên $AB \parallel DC$ và $BC \parallel AD$ theo @thm:pll-alternate-parallel.

(b) Cho $\angle A = \angle C = \alpha$ và $\angle B = \angle D = \beta$. Các góc của một tứ giác lồi có tổng bằng $360^\circ$ (@thm:pll-polygon-sum), nên $2\alpha + 2\beta = 360^\circ$ và $\alpha + \beta = 180^\circ$. Bây giờ $AB$ là một cát tuyến của hai đường thẳng $AD$ và $BC$, và $C$ và $D$ nằm cùng phía đối với $AB$ theo tính lồi. Vậy $\angle A$ và $\angle B$ là hai góc trong cùng phía có tổng bằng $180^\circ$, và $AD \parallel BC$ theo @cor:pll-corresponding-parallel. Tương tự, $\angle A + \angle D = 180^\circ$ cho $AB \parallel DC$.

(d) Xem @fig:pgm-tests (b). Theo @lem:pgm-diagonals, $B$ và $D$ nằm ở hai phía khác nhau của đường thẳng $AC$, nên $\angle BAC$ và $\angle DCA$ là hai góc so le trong tạo bởi hai đường thẳng song song $AB$ và $DC$. Theo @thm:pll-parallel-alternate, chúng bằng nhau. Với $AB = CD$ và cạnh chung $AC$, trường hợp c.g.c cho $\triangle BAC \cong \triangle DCA$. Vậy $\angle BCA = \angle DAC$, và hai góc so le trong này cho $BC \parallel AD$ theo @thm:pll-alternate-parallel.
:::

Dấu hiệu (c) không cần giả thiết tứ giác lồi, vì giao điểm $O$ đã được cho. Ba dấu hiệu còn lại giả thiết tứ giác lồi, và cái bẫy sau đây cho thấy (a) cần giả thiết đó.

::: pitfall pit:pgm-crossed (Bốn thanh có thể bắt chéo nhau)
Lấy bốn thanh, hai thanh dài 5 và hai thanh dài 3. Nối chúng thành một vòng sao cho hai thanh dài nằm đối nhau, như trong @fig:pgm-crossed (a). Khung $ABCD$ có $AB = CD$ và $BC = DA$, và nó là một hình bình hành. Nhưng cũng bốn thanh đó còn tạo ra khung trong @fig:pgm-crossed (b), ở đó hai cạnh dài $AB$ và $CD$ bắt chéo nhau. Các cạnh đối của nó cũng bằng nhau, nhưng $AB$ và $CD$ không song song, vì chúng cắt nhau. Chứng minh của (a) hỏng ngay ở bước đầu tiên: ở đây $B$ và $D$ nằm cùng phía đối với đường thẳng $AC$, và các góc bằng nhau không phải là góc so le trong. Vậy “các cạnh đối bằng nhau” chỉ là một dấu hiệu nhận biết đối với tứ giác lồi, hoặc đối với tứ giác có đường chéo $AC$ mà $B$ và $D$ nằm ở hai phía khác nhau của nó.
:::

::: figure fig:pgm-crossed {fig=s16-pgm-crossed width=0.75}
Cùng bốn thanh, hai thanh dài 5 và hai thanh dài 3. (a) Một hình bình hành. (b) Một khung bắt chéo với $AB = CD$ và $BC = DA$. Hai cạnh $AB$ và $CD$ bắt chéo nhau, nên nó không phải là hình bình hành.
:::

Các dấu hiệu và các tính chất cùng nhau nói rằng: một tứ giác lồi là hình bình hành khi và chỉ khi các cạnh đối của nó bằng nhau, và khi và chỉ khi các góc đối của nó bằng nhau. Một tứ giác bất kỳ là hình bình hành khi và chỉ khi hai đường chéo của nó cắt nhau tại trung điểm của mỗi đường. Mỗi điều này đều có thể dùng làm định nghĩa của hình bình hành, và có những cuốn sách dùng một trong số đó.

::: example ex:pgm-same-midpoint
Hai đoạn thẳng $AC$ và $BD$, không nằm trên một đường thẳng, có cùng trung điểm $O$. Khi đó $ABCD$ là một hình bình hành, theo dấu hiệu (c). Điều này cho một cách vẽ hình bình hành bằng thước thẳng và compa: vẽ hai đoạn thẳng cắt nhau tại trung điểm của chúng, rồi nối các đầu mút. Nó cũng cho đỉnh thứ tư $D$ của một hình bình hành $ABCD$ từ $A$, $B$ và $C$. Tìm trung điểm $O$ của $AC$, rồi kéo dài $BO$ về phía $O$ thêm một đoạn bằng chính nó.
:::

::: example ex:pgm-points-on-diagonal
Trong hình bình hành $ABCD$, các điểm $E$ và $F$ nằm trên đường chéo $AC$ với $AE = CF$. Ta chứng minh rằng $EBFD$ là một hình bình hành.

Hai đường chéo của $ABCD$ cắt nhau tại $O$, và $AO = OC$ và $BO = OD$ theo @thm:pgm-properties (c). Giả sử $E$ nằm giữa $A$ và $O$. Khi đó $F$ nằm giữa $O$ và $C$, và $OE = AO - AE = CO - CF = OF$. Vậy hai đoạn thẳng $EF$ và $BD$ có cùng trung điểm $O$, và dấu hiệu (c) cho thấy $EBFD$ là một hình bình hành. Nếu $E$ nằm giữa $O$ và $C$, phép trừ tương tự vẫn đúng khi đổi chỗ $E$ và $F$.
:::

::: example ex:pgm-lamp
Một chiếc đèn bàn giữ đầu đèn nằm ngang nhờ một khung bốn thanh. Hai thanh dài bằng nhau được gắn vào cánh tay đèn, và hai thanh khác dài bằng nhau nối các đầu của chúng. Các khớp nối xoay được, nên các góc của khung thay đổi khi cánh tay đèn chuyển động. Khung luôn lồi, và các cạnh đối của nó luôn bằng nhau, nên theo dấu hiệu (a) nó là một hình bình hành ở mọi vị trí. Vậy thanh ở đầu đèn luôn song song với thanh ở đế, và đầu đèn không bị nghiêng. Nhiều cơ cấu gấp dùng cùng ý tưởng này: hộp đồ nghề có các khay trượt ra, một số loại kích ô tô, và chiếc thước vẽ truyền (pantograph) dùng để sao chép hình vẽ.
:::

::: check chk:pgm-tests
1. Trong tứ giác $KLMN$, hai đường chéo cắt nhau tại $X$ với $KX = 4$, $XM = 4$, $LX = 3$ và $XN = 5$. Theo dấu hiệu (c), $KLMN$ có phải là hình bình hành không?
2. Một tứ giác lồi có $\angle A = \angle C = 75^\circ$. Nó có nhất thiết là hình bình hành không?
3. Dấu hiệu nào không cần giả thiết tứ giác lồi, và tại sao?
:::
