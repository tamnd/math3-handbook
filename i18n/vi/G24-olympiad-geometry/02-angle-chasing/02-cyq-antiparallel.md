---
title: "Hai đường thẳng đối song"
source: content/G24-olympiad-geometry/02-angle-chasing/02-cyq-antiparallel.md
source_hash: "97520491"
translator: agent
reviewed_by: ""
---

Hãy vẽ một tam giác nhọn $ABC$ với tâm đường tròn ngoại tiếp $O$, và đường thẳng $EF$ đi qua chân của hai đường cao. Đường thẳng $AO$ có vẻ vuông góc với $EF$. Mối liên hệ giữa chúng là một đường thẳng thứ ba, tiếp tuyến của đường tròn ngoại tiếp tại $A$. Đẳng thức (1) của @sec:cyq-altitudes cho biết vị trí của $EF$ so với hai đường thẳng $AB$ và $AC$. Mục này đặt tên cho quan hệ đó.

## Những đường thẳng song song trong gương

Một đường thẳng song song với $BC$ tạo với $AB$ góc bằng góc mà $BC$ tạo với $AB$. Hãy lấy đối xứng của nó qua đường phân giác của góc tại $A$. Phép đối xứng này đổi chỗ hai đường thẳng $AB$ và $AC$ và đổi dấu các góc định hướng (@prop:dan-reflection). Ảnh là một đường thẳng $\ell$ với $\measuredangle(AB, \ell) \equiv -\measuredangle(AC, BC) \equiv \measuredangle(BC, CA)$. Một đường thẳng như thế song song với $BC$ khi nhìn trong gương.

::: definition def:cyq-antiparallel (Hai đường thẳng đối song) {lean="none: Mathlib có góc định hướng nhưng không có tên cho hai đường thẳng đối song"}
Cho $ABC$ là một tam giác. Một đường thẳng $\ell$ gọi là **đối song** với $BC$ đối với hai đường thẳng $AB$ và $AC$ nếu
$$ \measuredangle(AB, \ell) \equiv \measuredangle(BC, CA) . $$
:::

Hai đường thẳng đi qua $A$ có vai trò như nhau trong điều kiện này. Cộng $\measuredangle(\ell, AC)$ vào hai vế và dùng quy tắc cộng góc trong @prop:dan-laws: điều kiện trở thành $\measuredangle(AB, AC) \equiv \measuredangle(BC, CA) + \measuredangle(\ell, AC)$. Vì $\measuredangle(AB, AC) \equiv \measuredangle(AB, BC) + \measuredangle(BC, CA)$, điều kiện này cũng chính là
$$ \measuredangle(\ell, AC) \equiv \measuredangle(AB, BC) . $$
Theo (1), $\measuredangle(AB, EF) \equiv -\measuredangle(EF, AB) \equiv -\measuredangle(CA, BC) \equiv \measuredangle(BC, CA)$. Vậy đường thẳng $EF$ đối song với $BC$ với mọi tam giác không có góc vuông. Mọi đường thẳng đối song với $BC$ tạo với $AB$ cùng một góc định hướng, nên hai đường bất kỳ trong chúng song song hoặc trùng nhau, theo @prop:dan-laws. Kết quả sau đây tìm ra tất cả các đường đó.

::: proposition prop:cyq-antiparallel (Ba dạng của đường thẳng đối song) {lean="none: Mathlib có tiêu chuẩn bốn điểm cùng nằm trên một đường tròn với góc định hướng, nhưng không có đường thẳng đối song"}
Cho $ABC$ là một tam giác với đường tròn ngoại tiếp $\Gamma$, và gọi $t$ là tiếp tuyến của $\Gamma$ tại $A$.

(a) Tiếp tuyến $t$ đối song với $BC$.

(b) Một đường thẳng $\ell$ đối song với $BC$ khi và chỉ khi $\ell$ song song với $t$ hoặc trùng với $t$.

(c) Cho $\ell$ là một đường thẳng khác $BC$, cắt đường thẳng $AB$ tại $P$ và đường thẳng $AC$ tại $Q$, với $P \ne A$ và $Q \ne A$. Nếu $P \ne B$ và $Q \ne C$ thì $\ell$ đối song với $BC$ khi và chỉ khi $B$, $C$, $P$, $Q$ cùng nằm trên một đường tròn. Nếu $P = B$ thì $\ell$ đối song với $BC$ khi và chỉ khi đường tròn $BCQ$ tiếp xúc với đường thẳng $AB$ tại $B$. Nếu $Q = C$ thì $\ell$ đối song với $BC$ khi và chỉ khi đường tròn $BCP$ tiếp xúc với đường thẳng $AC$ tại $C$.
:::

