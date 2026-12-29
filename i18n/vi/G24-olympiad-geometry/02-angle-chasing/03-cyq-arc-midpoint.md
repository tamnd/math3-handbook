---
title: "Điểm chính giữa của cung"
source: content/G24-olympiad-geometry/02-angle-chasing/03-cyq-arc-midpoint.md
source_hash: "a0df866f"
translator: agent
reviewed_by: ""
---

Tâm đường tròn nội tiếp $I$ của tam giác $ABC$ không nằm trên đường tròn ngoại tiếp, nhưng trên đó có một điểm đi đôi với nó. Hãy kẻ tia phân giác của góc tại $A$ cho đến khi nó cắt lại đường tròn ngoại tiếp, tại một điểm $L$. Trên hình vẽ bằng compa, đường tròn tâm $L$ đi qua $B$ có vẻ đi qua cả $C$ và $I$. Một đường tròn đi qua hai đỉnh và tâm đường tròn nội tiếp, lại có tâm đã biết, đưa các bài toán về $I$ thành các bài toán về một đường tròn.

## Định lý

Đường trung trực của $BC$ đi qua $O$, nên nó cắt $\Gamma$ tại hai đầu của một đường kính. Trung điểm $M$ của $BC$ nằm bên trong $\Gamma$ theo @lem:cir-inside, và nó nằm trên đường thẳng chứa đường kính này, nên cũng theo @lem:cir-inside nó nằm giữa hai đầu đó. Mỗi đầu cách đều $B$ và $C$, nên nó không phải là $B$, cũng không phải là $C$. Đường thẳng $BC$ chỉ cắt $\Gamma$ tại $B$ và $C$ (@cor:cir-line-twice), nên hai đầu không nằm trên nó. Vậy hai đầu nằm khác phía đối với $BC$, và có đúng một đầu nằm khác phía với $A$. Điểm này là điểm chính giữa của cung $BC$ không chứa $A$.

::: theorem thm:cyq-arc-midpoint (Điểm chính giữa của cung) {lean="none: Mathlib có cực nam ứng với tâm đường tròn nội tiếp nhưng không có đẳng thức này giữa các độ dài"}
Cho $ABC$ là một tam giác với đường tròn ngoại tiếp $\Gamma$ và tâm đường tròn nội tiếp $I$. Gọi $L$ là điểm của $\Gamma$ nằm trên đường trung trực của $BC$ và khác phía với $A$ đối với $BC$. Khi đó $L$ nằm trên tia phân giác của góc tại $A$, và
$$ \lvert LB \rvert = \lvert LC \rvert = \lvert LI \rvert . $$
Đường thẳng $AI$ chỉ cắt $\Gamma$ tại $A$ và $L$.
:::

Trong @fig:cyq-arc-midpoint, ba độ dài bằng nhau này là bán kính của một đường tròn có tâm $L$.

::: figure fig:cyq-arc-midpoint {fig=g24-cyq-arc-midpoint width=0.55}
Tia phân giác của góc tại $A$ cắt lại đường tròn ngoại tiếp tại $L$, điểm chính giữa của cung $BC$. Đường tròn tâm $L$ đi qua $B$, $I$ và $C$. Từ mỗi điểm $P$ của đường tròn này nằm bên trong tam giác, ta nhìn $BC$ dưới cùng một góc như từ $I$.
:::

Đường phân giác của một góc là trục đối xứng đổi chỗ hai cạnh của góc, nên theo @prop:dan-reflection nó tạo với hai cạnh những góc định hướng đối nhau. Với góc tại $A$, điều này có nghĩa là $\measuredangle(AB, AI) \equiv \measuredangle(AI, AC)$.

::: proof
*Điểm $L$ nằm trên tia phân giác.* Các điểm $A$, $B$, $C$, $L$ là bốn điểm khác nhau của $\Gamma$, và không có ba điểm nào trong chúng thẳng hàng (@cor:cir-line-twice). Theo @thm:dan-concyclic với dây cung $BL$ và với dây cung $LC$,
$$ \measuredangle BAL \equiv \measuredangle BCL , \qquad \measuredangle LAC \equiv \measuredangle LBC . $$
Vì $\lvert LB \rvert = \lvert LC \rvert$, @prop:dan-isosceles cho $\measuredangle LBC \equiv \measuredangle BCL$. Vậy $\measuredangle(AB, AL) \equiv \measuredangle(AL, AC)$. Gọi $\ell'$ là đường thẳng đi qua $A$ và vuông góc với $AL$. Điểm $B$ không nằm trên $\ell'$: nếu không thì $\measuredangle(AB, AL) \equiv 90^\circ$, khi đó cũng có $\measuredangle(AL, AC) \equiv 90^\circ$, và hai đường thẳng $AB$ và $AC$ cùng vuông góc với $AL$ nên song song với nhau. Vì cùng lý do đó, $C$ không nằm trên $\ell'$, và cả $B$ lẫn $C$ đều không nằm trên $AL$. Bây giờ $A$ và $L$ nằm khác phía đối với $BC$, nên đoạn thẳng $AL$ cắt đường thẳng $BC$ tại một điểm $Y$. Theo @lem:cir-inside, $Y$ nằm bên trong $\Gamma$, vì nó nằm giữa $A$ và $L$, và khi đó $Y$ nằm giữa $B$ và $C$. Vậy $B$ và $C$ nằm khác phía đối với đường thẳng $AL$. Theo @lem:cyq-bisector, đường thẳng $AL$ chứa tia phân giác của góc $\angle BAC$, và $I$ nằm trên đường thẳng $AL$.

