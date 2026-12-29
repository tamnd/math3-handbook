---
title: "Tiên đề"
source: content/F11-homotopy-type-theory/04-univalence-and-function-extensionality/02-uafe-univalence.md
source_hash: "9feb579b"
translator: agent
reviewed_by: ""
---

Một đường giữa hai kiểu cho một tương đương giữa chúng, nhờ quy nạp đường. Tiên đề đơn trị nói rằng bản thân ánh xạ này, đi từ các đường tới các tương đương, là một tương đương. Mục này phát biểu tiên đề cho mỗi vũ trụ, đặt tên $\mathrm{ua}$ cho ánh xạ nghịch đảo, và chứng minh những luật đầu tiên của ánh xạ này. Các kết quả ở đây chỉ dùng tiên đề và các Chương 1 đến 3, và không chứng minh nào của chúng dùng tính ngoại diên của hàm.

## Các đường trong một vũ trụ

Cố định một vũ trụ $\mathcal{U}_i$ và các kiểu $A, B : \mathcal{U}_i$. F7 đã định nghĩa một ánh xạ

$$ \mathrm{idtoeqv} : (A = B) \to (A \simeq B) $$

bằng quy nạp đường (@def:idty-univalence). Tại $\mathrm{refl}_A$, ánh xạ này cho tương đương đồng nhất của @def:idty-equivalence:

$$ \mathrm{idtoeqv}(\mathrm{refl}_A) := \mathrm{id}_A := \bigl(\lambda x.\, x, ((\lambda x.\, x, \lambda x.\, \mathrm{refl}_x), (\lambda x.\, x, \lambda x.\, \mathrm{refl}_x))\bigr). $$

Với một tương đương $e$, ta viết $e(x)$ thay cho $\mathrm{pr}_1(e)(x)$, như trong Chương 3. Thành phần thứ nhất của $\mathrm{idtoeqv}(p)$ là phép vận chuyển trong họ $X \mapsto X$ trên $\mathcal{U}_i$, sai khác một đường. Ở đây $X \mapsto X$ là họ $\lambda X.\, X$, mà thớ của nó trên một kiểu là chính kiểu đó.

::: lemma lem:uafe-idtoeqv-transport (idtoeqv là phép vận chuyển) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Với mỗi $p : A = B$ có một đường $\mathrm{pr}_1(\mathrm{idtoeqv}(p)) = \lambda x.\, \mathrm{transport}^{X \mapsto X}(p, x)$ trong $A \to B$. Do đó với mỗi $x : A$ có một đường $\mathrm{idtoeqv}(p)(x) = \mathrm{transport}^{X \mapsto X}(p, x)$.
:::

::: proof
Nhờ quy nạp đường theo $p$, chỉ cần xét $p \equiv \mathrm{refl}_A$. Vế trái là $\mathrm{pr}_1(\mathrm{id}_A) \equiv \lambda x.\, x$. Ở vế phải, $\mathrm{transport}^{X \mapsto X}(\mathrm{refl}_A, x) \equiv x$ theo quy tắc tính của phép vận chuyển (@sec:pths-transport), nên vế phải cũng là $\lambda x.\, x$. Vậy $\mathrm{refl}_{\lambda x.\, x}$ là đường cần tìm. Với phát biểu thứ hai, ta áp dụng $\mathrm{ap}_{\mathrm{ev}_x}$ cho đường thứ nhất, với $\mathrm{ev}_x(k) := k(x)$, và dùng β ở cả hai đầu.
:::

## Tiên đề và ánh xạ ua

Tiên đề đơn trị của F7 (@def:idty-univalence), cho vũ trụ $\mathcal{U}_i$, là một hằng có kiểu

$$ \prod_{A, B : \mathcal{U}_i} \mathrm{biinv}\bigl(\mathrm{idtoeqv} : (A = B) \to (A \simeq B)\bigr). $$

Cuốn sách giả thiết một hằng như thế cho mỗi vũ trụ $\mathcal{U}_0, \mathcal{U}_1, \dots$ (@sec:mltt-axioms). Một lập luận về các kiểu của $\mathcal{U}_i$ dùng tiên đề cho $\mathcal{U}_i$, và ta nói rõ điều đó ở những chỗ nó quan trọng.

