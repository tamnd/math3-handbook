---
title: Tính toán với tiền bó
source: content/F6-category-theory/04-yoneda/07-yon-compute.md
source_hash: "63e15884"
translator: agent
reviewed_by: ""
---

Trên một phạm trù hữu hạn, các kết quả của chương này là những mệnh đề hữu hạn, và một chương trình có thể kiểm tra chúng. Gói `yoneda` lưu một tiền bó $F$ trên một phạm trù hữu hạn $\mathcal{C}$ dưới dạng các bảng. Tập $F(x)$ là $\{0, \dots, n_x - 1\}$, và với mỗi cấu xạ $f \colon x \to y$, bảng của $F(f)$ liệt kê ảnh trong $F(x)$ của mỗi phần tử của $F(y)$. Các phạm trù lấy từ gói `fincat` của Chương 1.

## Tiền bó và phép biến đổi tự nhiên

Hàm `Check` kiểm tra các luật của @def:yon-presheaf trên các bảng. Hợp thành bị đảo ngược: $F(g \circ f)$ phải bằng $F(f) \circ F(g)$.

::: algorithm alg:yon-presheaves (Kiểm tra một tiền bó)
1. với mỗi cấu xạ $f \colon x \to y$
2. | kiểm tra rằng $F(f)$ có đúng một phần tử của bảng cho mỗi phần tử của $F(y)$, với giá trị trong $F(x)$
3. với mỗi vật $x$, kiểm tra rằng $F(1_x)$ là ánh xạ đồng nhất
4. với mỗi cặp hợp thành được $f$, $g$, kiểm tra $F(g \circ f)(i) = F(f)(F(g)(i))$ với mỗi $i$
:::

::: lean alg:yon-presheaves
:::

```go file=examples/F6/yoneda/yoneda.go region=presheaf
for f := range C.Src { // F(f) goes from F(y) to F(x) for f: x → y
    x, y := C.Src[f], C.Tgt[f]
    if len(F.Map[f]) != F.Size[y] {
        return fmt.Errorf("yoneda: F(%s) does not start at F(%d)", C.Name(f), y)
    }
    for _, v := range F.Map[f] {
        if v < 0 || v >= F.Size[x] {
            return fmt.Errorf("yoneda: F(%s) does not land in F(%d)", C.Name(f), x)
        }
    }
}
for x := 0; x < C.Objects; x++ { // F(1_x) is the identity of F(x)
    for i, v := range F.Map[C.Id[x]] {
        if v != i {
            return fmt.Errorf("yoneda: F sends the identity of %d to a map that is not the identity", x)
        }
    }
}
for g := range C.Src { // F(g ∘ f) = F(f) ∘ F(g), in the reversed order
    for f := range C.Src {
        gf := C.Comp[g][f]
        if gf == fincat.None {
            continue
        }
        for i := range F.Map[g] {
            if F.Map[gf][i] != F.Map[f][F.Map[g][i]] {
                return fmt.Errorf("yoneda: F(%s ∘ %s) is not F(%s) ∘ F(%s)", C.Name(g), C.Name(f), C.Name(f), C.Name(g))
            }
        }
    }
}
```

Hàm `Representable` dựng $\operatorname{Hom}(-, x)$. Các phần tử của nó tại $y$ là các cấu xạ $y \to x$, và $\operatorname{Hom}(f, x)$ biến $h$ thành $h \circ f$. Hàm `Nats` liệt kê các phép biến đổi tự nhiên từ $F$ đến $G$ bằng một phép tìm kiếm: nó thử mọi họ ánh xạ $F(x) \to G(x)$ và giữ lại những họ có các hình vuông giao hoán. Phép tìm kiếm này chậm, nhưng nó không dùng bổ đề Yoneda, nên nó có thể kiểm tra bổ đề đó.

## Bổ đề Yoneda

Hàm `Yoneda` dựng phép biến đổi $\alpha^e$ của @thm:yon-lemma từ một phần tử $e \in F(x)$, và `Evaluate` đọc lại $\alpha_x(1_x)$.

::: algorithm alg:yon-nat (Phép biến đổi của một phần tử)
1. với mỗi vật $y$
2. | với mỗi cấu xạ $h \colon y \to x$
3. | | biến $h$ thành $F(h)(e)$
:::

::: lean alg:yon-nat
:::

```go file=examples/F6/yoneda/yoneda.go region=yoneda
for y := 0; y < C.Objects; y++ {
    alpha[y] = []int{}
    for _, h := range C.Hom(y, x) {
        alpha[y] = append(alpha[y], F.Map[h][e]) // h ↦ F(h)(e)
    }
}
```

