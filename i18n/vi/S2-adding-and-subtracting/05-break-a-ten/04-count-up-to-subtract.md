---
title: Đếm thêm để trừ
source: content/S2-adding-and-subtracting/05-break-a-ten/04-count-up-to-subtract.md
source_hash: "a7eb13b4"
translator: agent
reviewed_by: ""
---

Ben đọc một cuốn sách có 62 trang. Bạn ấy đã đọc 38 trang. Còn lại bao nhiêu trang? Bạn có thể tìm $62 - 38$ bằng một lần tách: 62 là 5 chục và 12 đơn vị, nên $12 - 8 = 4$ và $5 - 3 = 2$. Kết quả là 24. Sau đây là cách thứ hai, không cần tách gì cả.

Hãy nghĩ câu hỏi theo một cách khác: từ 38 lên đến 62 là bao xa? Vẽ một đường thẳng không ghi số nào, và đặt 38 gần đầu bên trái. Sau đó nhảy lên 62 bằng những bước dễ, như trong @fig:break-count-up.

::: figure fig:break-count-up {fig=s2-break-count-up width=0.85}
$62 - 38$ bằng cách đếm thêm trên một tia số trống: 2 từ 38 đến 40, 20 từ 40 đến 60, và 2 từ 60 đến 62.
:::

Trước hết, nhảy từ 38 đến số tròn chục tiếp theo là 40. Đó là một bước nhảy 2. Sau đó nhảy theo chục từ 40 đến 60. Đó là một bước nhảy 20. Cuối cùng, nhảy từ 60 đến 62. Đó là một bước nhảy 2. Cộng các bước nhảy: $2 + 20 + 2 = 24$. Vậy $62 - 38 = 24$, và Ben còn 24 trang. Cả hai cách đều cho 24.

::: proposition prop:brk-count-up (Đếm thêm để trừ)
Để lấy một số lớn trừ một số bé hơn, hãy đếm thêm từ số bé lên số lớn bằng các bước nhảy. Cộng độ dài các bước nhảy. Tổng đó là hiệu.
:::

::: proof (Vì sao lại như vậy)
Hãy nhìn $62 - 38$. Các bước nhảy đưa bạn từ 38 đến 62, nên $38 + 24 = 62$. Trong một nhóm phép tính, một phép cộng cũng cho ta một phép trừ: nếu $38 + 24 = 62$ thì $62 - 24 = 38$ và $62 - 38 = 24$. Hiệu cho biết hai số cách nhau bao xa (@sec:how-many-more).
:::

Đếm thêm là một cách hay khi hai số gần nhau. Hãy nhìn $503 - 497$. Nếu tách, bạn sẽ gặp một chữ số 0 ở giữa, và điều đó có trong Chương 6. Đếm thêm thì nhanh: từ 497 đến 500 là 3, và từ 500 đến 503 là thêm 3 nữa, như trong @fig:break-count-up-close. Vậy $503 - 497 = 6$.

::: figure fig:break-count-up-close {fig=s2-break-count-up-close width=0.55}
$503 - 497$ bằng cách đếm thêm: 3 để đến 500, rồi thêm 3 để đến 503.
:::

::: example ex:brk-sticker-book (Cuốn sổ hình dán)
Cuốn sổ hình dán của Lan có chỗ cho 75 hình dán. Trong sổ đã có 48 hình dán. Lan có thể dán thêm bao nhiêu hình nữa? Đếm thêm từ 48: 2 để đến 50, rồi 20 để đến 70, rồi 5 để đến 75. Đó là $2 + 20 + 5 = 27$. Lan có thể dán thêm 27 hình dán.
:::

Cách nào tốt nhất? Điều đó tùy vào các số. Khi lấy đi một số bé, như trong $91 - 6$, hãy dùng cách tách. Khi hai số gần nhau, như trong $81 - 79$, hãy đếm thêm. Hãy thử cả hai cách, và dùng cách kia để kiểm tra kết quả của bạn.

## Trò chơi: Tách và lấy

Bạn cần các khối cơ số mười, hoặc các bó mười que tính và que tính rời, và một con xúc xắc. Chơi với hai hoặc ba người. Mỗi người bắt đầu với 5 thanh: đó là 50. Mọi người lần lượt chơi.

Đến lượt mình, bạn gieo xúc xắc và lấy đi số khối nhỏ bằng số chấm trên xúc xắc. Nếu bạn không đủ khối nhỏ, hãy tách một thanh thành mười khối nhỏ trước. Sau đó nói to số mới của bạn. Những người khác kiểm tra lại. Nếu số chấm trên xúc xắc lớn hơn số bạn còn lại, bạn mất lượt đó. Người đầu tiên không còn gì là người thắng. @fig:break-game cho thấy một lượt chơi.

::: figure fig:break-game {fig=s2-break-game width=0.85}
Một lượt chơi. (a) Kim có 4 thanh và 3 khối nhỏ, và xúc xắc ra 5. (b) Bạn ấy tách một thanh thành mười khối nhỏ (màu trắng) và lấy đi 5 khối nhỏ.
:::

Trong @fig:break-game (a), Kim có 43, và xúc xắc ra 5. Bạn ấy chỉ có 3 khối nhỏ. Vậy bạn ấy tách một thanh, và bây giờ bạn ấy có 3 thanh và 13 khối nhỏ. Bạn ấy lấy đi 5 khối nhỏ, như trong @fig:break-game (b). Bạn ấy nói “38”. Những người khác kiểm tra: $43 - 5 = 38$.

::: check chk:brk-count-up
1. Tính $71 - 46$ bằng cách đếm thêm. Vẽ các bước nhảy.
2. Tính $302 - 296$ bằng cách đếm thêm.
3. Tính $81 - 79$. Với bạn, cách nào nhanh hơn: tách hay đếm thêm?
:::
