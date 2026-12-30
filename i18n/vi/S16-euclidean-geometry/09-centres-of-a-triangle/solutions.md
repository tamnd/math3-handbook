---
title: "Lời giải"
source: content/S16-euclidean-geometry/09-centres-of-a-triangle/solutions.md
source_hash: "28b582d3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ctr-concurrent
1. Một điểm, nếu ba đường thẳng đồng quy, hoặc ba điểm, mỗi điểm ứng với một cặp đường thẳng.
2. Một hình vẽ chỉ cho thấy điểm đó với độ chính xác bằng bề rộng nét bút chì, và chỉ cho tam giác đã vẽ. Ba đường thẳng có thể lệch khỏi một điểm chưa đến 1 mm (@pit:ctr-drawing).
3. $D$ nằm giữa $A$ và $C$, và $E$ nằm giữa $A$ và $B$, nên áp dụng được @lem:ctr-cevians-cross.
4. Từ Tiên đề 3, hai nửa mặt phẳng bờ là một đường thẳng (@def:prf-axiom-plane).
:::

::: answer chk:ctr-circumcentre
1. Cạnh huyền là $\sqrt{25 + 144} = 13$ cm, và theo @prop:ctr-right-triangle bán kính đường tròn ngoại tiếp là 6,5 cm.
2. @prop:cir-three-points, cho bước chứng minh rằng đường trung trực $m$ của $AB$ và đường trung trực $n$ của $BC$ cắt nhau.
3. Ta chứng minh rằng giao điểm $O$ của $m$ và $n$ nằm trên đường trung trực thứ ba. Khi đó đường trung trực thứ ba đi qua $O$, nên nó gặp $m$ và $n$ tại đó.
4. $PA = PC$, vì cả hai đều là bán kính. Theo @thm:iso-perp-bisector, $P$ nằm trên đường trung trực của $AC$.
:::

::: answer chk:ctr-incentre
1. $s = 15$ cm, nên $r = 30 / 15 = 2$ cm.
2. Để dùng @thm:iso-angle-bisector (b) tại $A$, chân các đường vuông góc trên các đường thẳng $AB$ và $AC$ phải nằm trên các cạnh của góc. Với một góc nhỏ hơn $90^\circ$, điều này đúng theo @exr:iso-feet-on-arms. Với một góc tù, chân đường vuông góc kẻ từ một điểm nằm trong góc có thể rơi ra ngoài hai cạnh, và ta cần thêm một lập luận (@rem:iso-feet).
3. $\angle BIC = 90^\circ + 40^\circ = 130^\circ$.
4. Đường tròn ngoại tiếp đi qua các đỉnh. Đường tròn nội tiếp tiếp xúc với các cạnh.
:::

::: answer chk:ctr-centroid
1. $CG = 6$ cm và $GF = 3$ cm.
2. Định lý đường trung bình (@thm:pgm-midpoint) trong tam giác $ABC$.
3. $E$ nằm giữa $A$ và $C$, và $F$ nằm giữa $A$ và $B$, nên áp dụng được @lem:ctr-cevians-cross.
4. $\left(\tfrac{1 + 5 + 3}{3}, \tfrac{2 + 2 + 8}{3}\right) = (3, 4)$.
:::

::: answer chk:ctr-orthocentre
1. Tại $B$: hai cạnh góc vuông $BA$ và $BC$ là hai trong ba đường cao, và chúng gặp nhau tại $B$.
2. Các cạnh đối của hình bình hành $ABA'C$ bằng nhau (@thm:pgm-properties).
3. Không có tính chất nào, chẳng hạn như khoảng cách bằng nhau, mô tả các điểm của một đường cao, nên ta không thể kiểm tra theo cách này rằng một điểm nằm trên đường cao thứ ba.
4. Gọi $D$ là trung điểm của $BC$. Khi đó $AD \perp BC$ và $AD = \sqrt{25 - 9} = 4$ cm. Trọng tâm nằm trên $AD$ với $GD = \tfrac{1}{3} AD = \tfrac{4}{3}$ cm, và đây là khoảng cách từ nó đến $BC$.
:::

