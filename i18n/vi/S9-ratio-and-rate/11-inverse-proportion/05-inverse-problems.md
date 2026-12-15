---
title: "Giải các bài toán tỉ lệ nghịch"
source: content/S9-ratio-and-rate/11-inverse-proportion/05-inverse-problems.md
source_hash: "57a539e7"
translator: agent
reviewed_by: ""
---

Một trại hè của trường có lương thực cho 6 người trong 10 ngày. Sau 2 ngày, thêm 2 người nữa vào nhóm. Lương thực còn đủ dùng thêm bao nhiêu ngày? Bài toán này có một sự thay đổi ở giữa, nên chỉ công thức $y = c \div x$ thì chưa đủ. Nhưng một ý tưởng giải được nó và tất cả các bài toán khác của mục này: hãy tìm tổng lượng trước.

## Tìm tổng lượng trước

Tích không đổi của một quan hệ tỉ lệ nghịch là tổng lượng của câu chuyện. Khi bạn biết tổng lượng, mỗi câu hỏi trở thành một phép chia.

::: proposition prop:ivp-total-first (Tìm tổng lượng trước)
Giả sử $x$ và $y$ tỉ lệ nghịch, và biết một cặp $(x_1, y_1)$. Khi đó với mỗi giá trị $x_2$ của đại lượng thứ nhất, giá trị tương ứng của đại lượng thứ hai là $y_2 = (x_1 \times y_1) \div x_2$.
:::

::: proof
Các đại lượng tỉ lệ nghịch, nên tích như nhau với mọi cặp: $x_2 \times y_2 = x_1 \times y_1$. Chia cả hai vế cho $x_2$, là số lớn hơn 0. Ta được $y_2 = (x_1 \times y_1) \div x_2$.
:::

Cách làm có ba bước. Thứ nhất, hãy hỏi kết quả nên lớn hơn hay nhỏ hơn. Thứ hai, hãy tìm tổng lượng $x_1 \times y_1$ và gọi tên đơn vị của nó. Thứ ba, hãy chia tổng lượng cho giá trị mới. Một đơn vị như “ngày công” hay “suất ăn một ngày” giúp bạn thấy tổng lượng có nghĩa gì.

## Người làm việc và số ngày

::: example ex:ivp-workers (Những người thợ xây một bức tường)
Sáu người thợ xây xây một bức tường trong 8 ngày. 4 người thợ xây mất bao lâu? Giả sử mọi người thợ đều làm việc với cùng một [[rate|tỉ suất]], mỗi ngày.

Bước 1. Ít thợ hơn thì mất nhiều thời gian hơn, nên kết quả lớn hơn 8 ngày.

Bước 2. Tổng lượng là $6 \times 8 = 48$ ngày công. Đây là khối lượng công việc của bức tường.

Bước 3. Bốn người thợ chia nhau khối lượng đó: $48 \div 4 = 12$ ngày.

Bước 4. Kiểm tra: 12 lớn hơn 8, như Bước 1 đã nói, và $4 \times 12 = 48$.
:::

## Vận tốc và thời gian

::: example ex:ivp-train (Một đoàn tàu chậm hơn)
Một đoàn tàu đi từ thành phố này đến thành phố khác với vận tốc 90 km/h trong 4 giờ. Vào một ngày có sửa chữa đường ray, nó chỉ có thể đi với vận tốc 60 km/h. Chuyến đi mất bao lâu?

Bước 1. Một đoàn tàu chậm hơn thì mất nhiều thời gian hơn, nên kết quả lớn hơn 4 giờ.

Bước 2. Tổng lượng là quãng đường: $90 \times 4 = 360$ km.

Bước 3. Với vận tốc 60 km/h: $360 \div 60 = 6$ giờ.

Giả thiết là đoàn tàu đi với cùng một vận tốc trong suốt chuyến đi. Một đoàn tàu thật đi chậm hơn khi khởi hành và khi dừng, nên 6 giờ là một ước lượng tốt, không phải một thời gian chính xác.
:::

## Số người và số ngày ăn

Bây giờ hãy quay lại trại hè. @fig:ivp-food vẽ lương thực thành các ô vuông: một ô vuông là lương thực cho một người trong một ngày.

::: figure fig:ivp-food {fig=s9-ivp-food width=1}
Lương thực của trại hè dưới dạng các ô vuông, một ô vuông cho một người trong một ngày. Có $6 \times 10 = 60$ ô vuông. Trong 2 ngày đầu, 6 người ăn 12 ô vuông. 48 ô vuông còn lại nuôi 8 người trong 6 ngày.
:::

::: example ex:ivp-food-steps (Lương thực cho một trại hè)
Một trại hè có lương thực cho 6 người trong 10 ngày. Sau 2 ngày, thêm 2 người nữa đến. Lương thực còn đủ dùng thêm bao nhiêu ngày?

Bước 1. Tìm tổng lượng lương thực: $6 \times 10 = 60$ suất ăn một ngày.

