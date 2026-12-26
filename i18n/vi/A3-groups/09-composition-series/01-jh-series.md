---
title: Cắt một nhóm thành các mảnh
source: content/A3-groups/09-composition-series/01-jh-series.md
source_hash: "dc1134af"
translator: agent
reviewed_by: ""
---

Một số nguyên dương được cắt thành các số nguyên tố, và một số nguyên tố không cắt tiếp được nữa. Một nhóm hữu hạn được cắt thành các mảnh theo cách tương tự. Lấy $G = \mathbb{Z}/12$. Nhóm con $\langle 2 \rangle = \{0, 2, 4, 6, 8, 10\}$ có chỉ số 2, và bên trong nó $\langle 4 \rangle = \{0, 4, 8\}$ lại có chỉ số 2. Điều này cho một chuỗi
$$ \mathbb{Z}/12 \supseteq \langle 2 \rangle \supseteq \langle 4 \rangle \supseteq \{0\} $$
với các nhóm thương $(\mathbb{Z}/12)/\langle 2 \rangle \cong \mathbb{Z}/2$, rồi $\langle 2 \rangle / \langle 4 \rangle \cong \mathbb{Z}/2$, rồi $\langle 4 \rangle / \{0\} \cong \mathbb{Z}/3$. Mọi nhóm con của một nhóm abel đều chuẩn tắc, nên mỗi nhóm thương là một nhóm. Chuỗi $\mathbb{Z}/12 \supseteq \langle 2 \rangle \supseteq \langle 6 \rangle \supseteq \{0\}$ cho các nhóm thương $\mathbb{Z}/2$, $\mathbb{Z}/3$, $\mathbb{Z}/2$, và chuỗi $\mathbb{Z}/12 \supseteq \langle 3 \rangle \supseteq \langle 6 \rangle \supseteq \{0\}$ cho $\mathbb{Z}/3$, $\mathbb{Z}/2$, $\mathbb{Z}/2$. Thứ tự của các mảnh thay đổi, còn các mảnh thì giữ nguyên. Chương này chứng minh rằng điều đó luôn xảy ra.

## Dãy á chuẩn tắc

::: definition def:jh-subnormal-series (Dãy á chuẩn tắc)
Một **dãy á chuẩn tắc** của một nhóm $G$ là một chuỗi các nhóm con
$$ G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_n = \{e\} $$
trong đó mỗi $G_{i+1}$ là một nhóm con chuẩn tắc của $G_i$. Số $n$ là độ dài của dãy.
:::

::: lean def:jh-subnormal-series
:::

::: definition def:jh-factors (Các nhân tử của một dãy)
Các nhân tử của dãy á chuẩn tắc của @def:jh-subnormal-series là các nhóm thương $G_0/G_1, G_1/G_2, \dots, G_{n-1}/G_n$.
:::

::: lean def:jh-factors
:::

Nhân tử cuối là $G_{n-1}/\{e\} \cong G_{n-1}$. Định nghĩa cho phép $G_i = G_{i+1}$, và khi đó nhân tử $G_i/G_{i+1}$ là tầm thường. Với một nhóm hữu hạn, định lý Lagrange (@thm:cos-lagrange) cho $|G_i| = |G_i/G_{i+1}| \cdot |G_{i+1}|$ với mỗi $i$, và do đó
$$ |G| = |G_0/G_1| \cdot |G_1/G_2| \cdots |G_{n-1}/G_n| . $$
Cấp của nhóm là tích các cấp của các nhân tử, như một số nguyên là tích các thừa số nguyên tố của nó.

Mỗi $G_{i+1}$ cần chuẩn tắc trong số hạng đứng trước nó, chứ không cần chuẩn tắc trong cả $G$. Trong $D_4$, chuỗi
$$ D_4 \supseteq \{e, r^2, s, r^2 s\} \supseteq \{e, s\} \supseteq \{e\} $$
là một dãy á chuẩn tắc: mỗi bước có chỉ số 2, và một nhóm con chỉ số 2 là chuẩn tắc (@prop:hom-index-two). Nhưng $\{e, s\}$ không chuẩn tắc trong $D_4$, vì $r s r^{-1} = r^2 s$. Đây là lý do của chữ “á chuẩn tắc”.