::: answer chk:ctr-euler-line
1. $GH = 6$ cm và $OH = 9$ cm.
2. Trường hợp c.g.c (@thm:smr-sas). Các cạnh $GA$ và $GH'$ gấp đôi các cạnh $GD$ và $GO$.
3. Nếu $O$ nằm trên đường thẳng $AD$ thì các tam giác $GAH'$ và $GDO$ không tồn tại: các đỉnh của chúng thẳng hàng.
4. Chúng là một điểm (@ex:ctr-isosceles-centres).
:::

## Bài tập

::: solution exr:ctr-match
(a) Tâm đường tròn ngoại tiếp, nơi các đường trung trực của các cạnh gặp nhau. (b) Tâm đường tròn nội tiếp, nơi các đường phân giác gặp nhau. (c) Trọng tâm, nơi các đường trung tuyến gặp nhau. (d) Trực tâm, nơi các đường cao gặp nhau.
:::

::: solution exr:ctr-right-numbers
(a) $AB = \sqrt{81 + 144} = 15$ cm, và $R = 7.5$ cm theo @prop:ctr-right-triangle.

(b) Tại $C$, như trong @sec:ctr-orthocentre.

(c) Đường trung tuyến kẻ từ $C$ đi đến trung điểm $M$ của $AB$, và $CM = MA = 7.5$ cm. Vậy $CG = \tfrac{2}{3} \cdot 7.5 = 5$ cm.

(d) Diện tích là $\tfrac{1}{2} \cdot 9 \cdot 12 = 54\ \text{cm}^2$ và $s = 18$ cm, nên $r = 3$ cm.
:::

::: solution exr:ctr-median-lengths
(a) $GD = 5$ cm và $AD = 15$ cm. (b) $BG = 5$ cm, nên $BE = 7.5$ cm. (c) $CG = \tfrac{2}{3} \cdot 13.5 = 9$ cm.
:::

::: solution exr:ctr-inradius-numbers
(a) Tam giác có một góc vuông, vì $25 + 144 = 169$. Diện tích của nó là $\tfrac{1}{2} \cdot 5 \cdot 12 = 30\ \text{cm}^2$ và $s = 15$ cm, nên $r = 2$ cm.

(b) $s = 21$ cm, nên $r = 84 / 21 = 4$ cm.

(c) $s = 9$ cm, nên $r = 9\sqrt{3} / 9 = \sqrt{3} \approx 1.73$ cm.
:::

::: solution exr:ctr-draw
Một hình vẽ cẩn thận cho $OG \approx 0.7$ cm và $GH \approx 1.4$ cm, nên $GH : OG \approx 2$. Các giá trị chính xác là $OG \approx 0.715$ cm và $GH \approx 1.430$ cm. Tam giác này nhọn, vì $8^2 < 6^2 + 7^2$, nên cả ba điểm đều nằm bên trong nó.
:::

::: solution exr:ctr-folds
(a) Nếp gấp là đường trung trực của $AB$: phép gấp đặt $A$ lên $B$, nên mỗi điểm của nếp gấp cách đều $A$ và $B$. Ba nếp gấp gặp nhau tại tâm đường tròn ngoại tiếp.

(b) Nếp gấp là đường phân giác của $\angle A$, vì phép gấp đặt cạnh này của góc lên cạnh kia. Ba nếp gấp gặp nhau tại tâm đường tròn nội tiếp.

(c) Trước hết, tìm trung điểm của mỗi cạnh bằng cách gấp đầu mút này lên đầu mút kia. Sau đó gấp một đường đi qua mỗi đỉnh và trung điểm của cạnh đối diện. Ba nếp gấp gặp nhau tại trọng tâm.
:::

::: solution exr:ctr-euler-coordinates
(a) $G = \left(\tfrac{0 + 8 + 2}{3}, \tfrac{0 + 0 + 6}{3}\right) = \left(\tfrac{10}{3}, 2\right)$.

