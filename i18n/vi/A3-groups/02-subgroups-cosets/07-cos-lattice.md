---
title: Dàn các nhóm con
source: content/A3-groups/02-subgroups-cosets/07-cos-lattice.md
source_hash: "c167b3e3"
translator: agent
reviewed_by: ""
---

Các nhóm con của một nhóm được sắp thứ tự theo quan hệ bao hàm, và một hình vẽ của thứ tự đó cho thấy ngay nhiều điều về cấu trúc của nhóm. @fig:cos-opening vẽ các nhóm con của $D_4$ theo cách này, và @fig:cos-lattice-z12 vẽ các nhóm con của $\mathbb{Z}/12$. Mục này đặt tên cho hình vẽ đó, tính nó bằng một chương trình, và đếm số phần tử của một tích $HK$ của hai nhóm con.

## Biểu đồ Hasse của các nhóm con

::: definition def:cos-subgroup-lattice (Dàn các nhóm con)
**Dàn các nhóm con** của một nhóm $G$ là tập mọi nhóm con của $G$, được sắp thứ tự bộ phận theo quan hệ bao hàm. Hình vẽ của nó là biểu đồ Hasse của thứ tự này (@def:hasse-diagram): một nút cho mỗi nhóm con, và một đoạn thẳng đi lên từ $H$ tới $K$ khi $H < K$ và không có nhóm con nào nằm thực sự giữa chúng.
:::

::: lean def:cos-subgroup-lattice
:::

Hai nhóm con $H$ và $K$ có một cận dưới chung lớn nhất trong thứ tự này, đó là giao $H \cap K$ (@prop:cos-intersection), và một cận trên chung nhỏ nhất, đó là nhóm con $\langle H \cup K \rangle$ sinh bởi cả hai. Một thứ tự bộ phận trong đó hai phần tử bất kỳ đều có các cận như vậy được gọi là một dàn, điều này giải thích cái tên. Ta vẽ các nhóm con cùng cấp trên cùng một tầng, nên biểu đồ cũng cho thấy định lý Lagrange: mỗi tầng là một ước của $|G|$.

::: example ex:cos-lattices (Bốn dàn)
1. Trong $\mathbb{Z}/12$, dàn này là dàn các ước của 12, theo @thm:cos-cyclic-subgroups (@fig:cos-lattice-z12). Cận dưới đúng của $\langle 4 \rangle$ và $\langle 6 \rangle$ là $\langle 0 \rangle$, và cận trên đúng của chúng là $\langle 2 \rangle$: cận dưới đúng của hai ước là ước chung lớn nhất của chúng, và cận trên đúng là bội chung nhỏ nhất.
2. $S_3$ có sáu nhóm con: $\{e\}$, ba nhóm con $\langle (1\ 2) \rangle$, $\langle (1\ 3) \rangle$, $\langle (2\ 3) \rangle$ cấp 2, nhóm các phép quay $\langle (1\ 2\ 3) \rangle$ cấp 3, và $S_3$. Hai nhóm con cấp 2 khác nhau bất kỳ sinh ra $S_3$.
3. $D_4$ có mười nhóm con, được vẽ trong @fig:cos-opening: năm nhóm con cấp 2, ba nhóm con cấp 4, nhóm tầm thường và $D_4$.
4. $Q_8$ có sáu nhóm con (@fig:cos-q8-lattice). Phần tử cấp 2 duy nhất của nó là $-1$, nên $\{1, -1\}$ là nhóm con cấp 2 duy nhất của nó. Mỗi nhóm $\langle i \rangle$, $\langle j \rangle$, $\langle k \rangle$ có cấp 4 và chứa $-1$.
:::

::: figure fig:cos-q8-lattice {fig=a3-cos-q8-lattice width=0.6}
Sáu nhóm con của nhóm quaternion $Q_8$. Mọi nhóm con khác $\{1\}$ đều chứa $-1$.
:::

Dàn của $D_4$ và của $Q_8$ khác nhau, mặc dù cả hai nhóm đều có cấp 8 và không nhóm nào abel. Một đẳng cấu biến nhóm con thành nhóm con và giữ nguyên quan hệ bao hàm, nên các nhóm đẳng cấu có dàn cùng hình dạng. Dàn là thêm một bất biến theo nghĩa của Chương 1.

## Tính mọi nhóm con

Với một nhóm nhỏ, một chương trình có thể liệt kê mọi nhóm con. Mỗi nhóm con $K$ được sinh bởi hữu hạn phần tử $g_1, \dots, g_m$, và ta đến được nó dọc theo dãy
$$ \{e\} \le \langle g_1 \rangle \le \langle g_1, g_2 \rangle \le \dots \le \langle g_1, \dots, g_m \rangle = K , $$
trong đó mỗi bước thêm một phần tử. Vậy ta bắt đầu từ $\{e\}$, và từ mỗi nhóm con $H$ đã tìm được, ta lập $\langle H \cup \{g\} \rangle$ với mọi $g$ nằm ngoài $H$, theo @alg:cos-closure.

