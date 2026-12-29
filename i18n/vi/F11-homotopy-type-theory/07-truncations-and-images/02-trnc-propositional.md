---
title: "Phép chặt cụt mệnh đề và logic"
source: content/F11-homotopy-type-theory/07-truncations-and-images/02-trnc-propositional.md
source_hash: "91e1ebf6"
translator: agent
reviewed_by: ""
---

Mục này thêm phép chặt cụt mệnh đề $\lVert A \rVert$ vào lý thuyết kiểu, dưới dạng trường hợp $n = -1$ của lược đồ quy tắc thứ ba ở @sec:mltt-axioms. Sau đó ta dùng nó cho logic: “tồn tại thuần túy” và “hoặc theo nghĩa tồn tại thuần túy”. Cuối mục là ba sự kiện về phép chọn. Một hàm có giá trị duy nhất sai khác một đường có thể được lấy ra khỏi một phép chặt cụt. Việc chọn một phần tử từ $\lVert A \rVert$ cho mọi $A$ cùng một lúc mâu thuẫn với tính đơn trị. Tiên đề chọn cho các tập hợp là một giả thiết được nêu tên, và chương này không giả thiết nó.

## Các quy tắc

::: definition def:trnc-propositional (Phép chặt cụt mệnh đề) {lean="none: Lean's Nonempty is a Prop with a proof irrelevant equality, so the induction rule into families of propositions in all universes and the judgement on points have no content there"}
Cho $A : \mathcal{U}_i$. **Phép chặt cụt mệnh đề** (propositional truncation) của $A$ là một kiểu $\lVert A \rVert$ với các quy tắc sau.

1. Tạo kiểu: $\lVert A \rVert$ là một kiểu của $\mathcal{U}_i$.
2. Hàm tạo: một điểm $\lvert a \rvert : \lVert A \rVert$ với mỗi $a : A$, và một phần tử $\tau_A : \mathrm{isProp}(\lVert A \rVert)$.
3. Quy nạp: cho $P : \lVert A \rVert \to \mathcal{U}_j$, với vũ trụ $\mathcal{U}_j$ bất kỳ, kèm $\sigma : \prod_{z : \lVert A \rVert} \mathrm{isProp}(P(z))$, và cho $d : \prod_{a : A} P(\lvert a \rvert)$. Khi đó có một hàm $\mathrm{ind}_{\lVert \cdot \rVert}(P, \sigma, d) : \prod_{z : \lVert A \rVert} P(z)$.
4. Tính: $\mathrm{ind}_{\lVert \cdot \rVert}(P, \sigma, d)(\lvert a \rvert) \equiv d(a)$ với mỗi $a : A$, theo phán đoán.

Ta gọi $\lvert a \rvert$ là ảnh chặt cụt của $a$, và ta nói rằng $A$ có phần tử theo nghĩa tồn tại thuần túy nếu ta có một phần tử của $\lVert A \rVert$.
:::

Các quy tắc này thuộc trường hợp $n = -1$ của lược đồ cho $\lVert A \rVert_n$ ở @sec:mltt-axioms, mà @def:trnc-n phát biểu đầy đủ. Ta viết $\lVert A \rVert$ thay cho $\lVert A \rVert_{-1}$ và $\lvert a \rvert$ thay cho $\lvert a \rvert_{-1}$, và các quy tắc ở trên có được từ các quy tắc của @def:trnc-n tại $n = -1$. Hai dạng khác nhau ở một điểm. Lược đồ dùng $\mathrm{isTrunc}_{-1}$ ở chỗ các quy tắc trên dùng $\mathrm{isProp}$. Theo @prop:ntyp-prop-characterization, có các ánh xạ theo cả hai chiều giữa $\mathrm{isTrunc}_{-1}(X)$ và $\mathrm{isProp}(X)$ với mỗi kiểu $X$, không cần tiên đề nào. Vậy đặt $\tau_A(u, v) := \mathrm{pr}_1(\tau^{-1}_A(u, v))$, trong đó $\tau^{-1}_A$ là hàm tạo của @def:trnc-n ở bậc $-1$. Với phép quy nạp, hãy biến $\sigma$ thành một chứng minh rằng mỗi $P(z)$ là một $(-1)$-kiểu, rồi dùng quy tắc của lược đồ. Quy tắc tính vẫn là một phán đoán. Vậy cuốn sách này có một lý thuyết về các phép chặt cụt, không phải hai.

