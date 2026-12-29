---
title: "Các phức bóc vỏ được"
source: content/D13-posets-lattices-matroids/07-order-complexes/06-ocx-shellable.md
source_hash: "576d583a"
translator: agent
reviewed_by: ""
---

Số đếm $\tilde{\chi}$ của một phức là một tổng có dấu, và các hạng tử có thể triệt tiêu nhau theo nhiều cách. Một thứ tự bóc vỏ xếp các mặt tối đa theo một thứ tự mà trong đó gần như mọi sự triệt tiêu xảy ra bên trong từng mặt tối đa mới. Phần còn lại là một hạng tử cho mỗi mặt tối đa thuộc một loại đặc biệt, và mọi hạng tử này có cùng dấu.

Trong mục này mọi phức đều thuần túy (@sec:ocx-complexes nêu các thuật ngữ này). Về sau Björner và Wachs mở rộng khái niệm thứ tự bóc vỏ cho các phức không thuần túy [@wachs2007, Theorem 3.1.3]; phần ghi chú trình bày ngắn gọn điều này.

::: definition def:ocx-shellable (Phức bóc vỏ được) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Cho $\Delta$ là một phức thuần túy với các mặt tối đa $F_1, \dots, F_m$, theo thứ tự này. Thứ tự này là một *thứ tự bóc vỏ* (shelling) nếu với mọi $i < j$ có một $l < j$ với
$$ |F_l \cap F_j| = |F_j| - 1 \quad\text{và}\quad F_i \cap F_j \subseteq F_l \cap F_j . $$
Một **phức bóc vỏ được** là một phức thuần túy có một thứ tự bóc vỏ.
:::

Nói cách khác: khi thêm $F_j$, nó gặp các mặt tối đa trước nó theo các mặt của $F_j$ có ít hơn $F_j$ một đỉnh, và theo các mặt của các mặt đó. Vậy mỗi mặt tối đa mới được dán vào dọc theo một phần của biên của nó, và phần này thuần túy và có số chiều nhỏ hơn số chiều của $F_j$ một đơn vị.

Cho $F_1, \dots, F_m$ là một thứ tự bóc vỏ. *Tập hạn chế* của $F_j$ là tập
$$ R_j = \{ v \in F_j : F_j \setminus \{v\} \subseteq F_l \text{ với một } l < j \} . $$
Vậy $R_1 = \varnothing$. Ta gọi $F_j$ là một *mặt tối đa khép kín* nếu $R_j = F_j$. Một mặt tối đa khép kín gặp các mặt tối đa trước nó trên toàn bộ biên của nó.

::: lemma lem:ocx-new-faces (Các mặt mới) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Cho $F_1, \dots, F_m$ là một thứ tự bóc vỏ, và cho $G \subseteq F_j$. Khi đó $G$ không nằm trong mặt tối đa $F_i$ nào với $i < j$ khi và chỉ khi $R_j \subseteq G$.
:::

::: proof
Cho $G \subseteq F_i$ với một $i < j$ nào đó. Khi đó $G \subseteq F_i \cap F_j$. Lấy $l$ như trong @def:ocx-shellable. Khi đó $F_l \cap F_j = F_j \setminus \{v\}$ với một đỉnh $v$ của $F_j$, nên $v \in R_j$. Ngoài ra $G \subseteq F_l \cap F_j$, nên $v \notin G$, và $R_j \not\subseteq G$.

Ngược lại, cho $R_j \not\subseteq G$, và lấy $v \in R_j \setminus G$. Khi đó $G \subseteq F_j \setminus \{v\}$, và theo định nghĩa của $R_j$, có một $l < j$ với $F_j \setminus \{v\} \subseteq F_l$.
:::

Vậy các mặt xuất hiện lần đầu cùng với $F_j$ là các tập $G$ thỏa mãn $R_j \subseteq G \subseteq F_j$. Chúng tạo thành một đoạn của dàn Boole các tập con của $F_j$.

