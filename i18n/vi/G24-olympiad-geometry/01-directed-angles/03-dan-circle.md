---
title: "Bốn điểm trên một đường tròn"
source: content/G24-olympiad-geometry/01-directed-angles/03-dan-circle.md
source_hash: "2195eacf"
translator: agent
reviewed_by: ""
---

Bài toán mở đầu đã dùng hai kết quả của S16 về bốn điểm trên một đường tròn. Từ hai điểm nằm cùng phía đối với một dây cung, ta nhìn dây cung đó dưới hai góc bằng nhau (@cor:cir-same-arc), còn trong một tứ giác nội tiếp lồi, tổng hai góc đối bằng $180^\circ$ (@thm:cir-cyclic). Hình vẽ quyết định ta phải dùng kết quả nào. Trong mục này, cả hai kết quả, cùng với các định lý đảo của chúng, trở thành một đẳng thức duy nhất giữa các góc định hướng. Ta nói các điểm *cùng nằm trên một đường tròn* khi có một đường tròn đi qua tất cả các điểm đó.

S16 chứng minh điều ngược lại của @cor:cir-same-arc dưới dạng một bài tập. Ta phát biểu nó thành một bổ đề, vì chứng minh tiếp theo dùng nó hai lần.

::: lemma lem:dan-arc-converse (Hai góc bằng nhau ở cùng một phía) {lean="none: G24 không viết Lean; bổ đề là một chứng minh ở phổ thông từ các tiên đề của S16"}
Cho $A \ne B$, và cho $X$ và $Y$ là hai điểm nằm cùng phía đối với đường thẳng $AB$ với $\angle AXB = \angle AYB$. Khi đó $Y$ nằm trên đường tròn $\Gamma$ đi qua $A$, $B$ và $X$.
:::

::: proof
Đây là @exr:cir-arc-locus của S16 với $C = X$, và S16 cho lời giải đầy đủ của nó. Tia đi từ trung điểm của $AB$ qua $Y$ cắt $\Gamma$ tại một điểm mà từ đó ta nhìn $AB$ dưới góc $\angle AXB$, và một góc ngoài cho thấy điểm này chính là $Y$.
:::

## Một định lý cho cả hai hình vẽ

::: theorem thm:dan-concyclic (Bốn điểm trên một đường tròn) {lean="none: G24 không viết Lean; Mathlib có kết quả này dưới tên EuclideanGeometry.concyclic_of_two_zsmul_oangle_eq_of_not_collinear và EuclideanGeometry.Cospherical.two_zsmul_oangle_eq"}
Cho $A \ne B$, và cho $X$ và $Y$ là hai điểm không nằm trên đường thẳng $AB$. Khi đó $A$, $B$, $X$ và $Y$ cùng nằm trên một đường tròn khi và chỉ khi
$$ \measuredangle AXB \equiv \measuredangle AYB . $$
:::

@fig:dan-two-cases cho thấy hai hình vẽ mà định lý gộp lại làm một. Trong chứng minh, hai trường hợp của S16 xuất hiện. Chứng minh của @prop:dan-centre dùng chúng thêm một lần nữa. Sau đó, chương này không cần đến chúng.

::: figure fig:dan-two-cases {fig=g24-dan-two-cases width=0.85}
Hai hình vẽ của định lý. Trong (a), $X$ và $Y$ nằm cùng phía đối với $AB$, và $\angle AXB = \angle AYB$. Trong (b), chúng nằm khác phía, và $\angle AXB + \angle AYB = 180^\circ$. Trong cả hai hình vẽ, $\measuredangle AXB \equiv \measuredangle AYB$.
:::

Trước hết ta chuyển đẳng thức sang góc thông thường. Sau đó ta xét trường hợp cùng phía và trường hợp khác phía.

::: proof
Nếu $X = Y$ thì không có gì phải chứng minh, vì ba điểm không thẳng hàng luôn nằm trên một đường tròn (@prop:cir-three-points). Giả sử $X \ne Y$. Theo @lem:dan-orientation, $X$ và $Y$ nằm cùng phía đối với $AB$ khi và chỉ khi $A, X, B$ và $A, Y, B$ chạy cùng chiều. Vậy @prop:dan-signed cho $\measuredangle AXB \equiv s\angle AXB$ và $\measuredangle AYB \equiv \pm s\angle AYB$, với dấu $+$ khi hai điểm nằm cùng phía và dấu $-$ khi chúng nằm khác phía. Cả hai góc nằm giữa $0^\circ$ và $180^\circ$. Vậy đẳng thức của định lý có nghĩa là $\angle AXB = \angle AYB$ khi $X$ và $Y$ nằm cùng phía, và là $\angle AXB + \angle AYB = 180^\circ$ khi chúng nằm khác phía.

*Cùng phía.* Nếu bốn điểm cùng nằm trên một đường tròn thì hai góc bằng nhau theo @cor:cir-same-arc. Nếu hai góc bằng nhau thì bốn điểm cùng nằm trên một đường tròn theo @lem:dan-arc-converse.

