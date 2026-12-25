---
title: "Tính toán"
source: content/D7-extremal-combinatorics/07-sunflowers/09-sunf-computing.md
source_hash: "1f4ec99d"
translator: agent
reviewed_by: ""
---

## Tìm một hoa hướng dương

Làm sao tìm được một hoa hướng dương trong một họ chắc chắn có chứa nó? Phép tìm kiếm trong D4 (@alg:kkc-sunflower) thử mọi cặp làm điểm xuất phát và luôn cho câu trả lời đúng. Nhưng thời gian của nó tăng như lũy thừa bậc $r$ của số thành viên. Chứng minh của Erdős và Rado cho một phương pháp nhanh với các họ lớn.

::: algorithm alg:sunf-find (Một hoa hướng dương trong một họ lớn)
Đầu vào: một họ hữu hạn $\mathcal{F}$ gồm các tập $w$ phần tử và một số $r \ge 2$. Bắt đầu với $K = \emptyset$.

1. Nếu $\mathcal{F}$ rỗng hoặc $\mathcal{F} = \{\emptyset\}$, dừng mà không có kết quả.
2. Duyệt $\mathcal{F}$ một lần và gom các thành viên đôi một rời nhau: lấy một thành viên nếu nó rời với mọi thành viên đã lấy trước đó. Gọi $U$ là hợp của các thành viên đã lấy.
3. Nếu đã lấy ít nhất $r$ thành viên, thêm $K$ vào $r$ thành viên trong số đó. Chúng tạo thành một hoa hướng dương có lõi $K$. Dừng.
4. Tìm một điểm $x \in U$ nằm trong nhiều thành viên nhất. Thay $\mathcal{F}$ bằng họ liên kết của $\{x\}$, và đưa $x$ vào $K$. Quay lại bước 1.
:::

Kết quả của bước 3 là đúng. Các tập này là những thành viên đôi một rời nhau của họ liên kết của $K$. Vậy khi thêm $K$, chúng tạo thành một hoa hướng dương trong họ ban đầu. Mỗi vòng làm giảm kích thước của các thành viên đi 1, nên có không quá $w + 1$ vòng. Mỗi vòng cần một lượt duyệt để tìm các thành viên rời nhau. Nó cần thêm một lượt duyệt để đếm cho các điểm của $U$, có không quá $(r-1)w$ điểm. Nếu mỗi tập là một từ máy và có $m$ thành viên, thì thời gian có cấp không quá $r w^2 m$.

::: proposition prop:sunf-find (Khi nào phép tìm kiếm thành công)
Nếu $\lvert \mathcal{F} \rvert > w! \, (r-1)^w$, thì @alg:sunf-find tìm được một hoa hướng dương có $r$ cánh hoa.
:::

::: proof
Ta quy nạp theo $w$. Với $w = 0$, không có họ nào có nhiều hơn một thành viên. Cho $w \ge 1$, và giả sử bước 2 lấy không quá $r - 1$ thành viên. Khi đó $1 \le \lvert U \rvert \le (r-1) w$. Mọi thành viên của $\mathcal{F}$ giao với $U$, vì nếu không thì bước 2 đã lấy nó. Vậy có một điểm $x \in U$ nằm trong ít nhất $\frac{\lvert \mathcal{F} \rvert}{(r-1)w} > (w-1)! \, (r-1)^{w-1}$ thành viên. Họ liên kết của $\{x\}$ là $(w-1)$-đều và có số thành viên bằng đúng số đó. Theo giả thiết quy nạp, phép tìm kiếm tìm được một hoa hướng dương trong họ này.
:::

Chương trình giữ lõi trong biến `kernel` và thu nhỏ họ `fam` ở mỗi vòng.

```go file=examples/D7/sunflowers/sunflowers.go region=find
kernel := Set(0)
for len(fam) > 0 {
    var flower []Set // pairwise disjoint members, none can be added
    var union Set
    for _, a := range fam {
        if a&union == 0 {
            flower, union = append(flower, a), union|a
        }
    }
    if len(flower) >= r {
        for i := range flower {
            flower[i] |= kernel
        }
        return flower[:r]
    }
    if union == 0 { // the family is {empty set}
        return nil
    }
    x, best := Set(0), 0
    for u := union; u != 0; u &= u - 1 { // the most popular point of the union
        p, count := u&-u, 0
        for _, a := range fam {
            if a&p != 0 {
                count++
            }
        }
        if count > best {
            x, best = p, count
        }
    }
    var link []Set
    for _, a := range fam {
        if a&x != 0 {
            link = append(link, a&^x)
        }
    }
    fam, kernel = link, kernel|x
}
```

Trong một phép thử, ta lấy ngẫu nhiên $3! \cdot 2^3 + 1 = 49$ bộ ba trong số 56 bộ ba trong $[8]$, và làm như vậy 200 lần. Chương trình luôn tìm được ba cánh hoa, đúng như phải thế.

