---
title: Hai dữ kiện trong một câu chuyện
source: content/S14-linear-functions/04-two-points/03-tpt-stories.md
source_hash: "d44a31aa"
translator: agent
reviewed_by: ""
---

Thu treo một túi 2 kg vào một lò xo, và lò xo dài 14 cm. Với một túi 5 kg, nó dài 20 cm. Với các vật nặng không quá lớn, chiều dài của một lò xo là một hàm số bậc nhất của khối lượng vật treo. Vậy hai dữ kiện này cho ta cả quy tắc. Khi không treo gì, lò xo dài bao nhiêu? Với 3 kg, nó dài bao nhiêu? Trong mục này, ta chuyển hai dữ kiện của một câu chuyện thành một quy tắc bậc nhất, và đọc ý nghĩa của các số trong đó.

## Hai giá trị xác định một hàm số bậc nhất

Một hàm số bậc nhất $f(x) = mx + b$ có hai số, $m$ và $b$. Vậy ta chờ đợi rằng hai dữ kiện là đủ để tìm chúng. Mệnh đề sau nói điều này bằng ngôn ngữ của hàm số. Nó suy ra từ @thm:tpt-two-points.

::: proposition prop:tpt-two-values (Hai giá trị xác định một hàm số bậc nhất)
Cho $x_1 \neq x_2$, và cho $y_1$ và $y_2$ là hai số bất kỳ. Có đúng một hàm số bậc nhất $f(x) = mx + b$ với $f(x_1) = y_1$ và $f(x_2) = y_2$. Đặc biệt, hai hàm số bậc nhất có cùng giá trị tại hai đầu vào khác nhau là cùng một hàm số.
:::

::: proof
Điều kiện $f(x_1) = y_1$ nói rằng điểm $(x_1, y_1)$ nằm trên đồ thị của $y = mx + b$. Điều kiện $f(x_2) = y_2$ nói điều tương tự cho $(x_2, y_2)$. Theo @thm:tpt-two-points, có đúng một phương trình $y = mx + b$ mà đồ thị chứa cả hai điểm. Vậy có đúng một hàm số như vậy.

Bây giờ cho $f$ và $g$ là hai hàm số bậc nhất với $f(x_1) = g(x_1)$ và $f(x_2) = g(x_2)$. Gọi các giá trị này là $y_1$ và $y_2$. Khi đó $f$ và $g$ đều có các giá trị $y_1$ và $y_2$ tại $x_1$ và $x_2$. Chỉ có một hàm số bậc nhất như vậy, nên $f = g$.
:::

Phần thứ hai có ích như một phép kiểm tra. Nếu hai người tìm được hai công thức cho cùng một câu chuyện, và các công thức cho cùng giá trị tại hai đầu vào, thì các công thức là như nhau. Một giá trị thì không đủ: các đường thẳng $y = x + 1$ và $y = 2x$ cho cùng giá trị tại $x = 1$, nhưng chúng khác nhau.

## Lò xo

::: example ex:tpt-spring (Chiều dài của một lò xo)
Lò xo dài 14 cm khi treo vật 2 kg và dài 20 cm khi treo vật 5 kg. Tìm quy tắc cho chiều dài $L$ của nó, tính bằng cm, khi treo vật $w$ kg. @fig:tpt-spring biểu diễn hai dữ kiện và đường thẳng.

Bước 1. Viết các dữ kiện thành các điểm $(w, L)$: $(2, 14)$ và $(5, 20)$.

Bước 2. Hệ số góc là $\frac{20 - 14}{5 - 2} = \frac{6}{3} = 2$.

Bước 3. Tìm $b$ từ một điểm: $14 = 2 \times 2 + b$, nên $b = 10$.

Bước 4. Quy tắc là $L = 2w + 10$.

Bước 5. Kiểm tra bằng dữ kiện còn lại: $2 \times 5 + 10 = 20$.
:::

::: figure fig:tpt-spring {fig=s14-tpt-spring width=0.55}
Chiều dài của lò xo: 14 cm với 2 kg và 20 cm với 5 kg. Đường thẳng qua hai điểm cắt trục thẳng đứng tại 10, chiều dài khi không treo gì. Hệ số góc 2 của nó cho biết mỗi ki-lô-gam kéo dãn lò xo thêm 2 cm.
:::

Bây giờ ta đọc các số của quy tắc. Hệ số góc 2 có đơn vị “cm cho mỗi kg”: mỗi ki-lô-gam thêm vào làm lò xo dài thêm 2 cm. Tung độ gốc, trên trục $L$, là 10: đó là chiều dài khi $w = 0$, tức là khi không treo gì, lò xo dài 10 cm. Với 3 kg, lò xo dài $2 \times 3 + 10 = 16$ cm.

Quy tắc chỉ có nghĩa với $w \geq 0$, và một lò xo thật sẽ bị biến dạng dưới một vật quá nặng. Mục 4 sẽ trở lại với những giới hạn như vậy.

