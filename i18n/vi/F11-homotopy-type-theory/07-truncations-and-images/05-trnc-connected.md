---
title: "Các kiểu và các ánh xạ liên thông"
source: content/F11-homotopy-type-theory/07-truncations-and-images/05-trnc-connected.md
source_hash: "ff7aecf6"
translator: agent
reviewed_by: ""
---

Một kiểu là một $n$-kiểu khi nó không có thông tin nào ở trên bậc $n$. Một kiểu liên thông thì ngược lại: nó không có thông tin nào ở bậc $n$ và các bậc thấp hơn. Mục này định nghĩa các kiểu và các ánh xạ liên thông, chứng minh nguyên lý quy nạp của chúng, và tính các ví dụ đầu tiên.

## Định nghĩa và quy ước

::: definition def:trnc-connected (Các kiểu và các ánh xạ liên thông) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so connectedness at levels above -1 has no counterpart there"}
Cho $n \ge -2$.

1. Một kiểu $A$ là một **kiểu n-liên thông** (n-connected type) nếu $\lVert A \rVert_n$ co rút được. Ta viết $\mathrm{isConn}_n(A) := \mathrm{isContr}(\lVert A \rVert_n)$.
2. Một ánh xạ $f : A \to B$ là một **ánh xạ n-liên thông** (n-connected map) nếu $\mathrm{fib}_f(b)$ là một kiểu $n$-liên thông với mỗi $b : B$.

Ta cũng nói rằng $A$ là $n$-liên thông và $f$ là $n$-liên thông.
:::

Kiểu $\mathrm{isConn}_n(A)$ là một mệnh đề theo phần 5 của @thm:ntyp-closure, và kiểu $\prod_{b : B} \mathrm{isConn}_n(\mathrm{fib}_f(b))$ cũng vậy theo phần 4. Cả hai đều dùng tính ngoại diên của hàm. Sau đây là các trường hợp thấp.

1. Mỗi kiểu và mỗi ánh xạ đều là $(-2)$-liên thông, vì $\lVert A \rVert_{-2} \equiv \mathbf{1}$ co rút được.
2. Một kiểu $A$ là $(-1)$-liên thông khi và chỉ khi $\lVert A \rVert$ có một phần tử. Thật vậy, một mệnh đề có một phần tử thì co rút được, theo @prop:ntyp-prop-characterization. Vậy các kiểu $(-1)$-liên thông là các kiểu có phần tử theo nghĩa tồn tại thuần túy.
3. Một kiểu $A$ là $n$-liên thông khi và chỉ khi ánh xạ $A \to \mathbf{1}$ là $n$-liên thông. Thớ trên $\star$ là $\sum_{a : A} (\star = \star)$, và nó tương đương với $A$ vì $\star = \star$ co rút được. Phần 3 của @lem:trnc-functor chuyển tương đương này sang các phép chặt cụt.

Cách đánh số các ánh xạ liên thông của ta lệch một đơn vị so với một cách đánh số phổ biến trong lý thuyết đồng luân cổ điển [@hottbook2013, Section 7.5]. Với các kiểu, hai cách trùng nhau. Bảng sau so sánh chúng. Hàng cuối là định lý Freudenthal [@hottbook2013, Section 8.6], mà Chương 10 chứng minh và so sánh với dạng cổ điển của nó.

| Đối tượng | Cuốn sách này | Cách đánh số cổ điển |
| --- | --- | --- |
| một kiểu với $\lVert A \rVert_n$ co rút được | $n$-liên thông | $n$-liên thông |
| một ánh xạ có các thớ là $n$-liên thông | $n$-liên thông | $(n+1)$-liên thông |
| một toàn ánh | $(-1)$-liên thông | $0$-liên thông |
| ánh xạ $\mathbf{1} \to A$ tại một điểm, với $A$ là $n$-liên thông | $(n-1)$-liên thông | $n$-liên thông |
| ánh xạ $X \to \Omega \Sigma X$, với $X$ là $n$-liên thông và $n \ge 0$ | $2n$-liên thông | $(2n+1)$-liên thông |

## Nguyên lý quy nạp

