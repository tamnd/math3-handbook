---
title: "Phương tích của một điểm"
source: content/G24-olympiad-geometry/03-radical-axis/02-rax-power.md
source_hash: "96ee1bff"
translator: agent
reviewed_by: ""
---

Hai đường tròn cắt nhau tại $X$ và $Y$, và $P$ là một điểm của đường thẳng $XY$. Một đường thẳng đi qua $P$ cắt đường tròn thứ nhất tại $A$ và $B$, và một đường thẳng thứ hai đi qua $P$ cắt đường tròn thứ hai tại $C$ và $D$. Bốn điểm $A$, $B$, $C$, $D$ có cùng nằm trên một đường tròn không? Không có đường tròn nào của hình vẽ vừa chứa một trong hai điểm $A$, $B$ vừa chứa một trong hai điểm $C$, $D$, nên việc biến đổi góc không có chỗ nào để bắt đầu. Độ dài giải bài toán này trong hai dòng.

## Phương tích dưới dạng một tích

S16 định nghĩa phương tích của một điểm (@def:cir-power). Với một điểm $P$ và một đường tròn $\Gamma$ có tâm $O$ và bán kính $\rho$, ta viết
$$ \operatorname{pow}(P, \Gamma) = \lvert OP \rvert^2 - \rho^2 . $$
Phương tích âm khi $P$ nằm bên trong $\Gamma$, bằng không khi $P$ nằm trên $\Gamma$, và dương khi $P$ nằm bên ngoài $\Gamma$. Đó là quy ước về dấu của chương này, cùng với độ dài đại số của @sec:rax-directed-lengths. Nhờ các quy ước đó, giá trị tuyệt đối biến mất.

::: proposition prop:rax-power (Phương tích dưới dạng một tích) {lean="none: G24 không viết Lean; Mathlib có dạng không dấu, EuclideanGeometry.Sphere.mul_dist_eq_abs_power"}
Cho $\Gamma$ là một đường tròn, $P$ là một điểm, và $\ell$ là một đường thẳng đi qua $P$ và có điểm chung với $\Gamma$. Nếu $\ell$ cắt $\Gamma$ tại hai điểm $A$ và $B$, hoặc nếu $\ell$ tiếp xúc với $\Gamma$ tại một điểm $A$ và ta đặt $B = A$, thì
$$ \overline{PA} \cdot \overline{PB} = \operatorname{pow}(P, \Gamma) . $$
:::

@fig:rax-power cho thấy một điểm $P$ nằm bên trong và một điểm $P$ nằm bên ngoài đường tròn.

::: figure fig:rax-power {fig=g24-rax-power width=0.9}
(a) Khi $P$ nằm bên trong, $P$ nằm giữa $A$ và $B$ và tích là số âm. (b) Khi $P$ nằm bên ngoài, cát tuyến và tiếp tuyến cho cùng một số dương. Chân $F$ của đường vuông góc kẻ từ $O$ là trung điểm của dây cung.
:::

::: proof
Gọi $O$ và $\rho$ là tâm và bán kính của $\Gamma$. Gọi $F$ là chân đường vuông góc kẻ từ $O$ đến $\ell$, với $F = O$ khi $O$ nằm trên $\ell$ (@fig:rax-power). Trước hết ta chỉ ra rằng $F$ là trung điểm của $AB$. Nếu $A = B$ thì $\ell$ là tiếp tuyến tại $A$, nên $OA \perp \ell$ theo @thm:cir-tangent-radius (b), và $F = A$. Nếu $A \ne B$ và $AB$ là một đường kính thì $O$ nằm trên $\ell$ và là trung điểm, nên $F = O$. Trong các trường hợp còn lại, @thm:cir-chord-perp (b) nói rằng $F$ là trung điểm.

Theo @ex:rax-midpoint với trung điểm $F$ và quy tắc (a) của @lem:rax-directed-rules (nếu $A = B = F$ thì cả hai vế bằng $\lvert PF \rvert^2$),
$$ \overline{PA} \cdot \overline{PB} = \lvert PF \rvert^2 - \lvert FA \rvert^2 . $$
Góc tại $F$ giữa $OF$ và $\ell$ là góc vuông. Theo định lý Pythagore (@thm:pyt-similar) trong các tam giác $OFP$ và $OFA$,
$$ \lvert OP \rvert^2 = \lvert OF \rvert^2 + \lvert FP \rvert^2, \qquad \rho^2 = \lvert OA \rvert^2 = \lvert OF \rvert^2 + \lvert FA \rvert^2 . $$
Nếu một tam giác suy biến, vì $F$ trùng với $O$, $P$ hoặc $A$, thì đẳng thức của nó vẫn đúng, vì một số hạng bằng không. Lấy đẳng thức thứ nhất trừ đi đẳng thức thứ hai, ta được $\lvert PF \rvert^2 - \lvert FA \rvert^2 = \lvert OP \rvert^2 - \rho^2 = \operatorname{pow}(P, \Gamma)$.
:::

