---
title: Bảng các nhóm
source: content/A3-groups/12-small-groups/06-cls-table.md
source_hash: "8d89cd82"
translator: agent
reviewed_by: ""
---

Các mục tới đây đã tìm ra mọi nhóm cấp không quá 15. Mục này gom chúng vào một bảng và biến bảng thành một phương pháp: cho một nhóm cấp không quá 15, bạn tính phân bố của nó và đọc ra tên của nó. Chẳng hạn, $U(20)$ có tám phần tử $1, 3, 7, 9, 11, 13, 17, 19$. Bình phương theo môđun 20 cho $9^2 = 11^2 = 19^2 = 1$, còn $3^2 = 7^2 = 13^2 = 17^2 = 9$. Vậy phân bố là $1{:}1 \ 2{:}3 \ 4{:}4$, và $U(20) \cong \mathbb{Z}/4 \times \mathbb{Z}/2$.

## 28 nhóm

::: theorem thm:cls-table (Các nhóm cấp không quá 15)
Sai khác đẳng cấu, có đúng 28 nhóm cấp không quá 15, được liệt kê trong bảng dưới đây. Mọi nhóm cấp $n \leq 15$ đều đẳng cấu với đúng một nhóm cấp $n$ trong bảng.
:::

::: proof
Với $n = 1$ có một nhóm. Với $n = 2, 3, 5, 7, 11, 13$ dùng @prop:cls-prime, với $n = 4, 9$ dùng @prop:cls-p-squared, với $n = 6, 10, 14$ dùng @prop:cls-2p, và với $n = 15$ dùng @thm:cls-pq. Với $n = 8$ dùng @thm:cls-order-eight, và với $n = 12$ dùng @thm:cls-order-twelve. Các kết quả này cho $1 + 6 + 2 \cdot 2 + 3 \cdot 2 + 1 + 5 + 5 = 28$ nhóm.
:::

| $n$ | nhóm | phân bố cấp | tâm | nhóm con | tên khác |
| --- | --- | --- | --- | --- | --- |
| 1 | $\mathbb{Z}/1$ | $1{:}1$ | 1 | 1 | nhóm tầm thường |
| 2 | $\mathbb{Z}/2$ | $1{:}1 \ 2{:}1$ | 2 | 2 | $S_2$, $\{\pm 1\}$ |
| 3 | $\mathbb{Z}/3$ | $1{:}1 \ 3{:}2$ | 3 | 2 | các phép quay của tam giác |
| 4 | $\mathbb{Z}/4$ | $1{:}1 \ 2{:}1 \ 4{:}2$ | 4 | 3 | các phép quay của hình vuông, $U(5)$ |
| 4 | $\mathbb{Z}/2 \times \mathbb{Z}/2$ | $1{:}1 \ 2{:}3$ | 4 | 5 | các phép đối xứng của hình chữ nhật, $U(8)$ |
| 5 | $\mathbb{Z}/5$ | $1{:}1 \ 5{:}4$ | 5 | 2 | các phép quay của ngũ giác |
| 6 | $\mathbb{Z}/6$ | $1{:}1 \ 2{:}1 \ 3{:}2 \ 6{:}2$ | 6 | 4 | $U(7)$, $U(9)$ |
| 6 | $D_3$ | $1{:}1 \ 2{:}3 \ 3{:}2$ | 1 | 6 | $S_3$, các phép đối xứng của tam giác |
| 7 | $\mathbb{Z}/7$ | $1{:}1 \ 7{:}6$ | 7 | 2 | các phép quay của đa giác 7 cạnh |
| 8 | $\mathbb{Z}/8$ | $1{:}1 \ 2{:}1 \ 4{:}2 \ 8{:}4$ | 8 | 4 | các phép quay của bát giác |
| 8 | $\mathbb{Z}/4 \times \mathbb{Z}/2$ | $1{:}1 \ 2{:}3 \ 4{:}4$ | 8 | 8 | $U(20)$ |
| 8 | $(\mathbb{Z}/2)^3$ | $1{:}1 \ 2{:}7$ | 8 | 16 | $U(24)$, không gian vectơ $\mathbb{F}_2^3$ |
| 8 | $D_4$ | $1{:}1 \ 2{:}5 \ 4{:}2$ | 2 | 10 | các phép đối xứng của hình vuông |
| 8 | $Q_8$ | $1{:}1 \ 2{:}1 \ 4{:}6$ | 2 | 6 | các quaternion đơn vị |
| 9 | $\mathbb{Z}/9$ | $1{:}1 \ 3{:}2 \ 9{:}6$ | 9 | 3 | các phép quay của đa giác 9 cạnh |
| 9 | $\mathbb{Z}/3 \times \mathbb{Z}/3$ | $1{:}1 \ 3{:}8$ | 9 | 6 | không gian vectơ $\mathbb{F}_3^2$ |
| 10 | $\mathbb{Z}/10$ | $1{:}1 \ 2{:}1 \ 5{:}4 \ 10{:}4$ | 10 | 4 | $U(11)$ |
| 10 | $D_5$ | $1{:}1 \ 2{:}5 \ 5{:}4$ | 1 | 8 | các phép đối xứng của ngũ giác |
| 11 | $\mathbb{Z}/11$ | $1{:}1 \ 11{:}10$ | 11 | 2 | các phép quay của đa giác 11 cạnh |
| 12 | $\mathbb{Z}/12$ | $1{:}1 \ 2{:}1 \ 3{:}2 \ 4{:}2 \ 6{:}2 \ 12{:}4$ | 12 | 6 | $U(13)$ |
| 12 | $\mathbb{Z}/2 \times \mathbb{Z}/6$ | $1{:}1 \ 2{:}3 \ 3{:}2 \ 6{:}6$ | 12 | 10 | $U(21)$ |
| 12 | $A_4$ | $1{:}1 \ 2{:}3 \ 3{:}8$ | 1 | 10 | các phép quay của tứ diện |
| 12 | $D_6$ | $1{:}1 \ 2{:}7 \ 3{:}2 \ 6{:}2$ | 2 | 16 | các phép đối xứng của lục giác, $S_3 \times \mathbb{Z}/2$ |
| 12 | $\mathrm{Dic}_3$ | $1{:}1 \ 2{:}1 \ 3{:}2 \ 4{:}6 \ 6{:}2$ | 2 | 8 | $\mathbb{Z}/3 \rtimes \mathbb{Z}/4$ |
| 13 | $\mathbb{Z}/13$ | $1{:}1 \ 13{:}12$ | 13 | 2 | các phép quay của đa giác 13 cạnh |
| 14 | $\mathbb{Z}/14$ | $1{:}1 \ 2{:}1 \ 7{:}6 \ 14{:}6$ | 14 | 4 | các phép quay của đa giác 14 cạnh |
| 14 | $D_7$ | $1{:}1 \ 2{:}7 \ 7{:}6$ | 1 | 10 | các phép đối xứng của đa giác 7 cạnh |
| 15 | $\mathbb{Z}/15$ | $1{:}1 \ 3{:}2 \ 5{:}4 \ 15{:}8$ | 15 | 4 | các phép quay của đa giác 15 cạnh |