*Các độ dài bằng nhau.* Tâm đường tròn nội tiếp $I$ nằm cùng phía với $A$ đối với $BC$ (@thm:ctr-incentre), nên $I \ne L$, và đường thẳng $LI$ là đường thẳng $AL$. Ta đã thấy rằng $B$ không nằm trên đường thẳng này, nên $L$, $B$, $I$ không thẳng hàng. Dùng quy tắc cộng góc, rồi dùng đường tròn và các tia phân giác tại $A$ và $B$, ta được
$$ \measuredangle LBI \equiv \measuredangle LBC + \measuredangle CBI \equiv \measuredangle LAC + \measuredangle CBI \equiv \measuredangle BAL + \measuredangle IBA . $$
Ta cũng có
$$ \measuredangle BIL = \measuredangle(IB, AL) \equiv \measuredangle(IB, AB) + \measuredangle(AB, AL) = \measuredangle IBA + \measuredangle BAL . $$
Hai kết quả trùng nhau, nên $\measuredangle LBI \equiv \measuredangle BIL$, và @prop:dan-isosceles trong tam giác $LBI$ cho $\lvert LB \rvert = \lvert LI \rvert$. Cuối cùng, $\lvert LB \rvert = \lvert LC \rvert$ vì $L$ nằm trên đường trung trực của $BC$. Đường thẳng $AI$ cắt $\Gamma$ tại $A$ và $L$, và không có điểm chung thứ ba theo @cor:cir-line-twice.
:::

Từ mỗi điểm $X$ của đường tròn tâm $L$ đi qua $B$ và $C$, nằm cùng phía với $A$ đối với $BC$, ta nhìn đoạn thẳng $BC$ dưới góc $\angle BIC = 90^\circ + \tfrac12\angle A$. @exr:cyq-outer-bisectors chỉ ra rằng đường tròn này cắt đường thẳng $AI$ lần thứ hai tại điểm chung của các đường phân giác ngoài tại $B$ và $C$.

## Từ góc định hướng đến góc thông thường

Một bài toán Olympic thường cho các góc thông thường, còn một chuỗi góc cho các góc định hướng. Ta dùng quy tắc dấu @prop:dan-signed và tính chất về hai phía của một đường thẳng (@lem:dan-orientation) ở dạng sau đây.

::: lemma lem:cyq-sense (Góc bằng nhau và chiều) {lean="none: G24 không viết Lean; bổ đề suy ra từ quy tắc dấu của Chương 1"}
Cho $X$, $Y$, $Z$ và $X'$, $Y'$, $Z'$ là hai bộ ba điểm, mỗi bộ không thẳng hàng, với $\angle X'Y'Z' = \angle XYZ$. Nếu hai bộ ba chạy cùng chiều thì $\measuredangle X'Y'Z' \equiv \measuredangle XYZ$. Nếu chúng chạy ngược chiều nhau thì $\measuredangle X'Y'Z' \equiv -\measuredangle XYZ$. Đặc biệt, nếu $P$ và $Q$ nằm cùng phía đối với một đường thẳng $XZ$ và $\angle XPZ = \angle XQZ$ thì $\measuredangle XPZ \equiv \measuredangle XQZ$.
:::

::: proof
Theo @prop:dan-signed, $\measuredangle XYZ \equiv s\angle XYZ$ và $\measuredangle X'Y'Z' \equiv s'\angle X'Y'Z'$, với $s$ và $s'$ bằng $1$ hoặc $-1$. Ở đây $s = s'$ khi và chỉ khi hai bộ ba chạy cùng chiều. Với câu cuối, $X$, $P$, $Z$ chạy ngược chiều với $X$, $Z$, $P$ theo @lem:dan-orientation (a), và với $Q$ cũng vậy. Theo @lem:dan-orientation (b), hai bộ ba $X$, $Z$, $P$ và $X$, $Z$, $Q$ chạy cùng chiều. Vậy $X$, $P$, $Z$ và $X$, $Q$, $Z$ chạy cùng chiều.
:::

## Bài 1 năm 2006

