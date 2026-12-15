---
title: Giữa hai điểm và bên ngoài hai điểm
source: content/S14-linear-functions/04-two-points/04-tpt-between.md
source_hash: "3ee9ef41"
translator: agent
reviewed_by: ""
---

Mai đo một cây đậu cho một dự án khoa học. Vào ngày 4, cây cao 12 cm, và vào ngày 8, cây cao 20 cm. Ngày 5 bạn ấy bị ốm và không đo. Bạn ấy nên ghi chiều cao nào cho ngày 5? Bạn ấy không thể biết chiều cao thật. Nhưng bạn ấy có thể đoán khá tốt: bạn ấy giả sử rằng cây lớn với một tỉ suất không đổi giữa hai lần đo. Khi đó các điểm của các ngày 4, 5 và 8 nằm trên một đường thẳng, và đường thẳng qua hai điểm đã biết cho giá trị còn thiếu. Trong mục này, ta học loại phỏng đoán này.

## Đọc giữa hai giá trị

::: definition def:tpt-interpolation (Nội suy tuyến tính) {lean="none: the school name for the value at x of the line through two known points, used as an estimate; it is the affine combination of the two values with the weights of x between x1 and x2"}
Cho $(x_1, y_1)$ và $(x_2, y_2)$ là hai điểm đã biết với $x_1 < x_2$, và cho $x$ là một số nằm giữa $x_1$ và $x_2$. **Nội suy tuyến tính** ước lượng giá trị tại $x$ bằng giá trị tại $x$ của đường thẳng qua hai điểm đã biết.
:::

Chữ “nội” trong “nội suy” nghĩa là “bên trong”, như trong “nội địa”; phần “inter” của từ tiếng Anh “interpolation” cũng nghĩa là “ở giữa”. Nội suy tuyến tính cho một ước lượng, không phải một sự kiện. Nó chính xác khi câu chuyện là bậc nhất, và nó gần đúng khi câu chuyện gần như bậc nhất giữa hai điểm.

::: example ex:tpt-plant (Ngày bị thiếu)
Ước lượng chiều cao của cây của Mai vào ngày 5. @fig:tpt-between biểu diễn hai lần đo và đường thẳng.

Bước 1. Các điểm đã biết là $(4, 12)$ và $(8, 20)$.

Bước 2. Hệ số góc là $\frac{20 - 12}{8 - 4} = \frac{8}{4} = 2$. Cây lớn 2 cm mỗi ngày.

Bước 3. Từ ngày 4 đến ngày 5 là 1 ngày, nên chiều cao tăng $2 \times 1 = 2$ cm.

Bước 4. Ước lượng cho ngày 5 là $12 + 2 = 14$ cm.
:::

::: figure fig:tpt-between {fig=s14-tpt-between width=0.6}
Hai lần đo của Mai, 12 cm vào ngày 4 và 20 cm vào ngày 8, và đường thẳng qua chúng. Ước lượng cho ngày 5 là chiều cao của đường thẳng tại ngày 5, tức là 14 cm. Phần đường thẳng giữa hai lần đo được vẽ nét liền, phần còn lại vẽ nét đứt.
:::

Ở Bước 3, ta đi từ điểm đã biết $(4, 12)$ theo hệ số góc. Đây chính là dạng điểm và hệ số góc của Mục 1, nói bằng lời: $y - 12 = 2(x - 4)$, nên tại $x = 5$ ta được $y = 12 + 2 \times 1 = 14$.

## Phần quãng đã đi

Có một cách thứ hai để nhìn ước lượng này. Ngày 5 là 1 ngày trong 4 ngày từ ngày 4 đến ngày 8. Vậy nó ở $\tfrac{1}{4}$ quãng đường. Chiều cao tăng tổng cộng 8 cm, và $\tfrac{1}{4}$ của số đó là 2 cm. Vậy ước lượng lại là $12 + 2 = 14$ cm. Mệnh đề sau nói rằng cách này luôn dùng được.

::: proposition prop:tpt-share (Phần quãng đã đi)
Cho $(x_1, y_1)$ và $(x_2, y_2)$ là hai điểm với $x_1 \neq x_2$, và cho $x$ là một số bất kỳ. Đặt
$$t = \frac{x - x_1}{x_2 - x_1}.$$
Khi đó giá trị tại $x$ của đường thẳng qua hai điểm là $y_1 + t \times (y_2 - y_1)$.
:::

::: proof
Theo @thm:tpt-two-points, đường thẳng có hệ số góc $m = \frac{y_2 - y_1}{x_2 - x_1}$, và nó đi qua $(x_1, y_1)$. Theo @thm:tpt-point-slope, giá trị của nó tại $x$ là
$$y = y_1 + m(x - x_1) = y_1 + \frac{y_2 - y_1}{x_2 - x_1} \times (x - x_1) = y_1 + \frac{x - x_1}{x_2 - x_1} \times (y_2 - y_1) = y_1 + t \times (y_2 - y_1).$$
:::

Số $t$ cho biết $x$ đã đi được bao xa trên quãng từ $x_1$ đến $x_2$. Nó bằng 0 tại $x_1$, bằng 1 tại $x_2$, và nằm giữa 0 và 1 khi $x$ nằm giữa hai số đó. Hai sự kiện suy ra ngay.

::: proposition prop:tpt-middle (Điểm giữa và khoảng giá trị)
Cho $x_1 < x_2$, và cho $y$ là giá trị tại $x$ của đường thẳng qua $(x_1, y_1)$ và $(x_2, y_2)$.

