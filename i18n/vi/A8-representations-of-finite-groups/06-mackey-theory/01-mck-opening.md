---
title: "Lớp kép"
source: content/A8-representations-of-finite-groups/06-mackey-theory/01-mck-opening.md
source_hash: "06e57239"
translator: agent
reviewed_by: ""
---

Một lớp kề trái $gK$ là một quỹ đạo của tác động từ bên phải của $K$ lên $G$. Nếu đồng thời một nhóm con thứ hai $H$ tác động từ bên trái, thì các quỹ đạo trở nên lớn hơn, và chúng là các lớp kép của mục này. Chúng đánh chỉ số các số hạng của mọi công thức trong chương này.

Trong suốt chương, $G$ là một nhóm hữu hạn, $H$ và $K$ là các nhóm con, và các biểu diễn là trên $\mathbb{C}$ và hữu hạn chiều.

## Định nghĩa và cỡ

::: definition def:mck-double-coset (Lớp kép)
Cho $H$ và $K$ là các nhóm con của $G$, và cho $g \in G$. **Lớp kép** của $g$ là tập
$$ HgK = \{hgk : h \in H, \ k \in K\}. $$
Tập tất cả các lớp kép được viết là $H \backslash G / K$.
:::

::: lean def:mck-double-coset
:::

Nhóm $H \times K$ tác động lên $G$ bởi $(h, k) \cdot g = hgk^{-1}$, và quỹ đạo của $g$ là $HgK$. Vậy hai lớp kép hoặc bằng nhau hoặc rời nhau, và $G$ là hợp rời của chúng. Một tập $S \subseteq G$ gặp mỗi lớp kép đúng một lần là một hệ đại diện, và $G = \bigsqcup_{s \in S} HsK$. Nếu $H = 1$, các lớp kép là các lớp kề trái $gK$. Nếu $K = 1$, chúng là các lớp kề phải $Hg$.

Một lớp kép là hợp của các lớp kề trái của $K$: $HgK = \bigcup_{h \in H} hgK$. Các lớp kề trái này tạo thành quỹ đạo của $gK$ khi $H$ tác động lên $G/K$ từ bên trái. Vậy các lớp kép $H \backslash G/K$ tương ứng với các quỹ đạo của $H$ trên $G/K$, và theo cách tương tự, với các quỹ đạo của $K$ trên $H \backslash G$ theo tác động từ bên phải.

::: proposition prop:mck-double-coset-size (Cỡ của một lớp kép) {lean="none: Mathlib chưa có công thức cho số phần tử của một lớp kép, và chứng minh được để lại cho một lượt sau"}
Với $g \in G$,
$$ |HgK| = \frac{|H|\,|K|}{|H \cap gKg^{-1}|}. $$
:::

::: proof
Cho $H$ tác động lên các lớp kề trái của $K$ bởi $h \cdot xK = hxK$. Lớp kép $HgK$ là hợp của các lớp kề trong quỹ đạo của $gK$. Một phần tử $h \in H$ giữ cố định $gK$ đúng khi $g^{-1}hg \in K$, tức là khi $h \in gKg^{-1}$. Vậy nhóm con ổn định của $gK$ là $H \cap gKg^{-1}$, và theo định lý quỹ đạo và nhóm con ổn định (A3, @thm:act-orbit-stabilizer), quỹ đạo có $|H|/|H \cap gKg^{-1}|$ lớp kề. Mỗi lớp kề có $|K|$ phần tử, và các lớp kề khác nhau thì rời nhau.
:::

Vậy các lớp kép của $H$ và $K$ có thể có cỡ khác nhau, khác với các lớp kề của một nhóm con. Mỗi cỡ nằm giữa $\max(|H|, |K|)$ và $|H|\,|K|$. Cỡ $|H|\,|K|$ xảy ra khi $H$ giao $gKg^{-1}$ chỉ tại $1$.

## Hai ví dụ

Trong $S_3$ với $H = K = \{1, (1\ 2)\}$, lớp kép của $1$ là $H$, có cỡ $2$. Với $g = (1\ 3)$, liên hợp $gHg^{-1} = \{1, (2\ 3)\}$ giao $H$ chỉ tại $1$. Vậy $|H(1\ 3)H| = 2 \cdot 2/1 = 4$, và $2 + 4 = 6$ phủ hết $S_3$. Đây là cách chia của @fig:mck-opening.

