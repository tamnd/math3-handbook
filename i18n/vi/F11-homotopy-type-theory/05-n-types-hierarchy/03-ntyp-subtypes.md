---
title: "Kiểu con và phép nhúng"
source: content/F11-homotopy-type-theory/05-n-types-hierarchy/03-ntyp-subtypes.md
source_hash: "affc5bbd"
translator: agent
reviewed_by: ""
---

Trong lý thuyết tập hợp, một tập con của $A$ được cho bởi một tính chất của các phần tử của $A$. Trong lý thuyết kiểu, một họ $P : A \to \mathcal{U}$ cho kiểu $\sum_{x : A} P(x)$, và một phần tử của kiểu này là một cặp $(x, u)$ gồm một phần tử và một chứng minh. Nếu $P(x)$ có thể có hai chứng minh khác nhau thì $x$ xuất hiện hai lần trong kiểu $\Sigma$, và kiểu $\Sigma$ không phải là một phần của $A$. Nếu mỗi $P(x)$ là một mệnh đề thì các chứng minh không thêm gì, và các đường của kiểu $\Sigma$ là các đường của $A$.

## Các đường trong một kiểu con

::: proposition prop:ntyp-subtype-paths (Các đường trong một kiểu con) {lean="none: the Lean form is about Eq in Prop, and math3-lean has no tie yet"}
Cho $P : A \to \mathcal{U}$ là một họ mà mỗi $P(x)$ là một mệnh đề, và cho $(x, u), (y, v) : \sum_{x : A} P(x)$. Khi đó
$$ \mathrm{ap}_{\mathrm{pr}_1} : \bigl((x, u) = (y, v)\bigr) \to (x = y) $$
là một tương đương.
:::

