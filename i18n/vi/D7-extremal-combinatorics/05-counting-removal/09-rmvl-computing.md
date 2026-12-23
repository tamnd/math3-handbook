---
title: "Tính toán"
source: content/D7-extremal-combinatorics/05-counting-removal/09-rmvl-computing.md
source_hash: "14bd5da1"
translator: agent
reviewed_by: ""
---

Chưa có công thức nào được biết cho số $r_3(n)$. Với $n$ nhỏ, một phép tìm kiếm sẽ tìm ra nó. Phép tìm kiếm đơn giản nhất xem mọi tập trong số $2^n$ tập con của $\{1, \dots, n\}$, và nó còn dùng được đến khoảng $n = 30$. Các giá trị với $n$ nhỏ hơn giúp ta dừng sớm hơn.

Ta tính $r_3(1), r_3(2), \dots$ theo thứ tự này. Vì $r_3(m)$ là $r_3(m - 1)$ hoặc $r_3(m - 1) + 1$, với mỗi $m$ chỉ có một câu hỏi: có tập nào gồm $r_3(m - 1) + 1$ phần tử không? Một tập như vậy phải chứa $m$.

::: algorithm alg:rmvl-progression-free (Các tập lớn nhất không chứa cấp số cộng)
Đầu vào: một số nguyên $N \ge 1$. Đầu ra: các số $r_3(0), \dots, r_3(N)$ và một tập lớn nhất cho mỗi số.

1. đặt $r_3(0) = 0$
2. với $m = 1, \dots, N$: đặt $w = r_3(m - 1) + 1$ và gọi $\text{search}(\{m\}, m - 1)$. Nếu nó trả về một tập thì $r_3(m) = w$, nếu không thì $r_3(m) = w - 1$

Hàm $\text{search}(S, j)$ tìm một tập có $w$ phần tử gồm $S$ và một số số không vượt quá $j$:

1. nếu $\lvert S \rvert = w$, trả về $S$
2. nếu $\lvert S \rvert + r_3(j) < w$, không trả về tập nào
3. nếu không có $d > 0$ nào mà $j + d \in S$ và $j + 2d \in S$, và $\text{search}(S \cup \{j\}, j - 1)$ trả về một tập, trả về tập này
4. trả về kết quả của $\text{search}(S, j - 1)$
:::

Thuật toán là đúng. Các số được thêm vào theo thứ tự giảm dần, nên một số mới $j$ chỉ có thể là số hạng nhỏ nhất của một cấp số cộng, và bước 3 kiểm tra điều này. Các phần tử không vượt quá $j$ còn phải thêm vào không chứa cấp số cộng nào giữa chúng với nhau, nên có không quá $r_3(j)$ phần tử như vậy. Vậy bước 2 chỉ dừng một phép tìm kiếm không thể thành công. Phép tìm kiếm luôn kết thúc: với $j = 0$, bước 1 hoặc bước 2 được áp dụng, vì $r_3(0) = 0$.

```go file=examples/D7/removal/removal.go region=progression
best := []uint64{0}
for m := 1; m <= n; m++ {
    want := bits.OnesCount64(best[m-1]) + 1
    var search func(set uint64, size, j int) uint64
    search = func(set uint64, size, j int) uint64 {
        if size == want {
            return set
        } else if size+bits.OnesCount64(best[j]) < want {
            return 0 // the numbers 1, ..., j cannot add enough
        }
        if !startsProgression(set, j) {
            if s := search(set|1<<(j-1), size+1, j-1); s != 0 {
                return s
            }
        }
        return search(set, size, j-1)
    }
    if s := search(1<<(m-1), 1, m-1); s != 0 {
        best = append(best, s)
    } else {
        best = append(best, best[m-1])
    }
}
```

Một tập là một từ 64 bit, trong đó bit $i - 1$ ứng với số $i$. Hàm `startsProgression` là phép kiểm tra trong bước 3. Chương trình tìm ra các giá trị sau. Các phép kiểm thử so sánh 20 giá trị đầu tiên với một phép tìm kiếm qua mọi tập con.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $r_3(n)$ | 1 | 2 | 2 | 3 | 4 | 4 | 4 | 4 | 5 | 5 | 6 | 6 |

| $n$ | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $r_3(n)$ | 7 | 8 | 8 | 8 | 8 | 8 | 8 | 9 | 9 | 9 | 9 | 10 |

