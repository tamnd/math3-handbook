---
title: Khung
source: content/F6-category-theory/03-equivalences/05-eqv-skeleton.md
source_hash: "c667066d"
translator: agent
reviewed_by: ""
---

Các ví dụ của mục trước đã thay một phạm trù bằng một phạm trù nhỏ hơn, có một vật trong mỗi lớp các vật đẳng cấu. Cách làm này dùng được cho mọi phạm trù.

## Phạm trù khung và khung

::: definition def:eqv-skeleton (Phạm trù khung, khung)
Một phạm trù là một **phạm trù khung** khi hai vật đẳng cấu bất kỳ của nó đều bằng nhau. Một **khung** của một phạm trù $\mathcal{C}$ là một phạm trù con đầy $\mathcal{S}$ của $\mathcal{C}$ vừa là phạm trù khung vừa chứa một vật đẳng cấu với mỗi vật của $\mathcal{C}$.
:::

::: lean def:eqv-skeleton
:::

Vậy một khung có đúng một vật trong mỗi lớp các vật đẳng cấu của $\mathcal{C}$, và có mọi cấu xạ của $\mathcal{C}$ giữa các vật này.

::: example ex:eqv-skeletons (Các khung)
1. *Tập.* Phạm trù con đầy của $\mathsf{FinSet}$ gồm các tập $\{0, 1, \dots, n - 1\}$, với $n \ge 0$, là một khung. Hai tập hữu hạn đẳng cấu khi và chỉ khi chúng có cùng số phần tử.
2. *Không gian.* Phạm trù con đầy của $\mathsf{FinVect}_K$ gồm các không gian $K^n$ là một khung, nhờ số chiều. Hàm tử $M$ của @thm:eqv-mat-vect là một song ánh từ các vật của $\mathrm{Mat}_K$ lên khung này, và nó đầy đủ và trung thành. Vậy khung này đẳng cấu với $\mathrm{Mat}_K$ theo @prop:eqv-iso-bijective.
3. *Thứ tự.* Một thứ tự bộ phận là một phạm trù khung theo @prop:cat-poset-iso. Với một tiền thứ tự $P$, một tập các đại diện của các lớp, với thứ tự của $P$, là một khung, và nó đẳng cấu với tập sắp thứ tự bộ phận $P/{\sim}$ của @ex:eqv-preorder.
4. *Grupoit.* Phạm trù con đầy của $\mathcal{B}_n$ gồm một tập duy nhất $[n]$ là một khung của $\mathcal{B}_n$. Đó là phạm trù $\mathsf{B}S_n$.
:::

## Mọi phạm trù đều tương đương với một khung

::: theorem thm:eqv-skeleton (Định lý về khung)
Mọi phạm trù $\mathcal{C}$ đều có một khung, và phép nhúng một khung $\mathcal{S}$ vào $\mathcal{C}$ là một tương đương phạm trù. Hai khung bất kỳ của $\mathcal{C}$ thì đẳng cấu với nhau.
:::

::: proof
Quan hệ đẳng cấu giữa các vật là một quan hệ tương đương, theo @prop:cat-iso-compose. Ta chọn một vật trong mỗi lớp, đây là một phép chọn trên một lớp khi $\mathcal{C}$ lớn (@sec:eqv-equivalence), và gọi $\mathcal{S}$ là phạm trù con đầy gồm các vật được chọn. Hai vật được chọn khác nhau nằm trong hai lớp khác nhau, nên $\mathcal{S}$ là phạm trù khung, và mỗi vật của $\mathcal{C}$ đẳng cấu với vật được chọn trong lớp của nó. Vậy $\mathcal{S}$ là một khung.

Cho $\mathcal{S}$ là một khung bất kỳ. Hàm tử nhúng $I$ của nó đầy đủ và trung thành, vì $\mathcal{S}$ là một phạm trù con đầy, và mỗi vật của $\mathcal{C}$ đẳng cấu với một vật của $\mathcal{S}$. Theo @thm:eqv-criterion, $I$ là một tương đương.

