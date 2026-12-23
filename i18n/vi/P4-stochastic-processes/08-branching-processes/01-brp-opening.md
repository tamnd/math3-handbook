---
title: Các dòng họ
source: content/P4-stochastic-processes/08-branching-processes/01-brp-opening.md
source_hash: "768511ff"
translator: agent
reviewed_by: ""
---

Năm 1931, Alfred Lotka tính xem các bé trai sinh năm 1920 ở Hoa Kỳ sẽ có bao nhiêu con trai [@lotka1931]. Ông dùng tỉ lệ sống sót và tỉ lệ sinh của người da trắng năm 1920. Trong 10 000 bé trai sơ sinh, số người sẽ có $k$ con trai là:

| số con trai $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| số bé trai | 4981 | 2103 | 1270 | 730 | 418 | 241 | 132 | 69 | 35 | 15 | 5 |

Các số được in cộng lại bằng 9999. Ta chia cho tổng này và gọi kết quả là phân phối Lotka. Khoảng một nửa số bé trai, một tỉ lệ $0.4981$, không có con trai. Một số em chết khi còn nhỏ. Trung bình là $1.1451$ con trai.

Bây giờ hãy theo dõi một dòng họ truyền từ cha sang con trai, như Galton đã làm năm 1873. Giả sử số con trai của mỗi người đàn ông có phân phối Lotka, độc lập với mọi người đàn ông khác. Khi đó ta có [[branching-process|quá trình phân nhánh]] của P1. Tính trung bình, mỗi thế hệ lớn hơn thế hệ trước một hệ số $1.1451$, nên sau mười thế hệ số đàn ông trung bình tăng gần bốn lần.

Điều này không cứu được dòng họ. Chương trình dưới đây theo dõi các kích thước $Z_0 = 1, Z_1, Z_2, \ldots$ của các thế hệ. Với hạt giống 2, mười gia đình đầu tiên của nó có các kích thước sau:

| gia đình | kích thước của các thế hệ $0, 1, 2, \ldots, 15$ |
| --- | --- |
| 1 | 1, 1, 4, 8, 5, 1, 3, 4, 5, 6, 11, 24, 16, 7, 7, 2 |
| 2 | 1, 1, 7, 10, 10, 14, 10, 12, 18, 12, 16, 39, 43, 60, 69, 107 |
| 4 | 1, 1, 0 |
| 3 và 5 đến 10 | 1, 0 |

Tám trong mười dòng họ biến mất sau hai thế hệ. Một trong hai dòng còn lại tăng nhanh, còn dòng thứ nhất trông yếu ớt sau 15 thế hệ. @fig:brp-opening cho thấy ba gia đình khác.

::: figure fig:brp-opening {fig=p4-brp-opening width=1.0 panels=2}
(a) Phân phối Lotka. Các thanh là tỉ lệ các bé trai có từ 0 đến 10 con trai. (b) Ba gia đình mô phỏng với phân phối này, đến thế hệ 6. Mỗi chấm là một người đàn ông, và mỗi cạnh nối một người cha với một người con trai. Hai gia đình tuyệt chủng, và gia đình thứ ba vẫn còn sống. Ba gia đình này đã được chọn lọc: trong mọi gia đình, khoảng một nửa chỉ có người khởi đầu.
:::

::: algorithm alg:brp-simulate (Kích thước của các thế hệ)
Hàm `draw` trả về số con của một cá thể. Giới hạn dừng một gia đình tăng không bị chặn: một gia đình lớn khó có khả năng tuyệt chủng.

```go file=examples/P4/branching/branching.go region=simulate
// Generations simulates Z_0 = 1, Z_1, ..., Z_n. It stops early when the
// line dies out or when a generation has more than limit members.
func Generations(draw func() int, n, limit int) []int {
    z := []int{1}
    for len(z) <= n && z[len(z)-1] > 0 && z[len(z)-1] <= limit {
        next := 0
        for range z[len(z)-1] {
            next += draw()
        }
        z = append(z, next)
    }
    return z
}
```
:::

::: lean alg:brp-simulate
:::

Bảng và hình vẽ đặt ra các câu hỏi của chương này. Xác suất để một dòng tuyệt chủng là bao nhiêu, và việc đó mất bao lâu? Một dòng sống sót lớn đến đâu, và $1.1451^n$ có phải là thước đo đúng cho nó không? Nếu một dòng tuyệt chủng thì tổng cộng nó có bao nhiêu người đàn ông? Ở cuối chương, các cá thể là những người bị nhiễm bệnh, con của họ là những người mà họ lây nhiễm, và sự tuyệt chủng là tin tốt.

::: check chk:brp-opening
1. Một dòng sống sót nếu ít nhất một con trai của người khởi đầu có một dòng sống sót. Giả sử một dòng sống sót với xác suất $s$. Với một người khởi đầu có đúng 3 con trai, xác suất để dòng của ông sống sót là bao nhiêu?
2. Phân phối Lotka có trung bình $1.1451$. Số con trai trung bình của một người đàn ông có ít nhất một con trai là bao nhiêu?
3. Giới hạn trong @alg:brp-simulate là 1000. Một dòng với phân phối Lotka từ một người đàn ông tuyệt chủng với xác suất khoảng $0.88$. Khả năng để một dòng có hơn 1000 người đàn ông vẫn tuyệt chủng là bao nhiêu?
:::
