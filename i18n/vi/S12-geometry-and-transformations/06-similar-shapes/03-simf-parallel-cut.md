---
title: Một đường thẳng song song với một cạnh
source: content/S12-geometry-and-transformations/06-similar-shapes/03-simf-parallel-cut.md
source_hash: "574cef40"
translator: agent
reviewed_by: ""
---

Mục này chứng minh sự kiện cơ bản của phép vị tự, @prop:simf-basic. Bước chính là một sự kiện về một tam giác và một đường thẳng, và chứng minh của nó dùng diện tích. Euclid đã chứng minh nó theo cùng cách này, trong Quyển VI của bộ *Cơ sở*.

## Đường cắt song song

@fig:simf-cut cho thấy một tam giác $ABC$ và một đường thẳng song song với cạnh $BC$. Đường thẳng này cắt cạnh $AB$ tại $D$ và cạnh $AC$ tại $E$.

::: figure fig:simf-cut {fig=s12-simf-cut width=0.5}
Đoạn thẳng $DE$ song song với cạnh $BC$. Các mũi tên đánh dấu hai đoạn thẳng song song. Ở đây $D$ và $E$ nằm ở vị trí 0.6 của quãng đường từ $A$ đến $B$ và từ $A$ đến $C$.
:::

::: theorem thm:simf-parallel-cut (Đường cắt song song)
Trong tam giác $ABC$, cho $D$ là một điểm nằm giữa $A$ và $B$, và cho $E$ là một điểm nằm giữa $A$ và $C$. Nếu $DE$ song song với $BC$, thì
$$
\frac{AD}{AB} = \frac{AE}{AC}.
$$
:::

Chứng minh so sánh diện tích của bốn tam giác. Nó dùng quy tắc của S7 cho diện tích của một tam giác: nửa tích của đáy và chiều cao (@prop:cutm-triangle). Hai tam giác có cùng chiều cao thì có diện tích theo tỉ số của các đáy. Bước thứ nhất là bước trong @fig:simf-areas.

::: figure fig:simf-areas {fig=s12-simf-areas width=0.85}
(a) Tam giác $DBE$ và chiều cao của nó từ $B$ đến đường thẳng $DE$. (b) Tam giác $DCE$ và chiều cao của nó từ $C$ đến đường thẳng $DE$. Hai tam giác có đáy $DE$ và cùng chiều cao, vì $BC$ song song với $DE$.
:::

::: proof
Bước 1. Các tam giác $DBE$ và $DCE$ có cùng diện tích. Chúng có cùng đáy $DE$. Gọi $H$ và $K$ là chân các đường vuông góc kẻ từ $B$ và từ $C$ đến đường thẳng $DE$. Các đường thẳng $BH$ và $CK$ đều vuông góc với $DE$, nên chúng song song, theo @cor:apl-two-perpendiculars. Đường thẳng $HK$ là đường thẳng $DE$, song song với $BC$. Vậy $BHKC$ là một hình bình hành, và $BH = CK$ theo @thm:cng-parallelogram. Hai chiều cao bằng nhau.

Bước 2. Đoạn thẳng $ED$ chia tam giác $ABE$ thành các tam giác $ADE$ và $DBE$. Đoạn thẳng $DE$ chia tam giác $ACD$ thành các tam giác $ADE$ và $DCE$. Theo Bước 1, các tam giác $ABE$ và $ACD$ có cùng diện tích.

Bước 3. Các tam giác $ADE$ và $ABE$ có các đáy $AD$ và $AB$ trên một đường thẳng, và cùng chiều cao từ $E$ đến đường thẳng này. Vậy
$$
\frac{\text{area of } ADE}{\text{area of } ABE} = \frac{AD}{AB}.
$$
Tương tự, $ADE$ và $ACD$ có các đáy $AE$ và $AC$ trên một đường thẳng, và cùng chiều cao từ $D$:
$$
\frac{\text{area of } ADE}{\text{area of } ACD} = \frac{AE}{AC}.
$$
Hai vế trái bằng nhau, theo Bước 2. Vậy $AD \div AB = AE \div AC$.
:::

