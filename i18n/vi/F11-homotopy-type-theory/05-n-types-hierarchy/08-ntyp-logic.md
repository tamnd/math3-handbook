---
title: "Logic với các mệnh đề"
source: content/F11-homotopy-type-theory/05-n-types-hierarchy/08-ntyp-logic.md
source_hash: "61b4c044"
translator: agent
reviewed_by: ""
---

Trong @sec:mltt-logic, một kiểu được hiểu là một phát biểu, và một phần tử của kiểu là một chứng minh của phát biểu đó. Khi có tính đơn trị, cách hiểu này cần được dùng cẩn thận. Một kiểu như $\mathbf{2}$ có hai chứng minh khác nhau, và một hàm trên mọi kiểu phải đối xử với hai chứng minh ấy như nhau. Mục này chỉ ra hệ quả của điều đó: không hàm nào chọn được một phần tử của $A$ từ một chứng minh của $\neg\neg A$, cho mọi kiểu $A$ cùng một lúc. Sau đó ta phát biểu luật bài trung và phép hạ bậc vũ trụ chỉ cho các mệnh đề, dưới dạng các giả thiết mà một định lý nêu tên.

## Không thể chọn từ một phủ định kép

Nhắc lại rằng $\neg B := B \to \mathbf{0}$. Với mỗi kiểu $A$, có một ánh xạ $A \to \neg\neg A$, đó là $a \mapsto \lambda n.\, n(a)$. Ánh xạ theo chiều kia mới là vấn đề.

::: theorem thm:ntyp-no-naive-negation (Không có phép khử phủ định kép chung cho mọi kiểu) {lean="none: the proof uses univalence, which contradicts proof irrelevance in Lean, and the statement is false there, since classical logic gives such a function"}
Kiểu
$$ \Bigl(\prod_{A : \mathcal{U}_i} \neg\neg A \to A\Bigr) \to \mathbf{0} $$
có một phần tử. Chứng minh dùng tiên đề cho $\mathcal{U}_i$.
:::

::: proof
Cho $f : \prod_{A : \mathcal{U}_i} \neg\neg A \to A$. Ta dựng một phần tử của $\mathbf{0}$ trong tám bước.