Nếu $P$ nằm trên $\Gamma$ thì $P$ là $A$ hoặc $B$, và cả hai vế bằng không. Nếu $P$ không nằm trên $\Gamma$ và $A \ne B$ thì quy tắc (d) của @lem:rax-directed-rules cho một chứng minh mới của @lem:cir-inside. Điểm $P$ nằm giữa $A$ và $B$ khi và chỉ khi $P$ nằm bên trong $\Gamma$.

## Định lý đảo

Tích này như nhau với mọi đường thẳng đi qua $P$ và có điểm chung với đường tròn. Định lý đảo biến điều đó thành một tiêu chuẩn để bốn điểm cùng nằm trên một đường tròn.

::: theorem thm:rax-power-converse (Định lý đảo về phương tích của một điểm) {lean="none: G24 không viết Lean; Mathlib có trường hợp hai dây cung cắt nhau, EuclideanGeometry.cospherical_of_mul_dist_eq_mul_dist_of_angle_eq_pi"}
Cho $AB$ và $CD$ là hai đường thẳng khác nhau cắt nhau tại một điểm $P$, với $A \ne B$ và $C \ne D$. Giả sử không điểm nào trong bốn điểm $A$, $B$, $C$, $D$ trùng với $P$. Khi đó $A$, $B$, $C$, $D$ cùng nằm trên một đường tròn khi và chỉ khi
$$ \overline{PA} \cdot \overline{PB} = \overline{PC} \cdot \overline{PD} . $$
:::

::: proof
Hai đường thẳng chỉ có điểm chung $P$, và không điểm nào trong bốn điểm là $P$. Vậy $C$ và $D$ không nằm trên đường thẳng $AB$, và bốn điểm đôi một khác nhau.

Nếu bốn điểm nằm trên một đường tròn $\Gamma$ thì @prop:rax-power, áp dụng cho hai đường thẳng $AB$ và $CD$, cho thấy cả hai tích đều bằng $\operatorname{pow}(P, \Gamma)$.