(b) Đường trung trực của $AB$ là đường thẳng $x = 4$. Trung điểm của $AC$ là $(1, 3)$, và $AC$ có hệ số góc 3, nên đường trung trực của nó là $y - 3 = -\tfrac{1}{3}(x - 1)$. Tại $x = 4$ ta được $y = 2$, nên $O = (4, 2)$.

(c) Đường cao kẻ từ $C$ là đường thẳng $x = 2$. Cạnh $BC$ có hệ số góc $\tfrac{6 - 0}{2 - 8} = -1$, nên đường cao kẻ từ $A$ có hệ số góc 1 và là đường thẳng $y = x$. Vậy $H = (2, 2)$.

(d) Ba điểm nằm trên đường thẳng $y = 2$. $GH = \tfrac{10}{3} - 2 = \tfrac{4}{3}$ và $OG = 4 - \tfrac{10}{3} = \tfrac{2}{3}$, nên $GH = 2\,OG$, và $G$ nằm giữa $H$ và $O$.
:::

::: solution exr:ctr-collinear
Trung điểm của $AB$ và trung điểm của $BC$ là hai điểm khác nhau, vì $A \ne C$. Các đường trung trực của $AB$ và $BC$ đều vuông góc với $\ell$, và chúng đi qua hai điểm khác nhau của $\ell$, nên chúng là hai đường thẳng khác nhau. Theo @cor:pll-corresponding-parallel chúng song song, nên chúng không có điểm chung. Tâm của một đường tròn đi qua $A$, $B$, $C$ sẽ cách đều ba điểm này, nên theo @thm:iso-perp-bisector nó sẽ nằm trên cả hai đường trung trực. Vậy không có đường tròn nào như thế.
:::

::: solution exr:ctr-right-converse
$OA = OC$, nên $\angle OCA = \angle OAC = \angle A$ theo định lý về góc ở đáy (@thm:cgr-base-angles). Tương tự, $\angle OCB = \angle B$. Điểm $O$ nằm giữa $A$ và $B$, nên nó nằm trong $\angle ACB$, và $\angle C = \angle OCA + \angle OCB = \angle A + \angle B$ theo Tiên đề 4. Kết hợp với tổng các góc, $180^\circ = \angle A + \angle B + \angle C = 2 \angle C$, nên $\angle C = 90^\circ$.
:::

::: solution exr:ctr-six-triangles
Các tam giác $GBD$ và $GDC$ có hai đáy bằng nhau $BD = DC$ trên đường thẳng $BC$ và có cùng chiều cao, là khoảng cách từ $G$ đến $BC$. Vậy diện tích của chúng bằng nhau; gọi mỗi diện tích là $x$. Lập luận tương tự cho hai tam giác có diện tích $y$ ở $E$ và hai tam giác có diện tích $z$ ở $F$. Các tam giác $ABD$ và $ADC$ cũng có hai đáy bằng nhau và cùng chiều cao, nên $\operatorname{area}(ABD) = \operatorname{area}(ADC)$, tức là $2z + x = 2y + x$, và $y = z$. Tương tự, các đường trung tuyến $BE$ và $CF$ cho $x = z$ và $x = y$. Vậy cả sáu diện tích bằng nhau, mỗi diện tích bằng một phần sáu diện tích của $ABC$.
:::

::: solution exr:ctr-median-strips
Trong tam giác $ABD$, đoạn $PR$ song song với $BD$. Theo @cor:smr-intercept-third, $PR / BD = AR / AD$. Trong tam giác $ADC$, đoạn $RQ$ song song với $DC$, nên $RQ / DC = AR / AD$. Vì $BD = DC$ nên ta được $PR = RQ$.
:::

::: solution exr:ctr-centroid-mean
Trung điểm của $BC$ là $D = \left(\tfrac{1}{2}(x_2 + x_3), \tfrac{1}{2}(y_2 + y_3)\right)$. Điểm nằm ở hai phần ba quãng đường từ $A$ đến $D$ có hoành độ
$$ x_1 + \tfrac{2}{3} \left(\tfrac{1}{2}(x_2 + x_3) - x_1\right) = \tfrac{1}{3} x_1 + \tfrac{1}{3}(x_2 + x_3) , $$
và tung độ được tính theo cách tương tự.
:::

