---
title: "Phép n-chặt cụt"
source: content/F11-homotopy-type-theory/07-truncations-and-images/03-trnc-n.md
source_hash: "049f7c2e"
translator: agent
reviewed_by: ""
---

Phép chặt cụt mệnh đề biến một kiểu thành một mệnh đề. Phép $n$-chặt cụt biến một kiểu thành một $n$-kiểu, và nó giữ lại càng nhiều thông tin của kiểu đó càng tốt, trong mức mà một $n$-kiểu có thể chứa. Mục này phát biểu các quy tắc của phép này, chứng minh tính chất phổ dụng của nó, và tính phép chặt cụt của các ánh xạ, của các kiểu $\Sigma$ và của các tổng.

## Các quy tắc

::: definition def:trnc-n (Phép n-chặt cụt) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at a level above 0 and the induction into families of n-types have no counterpart there"}
Cho $A : \mathcal{U}_i$ và cho $n \ge -1$ là một bậc. **Phép n-chặt cụt** (n-truncation) của $A$ là một kiểu $\lVert A \rVert_n$ với các quy tắc sau.

1. Tạo kiểu: $\lVert A \rVert_n$ là một kiểu của $\mathcal{U}_i$.
2. Hàm tạo: một điểm $\lvert a \rvert_n : \lVert A \rVert_n$ với mỗi $a : A$, và một phần tử $\tau^n_A : \mathrm{isTrunc}_n(\lVert A \rVert_n)$.
3. Quy nạp: cho $P : \lVert A \rVert_n \to \mathcal{U}_j$, với vũ trụ $\mathcal{U}_j$ bất kỳ, kèm $\sigma : \prod_{z : \lVert A \rVert_n} \mathrm{isTrunc}_n(P(z))$, và cho $d : \prod_{a : A} P(\lvert a \rvert_n)$. Khi đó có một hàm $\mathrm{ind}_n(P, \sigma, d) : \prod_{z : \lVert A \rVert_n} P(z)$.
4. Tính: $\mathrm{ind}_n(P, \sigma, d)(\lvert a \rvert_n) \equiv d(a)$ với mỗi $a : A$, theo phán đoán.

Với $n = -2$, ta định nghĩa $\lVert A \rVert_{-2} := \mathbf{1}$ và $\lvert a \rvert_{-2} := \star$.
:::

Tại $n = -1$, các quy tắc này cho các quy tắc của @def:trnc-propositional, với $\lVert A \rVert := \lVert A \rVert_{-1}$ và $\tau_A(u, v) := \mathrm{pr}_1(\tau^{-1}_A(u, v))$. Bậc $n$ là một số hạng số cố định trong các quy tắc. Vậy các quy tắc tạo thành một lược đồ: một bản sao cho mỗi bậc $n \ge -1$ và mỗi vũ trụ $\mathcal{U}_i$. Một kết quả “với mọi $n \ge -2$” về $\lVert A \rVert_n$ cũng là một lược đồ theo cách đó, mỗi $n$ một kết quả. Mỗi chứng minh dưới đây nói rõ nó bắt đầu từ $n = -2$ hay từ $n = -1$.

Trường hợp $n = -2$ là một định nghĩa, không phải một quy tắc. Nó khớp với khuôn mẫu chung: $\mathbf{1}$ là một $(-2)$-kiểu, và một họ các $(-2)$-kiểu trên $\mathbf{1}$ có đúng một lát cắt, sai khác một đường. Như với $n = -1$, ta dẫn các phép dựng $\lVert A \rVert_n$ từ các quy tắc khác mà không chứng minh [@hottbook2013, Section 7.3], [@rijke2017].

Phần lớn các chứng minh dưới đây dùng quy tắc quy nạp cho một họ các kiểu đường. Ta ghi lại lý do một lần. Cho $n \ge -1$ và cho $X$ là một $n$-kiểu. Với $x, y : X$, kiểu $x = y$ là một $(n-1)$-kiểu theo @def:ntyp-n-type, và do đó là một $n$-kiểu theo @prop:ntyp-cumulative. Vậy nếu $s, t : \prod_{z : \lVert A \rVert_n} P(z)$ với một họ $P$ các $n$-kiểu, thì họ $z \mapsto (s(z) = t(z))$ cũng là một họ các $n$-kiểu. Để dựng một đồng luân $s \sim t$, chỉ cần đưa ra một đường $s(\lvert a \rvert_n) = t(\lvert a \rvert_n)$ với mỗi $a : A$. Ta gọi cách làm này là quy nạp vào các đường.

