---
title: "Tính toán"
source: content/D7-extremal-combinatorics/09-polynomial-method/09-capm-computing.md
source_hash: "eb44651f"
translator: agent
reviewed_by: ""
---

## Tìm kiếm nhờ tính đối xứng

Làm thế nào để tìm $c(3)$ bằng một chương trình? Không gian $\mathbb{F}_3^3$ có 27 điểm, và $2^{27}$ tập con là quá nhiều cho một phép kiểm tra chậm. Hai ý tưởng làm cho việc tìm kiếm ngắn lại. Ta dừng một nhánh khi nhánh đó không thể đạt tới kỷ lục, và ta dùng tính đối xứng của không gian.

Cho $A$ là một tập mũ lớn nhất trong $\mathbb{F}_3^n$. Ta khẳng định rằng $A$ không nằm trong một siêu phẳng $H$ nào, trong đó $H$ được cho bởi một phương trình $a \cdot x = b$ với $a \ne 0$. Giả sử $A$ nằm trong $H$, và lấy $v \notin H$. Một đường thẳng đi qua $v$ và một điểm của $A$ thì không nằm trong $H$, nên nó có không quá một điểm trong $H$. Vậy $A \cup \{v\}$ là một tập mũ lớn hơn, mâu thuẫn. Do đó $A$ chứa $n + 1$ điểm $v_0, \dots, v_n$ sao cho $v_1 - v_0, \dots, v_n - v_0$ là một cơ sở. Một phép tịnh tiến và một ánh xạ tuyến tính khả nghịch đưa $v_0$ đến 0 và đưa các điểm còn lại đến các điểm đơn vị $e_1, \dots, e_n$. Vậy có một tập mũ có số phần tử lớn nhất chứa $0, e_1, \dots, e_n$.

::: algorithm alg:capm-search (Một tập mũ lớn nhất)
Đầu vào: một số chiều $n \ge 1$. Chương trình giữ một tập mũ $S$ và một tập $R$ các điểm tự do. Một điểm tự do không tạo thành đường thẳng với hai điểm nào của $S$, và ta chưa quyết định về điểm đó.

1. Bắt đầu với $S = \{0, e_1, \dots, e_n\}$, và cho $R$ là tập mọi điểm khác không tạo thành đường thẳng với hai điểm nào của $S$. Kỷ lục là rỗng.
2. Nếu $\lvert S \rvert + \lvert R \rvert$ nhỏ hơn số phần tử của kỷ lục, thì dừng nhánh này.
3. Nếu $R = \emptyset$, thì so sánh $S$ với kỷ lục, giữ lại tập lớn hơn, và dừng nhánh này.
4. Lấy một điểm $r \in R$. Trong nhánh thứ nhất, đưa $r$ vào $S$, và bỏ khỏi $R$ điểm $r$ cùng các điểm $-r - s$ với mọi $s \in S$. Trong nhánh thứ hai, chỉ bỏ $r$ khỏi $R$. Trong cả hai nhánh, quay lại bước 2.
:::

Phép tìm kiếm này đúng. Mỗi tập mũ chứa tập ban đầu đều được đạt tới: tại mỗi điểm $r$ của tập mũ, ta đi vào nhánh thứ nhất, và tại mỗi điểm tự do khác, ta đi vào nhánh thứ hai. Một nhánh dừng ở bước 2 không chứa tập mũ nào lớn bằng kỷ lục. Chương trình lưu $R$ dưới dạng các bit của một từ máy. Các điểm là các số $0, \dots, 3^n - 1$, và các tọa độ là các chữ số trong hệ cơ số 3. Bảng `third` chứa điểm thứ ba của mọi đường thẳng.

