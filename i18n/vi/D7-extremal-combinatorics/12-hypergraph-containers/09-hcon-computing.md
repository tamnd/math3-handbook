---
title: "Tính toán"
source: content/D7-extremal-combinatorics/12-hypergraph-containers/09-hcon-computing.md
source_hash: "c03bbb2c"
translator: agent
reviewed_by: ""
---

## Dấu vân tay cho một đồ thị

Thuật toán của Kleitman và Winston rất ngắn. Chương trình lưu một tập đỉnh dưới dạng các bit của một từ máy. Từ `g[v]` chứa các đỉnh kề của `v`, `in` là tập độc lập, và `a` là tập các đỉnh còn mở.

```go file=examples/D7/containers/containers.go region=split
a = 1<<len(g) - 1 // all vertices are open
for bits.OnesCount32(a) > r {
    best, most := -1, -1
    for v := range g { // the first open vertex with the most open neighbors
        if d := bits.OnesCount32(g[v] & a); a>>v&1 == 1 && d > most {
            best, most = v, d
        }
    }
    a &^= 1 << best
    if in>>best&1 == 1 {
        s |= 1 << best
        a &^= g[best]
    }
}
```

Phép so sánh `d > most` là ngặt, nên đỉnh đầu tiên có bậc lớn nhất được chọn. Các bài kiểm thử của gói kiểm tra hai phần đầu của @lem:hcon-graph-container cho tất cả $32\,768$ đồ thị có sáu đỉnh, với các giới hạn $R = 0, \dots, 5$ và với mọi tập độc lập. Hai tập có cùng dấu vân tay luôn luôn có cùng phần còn lại.

Giới hạn $R$ làm danh sách thay đổi như thế nào? Chu trình $C_{20}$ có $15\,127$ tập độc lập. Bảng sau đếm các dấu vân tay với một số giới hạn.

| $R$ | số dấu vân tay | cỡ dấu vân tay lớn nhất | cỡ container lớn nhất |
| --- | --- | --- | --- |
| 14 | 13 | 2 | 16 |
| 10 | 60 | 4 | 13 |
| 6 | 308 | 5 | 10 |
| 4 | 978 | 6 | 10 |

Với giới hạn nhỏ hơn, có nhiều dấu vân tay hơn, và các container nhỏ hơn. Trong mỗi hàng, các dấu vân tay khác nhau có các container khác nhau. Khi $R = 10$, tất cả $15\,127$ tập nằm trong 60 container, và mỗi container có không quá 13 đỉnh. Khi đi từ $R = 6$ đến $R = 4$, số container tăng lên gấp ba, còn cỡ của container lớn nhất không đổi. Vậy một giới hạn nhỏ hơn không phải lúc nào cũng có ích.

## Phép đếm

Số các đồ thị không chứa tam giác và số các đồ thị hai phía trong @sec:hcon-opening được tính bằng một vòng lặp qua mọi đồ thị. Với $n = 7$, có $2^{21}$ đồ thị. Với các tập không chứa tổng, một phép tìm kiếm thì tốt hơn. Phép tìm kiếm quyết định về các số $1, 2, \dots, n$ theo thứ tự này và lưu tập mọi tổng của hai phần tử.

```go file=examples/D7/containers/containers.go region=sumfree
count := 0
var try func(z int, set, sums uint64)
try = func(z int, set, sums uint64) { // bit x of set: x is a member; bit x of sums: x is a sum of two members
    if z > n {
        count++
        return
    }
    try(z+1, set, sums) // the sets without z
    if sums>>z&1 == 0 {
        with := set | 1<<z
        try(z+1, with, sums|with<<z) // the sets with z
    }
}
try(1, 0, 0)
```

Phép dịch `with<<z` đưa mỗi phần tử $x$ đến $x + z$, và đưa chính $z$ đến $2z$. Khi ta đến $z$, mọi tổng có thể bằng $z$ đều đã được tạo ra, vì các số hạng của những tổng này nhỏ hơn $z$. Vậy mỗi tập không chứa tổng được đếm đúng một lần. Chương trình cho $6$ với $n = 3$, $151$ với $n = 10$ và $9583$ với $n = 20$ (@exr:hcon-count-sum-free).

## Các dạng về sau và các chứng minh khác

Bổ đề của chương này có nhiều dạng. Các bài báo của Balogh, Morris và Samotij [@baloghmorris2015] và của Saxton và Thomason [@saxtonthomason2015] có các thuật toán khác nhau và các điều kiện khác nhau. Điều kiện @eq:hcon-condition được lấy từ bài tổng quan [@baloghmorris2018], và một chứng minh đầy đủ ở dạng này có trong công trình của Morris, Samotij và Saxton [@morrissamotij2024]. Họ chứng minh một bổ đề tổng quát hơn cho hai loại đỉnh và dùng nó cho các đồ thị không có chu trình độ dài 4 *cảm sinh*. A. Bernshteyn, M. Delcourt, H. Towsner và A. Tserunyan tìm ra một chứng minh ngắn không dùng thuật toán [@bernshteyn2019].

Hằng số $\delta = 2^{-k(k+1)}$ có vai trò quan trọng nếu $k$ tăng theo $n$. M. Campos và W. Samotij chứng minh hai bổ đề container bằng các chứng minh ngắn, trong đó số container phụ thuộc vào $k$ theo một cách tốt hơn [@campossamotij2026]. Ngày 4 tháng 12 năm 2026, M. Campos và X. Cheng công bố bản thảo “Containers meets Park-Pham”, trong đó có một bổ đề container phụ thuộc vào các tham số chỉ ở mức lôgarit [@camposcheng2026]. Đây là một tuyên bố, và vào thời điểm viết chương này bản thảo chưa được bình duyệt. Tên bản thảo nhắc đến hai tác giả của định lý về các ngưỡng, J. Park và H. T. Pham (@thm:kkc-park-pham).

::: check chk:hcon-computing
1. Trong đoạn chương trình cho các tập không chứa tổng, làm thế nào ta thấy rằng $\{1, 2\}$ không được đếm?
2. Bảng nói rằng với $C_{20}$ và $R = 10$, dấu vân tay lớn nhất có 4 đỉnh. Chứng minh rằng mỗi câu trả lời “có” bỏ đi ít nhất 3 đỉnh, chừng nào bậc lớn nhất trong phần còn mở là 2.
3. Số $R$ nhỏ nhất là bao nhiêu để $\emptyset$ là dấu vân tay duy nhất của $C_{20}$?
:::