Cố định $A, B : \mathcal{U}_i$. Tiên đề cho một nghịch đảo trái $(g, \eta)$ và một nghịch đảo phải $(h, \varepsilon)$ của $\mathrm{idtoeqv}$. Phần 1 của @lem:eqvt-biinv-inverse biến chúng thành một nghịch đảo kèm hai đồng luân $(g, \eta, \varepsilon')$ với cùng ánh xạ $g$. Ta đặt $\mathrm{ua} := g$, và viết $\theta$ và $\omega$ cho hai đồng luân:

$$ \mathrm{ua} : (A \simeq B) \to (A = B), \qquad \theta_p : \mathrm{ua}(\mathrm{idtoeqv}(p)) = p, \qquad \omega_e : \mathrm{idtoeqv}(\mathrm{ua}(e)) = e. $$

Không quy tắc nào tính $\mathrm{ua}(e)$. Mỗi sự kiện dưới đây về $\mathrm{ua}(e)$ là một đường mà ta dựng từ $\theta$ và $\omega$. Sự kiện đầu tiên là điều mà tên gọi hứa hẹn: phép vận chuyển dọc theo $\mathrm{ua}(e)$ là $e$.

Với $e = (f, ((g, \eta), (h, \varepsilon))) : A \simeq B$, ta viết $e^{-1}(b) := g(b)$ cho ánh xạ nghịch đảo trái. Phần 1 của @lem:eqvt-biinv-inverse cho một đồng luân $\varepsilon' : f \circ g \sim \mathrm{id}_B$ với cùng ánh xạ $g$.

::: lemma lem:uafe-transport-ua (Phép vận chuyển dọc theo ua) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Cho $e : A \simeq B$.

1. Với $x : A$, có một đường $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(e), x) = e(x)$.
2. Với $b : B$, có một đường $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(e)^{-1}, b) = e^{-1}(b)$.
:::

::: proof
@lem:uafe-idtoeqv-transport tại $p := \mathrm{ua}(e)$ cho, sau khi đảo ngược, một đường từ $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(e), x)$ tới $\mathrm{idtoeqv}(\mathrm{ua}(e))(x)$. Áp dụng hàm $k \mapsto \mathrm{pr}_1(k)(x)$ trên $A \simeq B$ cho $\omega_e$. Ta được một đường từ $\mathrm{idtoeqv}(\mathrm{ua}(e))(x)$ tới $e(x)$. Nối hai đường này lại, ta được phần 1.

Phần 2. Viết $p := \mathrm{ua}(e)$ và $t(v) := \mathrm{transport}^{X \mapsto X}(p, v)$. Phần 1 tại $x := e^{-1}(b)$, rồi tới $\varepsilon'(b)$, cho một đường $r : t(e^{-1}(b)) = b$. Áp dụng hàm $\mathrm{transport}^{X \mapsto X}(p^{-1}, -)$ cho $r$. Ta được một đường từ $\mathrm{transport}^{X \mapsto X}(p^{-1}, t(e^{-1}(b)))$ tới $\mathrm{transport}^{X \mapsto X}(p^{-1}, b)$. Dòng thứ nhất trong phần 2 của @prop:pths-transport-laws, với $u := e^{-1}(b)$, cho một đường cũng từ điểm đầu đó tới $e^{-1}(b)$. Vậy nghịch đảo của đường thứ hai này, rồi tới đường thứ nhất, đi từ $e^{-1}(b)$ tới $\mathrm{transport}^{X \mapsto X}(p^{-1}, b)$. Nghịch đảo của cả đường này là phần 2.
:::

::: example ex:uafe-exchange (Phép đổi chỗ xem như một đường)
Phép đổi chỗ có nghịch đảo là $\mathrm{exch}$, với đồng luân $\eta(0_{\mathbf{2}}) := \mathrm{refl}$, $\eta(1_{\mathbf{2}}) := \mathrm{refl}$ dùng hai lần, như trong @ex:eqvt-swap. Phần 2 của @lem:eqvt-biinv-inverse biến dữ liệu này thành một phần tử của $\mathbf{2} \simeq \mathbf{2}$, và ta cũng gọi phần tử đó là $\mathrm{exch}$. Tiên đề cho $\mathcal{U}_0$ đưa ra đường $\mathrm{ua}(\mathrm{exch}) : \mathbf{2} = \mathbf{2}$. Theo phần 1 của @lem:uafe-transport-ua,
$$ \mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{exch}), 0_{\mathbf{2}}) = 1_{\mathbf{2}}, \qquad \mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{exch}), 1_{\mathbf{2}}) = 0_{\mathbf{2}}. $$
Đây là các đường mà @sec:mltt-axioms đã hứa. Các vế trái là những hạng thức đóng của $\mathbf{2}$ không được tính thành hàm tạo nào, và chính tiên đề cho ta các đường này.
:::

