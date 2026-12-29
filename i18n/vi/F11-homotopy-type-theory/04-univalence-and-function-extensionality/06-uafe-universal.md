---
title: "Phép chọn và các tính chất phổ dụng"
source: content/F11-homotopy-type-theory/04-univalence-and-function-extensionality/06-uafe-universal.md
source_hash: "22aa0b1b"
translator: agent
reviewed_by: ""
---

Các Chương 1 và 3 đã dựng nhiều cặp ánh xạ mà các hợp thành của chúng là ánh xạ đồng nhất, sai khác một đồng luân chứ không phải sai khác một đường. Tính ngoại diên của hàm biến mỗi cặp như thế thành một tương đương. Mục này làm điều đó cho ánh xạ chọn, và cho các tính chất phổ dụng của các phép tạo kiểu và của các tích thớ. Trong mỗi chứng minh, ta đưa ra cả hai ánh xạ và nói rõ tính ngoại diên được dùng ở hợp thành nào.

## Ánh xạ chọn

::: proposition prop:uafe-choice (Phép chọn là một tương đương) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Cho $A$ là một kiểu, $B$ là một họ trên $A$, và $R(x, y)$ là một họ trên $x : A$ và $y : B(x)$. Các ánh xạ $\mathrm{ac}$ và $\mathrm{back}$ của @thm:mltt-choice-map là các tương đương nghịch đảo của nhau
$$ \prod_{x : A} \sum_{y : B(x)} R(x, y) \ \simeq \ \sum_{f : \prod_{x : A} B(x)} \prod_{x : A} R(x, f(x)). $$
:::

::: proof
@thm:mltt-choice-map cho một đường $\mathrm{ac}(\mathrm{back}(w)) = w$ với mỗi $w$. Với mỗi $g$ và $x$, định lý đó chỉ cho một đường tại mỗi điểm, $\mathrm{back}(\mathrm{ac}(g))(x) = g(x)$. Ở đây ta dùng tính ngoại diên: @thm:uafe-funext biến các đường tại mỗi điểm này thành một đường $\mathrm{back}(\mathrm{ac}(g)) = g$. Vậy $\mathrm{back}$ là một nghịch đảo của $\mathrm{ac}$ kèm hai đồng luân, và phần 2 của @lem:eqvt-biinv-inverse cho $\mathrm{biinv}(\mathrm{ac})$.
:::

Vế trái nói: với mỗi $x$ có một $y$ mà $R(x, y)$. Vế phải nói: có một hàm $f$ chọn một $y$ như thế cho mỗi $x$. Trong cuốn sách này, một chứng minh tồn tại cho một phần tử, nên hai vế mang cùng dữ liệu. @fig:uafe-choice vẽ hai vế này. Đây không phải là tiên đề chọn của lý thuyết tập hợp. Chương 7 phát biểu tiên đề đó với một dạng tồn tại yếu hơn, và ở đó nó là một giả thiết có nội dung.

::: figure fig:uafe-choice {fig=f11-uafe-choice width=0.8}
Một họ các cột $B(x)$ trên các điểm $x$ của $A$. Một phần tử của $\prod_{x : A} \sum_{y : B(x)} R(x, y)$ đánh dấu một điểm $y$ trong mỗi cột, cùng với một nhân chứng của $R(x, y)$. Đọc theo các điểm được đánh dấu, cùng dữ liệu đó cho một hàm $f$ đi qua các cột và một nhân chứng của $R(x, f(x))$ tại mỗi $x$.
:::

## Các ánh xạ đi ra từ các phép tạo kiểu

Các quy tắc của một phép tạo kiểu nói cách dựng một ánh xạ đi ra từ nó. Kết quả tiếp theo nói rằng mỗi ánh xạ đi ra từ nó có được theo cách này, một lần duy nhất và sai khác một đường.

::: proposition prop:uafe-universal (Các ánh xạ đi ra từ các phép tạo kiểu) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Cho $A$, $B$ và $C$ là các kiểu, và cho $D$ là một họ trên $A$.