Các cột cho phân bố cấp, số phần tử của tâm, và số nhóm con. Chương trình của @exr:cls-compute dựng cả 28 nhóm và kiểm tra mọi ô. Mỗi cột là một bất biến đẳng cấu, và riêng cột phân bố đã tách được các nhóm cùng cấp mà không cần các cột khác.

::: proposition prop:cls-profiles-differ (Phân bố quyết định)
Hai nhóm cùng cấp $n \leq 15$ đẳng cấu đúng khi chúng có cùng phân bố cấp.
:::

::: proof
Các nhóm đẳng cấu có cùng phân bố (@prop:grp-isomorphism-invariants). Ngược lại, cho $G$ và $H$ có cấp $n \leq 15$ và cùng phân bố. Theo @thm:cls-table, $G$ đẳng cấu với một nhóm $G'$ cấp $n$ trong bảng, và $H$ đẳng cấu với một nhóm $H'$. Khi đó $G'$ và $H'$ có cùng phân bố. Trong bảng các nhóm cùng cấp có phân bố khác nhau, nên $G' = H'$, và $G \cong H$.
:::

## Gọi tên một nhóm

Mệnh đề biến bảng thành một phương pháp. Với các cấp chỉ có một nhóm thì không phải làm gì. Với các cấp 4 và 9, tìm một phần tử cấp $n$. Với các cấp 6, 10 và 14, đếm các phần tử cấp 2: có 1 phần tử trong $\mathbb{Z}/2p$ và có $p$ phần tử trong $D_p$. Với các cấp 8 và 12, @fig:cls-decision đặt nhiều nhất hai câu hỏi.

::: figure fig:cls-decision {fig=a3-cls-decision width=0.95}
Gọi tên một nhóm cấp 8 hoặc 12 từ phân bố của nó. Bắt đầu với số $n_2$ các phần tử cấp 2. (a) Với cấp 8, $n_2 = 3, 5, 7$ cho ngay tên nhóm, và $n_2 = 1$ cần thêm một câu hỏi. (b) Với cấp 12, $n_2 = 7$ cho $D_6$; $n_2 = 1$ và $n_2 = 3$ cần thêm một câu hỏi, về một phần tử cấp 12 hoặc về số $n_3$ các phần tử cấp 3.
:::

