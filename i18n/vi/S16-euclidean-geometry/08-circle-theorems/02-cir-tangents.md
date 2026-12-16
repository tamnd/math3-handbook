---
title: "Tiếp tuyến"
source: content/S16-euclidean-geometry/08-circle-theorems/02-cir-tangents.md
source_hash: "19da5f45"
translator: agent
reviewed_by: ""
---

Theo @cor:cir-line-twice, một đường thẳng cắt một đường tròn tại hai điểm, tại một điểm, hoặc không cắt. Ba trường hợp này có tên gọi riêng.

::: definition def:cir-tangent (Cát tuyến và tiếp tuyến)
Một đường thẳng cắt một đường tròn tại hai điểm là một **cát tuyến** của đường tròn. Một đường thẳng có đúng một điểm chung với một đường tròn là một **tiếp tuyến của đường tròn**. Điểm chung đó là tiếp điểm, và ta nói đường thẳng tiếp xúc với đường tròn tại đó.
:::

Một bánh xe trên mặt đường phẳng cho ta hình ảnh của một tiếp tuyến: mặt đường tiếp xúc với bánh xe tại một điểm, ngay dưới trục bánh. Mặt đường vuông góc với nan hoa hướng xuống. Định lý đầu tiên nói rằng điều này luôn xảy ra.

::: theorem thm:cir-tangent-radius (Tiếp tuyến vuông góc với bán kính)
Cho $P$ là một điểm của đường tròn tâm $O$, và $\ell$ là một đường thẳng đi qua $P$.

(a) Nếu $\ell \perp OP$ thì $\ell$ là tiếp tuyến của đường tròn tại $P$.

(b) Nếu $\ell$ là tiếp tuyến của đường tròn tại $P$ thì $\ell \perp OP$.
:::

@fig:cir-tangent cho thấy hai phần của định lý.

::: figure fig:cir-tangent {fig=s16-cir-tangent width=0.85}
(a) Đường thẳng $\ell$ vuông góc với $OP$. Mọi điểm $Q$ khác của $\ell$ đều có $OQ > OP$, nên nó nằm bên ngoài đường tròn. (b) Đường thẳng $\ell$ không vuông góc với $OP$. Điểm $Q$ với $FQ = FP$ là điểm thứ hai của $\ell$ nằm trên đường tròn.
:::

::: proof
(a) Ở đây $P$ là chân đường vuông góc kẻ từ $O$ đến $\ell$ (@fig:cir-tangent (a)). Với mỗi điểm $Q \ne P$ của $\ell$, @thm:iso-shortest cho $OQ > OP = r$. Vậy $Q$ nằm bên ngoài đường tròn, và $\ell$ chỉ cắt đường tròn tại $P$.

(b) Ta chứng minh mệnh đề phản đảo: nếu $\ell$ không vuông góc với $OP$ thì $\ell$ cắt đường tròn tại một điểm thứ hai. Nếu $\ell$ đi qua $O$ thì theo tiên đề thước thẳng, tia đối của tia $OP$ có một điểm $Q$ với $OQ = r$, và $Q$ là điểm thứ hai của $\ell$ nằm trên đường tròn. Nếu $\ell$ không đi qua $O$, gọi $F$ là chân đường vuông góc kẻ từ $O$ đến $\ell$ (@fig:cir-tangent (b)). Khi đó $F \ne P$, vì $\ell$ không vuông góc với $OP$. Theo tiên đề thước thẳng, có một điểm $Q$ của $\ell$ sao cho $F$ nằm giữa $P$ và $Q$ và $FQ = FP$. Hai tam giác $OFP$ và $OFQ$ có cạnh chung $OF$, các góc vuông tại $F$, và $FP = FQ$. Theo c.g.c chúng bằng nhau, nên $OQ = OP = r$. Vậy $Q \ne P$ nằm trên đường tròn.
:::

