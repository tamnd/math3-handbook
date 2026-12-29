---
title: "Đồng luân và nghịch đảo"
source: content/F11-homotopy-type-theory/03-equivalences-and-contractible-types/02-eqvt-homotopies.md
source_hash: "97e87785"
translator: agent
reviewed_by: ""
---

Một đồng luân $H : f \sim g$ là một họ đường $H(x) : f(x) = g(x)$, mỗi điểm một đường (@def:pths-homotopy). Nó không phải là một đường trong kiểu hàm, và không quy tắc nào của chương này biến nó thành một đường như thế. Mục này hợp thành các đồng luân với các ánh xạ, nhắc lại cách một đồng luân tới ánh xạ đồng nhất tác động lên chính nó, và phát biểu khái niệm nghịch đảo thứ nhất. Sau đó mục này chỉ ra vì sao khái niệm ấy mang quá nhiều dữ liệu.

## Đồng luân và ánh xạ

Ta bắt đầu bằng một ví dụ trên $\mathbb{Z}$. Theo @prop:mltt-int-successor, có một đường $H(z) : \mathrm{pred}(\mathrm{succ}(z)) = z$ với mỗi $z$, nên $H : \mathrm{pred} \circ \mathrm{succ} \sim \mathrm{id}_{\mathbb{Z}}$. Áp dụng $\mathrm{succ}$ cho mỗi đường này, ta được $\mathrm{ap}_{\mathrm{succ}}(H(z)) : \mathrm{succ}(\mathrm{pred}(\mathrm{succ}(z))) = \mathrm{succ}(z)$, một đồng luân $\mathrm{succ} \circ \mathrm{pred} \circ \mathrm{succ} \sim \mathrm{succ}$. Ta cũng có thể đặt $\mathrm{pred}(z)$ vào chỗ của $z$. Ta được $H(\mathrm{pred}(z)) : \mathrm{pred}(\mathrm{succ}(\mathrm{pred}(z))) = \mathrm{pred}(z)$, một đồng luân $\mathrm{pred} \circ \mathrm{succ} \circ \mathrm{pred} \sim \mathrm{pred}$.

Tổng quát, cho $f, g : A \to B$ và $H : f \sim g$. Với một ánh xạ $h : B \to C$ và một ánh xạ $k : D \to A$, ta có hai đồng luân mới,
$$(\mathrm{ap}_h \circ H)(x) := \mathrm{ap}_h(H(x)), \qquad (H \circ k)(w) := H(k(w)).$$
Đồng luân thứ nhất là $h \circ f \sim h \circ g$, và đồng luân thứ hai là $f \circ k \sim g \circ k$. Cùng với các phép toán của Chương 2, $x \mapsto \mathrm{refl}_{f(x)}$, $x \mapsto H(x)^{-1}$ và $x \mapsto H(x) \bullet K(x)$, đây là mọi phép toán trên các đồng luân mà chương này cần.

Một đồng luân tới ánh xạ đồng nhất có thêm một tính chất. Cho $f : A \to A$ và $H : f \sim \mathrm{id}_A$. Khi đó $H \circ f$ và $\mathrm{ap}_f \circ H$ là hai đồng luân $f \circ f \sim f$, và @cor:pths-homotopy-id cho một đường $H(f(x)) = \mathrm{ap}_f(H(x))$ với mỗi $x$. Lấy $f := \mathrm{pred} \circ \mathrm{succ}$ và đồng luân $H$ ở trên, tại số nguyên đóng $z := \mathrm{pos}(2)$. Cả hai vế đều tính được: $f(z) \equiv z$, đường $H(z)$ là $\mathrm{refl}$ theo chứng minh của @prop:mltt-int-successor, và $\mathrm{ap}_f(\mathrm{refl}) \equiv \mathrm{refl}$. Vậy cả hai vế đều là $\mathrm{refl}$. Với một biến $z$, không vế nào tính được. Với $\mathbb{Z}$, việc xét các trường hợp của $z$ cũng cho đường này. Một kiểu $A$ tổng quát không có các trường hợp như vậy, và ở đó hệ quả cho ta đường cần tìm. Đó là lý do @sec:eqvt-adjoint dùng hệ quả này.

## Nghịch đảo kèm hai đồng luân

