---
title: "Ba định nghĩa của tương đương"
source: content/F11-homotopy-type-theory/03-equivalences-and-contractible-types/05-eqvt-adjoint.md
source_hash: "5afae8bf"
translator: agent
reviewed_by: ""
---

Một nghịch đảo kèm hai đồng luân có thể mang dữ liệu thừa, như @sec:eqvt-homotopies đã chỉ ra với $\mathrm{id}_A$. Mục này đưa ra hai khái niệm nữa. Một tương đương nửa liên hợp thêm một luật ràng buộc hai đồng luân với nhau. Một ánh xạ có thớ co rút được đòi hỏi mỗi thớ là co rút được, và nó không có đồng luân nào để chọn. Ta dựng mỗi loại trong ba loại dữ liệu này từ mỗi loại còn lại.

## Luật tam giác

Ta xem lại $\mathrm{id}_A$ với $g := \mathrm{id}_A$, $\eta(x) := \mathrm{refl}_x$ và $\varepsilon := \ell$, trong đó $\ell : \prod_{x : A} (x = x)$ là một họ vòng. Cả $\mathrm{ap}_{\mathrm{id}}(\eta(x))$ và $\varepsilon(\mathrm{id}(x))$ đều là các vòng tại $x$. Vòng thứ nhất là $\mathrm{refl}_x$ và vòng thứ hai là $\ell(x)$. Nếu ta đòi hỏi một đường giữa chúng với mỗi $x$, thì $\ell$ là $\mathrm{refl}$, sai khác một đồng luân, và dữ liệu thừa biến mất. Tổng quát, hai đường $\mathrm{ap}_f(\eta(x))$ và $\varepsilon(f(x))$ đều đi từ $f(g(f(x)))$ tới $f(x)$, và luật mới đòi hỏi một đường giữa chúng.

::: definition def:eqvt-half-adjoint (Tương đương nửa liên hợp) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $f : A \to B$. Một cấu trúc **tương đương nửa liên hợp** (half adjoint equivalence) trên $f$ là một phần tử của
$$\mathrm{isHAE}(f) := \sum_{g : B \to A} \sum_{\eta : g \circ f \sim \mathrm{id}_A} \sum_{\varepsilon : f \circ g \sim \mathrm{id}_B} \prod_{x : A} \bigl(\mathrm{ap}_f(\eta(x)) = \varepsilon(f(x))\bigr).$$
Ta viết $(g, \eta, \varepsilon, \tau)$ cho các phần tử của nó và gọi $\tau(x)$ là luật tam giác tại $x$.
:::

@fig:eqvt-triangle vẽ luật tam giác. Một tương đương liên hợp giữa các phạm trù có hai luật tam giác, còn ở đây ta chỉ đòi hỏi một trong hai, vì thế có từ “nửa”. Luật kia suy ra được từ luật này [@hottbook2013, Lemma 4.2.2].

::: figure fig:eqvt-triangle {fig=f11-eqvt-triangle width=0.75}
Luật tam giác tại một điểm $x$. Bên trái, trong $A$, đường $\eta(x)$ đi từ $g(f(x))$ tới $x$. Bên phải, trong $B$, ảnh $\mathrm{ap}_f(\eta(x))$ của nó và đường $\varepsilon(f(x))$ đều đi từ $f(g(f(x)))$ tới $f(x)$. Miền tô bóng ở giữa là đường $\tau(x)$ giữa hai đường đó.
:::

## Đổi một đồng luân

Mỗi nghịch đảo kèm hai đồng luân đều có thể biến thành một tương đương nửa liên hợp. Ta giữ $g$ và $\eta$, và thay $\varepsilon$.

::: theorem thm:eqvt-adjointify (Từ một nghịch đảo tới một tương đương nửa liên hợp) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $(g, \eta, \varepsilon)$ là một nghịch đảo kèm hai đồng luân của $f : A \to B$. Với $b : B$, đặt
$$\varepsilon'(b) := \varepsilon\bigl(f(g(b))\bigr)^{-1} \bullet \Bigl(\mathrm{ap}_f\bigl(\eta(g(b))\bigr) \bullet \varepsilon(b)\Bigr).$$
Khi đó $\varepsilon' : f \circ g \sim \mathrm{id}_B$, và có $\tau$ với $(g, \eta, \varepsilon', \tau) : \mathrm{isHAE}(f)$.
:::

::: proof
Trước hết là các kiểu. Viết $b_1 := f(g(b))$ và $b_2 := f(g(b_1))$. Khi đó $\varepsilon(b_1)^{-1} : b_1 = b_2$, tiếp theo $\mathrm{ap}_f(\eta(g(b))) : b_2 = b_1$, và cuối cùng $\varepsilon(b) : b_1 = b$. Vậy $\varepsilon'(b) : f(g(b)) = b$.