Cho $\mathcal{S}'$ là một khung thứ hai, với phép nhúng $I'$. Theo @prop:eqv-inverse và @prop:eqv-compose, có một tương đương $F \colon \mathcal{S} \to \mathcal{S}'$, là hợp thành của $I$ với một tương đương nghịch đảo của $I'$. Theo @thm:eqv-criterion, $F$ đầy đủ và trung thành và mỗi vật của $\mathcal{S}'$ đẳng cấu với một $F(X)$ nào đó, do đó bằng ảnh này, vì $\mathcal{S}'$ là phạm trù khung. Vậy $F$ toàn ánh trên các vật. Nếu $F(X) = F(X')$ thì $X \cong X'$ theo @lem:eqv-reflect, nên $X = X'$, vì $\mathcal{S}$ là phạm trù khung. Vậy $F$ là một song ánh trên các vật, và nó là một đẳng cấu theo @prop:eqv-iso-bijective.
:::

::: lean thm:eqv-skeleton
:::

Cùng lập luận đó chứng minh một sự kiện tổng quát: một tương đương giữa hai phạm trù khung là một đẳng cấu. Tiếp theo, @exr:eqv-skeletons-iso chỉ ra rằng hai phạm trù tương đương khi và chỉ khi các khung của chúng đẳng cấu. Vậy, sai khác tương đương, một phạm trù được xác định bởi một khung, và một khung được xác định sai khác đẳng cấu. @fig:eqv-skeleton cho thấy một khung của các tập hữu hạn.

::: figure fig:eqv-skeleton {fig=f6-eqv-skeleton width=0.85}
Một khung của các tập hữu hạn, vẽ cho các tập có nhiều nhất ba phần tử. Bên trái: một số tập hữu hạn, xếp theo số phần tử của chúng. Bên phải: khung, với một tập $\{0, \dots, n - 1\}$ cho mỗi $n$, ghi kèm số ánh xạ từ $m$ đến $n$, tức là $n^m$. Chương trình dựng mọi ánh xạ giữa các tập $\{0, \dots, n - 1\}$ với $n \le 4$, kiểm tra rằng có $n^m$ ánh xạ từ $m$ đến $n$ và tổng cộng $499$ ánh xạ, và kiểm tra rằng không có hai tập nào trong số này đẳng cấu với nhau.
:::

Một khung nhỏ hơn phạm trù, và thường nhỏ hơn rất nhiều. $\mathsf{FinSet}$ có một lớp thực sự các vật, còn khung của nó có một vật cho mỗi số tự nhiên. Một khung cũng giúp ta đếm được. Trong khung của $\mathsf{FinSet}$ có $n^m$ cấu xạ từ $m$ đến $n$, với $0^0 = 1$ ứng với ánh xạ rỗng.

Một khung có cái giá của nó. Nó cần một phép chọn trong mỗi lớp, và phép chọn này không tự nhiên. Với một phạm trù nhỏ, đó là tiên đề chọn. Trong Mathlib, các vật của `Skeleton` là các lớp các vật đẳng cấu, và `Quotient.out` chọn một phần tử của mỗi lớp để dùng cho các cấu xạ. Với một tiền thứ tự, `ThinSkeleton` là tập sắp thứ tự bộ phận gồm các lớp, và nó không cần phép chọn nào.

## Tính một khung

Với một phạm trù hữu hạn, @thm:eqv-skeleton là một thuật toán. Hàm `Classes` xếp các vật vào các lớp vật đẳng cấu, bằng cách tìm một cấu xạ có nghịch đảo. Sau đó `Skeleton` giữ lại vật đầu tiên của mỗi lớp cùng mọi cấu xạ giữa các vật được giữ lại, rồi đánh số lại chúng.

::: algorithm alg:eqv-skeleton (Khung của một phạm trù hữu hạn)
1. xếp các vật vào các lớp vật đẳng cấu, và giữ lại vật đầu tiên của mỗi lớp
2. với mỗi cấu xạ $f$ của $\mathcal{C}$
3. | nếu cả nguồn và đích của nó đều được giữ lại, giữ lại $f$ và cho nó một số mới
4. các cấu xạ đồng nhất của các vật được giữ lại là các cấu xạ được giữ lại
5. hợp thành của hai cấu xạ được giữ lại là số mới của hợp thành của chúng trong $\mathcal{C}$
:::

::: lean alg:eqv-skeleton
:::

```go file=examples/F6/equiv/equiv.go region=skeleton
var reps []int // the chosen object of each class
for _, cl := range Classes(c) {
    reps = append(reps, cl[0])
}
where := map[int]int{} // object of c -> object of the skeleton
for i, x := range reps {
    where[x] = i
}
s := &fincat.Cat{Objects: len(reps), Id: make([]int, len(reps))}
var keep []int         // morphism of the skeleton -> morphism of c
index := map[int]int{} // morphism of c -> morphism of the skeleton
for f := 0; f < c.Morphisms(); f++ {
    x, okx := where[c.Src[f]]
    y, oky := where[c.Tgt[f]]
    if okx && oky { // full: every morphism between chosen objects
        index[f] = len(keep)
        keep = append(keep, f)
        s.Src = append(s.Src, x)
        s.Tgt = append(s.Tgt, y)
        s.Names = append(s.Names, c.Name(f))
    }
}
for i, x := range reps {
    s.Id[i] = index[c.Id[x]]
}
s.Comp = make([][]int, len(keep))
for g := range keep {
    s.Comp[g] = make([]int, len(keep))
    for f := range keep {
        s.Comp[g][f] = fincat.None
        if s.Tgt[f] == s.Src[g] {
            s.Comp[g][f] = index[c.Comp[keep[g]][keep[f]]]
        }
    }
}
```

Hợp thành của hai cấu xạ được giữ lại có nguồn và đích được giữ lại, nên nó được giữ lại, và phạm trù con đóng với phép hợp thành. Phép thử `TestGroupoidWithTwoClasses` lấy tiền thứ tự trên sáu vật với $x \le y$ khi $x$ và $y$ cùng nhỏ hơn $3$ hoặc cùng lớn hơn hoặc bằng $3$. Tiền thứ tự này có hai lớp. Khung có hai vật và hai cấu xạ, là các cấu xạ đồng nhất, và `IsEquivalence` xác nhận rằng phép nhúng là một tương đương. Phép thử `TestDivisorsOfTwelveAreSkeletal` kiểm tra rằng tập sắp thứ tự bộ phận các ước của $12$ là khung của chính nó.

::: check chk:eqv-skeleton
1. Hãy mô tả một khung của phạm trù các nhóm hữu hạn có cấp nhiều nhất $4$ với mọi đồng cấu. Khung đó có bao nhiêu vật?
2. Phạm trù $\mathsf{B}M$ của một vị nhóm $M$ có phải là phạm trù khung không?
3. Cho $\mathcal{C}$ là phạm trù có hai vật $a$, $b$ và đúng một cấu xạ giữa hai vật bất kỳ. Một khung của $\mathcal{C}$ là gì?
:::