1. Kiểu $\mathbf{0} \to C$ co rút được.
2. Ánh xạ $f \mapsto f(\star)$ là một tương đương $(\mathbf{1} \to C) \simeq C$.
3. Ánh xạ $f \mapsto (f \circ \mathrm{inl}, f \circ \mathrm{inr})$ là một tương đương $(A + B \to C) \simeq (A \to C) \times (B \to C)$.
4. Ánh xạ $f \mapsto \lambda x.\, \lambda u.\, f((x, u))$ là một tương đương $\bigl(\sum_{x : A} D(x) \to C\bigr) \simeq \prod_{x : A} (D(x) \to C)$.
:::

::: proof
Trong mỗi phần, ta gọi ánh xạ là $\varphi$ và nghịch đảo của nó là $\psi$. Một hợp thành là ánh xạ đồng nhất theo phép tính. Với hợp thành kia, ta chứng minh một đường tại mỗi điểm nhờ nguyên lý quy nạp của phép tạo kiểu, và @thm:uafe-funext biến nó thành một đường. Khi đó phần 2 của @lem:eqvt-biinv-inverse cho $\mathrm{biinv}(\varphi)$.

Phần 1. Hàm khử của $\mathbf{0}$ cho $a : \mathbf{0} \to C$, đó là tâm. Với $f : \mathbf{0} \to C$, hàm khử của $\mathbf{0}$ cũng cho một phần tử của $\prod_{x : \mathbf{0}} (a(x) = f(x))$, vì không có trường hợp nào cần xét. Ở đây ta dùng tính ngoại diên: @thm:uafe-funext cho một đường $a = f$, và đó là phép co rút.

Phần 2. Đặt $\psi(c) := \lambda t.\, c$. Khi đó $\varphi(\psi(c)) \equiv c$ theo β. Tiếp theo, $\psi(\varphi(f)) \equiv \lambda t.\, f(\star)$. Một đường $f(\star) = f(t)$ với mỗi $t : \mathbf{1}$ có được từ quy nạp trên $\mathbf{1}$, với $\mathrm{refl}$ tại $\star$. Tính ngoại diên được dùng ở hợp thành này.

Phần 3. Đặt $\psi(g, h) := \lambda z.\, \mathrm{ind}_+(g, h, z)$, đó là ánh xạ với $\mathrm{inl}(x) \mapsto g(x)$ và $\mathrm{inr}(y) \mapsto h(y)$. Khi đó $\varphi(\psi(g, h)) \equiv (\lambda x.\, g(x), \lambda y.\, h(y)) \equiv (g, h)$ theo các quy tắc tính của $+$ và η. Với một phần tử tổng quát của tích, ta dùng quy nạp Σ, với $\mathrm{refl}$ tại mỗi cặp. Tiếp theo, $\psi(\varphi(f))(\mathrm{inl}(x)) \equiv f(\mathrm{inl}(x))$ và $\psi(\varphi(f))(\mathrm{inr}(y)) \equiv f(\mathrm{inr}(y))$. Vậy quy nạp trên $+$ cho một đường tại mỗi điểm, với $\mathrm{refl}$ trong mỗi trường hợp. Tính ngoại diên được dùng ở hợp thành này.

Phần 4. Đặt $\psi(g) := \lambda w.\, g(\mathrm{pr}_1(w))(\mathrm{pr}_2(w))$. Khi đó $\varphi(\psi(g)) \equiv \lambda x.\, \lambda u.\, g(x)(u) \equiv g$ theo β, các quy tắc của các phép chiếu và η dùng hai lần. Tiếp theo, $\psi(\varphi(f))(w) \equiv f((\mathrm{pr}_1(w), \mathrm{pr}_2(w)))$, và quy nạp Σ cho một đường tại mỗi điểm tới $f(w)$, với $\mathrm{refl}$ tại mỗi cặp $(x, u)$. Tính ngoại diên được dùng ở hợp thành này.
:::

Trong phần 1, ta không bao giờ cần một phần tử của $\mathbf{0}$: hai ánh xạ đi ra từ $\mathbf{0}$ có cùng giá trị tại mỗi điểm vì một lý do tầm thường. Phần 3 là quy tắc “một ánh xạ đi ra từ một tổng là một cặp ánh xạ”. Với $A := B := \mathbf{1}$, nó cho $(\mathbf{1} + \mathbf{1} \to C) \simeq C \times C$, và @exr:uafe-two-maps hỏi về dạng với $\mathbf{2}$.

