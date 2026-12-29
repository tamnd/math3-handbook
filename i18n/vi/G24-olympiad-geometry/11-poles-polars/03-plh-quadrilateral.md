---
title: "Tứ giác điều hòa"
source: content/G24-olympiad-geometry/11-poles-polars/03-plh-quadrilateral.md
source_hash: "a62b93c6"
translator: agent
reviewed_by: ""
---

Trong một tam giác $ABC$ với $\angle ABC \ne 90^\circ$, hai tiếp tuyến của đường tròn ngoại tiếp tại $A$ và $C$ cắt nhau tại một điểm nằm trên đường đối trung kẻ từ $B$ (@prop:lgt-symmedian-tangents). Gọi $D$ là giao điểm thứ hai của đường đối trung này với đường tròn. Khi đó $A$, $B$, $C$, $D$ là bốn điểm điều hòa trên đường tròn, và điều này giải thích vì sao hai tiếp tuyến xuất hiện ở đây.

::: definition def:plh-harmonic-quadrilateral (Tứ giác điều hòa) {lean="none: G24 không viết Lean; định nghĩa là giá trị trừ một của một tỉ số kép trên một đường tròn"}
Bốn điểm khác nhau $A$, $B$, $C$, $D$ của một đường tròn $\Gamma$ tạo thành một **tứ giác điều hòa** $ABCD$ khi $(A, C; B, D)_\Gamma = -1$.
:::

Theo @prop:plh-circle (b) và (c), điều này xảy ra khi và chỉ khi $A$ và $C$ tách $B$ và $D$, đồng thời
$$ \lvert AB \rvert \, \lvert CD \rvert = \lvert BC \rvert \, \lvert DA \rvert . $$ {#eq:plh-harmonic-sides}
Vậy $A$, $B$, $C$, $D$ nằm trên $\Gamma$ theo thứ tự này, và hai tích của các cặp cạnh đối diện bằng nhau. Quan hệ này không đổi khi ta đổi vai trò của hai cặp $\{A, C\}$ và $\{B, D\}$, nên $BCDA$ cũng là tứ giác điều hòa.

::: proposition prop:plh-harmonic-tangents (Hai tiếp tuyến và một dây cung) {lean="none: G24 không viết Lean; chứng minh dùng tam giác đồng dạng và bổ đề về điểm thứ tư"}
Cho $A$, $B$, $C$, $D$ là bốn điểm khác nhau của một đường tròn $\Gamma$ có tâm $O$ và bán kính $r$.

(a) Nếu $AC$ không phải là đường kính thì hai tiếp tuyến tại $A$ và $C$ cắt nhau tại một điểm $T$, và $ABCD$ là tứ giác điều hòa khi và chỉ khi $T$ nằm trên đường thẳng $BD$.

(b) Nếu $AC$ là đường kính thì $ABCD$ là tứ giác điều hòa khi và chỉ khi $BD \perp AC$, tức là khi $BD$ song song với các tiếp tuyến tại $A$ và $C$.
:::

@fig:plh-harmonic-quad cho thấy trường hợp (a).

::: figure fig:plh-harmonic-quad {fig=g24-plh-harmonic-quad width=0.7}
Một tứ giác điều hòa $ABCD$. Hai tiếp tuyến tại $A$ và $C$ cắt nhau tại điểm $T$ nằm trên đường thẳng $BD$ (được tô màu). Đường thẳng $BD$ là đường đối trung kẻ từ $B$ của tam giác $ABC$.
:::

::: proof
Trong cả hai trường hợp, ta tìm một điểm $D'$ của $\Gamma$, khác $A$, $B$, $C$, với $\lvert AB \rvert \, \lvert CD' \rvert = \lvert CB \rvert \, \lvert AD' \rvert$. Theo @prop:plh-circle (b), $\lvert (A, C; B, D')_\Gamma \rvert = 1$. Giá trị $1$ chỉ ứng với $D' = B$ (@lem:plh-fourth-point (c)), nên $(A, C; B, D')_\Gamma = -1$. Cũng theo bổ đề đó, $ABCD$ là tứ giác điều hòa khi và chỉ khi $D = D'$.

(a) Hai tiếp tuyến lần lượt vuông góc với $OA$ và $OC$ (@thm:cir-tangent-radius (b)), và $OA \nparallel OC$, nên chúng cắt nhau tại một điểm $T$. Mỗi tiếp tuyến chỉ gặp $\Gamma$ tại tiếp điểm của nó, nên $T$ không nằm trên $\Gamma$, và $\lvert OT \rvert^2 = r^2 + \lvert TA \rvert^2 > r^2$. Theo @thm:cir-equal-tangents, $\lvert TA \rvert = \lvert TC \rvert$.