Không có quy tắc tính nào cho $\tau_A$. Các giá trị của nó là các đường trong $\lVert A \rVert$, và hai đường bất kỳ giữa hai điểm của một mệnh đề đều bằng nhau, theo @prop:ntyp-prop-characterization. Vậy một quy tắc cho chúng sẽ không nói thêm điều gì mới. Chứng minh $\sigma$ là một phần trong dữ liệu của quy tắc quy nạp. @sec:mltt-axioms chỉ ra rằng quy tắc hỏng nếu thiếu nó: với họ $\mathbf{2}$, quy tắc sẽ cho $0_{\mathbf{2}} = 1_{\mathbf{2}}$.

Cách dùng phổ biến nhất của quy tắc là với một họ hằng.

::: corollary cor:trnc-recursion (Các ánh xạ đi vào một mệnh đề) {lean="none: Lean's Nonempty.elim does this for a Prop, whose equality is proof irrelevant, so the judgement on points has no content there"}
Cho $A : \mathcal{U}_i$, cho $B : \mathcal{U}_j$ là một mệnh đề, và cho $f : A \to B$. Khi đó có một ánh xạ $\bar f : \lVert A \rVert \to B$ với $\bar f(\lvert a \rvert) \equiv f(a)$ với mỗi $a : A$.
:::

::: proof
Áp dụng @def:trnc-propositional cho họ hằng $P(z) := B$, với $\sigma(z)$ là chứng minh đã cho rằng $B$ là một mệnh đề và $d := f$. Quy tắc tính cho phán đoán cần có.
:::

Cuốn sách này lấy các quy tắc của @def:trnc-propositional làm một lược đồ, giống như với đường tròn và đối tích thớ. Người ta đã biết hai phép dựng từ các quy tắc khác, và ta dẫn chúng mà không chứng minh. Phép thứ nhất là phép dựng trục và nan hoa (hub and spoke), dựng $\lVert A \rVert_n$ từ các mặt cầu và các đối tích thớ [@hottbook2013, Sections 6.7 and 7.3]. Phép thứ hai là phép dựng bằng phép nối (join construction) của Rijke. Nó dựng ảnh của một ánh xạ, và từ đó dựng phép $n$-chặt cụt với mỗi $n \ge -1$, trong một vũ trụ đơn trị đóng dưới các bộ đối cân bằng [@rijke2017]. Không chứng minh nào trong cuốn sách này dùng hai phép dựng đó.

## Logic với các phép chặt cụt

Trong @sec:mltt-logic, một phát biểu là một kiểu, và chứng minh của nó là một phần tử. Với “có một”, cách hiểu này cho một kiểu $\Sigma$, và một phần tử của kiểu đó nêu tên một vật chứng. Phép chặt cụt cho một cách hiểu thứ hai, không nêu tên vật chứng nào.

::: definition def:trnc-logic (Tồn tại thuần túy và phép hoặc theo nghĩa tồn tại thuần túy) {lean="none: Lean's Exists and Or are Props with a proof irrelevant equality; the truncation of a Σ-type in a univalent universe has no counterpart there"}
Cho $A : \mathcal{U}_i$, $P : A \to \mathcal{U}_j$ và $B : \mathcal{U}_j$.

1. Sự **tồn tại thuần túy** (mere existence) của một $x$ với $P(x)$ là kiểu
$$ \exists_{x : A} P(x) := \Bigl\lVert \sum_{x : A} P(x) \Bigr\rVert. $$
Ta đọc nó là “tồn tại thuần túy một $x : A$ với $P(x)$”.
2. Kiểu $A \lor B := \lVert A + B \rVert$ được đọc là “$A$ hoặc $B$, theo nghĩa tồn tại thuần túy”.

Cả hai đều là mệnh đề, nhờ hàm tạo $\tau$.
:::