*Khác phía, bốn điểm cùng nằm trên một đường tròn.* Gọi $O$ là tâm của đường tròn. Nếu $AB$ là đường kính thì cả hai góc bằng $90^\circ$ theo @cor:cir-semicircle (a). Nếu không thì $O$ không nằm trên $AB$, và một trong hai điểm $X$, $Y$ nằm cùng phía với $O$. Khi đó @thm:cir-inscribed (a) và (b) cho hai góc $\tfrac12 \angle AOB$ và $180^\circ - \tfrac12 \angle AOB$, với tổng bằng $180^\circ$.

*Khác phía, tổng bằng $180^\circ$.* Gọi $\Gamma$ là đường tròn đi qua $A$, $B$ và $X$, và gọi $M$ là trung điểm của $AB$. Điểm $M$ nằm bên trong $\Gamma$ (@lem:cir-inside), nên khoảng cách từ tâm đến đường thẳng $XM$ nhỏ hơn bán kính. Vậy đường thẳng này cắt lại $\Gamma$ tại một điểm $Z$ (@prop:cir-line-distance (c)), và $M$ nằm giữa $X$ và $Z$ theo @lem:cir-inside. Đoạn thẳng $XZ$ cắt $AB$, nên $Z$ nằm cùng phía với $Y$ theo Tiên đề 3 (a) của @def:prf-axiom-plane. Trường hợp trước cho $\angle AXB + \angle AZB = 180^\circ$, nên $\angle AZB = \angle AYB$. Theo @lem:dan-arc-converse, $Y$ nằm trên đường tròn đi qua $A$, $B$ và $Z$, và đường tròn đó là $\Gamma$ theo @prop:cir-three-points.
:::

Một đường thẳng cắt một đường tròn tại nhiều nhất hai điểm (@cor:cir-line-twice), nên trong bốn điểm khác nhau của một đường tròn không có ba điểm nào thẳng hàng. Vì vậy có thể dùng định lý với bất kỳ hai điểm nào trong bốn điểm đó làm $A$ và $B$. Khi $X$ nằm trên đường thẳng $AB$, hãy dùng @cor:dan-collinear thay cho định lý.

## Tiếp tuyến và tâm

Cho một điểm $C'$ của đường tròn đi qua $A$, $B$ và $C$ chạy về phía $A$. Theo @thm:dan-concyclic, $\measuredangle AC'B \equiv \measuredangle ACB$ với mỗi vị trí. Đường thẳng $C'B$ tiến gần đến $AB$, còn đường thẳng chứa dây cung $C'A$ tiến gần đến tiếp tuyến $t$ tại $A$ (@fig:dan-tangent-limit). Trong giới hạn, ta chờ đợi $\measuredangle(t, AB) \equiv \measuredangle ACB$.

::: figure fig:dan-tangent-limit {fig=g24-dan-tangent-limit width=0.85}
Tiếp tuyến là một giới hạn. Các dây cung $AC'$ tiến gần đến tiếp tuyến $t$ tại $A$ khi $C'$ chạy về phía $A$. Góc định hướng từ $t$ đến $AB$ bằng $\measuredangle ACB$.
:::

::: proposition prop:dan-tangent (Tiếp tuyến) {lean="none: G24 không viết Lean; mệnh đề là định lý ở phổ thông về góc tạo bởi tiếp tuyến và dây cung, có thêm dấu"}
Cho $A$, $B$ và $C$ là ba điểm khác nhau của một đường tròn, và cho $t$ là một đường thẳng đi qua $A$. Khi đó $t$ là tiếp tuyến tại $A$ khi và chỉ khi $\measuredangle(t, AB) \equiv \measuredangle ACB$.
:::

::: proof
Giả sử $t$ là tiếp tuyến. Nó chỉ cắt đường tròn tại $A$, nên $t \ne AB$, và $t$ có điểm ở cả hai phía của $AB$. Gọi $T$ là một điểm của $t$ nằm khác phía với $C$ đối với $AB$. Theo @thm:cir-tangent-chord, $\angle TAB = \angle ACB$. Bộ ba $T, A, B$ chạy cùng chiều với $A, B, T$. Bộ ba này chạy ngược chiều với $A, B, C$ theo @lem:dan-orientation (b), nên chạy cùng chiều với $A, C, B$. Theo @prop:dan-signed, $\measuredangle(t, AB) = \measuredangle TAB \equiv \measuredangle ACB$.

Ngược lại, giả sử $\measuredangle(t, AB) \equiv \measuredangle ACB$. Tiếp tuyến $t_0$ tại $A$ tồn tại theo @thm:cir-tangent-radius (a), và phần thứ nhất cho $\measuredangle(t_0, AB) \equiv \measuredangle ACB$. Vậy $\measuredangle(t_0, t) \equiv 0$ theo các quy tắc (i) và (ii), và $t_0 = t$ theo quy tắc (iii), vì cả hai đường thẳng đi qua $A$.
:::