@fig:cyq-antiparallel cho thấy tiếp tuyến $t$ và một đường đối song $PQ$ cùng với đường tròn của nó.

::: figure fig:cyq-antiparallel {fig=g24-cyq-antiparallel width=0.6}
Một đường tròn đi qua $B$ và $C$ cắt lại các đường thẳng chứa cạnh tại $P$ và $Q$. Đường thẳng $PQ$ đối song với $BC$: các cung đơn cho thấy $\angle APQ = \angle ACB$, và $PQ$ song song với tiếp tuyến $t$ tại $A$. Đường thẳng $AO$ vuông góc với $PQ$, và các cung kép cho thấy $AO$ và đường cao $AD$ tạo với hai cạnh kẻ từ $A$ những góc bằng nhau.
:::

::: proof
*(a)* Theo @prop:dan-tangent, $\measuredangle(t, AB) \equiv \measuredangle ACB = \measuredangle(CA, CB)$. Đổi dấu hai vế: $\measuredangle(AB, t) \equiv \measuredangle(CB, CA) = \measuredangle(BC, CA)$. Đó chính là định nghĩa.

*(b)* Theo (a) và định nghĩa, $\ell$ đối song với $BC$ khi và chỉ khi $\measuredangle(AB, \ell) \equiv \measuredangle(AB, t)$. Theo quy tắc cộng góc, điều này có nghĩa là $\measuredangle(t, \ell) \equiv 0$, và theo @prop:dan-laws, nó đúng khi và chỉ khi $\ell$ và $t$ song song hoặc trùng nhau.

*(c)* Trước hết ta xét các điểm. Đường thẳng $\ell$ không phải là $AB$, vì nó chứa $Q$, mà $Q$ không nằm trên $AB$ (do $Q \ne A$). Tương tự, $\ell$ không phải là $AC$. Hai điểm $P$ và $Q$ khác nhau, vì điểm chung của $AB$ và $AC$ là $A$.

Giả sử $P \ne B$ và $Q \ne C$. Khi đó bốn điểm $B$, $C$, $P$, $Q$ đôi một khác nhau. Đường thẳng $BQ$ không phải là $AB$, vì $Q$ không nằm trên $AB$, nên nó chỉ cắt $AB$ tại $B$, và $P$ không nằm trên nó. Nó cũng không phải là $AC$, vì $B$ không nằm trên $AC$, nên nó chỉ cắt $AC$ tại $Q$, và $C$ không nằm trên nó. Theo @thm:dan-concyclic, $B$, $C$, $P$, $Q$ cùng nằm trên một đường tròn khi và chỉ khi $\measuredangle BPQ \equiv \measuredangle BCQ$. Đường thẳng $PB$ là $AB$ và đường thẳng $CQ$ là $CA$, nên điều kiện này có nghĩa là $\measuredangle(AB, \ell) \equiv \measuredangle(BC, CA)$, chính là định nghĩa.

Giả sử $P = B$. Khi đó $Q \ne C$, vì nếu không thì $\ell = BC$. Các điểm $B$, $Q$, $C$ không thẳng hàng, vì đường thẳng $BC$ chỉ cắt $AC$ tại $C$. Theo @prop:dan-tangent cho đường tròn $BQC$, đường thẳng $AB$ đi qua $B$ tiếp xúc với đường tròn này khi và chỉ khi $\measuredangle(AB, BQ) \equiv \measuredangle BCQ = \measuredangle(BC, CA)$. Vì $BQ = \ell$, đây lại chính là định nghĩa. Trường hợp $Q = C$ được xét như vậy khi đổi vai trò của $B$ và $C$, và nó dùng dạng đối xứng $\measuredangle(\ell, AC) \equiv \measuredangle(AB, BC)$ của điều kiện.
:::

