---
title: "Tính toán"
source: content/D7-extremal-combinatorics/03-bipartite-turan/09-zara-computing.md
source_hash: "542b2433"
translator: agent
reviewed_by: ""
---

Một phép tìm kiếm bằng máy tính có thể tìm ra các giá trị nhỏ của $z(n, n; 2, 2)$ trong @fig:zara-reiman. Có $2^{64}$ ma trận gồm các số 0 và 1 có 8 hàng và 8 cột, nên phép tìm kiếm cần hai ý tưởng: dùng tính đối xứng, và dừng sớm.

## Phép tìm kiếm

*Tính đối xứng.* Một thứ tự mới của các hàng hoặc của các cột không thay đổi gì. Vậy ta có thể giả sử rằng số các số 1 trong các hàng không tăng khi đi từ trên xuống dưới. Các cột bằng nhau trong mọi hàng đã có tạo thành một lớp, và ta có thể đổi chỗ các cột bên trong một lớp. Vậy ta có thể giả sử rằng hàng tiếp theo có các số 1 nằm ở đầu mỗi lớp. Khi đó hàng này cắt mỗi lớp thành nhiều nhất hai lớp nhỏ hơn.

*Một cận.* Giả sử vẫn còn thiếu $r$ hàng. Một hàng có $c$ số 1 dùng $\binom{c}{2}$ cặp cột, và không cặp nào được dùng hai lần. Gọi $P$ là số cặp mà chưa hàng nào dùng đến, và gọi $c$ là số các số 1 của hàng cuối cùng. Mỗi hàng còn thiếu có nhiều nhất $c$ số 1, và tổng các số $\binom{c_i}{2}$ của chúng không quá $P$. Ta tính giá trị lớn nhất có thể có của $\sum c_i$. Nếu giá trị này không đủ để vượt ma trận tốt nhất đã có, thì ta dừng.

Để tìm tổng lớn nhất này, bắt đầu với các hàng rỗng và thêm dần các số 1. Bước từ $c - 1$ đến $c$ số 1 trong một hàng tốn $c - 1$ cặp mới. Chi phí tăng theo $c$, nên tốt nhất là lấp mọi hàng đến cùng một độ cao, hết tầng này đến tầng khác. Các dòng sau đây làm việc này, trong đó `top` là $c$ và `pairs` là $P$.

```go file=examples/D7/zarankiewicz/zarankiewicz.go region=rest
sum := 0
for c := 1; c <= top; c++ {
    // a row with c-1 ones gets one more and uses c-1 new pairs of columns
    k := r
    if c > 1 && pairs/(c-1) < k {
        k = pairs / (c - 1)
    }
    sum += k
    pairs -= k * (c - 1)
    if k < r {
        break
    }
}
return sum
```

::: algorithm alg:zara-search (Ma trận tốt nhất không có hình chữ nhật)
Đầu vào: các số $m, n \ge 1$. Trạng thái là một danh sách các hàng, các lớp cột bằng nhau, số $P$ các cặp còn tự do và số các số 1. Lúc bắt đầu, ma trận tốt nhất là ma trận rỗng.

1. Nếu danh sách có $m$ hàng, ghi nó lại làm ma trận tốt nhất và quay lui.
2. Duyệt các hàng có chung nhiều nhất một cột chứa số 1 với mỗi hàng trước đó. Chỉ lấy các hàng có các số 1 nằm ở đầu các lớp, và có số các số 1 không quá số đó của hàng cuối cùng. Thực hiện bước 3 và bước 4 với mỗi hàng, rồi quay lui.
3. Tính cận cho các hàng vẫn còn thiếu sau hàng này.
4. Cộng số các số 1 đã có, số các số 1 của hàng này và cận. Nếu tổng này vượt ma trận tốt nhất, thêm hàng này, cắt các lớp, đi đến bước 1, và sau đó bỏ hàng này ra.
5. Trả về ma trận tốt nhất.
:::

Thuật toán này đúng. Hai giả thiết về thứ tự không làm mất ma trận nào, nếu không phân biệt các ma trận đối xứng với nhau. Một nhánh bị dừng không có ma trận tốt hơn. Thuật toán kết thúc vì có hữu hạn hàng. Bước chính trong Go là như sau.

```go file=examples/D7/zarankiewicz/zarankiewicz.go region=search
s.Nodes++
r := s.M - len(s.rows)
if r == 0 {
    s.Ones, s.Best = ones, append([]uint32(nil), s.rows...)
    return
}
s.eachRow(cut, func(row uint32, next []int) {
    c := bits.OnesCount32(row)
    p := pairs - c*(c-1)/2
    if c <= top && p >= 0 && ones+c+rest(r-1, p, c) > s.Ones {
        s.rows = append(s.rows, row)
        s.place(ones+c, c, p, next)
        s.rows = s.rows[:len(s.rows)-1]
    }
})
```

::: example ex:zara-search-run (Phép tìm kiếm tìm được gì)
Bảng cho các kết quả. Một nút là một lần gọi hàm `place`.

