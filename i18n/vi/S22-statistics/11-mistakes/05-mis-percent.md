---
title: "Những phần trăm gây hiểu lầm"
source: content/S22-statistics/11-mistakes/05-mis-percent.md
source_hash: "2021b5f7"
translator: agent
reviewed_by: ""
---

Phần trăm dễ tính và cũng dễ đọc sai. Phần lớn các sai lầm với phần trăm đến từ việc cái toàn thể, tức là cơ sở, thay đổi mà không ai nói gì về điều đó. Mục này dùng [[percent-change|phần trăm thay đổi]] của S9.

## Điểm và phần trăm

::: definition def:mis-points (Điểm phần trăm)
Giả sử một tỉ lệ thay đổi từ $p_1\%$ thành $p_2\%$. Hiệu $p_2 - p_1$ là thay đổi tính bằng [[percentage-point|điểm phần trăm]], như ở @sec:sty-bias. Phần trăm thay đổi của tỉ lệ là $\frac{p_2 - p_1}{p_1} \cdot 100\%$.
:::

::: example ex:mis-points (Một lãi suất)
Một ngân hàng tăng lãi suất từ 4% lên 6%. Mức tăng là 2 điểm phần trăm. Phần trăm thay đổi của lãi suất là $\frac{6 - 4}{4} = 50\%$. Một bản tin nói “lãi suất tăng 2%” là không rõ ràng: 2% của 4% chỉ là 0.08 điểm phần trăm.
:::

Hai con số có thể kể những câu chuyện khác nhau. Một đảng tăng từ 2% lên 4% số phiếu chỉ được thêm 2 điểm phần trăm, nhưng phần của đảng đó đã tăng gấp đôi. Một bản tin cẩn thận cho cả hai con số, hoặc cho cả hai tỉ lệ.

## Nguy cơ tương đối và nguy cơ tuyệt đối

::: example ex:mis-risk (Một nguy cơ tăng gấp đôi)
Các con số của ví dụ này là bịa ra. Một nghiên cứu thấy rằng một loại thuốc làm tăng nguy cơ của một tác dụng phụ hiếm gặp từ 1 trên 10 000 người lên 2 trên 10 000 người. Một tiêu đề báo viết: “Thuốc làm tăng gấp đôi nguy cơ.” Đó là mức tăng 100%. Mức tăng tuyệt đối là 1 người trên 10 000, tức là 0.01 điểm phần trăm. Nếu thuốc ngăn được một bệnh nặng ở 1 trong mỗi 100 người dùng thuốc, lợi ích lớn gấp 100 lần tác hại.
:::

Tỉ số của hai nguy cơ, ở đây là 2, là nguy cơ tương đối; nó cho biết một mối liên hệ mạnh đến đâu. Hiệu của hai nguy cơ, ở đây là 0.0001, là điều quan trọng cho quyết định có dùng thuốc hay không. Một bản tin chỉ cho nguy cơ tương đối của một biến cố hiếm gặp làm một thay đổi nhỏ trông lớn.

## Các thay đổi nối tiếp nhau

Một giá tăng 50% rồi giảm 50%. Nó có trở lại chỗ ban đầu không? Không. Mệnh đề tiếp theo cho thấy vì sao.

::: proposition prop:mis-successive (Các thay đổi liên tiếp nhân với nhau)
Giả sử một đại lượng $x > 0$ thay đổi trước tiên $a \cdot 100\%$ rồi thay đổi $b \cdot 100\%$, với $a > -1$ và $b > -1$. Giá trị cuối cùng của nó là $x(1 + a)(1 + b)$. Thay đổi tổng cộng là $\bigl((1 + a)(1 + b) - 1\bigr) \cdot 100\% = (a + b + ab) \cdot 100\%$, chứ không phải $(a + b) \cdot 100\%$.
:::

::: proof
Một thay đổi $a \cdot 100\%$ biến $x$ thành $x + a x = x(1 + a)$. Thay đổi thứ hai tác động lên giá trị mới này, nên nó biến $x(1 + a)$ thành $x(1 + a)(1 + b)$. Khai triển cho $(1 + a)(1 + b) - 1 = a + b + ab$.
:::