## Tính chất phổ dụng

::: proposition prop:trnc-universal (Các ánh xạ đi ra từ một phép chặt cụt) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the universal property at levels above 0 has no counterpart there"}
Cho $n \ge -2$ và $A : \mathcal{U}_i$.

1. Cho $P : \lVert A \rVert_n \to \mathcal{U}_j$ là một họ các $n$-kiểu. Khi đó ánh xạ
$$ \Bigl(\prod_{z : \lVert A \rVert_n} P(z)\Bigr) \to \prod_{a : A} P(\lvert a \rvert_n), \qquad s \mapsto s \circ \lvert \cdot \rvert_n, $$
là một tương đương.
2. Cho $B : \mathcal{U}_j$ là một $n$-kiểu. Khi đó $s \mapsto s \circ \lvert \cdot \rvert_n$ là một tương đương $(\lVert A \rVert_n \to B) \simeq (A \to B)$.

Chứng minh dùng tính ngoại diên của hàm cho $\mathcal{U}_{\max(i, j)}$ (@thm:uafe-funext).
:::

::: proof
Phần 2 là phần 1 với họ hằng $P(z) := B$. Ta chứng minh phần 1, bắt đầu từ $n = -2$.

Trường hợp $n = -2$. Khi đó $\lVert A \rVert_{-2} \equiv \mathbf{1}$, và $P(\star)$ co rút được. Cả $\prod_{z : \mathbf{1}} P(z)$ và $\prod_{a : A} P(\star)$ đều co rút được, theo phần 4 của @thm:ntyp-closure ở bậc $-2$, vốn dùng tính ngoại diên của hàm. Một ánh xạ $g$ giữa hai kiểu co rút được $X$ và $Y$ là một tương đương. Cho $c$ là tâm của $X$. Ánh xạ hằng tại $c$ là một nghịch đảo, và có hai đồng luân cần thiết vì hai điểm bất kỳ của một kiểu co rút được đều bằng nhau. Phần 2 của @lem:eqvt-biinv-inverse cho tương đương cần có.

Trường hợp $n \ge -1$. Cho $\sigma$ là chứng minh đã cho rằng mỗi $P(z)$ là một $n$-kiểu, và đặt $E(d) := \mathrm{ind}_n(P, \sigma, d)$. Ta đưa ra hai đồng luân.

1. Với $d : \prod_{a : A} P(\lvert a \rvert_n)$, quy tắc tính cho $E(d)(\lvert a \rvert_n) \equiv d(a)$ với mỗi $a$. Vậy $E(d) \circ \lvert \cdot \rvert_n \equiv d$, và $\mathrm{refl}_d$ là một đường giữa chúng.
2. Cho $s : \prod_{z} P(z)$. Khi đó $E(s \circ \lvert \cdot \rvert_n)$ và $s$ là hai lát cắt của $P$. Nhờ quy nạp vào các đường, một đồng luân giữa chúng chỉ cần một đường tại mỗi $\lvert a \rvert_n$. Cả hai vế đều là $s(\lvert a \rvert_n)$ theo quy tắc tính, và ta lấy $\mathrm{refl}$. Tính ngoại diên của hàm biến đồng luân này thành một đường $E(s \circ \lvert \cdot \rvert_n) = s$.

Vậy $E$ là một nghịch đảo kèm hai đồng luân của ánh xạ $s \mapsto s \circ \lvert \cdot \rvert_n$, và phần 2 của @lem:eqvt-biinv-inverse cho tương đương cần có.
:::

