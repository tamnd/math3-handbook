---
title: "Tam giác và tiếp tuyến"
source: content/S16-euclidean-geometry/11-constructions/03-cns-triangles-tangents.md
source_hash: "4e016b5f"
translator: agent
reviewed_by: ""
---

## Dựng tam giác từ các yếu tố đã cho

@prop:cns-sss-exists dựng một tam giác từ ba cạnh. Hai bộ yếu tố khác cũng xác định một tam giác, và các trường hợp bằng nhau của Chương 2 và Chương 3 cho biết tam giác dựng được là tam giác duy nhất, nếu không kể các tam giác bằng nó.

::: proposition prop:cns-sas-asa (Dựng tam giác theo c.g.c và g.c.g)
(a) Cho $b, c > 0$ và $0^\circ < \alpha < 180^\circ$. Có một tam giác $ABC$ với $AC = b$, $AB = c$ và $\angle A = \alpha$, và hai tam giác bất kỳ như vậy thì bằng nhau.

(b) Cho $a > 0$, và $\beta, \gamma > 0$ với $\beta + \gamma < 180^\circ$. Có một tam giác $ABC$ với $BC = a$, $\angle B = \beta$ và $\angle C = \gamma$, và hai tam giác bất kỳ như vậy thì bằng nhau.
:::

::: proof
(a) Vẽ một tia $AX$ và dựng góc $\angle XAY = \alpha$, bằng cách áp dụng @prop:cns-copy-angle cho một góc đã cho có số đo $\alpha$. Lấy điểm $B$ trên tia $AX$ với $AB = c$ và điểm $C$ trên tia $AY$ với $AC = b$. Khi đó tam giác $ABC$ có các yếu tố cần có. Hai tam giác như vậy bằng nhau theo trường hợp c.g.c (@def:cgr-axiom-sas).

(b) Vẽ một đoạn thẳng $BC$ có độ dài $a$. Trên một nửa mặt phẳng bờ $BC$, dựng các tia $BX$ và $CY$ với $\angle CBX = \beta$ và $\angle BCY = \gamma$. Đường thẳng $BC$ là một cát tuyến của hai đường thẳng $BX$ và $CY$, và hai góc trong cùng phía ở phía này có tổng $\beta + \gamma < 180^\circ$. Theo tiên đề thứ năm của Euclid (@thm:pll-euclid-fifth), hai đường thẳng cắt nhau tại một điểm $A$ ở phía này. Khi đó tam giác $ABC$ có các yếu tố cần có. Hai tam giác như vậy bằng nhau theo trường hợp g.c.g (@thm:cgr-asa).
:::

Nếu $\beta + \gamma \ge 180^\circ$ thì không có tam giác nào, theo định lý tổng các góc. Bây giờ giả sử các yếu tố đã cho là hai cạnh và một góc không xen giữa hai cạnh đó. Khi đó đường tròn ứng với cạnh thứ ba có thể cắt một đường thẳng tại hai điểm, tại một điểm hoặc không cắt, và số tam giác thay đổi theo đúng cách đó.

::: example ex:cns-ssa (Hai cạnh và một góc không xen giữa)
Dựng tam giác $ABC$ với $\angle A = 30^\circ$, $AB = 10$ và $BC = 7$. Vẽ góc $30^\circ$ tại $A$, và lấy điểm $B$ trên một cạnh của góc với $AB = 10$. Điểm $C$ phải nằm trên cạnh kia, cách $B$ một khoảng bằng 7. Vậy ta vẽ đường tròn tâm $B$ bán kính 7 (@fig:cns-ssa).

Gọi $F$ là chân đường vuông góc kẻ từ $B$ đến cạnh kia. Tam giác $ABF$ có các góc $30^\circ$, $60^\circ$, $90^\circ$ và cạnh huyền bằng 10, nên $BF = 5$ theo @prop:pyt-special. Vì $5 < 7$ nên đường tròn cắt đường thẳng $AF$ tại hai điểm $C_1$ và $C_2$ (@prop:cir-line-distance), với $FC_1 = FC_2 = \sqrt{49 - 25} = \sqrt{24} \approx 4.9$. Ngoài ra $AF = 5\sqrt3 \approx 8.7$, nên cả hai điểm đều nằm trên cạnh của góc, cách $A$ các khoảng $AC_1 \approx 3.8$ và $AC_2 \approx 13.6$. Có hai tam giác $ABC_1$ và $ABC_2$, và chúng không bằng nhau.

Với $BC = 4$ thì không có tam giác nào, vì $4 < 5$. Với $BC = 5$ thì có một tam giác, vuông tại $C$. Với $BC = 12$ thì lại chỉ có một tam giác: giao điểm thứ hai của đường tròn nằm trên tia đối của cạnh góc.
:::