Dọc theo một ánh xạ $n$-liên thông, một họ các $n$-kiểu trên $B$ không thể thấy sự khác nhau giữa $B$ và $A$. @fig:trnc-connected minh họa ý tưởng: mỗi thớ là liên thông, nên một lát cắt trên $A$ có một giá trị trên mỗi thớ.

::: figure fig:trnc-connected {fig=f11-trnc-connected width=0.85}
Ở bên trái là một ánh xạ $0$-liên thông $f : A \to B$. Mỗi thớ $\mathrm{fib}_f(b)$ là một mảnh liên thông, nên một họ các tập hợp trên $B$ có cùng các lát cắt trên $A$ và trên $B$. Ở bên phải là một ánh xạ mà thớ trên $b'$ có hai mảnh. Nó không phải là $0$-liên thông, và một lát cắt trên $A$ có thể nhận hai giá trị trên thớ đó.
:::

::: theorem thm:trnc-connected-induction (Quy nạp dọc theo một ánh xạ liên thông) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the families of n-types for n above 0 have no counterpart there"}
Cho $n \ge -2$, $A, B : \mathcal{U}_i$ và $f : A \to B$. Với một họ $P$ trên $B$, viết $\mathrm{pre}_f(s) := s \circ f$, một ánh xạ $\prod_{b : B} P(b) \to \prod_{a : A} P(f(a))$.

1. Nếu $f$ là $n$-liên thông thì với mỗi vũ trụ $\mathcal{U}_j$ và mỗi họ $P : B \to \mathcal{U}_j$ các $n$-kiểu, ánh xạ $\mathrm{pre}_f$ là một tương đương. Chiều này dùng tính ngoại diên của hàm cho $\mathcal{U}_{\max(i, j)}$.
2. Giả sử với mỗi họ $P : B \to \mathcal{U}_i$ các $n$-kiểu và mỗi $d : \prod_{a : A} P(f(a))$, có $s : \prod_{b : B} P(b)$ và một đồng luân $s \circ f \sim d$. Khi đó $f$ là $n$-liên thông. Chiều này không dùng tiên đề nào.
:::

::: proof
Ta dùng hai sự kiện cần đến tính ngoại diên của hàm. Thứ nhất, một họ các tương đương $e_b : X(b) \simeq Y(b)$ cho một tương đương $\prod_b X(b) \simeq \prod_b Y(b)$, theo @cor:uafe-pi-fibrewise. Thứ hai, cho $C$ là một kiểu co rút được với tâm $c$. Khi đó $x \mapsto \lambda w.\, x$ là một tương đương $X \simeq (C \to X)$ có nghịch đảo là $g \mapsto g(c)$. Một hợp thành là $\mathrm{id}_X$ theo phán đoán. Với hợp thành kia, $g(c) = g(w)$ nhờ $\mathrm{ap}_g$ của một đường $c = w$, và tính ngoại diên của hàm cho $\lambda w.\, g(c) = g$.

Phần 1. Cho $P$ là một họ các $n$-kiểu. Ta đưa ra một dãy các tương đương, từ trái sang phải:
$$ \begin{aligned} \prod_{b : B} P(b) &\simeq \prod_{b : B} \bigl(\lVert \mathrm{fib}_f(b) \rVert_n \to P(b)\bigr) \simeq \prod_{b : B} \bigl(\mathrm{fib}_f(b) \to P(b)\bigr) \\ &\simeq \prod_{b : B} \prod_{a : A} \prod_{p : f(a) = b} P(b) \simeq \prod_{a : A} \prod_{b : B} \prod_{p : f(a) = b} P(b) \simeq \prod_{a : A} P(f(a)). \end{aligned} $$