Kế hoạch cho phần còn lại: ta cố định $x : A$, viết $p := \mathrm{ap}_f(\eta(x))$ và $y := f(g(f(x)))$, rồi tính $\varepsilon'(f(x))$ qua ba bước cho tới khi nó trở thành $p$. Nghịch đảo của đường này là $\tau(x)$.

Bước 1 (hệ quả cho $\eta$). Ánh xạ $g \circ f : A \to A$ có đồng luân $\eta : g \circ f \sim \mathrm{id}_A$. Vậy @cor:pths-homotopy-id cho $\eta(g(f(x))) = \mathrm{ap}_{g \circ f}(\eta(x))$.

Bước 2 (các luật của ap). Áp dụng $\mathrm{ap}_f$ cho đường của Bước 1. Phần 3 của @prop:pths-ap-laws, dùng một lần theo chiều xuôi và một lần theo chiều ngược, cho
$$\mathrm{ap}_f\bigl(\mathrm{ap}_{g \circ f}(\eta(x))\bigr) = \mathrm{ap}_{f \circ g \circ f}(\eta(x)) = \mathrm{ap}_{f \circ g}(p).$$
Vậy $\mathrm{ap}_f(\eta(g(f(x)))) = \mathrm{ap}_{f \circ g}(p)$.

Bước 3 (tính tự nhiên của $\varepsilon$). Áp dụng @prop:pths-naturality cho $\varepsilon : f \circ g \sim \mathrm{id}_B$ và đường $p : y = f(x)$. Ta được $\varepsilon(y) \bullet \mathrm{ap}_{\mathrm{id}}(p) = \mathrm{ap}_{f \circ g}(p) \bullet \varepsilon(f(x))$, và phần 4 của @prop:pths-ap-laws biến $\mathrm{ap}_{\mathrm{id}}(p)$ thành $p$.

Bây giờ ta nối các bước lại. Mỗi bước đổi một phần của hợp thành, nhờ $\mathrm{ap}$ của ánh xạ điền vào các phần còn lại:
$$\begin{aligned} \varepsilon'(f(x)) &\equiv \varepsilon(y)^{-1} \bullet \bigl(\mathrm{ap}_f(\eta(g(f(x)))) \bullet \varepsilon(f(x))\bigr) \\ &= \varepsilon(y)^{-1} \bullet \bigl(\mathrm{ap}_{f \circ g}(p) \bullet \varepsilon(f(x))\bigr) \\ &= \varepsilon(y)^{-1} \bullet \bigl(\varepsilon(y) \bullet p\bigr) \\ &= \bigl(\varepsilon(y)^{-1} \bullet \varepsilon(y)\bigr) \bullet p = \mathrm{refl} \bullet p = p. \end{aligned}$$
Dòng thứ hai dùng các Bước 1 và 2, và dòng thứ ba dùng Bước 3. Dòng cuối dùng tính kết hợp, luật nghịch đảo và luật đơn vị $\mathrm{lu}_p$ của @def:pths-concatenation. Nghịch đảo của cả đường này là $\tau(x) : \mathrm{ap}_f(\eta(x)) = \varepsilon'(f(x))$.
:::

Với $\mathrm{id}_A$, $\eta := \lambda x.\, \mathrm{refl}_x$ và $\varepsilon := \ell$, đồng luân mới là $\varepsilon'(b) \equiv \ell(b)^{-1} \bullet (\mathrm{refl} \bullet \ell(b))$. Theo $\mathrm{lu}$ và luật nghịch đảo, đó là $\mathrm{refl}_b$, sai khác một đường. Vậy phép đổi này loại bỏ các vòng $\ell$, đúng như luật tam giác đòi hỏi.

