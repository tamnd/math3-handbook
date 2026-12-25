---
title: Siêu đồ thị và k-SAT
source: content/D4-probabilistic-method/05-local-lemma/03-lll-property-b.md
source_hash: "73b70df8"
translator: agent
reviewed_by: ""
---

Chương 1 đã chỉ ra rằng một siêu đồ thị $k$-đều có ít hơn $2^{k - 1}$ cạnh thì có [[property-b|tính chất B]] (@thm:fmm-property-b-lower). Bổ đề địa phương không đặt cận nào lên số cạnh. Nó chỉ đòi hỏi mỗi cạnh gặp ít cạnh khác.

## Tính chất B

::: theorem thm:lll-property-b (Tính chất B từ ít giao) {lean="none: rests on cor:lll-symmetric"}
Cho $k \ge 2$, và cho $H$ là một siêu đồ thị $k$-đều hữu hạn trong đó mỗi cạnh gặp không quá $d$ cạnh khác. Nếu
$$ e (d + 1) \le 2^{k - 1} , $$ {#eq:lll-property-b}
thì $H$ có tính chất B.
:::

::: proof
Tô mỗi đỉnh bằng một trong hai màu, một cách độc lập và đều. Với một cạnh $E$, cho $A_E$ là biến cố $E$ [[monochromatic|đơn sắc]]. Khi đó $\mathbb{P}(A_E) = 2 \cdot 2^{-k} = 2^{1 - k}$. Biến cố $A_E$ được xác định bởi màu của các đỉnh của $E$. Theo @lem:lll-variables, đồ thị nối hai biến cố khi các cạnh của chúng gặp nhau là một đồ thị phụ thuộc của các biến cố, và các bậc của nó không vượt quá $d$. Khi đó @eq:lll-property-b chính là @eq:lll-symmetric với $p = 2^{1 - k}$, và @cor:lll-symmetric cho một cách tô trong đó không cạnh nào đơn sắc.
:::

Với $k = 10$, điều kiện cho phép $d \le 2^9/e - 1 \approx 187.4$, nên mỗi cạnh có thể gặp 187 cạnh khác, với số cạnh tùy ý. Nếu mỗi đỉnh nằm trong không quá $\Delta$ cạnh thì một cạnh gặp không quá $k(\Delta - 1)$ cạnh khác, và định lý áp dụng được khi $\Delta$ vào khoảng $2^{k - 1}/(ek)$ (@exr:lll-property-b-degree).

Điều kiện có thể không thỏa mãn với $k$ nhỏ ngay cả khi có một cách tô tốt. Vòng các khối của @ex:lll-ring có $k = 4$ và $d = 2$, và $3e \approx 8.15 > 8$. Bổ đề tổng quát bao được nó với các trọng số của @ex:lll-ring-weights. Mặt phẳng Fano của @prop:fmm-m3 có $k = 3$ và $d = 6$, và $7e \approx 19.0 > 4$; nó không có tính chất B, nên không dạng nào của bổ đề có thể áp dụng cho nó.

Chứng minh không cho cách nào để tìm ra cách tô. Phép tìm kiếm sau đây rút lại màu trên một cạnh xấu cho đến khi không còn cạnh xấu nào. @thm:lll-moser-tardos chỉ ra rằng dưới @eq:lll-property-b, nó dừng sau trung bình không quá $m/d$ lần lấy mẫu lại, với một siêu đồ thị có $m$ cạnh và $d \ge 1$.

::: algorithm alg:lll-hypergraph-coloring (Tô màu một siêu đồ thị bằng cách lấy mẫu lại)
1. tô mỗi đỉnh bằng 0 hoặc 1, một cách độc lập và đều
2. chừng nào còn một cạnh đơn sắc, lấy cạnh đầu tiên như vậy theo một thứ tự cố định và tô lại $k$ đỉnh của nó, một cách độc lập và đều
3. trả về cách tô
:::

Chương trình `ColorHypergraph` tạo một biến cố cho mỗi cạnh và chuyển danh sách đó cho `Resample`, vòng lặp tổng quát của @alg:lll-resample. Bao đóng của mỗi biến cố giữ cạnh `f` của riêng nó.

```go file=examples/D4/locallemma/locallemma.go region=hypergraph
events := make([]Event, len(edges))
for i, f := range edges {
    events[i] = Event{Vars: f, Holds: func(x []int) bool { return Monochromatic(f, x) }}
}
return Resample(n, 2, events, maxSteps, rng)
```

## Thỏa mãn các công thức

Một công thức $k$-SAT có các biến Boole $x_1, \dots, x_n$ và một danh sách các mệnh đề tuyển. Mỗi mệnh đề tuyển là một phép “hoặc” của $k$ literal trên $k$ biến khác nhau, trong đó một literal là một biến $x_j$ hoặc phủ định $\neg x_j$ của nó. Một phép gán các giá trị 0 và 1 cho các biến thỏa mãn công thức khi mỗi mệnh đề tuyển có một literal đúng. Một mệnh đề tuyển bị vi phạm bởi đúng một trong $2^k$ phép gán cho các biến của nó.

::: theorem thm:lll-ksat (Các công thức thỏa được) {lean="none: rests on cor:lll-symmetric"}
Cho $k \ge 2$. Nếu mỗi mệnh đề tuyển của một công thức $k$-SAT có chung biến với không quá $d$ mệnh đề tuyển khác và
$$ e (d + 1) \le 2^{k} , $$ {#eq:lll-ksat}
thì công thức thỏa được.
:::

::: proof
Gán cho mỗi biến giá trị 0 hoặc 1, một cách độc lập và đều. Với một mệnh đề tuyển $C$, cho $A_C$ là biến cố $C$ bị vi phạm. Chỉ một phép gán cho $k$ biến của $C$ vi phạm nó, nên $\mathbb{P}(A_C) = 2^{-k}$. Biến cố $A_C$ được xác định bởi các biến của $C$. Theo @lem:lll-variables, đồ thị nối hai biến cố khi hai mệnh đề tuyển của chúng có biến chung là một đồ thị phụ thuộc của các biến cố. Các bậc của nó không vượt quá $d$, và @eq:lll-ksat chính là @eq:lll-symmetric với $p = 2^{-k}$. Theo @cor:lll-symmetric, có một phép gán không vi phạm mệnh đề tuyển nào.
:::

Một công thức có $m < 2^k$ mệnh đề tuyển thì thỏa được theo cận hợp, vì số trung bình các mệnh đề tuyển bị vi phạm là $m 2^{-k} < 1$. @thm:lll-ksat cho phép số mệnh đề tuyển tùy ý. Điều kiện của nó thỏa mãn khi mỗi biến nằm trong không quá $2^k/(ek)$ mệnh đề tuyển (@exr:lll-ksat-variable-degree).

::: example ex:lll-ksat-small (Một công thức 4-SAT)
Công thức của @fig:lll-ksat có 10 biến và 6 mệnh đề tuyển, mỗi mệnh đề tuyển 4 literal. Mỗi mệnh đề tuyển có chung biến với không quá $d = 4$ mệnh đề tuyển khác, và $e \cdot 5 = 13.6 \le 16$, nên @thm:lll-ksat áp dụng được. Với các trọng số $x_C = 1/5$, @eq:lll-general đúng, vì $2^{-4} = 0.0625 \le \frac{1}{5} (4/5)^4 \approx 0.082$. Vậy theo @eq:lll-product, ít nhất $0.8^6 \approx 0.262$ trong 1024 phép gán thỏa mãn công thức, tức là ít nhất 269 phép gán. Đếm mọi phép gán cho 664.
:::

::: figure fig:lll-ksat {fig=d4-lll-ksat width=1}
Một công thức 4-SAT với các biến $x_1, \dots, x_{10}$ và 6 mệnh đề tuyển $C_1, \dots, C_6$, vẽ thành một đồ thị hai phần. Mỗi mệnh đề tuyển được nối với 4 biến của nó, bằng một nét liền cho literal $x_j$ và bằng một nét gạch cho $\neg x_j$. Mỗi mệnh đề tuyển có chung biến với không quá $d = 4$ mệnh đề tuyển khác, và $e \cdot 2^{-4} (d + 1) \approx 0.85 \le 1$. Trong $2^{10} = 1024$ phép gán, có 664 phép gán thỏa mãn công thức.
:::

Phép tìm kiếm của @alg:lll-hypergraph-coloring cũng dùng được cho các công thức.

::: algorithm alg:lll-ksat (Thỏa mãn một công thức bằng cách lấy mẫu lại)
1. gán cho mỗi biến giá trị 0 hoặc 1, một cách độc lập và đều
2. chừng nào còn một mệnh đề tuyển bị vi phạm, lấy mệnh đề tuyển đầu tiên như vậy và gán giá trị mới cho $k$ biến của nó, một cách độc lập và đều
3. trả về phép gán
:::

Trong chương trình, một `Literal` là một biến kèm dấu, và `Violated` kiểm tra xem mọi literal của một mệnh đề tuyển có đều sai không.

```go file=examples/D4/locallemma/locallemma.go region=ksat
events := make([]Event, len(clauses))
for i, c := range clauses {
    vars := make([]int, len(c))
    for j, l := range c {
        vars[j] = l.Var
    }
    events[i] = Event{Vars: vars, Holds: func(x []int) bool { return Violated(c, x) }}
}
return Resample(n, 2, events, maxSteps, rng)
```

## Tính thỏa được trong logic {#sec:lll-link-f2 link=F2}

F2 viết một công thức ở [[conjunctive-normal-form|dạng chuẩn hội]] như một phép “và” của các [[clause|mệnh đề tuyển]], mỗi mệnh đề tuyển là một phép “hoặc” của các [[literal|literal]]. Công thức là [[satisfiable-formula|thỏa được]] khi có một [[truth-assignment|phép gán chân trị]] làm nó đúng. @thm:lll-ksat là một phép kiểm tra tính thỏa được chỉ nhìn vào cách các mệnh đề tuyển chồng lên nhau. Nó không nhìn vào dấu của các literal.

## Công thức khó và công thức dễ {#sec:lll-link-d12 link=D12}

D12 chứng minh rằng [[cnf-sat|bài toán CNF-SAT]] và [[three-sat|bài toán 3-SAT]] là NP-đầy đủ, nên chưa biết thuật toán nhanh nào cho mọi công thức. @alg:lll-ksat chạy nhanh trên các công thức của @thm:lll-ksat: số trung bình các lần lấy mẫu lại không vượt quá $m/d$ với $m$ mệnh đề tuyển và $d \ge 1$. Với $k = 3$, định lý đòi hỏi $d \le 1$, và dù sao các công thức như vậy cũng dễ (@exr:lll-3sat-dependencies).

::: check chk:lll-property-b
1. Với $k = 6$, giá trị $d$ lớn nhất mà @thm:lll-property-b cho phép là bao nhiêu?
2. Vì sao một mệnh đề tuyển gồm $k$ literal trên các biến khác nhau có xác suất bị vi phạm đúng bằng $2^{-k}$? Điều gì thay đổi nếu một mệnh đề tuyển chứa cả $x_1$ lẫn $\neg x_1$?
3. Một siêu đồ thị $5$-đều có 1000 cạnh, và mỗi cạnh gặp không quá 4 cạnh khác. Định lý nào trong @thm:fmm-property-b-lower và @thm:lll-property-b cho thấy nó có tính chất B?
:::