Từ đây trở đi, ta cố định cách dùng từ. “Có một $x$ với $P(x)$” và “$x$ nào đó có $P(x)$” chỉ một phần tử của $\sum_{x : A} P(x)$. “Tồn tại thuần túy” chỉ một phần tử của $\exists_{x : A} P(x)$. “$A$ hoặc $B$” chỉ một phần tử của $A + B$, còn “$A$ hoặc $B$, theo nghĩa tồn tại thuần túy” chỉ một phần tử của $A \lor B$. “$A$ khi và chỉ khi $B$” chỉ các ánh xạ $A \to B$ và $B \to A$. Khi $A$ và $B$ là các mệnh đề, các ánh xạ này tạo thành một tương đương theo @lem:ntyp-logical-equivalence.

Bảng sau liệt kê logic của các mệnh đề. Cho $P$ và $Q$ là các mệnh đề, và cho $R : A \to \mathcal{U}_j$ là một họ các mệnh đề.

| Phát biểu | Kiểu | Vì sao nó là một mệnh đề |
| --- | --- | --- |
| đúng | $\mathbf{1}$ | @prop:ntyp-prop-characterization |
| sai | $\mathbf{0}$ | @prop:ntyp-prop-characterization |
| $P$ và $Q$ | $P \times Q$ | phần 3 của @thm:ntyp-closure |
| $P$ kéo theo $Q$ | $P \to Q$ | phần 4 của @thm:ntyp-closure |
| với mọi $x$, $R(x)$ | $\prod_{x : A} R(x)$ | phần 4 của @thm:ntyp-closure |
| $P$ hoặc $Q$, theo nghĩa tồn tại thuần túy | $\lVert P + Q \rVert$ | hàm tạo $\tau$ |
| tồn tại thuần túy $x$ với $R(x)$ | $\lVert \sum_{x : A} R(x) \rVert$ | hàm tạo $\tau$ |

Chỉ hai hàng cuối cần phép chặt cụt. Tổng $P + Q$ là một mệnh đề chỉ khi $P$ và $Q$ loại trừ nhau (@exr:ntyp-sum-prop). Kiểu $\Sigma$ nói chung không phải là một mệnh đề, như ví dụ tiếp theo chỉ ra.

::: example ex:trnc-ninety-one (Một ước của 91, có và không có dữ liệu)
Với $d, n : \mathbb{N}$, đặt $(d \mid n) := \sum_{k : \mathbb{N}} (d \cdot k = n)$. Xét phát biểu “một số nào đó là ước của $91$ và khác $1$ và $91$”. Hiểu như dữ liệu, đó là kiểu
$$ D := \sum_{d : \mathbb{N}} (d \mid 91) \times \neg(d = 1) \times \neg(d = 91). $$
Vì $91 = 7 \cdot 13$, kiểu $D$ có một phần tử $w_7$ với thành phần thứ nhất là $7$ và một phần tử $w_{13}$ với thành phần thứ nhất là $13$. Một đường $w_7 = w_{13}$ sẽ cho $7 = 13$ nhờ $\mathrm{ap}_{\mathrm{pr}_1}$, và @prop:pths-nat-codes bác bỏ đường này. Vậy $D$ không phải là một mệnh đề. Một chứng minh của $D$ nêu tên một ước.

Phát biểu theo nghĩa tồn tại thuần túy là $\lVert D \rVert$. Nó có các điểm $\lvert w_7 \rvert$ và $\lvert w_{13} \rvert$, và $\tau_D$ làm cho chúng bằng nhau. Một ánh xạ $\lVert D \rVert \to \mathbb{N}$ đưa $\lvert w \rvert$ tới $\mathrm{pr}_1(w)$ sẽ đưa hai điểm bằng nhau tới $7$ và $13$. Vậy @cor:trnc-recursion không áp dụng được, và không ánh xạ nào đi ra từ $\lVert D \rVert$ đọc được ước của mỗi $w$. Phát biểu “$91$ không phải là số nguyên tố” là một mệnh đề, và nó suy ra được từ $\lVert D \rVert$.
:::

Quy tắc của một phép chặt cụt chỉ cho các ánh xạ đi vào các mệnh đề. Vì vậy một chứng minh dùng quy tắc này để đi từ $\lVert D \rVert$ tới một đích trước hết phải kiểm tra rằng đích đó là một mệnh đề. Với một đích khác, ta cần nhiều hơn: một vật chứng duy nhất, như trong @prop:trnc-unique-choice dưới đây, hoặc các kết quả của @sec:trnc-known.

## Phép chọn duy nhất