| $n$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $z(n, n; 2, 2)$ | 6 | 9 | 12 | 16 | 21 | 24 | 29 | 34 |
| cận của @thm:zara-reiman | 6 | 9 | 12 | 16 | 21 | 25 | 30 | 35 |
| số nút | 7 | 10 | 14 | 27 | 43 | 322 | 486 | 12297 |

Với $n = 7$, phép tìm kiếm tìm ra một mặt phẳng Fano, và cận cho thấy ngay rằng không có gì tốt hơn. Với $n = 8, 9, 10$, cận lớn hơn giá trị đúng 1 đơn vị, nên phép tìm kiếm còn phải bác bỏ một ma trận có 25, 30 và 35 số 1. Với $n = 8$, việc này chiếm phần lớn số nút, vì ma trận tốt nhất là nút 59. Với $n = 9$ và $n = 10$, phần lớn số nút đến trước ma trận tốt nhất, tức là nút 467 và nút 12292.
:::

Với $n$ lớn hơn, ta cần các cận tốt hơn và cách dùng tính đối xứng tốt hơn. Các giá trị đến $n = 21$ trong @fig:zara-reiman là công trình của nhiều tác giả, và họ còn dùng lý thuyết thiết kế [@oeisa072567].

## Đồ thị chuẩn, và đồ thị của các điểm và các đường thẳng

Đồ thị chuẩn không cần tìm kiếm. Đỉnh $(x + y \sqrt d, a)$ được gán số $(xp + y)(p - 1) + a - 1$, và chương trình thử mỗi cặp đỉnh.

```go file=examples/D7/zarankiewicz/zarankiewicz.go region=norm
for u := 0; u < g.N; u++ {
    A, a := u/(p-1), u%(p-1)+1
    for v := u + 1; v < g.N; v++ {
        B, b := v/(p-1), v%(p-1)+1
        x, y := A/p+B/p, A%p+B%p
        if Norm(x, y, d, p) == a*b%p {
            g.Join(u, v)
        }
    }
}
```

Để kiểm tra @thm:zara-norm-graph, ta lưu lân cận của mỗi đỉnh dưới dạng một hàng bit. Khi đó số đỉnh kề chung của ba đỉnh là một phép đếm bit.

```go file=examples/D7/zarankiewicz/zarankiewicz.go region=triples
both := make([]uint64, len(g.Adj[0]))
for u := 0; u < g.N; u++ {
    for v := u + 1; v < g.N; v++ {
        for i := range both {
            both[i] = g.Adj[u][i] & g.Adj[v][i]
        }
        for w := v + 1; w < g.N; w++ {
            c := 0
            for i, x := range both {
                c += bits.OnesCount64(x & g.Adj[w][i])
            }
            count[c]++
        }
    }
}
```

::: example ex:zara-triples (Các đỉnh kề chung của các bộ ba)
Với $p = 3$, có $\binom{18}{3} = 816$ bộ ba. Trong số đó, 232 bộ ba không có đỉnh kề chung, 328 bộ ba có một, và 256 bộ ba có hai. Ta có thể kiểm tra các số này bằng cách đếm các cặp gồm một đỉnh và ba đỉnh kề của nó. Theo @ex:zara-norm-three, số cặp là $8 \binom{7}{3} + 10 \binom{8}{3} = 280 + 560 = 840$, và ta cũng có $328 + 2 \cdot 256 = 840$. Với $p = 7$, có 4 192 244 bộ ba. Trong số đó, 1 337 252 bộ ba không có đỉnh kề chung, 676 848 bộ ba có một và 2 178 144 bộ ba có hai. Không bộ ba nào có ba đỉnh kề chung.
:::

Đồ thị $W_k(p)$ được dựng bằng cách đi dọc theo mỗi đường thẳng. Hàm `step` cộng vectơ $\gamma(z)$ vào một điểm.

```go file=examples/D7/zarankiewicz/zarankiewicz.go region=lines
next := q
for z := 0; z < p; z++ {
    seen := make([]bool, q)
    for start := 0; start < q; start++ {
        if seen[start] {
            continue
        }
        for x := start; !seen[x]; x = step(x, z, k, p) {
            seen[x] = true
            g.Join(x, next)
        }
        next++
    }
}
```

Các phép thử của gói tìm các chu trình trong những đồ thị này. Chúng không tìm thấy $C_4$, $C_6$ hay $C_{10}$ nào ở những nơi mà @thm:zara-wenger cấm, và tìm thấy một $C_8$ trong mọi trường hợp. Chúng cũng kiểm tra @lem:zara-ab-paths với mọi cách tô màu của mọi chu trình có một dây cung và có không quá 9 đỉnh.

::: check chk:zara-computing
1. Phép tìm kiếm với $n = 3$ đã đặt hàng 111. Các lớp cột là gì, và những hàng nào có thể đến tiếp theo?
2. Tính cận với $r = 2$ hàng còn thiếu, $c = 3$ và $P = 4$.
3. Chương trình thử bao nhiêu bộ ba với $p = 5$?
:::
