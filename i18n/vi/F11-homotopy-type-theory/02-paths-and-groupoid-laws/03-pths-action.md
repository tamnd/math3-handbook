---
title: "Ánh xạ tác động lên đường"
source: content/F11-homotopy-type-theory/02-paths-and-groupoid-laws/03-pths-action.md
source_hash: "945789b1"
translator: agent
reviewed_by: ""
---

Một ánh xạ liên tục chuyển đường thành đường, và một đồng luân giữa hai ánh xạ cho một họ các đường, mỗi điểm một đường. Trong lý thuyết kiểu, điều thứ nhất là $\mathrm{ap}$ của F7 (@prop:idty-ap), được định nghĩa bằng quy nạp đường với $\mathrm{ap}_f(\mathrm{refl}_x) \equiv \mathrm{refl}_{f(x)}$. Mục này đưa ra các luật của nó, dạng phụ thuộc $\mathrm{apd}$, và các đồng luân cùng hình vuông tự nhiên của chúng.

## Các luật của ap

::: proposition prop:pths-ap-laws (Các luật của ap) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $f : A \to B$ và $g : B \to C$, và cho $p : x = y$ và $q : y = z$ trong $A$. Có các đường

1. $\mathrm{ap}_f(p \bullet q) = \mathrm{ap}_f(p) \bullet \mathrm{ap}_f(q)$,
2. $\mathrm{ap}_f(p^{-1}) = \mathrm{ap}_f(p)^{-1}$,
3. $\mathrm{ap}_g(\mathrm{ap}_f(p)) = \mathrm{ap}_{g \circ f}(p)$,
4. $\mathrm{ap}_{\mathrm{id}_A}(p) = p$.
:::

::: proof
Phần 1 và phần 2 có trong @prop:idty-ap. Với phần 1, ta ghi lại cách chứng minh diễn ra với phép nối $\bullet$ của chương này. Theo quy nạp đường có gốc theo $q$, ta lấy $q \equiv \mathrm{refl}_y$. Khi đó vế trái là $\mathrm{ap}_f(p)$, và vế phải là $\mathrm{ap}_f(p) \bullet \mathrm{refl} \equiv \mathrm{ap}_f(p)$. Vậy $\mathrm{refl}$ chứng minh phần này. Trong các phần 2, 3 và 4, ta dùng quy nạp đường theo $p$. Khi $p \equiv \mathrm{refl}_x$, cả hai vế đều rút gọn về $\mathrm{refl}$, nên $\mathrm{refl}$ chứng minh từng phần.
:::

Phần 1 và phần 3 nói rằng $\mathrm{ap}$ tương thích với phép nối đường và với hợp thành của các hàm.

## Hàm phụ thuộc

Cho $P : A \to \mathcal{U}$ là một họ và $f : \prod_{x : A} P(x)$. Với $p : x = y$, hai giá trị $f(x) : P(x)$ và $f(y) : P(y)$ nằm trong hai kiểu khác nhau. Vì vậy một đường $f(x) = f(y)$ không có nghĩa. Trước hết ta chuyển $f(x)$ dọc theo $p$ vào $P(y)$, bằng phép vận chuyển của F7 (@def:idty-transport), rồi mới so sánh.

::: definition def:pths-apd (Tác động phụ thuộc lên đường) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $P : A \to \mathcal{U}$, $f : \prod_{x : A} P(x)$ và $p : x = y$. **Tác động phụ thuộc lên đường** của $f$ là đường
$$\mathrm{apd}_f(p) : \mathrm{transport}^P(p, f(x)) = f(y),$$
được định nghĩa bằng quy nạp đường có gốc theo $p$ với $\mathrm{apd}_f(\mathrm{refl}_x) := \mathrm{refl}_{f(x)}$.
:::

Trường hợp cơ sở đúng kiểu, vì $\mathrm{transport}^P(\mathrm{refl}_x, u) \equiv u$ theo quy tắc tính của phép vận chuyển. @sec:pths-transport đọc $\mathrm{apd}_f(p)$ như một đường nằm trên $p$.

## Đồng luân

::: definition def:pths-homotopy (Đồng luân) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $P : A \to \mathcal{U}$ và $f, g : \prod_{x : A} P(x)$. Một **đồng luân giữa các hàm** từ $f$ tới $g$ là một phần tử của
$$f \sim g := \prod_{x : A} \bigl(f(x) = g(x)\bigr).$$
:::