::: example ex:eqvt-swap (Phép đổi chỗ của 2)
Cho $s : \mathbf{2} \to \mathbf{2}$ là phép đổi chỗ, với $s(0_{\mathbf{2}}) := 1_{\mathbf{2}}$ và $s(1_{\mathbf{2}}) := 0_{\mathbf{2}}$. Khi đó $s(s(x)) \equiv x$ với $x \equiv 0_{\mathbf{2}}$ và với $x \equiv 1_{\mathbf{2}}$, nhưng không đúng với một biến $x$. Định nghĩa $\eta(x) : s(s(x)) = x$ nhờ xét các trường hợp của $x$, với $\eta(0_{\mathbf{2}}) := \mathrm{refl}$ và $\eta(1_{\mathbf{2}}) := \mathrm{refl}$. Khi đó $(s, \eta, \eta)$ là một nghịch đảo kèm hai đồng luân của $s$. Đồng luân mới tại $0_{\mathbf{2}}$ được tính thành
$$\varepsilon'(0_{\mathbf{2}}) \equiv \eta(0_{\mathbf{2}})^{-1} \bullet \bigl(\mathrm{ap}_s(\eta(1_{\mathbf{2}})) \bullet \eta(0_{\mathbf{2}})\bigr) \equiv \mathrm{refl}^{-1} \bullet (\mathrm{refl} \bullet \mathrm{refl}) \equiv \mathrm{refl},$$
vì $\mathrm{refl}^{-1} \equiv \mathrm{refl}$ và $q \bullet \mathrm{refl} \equiv q$. Tại $1_{\mathbf{2}}$ cũng vậy. Vậy tại cả hai điểm, $\varepsilon'$ trùng với $\eta$ theo phán đoán, và ta có thể lấy $\tau(0_{\mathbf{2}})$ và $\tau(1_{\mathbf{2}})$ là $\mathrm{refl}$. Ở đây phép đổi không làm gì cả, vì mọi đường trong dữ liệu đều là $\mathrm{refl}$ tại các điểm đóng. Với $\mathrm{id}_A$ và một họ vòng $\ell$, nó loại bỏ các vòng.
:::

## Ánh xạ có thớ co rút được

Một ánh xạ giữa các tập hữu hạn là một song ánh khi và chỉ khi mỗi điểm của tập đích có đúng một nghịch ảnh. Ánh xạ của @ex:eqvt-fin-fibres vi phạm điều này hai lần: thớ trên $1$ là rỗng, và thớ trên $0$ có ba điểm. Trong lý thuyết kiểu, “đúng một nghịch ảnh” có dạng một thớ co rút được.

::: definition def:eqvt-contractible-map (Ánh xạ có thớ co rút được) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Một ánh xạ $f : A \to B$ là một **ánh xạ có thớ co rút được** nếu ta cho một phần tử của
$$\mathrm{isContrMap}(f) := \prod_{b : B} \mathrm{isContr}\bigl(\mathrm{fib}_f(b)\bigr).$$
:::

Một phần tử như thế cho, với mỗi $b$, một tâm $c_b$ của thớ trên $b$ và một phép co rút $k_b$. Trong dữ liệu không có ánh xạ nghịch đảo nào và không có đồng luân nào. Chúng được rút ra từ các tâm và các phép co rút, như định lý tiếp theo cho thấy.

::: theorem thm:eqvt-contractible-fibres (Tương đương có các thớ co rút được) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $f : A \to B$.

1. Cho $(g, \eta, \varepsilon, \tau) : \mathrm{isHAE}(f)$. Khi đó $f$ là một ánh xạ có thớ co rút được, và tâm của $\mathrm{fib}_f(b)$ là $(g(b), \varepsilon(b))$.
2. Với mỗi $b : B$, cho $(c_b, k_b)$ là một tâm và một phép co rút của $\mathrm{fib}_f(b)$. Đặt $g(b) := \mathrm{pr}_1(c_b)$ và $\varepsilon(b) := \mathrm{pr}_2(c_b)$, và cho $\eta(x)$ là $\mathrm{ap}_{\mathrm{pr}_1}$ của đường $k_{f(x)}((x, \mathrm{refl}_{f(x)}))$. Khi đó $(g, \eta, \varepsilon)$ là một nghịch đảo kèm hai đồng luân của $f$, nên $f$ là khả nghịch hai phía.
:::

::: proof
Phần 1. Ta cần một đường $(g(b), \varepsilon(b)) = (x, p)$ với mỗi $b : B$ và mỗi $(x, p) : \mathrm{fib}_f(b)$. Ở đây $b$ là một đầu mút cố định của $p : f(x) = b$, nên ta chứng minh phát biểu cho mọi $b$ cùng một lúc. Ta cố định $x$ và dùng quy nạp đường có gốc theo $p$, đường xuất phát từ $f(x)$, với $b$ tự do. Trong trường hợp $b \equiv f(x)$ và $p \equiv \mathrm{refl}_{f(x)}$, mục tiêu là
$$\bigl(g(f(x)), \varepsilon(f(x))\bigr) = \bigl(x, \mathrm{refl}_{f(x)}\bigr) \quad \text{trong } \mathrm{fib}_f(f(x)).$$
Ta dùng @lem:eqvt-fibre-paths với $\gamma := \eta(x) : g(f(x)) = x$. Bổ đề đòi hỏi một đường $\theta : \varepsilon(f(x)) = \mathrm{ap}_f(\eta(x)) \bullet \mathrm{refl}_{f(x)}$. Vế phải là $\mathrm{ap}_f(\eta(x))$ theo phán đoán, nên $\theta := \tau(x)^{-1}$ có kiểu cần thiết. Đây là chỗ duy nhất dùng luật tam giác.