::: proof
Viết $S := \sum_{x : A} P(x)$, $w := (x, u)$ và $w' := (y, v)$. Theo @thm:pths-sigma-paths, ánh xạ $\mathrm{split}$ là một tương đương từ $w = w'$ tới
$$ \mathrm{Pair}(w, w') \equiv \sum_{p : x = y} \bigl(\mathrm{transport}^P(p, u) = v\bigr). $$
Gọi $\pi : \mathrm{Pair}(w, w') \to (x = y)$ là phép chiếu thứ nhất. Theo @prop:eqvt-fibre-projection, áp dụng cho họ $p \mapsto (\mathrm{transport}^P(p, u) = v)$ trên $x = y$, mỗi thớ $\mathrm{fib}_\pi(p)$ là một cái co rút của $\mathrm{transport}^P(p, u) = v$. Đây là một kiểu đường trong mệnh đề $P(y)$, nên nó co rút được theo @prop:ntyp-prop-characterization. Theo @prop:eqvt-retract-contractible, mỗi thớ của $\pi$ co rút được. Khi đó phần 2 của @thm:eqvt-contractible-fibres cho một nghịch đảo của $\pi$ kèm hai đồng luân, nên $\pi$ là một tương đương.

Vậy $\pi \circ \mathrm{split}$ là một tương đương (@prop:eqvt-two-of-three). Còn phải đưa ra một đồng luân $\pi \circ \mathrm{split} \sim \mathrm{ap}_{\mathrm{pr}_1}$, và khi đó @lem:eqvt-homotopic-equivalence kết thúc chứng minh. Ta dựng một đường $\pi(\mathrm{split}(e)) = \mathrm{ap}_{\mathrm{pr}_1}(e)$ với mọi $w' : S$ và $e : w = w'$, nhờ quy nạp đường có gốc theo $e$. Với $e \equiv \mathrm{refl}_w$, vế trái là $\pi(\mathrm{refl}, \mathrm{refl}) \equiv \mathrm{refl}_x$ và vế phải là $\mathrm{refl}_x$, theo quy tắc của $\mathrm{ap}$. Vậy $\mathrm{refl}_{\mathrm{refl}_x}$ là đường cần tìm.
:::

Chứng minh không dùng tính ngoại diên của hàm. Nó chỉ dùng việc mỗi kiểu đường $\mathrm{transport}^P(p, u) = v$ co rút được, và điều này đúng vì $P(y)$ là một mệnh đề.

::: definition def:ntyp-subtype (Kiểu con) {lean="none: Lean's subtypes take a predicate with values in its own universe of propositions, which is another notion, and math3-lean has no tie yet"}
Cho $A$ là một kiểu và $P : A \to \mathcal{U}$ là một họ mà mỗi $P(x)$ là một mệnh đề. Kiểu $\sum_{x : A} P(x)$ là **kiểu con của một kiểu** $A$ do $P$ xác định. Ta cũng viết $\{x : A \mid P(x)\}$ cho kiểu này.
:::

Với mỗi $x$ mà ta có một chứng minh của $P(x)$, kiểu con chứa một phần tử, sai khác các đường, và nó giữ lại mọi đường của $A$ giữa các phần tử như thế. @fig:ntyp-subtype vẽ một kiểu con.

::: figure fig:ntyp-subtype {fig=f11-ntyp-subtype width=0.8}
Một kiểu con của $A$, vẽ như một phần của $A$. Một điểm $x$ của $A$ thuộc phần này khi $P(x)$ có một phần tử, và khi đó $P(x)$ có đúng một phần tử, sai khác các đường. Hai điểm của phần này được nối bằng chính các đường nối chúng trong $A$, nên ánh xạ $\mathrm{pr}_1$ giữ lại mọi đường và không thêm đường nào.
:::

## Phép nhúng

Tính chất của $\mathrm{pr}_1$ mà @prop:ntyp-subtype-paths chứng minh có một tên gọi.

::: definition def:ntyp-embedding (Phép nhúng) {lean="none: every type of Lean is a set, so this notion reduces there to injective maps, and math3-lean has no tie yet"}
Một ánh xạ $f : A \to B$ là một **phép nhúng giữa các kiểu** nếu mỗi ánh xạ $\mathrm{ap}_f : (x = y) \to (f(x) = f(y))$ là một tương đương. Ta viết
$$ \mathrm{isEmb}(f) := \prod_{x, y : A} \mathrm{biinv}\bigl(\mathrm{ap}_f : (x = y) \to (f(x) = f(y))\bigr). $$
Ánh xạ $f$ là đơn ánh nếu có một phần tử của $\mathrm{inj}(f) := \prod_{x, y : A} \bigl(f(x) = f(y)\bigr) \to (x = y)$.
:::

Một phép nhúng là đơn ánh: nghịch đảo của $\mathrm{ap}_f$ tại $x, y$ là một ánh xạ từ $f(x) = f(y)$ tới $x = y$. Mỗi tương đương là một phép nhúng, theo @thm:eqvt-ap-equivalence, và phép chiếu của một kiểu con là một phép nhúng, theo @prop:ntyp-subtype-paths. Giữa các tập hợp, hai khái niệm này trùng nhau (@exr:ntyp-embedding-injective). Nói chung, tính đơn ánh nói ít hơn. Nó đòi hỏi một ánh xạ ngược lại, từ các đường $f(x) = f(y)$ tới các đường $x = y$, nhưng không đòi hỏi ánh xạ ngược lại này là nghịch đảo của $\mathrm{ap}_f$. Kiểu $B$ có thể có nhiều đường giữa $f(x)$ và $f(y)$ hơn số đường của $A$ giữa $x$ và $y$.

Đây là ví dụ nhỏ nhất. Cho $f : \mathbf{1} \to \mathcal{U}_0$ có giá trị $\mathbf{2}$. Khi đó $f$ là đơn ánh theo đúng nghĩa vừa nêu: kiểu $\prod_{x, y : \mathbf{1}} (f(x) = f(y)) \to (x = y)$ có một phần tử, vì hai phần tử bất kỳ của $\mathbf{1}$ đều bằng nhau, dù đường đã cho là đường nào. Nhưng $f$ không phải là một phép nhúng, theo tiên đề cho $\mathcal{U}_0$. Kiểu $\star = \star$ co rút được, còn $\mathbf{2} = \mathbf{2}$ có hai phần tử khác nhau $\mathrm{refl}_{\mathbf{2}}$ và $\mathrm{ua}(\mathrm{exch})$ (@prop:uafe-universe-not-set). Nếu $\mathrm{ap}_f$ là một tương đương thì $\mathbf{2} = \mathbf{2}$ sẽ tương đương với một mệnh đề và do đó là một mệnh đề. @fig:ntyp-embedding vẽ ánh xạ này, và @exr:ntyp-point-two tính các thớ của $\mathrm{ap}_f$.

::: figure fig:ntyp-embedding {fig=f11-ntyp-embedding width=0.8}
Ánh xạ $f : \mathbf{1} \to \mathcal{U}_0$ với giá trị $\mathbf{2}$. Trên các điểm, nó là đơn ánh, vì $\mathbf{1}$ có một điểm. Trên các đường, nó không phải là toàn ánh: vòng $\mathrm{refl}_\star$ đi tới $\mathrm{refl}_{\mathbf{2}}$, và vòng $\mathrm{ua}(\mathrm{exch})$ tại $\mathbf{2}$ không phải là ảnh của đường nào. Vậy $\mathrm{ap}_f$ không phải là một tương đương.
:::

## Một mệnh đề về các số

Một kiểu $\Sigma$ chứa dữ liệu. Chương 7 đưa vào các phép chặt cụt, chúng biến một kiểu thành một mệnh đề. Cho tới lúc đó, “có một $k$ với $Q(k)$” có nghĩa là kiểu $\Sigma$ $\sum_k Q(k)$, và một chứng minh của phát biểu này trao cho ta một $k$ cụ thể. Vậy ta phải tự kiểm tra xem một phát biểu dựng từ các kiểu $\Sigma$ có là một mệnh đề hay không. Trên $\mathbb{N}$, ta định nghĩa
$$ m \le n := \sum_{k : \mathbb{N}} (m + k = n), \qquad d \mid n := \sum_{k : \mathbb{N}} (d \cdot k = n). $$
Ở đây $d \cdot k$ được định nghĩa bằng đệ quy theo $k$, với $d \cdot 0 := 0$ và $d \cdot \mathrm{succ}(k) := d \cdot k + d$.

::: example ex:ntyp-prime (Việc là số nguyên tố là một mệnh đề)
Ta định nghĩa kiểu các chứng minh rằng $n : \mathbb{N}$ là số nguyên tố bởi
$$ \mathrm{isPrime}(n) := (2 \le n) \times \prod_{d : \mathbb{N}} \bigl((d \mid n) \to (d = 1) + (d = n)\bigr). $$
Ta chứng minh rằng kiểu này là một mệnh đề. Theo nhận xét sau @prop:ntyp-prop-characterization, ta có thể giả thiết đã có một phần tử $(h, \varphi)$ của nó, nên $2 \le n$ đúng. Sau đó ta chỉ ra rằng cả hai nhân tử là các mệnh đề, và tích của hai mệnh đề là một mệnh đề (@exr:ntyp-product-prop).

Nhân tử thứ nhất. Kiểu $2 + k = n$ là một mệnh đề với mỗi $k$, vì $\mathbb{N}$ là một tập hợp (@ex:ntyp-nat-codes). Theo @prop:ntyp-subtype-paths, hai phần tử $(k, p)$ và $(k', p')$ của $2 \le n$ bằng nhau ngay khi $k = k'$. Từ $p$ và $p'$ ta được $2 + k = 2 + k'$, và dùng $(\mathrm{succ}(a) = \mathrm{succ}(b)) \simeq (a = b)$ của @prop:pths-nat-codes hai lần, ta được $k = k'$. Phép cộng được định nghĩa bằng đệ quy theo đối số thứ hai (@sec:mltt-data), nên trước hết ta cần một đường $2 + k = \mathrm{succ}(\mathrm{succ}(k))$. Quy nạp theo $k$ cho đường này, như trong @ex:mltt-zero-plus.

Nhân tử thứ hai. Theo @thm:uafe-funext, một hàm đi vào một mệnh đề được xác định bởi các giá trị của nó, nên một kiểu $\Pi$ của các mệnh đề là một mệnh đề. Ta áp dụng điều này hai lần, trên $d$ và trên $d \mid n$. Còn phải chỉ ra rằng $(d = 1) + (d = n)$ là một mệnh đề. Mỗi số hạng là một mệnh đề, vì $\mathbb{N}$ là một tập hợp. Hai số hạng loại trừ lẫn nhau: các đường $d = 1$ và $d = n$ cho $1 = n$, và cùng với $h$ ta được $\mathrm{succ}(0) = \mathrm{succ}(\mathrm{succ}(k))$ với một $k$ nào đó. Khi đó $0 = \mathrm{succ}(k)$, điều mà @prop:pths-nat-codes bác bỏ. Tổng của hai mệnh đề loại trừ lẫn nhau là một mệnh đề (@exr:ntyp-sum-prop).
:::

Chỉ nhân tử thứ hai cần phần tử đã giả thiết, thông qua $h : 2 \le n$. Không có $2 \le n$, nhân tử thứ hai có thể không phải là một mệnh đề: với $n := 1$ và $d := 1$, tổng $(1 = 1) + (1 = 1)$ có hai phần tử khác nhau $\mathrm{inl}(\mathrm{refl})$ và $\mathrm{inr}(\mathrm{refl})$, theo @thm:pths-coproduct.

::: check chk:ntyp-subtypes

1. Cho $P(x) := \mathbf{2}$ với mọi $x : A$. Chỉ ra rằng $\mathrm{pr}_1 : A \times \mathbf{2} \to A$ không phải là một phép nhúng khi $A$ có một phần tử.
2. Vì sao mỗi tương đương là một phép nhúng?
3. Bước nào của @ex:ntyp-prime dùng tính ngoại diên của hàm?
:::