## Độ C và độ F

Có hai thang đo nhiệt độ. Nước đông đặc ở 0 độ C, tức là 32 độ F. Nước sôi ở 100 độ C, tức là 212 độ F. Việc đổi từ thang này sang thang kia là một hàm số bậc nhất, nên hai dữ kiện này cho ta quy tắc.

::: example ex:tpt-temperature (Từ độ C sang độ F)
Tìm quy tắc $F = mC + b$ cho một nhiệt độ $C$ độ C.

Bước 1. Các dữ kiện là các điểm $(C, F) = (0, 32)$ và $(100, 212)$.

Bước 2. Hệ số góc là $\frac{212 - 32}{100 - 0} = \frac{180}{100} = \tfrac{9}{5}$.

Bước 3. Điểm thứ nhất nằm trên trục thẳng đứng, nên $b = 32$.

Bước 4. Quy tắc là $F = \tfrac{9}{5}C + 32$.

Bước 5. Kiểm tra: $\tfrac{9}{5} \times 100 + 32 = 180 + 32 = 212$.
:::

Hệ số góc $\tfrac{9}{5}$ cho biết nhiệt độ tăng 5 độ trên thang độ C thì tăng 9 độ trên thang độ F.

## Dữ kiện trong một bảng

Đôi khi một câu chuyện cho nhiều hơn hai dữ kiện, trong một bảng. Khi đó trước hết ta phải hỏi xem các dữ kiện có nằm trên cùng một đường thẳng hay không. Phép thử của Chương 2 trả lời câu hỏi này: các điểm nằm trên một đường thẳng khi và chỉ khi hệ số góc từ điểm thứ nhất đến mỗi điểm khác đều như nhau. Đây là bảng giá thuê xe đạp, với số giờ dùng và giá tiền.

| Số giờ $x$ | 1 | 3 | 4 | 6 |
|---|---|---|---|---|
| Giá $y$ | 9 | 17 | 21 | 29 |

Từ $(1, 9)$, hệ số góc đến ba điểm kia là $\frac{17 - 9}{3 - 1} = 4$, $\frac{21 - 9}{4 - 1} = 4$ và $\frac{29 - 9}{6 - 1} = 4$. Chúng đều bằng nhau, nên bốn điểm nằm trên một đường thẳng. Hệ số góc là 4, và $9 = 4 \times 1 + b$ cho $b = 5$. Quy tắc là $y = 4x + 5$: một khoản phí cố định 5 và 4 cho mỗi giờ.

::: example ex:tpt-not-line (Một phản ví dụ)
Một cái cây cao 3 m sau 1 năm, 5 m sau 2 năm và 11 m sau 4 năm. Hệ số góc từ $(1, 3)$ đến $(2, 5)$ là 2, nhưng hệ số góc từ $(1, 3)$ đến $(4, 11)$ là $\frac{8}{3}$. Các hệ số góc khác nhau, nên ba điểm không nằm trên một đường thẳng, và không có quy tắc bậc nhất nào khớp với cả ba dữ kiện. Nếu chỉ dùng hai dữ kiện đầu, ta sẽ được quy tắc $y = 2x + 1$, và nó cho $2 \times 4 + 1 = 9$ m sau 4 năm, không phải 11 m. Hai dữ kiện xác định một quy tắc bậc nhất, nhưng chúng không thể cho ta biết câu chuyện có phải là bậc nhất hay không.
:::

::: pitfall pit:tpt-first-value (Giá trị đầu tiên không phải là giá trị lúc bắt đầu)
Lan đọc bảng giá thuê xe đạp và nói: “Phí cố định là 9, vì giá đầu tiên là 9.” Nhưng 9 là giá cho 1 giờ, không phải cho 0 giờ. Phí cố định là tung độ gốc, giá trị tại $x = 0$, và ở đây nó là 5. Cột đầu tiên của một bảng thường không phải là cột ứng với 0. Hãy tìm $b$ từ phương trình, hoặc lùi lại một bước của bảng: ít hơn một giờ thì ít hơn 4.
:::

::: check chk:tpt-stories
1. Một thợ sửa ống nước lấy 70 cho một việc 2 giờ và 130 cho một việc 5 giờ. Tìm quy tắc tính tiền công, và nói ý nghĩa của hệ số góc và tung độ gốc.
2. Một cây nến cao 16 cm sau 2 giờ và cao 10 cm sau 5 giờ. Tìm quy tắc cho chiều cao của nó, và tìm chiều cao của nó lúc vừa được thắp.
3. Các điểm của bảng sau có nằm trên một đường thẳng không? $x$: 2, 4, 7; $y$: 1, 6, 13.
4. Các công thức $y = 3(x - 2) + 5$ và $y = 3x - 1$ cho cùng giá trị tại $x = 0$ và tại $x = 1$. Bạn có thể nói gì mà không cần khai triển công thức thứ nhất?
:::