Phần 2 nói rằng $\lVert A \rVert_n$ là xấp xỉ tốt nhất của $A$ bằng một $n$-kiểu. Mỗi ánh xạ từ $A$ tới một $n$-kiểu đi qua $\lvert \cdot \rvert_n$ theo đúng một cách, sai khác một đường. Tính ngoại diên của hàm chỉ được dùng để biến đồng luân của bước 2 thành một đường. Hai ánh xạ của phần 2 đã có sẵn mà không cần nó.

## Các ánh xạ, các n-kiểu, các kiểu Σ và các tổng

Một ánh xạ $f : A \to B$ cho một ánh xạ giữa các phép chặt cụt.

::: lemma lem:trnc-functor (Phép chặt cụt của các ánh xạ) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Cho $n \ge -2$, $A : \mathcal{U}_i$, $B : \mathcal{U}_j$ và $f : A \to B$. Có một ánh xạ $\lVert f \rVert_n : \lVert A \rVert_n \to \lVert B \rVert_n$ với $\lVert f \rVert_n(\lvert a \rvert_n) \equiv \lvert f(a) \rvert_n$, và các điều sau đúng.

1. $\lVert \mathrm{id}_A \rVert_n \sim \mathrm{id}$, và $\lVert g \circ f \rVert_n \sim \lVert g \rVert_n \circ \lVert f \rVert_n$ với $g : B \to C$.
2. Một đồng luân $f \sim f'$ cho một đồng luân $\lVert f \rVert_n \sim \lVert f' \rVert_n$.
3. Nếu $f$ là một tương đương thì $\lVert f \rVert_n$ là một tương đương.

Chứng minh không dùng tiên đề nào.
:::

::: proof
Trường hợp $n = -2$. Đặt $\lVert f \rVert_{-2} := \mathrm{id}_{\mathbf{1}}$. Khi đó $\lVert f \rVert_{-2}(\star) \equiv \star$. Hai ánh xạ bất kỳ $\mathbf{1} \to \mathbf{1}$ đồng luân với nhau nhờ quy nạp trên $\mathbf{1}$, điều này cho phần 1 và phần 2, và $\mathrm{id}_{\mathbf{1}}$ là một tương đương.

Trường hợp $n \ge -1$. Kiểu $\lVert B \rVert_n$ là một $n$-kiểu nhờ $\tau^n_B$. Định nghĩa $\lVert f \rVert_n$ bằng quy nạp cho họ hằng $\lVert B \rVert_n$ với $d(a) := \lvert f(a) \rvert_n$. Quy tắc tính cho phán đoán cần có. Với phần 1, dùng quy nạp vào các đường. Tại $\lvert a \rvert_n$, cả hai vế đều tính ra $\lvert a \rvert_n$, hoặc đều tính ra $\lvert g(f(a)) \rvert_n$, và ta lấy $\mathrm{refl}$. Với phần 2, cho $H : f \sim f'$. Tại $\lvert a \rvert_n$, ta cần một đường $\lvert f(a) \rvert_n = \lvert f'(a) \rvert_n$, và $\mathrm{ap}_{\lvert \cdot \rvert_n}(H(a))$ là một đường như thế. Với phần 3, phần 1 của @lem:eqvt-biinv-inverse cho một nghịch đảo $g$ kèm hai đồng luân. Các phần 1 và 2 cho $\lVert g \rVert_n \circ \lVert f \rVert_n \sim \lVert g \circ f \rVert_n \sim \lVert \mathrm{id}_A \rVert_n \sim \mathrm{id}$, và tương tự theo thứ tự ngược lại. Phần 2 của @lem:eqvt-biinv-inverse cho khẳng định.
:::

Nếu $A$ đã là một $n$-kiểu, phép chặt cụt không thay đổi gì.

::: corollary cor:trnc-of-ntype (Phép chặt cụt của một n-kiểu) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Cho $n \ge -2$ và cho $A : \mathcal{U}_i$ là một $n$-kiểu. Khi đó $\lvert \cdot \rvert_n : A \to \lVert A \rVert_n$ là một tương đương. Chứng minh không dùng tiên đề nào.
:::