1. Ánh xạ thứ nhất là $s \mapsto \lambda b.\, \lambda w.\, s(b)$. Nó là một tương đương theo sự kiện thứ hai tại mỗi $b$ và sự kiện thứ nhất, vì mỗi $\lVert \mathrm{fib}_f(b) \rVert_n$ co rút được.
2. Ánh xạ thứ hai là phép hợp thành với $\lvert \cdot \rvert_n$ áp dụng trước, tại mỗi $b$. Nó là một tương đương theo phần 2 của @prop:trnc-universal, vì $P(b)$ là một $n$-kiểu, và theo sự kiện thứ nhất.
3. Ánh xạ thứ ba là phép curry hóa tại mỗi $b$, theo phần 4 của @cor:uafe-universal-dependent và sự kiện thứ nhất.
4. Ánh xạ thứ tư đổi chỗ hai đối số. Nó là nghịch đảo của chính nó, theo phán đoán.
5. Ánh xạ thứ năm đưa $t$ tới $\lambda a.\, t(a, f(a), \mathrm{refl}_{f(a)})$. Nghịch đảo của nó đưa $u$ tới hàm được định nghĩa bằng quy nạp đường có gốc theo $p$, với giá trị $u(a)$ tại $p \equiv \mathrm{refl}_{f(a)}$. Một hợp thành là $\mathrm{id}$ theo quy tắc tính. Với hợp thành kia, hai hàm trùng nhau tại $(b, p) \equiv (f(a), \mathrm{refl})$, nên quy nạp đường có gốc cho một đồng luân, và tính ngoại diên của hàm cho một đường.

Theo dõi $s$ qua dãy này. Nó đi tới $\lambda b.\, \lambda w.\, s(b)$, rồi tới $\lambda b.\, \lambda (a, p).\, s(b)$, rồi tới $\lambda a.\, \lambda b.\, \lambda p.\, s(b)$, và rồi tới $\lambda a.\, s(f(a))$. Vậy hợp thành của cả dãy là $\mathrm{pre}_f$ theo phán đoán, và $\mathrm{pre}_f$ là một tương đương theo @prop:eqvt-two-of-three.

Phần 2. Nếu $n = -2$, mỗi ánh xạ đều là $(-2)$-liên thông. Cho $n \ge -1$. Đặt $P(b) := \lVert \mathrm{fib}_f(b) \rVert_n$, một họ các $n$-kiểu trong $\mathcal{U}_i$, và $d(a) := \lvert (a, \mathrm{refl}_{f(a)}) \rvert_n$. Giả thiết cho $s$ và $H : s \circ f \sim d$. Ta chỉ ra rằng $s(b)$ là một tâm của $P(b)$, nghĩa là
$$ \prod_{b : B} \prod_{w : \lVert \mathrm{fib}_f(b) \rVert_n} s(b) = w. $$
Kiểu $s(b) = w$ là một kiểu đường trong một $n$-kiểu, nên nó là một $n$-kiểu. Quy nạp theo $w$ đưa khẳng định về $w \equiv \lvert (a, p) \rvert_n$ với $a : A$ và $p : f(a) = b$. Bây giờ cố định $a$ và dùng quy nạp đường có gốc theo $p$, với $b$ tự do. Phép quy nạp này đưa khẳng định về $b \equiv f(a)$ và $p \equiv \mathrm{refl}$. Ở đó ta cần $s(f(a)) = \lvert (a, \mathrm{refl}) \rvert_n$, và $H(a)$ là đường này.
:::

Giả thiết của phần 2 đòi hỏi ít hơn kết luận của phần 1. Nó chỉ xét các họ trong $\mathcal{U}_i$, và chỉ đòi hỏi một lát cắt kèm một đồng luân. Vậy ba điều kiện sau tương đương về mặt logic: $f$ là $n$-liên thông; $\mathrm{pre}_f$ là một tương đương với mọi họ các $n$-kiểu; $\mathrm{pre}_f$ có một lát cắt kèm một đồng luân với mọi họ các $n$-kiểu trong $\mathcal{U}_i$. Trong phần 2, biến $b$ phải được giữ tự do trong phép quy nạp đường, như trong chứng minh của @thm:trnc-paths.

Trường hợp $B := \mathbf{1}$ cho một cách kiểm tra các kiểu liên thông.

::: corollary cor:trnc-connected-constant (Các kiểu liên thông qua các ánh xạ hằng) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so n-types for n above 0 have no counterpart there"}
Cho $n \ge -2$ và $A : \mathcal{U}_i$. Nếu $A$ là $n$-liên thông thì với mỗi $n$-kiểu $Y : \mathcal{U}_j$, ánh xạ $\mathrm{const} : Y \to (A \to Y)$, $y \mapsto \lambda a.\, y$, là một tương đương. Ngược lại, nếu $\mathrm{const}$ là một tương đương với mỗi $n$-kiểu $Y : \mathcal{U}_i$ thì $A$ là $n$-liên thông. Phần thứ nhất dùng tính ngoại diên của hàm cho $\mathcal{U}_{\max(i, j)}$.
:::