Mệnh đề đảo cũng đúng. Nếu một đường thẳng cắt hai cạnh theo cùng một tỉ số, thì nó song song với cạnh thứ ba.

::: proposition prop:simf-converse (Mệnh đề đảo của đường cắt song song)
Trong tam giác $ABC$, cho $D$ là một điểm nằm giữa $A$ và $B$, và $E$ là một điểm nằm giữa $A$ và $C$. Nếu $AD \div AB = AE \div AC$, thì $DE$ song song với $BC$.
:::

::: proof
Theo @thm:apl-one-parallel, có một đường thẳng qua $D$ song song với $BC$. Đường thẳng này đi vào tam giác tại $D$, và nó không thể gặp $BC$, nên nó ra khỏi tam giác qua cạnh $AC$, tại một điểm $E'$. Theo @thm:simf-parallel-cut, $AE' \div AC = AD \div AB$, và số này bằng $AE \div AC$. Vậy $AE' = AE$. Các điểm $E$ và $E'$ nằm trên đoạn thẳng $AC$ và cách $A$ cùng một khoảng, nên $E' = E$. Đường thẳng song song qua $D$ đi qua $E$.
:::

## Cạnh thứ ba

Đường cắt song song cho tỉ số trên hai cạnh. Cạnh thứ ba có cùng tỉ số. @fig:simf-third-side cho thấy đường thẳng phụ của chứng minh.

::: figure fig:simf-third-side {fig=s12-simf-third-side width=0.5}
Đường thẳng qua $E$ song song với $AB$ gặp $BC$ tại $F$. Tứ giác $DBFE$ là một hình bình hành, nên $DE = BF$.
:::

::: corollary cor:simf-third-side (Cạnh thứ ba)
Trong @thm:simf-parallel-cut,
$$
\frac{AD}{AB} = \frac{AE}{AC} = \frac{DE}{BC}.
$$
:::

::: proof
Đường thẳng qua $E$ song song với $AB$ không thể gặp cạnh $AB$, nên nó ra khỏi tam giác qua cạnh $BC$, tại một điểm $F$. Áp dụng @thm:simf-parallel-cut cho tam giác $CAB$, với đường thẳng $EF$ song song với $AB$:
$$
\frac{CF}{CB} = \frac{CE}{CA}.
$$
Khi đó $BF \div BC = 1 - CF \div CB = 1 - CE \div CA = AE \div AC$. Trong $DBFE$, cạnh $DB$ song song với $FE$, và $DE$ song song với $BF$. Vậy $DBFE$ là một hình bình hành, và $DE = BF$ theo @thm:cng-parallelogram. Vậy $DE \div BC = BF \div BC = AE \div AC$.
:::

Vậy tam giác $ADE$ là ảnh của $ABC$ qua phép vị tự từ $A$ với hệ số phóng $k = AD \div AB$. Mỗi cạnh của $ADE$ bằng $k$ lần cạnh tương ứng của $ABC$.

::: example ex:simf-cut-numbers (Tìm các độ dài còn thiếu)
Trong tam giác $ABC$, đoạn thẳng $DE$ song song với $BC$, với $D$ trên $AB$ và $E$ trên $AC$. Ngoài ra $AD = 3$ cm, $DB = 2$ cm, $AC = 10$ cm và $BC = 8$ cm. Tìm $AE$ và $DE$.

Bước 1. $AB = 3 + 2 = 5$ cm, nên $AD \div AB = 3 \div 5 = 0.6$.

Bước 2. Theo @thm:simf-parallel-cut, $AE = 0.6 \times 10 = 6$ cm.

Bước 3. Theo @cor:simf-third-side, $DE = 0.6 \times 8 = 4.8$ cm.
:::

## Chứng minh sự kiện cơ bản

Bây giờ ta chứng minh @prop:simf-basic, qua ba bước. Cho phép vị tự có tâm $O$ và hệ số phóng $k$. Khi $k = 1$ không có gì di chuyển, nên cho $k$ khác 1.