::: example ex:cyq-imo2006 (IMO 2006, Bài 1)
Cho $ABC$ là một tam giác với tâm đường tròn nội tiếp $I$. Một điểm $P$ nằm bên trong tam giác thỏa mãn
$$ \angle PBA + \angle PCA = \angle PBC + \angle PCB . $$
Chứng minh rằng $\lvert AP \rvert \ge \lvert AI \rvert$, với dấu bằng xảy ra khi và chỉ khi $P = I$.
:::

Bài toán này lấy từ kỳ thi Olympic tổ chức tại Ljubljana [@imo2006]. Điều kiện trộn lẫn bốn góc, nhưng hai góc trong đó có tổng $\angle B$ và hai góc kia có tổng $\angle C$. Vì vậy điều kiện xác định tổng $\angle PBC + \angle PCB$, và do đó xác định góc $\angle BPC$. Tâm đường tròn nội tiếp thỏa mãn điều kiện, nên từ $P$ ta nhìn $BC$ dưới cùng một góc như từ $I$, và $P$ nằm trên đường tròn $BIC$. Theo @thm:cyq-arc-midpoint, đường tròn này có tâm $L$. Bây giờ $\lvert AP \rvert$ là khoảng cách từ $A$ đến một điểm của một đường tròn đã biết, và bất đẳng thức tam giác hoàn tất lời giải (@fig:cyq-arc-midpoint).

::: proof
Đặt $\beta = \angle PBC$ và $\gamma = \angle PCB$. Vì $P$ nằm bên trong tam giác, nó nằm trong các góc tại $B$ và $C$, nên $\angle PBA + \beta = \angle B$ và $\angle PCA + \gamma = \angle C$. Điều kiện trở thành $(\angle B - \beta) + (\angle C - \gamma) = \beta + \gamma$, nên $\beta + \gamma = \tfrac12(\angle B + \angle C)$. Dùng tổng các góc trong $PBC$ và trong $ABC$, ta được
$$ \angle BPC = 180^\circ - \tfrac12(\angle B + \angle C) = 90^\circ + \tfrac12 \angle A . $$
Tâm đường tròn nội tiếp thỏa mãn điều kiện, vì $BI$ và $CI$ chia đôi các góc, nên cùng phép tính đó cho $\angle BIC = 90^\circ + \tfrac12\angle A$.

Các điểm $P$ và $I$ nằm bên trong tam giác, nên chúng nằm cùng phía đối với $BC$, và $\angle BPC = \angle BIC$. Theo @lem:cyq-sense, $\measuredangle BPC \equiv \measuredangle BIC$. Cả hai điểm đều không nằm trên đường thẳng $BC$, nên theo @thm:dan-concyclic, $P$ nằm trên đường tròn đi qua $B$, $I$, $C$. Theo @thm:cyq-arc-midpoint, đường tròn này có tâm $L$ và bán kính $\lvert LI \rvert$, nên $\lvert LP \rvert = \lvert LI \rvert$.

Điểm $I$ nằm trên đoạn thẳng $AL$. Thật vậy, $I$ nằm trên tia phân giác kẻ từ $A$. Đó là tia $AL$, vì tia $AL$ cắt $BC$ tại một điểm nằm giữa $B$ và $C$, như chứng minh của @thm:cyq-arc-midpoint đã chỉ ra. Ngoài ra, $I$ nằm cùng phía với $A$ đối với $BC$, còn $L$ nằm ở phía kia. Vậy $\lvert AL \rvert = \lvert AI \rvert + \lvert IL \rvert$. Bất đẳng thức tam giác cho
$$ \lvert AP \rvert \ge \lvert AL \rvert - \lvert LP \rvert = \lvert AL \rvert - \lvert LI \rvert = \lvert AI \rvert . $$
Dấu bằng xảy ra khi và chỉ khi $P$ nằm trên đoạn thẳng $AL$. Điểm duy nhất của đoạn thẳng này cách $L$ một khoảng $\lvert LI \rvert$ là $I$, nên dấu bằng xảy ra khi và chỉ khi $P = I$.
:::

::: check chk:cyq-arc-midpoint
1. Một tam giác có $\angle A = 80^\circ$. Tìm $\angle BIC$ và $\angle BLC$.
2. Trong tam giác có $\lvert AB \rvert = 13$, $\lvert BC \rvert = 14$, $\lvert CA \rvert = 15$, các bán kính là $R = 65/8$ và $r = 4$. Dùng $\cos A = 33/65$ để tìm $\sin(A/2)$, rồi tìm $\lvert LB \rvert$ bằng định lý sin trong tam giác $ABL$, và tìm $\lvert AI \rvert$. Bạn nhận thấy điều gì?
3. Trong lời giải của @ex:cyq-imo2006, ta đã dùng điều kiện $P$ nằm bên trong tam giác ở chỗ nào?
:::
