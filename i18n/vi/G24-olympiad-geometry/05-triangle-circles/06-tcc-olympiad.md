---
title: "Các bài toán Olympic"
source: content/G24-olympiad-geometry/05-triangle-circles/06-tcc-olympiad.md
source_hash: "71e18b09"
translator: agent
reviewed_by: ""
---

Các đường tròn của chương này mang theo nhiều góc vuông và nhiều độ dài bằng nhau. Bán kính vuông góc với tiếp tuyến tại tiếp điểm, hai đoạn tiếp tuyến kẻ từ một điểm dài bằng nhau, và tại mỗi đỉnh đường phân giác trong vuông góc với đường phân giác ngoài. Trong mỗi bài toán dưới đây, một tính chất như thế đưa bài toán về một phép tính với các độ dài $s - a$, $s - b$, $s - c$ hoặc với @prop:tcc-pedal-sides.

::: example ex:tcc-imo2012 (IMO 2012, Bài 1)
Bài toán lấy từ kỳ thi Olympic tổ chức tại Mar del Plata [@imo2012]. Cho tam giác $ABC$, và gọi $J$ là tâm đường tròn bàng tiếp góc $A$ của nó. Đường tròn bàng tiếp này tiếp xúc với cạnh $BC$ tại $M$ và với các đường thẳng $AB$ và $AC$ lần lượt tại $K$ và $L$. Các đường thẳng $LM$ và $BJ$ cắt nhau tại $F$, và các đường thẳng $KM$ và $CJ$ cắt nhau tại $G$. Gọi $S$ và $T$ lần lượt là giao điểm của các đường thẳng $AF$ và $AG$ với đường thẳng $BC$. Chứng minh rằng $M$ là trung điểm của $ST$.
:::

*Từ hình vẽ đến ý tưởng.* Trong @fig:tcc-imo2012, đường thẳng $AF$ trông có vẻ vuông góc với $BJ$. Nếu đúng như vậy thì phép đối xứng qua đường phân giác ngoài $BJ$ biến $A$ thành $S$, nên $\lvert BS \rvert = \lvert BA \rvert = c$. Vì $\lvert BM \rvert = s - c$, ta được $\lvert SM \rvert = s$, và ở phía kia, theo cùng cách đó, $\lvert TM \rvert = s$. Để chứng minh $AF \perp BJ$, ta chỉ ra rằng $F$ nằm trên đường tròn đường kính $AJ$, đường tròn này đi qua $K$ và $L$.

::: figure fig:tcc-imo2012 {fig=g24-tcc-imo2012 width=0.6}
IMO 2012, Bài 1. Các đường thẳng $AF$ và $AG$ lần lượt vuông góc với $BJ$ và $CJ$. Chúng cắt đường thẳng $BC$ tại $S$ và $T$, và $\lvert SM \rvert = \lvert TM \rvert = s$.
:::

::: proof
*Các kết quả được dùng.* Theo @prop:tcc-excentres, $J$ nằm trên đường phân giác $AI$ của góc $A$, và $BJ \perp BI$, $CJ \perp CI$. Đường tròn bàng tiếp tiếp xúc với cạnh $BC$ tại $M$, với tia $AB$ tại điểm $K$ ở phía bên kia $B$, và với tia $AC$ tại điểm $L$ ở phía bên kia $C$. Theo @prop:tcc-tangent-lengths, $\lvert BM \rvert = \lvert BK \rvert = s - c$ và $\lvert CM \rvert = \lvert CL \rvert = s - b$. Vì $\lvert CL \rvert = \lvert CM \rvert$ và $\lvert JL \rvert = \lvert JM \rvert$, đường thẳng $CJ$ là đường trung trực của $LM$ (@cor:iso-two-points), nên $LM \perp CJ$. Theo cùng cách đó, $BJ$ là đường trung trực của $KM$.