Đường thẳng $TB$ không phải là tiếp tuyến. Thật vậy, giả sử nó là tiếp tuyến. Khi đó $\lvert TB \rvert = \lvert TA \rvert = \lvert TC \rvert$, và hai điểm $O \ne T$ cùng nằm trên đường trung trực của $AB$ và cùng nằm trên đường trung trực của $BC$. Vậy $A$ và $C$ đều là ảnh đối xứng của $B$ qua đường thẳng $OT$, và $A = C$, mâu thuẫn. Do đó $TB$ cắt lại $\Gamma$ tại một điểm $D' \ne B$. Tiếp tuyến $TA$ chỉ gặp $\Gamma$ tại $A$, nên $D' \ne A$, và tương tự $D' \ne C$.

Theo @prop:rax-power, $\overline{TB} \cdot \overline{TD'} = \lvert TA \rvert^2 > 0$. Vậy $D'$ nằm trên tia $TB$, và $\lvert TA \rvert / \lvert TB \rvert = \lvert TD' \rvert / \lvert TA \rvert$. Hai tam giác $TAB$ và $TD'A$ có cùng góc tại $T$, nên chúng đồng dạng theo @thm:smr-sas, và $\lvert AB \rvert / \lvert D'A \rvert = \lvert TA \rvert / \lvert TD' \rvert$. Tương tự, $\lvert CB \rvert / \lvert D'C \rvert = \lvert TC \rvert / \lvert TD' \rvert$. Hai vế phải bằng nhau, và ta được đẳng thức cần có của $D'$. Bây giờ $D = D'$ khi và chỉ khi $D$ nằm trên đường thẳng $TB$, vì đường thẳng này chỉ cắt $\Gamma$ tại $B$ và $D'$.

(b) Gọi $D'$ là ảnh đối xứng của $B$ qua đường thẳng $AC$. Điểm $D'$ nằm trên $\Gamma$, vì đường thẳng này đi qua $O$. Điểm $D'$ khác $B$, vì đường thẳng $AC$ chỉ cắt $\Gamma$ tại $A$ và $C$. Phép đối xứng giữ nguyên $A$ và $C$, nên $\lvert AD' \rvert = \lvert AB \rvert$ và $\lvert CD' \rvert = \lvert CB \rvert$, và $D' \notin \{A, C\}$. Đường thẳng đi qua $B$ và vuông góc với $AC$ chỉ cắt $\Gamma$ tại $B$ và $D'$. Vậy $D = D'$ khi và chỉ khi $BD \perp AC$.
:::

::: corollary cor:plh-harmonic-symmedian (Đường đối trung trong tứ giác điều hòa) {lean="none: G24 không viết Lean; hệ quả kết hợp hai mệnh đề"}
Nếu $ABCD$ là một tứ giác điều hòa thì đường thẳng $BD$ là đường đối trung kẻ từ $B$ của tam giác $ABC$.
:::

::: proof
Theo @cor:cir-semicircle (a), $\angle ABC = 90^\circ$ nếu $AC$ là đường kính. Ngược lại, nếu $\angle ABC = 90^\circ$ thì $B$ nằm trên đường tròn đường kính $AC$ (phần (b) của hệ quả đó), và theo @prop:cir-three-points, đường tròn này là $\Gamma$. Nếu $\angle ABC \ne 90^\circ$ thì hai tiếp tuyến tại $A$ và $C$ cắt nhau tại $T$. Điểm $T$ nằm trên $BD$ theo @prop:plh-harmonic-tangents (a), và nằm trên đường đối trung kẻ từ $B$ theo @prop:lgt-symmedian-tangents. Vì $T \ne B$, cả hai đường này đều là đường thẳng $BT$. Nếu $\angle ABC = 90^\circ$ thì cũng theo hai mệnh đề đó, đường thẳng $BD$ và đường đối trung đều đi qua $B$ và song song với các tiếp tuyến tại $A$ và $C$. Vậy chúng trùng nhau.
:::

Vì định nghĩa có tính đối xứng, $DB$ cũng là đường đối trung kẻ từ $D$ của tam giác $ADC$. Vậy đường đối trung kẻ từ $B$ của tam giác $ABC$ cắt lại đường tròn ngoại tiếp tại đúng điểm $D$ làm cho $ABCD$ trở thành tứ giác điều hòa.

::: check chk:plh-harmonic-quad

1. Hình vuông $ABCD$ có phải là tứ giác điều hòa không? Các tiếp tuyến tại $A$ và $C$ cắt đường thẳng $BD$ ở đâu?
2. Một tứ giác điều hòa $ABCD$ có $\lvert AB \rvert = 2$, $\lvert BC \rvert = 3$ và $\lvert CD \rvert = 4$. Tìm $\lvert DA \rvert$ và $\lvert AC \rvert \, \lvert BD \rvert$.
3. Trong tam giác $ABC$ với $\lvert AB \rvert = \lvert BC \rvert$, điểm $D$ nào làm cho $ABCD$ là tứ giác điều hòa?
:::