## Dãy hợp thành

Một số dãy có thể được làm dài thêm. Trong $\mathbb{Z}/12 \supseteq \langle 4 \rangle \supseteq \{0\}$, nhân tử thứ nhất là $\mathbb{Z}/4$, và nhóm con $\langle 2 \rangle$ chen được vào giữa $\mathbb{Z}/12$ và $\langle 4 \rangle$. Không nhóm con nào chen được vào một bước có nhân tử là một nhóm đơn (@def:alt-simple-group):

::: lemma lem:jh-maximal-simple (Các nhân tử đơn)
Cho $N$ là một nhóm con chuẩn tắc của $G$ với $N \neq G$. Nhóm thương $G/N$ là đơn khi và chỉ khi không có nhóm con chuẩn tắc $M$ nào của $G$ thỏa mãn $N \subsetneq M \subsetneq G$.
:::

::: proof
Theo định lý tương ứng (@thm:hom-correspondence), $M \mapsto M/N$ là một song ánh từ các nhóm con chuẩn tắc $M$ của $G$ chứa $N$ lên các nhóm con chuẩn tắc của $G/N$. Các nhóm con $N$ và $G$ đi tới $\{N\}$ và $G/N$, và $G/N \neq \{N\}$ vì $N \neq G$. Vậy $G/N$ không có nhóm con chuẩn tắc nào ngoài hai nhóm này khi và chỉ khi $G$ không có nhóm con chuẩn tắc nào nằm thực sự giữa $N$ và $G$.
:::

::: lean lem:jh-maximal-simple
:::

Một nhóm con chuẩn tắc $N \neq G$ có tính chất này là một nhóm con chuẩn tắc tối đại của $G$. Trong $\mathbb{Z}/12$, các nhóm con chuẩn tắc tối đại là $\langle 2 \rangle$ và $\langle 3 \rangle$, có chỉ số nguyên tố.

::: definition def:jh-composition-series (Dãy hợp thành)
Một **dãy hợp thành** của một nhóm $G$ là một dãy á chuẩn tắc mà mọi nhân tử của nó đều là nhóm đơn. Các nhân tử của nó là **các nhân tử hợp thành** của dãy.
:::

::: lean def:jh-composition-series
:::

Một nhóm đơn không tầm thường, nên các số hạng của một dãy hợp thành giảm thực sự. Theo @lem:jh-maximal-simple, mỗi $G_{i+1}$ là một nhóm con chuẩn tắc tối đại của $G_i$, và không thể chen nhóm con nào vào giữa hai số hạng. Ba chuỗi của $\mathbb{Z}/12$ ở đầu mục này là các dãy hợp thành, với các nhân tử có cấp nguyên tố. Chuỗi $\mathbb{Z}/12 \supseteq \langle 4 \rangle \supseteq \{0\}$ thì không. Một nhóm đơn $G$ có dãy hợp thành $G \supseteq \{e\}$ độ dài 1, và nhóm tầm thường có dãy hợp thành $\{e\}$ độ dài 0.

Trong một nhóm cyclic, các nhóm con là các $\langle g^{n/d} \rangle$, mỗi ước $d$ của cấp $n$ ứng với một nhóm con (@thm:cos-cyclic-subgroups), và chúng đều chuẩn tắc. Vậy một dãy hợp thành của $\mathbb{Z}/n$ là một đường đi xuống trong dàn các nhóm con của nó, giảm theo một chỉ số nguyên tố ở mỗi bước, như trong @fig:jh-z12-paths.

::: figure fig:jh-z12-paths {fig=a3-jh-z12-paths width=0.95}
Dàn các nhóm con của $\mathbb{Z}/12$, được vẽ như trong @fig:cos-lattice-z12, ba lần. Mỗi hình tô màu một đường đi từ $\mathbb{Z}/12$ xuống $\{0\}$ giảm theo một chỉ số nguyên tố ở mỗi bước, cùng với các nhân tử của nó. Ba đường đi này là ba dãy hợp thành của $\mathbb{Z}/12$.
:::

