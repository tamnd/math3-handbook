---
title: "Định lý tình bạn"
source: content/D3-graph-theory/11-strongly-regular/06-srg-friendship.md
source_hash: "461ca406"
translator: agent
reviewed_by: ""
---

Bây giờ ta trở lại bữa tiệc ở phần mở đầu. Một đồ thị có ít nhất hai đỉnh, trong đó hai đỉnh phân biệt bất kỳ có đúng một đỉnh kề chung, là một **đồ thị tình bạn**.

::: definition def:srg-windmill (Đồ thị cối xay gió)
Với $m \ge 1$, **đồ thị cối xay gió** với $m$ cánh gồm $m$ tam giác có một đỉnh chung, là tâm của nó, và không có đỉnh chung nào khác. Nó có $2m + 1$ đỉnh.
:::

::: lean def:srg-windmill
:::

Mọi cối xay gió đều là một đồ thị tình bạn (@fig:srg-windmill). Hai đỉnh của cùng một cánh có đỉnh thứ ba của cánh làm đỉnh kề chung. Hai đỉnh của hai cánh khác nhau có tâm làm đỉnh kề chung. Tâm và một đỉnh khác $x$ có đỉnh còn lại của cánh chứa $x$.

::: figure fig:srg-windmill {fig=d3-srg-windmill width=0.8}
(a) Đồ thị cối xay gió với 4 cánh. Hai đỉnh $x$ và $y$ của hai cánh khác nhau có tâm $w$ là đỉnh kề chung duy nhất. (b) Cùng đồ thị đó sau khi xóa $w$: 8 đỉnh còn lại tạo thành một cặp ghép hoàn hảo.
:::

::: theorem thm:srg-friendship (Định lý tình bạn) {lean="none: proved only in the Archive of Mathlib as `Theorems100.friendship_theorem`, which math3-lean does not import; a copy is long"}
Mọi đồ thị tình bạn hữu hạn đều là một đồ thị cối xay gió.
:::

Chứng minh có hai bước. Bước thứ nhất là một lập luận đếm, và bước thứ hai dùng các trị riêng.

::: proposition prop:srg-friendship-regular (Đồ thị tình bạn không có tâm) {lean="none: proved only in the Archive of Mathlib, which math3-lean does not import; a copy is long"}
Cho $G$ là một đồ thị tình bạn hữu hạn. Khi đó:

1. $G$ không có chu trình độ dài 4;
2. hai đỉnh không kề nhau có cùng bậc;
3. nếu không có đỉnh nào kề với mọi đỉnh còn lại, thì $G$ chính quy.
:::