Cho $f : A \to B$. Một *nghịch đảo kèm hai đồng luân* của $f$ là một bộ ba $(g, \eta, \varepsilon)$ với $g : B \to A$, $\eta : g \circ f \sim \mathrm{id}_A$ và $\varepsilon : f \circ g \sim \mathrm{id}_B$. Kiểu của các bộ ba này là
$$\sum_{g : B \to A} \bigl((g \circ f \sim \mathrm{id}_A) \times (f \circ g \sim \mathrm{id}_B)\bigr).$$
Đây là bản chép trực tiếp của tương đương đồng luân giữa các không gian. @sec:eqvt-opening đã hỏi liệu đây có phải là khái niệm đúng đắn không, và câu trả lời là không. Ta chỉ dùng nó như một bước trung gian giữa các khái niệm đúng đắn.

::: example ex:eqvt-successor (Hàm liền sau của các số nguyên)
Cho $\mathrm{succ}, \mathrm{pred} : \mathbb{Z} \to \mathbb{Z}$ là các ánh xạ của @eq:mltt-int-succ. @prop:mltt-int-successor cho các đường $\eta(z) : \mathrm{pred}(\mathrm{succ}(z)) = z$ và $\varepsilon(z) : \mathrm{succ}(\mathrm{pred}(z)) = z$ với mỗi $z$. Vậy $(\mathrm{pred}, \eta, \varepsilon)$ là một nghịch đảo kèm hai đồng luân của $\mathrm{succ}$, và cặp $((\mathrm{pred}, \eta), (\mathrm{pred}, \varepsilon))$ là một phần tử của $\mathrm{biinv}(\mathrm{succ})$. Do đó $\mathrm{succ}$ là một tương đương $\mathbb{Z} \simeq \mathbb{Z}$. Trên mỗi số nguyên đóng, chẳng hạn $\mathrm{neg}(3)$, cả hai đường đều là $\mathrm{refl}$, vì phép xét trường hợp định nghĩa chúng tính được. Trên một biến $z$, chúng bị kẹt, cũng như các hạng thức $\mathrm{pred}(\mathrm{succ}(z))$ và $\mathrm{succ}(\mathrm{pred}(z))$.
:::

Một ánh xạ khả nghịch hai phía có một nghịch đảo trái $g$ và một nghịch đảo phải $h$ (@def:idty-equivalence). Hai nghịch đảo này đồng luân với nhau, và khi đó một trong hai là một nghịch đảo hai phía.

::: lemma lem:eqvt-biinv-inverse (Một nghịch đảo từ hai nghịch đảo) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $f : A \to B$.

1. Cho $((g, \eta), (h, \varepsilon)) : \mathrm{biinv}(f)$. Đặt $\gamma(y) := \mathrm{ap}_g(\varepsilon(y))^{-1} \bullet \eta(h(y))$ và $\varepsilon'(y) := \mathrm{ap}_f(\gamma(y)) \bullet \varepsilon(y)$. Khi đó $\gamma : g \sim h$, và $(g, \eta, \varepsilon')$ là một nghịch đảo kèm hai đồng luân của $f$.
2. Cho $(g, \eta, \varepsilon)$ là một nghịch đảo kèm hai đồng luân của $f$. Khi đó $((g, \eta), (g, \varepsilon)) : \mathrm{biinv}(f)$.
:::

::: proof
Phần 1. Ta kiểm tra các kiểu. Với $y : B$, ta có $\varepsilon(y) : f(h(y)) = y$, nên $\mathrm{ap}_g(\varepsilon(y)) : g(f(h(y))) = g(y)$, và nghịch đảo của nó đi từ $g(y)$ tới $g(f(h(y)))$. Tiếp theo, $\eta(h(y)) : g(f(h(y))) = h(y)$. Hợp thành $\gamma(y)$ là một đường $g(y) = h(y)$, nên $\gamma : g \sim h$. Khi đó $\mathrm{ap}_f(\gamma(y)) : f(g(y)) = f(h(y))$, và cùng với $\varepsilon(y) : f(h(y)) = y$, ta được $\varepsilon'(y) : f(g(y)) = y$. Vậy $\varepsilon' : f \circ g \sim \mathrm{id}_B$, còn $\eta : g \circ f \sim \mathrm{id}_A$ được giữ nguyên.