Ngược lại, giả sử có đẳng thức. Các điểm $A$, $B$, $C$ không thẳng hàng, nên có một đường tròn $\Gamma$ đi qua chúng (@prop:cir-three-points). Đường thẳng $CD$ gặp $\Gamma$ tại $C$, và theo @cor:cir-line-twice, gặp $\Gamma$ tại nhiều nhất một điểm nữa. Gọi $D'$ là điểm thứ hai này, hoặc đặt $D' = C$ nếu đường thẳng tiếp xúc với $\Gamma$ tại $C$. Áp dụng @prop:rax-power cho hai đường thẳng, ta được
$$ \overline{PC} \cdot \overline{PD'} = \operatorname{pow}(P, \Gamma) = \overline{PA} \cdot \overline{PB} = \overline{PC} \cdot \overline{PD} . $$
Vì $C \ne P$, ta có thể chia cho $\overline{PC}$, và được $\overline{PD'} = \overline{PD}$. Một điểm của đường thẳng được xác định bởi độ dài đại số từ $P$ đến điểm đó, nên $D' = D$, và $D$ nằm trên $\Gamma$.
:::

Hai đường thẳng phải khác nhau. Trên cùng một đường thẳng, hai tích có thể bằng nhau, nhưng bốn điểm của một đường thẳng không cùng nằm trên một đường tròn nào. Nếu $P = A$ thì khẳng định vẫn đúng, nhưng nó không nói được bao nhiêu. Khi đó mỗi vế của khẳng định đều nói rằng $P$ cũng là $C$ hoặc $D$, mà ba điểm không thẳng hàng thì luôn nằm trên một đường tròn.

Khi hai trong bốn điểm nhập làm một, dạng đúng của định lý đảo nói về một tiếp tuyến.

::: proposition prop:rax-tangent-converse (Các tiêu chuẩn cho tiếp tuyến) {lean="none: G24 không viết Lean; Mathlib có một dạng của (a), EuclideanGeometry.Sphere.isTangentAt_iff_dist_sq_eq_power"}
(a) Cho $P$, $A$, $B$ là các điểm của một đường thẳng, với $A \ne B$ và $P$ khác $A$ và $B$. Cho $T$ là một điểm không nằm trên đường thẳng này. Đường tròn đi qua $A$, $B$, $T$ tiếp xúc với đường thẳng $PT$ tại $T$ khi và chỉ khi
$$ \overline{PA} \cdot \overline{PB} = \lvert PT \rvert^2 . $$

(b) Cho $S$ và $T$ là hai điểm khác $P$ nằm trên hai đường thẳng khác nhau đi qua $P$, với $\lvert PS \rvert = \lvert PT \rvert$. Khi đó có đúng một đường tròn tiếp xúc với đường thẳng $PS$ tại $S$ và với đường thẳng $PT$ tại $T$.
:::

::: proof
(a) Đường tròn $\Gamma$ đi qua $A$, $B$, $T$ tồn tại theo @prop:cir-three-points. Nếu $PT$ tiếp xúc với $\Gamma$ tại $T$ thì @prop:rax-power, áp dụng cho tiếp tuyến và cho đường thẳng $AB$, cho ta $\lvert PT \rvert^2 = \overline{PT} \cdot \overline{PT} = \operatorname{pow}(P, \Gamma) = \overline{PA} \cdot \overline{PB}$. Ngược lại, giả sử có đẳng thức. Gọi $T'$ là điểm thứ hai của đường thẳng $PT$ nằm trên $\Gamma$, hoặc đặt $T' = T$ nếu đường thẳng tiếp xúc với $\Gamma$. Theo @prop:rax-power, $\overline{PT} \cdot \overline{PT'} = \overline{PA} \cdot \overline{PB} = \overline{PT} \cdot \overline{PT}$. Vì $T \ne P$, ta được $\overline{PT'} = \overline{PT}$, nên $T' = T$. Đường thẳng $PT$ chỉ gặp $\Gamma$ tại $T$, nên nó là tiếp tuyến tại $T$.

(b) Một đường tròn tiếp xúc với $PS$ tại $S$ và với $PT$ tại $T$ có tâm nằm trên đường vuông góc với $PS$ tại $S$ và trên đường vuông góc với $PT$ tại $T$ (@thm:cir-tangent-radius (b)). Hai đường vuông góc này không song song, vì $PS$ và $PT$ không song song (@cor:pll-perp-to-parallel), nên chúng cắt nhau tại một điểm $O$, và có nhiều nhất một đường tròn như thế. Điểm $O$ không phải là $S$: nếu không thì tam giác $PTS$ có góc vuông tại $T$, và $\lvert PS \rvert > \lvert PT \rvert$. Theo cùng cách đó, $O \ne T$. Theo @thm:pyt-similar trong các tam giác vuông $OSP$ và $OTP$, $\lvert OS \rvert^2 = \lvert OP \rvert^2 - \lvert PS \rvert^2 = \lvert OT \rvert^2$. Vậy đường tròn tâm $O$ đi qua $S$ cũng đi qua $T$, và nó tiếp xúc với cả hai đường thẳng theo @thm:cir-tangent-radius (a).
:::

Phần (b) là định lý đảo với $A = B = S$ và $C = D = T$: đẳng thức cho một đường tròn tiếp xúc với hai đường thẳng.

## Hai đường tròn và một điểm trên dây cung chung

::: example ex:rax-two-chords (Bốn điểm trên một đường tròn, từ hai đường tròn)
Hai đường tròn $\Gamma_1$ và $\Gamma_2$ cắt nhau tại hai điểm $X$ và $Y$. Cho $P$ là một điểm của đường thẳng $XY$ khác $X$ và $Y$. Một đường thẳng đi qua $P$ cắt $\Gamma_1$ tại hai điểm $A$ và $B$, và một đường thẳng thứ hai đi qua $P$ cắt $\Gamma_2$ tại hai điểm $C$ và $D$. Chứng minh rằng $A$, $B$, $C$, $D$ cùng nằm trên một đường tròn.
:::

*Từ hình vẽ đến ý tưởng.* Đường thẳng $XY$ đi qua $P$ và cắt cả hai đường tròn, nên tích dọc theo $XY$ nối hai đường tròn với nhau. Hãy vẽ cả trường hợp $P$ nằm giữa $X$ và $Y$: khi đó $P$ nằm giữa $A$ và $B$ và nằm giữa $C$ và $D$, và các dấu phù hợp với nhau, đúng như định lý đảo cần.

::: proof
Đường thẳng $XY$ chỉ gặp $\Gamma_1$ tại $X$ và $Y$ (@cor:cir-line-twice), nên $P$ không nằm trên $\Gamma_1$, và theo cùng cách đó, $P$ không nằm trên $\Gamma_2$. Vậy không điểm nào trong $A$, $B$, $C$, $D$ là $P$. Áp dụng @prop:rax-power cho ba đường thẳng, ta được
$$ \overline{PA} \cdot \overline{PB} = \operatorname{pow}(P, \Gamma_1) = \overline{PX} \cdot \overline{PY} = \operatorname{pow}(P, \Gamma_2) = \overline{PC} \cdot \overline{PD} . $$
Hai đường thẳng $AB$ và $CD$ khác nhau, nên theo @thm:rax-power-converse, bốn điểm cùng nằm trên một đường tròn.
:::

Chứng minh chỉ dùng một tính chất của $P$: điểm này có cùng phương tích đối với cả hai đường tròn. @sec:rax-axis tìm mọi điểm như thế.

::: check chk:rax-power
1. Một đường tròn có tâm $O$ và bán kính $5$, và $\lvert OP \rvert = 3$. Một dây cung đi qua $P$ có $\lvert PA \rvert = 2$. Tìm $\overline{PA} \cdot \overline{PB}$ và $\lvert PB \rvert$.
2. Các điểm $A$, $B$, $C$, $D$ nằm trên hai đường thẳng đi qua $P$, với $\overline{PA} = 2$, $\overline{PB} = 6$ trên một đường và $\overline{PC} = -3$, $\overline{PD} = -4$ trên đường kia. Bốn điểm này có cùng nằm trên một đường tròn không? Nếu $\overline{PD} = 4$ thì sao?
3. Trong @ex:rax-two-chords, $P$ có thể nằm bên trong $\Gamma_1$ và bên ngoài $\Gamma_2$ không?
:::