::: proposition prop:trnc-unique-choice (Phép chọn duy nhất) {lean="none: Lean's Classical.choose gives this from an axiom; here the proof uses no axiom, and Lean's Exists is a Prop with a proof irrelevant equality"}
Cho $A$ và $B$ là các kiểu và $R : A \to B \to \mathcal{U}_j$ là một họ trong đó mỗi $R(a, b)$ là một mệnh đề. Cho
$$ e : \prod_{a : A} \Bigl\lVert \sum_{b : B} R(a, b) \Bigr\rVert, \qquad u : \prod_{a : A} \prod_{b, b' : B} R(a, b) \to R(a, b') \to (b = b'). $$
Khi đó có một hàm $g : A \to B$ kèm một phần tử của $\prod_{a : A} R(a, g(a))$. Chứng minh không dùng tiên đề nào.
:::

::: proof
Cố định $a : A$ và đặt $S(a) := \sum_{b : B} R(a, b)$. Trước hết, $S(a)$ là một mệnh đề. Cho $(b, r), (b', r') : S(a)$. Khi đó $p := u(a, b, b', r, r') : b = b'$. Các phần tử $\mathrm{transport}^{R(a, -)}(p, r)$ và $r'$ của $R(a, b')$ bằng nhau, vì $R(a, b')$ là một mệnh đề. Vậy @thm:pths-sigma-paths cho một đường $(b, r) = (b', r')$.

Bây giờ @cor:trnc-recursion với ánh xạ đồng nhất của $S(a)$ cho một ánh xạ $\lVert S(a) \rVert \to S(a)$. Áp dụng nó cho $e(a)$ và gọi kết quả là $c(a)$. Đặt $g(a) := \mathrm{pr}_1(c(a))$. Khi đó $\mathrm{pr}_2(c(a)) : R(a, g(a))$, và đó là khẳng định thứ hai.
:::

Mỗi giả thiết đều cần thiết. Nếu không có $u$, cho $A := \mathbf{1}$, cho $B := Y$ với một kiểu $Y$, và cho $R(\star, y) := \mathbf{1}$. Khi đó $e$ có được từ một phần tử của $\lVert Y \rVert$, và kết luận sẽ cho $g(\star) : Y$. Vậy ta sẽ có một ánh xạ $\lVert Y \rVert \to Y$ với mọi kiểu $Y$, và kết quả tiếp theo bác bỏ điều đó. Giả thiết rằng mỗi $R(a, b)$ là một mệnh đề cũng cần thiết. Cho $A := \mathbf{1}$, $B := \mathbf{1}$ và $R(\star, \star) := Y$ với một kiểu $Y$. Khi đó có $u$, vì $\mathbf{1}$ co rút được. Kết luận lại sẽ cho $Y$ từ $\lVert Y \rVert$ với mọi kiểu $Y$.

## Không có phép chọn cho mọi kiểu

Với một kiểu $A$ riêng lẻ, có thể có một ánh xạ $\lVert A \rVert \to A$. Có một ánh xạ như thế nếu $A$ có một phần tử $a$: hãy lấy ánh xạ hằng tại $a$. Có một ánh xạ như thế nếu $A$ là một mệnh đề, theo @cor:trnc-recursion. Điều không thể có là một hàm dùng được đồng loạt cho mọi kiểu. Chứng minh đi theo chứng minh của @thm:ntyp-no-naive-negation.

::: proposition prop:trnc-no-global-choice (Không có phép chọn cho mọi kiểu) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Kiểu
$$ \Bigl(\prod_{A : \mathcal{U}_i} \lVert A \rVert \to A\Bigr) \to \mathbf{0} $$
có một phần tử. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_i$, và không dùng tính ngoại diên của hàm.
:::

::: proof
Cho $f : \prod_{A : \mathcal{U}_i} \lVert A \rVert \to A$. Ta dựng một phần tử của $\mathbf{0}$ trong bảy bước.

1. Kiểu $\mathbf{2}$ nằm trong $\mathcal{U}_0$, nên cũng nằm trong $\mathcal{U}_i$. Cho $\mathrm{exch} : \mathbf{2} \simeq \mathbf{2}$ là phép đổi chỗ của @ex:uafe-exchange. Tiên đề cho $\mathcal{U}_i$ cho $p := \mathrm{ua}(\mathrm{exch}) : \mathbf{2} = \mathbf{2}$ trong $\mathcal{U}_i$.
2. Đặt $P(X) := \lVert X \rVert \to X$ với $X : \mathcal{U}_i$. Khi đó $f(\mathbf{2}) : P(\mathbf{2})$, và @def:pths-apd cho $\mathrm{apd}_f(p) : \mathrm{transport}^P(p, f(\mathbf{2})) = f(\mathbf{2})$.
3. Phép vận chuyển của một hàm. Họ $P$ gồm các kiểu hàm từ $X \mapsto \lVert X \rVert$ tới $X \mapsto X$. Theo @prop:pths-transport-functions, vế trái của bước 2 bằng
$$ \lambda v.\, \mathrm{transport}^{X \mapsto X}\bigl(p, f(\mathbf{2})(\mathrm{transport}^{X \mapsto \lVert X \rVert}(p^{-1}, v))\bigr). $$
Cùng với $\mathrm{apd}_f(p)$, ta được một đường $h$ từ hàm này tới $f(\mathbf{2})$.
4. Phép vận chuyển của một điểm $\lvert x \rvert$. Với mỗi đường $q : X = Y$ trong $\mathcal{U}_i$ và $x : X$, có một đường
$$ \mathrm{transport}^{X \mapsto \lVert X \rVert}(q, \lvert x \rvert) = \lvert \mathrm{transport}^{X \mapsto X}(q, x) \rvert, $$
nhờ quy nạp đường có gốc theo $q$: tại $\mathrm{refl}$, cả hai vế đều tính ra $\lvert x \rvert$. Với $q := p^{-1}$ và phần 2 của @lem:uafe-transport-ua, vận chuyển $\lvert x \rvert$ dọc theo $p^{-1}$ cho $\lvert \mathrm{exch}^{-1}(x) \rvert$. Ở đây $\mathrm{exch}^{-1}(x) = \mathrm{exch}(x)$, và phần tử này khác $x$. Nhưng $\lVert \mathbf{2} \rVert$ là một mệnh đề nhờ $\tau_{\mathbf{2}}$, nên $\lvert \mathrm{exch}(x) \rvert = \lvert x \rvert$, và kết quả vận chuyển $\lvert x \rvert$ dọc theo $p^{-1}$ bằng $\lvert x \rvert$. Với đường cuối cùng này, chỉ $\tau_{\mathbf{2}}$ là đủ. Phép tính cho thấy phép vận chuyển làm gì.
5. Đặt $u := \lvert 0_{\mathbf{2}} \rvert$ và $\mathrm{ev}_u(k) := k(u)$. Khi đó $\mathrm{ap}_{\mathrm{ev}_u}(h)$ là một đường
$$ \mathrm{transport}^{X \mapsto X}\bigl(p, f(\mathbf{2})(\mathrm{transport}^{X \mapsto \lVert X \rVert}(p^{-1}, u))\bigr) = f(\mathbf{2})(u). $$
Bước này không cần tính ngoại diên của hàm, vì $\mathrm{ap}$ của một phép lấy giá trị luôn có sẵn. Bước 4 và $\mathrm{ap}$ của $w \mapsto \mathrm{transport}^{X \mapsto X}(p, f(\mathbf{2})(w))$ thay phép vận chuyển bên trong bằng $u$. Với $b := f(\mathbf{2})(u)$, ta được một đường $\mathrm{transport}^{X \mapsto X}(p, b) = b$.
6. Theo phần 1 của @lem:uafe-transport-ua, $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{exch}), b) = \mathrm{exch}(b)$. Vậy có một đường $\mathrm{exch}(b) = b$.
7. Phép đổi chỗ $\mathrm{exch}$ không giữ nguyên phần tử nào của $\mathbf{2}$, theo bước 7 trong chứng minh của @thm:ntyp-no-naive-negation, vốn dùng @prop:mltt-true-false. Áp dụng cho $c := b$ và đường của bước 6, điều đó cho một phần tử của $\mathbf{0}$.
:::