Phần trăm thứ hai là phần trăm của một cơ sở mới. Đó là lý do các thay đổi nhân với nhau. Số hạng $ab$ là thay đổi của thay đổi. Nó nhỏ khi $a$ và $b$ nhỏ, nên với các phần trăm nhỏ, tổng $a + b$ là một xấp xỉ tốt. Với các phần trăm lớn thì không.

::: corollary cor:mis-up-down (Một mức tăng và một mức giảm bằng nhau)
Một mức tăng $p \cdot 100\%$ theo sau bởi một mức giảm $p \cdot 100\%$, với $0 < p < 1$, còn lại $1 - p^2$ của giá trị ban đầu. Vì vậy cuối cùng đại lượng thấp hơn lúc ban đầu.
:::

::: proof
Dùng @prop:mis-successive với $a = p$ và $b = -p$: $(1 + p)(1 - p) = 1 - p^2 < 1$.
:::

Một giá 200 euro tăng 50% thành 300 euro. Sau đó một mức giảm 50% lấy đi một nửa của 300, và còn lại 150 euro. Đó là $1 - 0.5^2 = 0.75$ của giá ban đầu. Một mức tăng 20% và một mức giảm 20% còn lại $1 - 0.04 = 0.96$ của giá ban đầu. Để xóa một mức tăng 25%, giá phải giảm 20%, vì $1.25 \cdot 0.8 = 1$.

::: proposition prop:mis-undo (Thay đổi xóa một thay đổi)
Nếu một đại lượng tăng $a \cdot 100\%$, với $a > 0$, thì mức giảm đưa nó trở lại là một mức giảm $\frac{a}{1 + a} \cdot 100\%$, nhỏ hơn $a \cdot 100\%$.
:::

::: proof
Ta cần $b$ với $(1 + a)(1 + b) = 1$, nên $1 + b = \frac{1}{1 + a}$ và $b = \frac{1}{1 + a} - 1 = -\frac{a}{1 + a}$. Vì $1 + a > 1$, phân số $\frac{a}{1 + a}$ nhỏ hơn $a$.
:::

::: pitfall pit:mis-mean-change (Trung bình của các phần trăm thay đổi)
Một quỹ tăng 10% trong một năm và giảm 10% trong năm tiếp theo. Một bản tin nói rằng thay đổi trung bình của nó qua hai năm là 0%. Nhưng theo @cor:mis-up-down, quỹ có giá trị bằng $0.99$ giá trị ban đầu: nó đã mất 1%. Trung bình của các phần trăm thay đổi không cho thay đổi tổng cộng. Thay vào đó, hãy nhân các hệ số $1 + a$.
:::

## Phần trăm với một cơ sở bị giấu

Một phần trăm chỉ có ý nghĩa khi đi cùng cơ sở của nó. Một câu như “60% các vụ tai nạn xảy ra trong vòng 10 km quanh nhà” nghe như một lời cảnh báo về những con đường gần nhà. Nhưng phần lớn việc lái xe diễn ra gần nhà, nên phần lớn các vụ tai nạn cũng xảy ra ở đó. Để so sánh mức nguy hiểm, ta cần tỉ lệ trên mỗi kilômét lái xe, chứ không phải phần của các vụ tai nạn. Tương tự, câu “một nửa số người đoạt một giải thưởng đã học ở trường A” cho biết rất ít cho đến khi ta biết bao nhiêu phần của tất cả các ứng viên đã học ở trường A.

Cùng câu hỏi đó giải thích dữ liệu Berkeley của Mục 2: 30.4% của nữ là một phần trăm của một cơ sở trộn lẫn sáu khoa với các tỉ lệ khác nhau.

::: check chk:mis-percent
1. Phần học sinh đi bộ đến trường giảm từ 30% xuống 24%. Hãy cho thay đổi tính bằng điểm phần trăm và tính bằng phần trăm.
2. Một chiếc áo sơ mi giá 40 euro. Giá được tăng 25% rồi giảm 25%. Tìm giá cuối cùng.
3. Dân số của một thị trấn giảm 20% trong mười năm. Sau đó dân số phải tăng bao nhiêu phần trăm để đạt lại cỡ cũ?
:::
