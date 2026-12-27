---
title: "Nửa bit cho mỗi bit"
source: content/P5-information-theory/11-rate-distortion/01-ratd-opening.md
source_hash: "e6fc0ae3"
translator: agent
reviewed_by: ""
---

Bạn tung một đồng xu cân đối 1000 lần và muốn lưu lại các kết quả. Nhưng bạn chỉ có chỗ cho 500 bit. Chương 1 nói rằng bạn không thể giữ mọi thứ, vì entropy là 1000 bit. Vậy bạn chấp nhận có lỗi, và bạn muốn càng ít lỗi càng tốt.

Ý tưởng đầu tiên là lưu 500 kết quả đầu và đoán các kết quả còn lại. Mỗi lần đoán sai với xác suất $\frac12$. Tính trung bình, cách này cho 250 lỗi, tức là một tỉ lệ sai 0.25.

Ta có thể làm tốt hơn không? Hãy xét một trường hợp nhỏ hơn, trong đó một bit được lưu cho ba kết quả.

::: example ex:ratd-three-bits (Ba lần tung trong một bit)
Nếu ta lưu bit đầu trong ba bit và đoán hai bit kia thì trung bình ta có 1 lỗi. Bây giờ hãy lưu giá trị *đa số* của ba bit, và trả lại ba bản sao của giá trị đó. Các từ 000 và 111 trở lại mà không có lỗi. Mỗi từ trong sáu từ còn lại có một bit khác với đa số của từ đó. Vậy số lỗi trung bình là $\frac68 = 0.75$, tức là một tỉ lệ sai 0.25.

Tốc độ là $\frac13$ trong cả hai trường hợp, còn tỉ lệ sai giảm từ 0.333 xuống 0.25.
:::

Cách lưu đa số dùng bit được lưu một cách tốt hơn. Cách thứ nhất nói toàn bộ sự thật về một vị trí và không nói gì về các vị trí khác. Cách thứ hai trải các lỗi ra mọi vị trí. Cái giá là một lời nói dối nhỏ về mỗi bit, và không vị trí nào phải đoán hoàn toàn mò mẫm.

Với 1000 bit, cùng ý tưởng này tiến xa hơn nhiều. Hãy điền vào một bảng $2^{500}$ từ, mỗi từ 1000 bit, tất cả đều bằng cách tung đồng xu. Để lưu một từ, ta tìm từ gần nhất trong bảng và giữ số thứ tự của từ gần nhất này. Số thứ tự này có 500 bit. Khoảng cách đến từ gần nhất là số lỗi.

::: proposition prop:ratd-random-table (Sai số của một bảng ngẫu nhiên) {lean="none: chưa có trong Mathlib"}
Lấy ngẫu nhiên $M$ từ, mỗi từ gồm $n$ bit cân đối, trong đó tất cả các bit độc lập. Gọi $V_t = 2^{-n} \sum_{k=0}^t \binom nk$ là xác suất để một từ ngẫu nhiên khác một từ cho trước ở nhiều nhất $t$ vị trí. Với mỗi từ $x^n$, khoảng cách trung bình đến từ gần nhất của bảng là
$$ \sum_{t=0}^{n-1} (1 - V_t)^M . $$ {#eq:ratd-random-table}
:::

::: proof
Gọi $N$ là khoảng cách nhỏ nhất. Biến này nhận giá trị trong $\{0, \ldots, n\}$, nên $\mathbb{E} N = \sum_{t=0}^{n-1} \mathbb{P}(N > t)$. Biến cố $N > t$ nói rằng mỗi từ trong $M$ từ độc lập có khoảng cách lớn hơn $t$ đến $x^n$. Biến cố này có xác suất $(1 - V_t)^M$.
:::

Chương trình tính tổng này với $M = 2^{n/2}$, tức là với nửa bit cho mỗi bit.

| $n$ | 10 | 20 | 100 | 1000 | 10000 |
| --- | --- | --- | --- | --- | --- |
| số lỗi trung bình | 1.84 | 3.06 | 12.19 | 111.72 | 1102.5 |
| tỉ lệ sai | 0.1845 | 0.1531 | 0.1219 | 0.1117 | 0.1103 |

Vậy 500 bit đủ cho 1000 kết quả với trung bình 112 lỗi, chứ không phải 250. Ta đã không hề suy nghĩ khi chọn bảng. Một bảng tốt hơn có thể cho ít lỗi hơn. Ít hơn bao nhiêu? Câu trả lời là một trong các kết quả của chương này: tính trung bình, không có phương pháp nào cho ít hơn 110.02 lỗi. Tỉ lệ $D = 0.11003$ là nghiệm của phương trình
$$ 1 - h(D) = \frac12 , $$ {#eq:ratd-half}
trong đó $h$ là entropy nhị phân. Với các từ có độ dài bất kỳ, tỉ lệ sai không thể nhỏ hơn số này, và với các từ dài, ta có thể đến gần số này tùy ý.

Có một cái giá phải trả, như trong Chương 9. Không ai có thể tìm kiếm trong một bảng có $2^{500}$ hàng. Định lý cho ta biết điều gì có thể làm được. Định lý không cho ta biết cách làm nhanh.

## Một lý thuyết cần những gì

Ví dụ trên có ba thành phần, và mỗi thành phần đều có thể thay đổi.

- *Nguồn.* Các lần tung độc lập với nhau. Các nguồn khác có các phân phối khác, chẳng hạn một đồng xu với xác suất 0.2 hoặc một biến chuẩn.
- *Cách đo thiệt hại.* Ta đã đếm các bit sai. Với một nhiệt độ, bình phương của hiệu tự nhiên hơn, còn với một từ có chỗ trống, một chữ cái bị thiếu gây hại ít hơn một chữ cái sai.
- *Các câu trả lời.* Bộ giải mã có thể dùng những chữ cái mà nguồn không có, chẳng hạn “không biết”.

@sec:ratd-function định nghĩa hàm $R(D)$ cho tất cả các trường hợp này. @sec:ratd-converse chứng minh rằng không có mã nào làm tốt hơn hàm này, và @sec:ratd-coding chứng minh rằng có những mã đạt tới hàm này.

::: check chk:ratd-opening
1. Bạn có một bit cho năm bit cân đối và lưu giá trị đa số. Tỉ lệ sai trung bình là bao nhiêu? So sánh với cách lưu bit đầu tiên.
2. Một đồng xu cho mặt ngửa với xác suất 0.1. Bạn không lưu gì cả. Trong trường hợp tốt nhất, tỉ lệ sai của bạn là bao nhiêu?
3. Tính @eq:ratd-random-table với $n = 2$ và $M = 2$.
:::