1. Kiểu $\mathbf{2}$ nằm trong $\mathcal{U}_0$, nên cũng nằm trong $\mathcal{U}_i$. Cho $\mathrm{exch} : \mathbf{2} \simeq \mathbf{2}$ là phép đổi chỗ của @ex:uafe-exchange, và đặt $p := \mathrm{ua}(\mathrm{exch}) : \mathbf{2} = \mathbf{2}$ trong $\mathcal{U}_i$.
2. Đặt $P(X) := \neg\neg X \to X$ với $X : \mathcal{U}_i$. Khi đó $f(\mathbf{2}) : P(\mathbf{2})$, và @def:pths-apd cho đường $\mathrm{apd}_f(p) : \mathrm{transport}^P(p, f(\mathbf{2})) = f(\mathbf{2})$.
3. Họ $P$ là một họ các kiểu hàm, từ $X \mapsto \neg\neg X$ tới $X \mapsto X$. Vậy @prop:pths-transport-functions cho một đường từ vế trái của bước 2 tới hàm
$$ \lambda v.\, \mathrm{transport}^{X \mapsto X}\bigl(p, f(\mathbf{2})(\mathrm{transport}^{X \mapsto \neg\neg X}(p^{-1}, v))\bigr). $$
Đảo ngược đường này rồi nối với $\mathrm{apd}_f(p)$, ta được một đường $h$ từ hàm này tới $f(\mathbf{2})$.
4. Cho $u : \neg\neg\mathbf{2}$ là một phần tử bất kỳ. Hàm $\mathrm{ev}_u(k) := k(u)$ cho $\mathrm{ap}_{\mathrm{ev}_u}(h)$, là một đường
$$ \mathrm{transport}^{X \mapsto X}\bigl(p, f(\mathbf{2})(\mathrm{transport}^{X \mapsto \neg\neg X}(p^{-1}, u))\bigr) = f(\mathbf{2})(u). $$
Bước này không cần tính ngoại diên của hàm, vì $\mathrm{ap}$ của một phép lấy giá trị luôn có sẵn.
5. Kiểu $\neg\neg\mathbf{2}$ là một mệnh đề, vì $\neg B$ là một mệnh đề với mọi $B : \mathcal{U}_i$ (@exr:ntyp-negation-prop). Vậy có một đường $\mathrm{transport}^{X \mapsto \neg\neg X}(p^{-1}, u) = u$. Đây là bước duy nhất dùng @thm:uafe-funext. Áp dụng $\mathrm{ap}$ của $w \mapsto \mathrm{transport}^{X \mapsto X}(p, f(\mathbf{2})(w))$ cho đường này, và nối nghịch đảo của kết quả với đường của bước 4. Đặt $b := f(\mathbf{2})(u)$. Ta được một đường $\mathrm{transport}^{X \mapsto X}(p, b) = b$.
6. Theo @lem:uafe-transport-ua, $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{exch}), b) = \mathrm{exch}(b)$. Vậy có một đường $\mathrm{exch}(b) = b$.
7. Phép đổi chỗ không giữ nguyên phần tử nào của $\mathbf{2}$: kiểu $\prod_{c : \mathbf{2}} (\mathrm{exch}(c) = c) \to \mathbf{0}$ có một phần tử. Ta dùng quy nạp theo $c$. Với $c \equiv 0_{\mathbf{2}}$, ta có $\mathrm{exch}(c) \equiv 1_{\mathbf{2}}$, nên đường đã cho là một đường $1_{\mathbf{2}} = 0_{\mathbf{2}}$. Nghịch đảo của nó đi tới $\mathbf{0}$ theo @prop:mltt-true-false. Với $c \equiv 1_{\mathbf{2}}$, đường đã cho có kiểu $0_{\mathbf{2}} = 1_{\mathbf{2}}$, và @prop:mltt-true-false áp dụng được trực tiếp.
8. Còn phải chọn $u$. Đặt $u := \lambda w.\, w(0_{\mathbf{2}})$, một phần tử của $\neg\neg\mathbf{2}$. Áp dụng bước 7 tại $c := b$ cho đường của bước 6, ta được một phần tử của $\mathbf{0}$.
:::

Chứng minh này ngắn vì giá trị $f(\mathbf{2})(u)$ là một phần tử cố định của $\mathbf{2}$, nhưng $\mathrm{apd}_f$ buộc nó phải bằng chính ảnh của nó qua phép đổi chỗ. Không có tính đơn trị thì không có đường $p$, và lập luận hỏng ngay ở bước 1. @prop:mltt-double-negation không mâu thuẫn với điều này: với mỗi kiểu $A$ riêng lẻ, kiểu $\neg\neg(A + \neg A)$ có một phần tử. Điều mà tính đơn trị bác bỏ là một hàm dùng được đồng loạt cho mọi kiểu.

Kết luận này cũng đúng cho luật bài trung không hạn chế, vì từ luật ấy ta được một phép khử phủ định kép.

::: corollary cor:ntyp-no-naive-lem (Không có luật bài trung cho mọi kiểu) {lean="none: the proof uses univalence, which contradicts proof irrelevance in Lean, and the statement is false there, since classical logic gives excluded middle for all types"}
Kiểu $\bigl(\prod_{A : \mathcal{U}_i} A + \neg A\bigr) \to \mathbf{0}$ có một phần tử. Chứng minh dùng tiên đề cho $\mathcal{U}_i$.
:::