Các chương sau cần cùng các kết quả này cho các hàm phụ thuộc, với một họ $C$ trên phép tạo kiểu. Hai trong các chứng minh ở trên không chuyển sang được. Trong phần 4, $\psi(g)(w)$ nằm trong $C((\mathrm{pr}_1(w), \mathrm{pr}_2(w)))$, chứ không nằm trong $C(w)$. Trong phần 2, $\lambda t.\, c$ không có kiểu $\prod_{t : \mathbf{1}} C(t)$ khi $C$ thay đổi. Vì vậy ta lấy chính các hàm khử làm các nghịch đảo.

::: corollary cor:uafe-universal-dependent (Các ánh xạ phụ thuộc đi ra từ các phép tạo kiểu) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Cho $A$ và $B$ là các kiểu, và cho $D$ là một họ trên $A$.

1. Với một họ $C$ trên $\mathbf{0}$, kiểu $\prod_{x : \mathbf{0}} C(x)$ co rút được.
2. Với một họ $C$ trên $\mathbf{1}$, ánh xạ $\varphi(f) := f(\star)$ là một tương đương $\prod_{t : \mathbf{1}} C(t) \simeq C(\star)$.
3. Với một họ $C$ trên $A + B$, ánh xạ $\varphi(f) := (\lambda a.\, f(\mathrm{inl}(a)), \lambda b.\, f(\mathrm{inr}(b)))$ là một tương đương
$$ \prod_{z : A + B} C(z) \simeq \prod_{a : A} C(\mathrm{inl}(a)) \times \prod_{b : B} C(\mathrm{inr}(b)). $$
4. Với một họ $C$ trên $\sum_{x : A} D(x)$, ánh xạ $\varphi(f) := \lambda x.\, \lambda u.\, f((x, u))$ là một tương đương
$$ \prod_{w : \sum_{x : A} D(x)} C(w) \simeq \prod_{x : A} \prod_{u : D(x)} C((x, u)). $$
:::

::: proof
Trong các phần 2 đến 4, nghịch đảo $\psi$ là hàm khử của phép tạo kiểu với động cơ $C$ (@sec:mltt-data, @sec:mltt-pi-sigma). Hợp thành $\varphi \circ \psi$ là ánh xạ đồng nhất theo các quy tắc tính, ít nhất là trên mỗi hàm tạo. Hợp thành $\psi \circ \varphi$ chỉ có cùng giá trị với ánh xạ đồng nhất tại mỗi điểm. Ta lại dùng hàm khử để chứng minh đường tại mỗi điểm này, và @thm:uafe-funext biến nó thành một đường. Khi đó phần 2 của @lem:eqvt-biinv-inverse cho $\mathrm{biinv}(\varphi)$.

Phần 1. Đặt $c := \mathrm{ind}_{\mathbf{0}}(C)$, đó là tâm. Cho $f : \prod_{x : \mathbf{0}} C(x)$. Hàm khử của $\mathbf{0}$ với động cơ $x \mapsto (c(x) = f(x))$ cho một phần tử của $\prod_{x : \mathbf{0}} (c(x) = f(x))$, không có trường hợp nào cần xét. @thm:uafe-funext biến nó thành một đường $c = f$, và đó là phép co rút. Ở đây không dùng phán đoán nào, vì $\mathbf{0}$ không có quy tắc tính.

Phần 2. Đặt $\psi(c) := \mathrm{ind}_{\mathbf{1}}(C, c)$ với $c : C(\star)$. Khi đó $\varphi(\psi(c)) \equiv \mathrm{ind}_{\mathbf{1}}(C, c, \star) \equiv c$ theo quy tắc tính của $\mathbf{1}$. Vậy $c \mapsto \mathrm{refl}_c$ là đồng luân $\varphi \circ \psi \sim \mathrm{id}$, nhờ một phán đoán tại mỗi $c$. Tiếp theo, cho $f : \prod_{t : \mathbf{1}} C(t)$. Khi đó $\psi(\varphi(f)) \equiv \mathrm{ind}_{\mathbf{1}}(C, f(\star))$, và với mỗi $t : \mathbf{1}$ ta cần một đường $\mathrm{ind}_{\mathbf{1}}(C, f(\star), t) = f(t)$ trong $C(t)$. Hàm khử của $\mathbf{1}$ với động cơ $t \mapsto (\mathrm{ind}_{\mathbf{1}}(C, f(\star), t) = f(t))$ cho đường này. Trường hợp của nó tại $\star$ là $\mathrm{refl}_{f(\star)}$, vì ở đó vế trái được tính thành $f(\star)$. Đây chỉ là một đường tại mỗi điểm, và @thm:uafe-funext biến nó thành một đường $\psi(\varphi(f)) = f$.