1. Tại điểm giữa $x = \frac{x_1 + x_2}{2}$, giá trị là trung bình cộng $\frac{y_1 + y_2}{2}$.
2. Với $x$ nằm giữa $x_1$ và $x_2$, giá trị $y$ nằm giữa $y_1$ và $y_2$.
:::

::: proof
1. Tại điểm giữa, $x - x_1 = \frac{x_2 - x_1}{2}$, nên $t = \tfrac{1}{2}$. Theo @prop:tpt-share, $y = y_1 + \tfrac{1}{2}(y_2 - y_1) = \tfrac{1}{2}y_1 + \tfrac{1}{2}y_2 = \frac{y_1 + y_2}{2}$.

2. Với $x_1 \leq x \leq x_2$, ta có $0 \leq x - x_1 \leq x_2 - x_1$, và do đó $0 \leq t \leq 1$. Vậy $y - y_1 = t \times (y_2 - y_1)$ là một phần của toàn bộ thay đổi $y_2 - y_1$, với cùng dấu. Nếu $y_2 \geq y_1$, thì $0 \leq y - y_1 \leq y_2 - y_1$, nên $y_1 \leq y \leq y_2$. Nếu $y_2 < y_1$, cùng các bước đó với các dấu đảo lại cho $y_2 \leq y \leq y_1$.
:::

Phần thứ hai nói rằng một ước lượng bằng nội suy tuyến tính không bao giờ ra khỏi khoảng giữa hai giá trị đã biết. Đây là một phép kiểm tra tốt. Nếu ước lượng của bạn cho ngày 5 là 25 cm, nhiều hơn 20 cm của ngày 8, bạn sẽ biết rằng mình đã mắc lỗi.

## Khi câu chuyện không phải là bậc nhất

Nội suy tuyến tính giả sử một tỉ suất không đổi giữa hai điểm. Khi tỉ suất thay đổi, ước lượng chỉ là một ước lượng.

::: example ex:tpt-square (Một phản ví dụ)
Một hình vuông cạnh 2 cm có diện tích 4 cm vuông, và một hình vuông cạnh 4 cm có diện tích 16 cm vuông. Theo @prop:tpt-middle, nội suy tuyến tính ước lượng diện tích ứng với cạnh 3 cm là trung bình cộng $\frac{4 + 16}{2} = 10$ cm vuông. Diện tích thật là $3 \times 3 = 9$ cm vuông. Diện tích không phải là một hàm số bậc nhất của cạnh, nên ước lượng lệch 1. Ước lượng vẫn nằm trong khoảng đúng, giữa 4 và 16.
:::

## Bên ngoài hai điểm

Đường thẳng qua hai điểm kéo dài mãi về cả hai phía. Vậy ta cũng có thể dùng nó bên ngoài hai điểm đã biết. Cách này gọi là ngoại suy, từ chữ Latinh “extra”, bên ngoài; chữ “ngoại” trong tiếng Việt cũng nghĩa là “bên ngoài”. Ngoại suy rủi ro hơn nội suy nhiều.

::: example ex:tpt-child (Một đứa trẻ lớn mãi)
Một đứa trẻ cao 86 cm lúc 2 tuổi và 114 cm lúc 6 tuổi. Đường thẳng qua $(2, 86)$ và $(6, 114)$ có hệ số góc $\frac{28}{4} = 7$ cm mỗi năm. Lúc 8 tuổi, nó cho $114 + 7 \times 2 = 128$ cm, một phỏng đoán khá hợp lý. Lúc 30 tuổi, nó cho $86 + 7 \times 28 = 282$ cm. @fig:tpt-beyond vẽ đường thẳng này. Không ai cao 282 cm. Trẻ em lớn nhanh, rồi chậm lại, rồi ngừng lớn. Tỉ suất 7 cm mỗi năm chỉ đúng trong một số năm.
:::

::: figure fig:tpt-beyond {fig=s14-tpt-beyond width=0.7}
Đường thẳng qua các chiều cao 86 cm lúc 2 tuổi và 114 cm lúc 6 tuổi. Gần hai lần đo, nó cho các phỏng đoán khá hợp lý. Ở xa bên ngoài chúng, nó cho 282 cm lúc 30 tuổi, điều không thể xảy ra. Chiều cao thật của một người ngừng tăng ở gần mức chấm chấm, khoảng 170 cm.
:::

::: pitfall pit:tpt-far (Ở xa bên ngoài dữ liệu)
Minh dựng một đường thẳng qua hai dữ kiện và dùng nó ở xa bên ngoài chúng. Bản thân đường thẳng thì đúng, nhưng câu chuyện có thể thay đổi tỉ suất bên ngoài hai dữ kiện. Lò xo của Mục 3 bị hỏng dưới một vật quá nặng, và một đứa trẻ sẽ ngừng lớn. Trước khi tin vào một ước lượng bên ngoài dữ liệu của bạn, hãy hỏi xem tỉ suất không đổi có còn hợp lý ở đó không. Bên trong dữ liệu, nội suy tuyến tính thường an toàn. Ở xa bên ngoài, nó có thể vô lý.
:::

::: check chk:tpt-between
1. Một chiếc ô tô có 40 lít nhiên liệu ở km 100 của một chuyến đi và 25 lít ở km 250. Ước lượng lượng nhiên liệu ở km 160.
2. Dùng phần quãng đã đi để tìm giá trị tại $x = 5$ của đường thẳng qua $(2, 7)$ và $(8, 1)$.
3. Một thị trấn có 4,000 người vào năm 2000 và 5,000 người vào năm 2010. Ước lượng số dân vào năm 2005. Ước lượng của bạn có phải là một sự kiện không?
4. Với đường thẳng của Câu 3, ước lượng số dân vào năm 2200. Vì sao ước lượng này đáng ngờ?
:::