```go file=examples/D7/capsets/capsets.go region=search
var set []int
var try func(free uint32)
add := func(free uint32, p int) uint32 { // put p into the set, return the points that stay free
    free &^= 1 << p
    for _, a := range set {
        free &^= 1 << third[a][p]
    }
    set = append(set, p)
    return free
}
try = func(free uint32) {
    calls++
    if len(set)+bits.OnesCount32(free) < len(best) {
        return // not even all free points would reach the record
    }
    if free == 0 {
        if len(set) > len(best) {
            best, count = append([]int(nil), set...), 0
        }
        count++
        return
    }
    p := bits.TrailingZeros32(free)
    try(add(free, p)) // the sets with p
    set = set[:len(set)-1]
    try(free &^ (1 << p)) // the sets without p
}
free := add(uint32(1<<Pow(n)-1), 0)
for i := range n {
    free = add(free, Pow(i)) // the unit point with the coordinate i equal to 1
}
try(free)
```

| Số chiều | số phần tử lớn nhất | số tập mũ lớn nhất chứa $0, e_1, \dots, e_n$ | số lần gọi `try` |
| --- | --- | --- | --- |
| 1 | 2 | 1 | 1 |
| 2 | 4 | 3 | 7 |
| 3 | 9 | 18 | 633 |

Với số chiều 3, một trong các tập mũ có 9 điểm là $000$, $100$, $010$, $001$, $110$, $101$, $211$, $221$, $212$, trong đó $abc$ là viết tắt của điểm $(a, b, c)$. Với số chiều 4, phép tìm kiếm đơn giản này quá chậm.

::: pitfall pit:capm-record (Muốn đếm thì phải so sánh ngặt)
Ở bước 2, nhánh chỉ dừng khi $\lvert S \rvert + \lvert R \rvert$ *nhỏ hơn* kỷ lục. Nếu ta dừng cả khi hai số bằng nhau, thì ta vẫn tìm được một tập mũ lớn nhất, và còn nhanh hơn. Nhưng khi đó chương trình không thấy các tập mũ khác có cùng số phần tử, và số trong cột thứ ba sẽ sai.
:::

## Chín là giá trị lớn nhất với số chiều 3

Ta có thể kiểm tra giá trị của chương trình bằng tay. Chứng minh đếm các cặp điểm trong các mặt phẳng.

::: proposition prop:capm-small-caps (Số chiều nhỏ)
Ta có $c(1) = 2$, $c(2) = 4$ và $c(3) = 9$.
:::

::: proof
Hai giá trị đầu lấy từ @sec:capm-opening. Một tập mũ với 9 điểm trong không gian 3 chiều nằm trong danh sách ở trên, và @exr:capm-bowl có một tập khác. Giả sử $A \subseteq \mathbb{F}_3^3$ là một tập mũ với 10 điểm.

Với mỗi $a \ne 0$ trong $\mathbb{F}_3^3$, ba mặt phẳng $a \cdot x = 0, 1, 2$ song song với nhau và phủ không gian. Các vectơ $a$ và $-a$ cho cùng ba mặt phẳng, nên có $\frac{27 - 1}{2} = 13$ lớp như vậy. Mỗi mặt phẳng chứa không quá 4 điểm của $A$, vì $c(2) = 4$. Vậy ba mặt phẳng của một lớp chứa $4, 4, 2$ hoặc $4, 3, 3$ điểm của $A$. Số cặp điểm của $A$ nằm trong cùng một mặt phẳng của lớp là $6 + 6 + 1 = 13$ trong trường hợp thứ nhất và $6 + 3 + 3 = 12$ trong trường hợp thứ hai.

Bây giờ cho $x \ne y$ là hai điểm của $A$. Hai điểm này nằm trong cùng một mặt phẳng của lớp ứng với $a$ khi và chỉ khi $a \cdot (x - y) = 0$. Phương trình này có $9 - 1$ nghiệm $a \ne 0$, nên điều đó xảy ra trong 4 lớp. Gọi $s$ là số lớp thuộc loại thứ nhất. Khi đó
$$ 4 \binom{10}{2} = 13 s + 12 (13 - s) , \qquad \text{nên} \qquad 180 = 156 + s \quad \text{và} \quad s = 24 . $$
Nhưng chỉ có 13 lớp. Vậy không có tập mũ nào với 10 điểm.
:::