::: proof
Với $n = -2$, cả $A$ và $\mathbf{1}$ đều co rút được, và một ánh xạ giữa hai kiểu co rút được là một tương đương, như trong chứng minh của @prop:trnc-universal. Cho $n \ge -1$. Quy nạp cho họ hằng $A$ với $d := \mathrm{id}_A$ cho $r : \lVert A \rVert_n \to A$ với $r(\lvert a \rvert_n) \equiv a$. Vậy $r \circ \lvert \cdot \rvert_n \equiv \mathrm{id}_A$. Để có $\lvert r(z) \rvert_n = z$, dùng quy nạp vào các đường: tại $z \equiv \lvert a \rvert_n$, cả hai vế đều là $\lvert a \rvert_n$. Phần 2 của @lem:eqvt-biinv-inverse cho khẳng định.
:::

Chẳng hạn, $\mathbf{2}$ có đẳng thức quyết định được, nên nó là một tập hợp theo @thm:ntyp-hedberg, và là một $n$-kiểu với mỗi $n \ge 0$ theo @prop:ntyp-cumulative. Vậy $\lVert \mathbf{2} \rVert_n \simeq \mathbf{2}$ với $n \ge 0$. Nhưng $\lVert \mathbf{2} \rVert_{-1}$ là một mệnh đề có phần tử $\lvert 0_{\mathbf{2}} \rvert$, nên nó co rút được theo @prop:ntyp-prop-characterization. Phép chặt cụt tại $-1$ quên sự khác nhau giữa hai điểm.

Khi chặt cụt một kiểu $\Sigma$, ta có thể chặt cụt các thớ trước.

::: proposition prop:trnc-sigma (Phép chặt cụt của một kiểu Σ) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Cho $n \ge -2$, $A : \mathcal{U}_i$ và $P : A \to \mathcal{U}_j$. Có một tương đương
$$ \varphi : \Bigl\lVert \sum_{x : A} P(x) \Bigr\rVert_n \simeq \Bigl\lVert \sum_{x : A} \lVert P(x) \rVert_n \Bigr\rVert_n $$
với $\varphi(\lvert (x, u) \rvert_n) \equiv \lvert (x, \lvert u \rvert_n) \rvert_n$. Chứng minh không dùng tiên đề nào.
:::

::: proof
Với $n = -2$, cả hai vế đều là $\mathbf{1}$, và $\varphi := \mathrm{id}_{\mathbf{1}}$. Cho $n \ge -1$, và viết $S := \lVert \sum_{x} P(x) \rVert_n$ và $T := \lVert \sum_{x} \lVert P(x) \rVert_n \rVert_n$. Cả hai đều là $n$-kiểu nhờ $\tau^n$.

1. Ánh xạ $\varphi : S \to T$ có được từ quy nạp cho họ hằng $T$, với $d(x, u) := \lvert (x, \lvert u \rvert_n) \rvert_n$.
2. Ánh xạ $\psi : T \to S$. Trước hết, định nghĩa $\psi_0 : \sum_{x} \lVert P(x) \rVert_n \to S$ bằng quy nạp theo cặp. Với $x : A$, ánh xạ $\psi_0(x, -) : \lVert P(x) \rVert_n \to S$ có được từ quy nạp cho họ hằng $S$, với $u \mapsto \lvert (x, u) \rvert_n$. Khi đó $\psi$ có được từ quy nạp cho họ hằng $S$ với $d := \psi_0$. Các quy tắc tính cho $\psi(\lvert (x, \lvert u \rvert_n) \rvert_n) \equiv \lvert (x, u) \rvert_n$.
3. $\psi \circ \varphi \sim \mathrm{id}_S$ nhờ quy nạp vào các đường: tại $\lvert (x, u) \rvert_n$, cả hai vế đều là $\lvert (x, u) \rvert_n$.
4. $\varphi \circ \psi \sim \mathrm{id}_T$ nhờ quy nạp vào các đường trong ba bước. Quy nạp trên $T$ đưa khẳng định về các điểm $\lvert w \rvert_n$. Quy nạp theo cặp cho $w \equiv (x, v)$. Khi đó quy nạp theo $v : \lVert P(x) \rVert_n$, vào các đường của $n$-kiểu $T$, cho $v \equiv \lvert u \rvert_n$. Tại điểm này, cả hai vế đều là $\lvert (x, \lvert u \rvert_n) \rvert_n$.

