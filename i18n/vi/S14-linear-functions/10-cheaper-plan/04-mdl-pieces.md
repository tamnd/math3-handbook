---
title: "Mô hình từng khúc và giới hạn của một mô hình"
source: content/S14-linear-functions/10-cheaper-plan/04-mdl-pieces.md
source_hash: "25805aa7"
translator: agent
reviewed_by: ""
---

Một công ty điện lực thu 2 cho mỗi ki-lô-oát giờ trong 100 ki-lô-oát giờ đầu tiên của một tháng, và 3 cho mỗi ki-lô-oát giờ vượt quá 100. Một gia đình dùng 160 ki-lô-oát giờ. Hóa đơn là bao nhiêu? 100 ki-lô-oát giờ đầu tiên tốn $2 \times 100 = 200$, và 60 ki-lô-oát giờ còn lại tốn $3 \times 60 = 180$. Vậy hóa đơn là 380. Tỉ suất thay đổi tại 100, nên một đường thẳng không mô tả được toàn bộ hóa đơn.

## Hai tỉ suất nối với nhau

Với $x \leq 100$, hóa đơn là $y = 2x$. Với $x \geq 100$, hóa đơn là 200 cho 100 đơn vị đầu tiên và 3 cho mỗi đơn vị trong $x - 100$ đơn vị còn lại: $y = 200 + 3(x - 100) = 3x - 100$. Cả hai quy tắc đều cho 200 tại $x = 100$. @fig:mdl-pieces cho thấy hóa đơn là hai khúc của các đường thẳng nối với nhau tại $(100, 200)$.

::: figure fig:mdl-pieces {fig=s14-mdl-pieces width=0.65}
Hóa đơn tiền điện: khúc của $y = 2x$ từ 0 đến 100 ki-lô-oát giờ, và khúc của đường thẳng dốc hơn $y = 3x - 100$ sau 100. Hai khúc nối với nhau tại $(100, 200)$. Đường nét đứt kéo dài khúc thứ nhất, và nó nằm dưới hóa đơn khi dùng nhiều hơn 100 ki-lô-oát giờ.
:::

::: proposition prop:mdl-pieces (Hai tỉ suất nối với nhau)
Một phương án thu $a$ cho mỗi đơn vị tới $k$ đơn vị, và $b$ cho mỗi đơn vị vượt quá $k$. Khi đó chi phí của $x$ đơn vị là $y = ax$ với $0 \leq x \leq k$, và
$$y = bx - (b - a)k$$
với $x \geq k$. Cả hai quy tắc đều cho $ak$ tại $x = k$.
:::

::: proof
Với $x \leq k$, mỗi đơn vị trong $x$ đơn vị đều tốn $a$, nên $y = ax$. Với $x \geq k$, $k$ đơn vị đầu tiên tốn $ak$, và mỗi đơn vị trong $x - k$ đơn vị còn lại tốn $b$. Vậy $y = ak + b(x - k) = bx - bk + ak = bx - (b - a)k$. Tại $x = k$, điều này cho $bk - bk + ak = ak$, giống với $ak$ từ quy tắc thứ nhất.
:::

Vậy hóa đơn không có bước nhảy tại $k$. Mỗi khúc là một mô hình tuyến tính, với các đầu vào riêng của nó. Để dùng mô hình, trước hết hãy quyết định khúc nào đúng.

::: example ex:mdl-bill (Một hóa đơn 290)
Một gia đình trả 290 tiền điện trong một tháng. Gia đình đã dùng bao nhiêu ki-lô-oát giờ?

Bước 1. Quyết định khúc. Khúc thứ nhất cho nhiều nhất là $2 \times 100 = 200$. Hóa đơn 290 lớn hơn 200, nên gia đình đã dùng nhiều hơn 100 ki-lô-oát giờ, và khúc thứ hai đúng.

Bước 2. Giải $3x - 100 = 290$. Điều này cho $3x = 390$ và $x = 130$.

Bước 3. Kiểm tra: 100 ki-lô-oát giờ đầu tiên tốn 200, và 30 ki-lô-oát giờ còn lại tốn 90. Tổng là 290. Gia đình đã dùng 130 ki-lô-oát giờ.
:::

::: example ex:mdl-one-line (Một phản ví dụ: một đường thẳng cho hóa đơn)
Mai có hai hóa đơn, 100 cho 50 ki-lô-oát giờ và 380 cho 160 ki-lô-oát giờ, và bạn ấy vẽ đường thẳng qua $(50, 100)$ và $(160, 380)$. Hệ số góc của nó là $\frac{280}{110} = \frac{28}{11}$, không phải một tỉ suất của công ty. Tại 100 ki-lô-oát giờ, đường thẳng của bạn ấy cho khoảng 227, nhưng hóa đơn là 200. Tỉ suất của hóa đơn thay đổi tại 100, nên không một đường thẳng nào khớp với nó. Với cách kiểm tra các bước bằng nhau của Chương 1: từ 0 đến 100, hóa đơn tăng 200, nhưng từ 100 đến 200, nó tăng 300.
:::

## Giới hạn của một mô hình

Một mô hình là một hàm số cùng với một câu chuyện. Trước khi dùng một mô hình, ta hỏi ba câu hỏi.

- Những đầu vào nào có nghĩa? Số áp phích là một số tự nhiên, và bể chỉ có nước trong 24 phút đầu tiên.
- Tỉ suất có như nhau với tất cả các đầu vào này không? Nếu nó thay đổi, như với tiền điện, ta cần các khúc.
- Đơn vị của đầu vào có phải là đơn vị của tỉ suất không? Một tỉ suất cho mỗi giờ cần thời gian tính bằng giờ.

Câu hỏi cuối cùng là nguồn gốc thường gặp nhất của các lỗi.

::: pitfall pit:mdl-units (Phút thay cho giờ)
Một tiệm cho thuê xe đạp thu 5 lúc bắt đầu và 12 cho mỗi giờ: $y = 12x + 5$ với $x$ tính bằng giờ. Bao thuê một chiếc xe đạp trong 45 phút và tính $12 \times 45 + 5 = 545$. Nhưng 45 phút là $\frac{3}{4}$ giờ, nên chi phí là $12 \times \frac{3}{4} + 5 = 14$. Hãy đổi đầu vào sang đơn vị của tỉ suất trước. Với $t$ phút, mô hình là $y = 12 \times \frac{t}{60} + 5 = \frac{t}{5} + 5$.
:::

::: check chk:mdl-pieces
1. Với phương án tiền điện của mục này, hãy tìm hóa đơn cho 80 ki-lô-oát giờ và cho 120 ki-lô-oát giờ.
2. Một gia đình trả 350 tiền điện. Gia đình đã dùng bao nhiêu ki-lô-oát giờ?
3. Một công ty cấp nước thu 6 cho mỗi mét khối trong 10 mét khối đầu tiên của một tháng và 9 cho mỗi mét khối vượt quá 10. Hãy viết hóa đơn với $x \geq 10$ bằng @prop:mdl-pieces, và kiểm tra rằng hai quy tắc cho cùng một giá trị tại 10.
4. Một mô hình cho chi phí của một chuyến đi thuyền là $y = 20x + 10$, với $x$ tính bằng giờ. Một chuyến đi 30 phút tốn bao nhiêu?
:::