::: proposition prop:ocx-shelling-euler (Số đếm của một phức bóc vỏ được) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Cho $F_1, \dots, F_m$ là một thứ tự bóc vỏ của một phức thuần túy $\Delta$ có số chiều $d$. Khi đó
$$ \tilde{\chi}(\Delta) = (-1)^d \cdot \#\{ j : R_j = F_j \} . $$
:::

::: proof
Mỗi mặt của $\Delta$ xuất hiện lần đầu cùng với đúng một mặt tối đa $F_j$. Theo @lem:ocx-new-faces, các mặt xuất hiện lần đầu cùng với $F_j$ góp
$$ \sum_{R_j \subseteq G \subseteq F_j} (-1)^{|G| - 1} $$
vào $\tilde{\chi}(\Delta)$. Đặt $G = R_j \cup H$ với $H \subseteq F_j \setminus R_j$. Nếu $F_j \setminus R_j$ khác rỗng thì tổng bằng $\pm \sum_H (-1)^{|H|} = 0$, như với một đơn hình trong @sec:ocx-complexes. Nếu $R_j = F_j$ thì tổng chỉ có một hạng tử $(-1)^{|F_j| - 1} = (-1)^d$, vì $\Delta$ thuần túy.
:::

Hai trường hợp đặc biệt cho thấy công thức cũng đúng ở các trường hợp biên.

- Phức $\{\varnothing\}$ có một mặt tối đa duy nhất $\varnothing$ và số chiều $d = -1$. Tập hạn chế của nó là $R_1 = \varnothing = F_1$, nên mặt tối đa này khép kín, và công thức cho $(-1)^{-1} \cdot 1 = -1$.
- Một phức gồm $k \ge 1$ điểm có $d = 0$, và mọi thứ tự đều là một thứ tự bóc vỏ, với $l = 1$ trong định nghĩa. Với $j \ge 2$ ta có $F_j \setminus \{v\} = \varnothing \subseteq F_1$, nên $F_j$ khép kín, còn $F_1$ thì không. Công thức cho $k - 1$.

::: corollary cor:ocx-shelling-sign (Một phép thử dấu) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Nếu $\Delta$ bóc vỏ được và có số chiều $d$ thì $(-1)^d \tilde{\chi}(\Delta) \ge 0$. Nếu $P$ là một tập sắp thứ tự bị chặn có độ dài $n \ge 1$ và $\Delta(\overline{P})$ bóc vỏ được thì $(-1)^n \mu(\hat{0}, \hat{1}) \ge 0$.
:::

::: proof
Khẳng định thứ nhất là @prop:ocx-shelling-euler. Với khẳng định thứ hai, các mặt tối đa của $\Delta(\overline{P})$ là các xích tối đại của $\overline{P}$. Một xích dài nhất của $P$ cho một mặt tối đa có $n - 1$ phần tử. Một phức bóc vỏ được là thuần túy, nên mọi mặt tối đa có $n - 1$ phần tử, và $\Delta(\overline{P})$ có số chiều $n - 2$. Khi đó @thm:ocx-hall cho $(-1)^n \mu(\hat{0}, \hat{1}) = (-1)^{n-2} \tilde{\chi}(\Delta(\overline{P})) \ge 0$.
:::

Ví dụ, hai đoạn thẳng rời nhau tạo thành một phức thuần túy có số chiều $1$ với $\tilde{\chi} = -1 + 4 - 2 = 1$. Khi đó $(-1)^1 \cdot 1 < 0$, nên phức này không bóc vỏ được. Phép thử này chỉ cho kết luận theo một hướng. Hai tam giác tô kín rời nhau cho $\tilde{\chi} = -1 + 6 - 6 + 2 = 1 \ge 0$. Nhưng chúng không bóc vỏ được: mặt tối đa thứ hai chỉ gặp mặt tối đa thứ nhất theo $\varnothing$, trong khi định nghĩa đòi hỏi các cạnh của tam giác ở đó.