::: example ex:rmvl-ternary (Các tập đứng sau các giá trị)
Với $n = 5$, tập $\{1, 2, 4, 5\}$ có 4 phần tử, và với $n = 14$, chương trình tìm ra $\{1, 2, 4, 5, 10, 11, 13, 14\}$ có 8 phần tử. Đó là các số $1 + x$, trong đó $x$ chỉ có các chữ số 0 và 1 trong hệ cơ số 3. Trong một tập như vậy, $x + y = 2z$ buộc $x = y$: số $2z$ chỉ có các chữ số 0 và 2, và phép cộng $x + y$ không có nhớ. Vậy các số không vượt quá $\frac{3^k + 1}{2}$ chứa $2^k$ phần tử của một tập như vậy. Với $n = 9$, tập tối ưu $\{1, 2, 6, 8, 9\}$ không có dạng này, và với $n$ lớn, các tập của Behrend lớn hơn nhiều.
:::

## Các hệ bộ ba

Một tập $A$ gồm các thặng dư modulo một số lẻ $m$ mà không chứa cấp số cộng modulo $m$ cho $m \lvert A \rvert$ bộ ba trên $3m$ điểm (@prop:rmvl-construction). Chương trình lập danh sách các bộ ba.

```go file=examples/D7/removal/removal.go region=triples
var t []Triple
for x := 0; x < m; x++ {
    for _, a := range set {
        t = append(t, Triple{x, m + (x+a)%m, 2*m + (x+2*a)%m})
    }
}
return t
```

Hàm `SixPoints` xem mọi cách chọn ba bộ ba và đếm số điểm mà chúng phủ. Với 36 bộ ba của @ex:rmvl-mod-nine, có $\binom{36}{3} = 7140$ cách chọn. Bảng sau cho các tập lớn nhất modulo $m$ và các hệ mà chúng cho. Mọi hệ này đều vượt qua phép kiểm tra.

| $m$ | Số điểm $3m$ | Một tập lớn nhất modulo $m$ | Số bộ ba | Số bộ ba chia cho $(3m)^2$ |
| --- | --- | --- | --- | --- |
| 3 | 9 | $\{0, 1\}$ | 6 | 0.074 |
| 5 | 15 | $\{0, 1\}$ | 10 | 0.044 |
| 7 | 21 | $\{0, 1, 3\}$ | 21 | 0.048 |
| 9 | 27 | $\{0, 1, 3, 4\}$ | 36 | 0.049 |
| 11 | 33 | $\{0, 1, 3, 4\}$ | 44 | 0.040 |
| 13 | 39 | $\{0, 1, 3, 4\}$ | 52 | 0.034 |
| 15 | 45 | $\{0, 1, 3, 4\}$ | 60 | 0.030 |
| 17 | 51 | $\{0, 1, 3, 7, 8\}$ | 85 | 0.033 |
| 19 | 57 | $\{0, 1, 3, 12, 14, 15\}$ | 114 | 0.035 |

Theo @thm:rmvl-ruzsa-szemeredi, cột cuối cùng dần đến 0, nhưng không ai có thể thấy điều này từ bảng. Con số này giảm chậm, và không giảm ở mỗi bước. Một phép tìm kiếm trực tiếp cho $f(n; 6, 3)$ với $n$ nhỏ: các giá trị với $n = 3, \dots, 9$ là $1, 2, 2, 2, 3, 4, 6$. Với $n = 9$, cách dựng với $m = 3$ là tối ưu.

## Phép kiểm tra

Phép kiểm tra của @alg:rmvl-tester chỉ gồm vài dòng. Đồ thị được cho bởi một hàm `Adj` trả lời hai đỉnh có kề nhau hay không, nên chương trình không bao giờ lưu đồ thị.

```go file=examples/D7/removal/removal.go region=accept
v := make([]int, q)
for i := range v {
    v[i] = rnd.Intn(g.N)
}
for i := range v {
    for j := range v[:i] {
        for k := range v[:j] {
            if g.Adj(v[i], v[j]) && g.Adj(v[j], v[k]) && g.Adj(v[i], v[k]) {
                return false
            }
        }
    }
}
return true
```

Với đồ thị của @ex:rmvl-test có $n = 10^6$, phép kiểm tra cần không quá 55 cặp khác nhau nếu $q = 11$, trong khi đồ thị có khoảng $2.9 \cdot 10^{11}$ cạnh.

::: check chk:rmvl-computing
1. Chạy @alg:rmvl-progression-free bằng tay với $m = 5$: phép tìm kiếm xem những tập nào cho đến khi tìm ra một tập?
2. Vì sao một tập có kích thước $r_3(m - 1) + 1$ trong $\{1, \dots, m\}$ phải chứa $m$?
3. Bảng có giá trị 5 với $m = 17$. Điều này cho cận dưới nào của $f(51; 6, 3)$?
:::