*Các điểm khác nhau.* Đường thẳng $LM$ chỉ cắt đường thẳng $AC$ tại $L$, nên $A$ không nằm trên $LM$, và $F \ne A$. Tâm $J$ không nằm trên dây cung $LM$: nếu không thì $LM$ là một đường kính, và hai tiếp tuyến $AC$ và $BC$ tại hai đầu của nó song song với nhau. Vì vậy $F \ne J$. Nếu $F = L$ thì đường thẳng $BJ$ là đường thẳng $LJ$, nên $BJ \perp AC$. Vì $BJ \perp BI$, đường thẳng $BI$ song song với $AC$. Nhưng đường phân giác $BI$ cắt cạnh $AC$. Vậy $F \ne L$.

*Góc tại $F$.* Đặt $\varepsilon = 1$ nếu $A$, $B$, $C$ chạy theo chiều kim đồng hồ và $\varepsilon = -1$ nếu ngược lại. Điểm $I$ nằm bên trong tam giác (@thm:ctr-incentre). Vì vậy $I$ nằm cùng phía với $A$ đối với $BC$, và cùng phía với $B$ đối với $CA$. Theo @lem:dan-orientation, các bộ ba $C, I, B$ và $C, A, I$ chạy cùng chiều với $A, B, C$. Theo @prop:dan-signed và @ex:ctr-angle-bic, ta có
$$ \measuredangle CIB \equiv \varepsilon \left(90^\circ + \tfrac12 A\right) , \qquad \measuredangle CAI \equiv \varepsilon \cdot \tfrac12 A . $$
Các đường thẳng $CJ$ và $BJ$ là các đường thẳng $CI$ và $BI$ quay đi $90^\circ$, nên $\measuredangle(CJ, BJ) \equiv \measuredangle CIB$ theo @prop:dan-laws. Do đó ta có
$$ \measuredangle LFJ = \measuredangle(LM, BJ) \equiv \measuredangle(LM, CJ) + \measuredangle(CJ, BJ) \equiv 90^\circ + \varepsilon \left(90^\circ + \tfrac12 A\right) \equiv \varepsilon \cdot \tfrac12 A \equiv \measuredangle LAJ , $$
vì $90^\circ + 90^\circ \varepsilon$ bằng $0^\circ$ hoặc $180^\circ$, và các đường thẳng $AL$, $AJ$ chính là các đường thẳng $AC$, $AI$.

*Đường tròn.* Đường thẳng $LJ$ vuông góc với $AC$ tại $L$, nên $A$ không nằm trên nó. Nó chỉ cắt $LM$ tại $L$, nên $F$ cũng không nằm trên nó. Theo @thm:dan-concyclic, $A$, $F$, $J$, $L$ cùng nằm trên một đường tròn. Vì $\angle ALJ = 90^\circ$, đây là đường tròn đường kính $AJ$ (@cor:cir-semicircle (b)). Vì $F \ne A$ và $F \ne J$, @cor:cir-semicircle (a) cho $\angle AFJ = 90^\circ$. Vậy $AF \perp BJ$.

*Bước cuối.* Phép đối xứng qua $BJ$ đổi chỗ $K$ và $M$, nên nó biến tia $BK$ thành tia $BM$. Điểm $A$ nằm trên tia đối của tia $BK$. Vì vậy ảnh $A'$ của $A$ nằm trên tia đối của tia $BM$, tức là tia đi từ $B$ ra xa $C$, và $\lvert BA' \rvert = c$. Đoạn thẳng $AA'$ vuông góc với $BJ$, nên $A'$ nằm trên đường thẳng $AF$. Hai đường thẳng $AF$ và $BC$ khác nhau và chỉ cắt nhau tại $S$, nên $S = A'$. Khi đó $B$ nằm giữa $S$ và $M$, và ta có
$$ \lvert SM \rvert = \lvert SB \rvert + \lvert BM \rvert = c + (s - c) = s . $$
Đổi vai trò của $B$ và $C$ và làm lại các bước này, ta được $AG \perp CJ$, điểm $T$ nằm trên tia đối của tia $CB$, và $\lvert TM \rvert = b + (s - b) = s$. Hai điểm $S$ và $T$ nằm khác phía đối với $M$, nên $M$ là trung điểm của $ST$.
:::

Chứng minh cho nhiều hơn điều bài toán hỏi: $\lvert ST \rvert = 2s$ là chu vi của tam giác.