Trong $S_4$, cho $H = K = Y = \langle (1\ 2), (3\ 4) \rangle$, nhóm con Young $S_2 \times S_2$ cấp $4$. Lấy $1$, $(2\ 3)$ và $(1\ 3)(2\ 4)$. Phần tử $(1\ 3)(2\ 4)$ đổi chỗ $\{1, 2\}$ và $\{3, 4\}$, nên nó chuẩn hóa $Y$, và $Y(1\ 3)(2\ 4)Y$ có $4 \cdot 4/4 = 4$ phần tử. Liên hợp $(2\ 3)Y(2\ 3) = \langle (1\ 3), (2\ 4) \rangle$ giao $Y$ chỉ tại $1$, nên $Y(2\ 3)Y$ có $16$ phần tử. Vì $4 + 16 + 4 = 24$, đây là tất cả các lớp kép (@fig:mck-double-cosets).

::: figure fig:mck-double-cosets {fig=a8-mck-double-cosets width=0.95}
$24$ phần tử của $S_4$ trong một lưới $6 \times 6$ ô, với các hàng là các lớp kề trái $gY$ và các cột là các lớp kề phải $Yg$ của $Y = \langle (1\ 2), (3\ 4) \rangle$. Mỗi ô chứa các phần tử nằm trong cả hai lớp kề. Lớp kép $Y$ là một ô có $4$ phần tử, và $Y(1\ 3)(2\ 4)Y$ cũng vậy. Lớp kép $Y(2\ 3)Y$ là một khối $16$ ô, mỗi ô có một phần tử.
:::

Các lớp kề trái của $Y$ tương ứng với $6$ cặp $\{i, j\} \subseteq \{1, 2, 3, 4\}$, qua $gY \mapsto \{g(1), g(2)\}$. Ba quỹ đạo của $Y$ trên các cặp này là $\{\{1, 2\}\}$, $\{\{3, 4\}\}$ và bốn cặp có một điểm trong mỗi nửa. Vậy số $3$ cũng suy ra được từ các quỹ đạo.

## Tính các lớp kép

Gói `examples/A8/mackey` liệt kê các lớp kép bằng bảng nhân của `examples/A8/fingroup` từ Chương 1.

::: algorithm alg:mck-double-cosets (Các lớp kép)
Đầu vào: một nhóm $G$ cùng bảng nhân của nó, và các nhóm con $H$ và $K$ dưới dạng danh sách phần tử. Đầu ra: các lớp kép $HgK$.

1. Chưa đánh dấu phần tử nào của $G$ là đã gặp.
2. Với mỗi $g \in G$ chưa gặp, lập các tích $hgk$ với $h \in H$ và $k \in K$. Đánh dấu chúng là đã gặp, và ghi lại các tích mới thành một lớp kép.
3. Trả về danh sách các lớp kép đã ghi lại.
:::

```go file=examples/A8/mackey/mackey.go region=double-cosets
seen := make([]bool, len(G.Elems))
var out [][]int
for g := range G.Elems {
    if seen[g] {
        continue
    }
    var dc []int
    for _, h := range H {
        for _, k := range K {
            x := G.Table[G.Table[h][g]][k]
            if !seen[x] {
                seen[x] = true
                dc = append(dc, x)
            }
        }
    }
    out = append(out, dc)
}
return out
```

Chi phí là $|H|\,|K|$ bước cho mỗi lớp kép, nên tổng cộng là $|H|\,|K|\,|H \backslash G/K|$. Các phép kiểm thử tìm được các cỡ $2, 4$ trong $S_3$ và $4, 16, 4$ trong $S_4$, và kiểm tra @prop:mck-double-coset-size cho từng lớp kép.

::: check chk:mck-opening
1. Tìm các lớp kép của $C_3 = \langle (1\ 2\ 3) \rangle$ trong $S_3$, với $H = K = C_3$. Vì sao chúng là các lớp kề?
2. Cho $H = S_3$ là nhóm con giữ cố định điểm $4$ trong $S_4$, và $K = Y$. Mỗi lớp kép $HgY$ có bao nhiêu phần tử?
3. Chứng minh rằng $|H \backslash G / K| = 1$ đúng khi $G = HK$.
:::