Phần 3. Đặt $\psi(y) := \mathrm{ind}_{+}(C, \mathrm{pr}_1(y), \mathrm{pr}_2(y))$. Tại một cặp, $\psi((g, h)) \equiv \mathrm{ind}_{+}(C, g, h)$ theo các quy tắc của các phép chiếu. Vậy $\varphi(\psi((g, h)))$ là cặp của $\lambda a.\, \mathrm{ind}_{+}(C, g, h, \mathrm{inl}(a))$ và $\lambda b.\, \mathrm{ind}_{+}(C, g, h, \mathrm{inr}(b))$. Theo các quy tắc tính của $+$ và theo η, cặp này là $(g, h)$. Đây là một phán đoán tại mỗi cặp, nhưng không phải tại một biến $y$. Vì vậy quy nạp Σ theo $y$, với $\mathrm{refl}$ tại mỗi cặp, cho đồng luân $\varphi \circ \psi \sim \mathrm{id}$. Tiếp theo, cho $f : \prod_{z : A + B} C(z)$. Khi đó
$$ \psi(\varphi(f))(z) \equiv \mathrm{ind}_{+}\bigl(C, \lambda a.\, f(\mathrm{inl}(a)), \lambda b.\, f(\mathrm{inr}(b)), z\bigr). $$
Hàm khử của $+$ với động cơ $z \mapsto (\psi(\varphi(f))(z) = f(z))$ cho một đường tại mỗi $z$. Tại $\mathrm{inl}(a)$, vế trái được tính thành $f(\mathrm{inl}(a))$, và trường hợp này là $\mathrm{refl}$. Trường hợp $\mathrm{inr}(b)$ cũng vậy. @thm:uafe-funext biến các đường này thành một đường $\psi(\varphi(f)) = f$.

Phần 4. Đặt $\psi(g) := \mathrm{ind}_{\Sigma}(C, g)$, đó là ánh xạ $\mathrm{unc}$ của @sec:mltt-pi-sigma. Khi đó
$$ \varphi(\psi(g)) \equiv \lambda x.\, \lambda u.\, \mathrm{ind}_{\Sigma}(C, g, (x, u)) \equiv \lambda x.\, \lambda u.\, g(x, u) \equiv g $$
theo β, quy tắc tính @eq:mltt-sigma-rule và η dùng hai lần. Đây là một phán đoán với mọi $g$. Tiếp theo, cho $f : \prod_{w} C(w)$. Khi đó $\psi(\varphi(f))(w) \equiv \mathrm{ind}_{\Sigma}(C, \lambda x.\, \lambda u.\, f((x, u)), w)$. Quy nạp Σ với động cơ $w \mapsto (\psi(\varphi(f))(w) = f(w))$ cho một đường tại mỗi $w$. Tại một cặp $(x, u)$, cả hai vế đều được tính thành $f((x, u))$, và trường hợp này là $\mathrm{refl}$. @thm:uafe-funext biến các đường này thành một đường $\psi(\varphi(f)) = f$. Đây là bước mà @sec:mltt-pi-sigma đã để ngỏ.
:::

Với một họ hằng $C$, hệ quả này cho lại @prop:uafe-universal, với các hàm khử làm các nghịch đảo.

## Các ánh xạ đi vào một tích thớ

Cho $f : A \to C$ và $g : B \to C$, với tích thớ $A \times_C B$ và các ánh xạ $\pi_1$, $\pi_2$ và $\pi$ của @def:eqvt-pullback. Một nón trên một kiểu $T$ là một bộ ba $(p_1, p_2, K)$ với $p_1 : T \to A$, $p_2 : T \to B$ và $K : f \circ p_1 \sim g \circ p_2$. Chương 3 đã báo trước rằng một hình vuông tích thớ có tính chất phổ dụng của F6 đối với các ánh xạ đi vào nó. Bây giờ ta chứng minh điều đó.

::: proposition prop:uafe-pullback-universal (Các ánh xạ đi vào một tích thớ) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Cho $A$, $B$, $C$ và $T$ là các kiểu của một vũ trụ, với $f : A \to C$ và $g : B \to C$.