Bước 2. Trong 2 ngày đầu, 6 người ăn $6 \times 2 = 12$ suất ăn một ngày.

Bước 3. Lương thực còn lại là $60 - 12 = 48$ suất ăn một ngày.

Bước 4. Bây giờ có $6 + 2 = 8$ người. Họ chia nhau lương thực còn lại: $48 \div 8 = 6$ ngày.

Lương thực đủ dùng thêm 6 ngày. Trại hè kéo dài tổng cộng $2 + 6 = 8$ ngày, không phải 10. Giả thiết là mỗi người ăn cùng một lượng mỗi ngày.
:::

Cách làm sai ở đây là tính $60 \div 8 = 7.5$ ngày. Nó quên lượng lương thực mà 6 người đã ăn trước khi những người khác đến. Các ô vuông của @fig:ivp-food cho thấy lí do: 2 cột đầu tiên đã hết.

## Kích thước và số viên gạch

Gạch lát một sàn nhà cho một tổng lượng thuộc loại khác: một diện tích. Gạch có một kích thước phủ kín sàn; gạch có kích thước lớn hơn phủ kín nó với ít viên hơn. @fig:ivp-tiles cho thấy một sàn nhà với ba kích thước gạch.

::: figure fig:ivp-tiles {fig=s9-ivp-tiles width=1}
Một sàn nhà 120 cm và 180 cm lát gạch vuông. (a) Gạch cạnh 20 cm: 6 hàng 9 viên, nên 54 viên. (b) Gạch cạnh 30 cm: 4 hàng 6 viên, nên 24 viên. (c) Gạch cạnh 60 cm: 2 hàng 3 viên, nên 6 viên.
:::

::: example ex:ivp-tiles (Gạch lát sàn)
Sàn nhà ở @fig:ivp-tiles có diện tích $120 \times 180 = 21{,}600$ xăng-ti-mét vuông.

- Một viên gạch 20 cm có diện tích $20 \times 20 = 400$ xăng-ti-mét vuông, và $21{,}600 \div 400 = 54$ viên.
- Một viên gạch 30 cm có diện tích 900 xăng-ti-mét vuông, và $21{,}600 \div 900 = 24$ viên.
- Một viên gạch 60 cm có diện tích 3600 xăng-ti-mét vuông, và $21{,}600 \div 3600 = 6$ viên.

Diện tích của một viên gạch và số viên gạch tỉ lệ nghịch: $400 \times 54$, $900 \times 24$ và $3600 \times 6$ đều bằng $21{,}600$.
:::

Hãy nhìn cạnh của một viên gạch thay vì diện tích của nó. Từ 30 cm đến 60 cm, cạnh gấp đôi, nhưng số viên gạch đi từ 24 xuống 6: nó được chia cho 4, không phải cho 2. Vậy cạnh của một viên gạch và số viên gạch không tỉ lệ nghịch. Diện tích của một viên gạch là đại lượng đi cùng với số viên gạch. Giả thiết là các viên gạch khít nhau, không có khe hở và không có viên gạch bị cắt.

## Các giả thiết

Mỗi bài toán của mục này dựa trên một giả thiết. Hãy viết nó ra cùng với kết quả.

- Người làm việc: mọi người làm việc với cùng một tỉ suất, và nhiều người hơn không làm vướng nhau.
- Vận tốc và thời gian: vận tốc không đổi trong suốt chuyến đi.
- Lương thực: mỗi người ăn cùng một lượng mỗi ngày.
- Gạch lát: các viên gạch phủ kín sàn, không có khe hở và không có viên gạch bị cắt.

Nếu một giả thiết sai, kết quả chỉ là một ước lượng. 1000 người thợ xây không thể xây một bức tường trong vài phút, vì họ không thể cùng đứng vừa cạnh bức tường.

::: pitfall pit:ivp-wrong-total (Sai tổng lượng)
Rosa đọc: “3 vòi nước bơm đầy một bể trong 20 phút. 5 vòi nước mất bao lâu?” Bạn ấy tính $3 + 20 = 23$ và $23 \div 5 = 4.6$ phút. Tổng lượng của một quan hệ tỉ lệ nghịch là một tích, không phải một tổng. Tổng lượng là $3 \times 20 = 60$ phút vòi, và 5 vòi mất $60 \div 5 = 12$ phút.
:::

::: check chk:ivp-problems
1. Tám người công nhân đào một con mương trong 15 ngày. 12 người công nhân mất bao nhiêu ngày? Hãy nói giả thiết của bạn.
2. Một xe buýt đi với vận tốc 75 km/h và mất 2 giờ. Nó phải đi nhanh bao nhiêu để mất 1.5 giờ?
3. Một con tàu có lương thực cho 20 thủy thủ trong 30 ngày. Sau 10 ngày, 4 thủy thủ rời tàu. Lương thực còn đủ dùng thêm bao nhiêu ngày?
4. Một bức tường được phủ bởi 72 viên gạch vuông cạnh 10 cm. Bao nhiêu viên gạch vuông cạnh 20 cm phủ kín cùng bức tường đó?
:::