::: solution exr:ctr-obtuse-h
Điểm $P$ không phải là $C$: nếu không thì $\angle ACB = 90^\circ$. Giả sử $P$ nằm trên tia $CB$. Khi đó $\angle ACP = \angle ACB$ là góc tù, và tam giác $ACP$ có một góc vuông tại $P$ và một góc tù tại $C$. Theo @cor:pll-one-obtuse, điều này không thể xảy ra. Vậy $P$ nằm trên tia đối của tia $CB$.
:::

::: solution exr:ctr-incentre-euler
Theo @ex:ctr-isosceles-centres, bốn tâm nằm trên đường thẳng $AD$, trong đó $D$ là trung điểm của $BC$. Tam giác không đều, nên $O \ne G$ theo @thm:ctr-euler-line, và đường thẳng Euler là đường thẳng $OG$, tức là $AD$. Vậy $I$ nằm trên nó.
:::

::: solution exr:ctr-student-gap
Phần (b) cần chân các đường vuông góc kẻ từ $I$ đến các đường thẳng $AB$ và $AC$ nằm trên các tia $AB$ và $AC$ và khác $A$. Với một góc tù, một điểm nằm trong góc có thể không thỏa mãn điều này: khi điểm ở gần một cạnh của góc, chân đường vuông góc kẻ đến đường thẳng kia rơi vào tia đối. Với góc $120^\circ$, điều này xảy ra khi góc giữa tia đi tới điểm đó và một cạnh lớn hơn $90^\circ$. Khi đó chứng minh của phần (b) không dùng được. Kết luận của bạn học sinh vẫn đúng, vì @rem:iso-feet cho thấy một điểm như vậy không cách đều hai đường thẳng. Nhưng bạn ấy phải nêu lập luận này. Bài viết đặt tên các đỉnh sao cho $\angle A$ là góc nhọn, và chỉ dùng phần (b) tại đỉnh đó. Tại hai đỉnh còn lại, bài viết dùng phần (a), là phần không có điều kiện như vậy.
:::

::: solution exr:ctr-circumcentre-position
Góc $\angle AOB$ là một góc của tam giác $OAB$, nên $\angle AOB < 180^\circ$. Các điểm $C$ và $O$ không nằm trên đường thẳng $AB$, nên chúng nằm cùng phía hoặc khác phía đối với đường thẳng đó. Nếu chúng nằm cùng phía thì $\angle C = \tfrac{1}{2} \angle AOB < 90^\circ$ theo @thm:cir-inscribed (a). Nếu chúng nằm khác phía thì $\angle C = 180^\circ - \tfrac{1}{2} \angle AOB > 90^\circ$ theo @thm:cir-inscribed (b). Vậy $\angle C < 90^\circ$ loại trừ trường hợp thứ hai, và $\angle C > 90^\circ$ loại trừ trường hợp thứ nhất.

Bây giờ giả sử tam giác nhọn. Nếu $O$ nằm trên đường thẳng $AB$ thì nó nằm trên $AB$ và trên đường trung trực của $AB$, nên nó là trung điểm của $AB$. Khi đó $AB$ là một đường kính của đường tròn ngoại tiếp, và $\angle C = 90^\circ$ theo @cor:cir-semicircle (a), điều này sai. Vậy $O$ không nằm trên đường thẳng $AB$, và theo phần đầu, $O$ nằm cùng phía với $C$ đối với $AB$. Tương tự, $O$ nằm cùng phía với $A$ đối với $BC$ và cùng phía với $B$ đối với $CA$. Vậy $O$ nằm bên trong tam giác.
:::

::: solution exr:ctr-centroid-parallelogram
Theo định lý đường trung bình trong tam giác $ABC$, $FE \parallel BC$ và $FE = \tfrac{1}{2} BC$. Trong tam giác $GBC$, $PQ \parallel BC$ và $PQ = \tfrac{1}{2} BC$. Vậy $FE = PQ$, và $FE \parallel PQ$ theo @cor:pll-transitive. Theo @thm:pgm-tests (d), $FPQE$ là một hình bình hành. Các đường chéo $PE$ và $FQ$ của nó nằm trên các đường thẳng $BE$ và $CF$, nên chúng gặp nhau tại $G$, và chúng cắt nhau tại trung điểm của mỗi đường (@thm:pgm-properties). Vậy $GE = GP = PB$, và $BG = 2\,GE$. Tương tự, $CG = 2\,GF$.
:::