1. Ánh xạ $\varphi(h) := (\pi_1 \circ h, \pi_2 \circ h, \pi \circ h)$ là một tương đương
$$ (T \to A \times_C B) \simeq \sum_{p_1 : T \to A} \ \sum_{p_2 : T \to B} \ (f \circ p_1 \sim g \circ p_2). $$
2. Cho $(X, q_1, q_2, L)$ là một hình vuông tích thớ trên $f$ và $g$. Khi đó $k \mapsto (q_1 \circ k, q_2 \circ k, L \circ k)$ là một tương đương từ $T \to X$ tới kiểu của các nón trên $T$.
:::

::: proof
Phần 1. Thành phần thứ ba của $\varphi(h)$ có kiểu đúng, vì $\pi(h(t)) : f(\pi_1(h(t))) = g(\pi_2(h(t)))$. Nghịch đảo là ánh xạ so sánh: $\psi(p_1, p_2, K) := \lambda t.\, (p_1(t), p_2(t), K(t))$. Khi đó $\varphi(\psi(p_1, p_2, K)) \equiv (\lambda t.\, p_1(t), \lambda t.\, p_2(t), \lambda t.\, K(t))$ theo các quy tắc của các phép chiếu, và bộ ba này là $(p_1, p_2, K)$ theo η. Quy nạp Σ mở rộng điều này cho mọi nón, với $\mathrm{refl}$ tại mỗi bộ ba. Tiếp theo, $\psi(\varphi(h))(t) \equiv (\pi_1(h(t)), \pi_2(h(t)), \pi(h(t)))$, và @prop:mltt-sigma-eta, dùng hai lần, cho một đường từ đó tới $h(t)$. Ở đây ta dùng tính ngoại diên: @thm:uafe-funext biến các đường này thành một đường $\psi(\varphi(h)) = h$. Phần 2 của @lem:eqvt-biinv-inverse cho $\mathrm{biinv}(\varphi)$.

Phần 2. Ánh xạ so sánh $\mathrm{gap}_L : X \to A \times_C B$ là một tương đương theo định nghĩa của hình vuông tích thớ. Theo @lem:uafe-postcompose, $\mathrm{gap}_L \circ -$ là một tương đương từ $T \to X$ tới $T \to A \times_C B$. Hợp thành của nó với $\varphi$ của phần 1 đưa $k$ tới
$$ \varphi(\mathrm{gap}_L \circ k) \equiv (\lambda t.\, q_1(k(t)), \lambda t.\, q_2(k(t)), \lambda t.\, L(k(t))), $$
và đó là ánh xạ trong phát biểu. Một hợp thành của hai tương đương là một tương đương (@sec:eqvt-calculus).
:::

Trong F6, một nón là một hình vuông giao hoán, với một phương trình $f \circ p_1 = g \circ p_2$. Với @thm:uafe-funext, cho đồng luân $K$ cũng là cho một đường $f \circ p_1 = g \circ p_2$. Vậy phần 2 là tính chất phổ dụng của F6, có giữ lại dữ liệu của các đường. Với $T := \mathbf{1}$, đây là định nghĩa của một hình vuông tích thớ: ánh xạ so sánh là một tương đương từ $X$ tới kiểu của các bộ ba $(a, b, r)$ với $r : f(a) = g(b)$. Các nón trên $\mathbf{1}$ cũng là các bộ ba này. Phần 1 cho một tương đương từ các nón trên $\mathbf{1}$ tới $\mathbf{1} \to A \times_C B$, và phần 2 của @prop:uafe-universal nối tiếp nó tới $A \times_C B$. Hợp thành đưa $(p_1, p_2, K)$ tới $(p_1(\star), p_2(\star), K(\star))$.

::: check chk:uafe-universal

1. Hợp thành nào trong phần 3 của @prop:uafe-universal là ánh xạ đồng nhất theo phép tính, và hợp thành nào cần @thm:uafe-funext?
2. Hãy viết ra tâm của $\mathbf{0} \to C$ với $C := \mathbb{N}$. Vì sao không có gì để chọn?
3. Trong @prop:uafe-choice, lấy $R(x, y) := \mathbf{1}$. Bạn được tương đương nào?
:::