::: algorithm alg:cos-all-subgroups (Mọi nhóm con của một nhóm hữu hạn)
1. đặt $\{e\}$ vào một danh sách $L$
2. với mỗi nhóm con $H$ của $L$, theo thứ tự
3. | với mỗi phần tử $g$ của $G$ không thuộc $H$
4. | | tính $K = \langle H \cup \{g\} \rangle$ theo @alg:cos-closure
5. | | nếu $K$ chưa có trong $L$, thêm nó vào cuối $L$
6. trả về $L$
:::

```go file=examples/A3/subgroups/subgroups.go region=all
seen := map[string]bool{"0": true}
subs := [][]int{{0}}
for next := 0; next < len(subs); next++ {
    h := subs[next]
    for g := 0; g < n; g++ {
        if slices.Contains(h, g) {
            continue
        }
        k := Generated(t, append(slices.Clone(h), g))
        if !seen[Key(k)] {
            seen[Key(k)] = true
            subs = append(subs, k)
        }
    }
}
```

Gói này gọi tên một nhóm con bằng danh sách đã sắp xếp các phần tử của nó, nên hai phép tính bao đóng cho cùng một tập chỉ được đếm một lần. Các phép thử của gói kiểm tra các số đếm sau:

| Nhóm | Cấp | Số nhóm con | Cấp của các nhóm con |
| --- | --- | --- | --- |
| $\mathbb{Z}/12$ | 12 | 6 | 1, 2, 3, 4, 6, 12 |
| $S_3$ | 6 | 6 | 1, 2, 2, 2, 3, 6 |
| $D_4$ | 8 | 10 | 1, năm nhóm cấp 2, ba nhóm cấp 4, 8 |
| $Q_8$ | 8 | 6 | 1, 2, 4, 4, 4, 8 |
| $A_4$ | 12 | 10 | 1, ba nhóm cấp 2, bốn nhóm cấp 3, 4, 12 |

Phương pháp này chậm với các nhóm lớn, vì nó tính một bao đóng cho mỗi cặp gồm một nhóm con và một phần tử. Với các nhóm có cấp tới vài trăm thì nó nhanh. @exr:cos-subgroups-s4 chạy nó trên $S_4$.

## Tích của hai nhóm con

Với các nhóm con $H$ và $K$ của $G$, đặt $HK = \{hk : h \in H, k \in K\}$.

::: proposition prop:cos-product-formula (Công thức tích)
Cho $H$ và $K$ là các nhóm con hữu hạn của một nhóm. Khi đó
$$ |HK| = \frac{|H| \, |K|}{|H \cap K|} . $$ {#eq:cos-product-formula}
:::

::: proof
Tập $HK$ là hợp của các lớp kề trái $hK$ với $h$ thuộc $H$. Mỗi lớp kề đó có $|K|$ phần tử, và hai lớp kề bất kỳ trong số đó hoặc bằng nhau hoặc rời nhau. Với $h$, $h'$ thuộc $H$, ta có $hK = h'K$ khi và chỉ khi $h^{-1}h' \in K$, theo @prop:cos-cosets-partition. Vì $h^{-1}h'$ luôn nằm trong $H$, điều này xảy ra khi và chỉ khi $h^{-1}h' \in H \cap K$, tức là khi $h$ và $h'$ nằm trong cùng một lớp kề trái của $H \cap K$ trong $H$. Vậy số các lớp kề $hK$ khác nhau là $[H : H \cap K] = |H|/|H \cap K|$, và $|HK| = |K| \cdot |H|/|H \cap K|$.
:::

Tập $HK$ không nhất thiết là một nhóm con. Trong $S_3$ cho $H = \langle (1\ 2) \rangle$ và $K = \langle (1\ 3) \rangle$. Khi đó $H \cap K = \{e\}$, và công thức cho $|HK| = 2 \cdot 2/1 = 4$. Thật vậy $HK = \{e, (1\ 2), (1\ 3), (1\ 3\ 2)\}$. Vì 4 không chia hết 6, $HK$ không phải là một nhóm con. Công thức cũng cho một cận nhanh: hai nhóm con cấp 4 trong một nhóm cấp 8 giao nhau tại ít nhất $4 \cdot 4/8 = 2$ phần tử, như ba nhóm con cấp 4 của $D_4$.

::: check chk:cos-lattice
1. Hãy vẽ dàn các nhóm con của $\mathbb{Z}/8$ và của $V_4$.
2. Trong $D_4$, cận trên đúng của $\langle s \rangle$ và $\langle r^2 s \rangle$ là gì? Của $\langle s \rangle$ và $\langle rs \rangle$ thì sao?
3. Trong $\mathbb{Z}/12$, hãy tìm $|H + K|$ với $H = \langle 4 \rangle$ và $K = \langle 6 \rangle$ bằng công thức tích, và liệt kê $H + K$.
:::