::: solution exr:ctr-orthocentre-swap
Tam giác nhọn, nên $H$ nằm bên trong nó và không nằm trên một cạnh nào. Trong tam giác $HBC$, đường cao kẻ từ $H$ là đường thẳng đi qua $H$ và vuông góc với $BC$, tức là đường thẳng $AH$; nó đi qua $A$. Đường cao kẻ từ $B$ vuông góc với $HC$. Đường thẳng $HC$ là đường cao của $ABC$ kẻ từ $C$, nên nó vuông góc với $AB$, và đường thẳng đi qua $B$ vuông góc với $HC$ là đường thẳng $BA$. Nó đi qua $A$. Tương tự, đường cao kẻ từ $C$ là đường thẳng $CA$. Vậy $A$ là trực tâm của $HBC$. Tương tự, $B$ là trực tâm của $HCA$, và $C$ là trực tâm của $HAB$.
:::

::: solution exr:ctr-equal-centres
Gọi $D$ là trung điểm của $BC$. Trong mỗi trường hợp, ta chứng minh $AB = AC$. Lập luận tương tự tại các đỉnh khác cho $BA = BC$, nên tam giác là tam giác đều.

(a) Đường thẳng $AG$ là đường thẳng chứa đường trung tuyến $AD$, và đường thẳng $AH$ là đường cao kẻ từ $A$. Nếu $G = H$ thì chúng là cùng một đường thẳng, nên $AD \perp BC$. Các tam giác $ADB$ và $ADC$ bằng nhau theo trường hợp c.g.c, và $AB = AC$.

(b) Nếu $O = H$ và $O \ne D$ thì đường thẳng $OD$ là đường trung trực của $BC$ và cũng là đường thẳng đi qua $O$ vuông góc với $BC$, tức là đường cao kẻ từ $A$. Vậy $A$ nằm trên đường trung trực của $BC$, và $AB = AC$. Nếu $O = D$ thì góc tại $A$ là góc vuông (@exr:ctr-right-converse), nên $H = A \ne D = O$, điều này sai.

(c) Nếu $I = G$ thì đường phân giác của $\angle A$ đi qua $G$, nên nó cắt $BC$ tại $D$. Theo định lý đường phân giác ở Chương 6 (@thm:smr-angle-bisector), $AB / AC = BD / DC = 1$.
:::

::: solution exr:ctr-tangent-lengths
(a) Các tam giác $AYI$ và $AZI$ vuông tại $Y$ và $Z$, có chung cạnh huyền $AI$ và $IY = IZ$. Theo trường hợp cạnh huyền-cạnh góc vuông (@thm:iso-rhs), chúng bằng nhau, nên $AY = AZ$. Hai đẳng thức còn lại được suy ra theo cách tương tự.

(b) Đặt $x = AY = AZ$, $y = BZ = BX$ và $z = CX = CY$. Các điểm $X$, $Y$, $Z$ nằm trên các cạnh, nên $x + y = c$, $y + z = a$ và $z + x = b$. Cộng lại ta được $x + y + z = s$, nên $x = s - a$, $y = s - b$ và $z = s - c$. Vậy $BX = s - b$ và $CX = s - c$.

(c) Với $a = 5$, $b = 12$, $c = 13$ và $s = 15$: $AY = AZ = 10$, $BZ = BX = 3$ và $CX = CY = 2$. Mỗi cạnh bằng tổng hai phần của nó: $5 = 3 + 2$, $12 = 10 + 2$, $13 = 10 + 3$.
:::