::: example ex:tcc-imo2003 (IMO 2003, Bài 4)
Bài toán lấy từ kỳ thi Olympic tổ chức tại Tokyo [@imo2003]. Cho $ABCD$ là một tứ giác nội tiếp. Gọi $P$, $Q$, $R$ lần lượt là chân các đường vuông góc kẻ từ $D$ đến các đường thẳng $AB$, $BC$, $CA$. Chứng minh rằng các đường phân giác của các góc $\angle ABC$ và $\angle CDA$ cắt nhau tại một điểm trên đường thẳng $AC$ khi và chỉ khi $\lvert RP \rvert = \lvert RQ \rvert$.
:::

*Từ hình vẽ đến ý tưởng.* Các điểm $P$, $Q$, $R$ tạo thành tam giác thùy túc của $D$ đối với tam giác $ABC$. Vì vậy @prop:tcc-pedal-sides cho khoảng cách giữa chúng. Các đường phân giác cắt đường thẳng $AC$ tại những điểm mà định lý về đường phân giác xác định bằng tỉ số. Nhờ đó cả hai điều kiện trở thành đẳng thức giữa các độ dài.

::: proof
Gọi $\Gamma$ là đường tròn đi qua $A$, $B$, $C$, $D$, có bán kính $R_\Gamma$. Theo ký hiệu của @def:tcc-pedal cho tam giác $ABC$ và điểm $D$, ta có $P = D_c$, $Q = D_a$ và $R = D_b$. Theo @prop:tcc-pedal-sides và @thm:law-sines-circle, ta có
$$ \lvert RP \rvert = \lvert DA \rvert \sin \angle BAC = \frac{\lvert DA \rvert \, \lvert BC \rvert}{2R_\Gamma} , \qquad \lvert RQ \rvert = \lvert DC \rvert \sin \angle BCA = \frac{\lvert DC \rvert \, \lvert AB \rvert}{2R_\Gamma} . $$
Vậy $\lvert RP \rvert = \lvert RQ \rvert$ khi và chỉ khi $\lvert DA \rvert / \lvert DC \rvert = \lvert BA \rvert / \lvert BC \rvert$.

Đường phân giác của $\angle ABC$ cắt đoạn thẳng $AC$ tại một điểm $X$ với $\lvert AX \rvert / \lvert XC \rvert = \lvert BA \rvert / \lvert BC \rvert$, theo @thm:smr-angle-bisector. Đường phân giác của $\angle CDA$ cắt đoạn thẳng này tại một điểm $Y$ với $\lvert AY \rvert / \lvert YC \rvert = \lvert DA \rvert / \lvert DC \rvert$. Cả hai đường phân giác đều khác đường thẳng $AC$, nên chúng chỉ cắt đường thẳng này lần lượt tại $X$ và $Y$. Vậy hai đường phân giác cắt nhau tại một điểm trên đường thẳng $AC$ khi và chỉ khi $X = Y$. Khi $Z$ chạy trên đoạn thẳng $AC$ từ $A$ đến $C$, tỉ số $\lvert AZ \rvert / \lvert ZC \rvert$ tăng thực sự, nên mỗi tỉ số chỉ ứng với một điểm. Do đó $X = Y$ khi và chỉ khi hai tỉ số bằng nhau, và đây chính là điều kiện để $\lvert RP \rvert = \lvert RQ \rvert$.
:::

Vì $D$ nằm trên $\Gamma$, các điểm $P$, $Q$, $R$ nằm trên đường thẳng Simson của $D$ (@thm:tcc-simson). Vì vậy điều kiện này nói rằng $R$ là trung điểm của $PQ$. Chứng minh không cần điều này, nhưng một hình vẽ cho thấy nó ngay.

::: check chk:tcc-olympiad
1. Trong @ex:tcc-imo2012, lấy $a = 4$, $b = 4.8$, $c = 3.6$ như trong @fig:tcc-imo2012. Tìm $\lvert BS \rvert$, $\lvert BM \rvert$ và $\lvert ST \rvert$.
2. Trong @ex:tcc-imo2012, vì sao đường thẳng $AA'$ là đường thẳng $AF$?
3. Trong @ex:tcc-imo2003, cho $ABCD$ là một hình vuông. Tìm $P$, $Q$, $R$, và kiểm tra cả hai điều kiện.
:::