::: proof
Theo trường hợp thấp số 3 ở trên, $A$ là $n$-liên thông khi và chỉ khi $t : A \to \mathbf{1}$ là như thế. Áp dụng phần 1 của @thm:trnc-connected-induction cho $t$ và họ hằng $Y$ trên $\mathbf{1}$. Ánh xạ $\mathrm{pre}_t : (\mathbf{1} \to Y) \to (A \to Y)$ là một tương đương. Hợp thành của nó với tương đương $y \mapsto \lambda w.\, y$ từ $Y$ tới $\mathbf{1} \to Y$, tức là sự kiện thứ hai trong chứng minh của @thm:trnc-connected-induction với $C := \mathbf{1}$, là $\mathrm{const}$. Ngược lại, cho $P$ là một họ các $n$-kiểu trên $\mathbf{1}$ trong $\mathcal{U}_i$ và $d : A \to P(\star)$. Đặt $y := \mathrm{const}^{-1}(d)$. Có một đường $\mathrm{const}(y) = d$, và $\mathrm{happly}$ của nó cho $y = d(a)$ với mỗi $a$. Định nghĩa $s : \prod_{t : \mathbf{1}} P(t)$ bằng quy nạp trên $\mathbf{1}$ với $s(\star) := y$. Phần 2 của @thm:trnc-connected-induction cho khẳng định.
:::

Chẳng hạn, một kiểu $0$-liên thông $A$ và một tập hợp $Y$ cho $(A \to Y) \simeq Y$. Mỗi ánh xạ từ $A$ vào một tập hợp là ánh xạ hằng, và @exr:trnc-constant-maps chứng minh điều này mà không dùng định lý.

Nguyên lý quy nạp cũng cho biết một ánh xạ liên thông làm gì với các phép chặt cụt.

::: corollary cor:trnc-connected-truncation (Một ánh xạ liên thông trên các phép chặt cụt) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Cho $n \ge -2$, $A, B : \mathcal{U}_i$, và cho $f : A \to B$ là $n$-liên thông. Khi đó $\lVert f \rVert_n : \lVert A \rVert_n \to \lVert B \rVert_n$ là một tương đương. Chứng minh dùng tính ngoại diên của hàm cho $\mathcal{U}_i$.
:::

::: proof
Với $n = -2$, ánh xạ đi từ $\mathbf{1}$ tới $\mathbf{1}$, nên nó là một tương đương. Cho $n \ge -1$. Phần 1 của @thm:trnc-connected-induction, với họ hằng $\lVert A \rVert_n$ trên $B$, cho $s : B \to \lVert A \rVert_n$ kèm $K : \prod_{a : A} s(f(a)) = \lvert a \rvert_n$. Quy nạp cho $r : \lVert B \rVert_n \to \lVert A \rVert_n$ với $r(\lvert b \rvert_n) \equiv s(b)$.

Để có $r(\lVert f \rVert_n(z)) = z$, dùng quy nạp vào các đường. Tại $z \equiv \lvert a \rvert_n$, vế trái là $s(f(a))$ theo phán đoán, và $K(a)$ là đường cần tìm.

Với $\lVert f \rVert_n(r(z)) = z$, quy nạp vào các đường đưa khẳng định về $C(b) := (\lVert f \rVert_n(s(b)) = \lvert b \rvert_n)$ với $b : B$. Mỗi $C(b)$ là một kiểu đường của một $n$-kiểu, nên là một $n$-kiểu. Theo phần 1 của @thm:trnc-connected-induction, chỉ cần đưa ra một phần tử của $C(f(a))$ với mỗi $a : A$. Đường $\mathrm{ap}_{\lVert f \rVert_n}(K(a))$ đi từ $\lVert f \rVert_n(s(f(a)))$ tới $\lVert f \rVert_n(\lvert a \rvert_n) \equiv \lvert f(a) \rvert_n$, nên nó là một phần tử như thế. Phần 2 của @lem:eqvt-biinv-inverse cho khẳng định.
:::