::: proof
Cho $g : \prod_{A : \mathcal{U}_i} A + \neg A$. Với $A : \mathcal{U}_i$ và $w : \neg\neg A$, ta định nghĩa $f(A)(w)$ nhờ quy nạp theo $g(A)$. Trong trường hợp $\mathrm{inl}(a)$, đặt $f(A)(w) := a$. Trong trường hợp $\mathrm{inr}(n)$, ta có $w(n) : \mathbf{0}$, và ta đặt $f(A)(w) := \mathrm{ind}_{\mathbf{0}}(w(n))$. Bây giờ áp dụng @thm:ntyp-no-naive-negation cho $f$, ta được một phần tử của $\mathbf{0}$.
:::

## Luật bài trung như một giả thiết

Khó khăn trong chứng minh đến từ một kiểu có hai phần tử khác nhau. Với một mệnh đề, hai phần tử bất kỳ đều bằng nhau, nên mỗi ánh xạ từ mệnh đề đó tới chính nó giữ nguyên mỗi phần tử, sai khác một đường. Khi đó bước 7 không cho mâu thuẫn nào. Đó là lý do luật bài trung chỉ được phát biểu cho các mệnh đề.

::: definition def:ntyp-lem (Luật bài trung cho mệnh đề) {lean="none: Lean's excluded middle is a theorem about its own universe of propositions, which is another notion, and math3-lean has no tie yet"}
Trong vũ trụ $\mathcal{U}_i$, **luật bài trung cho mệnh đề** là kiểu
$$ \mathrm{LEM}_i := \prod_{P : \mathcal{U}_i} \mathrm{isProp}(P) \to P + \neg P. $$
Đó là một kiểu của $\mathcal{U}_{i+1}$, vì nó lượng hóa trên $\mathcal{U}_i$.
:::

$\mathrm{LEM}_i$ là một mệnh đề. Với một mệnh đề $P$, kiểu $P + \neg P$ là một mệnh đề theo @exr:ntyp-sum-prop, vì $\neg P$ là một mệnh đề và $P \times \neg P$ rỗng. Khi đó phần 4 của @thm:ntyp-closure, dùng hai lần, chỉ ra rằng tích trên $P$ là một mệnh đề. Bước này dùng tiên đề cho $\mathcal{U}_{i+1}$. Vậy $\mathrm{LEM}_i$ không đòi hỏi chọn dữ liệu nào: nó là một tính chất của vũ trụ $\mathcal{U}_i$.

$\mathrm{LEM}_i$ không phải là một định lý của lý thuyết kiểu của chúng ta. Nhưng nó cũng không bị bác bỏ. Cuốn sách HoTT nói rằng nó “có thể được giả thiết như một tiên đề mà vẫn phi mâu thuẫn” (may be consistently assumed as an axiom) [@hottbook2013, Section 3.4], và cuốn sách nói thêm rằng dạng cho mọi kiểu thì không như vậy. Trong bộ sách này, $\mathrm{LEM}_i$ không bao giờ được dùng một cách lặng lẽ. Một kết quả cần đến nó thì nêu nó thành một giả thiết, chẳng hạn “nếu $\mathrm{LEM}_0$ có một phần tử thì ...”. Một kết quả như thế là một hàm đi ra từ $\mathrm{LEM}_0$, và nó không nói gì khi $\mathrm{LEM}_0$ rỗng.

Vì $\mathrm{LEM}_{i+1}$ lượng hóa trên $\mathcal{U}_{i+1}$, và $\mathcal{U}_i$ là một phần của $\mathcal{U}_{i+1}$ nhờ tính tích lũy, một phần tử của $\mathrm{LEM}_{i+1}$ cho một phần tử của $\mathrm{LEM}_i$. Ta không bao giờ dùng một ánh xạ theo chiều kia.

## Phép hạ bậc vũ trụ như một giả thiết

Viết $\mathrm{hProp}_{\mathcal{U}_i} := \sum_{P : \mathcal{U}_i} \mathrm{isProp}(P)$, một kiểu của $\mathcal{U}_{i+1}$, như trong @sec:ntyp-propositions. Nhờ tính tích lũy, mỗi $P : \mathcal{U}_i$ cũng là một phần tử của $\mathcal{U}_{i+1}$, với cùng kiểu $\mathrm{isProp}(P)$. Vậy có một ánh xạ
$$ \iota_i : \mathrm{hProp}_{\mathcal{U}_i} \to \mathrm{hProp}_{\mathcal{U}_{i+1}}, \qquad \iota_i(P, s) := (P, s). $$

