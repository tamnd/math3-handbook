---
title: "Mã kiểm tra chẵn lẻ mật độ thấp"
source: content/D5-coding-theory/12-expander-codes/02-expc-ldpc.md
source_hash: "aac5b7b9"
translator: agent
reviewed_by: ""
---

Số cạnh của một đồ thị Tanner bằng số phần tử khác không của ma trận. Bây giờ ta giữ các bậc cố định và cho độ dài tăng lên.

::: definition def:expc-ldpc (Mã LDPC)
Cho $c \ge 1$ và $d \ge 1$. Một đồ thị Tanner là $(c, d)$-chính quy nếu mỗi vị trí có bậc $c$ và mỗi phép kiểm tra có bậc $d$. Mã nhị phân của một đồ thị $(c, d)$-chính quy là một **mã kiểm tra chẵn lẻ mật độ thấp**, hay mã LDPC.
:::

::: lean def:expc-ldpc
:::

Tên gọi này chỉ một họ với $c$ và $d$ cố định và $n$ tăng dần. Ma trận có $cn$ số 1 trong số $mn$ phần tử, nên mật độ của các số 1 là $c/m$ và dần tới 0. Tên gọi này cũng được dùng khi các bậc khác nhau nhưng vẫn bị chặn.

::: proposition prop:expc-ldpc-rate (Tốc độ từ các bậc)
Cho $G$ là một đồ thị Tanner với $n$ vị trí và $m$ phép kiểm tra.

1. Mã có tốc độ ít nhất là $1 - m/n$.
2. Nếu $G$ là $(c, d)$-chính quy thì $m = cn/d$, nên $C(G)$ có tốc độ ít nhất là $1 - c/d$.
3. Nếu $G$ là $(c, d)$-chính quy và $c$ chẵn thì số chiều của $C(G)$ ít nhất là $n - m + 1$.
:::

::: proof
1. Mã là không gian null của một ma trận có $m$ hàng. Hạng của ma trận nhiều nhất là $m$, nên số chiều ít nhất là $n - m$ (@thm:rank-nullity-maps).
2. Đếm các cạnh từ cả hai phía (@prop:graph-bipartite-sides): $cn = dm$.
3. Mỗi cột của $H$ có $c$ số 1, và $c = 0$ trong $\mathbb{F}_2$. Vậy tổng của mọi hàng bằng 0, và hạng nhiều nhất là $m - 1$.
:::

::: lean prop:expc-ldpc-rate
:::

Như vậy một đồ thị $(3, 6)$-chính quy luôn cho tốc độ ít nhất là $1/2$. Cận này có thể cách xa giá trị đúng, vì nhiều hàng có thể phụ thuộc tuyến tính.

## Đồ thị ngẫu nhiên

R. G. Gallager đưa ra các mã này năm 1962, với $c \ge 3$ số 1 trong mỗi cột và nhiều hơn $c$ số 1 trong mỗi hàng [@gallager1962]. Ông chỉ ra rằng khoảng cách tối thiểu điển hình tăng tỉ lệ với độ dài. Các đồ thị được chọn ngẫu nhiên, như trong thuật toán sau (@fig:expc-ldpc).

::: algorithm alg:expc-random-graph (Một đồ thị Tanner chính quy ngẫu nhiên)
1. đầu vào: $n$, $c$, $d$ sao cho $m = cn/d$ là số nguyên và $c \le m$
2. viết một danh sách chứa mỗi phép kiểm tra trong $m$ phép kiểm tra đúng $d$ lần, rồi xáo trộn nó
3. nối vị trí 1 với $c$ phép kiểm tra đầu tiên của danh sách, vị trí 2 với $c$ phép kiểm tra tiếp theo, và cứ thế
4. chừng nào có một vị trí có cùng một phép kiểm tra hai lần: đổi chỗ bản thứ hai với một chỗ ngẫu nhiên của danh sách
5. đầu ra: đồ thị
:::

```go file=examples/D5/expander/expander.go region=random
ends := make([]int, n*c) // position i owns the places ic, ..., ic+c-1
for k := range ends {
    ends[k] = k % m // each check appears d times
}
rng.Shuffle(len(ends), func(a, b int) { ends[a], ends[b] = ends[b], ends[a] })
for k := 0; k < len(ends); k++ {
    first := k - k%c
    if slices.Contains(ends[first:k], ends[k]) { // a double edge: exchange and start again
        l := rng.IntN(len(ends))
        ends[k], ends[l] = ends[l], ends[k]
        k = -1
    }
}
```

::: figure fig:expc-ldpc {fig=d5-expc-ldpc width=0.8}
Một đồ thị Tanner $(3, 6)$-chính quy với 24 vị trí (ở trên) và 12 phép kiểm tra (ở dưới), lấy từ @alg:expc-random-graph với hạt giống 1. Ba cạnh của một vị trí và sáu cạnh của một phép kiểm tra được vẽ đậm.
:::

Chương trình không chọn mọi đồ thị chính quy với cùng một xác suất, và không định lý nào của chương này dùng nó. Với hạt giống 1, $n = 1000$, $c = 5$ và $d = 10$, 500 phép kiểm tra là độc lập tuyến tính, nên tốc độ đúng bằng $1/2$. Ta gọi đồ thị này là $G_{1000}$ và dùng nó ở phần sau.

## Cái giá của các phép kiểm tra thưa

Để kiểm tra một từ, ta đọc mỗi cạnh một lần, nên phép kiểm tra cần nhiều nhất $cn$ phép cộng trong $\mathbb{F}_2$. Mã hóa lại là chuyện khác. Ta đưa $H$ về dạng hệ thống bằng phép khử, và nói chung các cột của ma trận sinh nhận được không còn thưa nữa. Khi đó một từ mã tốn tới $k(n - k)$ phép cộng, tức là bậc hai theo $n$ với tốc độ cố định. Trong chương này, chỉ bộ giải mã là tuyến tính. Mục 12.7 sẽ quay lại bộ mã hóa.

::: check chk:expc-ldpc
1. Một đồ thị $(4, 6)$-chính quy có 600 vị trí. Nó có bao nhiêu phép kiểm tra? Biết $c = 4$ là số chẵn, @prop:expc-ldpc-rate nói gì về số chiều của mã của nó?
2. Lấy cả bảy tổng khác không của các hàng trong @ex:expc-seven làm các phép kiểm tra. Hãy chứng tỏ rằng đồ thị là $(4, 4)$-chính quy. Hãy so sánh cận của @prop:expc-ldpc-rate, cho trường hợp $c$ chẵn, với số chiều của mã.
3. Một ma trận kiểm tra của một mã $(5, 10)$-chính quy độ dài 1000 có bao nhiêu chữ cái 1, và mật độ là bao nhiêu?
:::