## Hai luật của ua

Để hợp thành các tương đương, ta dùng dữ liệu tường minh. Cho $e = (f, ((g, \eta), (h, \varepsilon))) : A \simeq B$ và $e' = (f', ((g', \eta'), (h', \varepsilon'))) : B \simeq C$. Đặt

$$ \begin{aligned} e' \circ e := \bigl(f' \circ f, \bigl(&(g \circ g', \ x \mapsto \mathrm{ap}_g(\eta'(f(x))) \bullet \eta(x)), \\ &(h \circ h', \ z \mapsto \mathrm{ap}_{f'}(\varepsilon(h'(z))) \bullet \varepsilon'(z))\bigr)\bigr). \end{aligned} $$

Đường $\eta'(f(x))$ đi từ $g'(f'(f(x)))$ tới $f(x)$, nên đồng luân thứ nhất đi từ $g(g'(f'(f(x))))$ tới $x$. Tương tự, đồng luân thứ hai đi từ $f'(f(h(h'(z))))$ tới $z$. Đây là phần 1 của @prop:eqvt-two-of-three, viết cho dữ liệu khả nghịch hai phía. Với $e \equiv e' \equiv \mathrm{id}_A$, ta được $\mathrm{id}_A \circ \mathrm{id}_A \equiv \mathrm{id}_A$. Thật vậy, $\mathrm{ap}_{\lambda x. x}(\mathrm{refl}_x) \equiv \mathrm{refl}_x$, và $\mathrm{refl}_x \bullet \mathrm{refl}_x \equiv \mathrm{refl}_x$ vì phép nối tính theo đường thứ hai của nó (@def:pths-concatenation).

::: proposition prop:uafe-ua-laws (Các luật của ua) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Cho $A, B, C : \mathcal{U}_i$.

1. Có một đường $\mathrm{ua}(\mathrm{id}_A) = \mathrm{refl}_A$.
2. Với $p : A = B$ và $q : B = C$, có một đường $\mathrm{idtoeqv}(p \bullet q) = \mathrm{idtoeqv}(q) \circ \mathrm{idtoeqv}(p)$.
3. Với $e : A \simeq B$ và $e' : B \simeq C$, có một đường $\mathrm{ua}(e) \bullet \mathrm{ua}(e') = \mathrm{ua}(e' \circ e)$.
:::

::: proof
Phần 1. Theo định nghĩa, $\mathrm{id}_A \equiv \mathrm{idtoeqv}(\mathrm{refl}_A)$, nên $\theta_{\mathrm{refl}_A} : \mathrm{ua}(\mathrm{id}_A) = \mathrm{refl}_A$.

Phần 2. Cố định $p$. Ta dùng quy nạp đường có gốc theo $q$ (@thm:mltt-based-induction). Với $q \equiv \mathrm{refl}_B$, vế trái là $\mathrm{idtoeqv}(p)$, vì $p \bullet \mathrm{refl}_B \equiv p$. Vế phải là $\mathrm{id}_B \circ \mathrm{idtoeqv}(p)$. Ta dùng quy nạp đường theo $p$ để chứng minh $\mathrm{idtoeqv}(p) = \mathrm{id}_B \circ \mathrm{idtoeqv}(p)$ với mọi $B$ và $p$. Với $p \equiv \mathrm{refl}_A$, cả hai vế đều là $\mathrm{id}_A$ theo phán đoán, như phép tính ở trên cho thấy, và $\mathrm{refl}$ là đường cần tìm.

Phần 3. Đặt $p := \mathrm{ua}(e)$ và $q := \mathrm{ua}(e')$. Phần 2 và các đường $\omega_e$, $\omega_{e'}$ cho
$$ \mathrm{idtoeqv}(p \bullet q) = \mathrm{idtoeqv}(q) \circ \mathrm{idtoeqv}(p) = e' \circ \mathrm{idtoeqv}(p) = e' \circ e. $$
Đường thứ hai là $\mathrm{ap}_{k \mapsto k \circ \mathrm{idtoeqv}(p)}(\omega_{e'})$, và đường thứ ba là $\mathrm{ap}_{k \mapsto e' \circ k}(\omega_e)$. Gọi đường hợp thành là $r$. Khi đó $\theta_{p \bullet q}^{-1} \bullet \mathrm{ap}_{\mathrm{ua}}(r)$ đi từ $p \bullet q$ tới $\mathrm{ua}(e' \circ e)$.
:::

Phần 3 giữ nguyên thứ tự của công việc. Đường $\mathrm{ua}(e) \bullet \mathrm{ua}(e')$ đi theo $e$ trước rồi tới $e'$, và hợp thành $e' \circ e$ cũng áp dụng $e$ trước. Phần 1 nói rằng tương đương tầm thường cho đường tầm thường. Nói chung, một đường $\mathrm{ua}(e)$ không phải là $\mathrm{refl}$, như ta chỉ ra bây giờ.

::: proposition prop:uafe-universe-not-set (Một vòng trong vũ trụ không phải là refl) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Trong $\mathcal{U}_0$, kiểu $\mathbf{2} = \mathbf{2}$ có hai phần tử $\mathrm{refl}_{\mathbf{2}}$ và $\mathrm{ua}(\mathrm{exch})$, và có một hàm $(\mathrm{refl}_{\mathbf{2}} = \mathrm{ua}(\mathrm{exch})) \to \mathbf{0}$.
:::

::: proof
Cho $r : \mathrm{refl}_{\mathbf{2}} = \mathrm{ua}(\mathrm{exch})$. Áp dụng hàm $p \mapsto \mathrm{transport}^{X \mapsto X}(p, 0_{\mathbf{2}})$ cho $r$. Ta được một đường từ $\mathrm{transport}^{X \mapsto X}(\mathrm{refl}_{\mathbf{2}}, 0_{\mathbf{2}}) \equiv 0_{\mathbf{2}}$ tới $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{exch}), 0_{\mathbf{2}})$. @ex:uafe-exchange nối tiếp đường này tới $1_{\mathbf{2}}$. Vậy ta có một đường $0_{\mathbf{2}} = 1_{\mathbf{2}}$, và @prop:mltt-true-false biến nó thành một phần tử của $\mathbf{0}$.
:::

Vậy vũ trụ $\mathcal{U}_0$ có hai đường có cùng các đầu mút nhưng không bằng nhau. Chương 5 đặt một cái tên cho các kiểu mà trong đó hai đường song song bất kỳ đều bằng nhau, và $\mathcal{U}_0$ không phải là một kiểu như thế. @fig:uafe-two-loops vẽ hai vòng này. Tiên đề cũng cho $(\mathbf{2} = \mathbf{2}) \simeq (\mathbf{2} \simeq \mathbf{2})$. @ex:uafe-two-matchings trong @sec:uafe-property chứng minh rằng $\mathbf{2} \simeq \mathbf{2}$ có đúng hai phần tử $\mathrm{id}_{\mathbf{2}}$ và $\mathrm{exch}$, sai khác các đường. Đó là câu trả lời cho câu hỏi của Chương 1.

## Các vòng tại Fin 3

::: example ex:uafe-fin3 (Các vòng trong vũ trụ tại Fin 3)
Viết $0, 1, 2$ cho các phần tử của $\mathrm{Fin}(3)$ (@def:mltt-finite-types). Một hoán vị $\sigma$ là một ánh xạ có một ánh xạ nghịch đảo. Nghịch đảo này, cùng với các đồng luân được định nghĩa theo từng trường hợp, cho một phần tử của $\mathrm{Fin}(3) \simeq \mathrm{Fin}(3)$, như với phép đổi chỗ. Có sáu hoán vị, và mỗi hoán vị cho một vòng $\mathrm{ua}(\sigma)$ trong $\mathcal{U}_0$ tại $\mathrm{Fin}(3)$. Sáu vòng này đôi một khác nhau. Cho $\sigma(k)$ và $\tau(k)$ là hai phần tử khác nhau. Một đường $\mathrm{ua}(\sigma) = \mathrm{ua}(\tau)$ cho một đường $\sigma(k) = \tau(k)$, nhờ phép vận chuyển tại $k$ như trong chứng minh của @prop:uafe-universe-not-set. Đường này cho một phần tử của $\mathbf{0}$, nhờ một họ như trong @prop:mltt-true-false.

Theo phần 3 của @prop:uafe-ua-laws, phép nối các vòng là phép hợp thành các hoán vị: $\mathrm{ua}(\sigma) \bullet \mathrm{ua}(\tau) = \mathrm{ua}(\tau \circ \sigma)$, trước hết là $\sigma$ rồi tới $\tau$. Lấy chu trình $\sigma$ với $0 \mapsto 1 \mapsto 2 \mapsto 0$ và chuyển vị $\tau$ của $0$ và $1$. Khi đó $\tau \circ \sigma$ đưa $0, 1, 2$ tới $0, 2, 1$, còn $\sigma \circ \tau$ đưa chúng tới $2, 1, 0$. Vậy $\mathrm{ua}(\sigma) \bullet \mathrm{ua}(\tau)$ và $\mathrm{ua}(\tau) \bullet \mathrm{ua}(\sigma)$ là hai vòng khác nhau, và không gian vòng của @def:pths-loops tại $\mathrm{Fin}(3)$ không giao hoán. Để thấy điều này, chỉ cần phép vận chuyển tại $0$ như ở trên. @fig:uafe-fin3 vẽ sáu vòng.

Ở đây $\tau \circ \sigma$ mang dữ liệu của một hợp thành, chứ không mang dữ liệu được định nghĩa theo từng trường hợp. Hai tương đương có cùng các giá trị thì bằng nhau, như @cor:uafe-equal-maps chứng minh ở phần sau với tính ngoại diên của hàm. Vậy $\mathrm{ua}(\tau \circ \sigma)$ bằng vòng của hoán vị $(0, 2, 1)$ với dữ liệu được định nghĩa theo từng trường hợp.
:::

::: figure fig:uafe-fin3 {fig=f11-uafe-fin3 width=0.8}
Sáu vòng trong $\mathcal{U}_0$ tại $\mathrm{Fin}(3)$, mỗi hoán vị một vòng. Mỗi vòng mang hoán vị của nó, viết dưới dạng $(\sigma(0), \sigma(1), \sigma(2))$. Vòng $(0, 1, 2)$ bằng $\mathrm{ua}(\mathrm{id}_{\mathrm{Fin}(3)})$ theo @cor:uafe-equal-maps, nên nó là $\mathrm{refl}$, sai khác một đường. Nối hai vòng, ta được vòng của hoán vị hợp thành, trong đó hoán vị thứ nhất được áp dụng trước.
:::

Chương trình của `examples/F11/univalence` liệt kê các hoán vị của $\mathrm{Fin}(n)$ và kiểm tra rằng có $n!$ hoán vị với $n \le 6$, trong đó có $6$ hoán vị với $n = 3$. Chương trình cũng kiểm tra hai hợp thành ở trên. Một mô hình hữu hạn minh họa các ví dụ này. Nó không chứng minh định lý nào của lý thuyết kiểu, và bản thân các vòng chỉ có được nhờ tiên đề.

::: check chk:uafe-univalence

1. Vì sao $\mathrm{ua}(\mathrm{id}_A) \equiv \mathrm{refl}_A$ không phải là một đẳng thức phán đoán? Đường nào thay cho nó?
2. Hãy tính $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{exch}) \bullet \mathrm{ua}(\mathrm{exch}), 0_{\mathbf{2}})$, sai khác một đường, nhờ phần 1 của @prop:pths-transport-laws.
3. Trong @ex:uafe-fin3, hoán vị nào tương ứng với $\mathrm{ua}(\tau) \bullet \mathrm{ua}(\tau)$, sai khác một đường? Bạn có thể dùng @cor:uafe-equal-maps của @sec:uafe-property.
:::
