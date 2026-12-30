---
title: Phân số đơn vị và bảng 2/n
source: content/F12-history-of-mathematics/02-mesopotamia-and-egypt/07-meso-unit-fractions.md
source_hash: "d5d417d2"
translator: agent
reviewed_by: ""
---

Những người chép cuộn giấy cói Rhind viết các phần của một tổng thể dưới dạng tổng của các [[unit-fraction|phân số đơn vị]] $1/n$, với một ngoại lệ duy nhất là $2/3$ [@peet1923, p. 34]. Chúng tôi đặt tên cho dạng này.

::: definition def:meso-egyptian-fraction (Phân số Ai Cập) {lean="none: a way of writing a fraction, not a statement"}
Một **phân số Ai Cập** là một tổng $1/n_1 + 1/n_2 + \dots + 1/n_k$ của các phân số đơn vị với các số nguyên $1 < n_1 < n_2 < \dots < n_k$. Một phân số Ai Cập *cho* một số hữu tỉ $r$ là một phân số Ai Cập có tổng bằng $r$.
:::

Các mẫu số phải khác nhau. Peet giải thích công dụng của một bảng cho $2/n$. Mọi phân số bé hơn 1 là một tổng các phân số có tử số 1 hoặc 2, và với một bảng như vậy, người ta có thể tách nó thành các phân số đơn vị (p. 34). Cuộn giấy cói Rhind mở đầu bằng một **bảng 2/n**: một danh sách các phân số Ai Cập cho $2/n$, mỗi phân số cho một số lẻ $n$ từ 3 đến 101. Cuộn giấy cói Kahun có một bảng ngắn hơn cùng loại (p. 34).

Cuộn giấy cói không cho thấy một hàng đã được tìm ra như thế nào. Theo lời Peet, đáp số “hoàn toàn không được tính ra, mà chỉ được giả định rồi chứng minh” (p. 34). Phép chứng minh là một phép kiểm tra rằng các phần cộng lại bằng $2/n$. Đây là ba hàng.

| $n$ | cuộn giấy cói Rhind | quy tắc tham lam |
| --- | --- | --- |
| 7 | $1/4 + 1/28$ (p. 34) | $1/4 + 1/28$ |
| 13 | $1/8 + 1/52 + 1/104$ (p. 39) | $1/7 + 1/91$ |
| 101 | $1/101 + 1/202 + 1/303 + 1/606$ (p. 47) | $1/51 + 1/5151$ |

Hàng cuối được khôi phục một phần, trong ngoặc vuông, từ các mảnh ở New York. Peet nhận xét rằng “ở đây một kiểu phân tích được dùng, kiểu mà suốt bảng dài người ta đã cố ý tránh” (p. 47). Nó dùng các ước của 6, vì $1 + 1/2 + 1/3 + 1/6 = 2$.

## Quy tắc tham lam

Cột thứ ba của bảng đến từ một quy tắc mà ở mỗi bước lấy phân số đơn vị lớn nhất không vượt quá phần còn lại. Sylvester đã nghiên cứu nó vào năm 1880. Ông gọi số nghịch đảo của một số nguyên là một “phân số đơn” và khai triển mà quy tắc cho là một “sorites”. Ông phát biểu rằng mọi số hữu tỉ giữa 0 và 1 “có thể khai triển (và chỉ theo một cách) dưới dạng một sorites hữu hạn” [@sylvester1880, p. 332]. Đây là chứng minh.

::: theorem thm:meso-greedy (Quy tắc tham lam dừng) {lean="none: a short fact of elementary number theory"}
Cho $a$ và $b$ là các số nguyên với $0 < a < b$. Đặt $n = \lceil b/a \rceil$, $a' = an - b$ và $b' = bn$. Khi đó
$$ \frac{a}{b} - \frac{1}{n} = \frac{a'}{b'}, \qquad 0 \le a' < a, $$ {#eq:meso-greedy}
và nếu $a' > 0$, thì mọi phân số đơn vị $1/m \le a'/b'$ đều có $m > n$. Lặp lại bước này trên $a'/b'$ chừng nào tử số còn dương. Quy tắc dừng sau nhiều nhất $a$ bước, và các phân số đơn vị mà nó lấy tạo thành một phân số Ai Cập cho $a/b$.
:::

