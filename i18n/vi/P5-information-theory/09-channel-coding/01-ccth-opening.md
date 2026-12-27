---
title: "Lặp lại ba lần là lãng phí"
source: content/P5-information-theory/09-channel-coding/01-ccth-opening.md
source_hash: "954a9996"
translator: agent
reviewed_by: ""
---

Một đường truyền vô tuyến lật mỗi bit với xác suất 0.1, và mỗi lần lật độc lập với các lần khác. Bạn muốn gửi một trang gồm 5000 bit. Khi không có bảo vệ, khoảng 500 bit đến nơi bị sai. Bạn có thể làm gì?

Ý tưởng đầu tiên là nói mọi thứ nhiều lần. Gửi mỗi bit ba lần, và để đa số trong ba bit nhận được quyết định.

::: example ex:ccth-repetition (Nói lại lần nữa)
Một bit được gửi $n$ lần, với $n$ lẻ, đến nơi bị sai nếu hơn một nửa số bản sao của bit bị lật. Với $n = 3$, điều này có xác suất $3 \cdot 0.1^2 \cdot 0.9 + 0.1^3 = 0.028$. Cũng tổng đó của phân phối nhị thức cho các hàng khác. Một trang bị sai nếu ít nhất một trong 5000 bit của trang bị sai.

| số bản sao $n$ | tốc độ $\frac1n$ | bit sai | trang sai | số lần dùng kênh cho một trang |
| --- | --- | --- | --- | --- |
| 1 | 1 | 0.1 | 1.000 | 5000 |
| 3 | 0.333 | 0.028 | 1.000 | 15000 |
| 5 | 0.2 | 0.00856 | 1.000 | 25000 |
| 11 | 0.0909 | 0.000296 | 0.772 | 55000 |
| 19 | 0.0526 | 0.00000393 | 0.0195 | 95000 |

Cần mười chín bản sao thì trang mới đúng với xác suất 0.98. Khi đó đường truyền phải làm việc lâu gấp 19 lần so với khi không có bảo vệ.
:::

Bảng cho thấy một sự đánh đổi. Sai số dần tới 0 khi số bản sao tăng, theo @thm:hoeffding. Nhưng tốc độ $\frac1n$ cũng dần tới 0. Với một $n$ cố định, sai số của một bit ít nhất là $0.1^n > 0$, là xác suất để mọi bản sao đều bị lật. Vậy với các phép lặp lại, một sai số rất nhỏ buộc ta phải chịu một tốc độ rất nhỏ, và không có gì trong bảng gợi ý rằng có một sự đánh đổi tốt hơn.

Định lý Shannon nói rằng có một sự đánh đổi tốt hơn. Dung lượng của kênh này là $1 - h(0.1) = 0.531$ bit trên mỗi lần dùng kênh. Định lý hứa rằng mỗi tốc độ nhỏ hơn 0.531 đều đủ cho mỗi mức sai số, dù mức đó nhỏ đến đâu. Lấy tốc độ 0.5. Khi đó 10000 lần dùng kênh mang được cả trang. @sec:ccth-one-shot chỉ ra rằng một mã nào đó có cỡ này làm mất trang với xác suất không vượt quá 0.00066. Mười chín bản sao cần 95000 lần dùng kênh, và xác suất có một trang sai của chúng lớn gấp khoảng 30 lần.

@fig:ccth-repetition so sánh hai thế giới. Phép lặp lại đi theo các điểm về phía góc. Định lý mở ra toàn bộ dải ở bên trái dung lượng, xuống tận sai số 0.

## Phần lợi đến từ đâu

Một mã lặp bảo vệ riêng từng bit. Một mã tốt hơn bảo vệ nhiều bit cùng nhau. Hãy nhìn vào các từ gồm $n$ bit. Luật số lớn nói rằng nhiễu lật khoảng $0.1 n$ bit trong số đó, nên khoảng $2^{n h(0.1)}$ mẫu các lần lật có xác suất đáng kể. Quanh mỗi từ mã có một đám mây gồm khoảng $2^{n h(0.1)}$ từ đầu ra, và có tất cả $2^n$ từ đầu ra. Vậy nhiều nhất khoảng $2^{n (1 - h(0.1))}$ đám mây xếp vừa mà không chồng lên nhau.

Phép đếm này là ý tưởng của phần đảo trong Chương 8. Phép đếm nói rằng nhiều hơn $2^{nC}$ thông điệp thì không thể được. Phép đếm không nói rằng $2^{nR}$ thông điệp với $R < C$ thì được, vì ta còn phải đặt các đám mây. Câu trả lời của Shannon rất ngắn: đặt chúng ở đâu cũng được. Chọn các từ mã bằng cách tung đồng xu. Khi đó các đám mây chồng lên nhau ít đến mức trung bình của sai số trên mọi mã như vậy là nhỏ. Vậy ít nhất một mã là tốt.

Có một cái giá phải trả. Chứng minh không nêu tên một mã tốt nào, và một bộ giải mã so sánh đầu ra với mọi từ mã có quá nhiều việc phải làm. @sec:ccth-one-shot và @sec:ccth-exponent đo xem các từ phải dài bao nhiêu. @sec:ccth-linear và @sec:ccth-polar làm cho các mã đơn giản hơn, và cuối cùng ta xây dựng các mã cho kênh xóa mà máy tính có thể chạy được.

::: check chk:ccth-opening
1. Một bit đi ba lần qua kênh nhị phân đối xứng với nhiễu 0.2. Sai số của quyết định theo đa số là bao nhiêu?
2. Một bit đi $n$ lần qua kênh xóa với xác suất bị mất là $\alpha$. Khi nào bên nhận không thể biết được bit này? So sánh sai số khi $\alpha = 0.1$ và $n = 3$ với số trong bảng.
3. Một bit được gửi hai lần qua kênh ở đầu mục này, và khi hai đầu ra khác nhau, bên nhận tung một đồng xu cân đối. Chỉ ra rằng sai số lại là 0.1.
:::