Với các góc thông thường, khi $P$ nằm bên trong cạnh $AB$ và $Q$ nằm bên trong cạnh $AC$, mệnh đề nói rằng $\angle APQ = \angle ACB$ và $\angle AQP = \angle ABC$. Thật vậy, định nghĩa và dạng đối xứng của nó cho $\measuredangle APQ \equiv \measuredangle BCA$ và $\measuredangle PQA \equiv \measuredangle ABC$. Viết $P - A = s(B - A)$ và $Q - A = t(C - A)$. Số $pv - qu$ của @def:dan-orientation cho $A$, $P$, $Q$ bằng $st$ lần số đó cho $A$, $B$, $C$. Nếu $st > 0$ thì $A$, $P$, $Q$ chạy cùng chiều với $A$, $B$, $C$, và do đó cùng chiều với $B$, $C$, $A$ và với $P$, $Q$, $A$ (@lem:dan-orientation (a)). Khi đó, theo @prop:dan-signed, các góc thông thường bằng nhau. Vậy hai đẳng thức đúng khi $P$ và $Q$ nằm trên các tia $AB$ và $AC$, hoặc khi cả hai nằm trên các tia đối. Nếu $st < 0$ thì các chiều ngược nhau, và $\angle APQ = 180^\circ - \angle ACB$. Khi các góc bằng nhau, tam giác $APQ$ đồng dạng với $ABC$ với hai đỉnh $P$ và $Q$ đổi chỗ cho nhau, theo @thm:smr-aa. Đó là dạng của đường thẳng đối song mà ta gặp ở trường phổ thông.

## Bán kính đường tròn ngoại tiếp và đường cao

Tiếp tuyến tại $A$ vuông góc với $AO$, còn các đường thẳng đối song thì song song với tiếp tuyến. Điều này trả lời câu hỏi ở phần mở đầu, như @fig:cyq-antiparallel cho thấy.

::: proposition prop:cyq-circumradius-altitude (Bán kính đường tròn ngoại tiếp và đường cao) {lean="none: Mathlib có tâm đường tròn ngoại tiếp và đường cao nhưng không có quan hệ này"}
Cho $ABC$ là một tam giác với tâm đường tròn ngoại tiếp $O$, và gọi $D$ là chân đường cao kẻ từ $A$.

(a) $\measuredangle(AB, AO) \equiv \measuredangle(AD, AC)$. Vậy phép đối xứng qua đường phân giác của góc tại $A$ biến đường thẳng $AO$ thành đường thẳng $AD$.

(b) Mọi đường thẳng đối song với $BC$ đều vuông góc với $AO$. Đặc biệt, nếu tam giác không có góc vuông thì $AO \perp EF$.
:::

::: proof
Gọi $t$ là tiếp tuyến tại $A$. Theo @thm:cir-tangent-radius (b), $t \perp AO$.

*(a)* Theo @prop:cyq-antiparallel (a) và các quy tắc trong @prop:dan-laws,
$$ \measuredangle(AB, AO) \equiv \measuredangle(AB, t) + \measuredangle(t, AO) \equiv \measuredangle(BC, CA) + 90^\circ . $$
Ta cũng có $AD \perp BC$, nên $\measuredangle(AD, AC) \equiv \measuredangle(AD, BC) + \measuredangle(BC, CA) \equiv 90^\circ + \measuredangle(BC, CA)$. Hai kết quả trùng nhau. Gọi $\sigma$ là phép đối xứng qua đường phân giác của góc tại $A$. Nó đổi chỗ hai đường thẳng $AB$ và $AC$ và đổi dấu các góc định hướng (@prop:dan-reflection). Vậy $\sigma$ biến $AO$ thành một đường thẳng $m$ đi qua $A$ với $\measuredangle(AC, m) \equiv -\measuredangle(AB, AO) \equiv \measuredangle(AC, AD)$. Khi đó $\measuredangle(m, AD) \equiv 0$, và hai đường thẳng đi qua $A$ có tính chất này thì trùng nhau (@prop:dan-laws). Vậy $m = AD$.

*(b)* Một đường thẳng đối song với $BC$ thì song song hoặc trùng với $t$ theo @prop:cyq-antiparallel (b), và $t \perp AO$. Vậy đường thẳng đó vuông góc với $AO$. Đường thẳng $EF$ đối song với $BC$ theo (1).
:::

Hai đường thẳng đi qua một đỉnh và đối xứng với nhau qua đường phân giác của góc tại đỉnh đó gọi là hai đường đẳng giác.

::: check chk:cyq-antiparallel
1. Trong một tam giác có $\angle B = 50^\circ$ và $\angle C = 60^\circ$, một đường thẳng cắt các cạnh $AB$ và $AC$ tại hai điểm $P$ và $Q$ nằm bên trong các cạnh, với $\angle APQ = 60^\circ$. $PQ$ có đối song với $BC$ không? $B$, $C$, $Q$, $P$ có cùng nằm trên một đường tròn không? Tìm $\angle AQP$.
2. Với những tam giác nào thì tiếp tuyến của đường tròn ngoại tiếp tại $A$ song song với $BC$?
3. Một tam giác có $\angle B = 50^\circ$ và $\angle C = 70^\circ$. Tìm góc giữa hai đường thẳng $AO$ và $AD$.
:::