::: proof
Số nguyên $n$ là số nhỏ nhất với $n \ge b/a$. Vậy $an \ge b$ và $a(n-1) < b$. Bất đẳng thức thứ nhất cho $a' \ge 0$, và bất đẳng thức thứ hai cho $a' = an - b < a$. Đẳng thức là $a/b - 1/n = (an - b)/(bn)$. Vì $a < b$, ta có $n \ge 2$.

Cho $a' > 0$. Từ $a(n-1) < b$ ta có $a/b < 1/(n-1)$, và do đó
$$ \frac{a'}{b'} = \frac{a}{b} - \frac{1}{n} < \frac{1}{n-1} - \frac{1}{n} = \frac{1}{n(n-1)} \le \frac{1}{n}. $$
Vậy $1/m \le a'/b'$ cho $1/m < 1/n$ và $m > n$. Các mẫu số tăng ngặt, nên các phân số đơn vị khác nhau.

Các tử số tạo thành một dãy số nguyên giảm ngặt $a > a' > a'' > \dots \ge 0$. Việc rút gọn $a'/b'$ về dạng tối giản làm một tử số nhỏ đi, không bao giờ lớn lên. Vậy tử số đạt tới 0 sau nhiều nhất $a$ bước. Khi đó, theo @eq:meso-greedy, các phân số đơn vị đã lấy cộng lại bằng $a/b$.
:::

Với $n$ lẻ, quy tắc viết $2/n$ thành hai số hạng, vì $\lceil n/2 \rceil = (n+1)/2$ và
$$ \frac{2}{n} - \frac{2}{n+1} = \frac{2}{n(n+1)}. $$
Vậy dạng tham lam của $2/101$ là $1/51 + 1/5151$. Cận $a$ bước không nói gì về độ lớn của các mẫu số. Với $5/121$, quy tắc làm năm bước, và mẫu số cuối cùng có 25 chữ số (@exr:meso-121).

Chương trình trong examples/F12/sexagesimal làm một bước của quy tắc với các số nguyên chính xác. Ở đây `a` và `b` là tử số và mẫu số của phần còn lại, và `out` thu thập các mẫu số.

```go file=examples/F12/sexagesimal/sexagesimal.go region=greedy
n := new(big.Int).Add(b, new(big.Int).Sub(a, one))
n.Quo(n, a) // n = ceil(b/a), the least n with 1/n <= a/b
out = append(out, n)
a.Sub(new(big.Int).Mul(a, n), b) // a/b - 1/n = (an - b)/(bn)
b.Mul(b, n)
if a.Sign() > 0 {
    g := new(big.Int).GCD(nil, nil, a, b)
    a.Quo(a, g)
    b.Quo(b, g)
}
```

Các phép thử của gói này kiểm tra các hàng ở trên và các dạng của cuộn giấy cói. Quy tắc của cuộn giấy cói là một chuyện khác. Nó ưa $1/8 + 1/52 + 1/104$ hơn $1/7 + 1/91$, và các lựa chọn của nó không phải là các lựa chọn tham lam. Những người chép đã theo quy tắc nào, nếu có, là một câu hỏi mở của @sec:meso-open.

::: check chk:meso-unit-fractions

1. Cộng $1/8 + 1/52 + 1/104$ với mẫu số 104, như phép kiểm tra của cuộn giấy cói làm.
2. Tìm dạng tham lam của $2/9$ và $2/15$.
3. Chứng minh của @thm:meso-greedy dùng điều kiện $a < b$ ở đâu?
:::