::: proposition prop:jh-existence (Dãy hợp thành tồn tại)
Mọi nhóm hữu hạn đều có một dãy hợp thành.
:::

::: proof
Ta dùng quy nạp theo $|G|$. Nếu $|G| = 1$, thì $G = \{e\}$ là một dãy hợp thành độ dài 0. Cho $|G| > 1$. Các nhóm con chuẩn tắc $N$ của $G$ với $N \neq G$ tạo thành một tập hữu hạn, và tập đó khác rỗng, vì nó chứa $\{e\}$. Chọn một $N$ như thế có cấp lớn nhất. Một nhóm con chuẩn tắc $M$ với $N \subsetneq M \subsetneq G$ sẽ có cấp lớn hơn $N$, nên không có nhóm như thế, và $G/N$ là đơn theo @lem:jh-maximal-simple. Vì $|N| < |G|$, giả thiết quy nạp cho một dãy hợp thành $N = N_0 \supseteq \dots \supseteq N_k = \{e\}$. Khi đó $G \supseteq N_0 \supseteq \dots \supseteq N_k$ là một dãy hợp thành của $G$.
:::

Nhóm $\mathbb{Z}$ là vô hạn, và nó không có dãy hợp thành (@prop:jh-z-no-series).

## Tìm một dãy hợp thành bằng máy tính

Chứng minh của @prop:jh-existence là một thuật toán. Với một nhóm được cho bởi bảng của nó, chương trình tìm các nhóm con bằng @alg:cos-all-subgroups, giữ lại các nhóm con chuẩn tắc, và đi xuống từng bước một.

::: algorithm alg:jh-maximal-normal (Các nhóm con chuẩn tắc tối đại)
Đầu vào: bảng của một nhóm hữu hạn $G$, danh sách các nhóm con của nó, và một nhóm con $K$. Đầu ra: các nhóm con chuẩn tắc tối đại của $K$.

1. Giữ lại các nhóm con $N$ của $G$ với $N \subseteq K$, $N \neq K$, và $x y x^{-1} \in N$ với mọi $x \in K$ và $y \in N$.
2. Trả về các $N$ được giữ lại mà không nằm trong nhóm con được giữ lại nào lớn hơn.
:::

Để có một dãy hợp thành của $G$, đặt $K = G$, và thay $K$ bằng một trong các nhóm con chuẩn tắc tối đại của nó cho tới khi $K = \{e\}$. Trong gói `series`, một nhóm con là một danh sách các phần tử đã sắp xếp, và hàm phụ `contains` kiểm tra quan hệ bao hàm.

```go file=examples/A3/series/series.go region=maximal
var normal [][]int
for _, n := range subs {
    if len(n) < len(k) && NormalIn(t, k, n) {
        normal = append(normal, n)
    }
}
var maximal [][]int
for _, n := range normal {
    top := true
    for _, m := range normal {
        if len(m) > len(n) && contains(m, n) {
            top = false
            break
        }
    }
    if top {
        maximal = append(maximal, n)
    }
}
```

Các bài kiểm thử trong `examples/A3/series/` chạy chương trình trên $\mathbb{Z}/12$, $\mathbb{Z}/60$, $\mathbb{Z}/24$, $S_4$, $D_6$, $Q_8$ và $A_5$. Chúng cũng liệt kê mọi dãy hợp thành: 3 cho $\mathbb{Z}/12$, 12 cho $\mathbb{Z}/60$, 3 cho $S_4$, 4 cho $D_6$ và 1 cho $A_5$. Trong mỗi nhóm, mọi dãy đều có cùng các cấp nhân tử. Mục tiếp theo chứng minh rằng điều này đúng trong mọi nhóm hữu hạn.

::: check chk:jh-series
1. Viết ra một dãy hợp thành của $\mathbb{Z}/30$ và các nhân tử của nó.
2. $D_4 \supseteq \langle r \rangle \supseteq \{e\}$ có phải là một dãy hợp thành không? Nếu không, hãy chen thêm một nhóm con vào nó.
3. Tìm mọi dãy hợp thành của $S_3$.
:::