Chứng minh dùng ở đâu việc đích của ánh xạ là $A$ chứ không phải một mệnh đề? Ở bước 7. Nếu $f(A)$ đi vào một mệnh đề, điểm cố định $b$ sẽ không gây mâu thuẫn nào. Chứng minh cũng cho thấy điều gì hỏng với $\neg\neg A \to A$ trong @thm:ntyp-no-naive-negation. Ở đó, bước 5 cần tính ngoại diên của hàm để thấy rằng $\neg\neg\mathbf{2}$ là một mệnh đề. Ở đây, hàm tạo $\tau$ cho sẵn điều này.

## Phép chọn cho các tập hợp, dưới dạng một giả thiết

Tiên đề chọn nói rằng một họ các tập hợp có phần tử theo nghĩa tồn tại thuần túy thì có một hàm chọn, cũng theo nghĩa tồn tại thuần túy. Ta phát biểu nó kèm các cấp vũ trụ. Nhắc lại rằng một tập hợp là một $0$-kiểu.

::: definition def:trnc-ac (Tiên đề chọn cho các tập hợp) {lean="none: Lean's Classical.choice is an axiom on Nonempty, a Prop with a proof irrelevant equality, so the restriction to sets and the truncated conclusion have no content there"}
Với các vũ trụ $\mathcal{U}_i$ và $\mathcal{U}_j$, tiên đề chọn $\mathrm{AC}_{i, j}$ là kiểu của các hàm cho, với mỗi tập hợp $X : \mathcal{U}_i$ và mỗi họ $Y : X \to \mathcal{U}_j$ các tập hợp, một ánh xạ
$$ \Bigl(\prod_{x : X} \lVert Y(x) \rVert\Bigr) \to \Bigl\lVert \prod_{x : X} Y(x) \Bigr\rVert. $$
Nó lượng hóa trên $\mathcal{U}_i$ và trên $X \to \mathcal{U}_j$. Vậy nó là một kiểu của $\mathcal{U}_{\max(i, j) + 1}$.
:::