Cùng phương pháp đó với các bộ ba điểm cho $c(4) = 20$ (@exr:capm-dimension-four).

## Các số $M(n)$

Số đơn thức của mỗi bậc là hệ số tương ứng của $(1 + t + \dots + t^d)^n$, với $d = 2$ cho các tập mũ. Chương trình nhân $n$ lần với $1 + t + \dots + t^d$, dùng các số nguyên lớn tùy ý.

```go file=examples/D7/capsets/capsets.go region=degrees
coef := []*big.Int{big.NewInt(1)}
for range n { // multiply by 1 + x + ... + x^d
    next := make([]*big.Int, len(coef)+d)
    for i := range next {
        next[i] = new(big.Int)
    }
    for i, c := range coef {
        for j := 0; j <= d; j++ {
            next[i+j].Add(next[i+j], c)
        }
    }
    coef = next
}
```

| $n$ | 10 | 20 | 50 | 100 | 200 | 500 |
| --- | --- | --- | --- | --- | --- | --- |
| $M(n)^{1/n}$ | 2.3526 | 2.5441 | 2.6489 | 2.6882 | 2.7195 | 2.7384 |
| $3M(n)/3^n$ | 0.264 | 0.111 | 0.00595 | $5.15 \cdot 10^{-5}$ | $8.95 \cdot 10^{-9}$ | $4.62 \cdot 10^{-20}$ |

Các căn chỉ tiến chậm đến cơ số $2.7551$. Vậy với một $n$ cho trước, số chính xác $M(n)$ tốt hơn nhiều so với $2.7552^n$. Với $n = 10$, số này là $5193$, còn $2.7552^{10}$ vào khoảng $25\,200$.

## Các tập mũ ngẫu nhiên

Một cách chọn ngẫu nhiên đơn giản cho ta điều gì? Ta đi qua mọi điểm theo một thứ tự ngẫu nhiên và lấy mỗi điểm không tạo thành đường thẳng với hai điểm đã lấy trước đó. Kết quả là một tập mũ mà ta không thể thêm điểm nào. Với 1000 thứ tự ngẫu nhiên cho mỗi số chiều, số phần tử thu được là:

| Số chiều | nhỏ nhất | trung bình | lớn nhất | $c(n)$ |
| --- | --- | --- | --- | --- |
| 2 | 4 | 4 | 4 | 4 |
| 3 | 8 | 8.29 | 9 | 9 |
| 4 | 16 | 17.21 | 18 | 20 |
| 5 | 33 | 35.64 | 39 | 45 |

Với số chiều 4, không thứ tự nào trong 1000 thứ tự đạt tới 20 điểm của @fig:capm-opening. Các tập mũ lớn có một cấu trúc mà cách chọn ngẫu nhiên không tìm ra. Các tích do chương trình tạo ra được kiểm tra trong cùng gói chương trình:

```go file=examples/D7/capsets/capsets.go region=product
ab := make([]int, 0, len(a)*len(b))
for _, x := range a {
    for _, y := range b {
        ab = append(ab, x+Pow(m)*y) // the coordinates of x, then those of y
    }
}
```

Các phép thử kiểm tra rằng ba tập có 12, 112 và 112 điểm của @sec:capm-constructions khớp với nhau, và hợp của các tích với $m = 2$ trong không gian 12 chiều có $2688$ điểm và không chứa đường thẳng nào.

::: check chk:capm-computing
1. Với số chiều 2, những điểm nào là điểm tự do sau khi bắt đầu với $0, e_1, e_2$? Tại sao có đúng ba tập mũ lớn nhất chứa tập ban đầu?
2. Số tất cả các tập mũ có 4 điểm trong mặt phẳng là 54. Con số này suy ra từ số 3 trong bảng như thế nào?
3. Chứng minh bằng phép đếm của @prop:capm-small-caps có cho một mâu thuẫn với một tập mũ có 9 điểm không?
:::