::: example ex:ocx-octahedron (Một thứ tự bóc vỏ của bát diện)
Biên của bát diện có các đỉnh $N$ và $S$ (hai cực) và $1, 2, 3, 4$ quanh xích đạo. Tám mặt tối đa của nó là $N12$, $N23$, $N34$, $N41$, $S12$, $S23$, $S34$, $S41$, trong đó $N12$ là ký hiệu của $\{N, 1, 2\}$. Lấy các mặt tối đa theo thứ tự này. Các tập hạn chế là
$$ \varnothing,\ \{3\},\ \{4\},\ \{1, 4\},\ \{S\},\ \{S, 3\},\ \{S, 4\},\ \{S, 1, 4\} . $$
Chẳng hạn, $N41 \setminus \{1\} = N4$ nằm trong $N34$, và $N41 \setminus \{4\} = N1$ nằm trong $N12$, nhưng không có mặt tối đa nào trước đó chứa $41$. Mặt tối đa cuối cùng là mặt tối đa khép kín duy nhất, nên $\tilde{\chi} = (-1)^2 \cdot 1 = 1$. Phép đếm trực tiếp cho cùng kết quả: $-1 + 6 - 12 + 8 = 1$. @fig:ocx-shelling đánh số các mặt tối đa trên một hình vẽ phẳng.
:::

::: figure fig:ocx-shelling {fig=d13-ocx-shelling width=0.6}
Một hình vẽ phẳng của biên bát diện. Tam giác mang nhãn $F_j$ là mặt tối đa ở vị trí $j$ trong thứ tự bóc vỏ của @ex:ocx-octahedron. Miền nằm ngoài tam giác lớn là mặt tối đa $F_8 = S41$, mặt tối đa khép kín duy nhất.
:::

Chương trình kiểm tra một thứ tự được đề xuất bằng định nghĩa, tính các tập hạn chế, và đếm các mặt tối đa khép kín.

```go file=examples/D13/ordercomplex/shelling.go region=shelling
// IsShelling reports whether the order fs of the facets of a pure complex is a shelling: for all i < j there is an
// l < j such that F_l and F_j share all but one vertex of F_j, and F_l meets F_j in a superset of F_i meets F_j.
func IsShelling(fs []uint64) bool {
    for j := range fs {
        for i := range j {
            ok := false
            for l := range j {
                m := fs[l] & fs[j]
                if bits.OnesCount64(m) == bits.OnesCount64(fs[j])-1 && fs[i]&fs[j]&^m == 0 {
                    ok = true
                    break
                }
            }
            if !ok {
                return false
            }
        }
    }
    return true
}

// Restriction returns the vertices v of F_j such that F_j without v lies in an earlier facet.
func Restriction(fs []uint64, j int) uint64 {
    var r uint64
    for v := range 64 {
        if fs[j]>>uint(v)&1 == 0 {
            continue
        }
        g := fs[j] &^ (1 << uint(v))
        for l := range j {
            if g&^fs[l] == 0 {
                r |= 1 << uint(v)
                break
            }
        }
    }
    return r
}

// Closing counts the facets F_j whose restriction is all of F_j. For the complex whose only face is the empty
// set, its one facet is closing.
func Closing(fs []uint64) int {
    n := 0
    for j := range fs {
        if Restriction(fs, j) == fs[j] {
            n++
        }
    }
    return n
}
```

Chương trình cũng tìm các thứ tự bóc vỏ. Nó không tìm thấy thứ tự bóc vỏ nào cho hai tam giác rời nhau, và trên các phức thuần túy ngẫu nhiên nó kiểm tra @lem:ocx-new-faces và @prop:ocx-shelling-euler.

::: check chk:ocx-shellable

1. Thứ tự $N12$, $S34$, $N23$, $\dots$ của các mặt tối đa của bát diện có phải là phần đầu của một thứ tự bóc vỏ không?
2. Tìm các tập hạn chế của thứ tự $12$, $23$, $34$, $41$ của bốn đoạn thẳng của một hình vuông.
3. Cho $\Delta$ bóc vỏ được và có số chiều $1$. Giải thích vì sao đồ thị các đỉnh và các đoạn thẳng của nó liên thông.
:::
