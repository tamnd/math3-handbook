---
title: "Một tập nhỏ nhìn thấy mọi thứ"
source: content/F10-topos-theory/04-giraud/04-gira-generators.md
source_hash: "90026893"
translator: agent
reviewed_by: ""
---

Một phạm trù các bó là lớn, nhưng một tập các vật trong nó có thể phân biệt hai ánh xạ khác nhau bất kỳ. Trong các đồ thị, đỉnh $\mathsf{y}(V)$ và cạnh $\mathsf{y}(E)$ làm được điều này. Hai ánh xạ giữa các đồ thị trùng nhau trên mỗi đỉnh và trên mỗi cạnh thì bằng nhau. Mục này làm chính xác ý tưởng ấy và rút ra những hệ quả đầu tiên của nó.

## Tập sinh

::: definition def:gira-generating-set (Tập sinh các vật) {lean="none: Mathlib có khái niệm này dưới tên CategoryTheory.ObjectProperty.IsSeparating, và chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một phạm trù. Một tập $\mathcal{G}$ các vật của $\mathcal{E}$ là một **tập sinh các vật** nếu với mỗi cặp ánh xạ khác nhau $f, g \colon X \to Y$, có $A \in \mathcal{G}$ và $a \colon A \to X$ sao cho $f a \neq g a$.
:::

Đây là khái niệm đối ngẫu của một tập đối tách (@def:aft-coseparating), và một số sách gọi nó là một *tập tách*. Chữ “tập” là quan trọng. Lớp tất cả các vật luôn sinh, vì $f 1_X \neq g 1_X$. Một họ các ánh xạ $a_i \colon A_i \to X$ là *toàn cấu đồng thời* nếu từ $f a_i = g a_i$ với mọi $i$ suy ra $f = g$. Vậy $\mathcal{G}$ sinh khi và chỉ khi, với mỗi $X$, tất cả các ánh xạ vào $X$ từ các vật của $\mathcal{G}$ tạo thành một họ toàn cấu đồng thời.

Cho $\mathcal{E}$ là nhỏ địa phương và có các đối tích nhỏ. Với một vật $X$, các cặp $(A, a)$ với $A \in \mathcal{G}$ và $a \colon A \to X$ tạo thành một tập, vì $\mathcal{G}$ là một tập và mỗi $\mathcal{E}(A, X)$ là một tập. Cho
$$ \varepsilon_X \colon \coprod_{(A, a)} A \to X $$
là ánh xạ bằng $a$ trên hạng tử của $(A, a)$. Hai ánh xạ đi ra từ một đối tích bằng nhau khi và chỉ khi chúng trùng nhau trên mỗi hạng tử. Vậy $f \varepsilon_X = g \varepsilon_X$ khi và chỉ khi $f a = g a$ với mỗi cặp $(A, a)$. Do đó $\mathcal{G}$ sinh khi và chỉ khi mỗi $\varepsilon_X$ là một toàn cấu.

::: example ex:gira-generators (Các vật sinh của các bó và của các đồ thị)
1. Trong $\mathsf{Sh}(\mathcal{C}, J)$ các bó $\mathbf{a} \mathsf{y}(c)$, với $c$ chạy qua các vật của $\mathcal{C}$, tạo thành một tập sinh. Các vật của $\mathcal{C}$ tạo thành một tập, vì site là nhỏ. Cho $\varphi, \psi \colon F \to G$ là hai ánh xạ khác nhau. Khi đó $\varphi(x) \neq \psi(x)$ với một $x \in F(c)$ nào đó. Ánh xạ $\tilde{x} \colon \mathbf{a} \mathsf{y}(c) \to F$ của $x$ thỏa mãn $\varphi \tilde{x} \neq \psi \tilde{x}$, vì hai ánh xạ này tương ứng với các phần tử $\varphi(x)$ và $\psi(x)$.
2. Trong $\mathsf{PSh}(\mathbb{G})$, các đồ thị $\mathsf{y}(V)$ và $\mathsf{y}(E)$ tạo thành một tập sinh, theo phần 1 cho tôpô tầm thường. Không đồ thị nào trong hai đồ thị ấy tự nó sinh, và không có đồ thị đơn lẻ nào sinh. @exr:gira-graph-generators yêu cầu chứng minh điều này.
:::

## Các phép trình bày

Trong một nhóm, một tập các phần tử sinh trình bày mỗi phần tử dưới dạng một từ, và các quan hệ nói những từ nào bằng nhau. Định lý sau là cùng ý tưởng ấy cho các vật. Mỗi vật là một thương của một tổng các vật sinh, và các quan hệ cũng là một tổng các vật sinh.

::: theorem thm:gira-generators (Các phép trình bày bằng các vật sinh) {lean="none: Mathlib có tiêu chuẩn toàn cấu dưới tên CategoryTheory.ObjectProperty.isSeparating_iff_epi, và chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là nhỏ địa phương và thỏa mãn (G1) đến (G4) của Mục 4.3, và cho $\mathcal{G}$ là một tập các vật.

1. Nếu $\mathcal{G}$ sinh, thì mỗi vật $X$ là một bộ đối cân bằng của hai ánh xạ $u, v \colon \coprod_j B_j \to \coprod_i A_i$, trong đó mọi $A_i$ và $B_j$ đều thuộc $\mathcal{G}$.
2. Ngược lại, nếu mỗi vật $X$ có một toàn cấu $\coprod_i A_i \to X$ từ một tổng các vật của $\mathcal{G}$, thì $\mathcal{G}$ sinh.
:::

::: proof
1. Ánh xạ $\varepsilon_X$ là một toàn cấu, nên theo (G4) nó là một bộ đối cân bằng của cặp hạt nhân $k_1, k_2 \colon K \to \coprod A$ của nó, trong đó $\coprod A$ là nguồn của $\varepsilon_X$. Áp dụng điều tương tự cho $K$, và cho $e = \varepsilon_K \colon \coprod B \to K$, cũng là một toàn cấu. Đặt $u = k_1 e$ và $v = k_2 e$. Một ánh xạ $h$ đi ra từ $\coprod A$ thỏa mãn $h k_1 = h k_2$ khi và chỉ khi $h k_1 e = h k_2 e$, vì $e$ là một toàn cấu. Vậy $u$ và $v$ có cùng các bộ đối cân bằng như $k_1$ và $k_2$, và $\varepsilon_X$ là một trong các bộ đối cân bằng ấy.

2. Cho $\varepsilon \colon \coprod_i A_i \to X$ là một toàn cấu, với các phép nhúng $\iota_i$. Nếu $f \neq g \colon X \to Y$, thì $f \varepsilon \neq g \varepsilon$, nên $f \varepsilon \iota_i \neq g \varepsilon \iota_i$ với một $i$ nào đó. Vậy $a = \varepsilon \iota_i$ tách $f$ và $g$.
:::

Các quan hệ của phần 1 không nhất thiết đến từ cặp hạt nhân. Hai ánh xạ $u, v$ bất kỳ có đúng bộ đối cân bằng cần có đều dùng được. Với các tiền bó có một lựa chọn nhỏ hơn, đó là đối giới hạn trên các phần tử của @thm:kan-density.

::: example ex:gira-graph-presentation (Một đồ thị từ các cạnh và các đỉnh)
Cho $X$ là một đồ thị. Cho $A$ là tổng của một bản sao của $\mathsf{y}(V)$ cho mỗi đỉnh và một bản sao của $\mathsf{y}(E)$ cho mỗi cạnh. Ánh xạ $A \to X$ gửi mỗi bản sao đến đỉnh hoặc cạnh của nó, và nó là toàn ánh tại cả hai giai đoạn, nên nó là một toàn cấu (@prop:pshf-mono-epi). Cho $B$ là tổng của một bản sao của $\mathsf{y}(V)$ cho mỗi cặp gồm một cạnh $e$ và một đầu mút $f \in \{s, t\}$. Ánh xạ $u$ gửi bản sao này đến đỉnh $e \cdot f$ của $A$, và $v$ gửi nó đến đầu mút $f$ của bản sao của $e$. Bộ đối cân bằng của $u$ và $v$ dán mỗi cạnh vào các đầu mút của nó, và nó là $X$.

Với tam giác có ba đỉnh và ba cạnh, $A$ có $3 + 3 \cdot 2 = 9$ đỉnh và $3$ cạnh, và $B$ có $6$ đỉnh và không có cạnh nào. @fig:gira-presentation cho thấy các mảnh và chỗ dán.
:::

::: figure fig:gira-presentation {fig=f10-gira-presentation width=0.95}
(a) Tổng $A$: ba đỉnh đơn lẻ và ba cạnh rời nhau, với tất cả chín đỉnh. (b) Sáu quan hệ của $B$, vẽ bằng các đường nét đứt nối một đầu mút của một cạnh với một đỉnh. (c) Thương, một tam giác có ba đỉnh và ba cạnh. Chương trình dựng phép trình bày, tính bộ đối cân bằng bằng một phép hợp các lớp, và kiểm tra các cỡ $(9, 3)$, $(6, 0)$ và $(3, 3)$.
:::

Gói `examples/F10/quotients` dựng phép trình bày này cho mỗi tiền bó hữu hạn trên một phạm trù hữu hạn. Đoạn mã dưới đây tạo các quan hệ. Với mỗi phần tử $x \in P(c)$ và mỗi mũi tên $f \colon d \to c$ không phải là một mũi tên đồng nhất, nó thêm một bản sao của $\mathsf{y}(d)$ vào $B$. Ánh xạ $U$ gửi bản sao ấy đến hạng tử của $x \cdot f$ qua mũi tên đồng nhất, và $V$ gửi nó đến hạng tử của $x$ qua $f$.

```go file=examples/F10/quotients/present.go region=relations
var zs []Presheaf
for c := 0; c < C.Objects; c++ {
    for x := 0; x < P.Size[c]; x++ {
        for _, f := range C.Into(c) {
            if f != C.Id[c] {
                zs = append(zs, C.Representable(C.Dom[f]))
                pr.Rels = append(pr.Rels, [3]int{c, x, f})
            }
        }
    }
}
B, jnj := C.Sum(zs)
pr.B = B
pr.U, pr.V = make(Map, C.Objects), make(Map, C.Objects)
for j, r := range pr.Rels {
    c, x, f := r[0], r[1], r[2]
    d := C.Dom[f]
    i, i2 := first[d][P.Act[f][x]], first[c][x]
    for e := 0; e < C.Objects; e++ {
        for k := range jnj[j][e] {
            h := C.nth(d, e, k) // h: e -> d
            pr.U[e] = setAt(pr.U[e], jnj[j][e][k], inj[i][e][k])
            pr.V[e] = setAt(pr.V[e], jnj[j][e][k], inj[i2][e][C.pos(C.Comp[f][h])])
        }
    }
}
```

Các phép thử kiểm tra, cho nhiều đồ thị và cho các tiền bó trên một xích, rằng bộ đối cân bằng của $U$ và $V$ là $P$. Với tam giác, ví dụ in ra `A: [9 3] B: [6 0] quotient: [3 3]`.

## Chỉ một tập các vật con

Một tập sinh cũng chặn cỡ của các vật con và của các thương của mỗi vật.

::: proposition prop:gira-well-powered (Các vật con và các thương tạo thành các tập) {lean="none: Mathlib có các phạm trù lũy thừa tốt dưới tên CategoryTheory.WellPowered, và chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là nhỏ địa phương và thỏa mãn (G1) đến (G4), với một tập sinh $\mathcal{G}$, và cho $X$ là một vật.

1. $\mathcal{E}$ là lũy thừa tốt (@def:aft-well-powered): các vật con của $X$ song ánh với một tập.
2. Các thương của $X$ song ánh với một tập. Ở đây một thương là một lớp các toàn cấu $e \colon X \to Q$, trong đó $e$ và $e'$ tương đương nếu $e' = w e$ với một đẳng cấu $w$.
:::

::: proof
1. Với một đơn cấu $m \colon M \to X$, cho $S_m$ là tập các cặp $(A, a)$ với $A \in \mathcal{G}$ và $a \colon A \to X$ sao cho $a$ phân tích qua $m$. Nó là một tập con của tập tất cả các cặp $(A, a)$. Cho $\varepsilon_m \colon \coprod_{S_m} A \to X$ là ánh xạ bằng $a$ trên hạng tử của $(A, a)$. Mỗi $a$ như vậy là $m a'$ với một $a'$ duy nhất, vì $m$ là một đơn cấu, nên $\varepsilon_m = m \varepsilon'$ với ánh xạ $\varepsilon'$ bằng $a'$ trên mỗi hạng tử.

   Ánh xạ $\varepsilon'$ là một toàn cấu. Cho $b \colon B \to M$ với $B \in \mathcal{G}$. Khi đó $(B, m b) \in S_m$, và $\varepsilon'$ bằng $b$ trên hạng tử của cặp này. Vậy nếu $f \varepsilon' = g \varepsilon'$, thì $f b = g b$ với mọi $b$ như vậy, và $f = g$, vì $\mathcal{G}$ sinh. Theo (G4), $\varepsilon'$ là một toàn cấu hữu hiệu.

   Bây giờ cho $n$ là một đơn cấu thứ hai vào $X$ sao cho $S_n = S_m$. Khi đó $\varepsilon_m = m \varepsilon' = n \varepsilon''$, trong đó cả $\varepsilon'$ và $\varepsilon''$ đều là toàn cấu hữu hiệu. Phần 2 của @lem:gira-image cho các ánh xạ $d$ và $d'$ sao cho $n d = m$ và $m d' = n$. Vậy $[m] = [n]$. Do đó $[m] \mapsto S_m$ là một ánh xạ đơn ánh từ $\operatorname{Sub}(X)$ vào tập lũy thừa của một tập. Chọn một đơn cấu cho mỗi tập trong ảnh của nó; việc này dùng tiên đề chọn. Các đơn cấu này tạo thành một tập chứa một đại diện của mỗi vật con.

2. Theo (G4), một toàn cấu $e \colon X \to Q$ là một bộ đối cân bằng của cặp hạt nhân của nó. Cặp hạt nhân là một đơn cấu vào $X \times X$, nên nó cho một vật con của $X \times X$. Hai toàn cấu có cùng một vật con làm cặp hạt nhân là các bộ đối cân bằng của cùng một cặp ánh xạ, nên chúng tương đương. Vậy các thương của $X$ ánh xạ đơn ánh vào $\operatorname{Sub}(X \times X)$, là một tập theo phần 1.
:::

::: check chk:gira-generators
1. Trong $\mathsf{Set}$, chỉ ra rằng $\{1\}$ là một tập sinh. $\{\varnothing\}$ có phải là một tập sinh không?
2. Với đồ thị có một đỉnh và một khuyên, trong @ex:gira-graph-presentation, $A$ có bao nhiêu bản sao của $\mathsf{y}(V)$ và của $\mathsf{y}(E)$, và $B$ có bao nhiêu quan hệ?
3. Trong một tập sắp thứ tự bộ phận, xem như một phạm trù, những tập các vật nào sinh?
:::