Phép thử `TestYonedaRandom` lấy $200$ đồ thị ngẫu nhiên, xem như các tiền bó trên cặp song song. Với $x = 0$ và $x = 1$, nó dùng `Nats` liệt kê mọi phép biến đổi $\operatorname{Hom}(-, x) \Rightarrow F$, và kiểm tra hai điều: có đúng $|F(x)|$ phép biến đổi như vậy, và mỗi phép là $\alpha^e$ với giá trị riêng của nó $e = \alpha_x(1_x)$. Đây là song ánh của bổ đề, được tìm ra bởi một phép tìm kiếm không hề biết đến nó. Phép thử `TestCountsOnTwo` kiểm tra số đếm cho một tiền bó trên $\mathsf{2}$, và `TestGraph` kiểm tra cho đồ thị có hai đỉnh và các cạnh $0 \to 1$, $1 \to 0$ và $1 \to 1$.

## Phạm trù các phần tử

Hàm `Elements` dựng phạm trù của @def:yon-elements. Mỗi cấu xạ $f \colon y \to x$ của $\mathcal{C}$ và mỗi phần tử $i \in F(x)$ cho một cấu xạ $(y, F(f)(i)) \to (x, i)$. Hai cấu xạ như vậy hợp thành theo cách các cấu xạ tương ứng của chúng trong $\mathcal{C}$ hợp thành.

::: algorithm alg:yon-elements (Phạm trù các phần tử)
1. đánh số các cặp $(x, i)$ với $i \in F(x)$; đây là các vật
2. với mỗi vật $(x, i)$ và mỗi cấu xạ $f \colon y \to x$ của $\mathcal{C}$
3. | thêm một cấu xạ $(y, F(f)(i)) \to (x, i)$ nằm trên $f$
4. hợp thành của các cấu xạ nằm trên $g$ và $f$ là cấu xạ nằm trên $g \circ f$ có đích là đích của $g$
:::

::: lean alg:yon-elements
:::

```go file=examples/F6/yoneda/yoneda.go region=elements
var objs [][2]int
at := map[[2]int]int{} // the object (x, i) of the category of elements
for x := 0; x < C.Objects; x++ {
    for i := 0; i < F.Size[x]; i++ {
        at[[2]int{x, i}] = len(objs)
        objs = append(objs, [2]int{x, i})
    }
}
E := &fincat.Cat{Objects: len(objs), Id: make([]int, len(objs))}
mor := map[[2]int]int{} // the morphism over f with the target t
var over []int          // the morphism of C under each morphism of E
for t, o := range objs {
    for f := range C.Src {
        if C.Tgt[f] == o[0] { // f: y → x gives (y, F(f)(i)) → (x, i)
            mor[[2]int{f, t}] = len(E.Src)
            E.Src = append(E.Src, at[[2]int{C.Src[f], F.Map[f][o[1]]}])
            E.Tgt = append(E.Tgt, t)
            E.Names = append(E.Names, C.Name(f))
            over = append(over, f)
        }
    }
    E.Id[t] = mor[[2]int{C.Id[o[0]], t}]
}
m := len(E.Src)
E.Comp = make([][]int, m)
for g := 0; g < m; g++ {
    E.Comp[g] = make([]int, m)
    for f := 0; f < m; f++ {
        E.Comp[g][f] = fincat.None
        if E.Tgt[f] == E.Src[g] {
            E.Comp[g][f] = mor[[2]int{C.Comp[over[g]][over[f]], E.Tgt[g]}]
        }
    }
}
```

Kết quả là một `fincat.Cat`, nên các luật của nó được kiểm tra bởi hàm `Check` của Chương 1. Hàm `Terminal` liệt kê các vật cuối của nó, và `Universal` liệt kê các phần tử phổ dụng của $F$, tức là các $e$ sao cho $\alpha^e$ là song ánh tại mỗi vật. Phép thử `TestElements` kiểm tra @thm:yon-elements trên $200$ đồ thị ngẫu nhiên và hai đồ thị biểu diễn được: với mỗi đồ thị, hai danh sách trùng nhau. Phép thử `TestActionGroupoid` dựng @fig:yon-elements. Nó tìm được $18$ cấu xạ, mỗi cấu xạ có một nghịch đảo, và không có vật cuối nào khi $S_3$ tác động trên ba điểm, và $36$ cấu xạ với sáu vật cuối khi $S_3$ tác động trên chính nó.

::: check chk:yon-compute
1. `Elements` dựng bao nhiêu cấu xạ cho $\operatorname{Hom}(-, 1)$ trên cặp song song?
2. Với một tiền bó $F$ trên cặp song song có $|F(0)| = m$ và $|F(1)| = n$, `Nats(F, F)` thử bao nhiêu họ ánh xạ?
:::