Điều ngược lại sai: @exr:trnc-base-point có một ánh xạ là tương đương trên $\lVert \cdot \rVert_0$ nhưng không phải là $0$-liên thông.

## Ba sự kiện về các ánh xạ liên thông

::: lemma lem:trnc-unit-connected (Ánh xạ đơn vị là liên thông) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Cho $n \ge -2$ và $A : \mathcal{U}_i$. Ánh xạ $\lvert \cdot \rvert_n : A \to \lVert A \rVert_n$ là $n$-liên thông. Chứng minh không dùng tiên đề nào.
:::

::: proof
Với $n = -2$, mỗi ánh xạ đều là $(-2)$-liên thông. Cho $n \ge -1$. Ta kiểm tra giả thiết của phần 2 của @thm:trnc-connected-induction. Cho $P$ là một họ các $n$-kiểu trên $\lVert A \rVert_n$ và $d : \prod_{a} P(\lvert a \rvert_n)$. Khi đó $s := \mathrm{ind}_n(P, \sigma, d)$ có $s(\lvert a \rvert_n) \equiv d(a)$, và $a \mapsto \mathrm{refl}$ là đồng luân cần có.
:::

::: lemma lem:trnc-connected-lower (Tính liên thông ở bậc thấp hơn) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the truncation at levels above 0 has no counterpart there"}
Cho $-2 \le m \le n$. Mỗi kiểu $n$-liên thông là $m$-liên thông, và mỗi ánh xạ $n$-liên thông là $m$-liên thông. Chứng minh không dùng tiên đề nào.
:::

::: proof
Cho $A$ là $n$-liên thông, nên $\lVert A \rVert_n \simeq \mathbf{1}$. Khi đó
$$ \lVert A \rVert_m \simeq \bigl\lVert \lVert A \rVert_n \bigr\rVert_m \simeq \lVert \mathbf{1} \rVert_m \simeq \mathbf{1}, $$
theo @lem:trnc-twice, phần 3 của @lem:trnc-functor, và @cor:trnc-of-ntype, vì $\mathbf{1}$ co rút được nên là một $m$-kiểu. Một kiểu tương đương với $\mathbf{1}$ thì co rút được, theo phần 2 của @thm:ntyp-closure. Với các ánh xạ, áp dụng điều này cho mỗi thớ.
:::

::: proposition prop:trnc-point-connected (Tính liên thông nhìn từ một điểm) {lean="none: univalence is false in Lean, and the proof needs thm:trnc-paths"}
Cho $n \ge -1$, $A : \mathcal{U}_i$ và $a : A$, và cho $\hat a : \mathbf{1} \to A$ là ánh xạ có giá trị $a$. Khi đó $A$ là $n$-liên thông khi và chỉ khi $\hat a$ là $(n-1)$-liên thông. Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$.
:::

::: proof
Với $x : A$, thớ $\mathrm{fib}_{\hat a}(x) \equiv \sum_{t : \mathbf{1}} (a = x)$ tương đương với $a = x$, qua $(\star, p) \mapsto p$ và quy nạp trên $\mathbf{1}$. Theo phần 3 của @lem:trnc-functor, $\hat a$ là $(n-1)$-liên thông khi và chỉ khi $\lVert a = x \rVert_{n-1}$ co rút được với mỗi $x : A$. Theo @thm:trnc-paths ở bậc $n - 1 \ge -2$,
$$ \bigl(\lvert a \rvert_n = \lvert x \rvert_n\bigr) \simeq \lVert a = x \rVert_{n-1}. $$

1. Cho $A$ là $n$-liên thông. Khi đó $\lVert A \rVert_n$ co rút được, nên nó là một $(-1)$-kiểu theo @prop:ntyp-cumulative, và các kiểu đường của nó co rút được theo @def:ntyp-n-type. Vậy $\lvert a \rvert_n = \lvert x \rvert_n$ co rút được. Theo tương đương trên, $\lVert a = x \rVert_{n-1}$ cũng vậy.
2. Cho mỗi $\lVert a = x \rVert_{n-1}$ co rút được. Ta chỉ ra rằng $\lvert a \rvert_n$ là một tâm của $\lVert A \rVert_n$. Quy nạp vào các đường đưa $\lvert a \rvert_n = z$ về $z \equiv \lvert x \rvert_n$. Ở đó, tương đương cho một đường từ tâm của $\lVert a = x \rVert_{n-1}$.
:::