Chẳng hạn, các phép quay của một lăng trụ lục giác đều tạo thành một nhóm cấp 12: sáu phép quay quanh trục, và sáu phép quay nửa vòng quanh các trục nằm trong mặt phẳng giữa. Các phép quay nửa vòng và phép quay $180^\circ$ quanh trục có cấp 2, nên $n_2 = 7$, và nhóm là $D_6$.

## Kiểm tra đẳng cấu bằng chương trình

Phân bố giải quyết mọi câu hỏi tới cấp 15, nhưng một chương trình kiểm tra trực tiếp sự đẳng cấu dùng được cho hai nhóm nhỏ bất kỳ. Một đẳng cấu $f$ từ $S$ vào $T$ được xác định bởi ảnh của các phần tử sinh $g_1, \dots, g_k$ của $S$, và mỗi $f(g_i)$ phải có cùng cấp với $g_i$. Vậy một chương trình có thể thử mọi lựa chọn ảnh có cấp đúng. Với mỗi lựa chọn, nó dựng ánh xạ duy nhất có thể có, rồi kiểm tra ánh xạ đó.

::: algorithm alg:cls-isomorphic (Đẳng cấu của các nhóm nhỏ)
Đầu vào: bảng nhân của hai nhóm hữu hạn $S$ và $T$. Đầu ra: một đẳng cấu $S \to T$, hoặc câu trả lời rằng không có đẳng cấu nào.

1. Nếu $|S| \neq |T|$, thì không có đẳng cấu nào. Nếu không, chọn các phần tử sinh $g_1, \dots, g_k$ của $S$.
2. Với mỗi danh sách $h_1, \dots, h_k$ các phần tử của $T$ sao cho $h_i$ có cấp của $g_i$, thực hiện bước 3. Nếu không có danh sách nào thành công, thì không có đẳng cấu.
3. Đặt $f(e) = e$. Đi qua $S$ bắt đầu từ $e$: khi đã biết $f(x)$, đặt $f(x g_i) = f(x) h_i$ với mỗi $i$. Nếu một phần tử nhận hai ảnh khác nhau, hoặc hai phần tử nhận cùng một ảnh, thì danh sách thất bại. Nếu không, $f$ là một đẳng cấu.
:::

Bước đi qua nhóm ở bước 3 là phần cốt lõi của chương trình. Nó thăm mỗi phần tử một lần và kiểm tra mỗi mũi tên của đồ thị Cayley một lần.

```go file=examples/A3/smallgroups/smallgroups.go region=extend
for len(queue) > 0 {
    x := queue[0]
    queue = queue[1:]
    for i, g := range gens {
        y, fy := s[x][g], t[f[x]][img[i]]
        switch {
        case f[y] == fy:
        case f[y] >= 0 || used[fy]:
            return nil
        default:
            f[y], used[fy] = fy, true
            queue = append(queue, y)
        }
    }
}
```

Nếu bước đi kết thúc mà không thất bại, thì $f(x g_i) = f(x) f(g_i)$ với mọi $x$ và mọi $i$. Viết $y$ thành một tích các phần tử sinh cho $f(x y) = f(x) f(y)$, nên $f$ là một đồng cấu, và nó là đơn ánh giữa hai tập cùng kích thước. Việc tìm kiếm trên các danh sách là một vòng lặp quay lui.

```go file=examples/A3/smallgroups/smallgroups.go region=search
var try func(i int) []int
try = func(i int) []int {
    if i == len(gens) {
        return extend(s, t, gens, img)
    }
    for b := range t {
        if ElementOrder(t, b) == ElementOrder(s, gens[i]) {
            img[i] = b
            if f := try(i + 1); f != nil {
                return f
            }
        }
    }
    return nil
}
```

Mọi nhóm trong bảng có nhiều nhất ba phần tử sinh trong danh sách mà chương trình chọn, nên có nhiều nhất $15^3$ danh sách, và phép kiểm tra chạy nhanh. Các phép thử của gói dựng 28 nhóm, kiểm tra bảng, và kiểm tra rằng không có hai nhóm nào đẳng cấu.

::: check chk:cls-table
1. Gọi tên nhóm cấp 10 có năm phần tử cấp 2.
2. Một nhóm cấp 12 có đúng một phần tử cấp 2 và không có phần tử cấp 12. Gọi tên nó.
3. Những nhóm nào cấp lớn hơn 1 trong bảng ở @sec:cls-table có tâm chỉ gồm một phần tử?
:::