Phần 2. Với $b : B$, ta có $c_b : \mathrm{fib}_f(b)$, nên $g(b) : A$ và $\varepsilon(b) : f(g(b)) = b$. Vậy $\varepsilon : f \circ g \sim \mathrm{id}_B$. Với $x : A$, cặp $(x, \mathrm{refl}_{f(x)})$ nằm trong $\mathrm{fib}_{f}(f(x))$, và $k_{f(x)}((x, \mathrm{refl}_{f(x)}))$ là một đường từ $c_{f(x)}$ tới cặp đó. Ảnh của nó qua $\mathrm{ap}_{\mathrm{pr}_1}$ đi từ $\mathrm{pr}_1(c_{f(x)}) \equiv g(f(x))$ tới $x$. Vậy $\eta : g \circ f \sim \mathrm{id}_A$. Phần 2 của @lem:eqvt-biinv-inverse cho $\mathrm{biinv}(f)$.
:::

## Từ mỗi định nghĩa suy ra hai định nghĩa kia

Bây giờ ta có một chu trình các ánh xạ, vẽ trong @fig:eqvt-three. Mỗi mũi tên nêu tên dữ liệu mà nó tạo ra.

1. Từ $((g, \eta), (h, \varepsilon)) : \mathrm{biinv}(f)$, phần 1 của @lem:eqvt-biinv-inverse tạo ra một nghịch đảo kèm hai đồng luân $(g, \eta, \varepsilon_1)$.
2. Từ $(g, \eta, \varepsilon_1)$, @thm:eqvt-adjointify tạo ra $(g, \eta, \varepsilon_1', \tau) : \mathrm{isHAE}(f)$.
3. Từ một phần tử của $\mathrm{isHAE}(f)$, phần 1 của @thm:eqvt-contractible-fibres tạo ra $\mathrm{isContrMap}(f)$, với các tâm $(g(b), \varepsilon_1'(b))$.
4. Từ một phần tử của $\mathrm{isContrMap}(f)$, phần 2 của @thm:eqvt-contractible-fibres tạo ra một nghịch đảo kèm hai đồng luân, và phần 2 của @lem:eqvt-biinv-inverse tạo ra $\mathrm{biinv}(f)$.

Vậy từ một phần tử của bất kỳ kiểu nào trong $\mathrm{biinv}(f)$, $\mathrm{isHAE}(f)$ và $\mathrm{isContrMap}(f)$, ta được phần tử của hai kiểu kia. Đây là một phát biểu về các ánh xạ giữa ba kiểu. Nó không nói rằng các ánh xạ ấy là nghịch đảo của nhau. Với kiểu các nghịch đảo kèm hai đồng luân, mà chu trình đi qua, chúng không nhất thiết là nghịch đảo của nhau, như @sec:eqvt-homotopies đã chỉ ra. Chương 4 chứng minh, với tính ngoại diên của hàm, rằng với một $f$ cố định, mỗi kiểu trong ba kiểu này có nhiều nhất một phần tử, sai khác các đường. Khi đó các ánh xạ giữa ba kiểu này là các tương đương. Kiểu các nghịch đảo kèm hai đồng luân vẫn khác. Từ đây trở đi, để chứng minh một ánh xạ là một tương đương, ta dùng dạng nào thuận tiện nhất trong ba dạng.

::: figure fig:eqvt-three {fig=f11-eqvt-three width=0.8}
Ba định nghĩa của tương đương tại các đỉnh của một tam giác, với một nghịch đảo kèm hai đồng luân ở giữa. Các mũi tên là các ánh xạ của mục này: một nghịch đảo từ hai, hai nghịch đảo từ một, phép đổi một đồng luân, các tâm $(g(b), \varepsilon(b))$ của các thớ, và nghịch đảo tạo ra từ các tâm. Hình không khẳng định mũi tên nào là nghịch đảo của một mũi tên khác.
:::

::: check chk:eqvt-adjoint

1. Hãy viết kiểu của hai vế của luật tam giác $\tau(x)$.
2. Trong @thm:eqvt-adjointify, dữ liệu nào trong $g$, $\eta$ và $\varepsilon$ thay đổi?
3. Cho $s : \mathbf{2} \to \mathbf{2}$ là phép đổi chỗ của @ex:eqvt-swap. Hãy cho các tâm của hai thớ của nó, như trong phần 1 của @thm:eqvt-contractible-fibres.
4. Vì sao phần 2 của @thm:eqvt-contractible-fibres chỉ dùng phép co rút tại các điểm $(x, \mathrm{refl}_{f(x)})$?
:::
