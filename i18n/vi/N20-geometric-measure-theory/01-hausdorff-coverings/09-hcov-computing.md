---
title: "Tính các họ"
source: content/N20-geometric-measure-theory/01-hausdorff-coverings/09-hcov-computing.md
source_hash: "b9bcc61d"
translator: agent
reviewed_by: ""
---

## Cách chọn tham lam

Với hữu hạn hình cầu, chứng minh của @thm:hcov-besicovitch là một chương trình. Mỗi lần ta có thể lấy bán kính lớn nhất, nên chỉ cần sắp xếp một lần.

::: algorithm alg:hcov-greedy (Chọn tham lam các họ hình cầu rời nhau)
Đầu vào: hữu hạn hình cầu đóng $\overline{B}(x_i, r_i)$. Đầu ra: các họ gồm các hình cầu rời nhau cùng nhau chứa mọi tâm $x_i$.
1. Sắp xếp các hình cầu theo bán kính, hình cầu lớn nhất đứng trước.
2. Đi qua danh sách. Nếu tâm của một hình cầu nằm trong một hình cầu đã chọn thì bỏ qua nó.
3. Trong trường hợp khác, chọn nó, và xếp nó vào họ đầu tiên không có hình cầu nào giao với nó. Nếu không có họ như vậy thì bắt đầu một họ mới.
:::

Với $m$ hình cầu, việc này cần không quá $m^2$ phép kiểm tra khoảng cách. Hàm `meets` cho biết một hình tròn có giao với một họ hay không.

```go file=examples/N20/covering/covering.go region=greedy
// Disc is the closed disc with the center (X, Y) and the radius R.
type Disc struct{ X, Y, R float64 }

func dist(a, b Disc) float64 { return math.Hypot(a.X-b.X, a.Y-b.Y) }

// Greedy returns families of disjoint discs, as indices into d. The discs of
// all families together contain every center.
func Greedy(d []Disc) (families [][]int) {
    order := make([]int, len(d))
    for i := range order {
        order[i] = i
    }
    sort.SliceStable(order, func(a, b int) bool { return d[order[a]].R > d[order[b]].R })
next:
    for _, i := range order {
        for _, f := range families {
            for _, k := range f {
                if dist(d[i], d[k]) <= d[k].R {
                    continue next // the center i is covered already
                }
            }
        }
        for j, f := range families {
            if !meets(d, i, f) {
                families[j] = append(f, i)
                continue next
            }
        }
        families = append(families, []int{i})
    }
    return families
}
```

::: example ex:hcov-random-discs (Các hình tròn ngẫu nhiên)
Lấy $m$ tâm ngẫu nhiên trong hình vuông đơn vị, với các bán kính ngẫu nhiên nằm giữa $0.05$ và $0.2$. Trong một lần chạy, chương trình tìm được các số sau.

| $m$ | $60$ | $100$ | $1000$ | $10000$ |
| --- | --- | --- | --- | --- |
| hình tròn đã chọn | $18$ | $19$ | $22$ | $22$ |
| họ | $4$ | $4$ | $5$ | $6$ |

Cột đầu tiên là @fig:hcov-colors. Số hình tròn đã chọn luôn bị chặn, vì các hình tròn có bán kính $\frac49 r_i$ rời nhau. Số họ nhỏ hơn rất nhiều so với cận $81$ của chứng minh.
:::

## Các con số của phần mở đầu

Phần thứ hai của chương trình đếm các hình vuông và các hình lục giác của một lưới giao với hình tròn $D$ có diện tích $1$. Sau đó nó cộng bình phương các đường kính của chúng.

| Cạnh $h$ | $\frac1{10}$ | $\frac1{100}$ | $\frac1{1000}$ | giới hạn |
| --- | --- | --- | --- | --- |
| hình vuông | $2.4000$ | $2.0464$ | $2.0045$ | $2$ |
| hình lục giác | $2.2000$ | $1.5940$ | $1.5448$ | $1.5396$ |

Sai số đến từ các mảnh giao với đường tròn. Theo @thm:hcov-lebesgue, không phép phủ nào bằng các tập nhỏ có hình dạng tùy ý lại có giới hạn nhỏ hơn $\frac4\pi = 1.2732$.

::: check chk:hcov-computing
1. Vì sao bước 2 của @alg:hcov-greedy không bao giờ để sót một tâm chưa được phủ?
2. Hãy đổi bước 1 sao cho bán kính nhỏ nhất đứng trước. Bất đẳng thức nào trong hai bất đẳng thức của @eq:hcov-choice không còn đúng?
:::