::: proof
1. Hai đỉnh đối diện của một chu trình độ dài 4 sẽ có hai đỉnh kề chung.
2. Cho $u$ và $v$ không kề nhau. Với $x \in N(u)$, $x \ne v$, nên $x$ và $v$ có đúng một đỉnh kề chung $\phi(x)$, và $\phi(x) \in N(v)$ (@fig:srg-friendship-proof). Khi đó $\phi(x) \ne u$, vì $u \notin N(v)$. Nếu $\phi(x) = \phi(x') = y$ với $x \ne x'$, thì $u$ và $y$ có hai đỉnh kề chung $x$ và $x'$, điều này sai. Vậy $\phi$ là một đơn ánh từ $N(u)$ vào $N(v)$, và $\deg u \le \deg v$. Theo tính đối xứng, các bậc bằng nhau.
3. Theo 2, bậc không đổi dọc theo mỗi cạnh của phần bù $\bar G$. Giả sử $\bar G$ không liên thông, với một thành phần $X$ và phần còn lại $Y$. Trong $G$ mọi đỉnh của $X$ kề với mọi đỉnh của $Y$. Nếu cả hai phía đều có hai đỉnh, $G$ sẽ chứa một chu trình độ dài 4. Vậy một phía chỉ có một đỉnh, và đỉnh này kề với mọi đỉnh còn lại. Do đó, nếu không có đỉnh nào như vậy, $\bar G$ liên thông và $G$ chính quy.
:::

::: figure fig:srg-friendship-proof {fig=d3-srg-friendship-proof width=0.6}
Ánh xạ $\phi$ trong chứng minh của @prop:srg-friendship-regular. Hai đỉnh $u$ và $v$ không kề nhau. Mỗi đỉnh kề $x$ của $u$ đi tới đỉnh kề chung $\phi(x)$ của $x$ và $v$, vẽ bên dưới nó. Hai đỉnh kề của $u$ có cùng ảnh sẽ tạo thành một chu trình độ dài 4 cùng với $u$.
:::

::: proof (Chứng minh của @thm:srg-friendship)
Trước hết giả sử có một đỉnh $w$ kề với mọi đỉnh còn lại. Cho $x \ne w$. Hai đỉnh $x$ và $w$ có đúng một đỉnh kề chung, và mọi đỉnh khác $w$ đều là đỉnh kề của $w$. Vậy $x$ có đúng một đỉnh kề khác $w$. Do đó đồ thị $G - w$ là một cặp ghép hoàn hảo, và $G$ là một cối xay gió với tâm $w$.

Bây giờ giả sử không có đỉnh nào kề với mọi đỉnh còn lại. Theo @prop:srg-friendship-regular, $G$ là $k$-chính quy với một $k$ nào đó. $G$ không đầy đủ, vì $K_n$ với $n \ge 3$ có một đỉnh kề với mọi đỉnh còn lại và $K_2$ không phải là đồ thị tình bạn. Hai đỉnh bất kỳ có một đỉnh kề chung, nên $G$ là chính quy mạnh với các tham số $(n, k, 1, 1)$ và liên thông. @eq:srg-relation cho $k(k - 2) = n - k - 1$, nên $n = k^2 - k + 1$. Với $k \le 2$ điều này cho $n \le 3$. Đồ thị tình bạn duy nhất có nhiều nhất 3 đỉnh là $K_3$, và nó có một đỉnh kề với mọi đỉnh còn lại. Vậy $k \ge 3$.

Ở đây $a - c = 0$ và $\Delta = 4(k - 1)$. Các tham số không phải của một đồ thị hội nghị, vốn có $a = c - 1$. Vậy theo @thm:srg-integrality, $m = \sqrt{k - 1}$ là số nguyên, và $r = m$, $s = -m$. Theo @eq:srg-multiplicities, $g - f = 2k/(2m) = (m^2 + 1)/m$. Đây là một số nguyên, nên $m$ chia hết $m^2 + 1$ và do đó chia hết 1. Vậy $m = 1$ và $k = 2$, trái với $k \ge 3$. Vậy trường hợp này không xảy ra.
:::

Hàm `Friendship` trong `examples/D3/srg` kiểm tra tính chất tình bạn. Các phép thử chạy nó trên mọi đồ thị có nhãn với nhiều nhất 7 đỉnh, và 122 đồ thị qua được. Một đồ thị là đồ thị một đỉnh, qua được vì nó không có cặp đỉnh nào. Các đồ thị còn lại là $1 + 15 + 105$ cối xay gió có nhãn. Một cối xay gió 5 đỉnh có 15 cách gán nhãn: 5 cách chọn tâm và 3 cặp ghép của bốn đỉnh còn lại. Tương tự, một cối xay gió 7 đỉnh có $7 \cdot 15 = 105$ cách.

Định lý cần đồ thị hữu hạn. Có một đồ thị tình bạn vô hạn không phải là cối xay gió (@exr:srg-infinite-friendship). Bước thứ hai của chứng minh đếm các trị riêng cùng với bội của chúng, và việc này cần một đồ thị hữu hạn.

::: check chk:srg-friendship
1. Kiểm tra rằng đồ thị cối xay gió với 2 cánh có đúng một đỉnh kề chung với mỗi cặp trong 10 cặp đỉnh của nó.
2. Một đồ thị tình bạn có 9 đỉnh. Nó có bao nhiêu cạnh?
3. Bước nào của chứng minh không đúng với đồ thị $C_4$, và vì sao $C_4$ không phải là đồ thị tình bạn?
:::
