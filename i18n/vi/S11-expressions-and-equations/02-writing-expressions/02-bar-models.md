---
title: Mô hình thanh
source: content/S11-expressions-and-equations/02-writing-expressions/02-bar-models.md
source_hash: "3bdcec40"
translator: agent
reviewed_by: ""
---

Ana có một số viên bi. Ben có số bi gấp ba lần Ana, còn Cara có nhiều hơn Ana 5 viên. Cả ba bạn có tất cả bao nhiêu viên bi? Gọi số bi của Ana là $n$. Khi đó bạn có thể vẽ mỗi số thành một thanh, như @fig:wri-bar-parts.

::: figure fig:wri-bar-parts {fig=s11-wri-bar-parts width=0.7}
Ana có $n$ viên bi, Ben có $3n$ và Cara có $n + 5$. Thanh của Ben gồm ba bản sao của thanh của Ana. Thanh của Cara gồm thanh của Ana và một phần dài 5. Gộp lại, các thanh chứa năm bản sao của $n$ và phần 5.
:::

Hãy đếm các phần trong hình. Có năm thanh dài $n$ và một phần dài 5. Vậy cả ba bạn có tất cả $5n + 5$ viên bi. Nếu Ana có 6 viên bi thì ba bạn có $5 \cdot 6 + 5 = 35$ viên. Kiểm tra lại với câu chuyện: $6 + 18 + 11 = 35$.

## Thanh cho các số

::: definition def:wri-bar-model (Mô hình thanh) {lean="none: a school picture for numbers; Lean states the expressions that the picture gives"}
**Mô hình thanh** là một hình vẽ trong đó mỗi số của câu chuyện là một thanh, tức là một hình chữ nhật dài. Thanh của số lớn hơn thì dài hơn, và các số bằng nhau có các thanh bằng nhau. Một tổng là một hàng các thanh nối đuôi nhau. Mô hình thanh còn được gọi là **sơ đồ băng giấy**.
:::

Mô hình thanh không cần độ dài chính xác. Nó cần đúng các phần: các bản sao của cùng một thanh phải trông giống nhau, và thanh của số lớn hơn phải dài hơn.

::: example ex:wri-bar-steps (Cách vẽ mô hình thanh)
Leo có $n$ tấm thẻ. Mia có ít hơn Leo 7 tấm thẻ. Viết số thẻ mà cả hai bạn có.

Bước 1. Vẽ một thanh cho số mà bạn gọi là $n$. Ở đây đó là thanh của Leo.

Bước 2. Vẽ mỗi số còn lại dựa vào thanh đầu tiên. Thanh của Mia là thanh của Leo bỏ đi một phần dài 7, như @fig:wri-bar-compare. Mia có $n - 7$ tấm thẻ.

Bước 3. Ghép các thanh lại và đọc ra biểu thức. Cả hai bạn có $n + (n - 7)$ tấm thẻ, tức là $2n - 7$.

Bước 4. Thử với một số. Nếu Leo có 15 tấm thẻ thì Mia có $15 - 7 = 8$, và cả hai có $23$. Biểu thức cho $2 \cdot 15 - 7 = 23$.
:::

::: figure fig:wri-bar-compare {fig=s11-wri-bar-compare width=0.6}
Leo có $n$ tấm thẻ. Thanh của Mia là thanh của Leo bỏ đi một phần dài 7, nên Mia có $n - 7$ tấm thẻ. Phần nét đứt cho thấy phần mà Mia không có.
:::

## Một bài toán từ Ai Cập

Con người đã viết các bài toán về số chưa biết bằng lời từ rất lâu trước khi dùng chữ. Bài toán 24 của cuộn giấy cói Rhind, một cuộn sách Ai Cập, viết: “Một lượng cộng với một phần tư của lượng đó thành 15. Lượng đó là bao nhiêu?” [@oconnor2000c]. Mô hình thanh biến lời văn này thành một hình vẽ, như @fig:wri-rhind.

::: figure fig:wri-rhind {fig=s11-wri-rhind width=0.6}
Bài toán 24 của cuộn giấy cói Rhind dưới dạng mô hình thanh. Lượng $x$ gồm bốn phần bằng nhau, và một phần tư của $x$ là thêm một phần cùng cỡ. Năm phần đó tạo thành $15$.
:::

::: example ex:wri-rhind (Bài toán 24 với mô hình thanh)
Bước 1. Biểu thức. Gọi lượng cần tìm là $x$. Lời văn cho $x + \frac{x}{4}$, và số này bằng 15.

Bước 2. Thanh. Chia thanh của $x$ thành bốn phần bằng nhau. Một phần tư của $x$ là thêm một phần nữa. Khi đó cả hàng có năm phần bằng nhau.

Bước 3. Một phần. Năm phần bằng 15, nên một phần là $15 \div 5 = 3$.

Bước 4. Lượng cần tìm. Lượng $x$ gồm bốn phần, tức là $4 \cdot 3 = 12$. Thử lại: $12 + \frac{12}{4} = 12 + 3 = 15$.
:::

## Một câu chuyện không vẽ được bằng thanh

Nhiệt độ lúc giữa trưa là $t$ độ. Ban đêm nhiệt độ thấp hơn 10 độ. Biểu thức là $t - 10$. Nếu $t = 4$ thì nhiệt độ ban đêm là $4 - 10 = -6$ độ. Một thanh không thể thể hiện điều này, vì thanh cho $-6$ sẽ cần một độ dài âm. Mô hình thanh dùng được cho các lượng như số bi, số thẻ và độ dài. Với các số nhỏ hơn không, hãy dùng trục số như @fig:wri-less-than.

::: pitfall pit:wri-bar-copies (Thanh cho ba lần một số)
Một số người học vẽ $3n$ thành một thanh dài với độ dài tùy ý. Khi đó hình vẽ không giúp bạn đếm được. Hãy vẽ $3n$ thành ba bản sao của thanh $n$, đặt cạnh nhau, như thanh của Ben ở @fig:wri-bar-parts. Tương tự, thanh cho $n - 7$ phải ngắn hơn thanh của $n$, và thanh cho $n + 5$ phải dài hơn.
:::

::: check chk:wri-bars
1. Sara có $s$ euro. Tim có số tiền gấp đôi Sara, còn Uma có ít hơn Sara 4 euro. Vẽ các thanh, và viết số tiền của cả ba bạn.
2. Ở @fig:wri-bar-compare, Leo có 20 tấm thẻ. Mia có bao nhiêu tấm thẻ?
3. Dùng mô hình thanh: một số cộng với một phần ba của nó được 20. Tìm số đó.
:::