Theo @thm:prf-perpendicular-unique, có đúng một đường thẳng qua $P$ vuông góc với $OP$, nên tại mỗi điểm của đường tròn có đúng một tiếp tuyến. Chứng minh của (a) còn cho thấy mọi điểm của tiếp tuyến khác $P$ đều nằm bên ngoài đường tròn. Nhận xét tiếp theo cho biết đường tròn nằm về phía nào của tiếp tuyến.

::: remark rem:cir-one-side (Đường tròn nằm về một phía của mỗi tiếp tuyến)
Cho $\ell$ là tiếp tuyến tại $P$. Mỗi điểm $Q \ne P$ của đường tròn nằm cùng phía với tâm $O$ đối với $\ell$. Thật vậy, mỗi điểm $X \ne Q$ của đoạn thẳng $OQ$ có $OX < OQ = r$, nên nó nằm bên trong đường tròn và không nằm trên $\ell$. Điểm $Q$ cũng không nằm trên $\ell$, vì $Q \ne P$. Vậy đoạn thẳng $OQ$ không cắt $\ell$, và theo Tiên đề 3 (b), $Q$ nằm cùng phía với $O$.
:::

## Khoảng cách từ tâm

Một đường thẳng là cát tuyến hay tiếp tuyến chỉ phụ thuộc vào khoảng cách từ tâm đến nó (@def:iso-distance-to-line).

::: proposition prop:cir-line-distance (Một đường thẳng và một đường tròn)
Gọi $d$ là khoảng cách từ tâm $O$ đến đường thẳng $\ell$.

(a) Nếu $d > r$ thì đường thẳng không cắt đường tròn.

(b) Nếu $d = r$ thì đường thẳng là tiếp tuyến của đường tròn.

(c) Nếu $d < r$ thì đường thẳng là cát tuyến của đường tròn.
:::

::: proof
Gọi $F$ là chân đường vuông góc kẻ từ $O$ đến $\ell$, sao cho $OF = d$. Theo @thm:iso-shortest, mọi điểm $Q$ của $\ell$ đều có $OQ \ge d$.

(a) Mọi điểm của $\ell$ cách $O$ ít nhất $d > r$, nên nó nằm bên ngoài đường tròn.

(b) Điểm $F$ nằm trên đường tròn, và $\ell \perp OF$. Theo @thm:cir-tangent-radius (a), $\ell$ là tiếp tuyến tại $F$.

(c) Đặt $t = \sqrt{r^2 - d^2}$, một số dương. Theo tiên đề thước thẳng, có hai điểm $Q_1$ và $Q_2$ của $\ell$ sao cho $F$ nằm giữa chúng và $FQ_1 = FQ_2 = t$. Nếu $d = 0$ thì $F = O$ và $OQ_1 = OQ_2 = t = r$. Nếu $d > 0$ thì tam giác $OFQ_1$ vuông tại $F$, và theo định lý Pythagore (Chương 7), $OQ_1^2 = d^2 + t^2 = r^2$. Tương tự, $OQ_2 = r$. Vậy $\ell$ cắt đường tròn tại hai điểm $Q_1$ và $Q_2$.
:::

Một điểm $X$ nằm bên trong đường tròn cách $O$ một khoảng nhỏ hơn $r$, nên mọi đường thẳng qua $X$ đều cách $O$ nhiều nhất $OX < r$. Theo (c), mọi đường thẳng đi qua một điểm nằm bên trong đường tròn đều là cát tuyến, và theo @lem:cir-inside điểm đó nằm giữa hai giao điểm của đường thẳng với đường tròn.

## Hai tiếp tuyến kẻ từ một điểm

Từ một điểm $P$ nằm bên ngoài một đường tròn, ta có thể kẻ hai tiếp tuyến đến đường tròn. Việc chúng tồn tại suy ra từ tiên đề về đường tròn ở Chương 11. Ở đây ta chứng minh hai tiếp tuyến như vậy có điểm gì chung.

::: theorem thm:cir-equal-tangents (Hai tiếp tuyến kẻ từ một điểm)
Cho $P$ là một điểm nằm bên ngoài đường tròn tâm $O$, và hai tiếp tuyến phân biệt kẻ từ $P$ tiếp xúc với đường tròn tại $A$ và $B$. Khi đó