::: figure fig:cns-ssa {fig=s16-cns-ssa width=0.65}
Góc $30^\circ$ tại $A$, với $AB = 10$. Đường tròn tâm $B$ bán kính 7 cắt cạnh kia của góc tại $C_1$ và $C_2$, vì khoảng cách $BF = 5$ nhỏ hơn 7.
:::

Đây là phép dựng hình đứng sau @pit:cgr-ssa của Chương 2: hai cạnh và một góc không xen giữa không phải lúc nào cũng xác định một tam giác.

## Đường tròn đi qua ba điểm

Cho $A$, $B$ và $C$ là ba điểm không thẳng hàng. Theo @prop:cir-three-points, các đường trung trực của $AB$ và $BC$ cắt nhau tại tâm $O$ của đường tròn duy nhất đi qua ba điểm đó. Vậy ta dựng đường tròn này trong ba bước: hai đường trung trực theo @prop:cns-perp-bisector, rồi đường tròn tâm $O$ đi qua $A$. Chương 9 dùng đường tròn này cho mọi tam giác.

## Tiếp tuyến

Tại một điểm $T$ của đường tròn tâm $O$, tiếp tuyến là đường thẳng đi qua $T$ và vuông góc với $OT$ (@thm:cir-tangent-radius). Ta dựng nó bằng @prop:cns-perpendiculars (a). Từ một điểm nằm ngoài đường tròn có hai tiếp tuyến. Chương 8 đã chứng minh rằng chúng bằng nhau, và để lại sự tồn tại của chúng cho chương này.

::: theorem thm:cns-tangents (Các tiếp tuyến kẻ từ một điểm nằm ngoài)
Cho $P$ là một điểm nằm ngoài đường tròn tâm $O$ bán kính $r$, và gọi $M$ là trung điểm của $OP$. Đường tròn đường kính $OP$ cắt đường tròn đã cho tại đúng hai điểm $T_1$ và $T_2$. Các đường thẳng $PT_1$ và $PT_2$ là tiếp tuyến của đường tròn, và chúng là những tiếp tuyến duy nhất đi qua $P$ (@fig:cns-tangents).
:::

::: figure fig:cns-tangents {fig=s16-cns-tangents width=0.6}
Đường tròn đường kính $OP$ (nét đứt) cắt đường tròn đã cho tại $T_1$ và $T_2$. Các góc tại $T_1$ và $T_2$ là góc vuông, nên $PT_1$ và $PT_2$ là các tiếp tuyến kẻ từ $P$.
:::

::: proof
Đường tròn đường kính $OP$ có tâm $M$ và bán kính $\frac12 OP$, và khoảng cách giữa hai tâm là $OM = \frac12 OP$. Đặt $p = OP$, khi đó $p > r$. Ta kiểm tra điều kiện của Tiên đề 8 cho các bán kính $r$ và $\frac12 p$ và khoảng cách $\frac12 p$: $\frac12 p < r + \frac12 p$ đúng, $\frac12 p - r < \frac12 p$ đúng, và $r - \frac12 p < \frac12 p$ đúng vì $r < p$. Theo @prop:cns-two-circles, hai đường tròn có đúng hai điểm chung $T_1$ và $T_2$.

Điểm $T_1$ nằm trên đường tròn đường kính $OP$ và khác $O$ và $P$, nên $\angle O T_1 P = 90^\circ$ theo @cor:cir-semicircle (a). Vậy đường thẳng $P T_1$ vuông góc với bán kính $O T_1$ tại đầu mút của nó, và theo @thm:cir-tangent-radius (a), nó là một tiếp tuyến. Điều tương tự đúng với $T_2$.

Ngược lại, giả sử một tiếp tuyến đi qua $P$ tiếp xúc với đường tròn tại $T$. Theo @thm:cir-tangent-radius (b), $\angle OTP = 90^\circ$, và theo @cor:cir-semicircle (b), $T$ nằm trên đường tròn đường kính $OP$. Vậy $T$ là một điểm chung của hai đường tròn, và $T = T_1$ hoặc $T = T_2$.
:::

Vậy hai tiếp tuyến của @thm:cir-equal-tangents luôn tồn tại, và không có tiếp tuyến nào khác. Theo định lý đó, $PT_1 = PT_2$, và theo định lý Pythagore trong tam giác $O T_1 P$, mỗi đoạn tiếp tuyến có độ dài $\sqrt{OP^2 - r^2}$.

::: check chk:cns-triangles-tangents
1. Dựng một tam giác với $BC = 6$, $\angle B = 100^\circ$ và $\angle C = 85^\circ$. Điều gì không ổn?
2. Trong @ex:cns-ssa, có bao nhiêu tam giác với $BC = 10$?
3. Một điểm $P$ cách tâm của một đường tròn bán kính 5 cm một khoảng 13 cm. Các đoạn tiếp tuyến kẻ từ $P$ dài bao nhiêu?
:::