Phần 2. Cặp $(g, \eta)$ là một nghịch đảo trái và cặp $(g, \varepsilon)$ là một nghịch đảo phải, đúng như hai nhân tử của $\mathrm{biinv}(f)$ đòi hỏi.
:::

Vậy từ mỗi loại dữ liệu ta được loại kia. Hai ánh xạ của bổ đề không phải là nghịch đảo của nhau. Hãy xuất phát từ $(g, \eta, \varepsilon)$, đi tới $\mathrm{biinv}(f)$ nhờ phần 2, rồi trở về nhờ phần 1. Kết quả là $(g, \eta, \varepsilon'')$ với $\varepsilon''(y) = \mathrm{ap}_f(\mathrm{ap}_g(\varepsilon(y))^{-1} \bullet \eta(g(y))) \bullet \varepsilon(y)$, và nói chung đường này không phải là $\varepsilon(y)$. Để có một ví dụ, lấy $f := g := \mathrm{id}_A$ và hai họ vòng $\eta := \ell$, $\varepsilon := \ell'$ trong $\prod_{x : A} (x = x)$. Khi đó đường này bằng $\ell(y)$, và nói chung không bằng $\ell'(y)$. Theo phần 4 của @prop:pths-ap-laws, nó là $(\ell'(y)^{-1} \bullet \ell(y)) \bullet \ell'(y)$, và @prop:pths-naturality, áp dụng cho $\ell$ tại vòng $\ell'(y)$, cho $\ell(y) \bullet \ell'(y) = \ell'(y) \bullet \ell(y)$, nên nó giản ước còn $\ell(y)$. @sec:eqvt-adjoint chỉ ra rằng việc đổi $\varepsilon$ như thế có ích.

## Quá nhiều dữ liệu

@sec:eqvt-opening đã tìm thấy một bản sao của $\prod_{x : A} (x = x)$ trong dữ liệu của $\mathrm{id}_A$. Bây giờ ta nói điều này chính xác hơn. Cố định $g := \mathrm{id}_A$. Khi đó $\eta$ và $\varepsilon$ là hai phần tử của $\mathrm{id}_A \sim \mathrm{id}_A$, tức kiểu $\prod_{x : A} (x = x)$ theo định nghĩa của $\sim$. Vậy mỗi cặp $(\ell, \ell')$ gồm hai họ vòng cho một nghịch đảo kèm hai đồng luân $(\mathrm{id}_A, \ell, \ell')$ của $\mathrm{id}_A$.

Các nghịch đảo trái thì khác. Một nghịch đảo trái của $\mathrm{id}_A$ là một cặp $(g, \eta)$ với $\eta : g \sim \mathrm{id}_A$. Nếu các đồng luân là các đường, thì đó sẽ là một cặp $(g, e)$ với $e : g = \mathrm{id}_A$, và mục tiếp theo chỉ ra, từ @prop:eqvt-singleton và @prop:eqvt-retract-contractible, rằng kiểu của các cặp như thế là co rút được. Tính ngoại diên của hàm làm cho lập luận này chạy được, và Chương 4 chứng minh rằng $\mathrm{biinv}(f)$ có nhiều nhất một phần tử, sai khác các đường. Với kiểu các nghịch đảo kèm hai đồng luân của $\mathrm{id}_A$, @exr:eqvt-qinv-id thực hiện phép tính, với tính ngoại diên của hàm là một giả thiết được nêu tên. Câu trả lời là $\prod_{x : A} (x = x)$, và kiểu này có thể có nhiều phần tử.

::: check chk:eqvt-homotopies

1. Cho $H : f \sim g$ với $f, g : A \to B$, và cho $h : B \to C$. Hãy viết kiểu của $(\mathrm{ap}_h \circ H)(x)$.
2. Trong @lem:eqvt-biinv-inverse, vì sao để so sánh $g(y)$ với $h(y)$ ta cần $\mathrm{ap}_g$ chứ không dùng được chính $\varepsilon(y)$?
3. Với $f := \mathrm{id}_A$ và $((\mathrm{id}_A, \ell), (\mathrm{id}_A, \ell')) : \mathrm{biinv}(\mathrm{id}_A)$, hãy tính $\gamma$ và $\varepsilon'$ của @lem:eqvt-biinv-inverse.
:::