(a) $PA = PB$;

(b) $\angle APO = \angle BPO$ và $\angle AOP = \angle BOP$;

(c) đường thẳng $PO$ là đường trung trực của dây cung $AB$.
:::

@fig:cir-equal-tangents cho thấy hai tiếp tuyến và hình cánh diều mà chúng tạo thành cùng với hai bán kính.

::: figure fig:cir-equal-tangents {fig=s16-cir-equal-tangents width=0.6}
Các tiếp tuyến kẻ từ $P$ tiếp xúc với đường tròn tại $A$ và $B$. Hai tam giác vuông $OAP$ và $OBP$ bằng nhau, nên $PA = PB$, và $OAPB$ là một hình cánh diều.
:::

::: proof
Theo @thm:cir-tangent-radius (b), $\angle OAP = \angle OBP = 90^\circ$ (@fig:cir-equal-tangents). Hai tam giác vuông $OAP$ và $OBP$ có chung cạnh huyền $OP$ và hai cạnh góc vuông bằng nhau $OA = OB = r$. Theo trường hợp cạnh huyền-cạnh góc vuông (@thm:iso-rhs), $\triangle OAP \cong \triangle OBP$, với $O \to O$, $A \to B$, $P \to P$. Các yếu tố tương ứng cho (a) và (b). Với (c), $P$ và $O$ đều cách đều $A$ và $B$, và $P \ne O$. Theo @thm:iso-perp-bisector cả hai điểm nằm trên đường trung trực của $AB$, nên đường thẳng $PO$ là đường trung trực đó.
:::

Các đoạn thẳng $PA$ và $PB$ là các đoạn tiếp tuyến kẻ từ $P$. Vậy định lý nói rằng: hai đoạn tiếp tuyến kẻ từ một điểm đến một đường tròn thì bằng nhau.

::: example ex:cir-tangent-lengths (Một đường tròn tiếp xúc với ba cạnh)
Tam giác $ABC$ có $AB = 7$, $BC = 8$ và $CA = 9$, và một đường tròn tiếp xúc với ba cạnh tại các điểm $D$ trên $BC$, $E$ trên $CA$ và $F$ trên $AB$. Chương 9 cho thấy một đường tròn như vậy tồn tại. Đặt $x = AE = AF$, $y = BF = BD$ và $z = CD = CE$; các cặp này bằng nhau theo @thm:cir-equal-tangents (a). Khi đó $x + y = 7$, $y + z = 8$ và $z + x = 9$. Cộng lại ta được $2(x + y + z) = 24$, nên $x + y + z = 12$. Vậy $z = 12 - 7 = 5$, $x = 12 - 8 = 4$ và $y = 12 - 9 = 3$.
:::

::: pitfall pit:cir-touch-cross (Tiếp tuyến của những đường cong khác)
Với đường tròn, một đường thẳng có một điểm chung cũng là một đường thẳng tiếp xúc với đường tròn mà không cắt ngang qua nó, theo @rem:cir-one-side. Với những đường cong khác, hai ý này khác nhau. Đường thẳng $x = 1$ chỉ gặp parabol $y = x^2$ tại điểm $(1, 1)$, nhưng nó cắt ngang parabol tại đó, và nó không phải là tiếp tuyến theo nghĩa của S15. Đừng dùng định nghĩa bằng một điểm chung cho các đường cong không phải đường tròn.
:::

::: check chk:cir-tangents
1. Một tiếp tuyến kẻ từ $P$ tiếp xúc với đường tròn bán kính 5 tại $A$, và $PA = 12$. Tính $PO$.
2. Một đường tròn có bán kính 4. Nó có bao nhiêu điểm chung với một đường thẳng cách tâm 3? Cách tâm 4? Cách tâm 5?
3. Các tiếp tuyến kẻ từ $P$ tiếp xúc với đường tròn tâm $O$ tại $A$ và $B$, và $\angle AOB = 130^\circ$. Tính $\angle APB$.
:::