Cận $n \ge -1$ là cần thiết vì ánh xạ có bậc $n - 1$, và bậc thấp nhất là $-2$. Điểm $a$ có hai vai trò. Nó xác định ánh xạ $\hat a$, và trong bước 2 nó cho tâm $\lvert a \rvert_n$. Với $n \ge -1$, một kiểu $n$-liên thông có phần tử theo nghĩa tồn tại thuần túy, theo @lem:trnc-connected-lower, nhưng một phần tử chỉ tồn tại thuần túy thì không thể xác định $\hat a$. Tại $n = -1$, khẳng định nói rằng $A$ có phần tử theo nghĩa tồn tại thuần túy khi và chỉ khi $\hat a$ là $(-2)$-liên thông. Cả hai vế đều đúng, vì $\lvert a \rvert$ là một phần tử của $\lVert A \rVert$.

## Đường tròn

::: example ex:trnc-circle-truncations (Đường tròn là 0-liên thông và không phải là 1-liên thông)
Thứ nhất, $\lVert S^1 \rVert_0$ co rút được, với tâm $\lvert \mathrm{base} \rvert_0$. Quy nạp vào các đường đưa khẳng định $\lvert \mathrm{base} \rvert_0 = z$ về $z \equiv \lvert x \rvert_0$ với $x : S^1$. Họ $x \mapsto (\lvert \mathrm{base} \rvert_0 = \lvert x \rvert_0)$ là một họ các mệnh đề, vì $\lVert S^1 \rVert_0$ là một tập hợp. Áp dụng quy nạp trên đường tròn (@def:hits-circle). Tại $\mathrm{base}$, lấy $\mathrm{refl}$. Ở phía trên $\mathrm{loop}$, ta cần một đường giữa hai phần tử của một mệnh đề, và có một đường như thế.

Thứ hai, $\lVert S^1 \rVert_1$ không co rút được. Giả sử nó co rút được. Khi đó $\lvert \mathrm{base} \rvert_1 = \lvert \mathrm{base} \rvert_1$ co rút được, như trong bước 1 của chứng minh của @prop:trnc-point-connected. Theo @thm:trnc-paths tại $n = 0$, tập hợp $\lVert \mathrm{base} = \mathrm{base} \rVert_0$ co rút được, nên $\lvert \mathrm{loop} \rvert_0 = \lvert \mathrm{refl} \rvert_0$. Theo @thm:trnc-paths tại $n = -1$, điều này cho một phần tử của $\lVert \mathrm{loop} = \mathrm{refl} \rVert$. Nhưng @prop:hits-loop-nontrivial cho $(\mathrm{loop} = \mathrm{refl}) \to \mathbf{0}$, và @cor:trnc-recursion mở rộng ánh xạ này thành $\lVert \mathrm{loop} = \mathrm{refl} \rVert \to \mathbf{0}$. Vậy ta được một phần tử của $\mathbf{0}$.

Vậy $S^1$ là $0$-liên thông và không phải là $1$-liên thông. Phần thứ hai dùng tính đơn trị, qua @thm:trnc-paths và @prop:hits-loop-nontrivial.
:::

::: check chk:trnc-connected

1. Ánh xạ $\mathbf{0} \to \mathbf{1}$ có phải là $(-1)$-liên thông không? Nó có phải là $(-2)$-liên thông không?
2. Vì sao phần 1 của @thm:trnc-connected-induction sai với một họ $P$ không phải là họ các $n$-kiểu? Lấy $f := \lvert \cdot \rvert : \mathbf{2} \to \lVert \mathbf{2} \rVert$ và $P(z) := \mathbf{2}$.
3. Trong bảng quy ước, tên gọi cổ điển của một ánh xạ có các thớ $1$-liên thông là gì?
:::