::: solution exr:ctr-largest-circle
Điểm $P$ chia tam giác thành các tam giác $PBC$, $PCA$ và $PAB$, với các chiều cao $d_a$, $d_b$, $d_c$ ứng với các đáy $a$, $b$, $c$. Cộng các diện tích của chúng ta được $\operatorname{area}(ABC) = \tfrac{1}{2}(a\, d_a + b\, d_b + c\, d_c)$. Nếu đường tròn nằm bên trong tam giác thì $d_a \ge \rho$. Thật vậy, nếu không thì chân đường vuông góc kẻ từ $P$ đến $BC$ nằm bên trong đường tròn. Khi đó điểm của đường tròn trên tia đi từ $P$ qua chân này nằm ở phía bên kia đường thẳng $BC$, tức là nằm ngoài tam giác. Tương tự, $d_b \ge \rho$ và $d_c \ge \rho$. Vậy $2 \operatorname{area}(ABC) \ge \rho\,(a + b + c) = 2 \rho s$. Vì $\operatorname{area}(ABC) = r s$ nên ta được $\rho \le r$.
:::

::: hint exr:ctr-nine-point
Trong (a), $FL$ song song với $AH$, mà $AH$ vuông góc với $BC$. Trong (e), $AK = \tfrac{1}{2} AH = OD$.
:::

::: solution exr:ctr-nine-point
(a) Theo định lý đường trung bình trong các tam giác $ABC$ và $HBC$, các đường thẳng $FE$ và $LM$ song song với $BC$, nên $FE \parallel LM$. Trong các tam giác $ABH$ và $CAH$, các đường thẳng $FL$ và $EM$ song song với $AH$, nên $FL \parallel EM$. Vậy $FEML$ là một hình bình hành. Đường thẳng $AH$ vuông góc với $BC$, nên theo @cor:pll-perp-to-parallel mỗi đường thẳng $FL$ và $EM$ vuông góc với mỗi đường thẳng $FE$ và $LM$. Bốn góc đều là góc vuông, và $FEML$ là một hình chữ nhật.

(b) Trong các tam giác $ABC$ và $AHC$, các đường thẳng $FD$ và $KM$ song song với $AC$. Trong các tam giác $ABH$ và $CBH$, các đường thẳng $FK$ và $DM$ song song với $BH$, mà $BH$ vuông góc với $AC$. Như trong (a), $DFKM$ là một hình chữ nhật.

(c) Hai đường chéo của một hình chữ nhật bằng nhau và cắt nhau tại trung điểm của mỗi đường, nên bốn đỉnh cách trung điểm $N$ của $FM$ một khoảng $\tfrac{1}{2} FM$. Cả hai hình chữ nhật đều có đường chéo $FM$, nên cả sáu điểm nằm trên đường tròn tâm $N$ bán kính $\tfrac{1}{2} FM$. Đường chéo còn lại $DK$ của hình chữ nhật thứ hai cũng có trung điểm $N$, nên nó là một đường kính.

(d) Nếu $P$ là $D$ hoặc $K$ thì nó nằm trên đường tròn theo (c). Nếu không, $P$ nằm trên đường thẳng $AH$, đường thẳng này vuông góc với $BC$, nên tam giác $KPD$ vuông tại $P$. Theo @prop:ctr-right-triangle, trung điểm $N$ của cạnh huyền $DK$ thỏa mãn $NP = ND$. Vậy $P$ nằm trên đường tròn.

(e) $AK = \tfrac{1}{2} AH = OD$ và $AK \parallel OD$. Trong chứng minh của @thm:ctr-euler-line, $H$ và $O$ nằm khác phía đối với đường thẳng $AD$, và $K$ nằm cùng phía với $H$. Vậy $AKDO$ là một tứ giác lồi có một cặp cạnh đối song song và bằng nhau, nên nó là một hình bình hành theo @thm:pgm-tests (d). Do đó $KD = AO = R$, và bán kính là $\tfrac{1}{2} KD = \tfrac{1}{2} R$. Tương tự, $KH = OD$ và $KH \parallel OD$, nên $KHDO$ là một hình bình hành. Hai đường chéo $KD$ và $HO$ của nó cắt nhau tại trung điểm của mỗi đường, nên trung điểm $N$ của $KD$ là trung điểm của $OH$.
:::
