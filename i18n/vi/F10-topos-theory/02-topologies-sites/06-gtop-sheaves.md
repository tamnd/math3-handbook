---
title: "Bó trên một site"
source: content/F10-topos-theory/02-topologies-sites/06-gtop-sheaves.md
source_hash: "a4cebce3"
translator: agent
reviewed_by: ""
---

Một tôpô cho biết những sàng nào phủ. Một bó là một tiền bó dán được theo mỗi sàng phủ. Mục này đưa ra định nghĩa, chỉ ra rằng một cơ sở là đủ để kiểm tra nó, và tính các bó trên một số site nhỏ.

## Định nghĩa

::: definition def:gtop-sheaf (Tiền bó tách, bó) {lean="none: Mathlib có các bó nhận giá trị là kiểu đối với một tôpô dưới tên CategoryTheory.Presieve.IsSheaf, và chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một site và $P$ là một tiền bó trên $\mathcal{C}$. Cho $S$ là một sàng trên $c$. Khi đó $P$ là *tách đối với* $S$ nếu mỗi họ tương thích cho $P$ trên $S$ (@def:gtop-matching) có nhiều nhất một phần tử dán. Nó là một *bó đối với* $S$ nếu mỗi họ như thế có đúng một phần tử dán. Một **tiền bó tách** đối với $J$ là một tiền bó tách đối với $S$ với mỗi sàng phủ $S$, và một *bó* đối với $J$ là một bó đối với mỗi sàng phủ. Các bó tạo thành phạm trù con đầy $\mathsf{Sh}(\mathcal{C}, J)$ của $\mathsf{PSh}(\mathcal{C})$.
:::

Chương 3 gọi một phạm trù tương đương với một $\mathsf{Sh}(\mathcal{C}, J)$ nào đó là một topos Grothendieck. Theo @prop:gtop-matching-map, $P$ là một bó đối với $S$ khi và chỉ khi mỗi ánh xạ tiền bó $S \to P$ mở rộng được theo đúng một cách lên $\mathsf{y}(c)$. Sàng cực đại không cho điều kiện nào, vì mỗi họ trên $\top_c$ có một phần tử dán duy nhất $x_{1_c}$.

## Họ thay cho sàng

Cho $F = (f_i \colon c_i \to c)_{i \in I}$ là một họ các mũi tên. Một *họ tương thích trên* $F$ là một họ $(x_i)$ với $x_i \in P(c_i)$ sao cho $x_i \cdot g = x_j \cdot h$ mỗi khi $f_i g = f_j h$. Một phần tử dán là một $x \in P(c)$ với $x \cdot f_i = x_i$ cho mỗi $i$.

Các họ này chính là các họ tương thích trên $\langle F \rangle$, với cùng các phần tử dán. Một họ $(x_f)$ trên $\langle F \rangle$ cho $x_i = x_{f_i}$. Ngược lại, $(x_i)$ cho $x_{f_i g} = x_i \cdot g$, và điều kiện nói rằng giá trị này không phụ thuộc vào cách ta viết $f_i g$. Một phần tử $x$ thỏa mãn $x \cdot f_i = x_i$ với mỗi $i$ khi và chỉ khi $x \cdot (f_i g) = x_i \cdot g$ với mỗi $i$ và mỗi $g$.

::: proposition prop:gtop-sheaf-basis (Một cơ sở là đủ) {lean="none: Mathlib có sự kiện này dưới tên CategoryTheory.Presieve.isSheaf_pretopology, cho các phạm trù có tích thớ, và chương này không có liên kết với Lean"}
Cho $K$ là một cơ sở sinh ra $J$ (@prop:gtop-basis). Một tiền bó $P$ là một bó đối với $J$ khi và chỉ khi mỗi họ tương thích trên mỗi $F \in K(c)$ có đúng một phần tử dán.
:::

::: proof
Sàng $\langle F \rangle$ phủ, nên một bó đối với $J$ thỏa mãn điều kiện. Ngược lại, cho $S \in J(c)$ chứa $F = (f_i)_i \in K(c)$, và cho $(x_f)_{f \in S}$ là một họ tương thích. Các phần tử $x_{f_i}$ tạo thành một họ tương thích trên $F$, vì nếu $f_i g = f_j h$ thì $x_{f_i} \cdot g = x_{f_i g} = x_{f_j h} = x_{f_j} \cdot h$.

Hai phần tử dán của $(x_f)$ là hai phần tử dán của $(x_{f_i})$, nên chúng bằng nhau. Cho $x$ là phần tử dán của $(x_{f_i})$, và cho $f \colon d \to c$ nằm trong $S$. Tiên đề 2 của @def:gtop-pretopology cho một họ $(h_k)_k \in K(d)$ với $f h_k = f_{i} u_k$ cho một $i$ và một $u_k$ nào đó, phụ thuộc vào $k$. Khi đó
$$ (x \cdot f) \cdot h_k = x \cdot (f_i u_k) = x_{f_i} \cdot u_k = x_{f h_k} = x_f \cdot h_k . $$
Vậy $x \cdot f$ và $x_f$ là hai phần tử dán của cùng một họ tương thích trên $(h_k)_k$, và $x \cdot f = x_f$. Do đó $x$ là một phần tử dán của $(x_f)$.
:::

Với $\mathsf{Open}(X)$ và cơ sở các phủ mở, đẳng thức $f_i g = f_j h$ có nghĩa là nguồn của $g$ nằm trong $U_i \cap U_j$. Vậy một họ tương thích trên một phủ là một họ các lát cắt trùng nhau trên mỗi $U_i \cap U_j$, như trong @fig:gtop-matching. Mệnh đề nói rằng các bó đối với tôpô phủ mở chính là các bó của @def:shv-sheaf.

::: figure fig:gtop-matching {fig=f10-gtop-matching width=0.95}
Một họ tương thích các hàm liên tục $s_1$, $s_2$, $s_3$ trên các khoảng $U_1 = (0, 1.8)$, $U_2 = (1.2, 3)$ và $U_3 = (2.4, 4)$, và phần tử dán $s$ của nó trên $U = (0, 4)$. Các phần giao được tô bóng. Chương trình kiểm tra rằng ba hàm trùng nhau trên các phần giao.
:::

## Các phép tính

::: example ex:gtop-sheaf-small (Bó trên các site nhỏ)
1. *Tôpô tầm thường.* Chỉ có các sàng cực đại phủ, nên mỗi tiền bó là một bó, và $\mathsf{Sh}(\mathcal{C}, J) = \mathsf{PSh}(\mathcal{C})$.
2. *Sàng rỗng.* Họ rỗng là họ tương thích duy nhất trên $\varnothing$, và mỗi $x \in P(c)$ là một phần tử dán của nó. Vậy nếu $\varnothing$ phủ $c$, thì một bó có đúng một phần tử tại $c$. Nếu mọi sàng đều phủ, thì các bó là các tiền bó có một phần tử tại mỗi giai đoạn.
3. *Một nhóm.* Theo @ex:gtop-atomic, tôpô nguyên tử trên một nhóm là tôpô tầm thường, nên mỗi $G$-tập là một bó.
4. *Một phần tử lũy đẳng.* Cho $\{1, e\}$ với $ee = e$ mang tôpô nguyên tử, trong đó $\{e\}$ và sàng cực đại phủ. Một họ tương thích trên $\{e\}$ là một phần tử $x_e$ với $x_e \cdot e = x_{ee} = x_e$, và một phần tử dán là một $x$ với $x \cdot e = x_e$. Với mỗi $x$, cả $x$ và $x \cdot e$ đều là phần tử dán của họ $x \cdot e$. Vậy một bó thỏa mãn $x \cdot e = x$ với mỗi $x$, và ngược lại một tập như thế là một bó. Các bó là các tập mà trên đó $e$ tác động như ánh xạ đồng nhất.
:::

Phạm trù $\mathbb{G}$ của các đồ thị có các vật $V$ và $E$ và các mũi tên $s, t \colon V \to E$. Các sàng trên $V$ là $\varnothing$ và $\top_V$. Các sàng trên $E$ là $\varnothing$, $\{s\}$, $\{t\}$, $\{s, t\}$ và $\top_E$. Một họ tương thích trên $\{s, t\}$ là một cặp đỉnh không có điều kiện nào, vì mũi tên duy nhất đi vào $V$ là $1_V$. Phần tử dán của nó là một cạnh từ đỉnh thứ nhất tới đỉnh thứ hai. Một phép tìm kiếm qua mọi lựa chọn, bằng chương trình dưới đây, tìm thấy đúng bốn tôpô.

| Tôpô | Các sàng phủ ngoài $\top$ | Các bó |
|---|---|---|
| 1 | không có | mọi đồ thị |
| 2 | $\{s, t\}$ trên $E$ | các đồ thị có đúng một cạnh từ mỗi đỉnh tới mỗi đỉnh |
| 3 | $\varnothing$ trên $V$ | các đồ thị có một đỉnh |
| 4 | mọi sàng | đồ thị có một đỉnh và một cạnh |

Với tôpô 2, các tiền bó tách là các đồ thị có nhiều nhất một cạnh từ mỗi đỉnh tới mỗi đỉnh. Đó là các quan hệ trên một tập hợp.

::: example ex:gtop-fininj-sheaves (Bó trên các tập hữu hạn với các đơn ánh)
Cho chính $\mathsf{FinInj}$ mang tôpô nguyên tử. Tập rỗng là vật đầu, nên điều kiện hình vuông được thỏa mãn khi lấy $b = \varnothing$. Cho $\iota_c \colon \varnothing \to c$ là ánh xạ rỗng. Mỗi sàng khác rỗng trên $c$ chứa một $f \colon d \to c$, nên nó chứa $f \iota_d = \iota_c$. Mũi tên duy nhất đi vào $\varnothing$ là $1_\varnothing$, nên $\{\iota_c\}$ là một sàng. Một họ tương thích trên sàng ấy là một $y \in P(\varnothing)$ bất kỳ, và một phần tử dán là một $x \in P(c)$ với $x \cdot \iota_c = y$. Vậy với một bó, mỗi ánh xạ $x \mapsto x \cdot \iota_c$ là song ánh.

Ngược lại, giả sử mỗi ánh xạ này là song ánh. Với $f \colon d \to c$ ta có $x \cdot \iota_c = (x \cdot f) \cdot \iota_d$, nên $P$ đẳng cấu với tiền bó có giá trị $P(\varnothing)$ tại mỗi giai đoạn và có các ánh xạ là các ánh xạ đồng nhất. Trên một sàng khác rỗng $S$, một họ tương thích cho tiền bó hằng này thỏa mãn $x_f = x_{f \iota_d} = x_{\iota_c}$ với mỗi $f$, nên nó có đúng một phần tử dán. Vậy các bó là các tiền bó đẳng cấu với các tiền bó hằng, và $P \mapsto P(\varnothing)$ là một tương đương phạm trù giữa $\mathsf{Sh}(\mathsf{FinInj}, J)$ và $\mathsf{Set}$. Không có tiền bó biểu diễn được nào là một bó: $\mathsf{y}(c)$ có một phần tử tại $\varnothing$ và không có phần tử nào tại một giai đoạn có nhiều phần tử hơn $c$.
:::

Hàm `Glue` kiểm tra điều kiện bó trên một phạm trù hữu hạn. Nó duyệt qua mọi họ trên một sàng, giữ lại các họ tương thích, và đếm các phần tử dán của chúng. Các phép thử áp dụng hàm này cho mỗi hàng của bảng, trên mọi đồ thị có nhiều nhất hai đỉnh và ba cạnh. Chúng cũng áp dụng nó cho phần tử lũy đẳng tác động trên nhiều nhất ba điểm, và cho các đơn ánh giữa các tập có nhiều nhất hai phần tử.

```go file=examples/F10/sites/sheaf.go region=sheaf
// Glue tests P against the sieve S on c. It runs through all families
// (x_f) with x_f in P(Dom[f]) for f in S, keeps the matching ones, with
// x_f·g = x_{fg}, and counts the elements x of P(c) with x·f = x_f for each
// f in S. P is separated for S when each count is at most 1, and a sheaf
// for S when each count is exactly 1.
func (C *Cat) Glue(P Presheaf, c int, S Sieve) (separated, sheaf bool) {
    fs := S.Members()
    x := make(map[int]int, len(fs))
    separated, sheaf = true, true
    var walk func(i int)
    walk = func(i int) {
        if i == len(fs) {
            for _, f := range fs {
                for _, g := range C.Into(C.Dom[f]) {
                    if P.Act[g][x[f]] != x[C.Comp[f][g]] {
                        return // not matching
                    }
                }
            }
            n := 0
            for y := 0; y < P.Size[c]; y++ {
                ok := true
                for _, f := range fs {
                    if P.Act[f][y] != x[f] {
                        ok = false
                        break
                    }
                }
                if ok {
                    n++
                }
            }
            separated = separated && n <= 1
            sheaf = sheaf && n == 1
            return
        }
        f := fs[i]
        for v := 0; v < P.Size[C.Dom[f]]; v++ {
            x[f] = v
            walk(i + 1)
        }
    }
    walk(0)
    return separated, sheaf
}

// IsSheaf reports whether P is a sheaf for each covering sieve of J.
func (C *Cat) IsSheaf(P Presheaf, J Topology) bool {
    for c := range J {
        for S := range J[c] {
            if _, ok := C.Glue(P, c, S); !ok {
                return false
            }
        }
    }
    return true
}
```

::: check chk:gtop-sheaves
1. Trên xích $[2]$, cho $i \colon 0 \to 1$, và cho các sàng phủ là hai sàng cực đại và sàng $\{i\}$ trên $1$. Những tiền bó nào là bó?
2. Tiền bó $\mathsf{y}(E)$ trên $\mathbb{G}$ có phải là một bó đối với tôpô 2 của bảng không? Nó có tách không?
3. Vì sao chứng minh của @prop:gtop-sheaf-basis cần tính duy nhất của các phần tử dán trên $(h_k)_k$?
:::