Kết luận được chặt cụt. Nó đòi hỏi một hàm chọn tồn tại thuần túy, không đòi hỏi một hàm chọn được nêu tên. Cả tập chỉ số $X$ lẫn các thớ $Y(x)$ đều là tập hợp. Cuốn sách năm 2013 chỉ ra rằng tiên đề sai với một kiểu $X$ nào đó không phải là tập hợp, dù các thớ là tập hợp [@hottbook2013, Lemma 3.8.5]. Cuốn sách đó cũng nói rằng có thể giả thiết $\mathrm{AC}$ cho các tập hợp và $\mathrm{LEM}$ của @def:ntyp-lem mà không gây mâu thuẫn [@hottbook2013, Sections 3.4 and 3.8]. Ta không dùng các khẳng định này.

Chương này không giả thiết $\mathrm{AC}_{i, j}$, không giả thiết $\mathrm{LEM}_i$, và cũng không giả thiết $\mathrm{PR}_i$ của @def:ntyp-resizing. Một chứng minh cần đến một trong các tiên đề đó thì nêu tên nó dưới dạng một giả thiết. @exr:trnc-diaconescu chứng minh rằng $\mathrm{AC}_{i, i}$ cho $\mathrm{LEM}_i$, tức là định lý Diaconescu trong một bối cảnh mới. F7 chứng minh [[diaconescu-theorem|định lý Diaconescu]] trong lý thuyết kiểu của Lean (@thm:lkern-diaconescu) [@diaconescu1975].

::: check chk:trnc-propositional

1. Cho $B$ là một kiểu không phải là mệnh đề. Vì sao @cor:trnc-recursion không cho một ánh xạ $\lVert B \rVert \to B$ từ ánh xạ đồng nhất của $B$?
2. Trong bước 4 của chứng minh của @prop:trnc-no-global-choice, phép vận chuyển đưa $\lvert 0_{\mathbf{2}} \rvert$ tới $\lvert 1_{\mathbf{2}} \rvert$. Vì sao phần tử này bằng $\lvert 0_{\mathbf{2}} \rvert$?
3. $\exists_{d : \mathbb{N}} (d \mid 91) \times \neg(d = 1) \times \neg(d = 91)$ có phải là một mệnh đề không? Có một ánh xạ nào từ nó tới $\mathbb{N}$ đưa $\lvert w \rvert$ tới ước $\mathrm{pr}_1(w)$ với mỗi $w : D$ không?
:::