Một đồng luân là một họ các đường, mỗi điểm một đường. Nó không phải là một đường $f = g$ trong kiểu hàm. Một đường $h : f = g$ cho một đồng luân: tại $x$, lấy $\mathrm{ap}_{\mathrm{ev}_x}(h)$, trong đó $\mathrm{ev}_x(k) := k(x)$. Chiều ngược lại là tính ngoại diên của hàm, và đó không phải là một quy tắc của lý thuyết. Chương 4 suy ra nó từ tính đơn trị.

Các đồng luân có những phép toán của các đường, thực hiện tại từng điểm: $x \mapsto \mathrm{refl}_{f(x)}$ là một đồng luân $f \sim f$, và với $H : f \sim g$ và $K : g \sim k$ ta được $x \mapsto H(x)^{-1}$ và $x \mapsto H(x) \bullet K(x)$.

Kết quả tiếp theo liên hệ một đồng luân với tác động của hai hàm lên đường.

::: proposition prop:pths-naturality (Tính tự nhiên của đồng luân) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $f, g : A \to B$, $H : f \sim g$ và $p : x = y$ trong $A$. Khi đó có một đường
$$H(x) \bullet \mathrm{ap}_g(p) = \mathrm{ap}_f(p) \bullet H(y).$$
:::

Cả hai vế đều là đường từ $f(x)$ tới $g(y)$. Đó là hai lối đi dọc theo các cạnh của hình vuông trong @fig:pths-naturality.

::: figure fig:pths-naturality {fig=f11-pths-naturality width=0.6}
Hình vuông tự nhiên của một đồng luân $H : f \sim g$ trên một đường $p : x = y$. Cạnh trên là $\mathrm{ap}_f(p)$, cạnh dưới là $\mathrm{ap}_g(p)$, và hai cạnh đứng là $H(x)$ và $H(y)$. Đường $p$ được vẽ ở phía dưới.
:::

::: proof
Theo quy nạp đường có gốc theo $p$, ta có thể lấy $y \equiv x$ và $p \equiv \mathrm{refl}_x$. Khi đó $\mathrm{ap}_f(p) \equiv \mathrm{refl}$ và $\mathrm{ap}_g(p) \equiv \mathrm{refl}$. Vế trái là $H(x) \bullet \mathrm{refl} \equiv H(x)$, và vế phải là $\mathrm{refl} \bullet H(x)$. Vậy $\mathrm{lu}_{H(x)}^{-1}$ chứng minh mục tiêu.
:::

Ở đây hai vế không đối xứng: vế trái tính được, còn vế phải cần $\mathrm{lu}$. Với phép nối của cuốn sách năm 2013, cả hai vế đều cần một luật đơn vị.

Chương 3 dùng trường hợp $g$ là ánh xạ đồng nhất.

::: corollary cor:pths-homotopy-id (Đồng luân tới ánh xạ đồng nhất) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $f : A \to A$ và $H : f \sim \mathrm{id}_A$. Khi đó với mỗi $x : A$ có một đường $H(f(x)) = \mathrm{ap}_f(H(x))$.
:::

::: proof
Áp dụng @prop:pths-naturality với $g := \mathrm{id}_A$ và đường $p := H(x) : f(x) = x$. Mệnh đề này cho một đường
$$H(f(x)) \bullet \mathrm{ap}_{\mathrm{id}}(H(x)) = \mathrm{ap}_f(H(x)) \bullet H(x).$$
Theo @prop:pths-ap-laws phần 4, có một đường $\mathrm{ap}_{\mathrm{id}}(H(x)) = H(x)$, và $\mathrm{ap}$ của $t \mapsto H(f(x)) \bullet t$ áp dụng cho đường này đổi vế trái thành $H(f(x)) \bullet H(x)$. Bây giờ cả hai vế đều kết thúc bằng $H(x)$, và phần 2 của @prop:pths-cancel cho $H(f(x)) = \mathrm{ap}_f(H(x))$.
:::

::: check chk:pths-action

1. Cho $f : A \to B$ và $p : x = y$. Kiểu của $\mathrm{ap}_f(p^{-1}) \bullet \mathrm{ap}_f(p)$ là gì?
2. Khi $P$ là họ hằng với giá trị $B$, kiểu của $\mathrm{apd}_f(p)$ là gì?
3. Trong @prop:pths-naturality, lấy $f \equiv g$ và $H(x) := \mathrm{refl}_{f(x)}$. Đường thu được nói điều gì?
:::