::: pitfall pit:sunf-greedy (Không có kết quả không có nghĩa là không có hoa hướng dương)
Cho $r = 3$, và đưa cho chương trình các cặp $23$, $12$, $34$, $56$ theo thứ tự này. Nó lấy $23$ và $56$ và không lấy cặp nào khác. Sau đó nó chuyển sang họ liên kết của điểm 2 hoặc điểm 3. Họ này chỉ có hai thành viên, quá ít cho ba cánh hoa. Vậy chương trình kết thúc mà không có kết quả. Nhưng các cặp $12$, $34$, $56$ đôi một rời nhau. Chỉ có cận của @prop:sunf-find mới cho một sự bảo đảm. Với một họ nhỏ, hãy dùng phép tìm kiếm đầy đủ.
:::

## Các họ lớn nhất

Với các tập nền nhỏ, một chương trình có thể tìm ra các họ lớn nhất không chứa hoa hướng dương. Nó xét lần lượt từng tập và quyết định tập đó có thuộc họ hay không. Nó quay lui nếu tập mới tạo thành một hoa hướng dương, hoặc nếu các tập còn lại không đủ để đạt tới kỷ lục.

```go file=examples/D7/sunflowers/sunflowers.go region=largest
var fam []Set
var try func(rest []Set)
try = func(rest []Set) {
    if len(fam)+len(rest) < len(best) {
        return // not even all other sets would reach the record
    }
    if len(rest) == 0 {
        if len(fam) > len(best) {
            best, count = slices.Clone(fam), 0
        }
        count++
        return
    }
    if !closes(fam, rest[0], r) {
        fam = append(fam, rest[0])
        try(rest[1:])
        fam = fam[:len(fam)-1]
    }
    try(rest[1:])
}
try(pool)
```

Hàm `closes(fam, a, r)` cho biết `a` có tạo thành một hoa hướng dương cùng với $r - 1$ tập của `fam` hay không. Chương trình còn đếm các họ lớn nhất. Với ba cánh hoa, nó cho kết quả sau:

| Thành viên | $n = 3$ | $n = 4$ | $n = 5$ | $n = 6$ | $n = 7$ |
| --- | --- | --- | --- | --- | --- |
| cặp trong $[n]$ | 3 | 4 | 5 | 6 | 6 |
| bộ ba trong $[n]$ | 1 | 4 | 6 | bài tập | |
| mọi tập con của $[n]$ | 5 | 8 | | | |

Với $n = 4$ và $n = 5$, một chu trình qua mọi điểm là tốt nhất. Với $n = 6$ và $n = 7$, hai tam giác là tốt nhất. Thời gian tăng nhanh, vì số các họ là hàm mũ của số các tập.

## Các họ đóng với phép hợp

Có 2479 họ đóng với phép hợp gồm các tập con của $[4]$, chứa $\emptyset$ và một tập khác rỗng. Chương trình kiểm tra tất cả. Trong mỗi họ có một điểm có tần số ít nhất là $\frac 12$, như giả thuyết nói. Một họ không chứa $\emptyset$ vẫn đóng với phép hợp khi ta thêm $\emptyset$, và việc này chỉ làm giảm các tần số.

Bảng tiếp theo nói về bao đóng của 8 tập con ngẫu nhiên của $[12]$: tất cả các hợp của một hay nhiều tập trong số đó. Mỗi điểm nằm trong mỗi tập trong 8 tập với xác suất $p$, một cách độc lập. Với mỗi $p$ có 1000 bao đóng ngẫu nhiên, không kể những bao đóng bằng $\{\emptyset\}$. Chữ “max” chỉ tần số lớn nhất trong bao đóng.

| $p$ | số thành viên trung bình | trung bình của max | max nhỏ nhất |
| --- | --- | --- | --- |
| 0.05 | 12.8 | 0.557 | 0.500 |
| 0.10 | 35.6 | 0.676 | 0.500 |
| 0.20 | 64.5 | 0.806 | 0.500 |
| 0.30 | 64.7 | 0.877 | 0.675 |
| 0.50 | 40.5 | 0.938 | 0.828 |

Các bao đóng ngẫu nhiên vượt xa mức $\frac 12$, trừ khi 8 tập gần như rời nhau. Những thí nghiệm như vậy không thể quyết định được giả thuyết.

::: check chk:sunf-computing
1. Hãy chạy @alg:sunf-find bằng tay với $r = 3$ trên họ $12$, $13$, $14$, $25$. Nó chọn $x$ nào?
2. Chương trình `Largest` dừng một nhánh nếu các tập đã chọn và mọi tập còn lại cộng lại ít hơn kỷ lục. Vì sao nó không dừng khi hai số này bằng nhau?
3. Bao đóng của 8 tập có thể có nhiều nhất bao nhiêu thành viên? Vì sao số trung bình trong bảng nhỏ hơn nhiều như vậy với $p = 0.5$?
:::