::: definition def:ntyp-resizing (Phép hạ bậc vũ trụ cho mệnh đề) {lean="none: Lean's universe of propositions is impredicative by a rule of its kernel, which is another notion, and math3-lean has no tie yet"}
Với vũ trụ $\mathcal{U}_i$, **phép hạ bậc vũ trụ cho mệnh đề** (propositional resizing) là kiểu $\mathrm{PR}_i := \mathrm{biinv}(\iota_i)$, phát biểu rằng phép bao hàm $\iota_i$ là một tương đương. Đó là một kiểu của $\mathcal{U}_{i+2}$.
:::

Mỗi phần của một phần tử của $\mathrm{PR}_i$ là dữ liệu thông thường: một ánh xạ ngược lại từ $\mathrm{hProp}_{\mathcal{U}_{i+1}}$ và hai đồng luân. Theo phần 2 của @thm:uafe-equivalence-property, $\mathrm{biinv}(\iota_i)$ co rút được ngay khi nó có một phần tử. Bước này dùng tiên đề cho $\mathcal{U}_{i+2}$. Một kiểu co rút được là một mệnh đề (@prop:ntyp-cumulative), nên @lem:ntyp-level-inhabited với $n = -1$ chỉ ra rằng $\mathrm{biinv}(\iota_i)$ là một mệnh đề. Vậy $\mathrm{PR}_i$ cũng là một tính chất. Với $\mathrm{PR}_i$, mỗi mệnh đề của $\mathcal{U}_{i+1}$ bằng một mệnh đề của $\mathcal{U}_i$. Chẳng hạn, kiểu $\mathrm{LEM}_i$, vốn nằm trong $\mathcal{U}_{i+1}$, khi đó có một bản sao trong $\mathcal{U}_i$. Cuốn sách HoTT nói rằng “giả thiết điều này là phi mâu thuẫn” (is consistent to suppose) [@hottbook2013, Section 3.5]. Ta xem $\mathrm{PR}_i$ như đã xem $\mathrm{LEM}_i$: đó là một giả thiết được nêu tên, ở một cấp vũ trụ xác định. @exr:ntyp-lem-two chỉ ra rằng $\mathrm{LEM}_{i+1}$ cho $\mathrm{PR}_i$.

## Phần tiếp theo: các kiểu có một vòng

Trong chương này, mọi kiểu mà ta đã chứng minh không phải là tập hợp đều được dựng từ một vũ trụ. Chương 6 thêm một loại kiểu mới, được cho bởi các điểm và các đường: đường tròn $S^1$, với một điểm và một vòng. Chương 6 chỉ ra rằng vòng này không phải là $\mathrm{refl}$, nên đường tròn không phải là một tập hợp. Đường tròn được dựng mà không cần vũ trụ nào, nhưng chứng minh rằng vòng của nó không tầm thường dùng tiên đề cho $\mathcal{U}_0$. Sau đó Chương 7 dựng các phép chặt cụt, chúng biến một kiểu bất kỳ thành một mệnh đề, một tập hợp hoặc một $n$-kiểu. Với các phép này, “có một” không còn phải có nghĩa là dữ liệu.

::: check chk:ntyp-logic

1. Trong bước 5 của chứng minh @thm:ntyp-no-naive-negation, vì sao việc $\neg\neg\mathbf{2}$ là một mệnh đề lại quan trọng?
2. Vì sao $\mathrm{LEM}_i$ nằm trong $\mathcal{U}_{i+1}$ chứ không nằm trong $\mathcal{U}_i$?
3. Nếu $\mathrm{LEM}_i$ có một phần tử thì $\neg\neg A \to A$ có phải là một định lý với mỗi mệnh đề $A$ không?
:::
