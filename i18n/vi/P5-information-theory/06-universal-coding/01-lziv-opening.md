---
title: "Một mã biết học"
source: content/P5-information-theory/06-universal-coding/01-lziv-opening.md
source_hash: "871c9c14"
translator: agent
reviewed_by: ""
---

Một tệp có $n = 1000$ bit, và 100 bit trong đó là 1. Các bit là các lần tung một đồng xu, nhưng không ai cho ta biết xác suất ra 1 của đồng xu này. Ta cần bao nhiêu bit để lưu tệp?

Nếu ta biết rằng xác suất đó là 0.1, thì mã số học của @thm:srcd-arithmetic là đủ. Mỗi từ có 100 số 1 có xác suất $0.1^{100} \cdot 0.9^{900} = 2^{-1000 \, h(0.1)}$, và $1000 \, h(0.1) = 469.0$ bit. Đây là mốc so sánh của ta. Ta không biết xác suất, nên ta cần một cách khác. Dưới đây là hai cách.

## Đếm trước

Ta đọc cả tệp một lần và đếm các số 1. Sau đó ta gửi số đếm, rồi cho biết tệp của ta là từ nào trong các từ có số đếm này.

- Số đếm $k$ là một trong 1001 số $0, 1, \ldots, 1000$. Phần này tốn $\lceil \log 1001 \rceil = 10$ bit.
- Có $\binom{1000}{100}$ từ có 100 số 1. Ta xếp các từ này thành một danh sách và gửi vị trí trong danh sách. Phần này tốn $\big\lceil \log \binom{1000}{100} \big\rceil = \lceil 464.42 \rceil = 465$ bit.

Tổng là 475 bit. Bên đọc biết $n$. Nhờ 10 bit đầu tiên, bên đọc tìm được $k = 100$, và khi đó biết phần thứ hai dài bao nhiêu.

## Vừa đi vừa học

Phương pháp thứ nhất cần cả tệp trước khi có thể bắt đầu. Một bộ mã hóa ở đầu một đường dây điện thoại không thể chờ. Bộ mã hóa này có thể phỏng đoán xác suất của bit tiếp theo từ các bit mà nó đã thấy. Giả sử cho tới lúc này có $a$ số 0 và $b$ số 1. Ý tưởng đầu tiên là dùng tỉ lệ $\frac{b}{a + b}$ của các số 1. Nhưng tỉ lệ này không cho biết gì ở lúc bắt đầu, và sau các bit 000 nó cho số 1 xác suất 0. Nếu sau đó số 1 xuất hiện, thì không từ mã nào ứng với văn bản. Vì vậy ta cộng một nửa vào mỗi số đếm: bit tiếp theo là 1 với xác suất
$$ \frac{b + \frac12}{a + b + 1} , $$ {#eq:lziv-first-rule}
và là 0 với xác suất $\frac{a + \frac12}{a + b + 1}$. Bit đầu tiên nhận các xác suất $\frac12, \frac12$. Sau các bit 000, số 1 có xác suất $\frac{1/2}{4} = \frac18$. @fig:lziv-opening cho thấy phỏng đoán này dọc theo một văn bản.

Bên đọc không cần ta gửi các số đếm. Khi đọc bit tiếp theo, bên đọc đã có mọi bit đứng trước bit đó. Vậy bên đọc tính được cùng hai xác suất ấy và có thể đi theo bộ mã hóa số học.

::: example ex:lziv-four-bits (Bốn bit)
Văn bản 0010 nhận các xác suất $\frac12$, $\frac{3/2}{2} = \frac34$, $\frac{1/2}{3} = \frac16$ và $\frac{5/2}{4} = \frac58$. Tích của chúng là $\frac12 \cdot \frac34 \cdot \frac16 \cdot \frac58 = \frac5{128}$. Văn bản 1000 cũng nhận $\frac12 \cdot \frac14 \cdot \frac12 \cdot \frac58 = \frac5{128}$. Các xác suất trên đường đi khác nhau, còn tích thì như nhau.
:::

Vậy thứ tự của các bit không quan trọng, và @sec:lziv-kt chứng minh điều này. Với tệp của ta, tích của 1000 xác suất là $2^{-474.31}$, dù thứ tự của các bit thế nào. Mã số học biến tích này thành một từ mã gồm $\lceil 474.31 \rceil + 1 = 476$ bit.

## Cái giá

Trước khi làm tròn, cả hai phương pháp phải trả nhiều hơn mốc 469.0 từ 5 đến 6 bit, và việc làm tròn thêm ít hơn 2 bit. Bảng sau lặp lại phép tính này cho các độ dài khác, luôn với một phần mười là số 1. Các số trong bảng là các lôgarit trước khi làm tròn: $\log (n + 1) + \log \binom nk$ cho phương pháp thứ nhất, và lôgarit của nghịch đảo của tích cho phương pháp thứ hai.

| $n$ | Biết xác suất | Đếm trước | Vừa đi vừa học | Số bit thêm | $\frac12 \log n$ |
| --- | --- | --- | --- | --- | --- |
| 100 | 46.90 | 50.64 | 50.56 | 3.66 | 3.32 |
| 1000 | 469.00 | 474.39 | 474.31 | 5.31 | 4.98 |
| 10000 | 4689.96 | 4697.01 | 4696.93 | 6.97 | 6.64 |
| 100000 | 46899.56 | 46908.28 | 46908.19 | 8.63 | 8.30 |

Nếu văn bản dài gấp mười lần, thì số bit thêm tăng 1.66 bit, và đây là $\frac12 \log 10$. Cái giá của việc không biết xác suất là khoảng $\frac12 \log n$ bit. Tính trên mỗi chữ cái, cái giá này là $\frac{\log n}{2n}$, và nó dần tới 0. @sec:lziv-kt chỉ ra rằng phương pháp thứ hai không bao giờ phải trả nhiều hơn hẳn mức này, và @sec:lziv-price chỉ ra rằng không phương pháp nào trả ít hơn hẳn mức này.

Một số chưa biết thì dễ. Một văn bản thật có các chữ cái phụ thuộc vào những chữ cái đứng trước chúng, và ta không biết sự phụ thuộc này lùi xa đến đâu. Từ @sec:lziv-parsing trở đi, ta nghiên cứu các mã không cần biết điều đó.

::: check chk:lziv-opening
1. Tính tích cho văn bản 0100, và so sánh với @ex:lziv-four-bits.
2. Một tệp có 1000 số 0. Phương pháp thứ nhất cần bao nhiêu bit?
3. Vì sao bộ mã hóa chỉ được dùng các bit đứng trước bit hiện tại cho phỏng đoán của mình?
:::