Phần 2 của @lem:eqvt-biinv-inverse cho tương đương cần có.
:::

Cũng chứng minh đó, với quy nạp trên một tổng thay cho quy nạp theo cặp, cho kết quả với các tổng.

::: corollary cor:trnc-sum (Phép chặt cụt của một tổng) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Cho $n \ge -2$, $A : \mathcal{U}_i$ và $B : \mathcal{U}_j$. Khi đó $\lVert A + B \rVert_n \simeq \lVert \lVert A \rVert_n + \lVert B \rVert_n \rVert_n$, qua một ánh xạ đưa $\lvert \mathrm{inl}(a) \rvert_n$ tới $\lvert \mathrm{inl}(\lvert a \rvert_n) \rvert_n$ và $\lvert \mathrm{inr}(b) \rvert_n$ tới $\lvert \mathrm{inr}(\lvert b \rvert_n) \rvert_n$. Chứng minh không dùng tiên đề nào.
:::

Phép chặt cụt ngoài cùng ở vế phải là cần thiết tại $n = -1$. Lấy $A := B := \mathbf{1}$. Khi đó $\lVert \mathbf{1} \rVert + \lVert \mathbf{1} \rVert \simeq \mathbf{2}$ theo @cor:trnc-of-ntype, và $\mathbf{2}$ không phải là một mệnh đề. Với phép chặt cụt ngoài cùng, cả hai vế đều tương đương với $\mathbf{1} \lor \mathbf{1}$, một kiểu co rút được. @exr:trnc-product xét các tích, nơi không cần phép chặt cụt ngoài cùng nào.

@fig:trnc-levels, ở đầu chương, vẽ các phép chặt cụt của một kiểu ở ba bậc. Kiểu đó là tổng $X := S^1 + S^2$ của đường tròn và mặt cầu ở Chương 6. Ở bậc $-1$ còn lại một điểm, vì $\lVert X \rVert_{-1}$ là một mệnh đề có một phần tử. Ở bậc $0$, mỗi phần còn lại một điểm. Thật vậy, $\lVert S^1 \rVert_0$ và $\lVert S^2 \rVert_0$ co rút được (@ex:trnc-circle-truncations và @cor:trnc-spheres). Vậy @cor:trnc-sum, phần 2 của @prop:eqvt-type-formers và @lem:trnc-functor cho $\lVert X \rVert_0 \simeq \lVert \mathbf{1} + \mathbf{1} \rVert_0$. Kiểu $\mathbf{1} + \mathbf{1}$ có đẳng thức quyết định được, nên nó là một tập hợp, và @cor:trnc-of-ntype cho $\lVert X \rVert_0 \simeq \mathbf{1} + \mathbf{1}$. Ở bậc $1$, hình vẽ cho thấy điều mà tôpô dự đoán: cái lỗ của đường tròn vẫn còn, và quả bóng rỗng được lấp đầy. Chương này chứng minh rằng $\lVert S^2 \rVert_1$ co rút được. Nó không chứng minh rằng $S^1$ là một $1$-kiểu, vì đó là một kết quả của Chương 8.

::: check chk:trnc-n

1. Vì sao chứng minh của @prop:trnc-universal cần tính ngoại diên của hàm cho bước 2 mà không cần cho bước 1?
2. $\lVert A \rVert_{-2}$ là gì với $A := \mathbf{0}$? $\lvert \cdot \rvert_{-2} : \mathbf{0} \to \lVert \mathbf{0} \rVert_{-2}$ có phải là một tương đương không?
3. Theo @cor:trnc-sum, $\lVert \mathbf{1} + \mathbf{1} \rVert_{-1} \simeq \lVert \lVert \mathbf{1} \rVert_{-1} + \lVert \mathbf{1} \rVert_{-1} \rVert_{-1}$. Nếu bỏ phép chặt cụt ngoài cùng, $\lVert \mathbf{1} \rVert_{-1} + \lVert \mathbf{1} \rVert_{-1}$ có phải là một mệnh đề không?
:::