::: proposition prop:dan-centre (Góc ở tâm) {lean="none: G24 không viết Lean; mệnh đề là định lý góc nội tiếp có thêm dấu"}
Cho $A$, $B$ và $C$ là ba điểm khác nhau của một đường tròn tâm $O$. Khi đó $\measuredangle AOB \equiv 2\measuredangle ACB$.
:::

::: proof
Vế phải có nghĩa: nếu $x \equiv y$ thì $2x \equiv 2y$. Nếu $AB$ là đường kính thì hai đường thẳng $OA$ và $OB$ trùng nhau, nên $\measuredangle AOB \equiv 0$, và $2\measuredangle ACB \equiv 2 \cdot 90^\circ \equiv 0$ theo @cor:cir-semicircle (a). Nếu không, viết $\measuredangle AOB \equiv s\angle AOB$ như trong @prop:dan-signed. Nếu $C$ nằm cùng phía với $O$ thì hai bộ ba $A, C, B$ và $A, O, B$ chạy cùng chiều, và @thm:cir-inscribed (a) cho $2\measuredangle ACB \equiv 2s \cdot \tfrac12\angle AOB = s\angle AOB$. Nếu $C$ nằm ở phía bên kia thì hai bộ ba chạy ngược chiều nhau, và @thm:cir-inscribed (b) cho $2\measuredangle ACB \equiv -2s(180^\circ - \tfrac12\angle AOB) \equiv s\angle AOB$.
:::

::: pitfall pit:dan-halving (Không bao giờ chia cho 2)
Từ $\measuredangle AOB \equiv 2\measuredangle ACB$, ta dễ muốn viết $\measuredangle ACB \equiv \tfrac12 \measuredangle AOB$. Điều này sai. Đồng dư thức $2x \equiv 2y$ nói rằng $2x - 2y$ là một bội của $180^\circ$, nên $x - y$ là một bội của $90^\circ$: hoặc $x \equiv y$, hoặc $x \equiv y + 90^\circ$. Với một đường kính $AB$, $\measuredangle AOB \equiv 0$, và một nửa của nó sẽ cho $\measuredangle ACB \equiv 0$, nhưng giá trị đúng là $90^\circ$. Hãy giữ thừa số 2 ở cả hai vế, hoặc tìm nửa đúng bằng @prop:dan-signed.
:::

## Ảnh đối xứng của trực tâm

::: example ex:dan-reflected-orthocentre (Ảnh đối xứng của trực tâm)
Cho $ABC$ là một tam giác không có góc vuông, với trực tâm $H$. Chứng minh rằng ảnh đối xứng $H'$ của $H$ qua đường thẳng $BC$ nằm trên đường tròn đi qua $A$, $B$ và $C$.
:::

Với một tam giác nhọn, hình vẽ cho thấy $H'$ nằm trên cung $BC$ không chứa $A$. Chứng minh ở phổ thông tìm được $\angle BH'C = \angle BHC = 180^\circ - \angle A$, rồi cần biết hai điểm nằm khác phía. Khi góc tại $B$ tù, điểm $H'$ rơi vào cung kia, và phải sửa lại chứng minh. Với góc định hướng, phép đối xứng đổi dấu góc (@prop:dan-reflection), và @ex:dan-orthocentre cho góc tại $H$, nên chỉ cần một dòng tính toán.

::: proof
Theo @ex:dan-orthocentre, $H \ne B$ và $H \ne C$. Ngoài ra $H$ không nằm trên $BC$. Nếu không, $H$ là chân đường cao kẻ từ $A$, và nó cũng nằm trên đường cao kẻ từ $B$, nhưng đường cao này chỉ cắt $BC$ tại $B$. Gọi $\sigma$ là phép đối xứng qua $BC$. Nó giữ nguyên $B$ và $C$, nên nó biến hai đường thẳng $HB$ và $HC$ thành $H'B$ và $H'C$, và $H'$ không nằm trên $BC$. Theo @prop:dan-reflection (b), @ex:dan-orthocentre và quy tắc (i),
$$ \measuredangle BH'C \equiv -\measuredangle BHC \equiv -\measuredangle CAB \equiv \measuredangle BAC . $$
Dùng @thm:dan-concyclic với dây cung $BC$ và hai điểm $H'$, $A$ không nằm trên đường thẳng $BC$, ta được $B$, $C$, $H'$ và $A$ cùng nằm trên một đường tròn.
:::

::: check chk:dan-circle
1. Các điểm $A$, $X$, $B$ chạy theo chiều kim đồng hồ và $\angle AXB = 70^\circ$. Điểm $Y$ nằm trên đường tròn $ABX$, ở phía bên kia của $AB$. Tìm $\measuredangle AYB$ và $\angle AYB$.
2. $2\measuredangle(\ell, m) \equiv 0$ cho biết điều gì về hai đường thẳng $\ell$ và $m$?
3. Tiếp tuyến tại $A$ của đường tròn đi qua $A$, $B$ và $C$ song song với $BC$. Bạn có thể nói gì về tam giác $ABC$?
:::