Bước 1. Độ dài và các đường song song. Cho $A$ và $B$ đi tới $A'$ và $B'$. Trước hết cho $O$, $A$ và $B$ không nằm trên một đường thẳng, và cho $k$ lớn hơn 1. Khi đó $A$ nằm giữa $O$ và $A'$, và $B$ nằm giữa $O$ và $B'$, với
$$
\frac{OA}{OA'} = \frac{OB}{OB'} = \frac{1}{k}.
$$
Trong tam giác $OA'B'$, @prop:simf-converse cho thấy $AB$ song song với $A'B'$, và @cor:simf-third-side cho $AB \div A'B' = 1 \div k$. Vậy $A'B' = k \times AB$. Khi $k$ nhỏ hơn 1, các điểm $A'$ và $B'$ nằm giữa $O$ và $A$, $B$, và các bước tương tự trong tam giác $OAB$ cho $A'B' \div AB = k$.

Nếu $O$, $A$ và $B$ nằm trên một đường thẳng, thì $A'$ và $B'$ cũng nằm trên đường thẳng đó. Khi $A$ và $B$ nằm trên cùng một tia từ $O$, với $A$ gần hơn, thì $A'B' = OB' - OA' = k \times OB - k \times OA = k \times AB$. Khi chúng nằm trên hai tia đối nhau, thì $A'B' = OA' + OB' = k \times AB$.

Bước 2. Quy tắc trên lưới tọa độ. Ta chứng minh @prop:simf-origin. Cho $P = (x, y)$. Nếu $P$ nằm trên trục $x$, thì $P'$ nằm trên cùng nửa trục đó, cách $O$ xa gấp $k$ lần, nên $P' = (kx, 0)$. Các điểm trên trục $y$ cũng làm tương tự. Nếu không, đặt $X = (x, 0)$, để $XP$ là một đoạn thẳng đứng. Phép vị tự đưa $X$ tới $X' = (kx, 0)$. Theo Bước 1, $X'P'$ song song với $XP$, nên nó cũng thẳng đứng, và $X'P' = k \times XP$. Điểm $P'$ nằm trên tia $OP$, cùng phía với $P$ đối với trục $x$. Vậy $P' = (kx, ky)$.

Bước 2 chỉ dùng Bước 1. Vậy từ bây giờ ta có thể dùng @prop:simf-origin, @prop:simf-any-centre và @prop:simf-two-centres.

Bước 3. Đoạn thẳng và góc. Theo @prop:simf-two-centres, phép vị tự từ $O$ là phép vị tự từ $A$ với cùng $k$, theo sau là một phép trượt. Phép vị tự từ $A$ đưa mỗi điểm $X$ của đoạn thẳng $AB$ tới điểm của tia $AB$ cách $A$ một khoảng $k \times AX$. Vậy nó đưa đoạn thẳng $AB$ chồng khít lên đoạn thẳng $AB_1$ với $AB_1 = k \times AB$. Phép trượt đưa đoạn thẳng này chồng khít lên một đoạn thẳng, theo @thm:mov-line. Vậy ảnh của đoạn thẳng $AB$ là đoạn thẳng $A'B'$.

Với một góc $ABC$, hãy dùng tâm $B$ theo cách tương tự. Phép vị tự từ $B$ đưa tia $BA$ tới chính nó và tia $BC$ tới chính nó, nên nó giữ nguyên góc $ABC$. Phép trượt giữ nguyên mọi góc, theo @prop:mov-basic. Vậy phép vị tự từ $O$ giữ nguyên góc $ABC$. Chứng minh hoàn tất.

::: check chk:simf-parallel-cut
1. Trong tam giác $ABC$, $DE$ song song với $BC$, với $D$ trên $AB$ và $E$ trên $AC$. Ngoài ra $AD = 2$, $AB = 6$ và $AC = 9$. Tìm $AE$.
2. Trong cùng tam giác đó, $BC = 12$. Tìm $DE$.
3. Vì sao các tam giác $DBE$ và $DCE$ trong chứng minh của @thm:simf-parallel-cut có cùng diện tích?
:::
