---
title: "Phép tính nào làm trước? Thứ tự thực hiện phép tính"
source: content/S4-big-numbers/07-which-comes-first/index.md
source_hash: "fe5b4e7f"
translator: agent
reviewed_by: ""
---

Ben đi hội chợ của trường. Bạn ấy mua 5 hình dán lẻ. Rồi bạn ấy mua 3 gói hình dán, mỗi gói có 4 hình dán. Hãy nhìn @fig:s4-ord-opening.

::: figure fig:s4-ord-opening {fig=s4-ord-opening width=1}
Các hình dán của Ben. Bên trái là 5 hình dán lẻ. Bên phải là 3 gói, mỗi gói có 4 hình dán.
:::

Ben viết số hình dán của mình trên một dòng: $5 + 3 \times 4$. Lan tính từ trái sang phải. “Năm với ba là 8, và 8 nhân 4 là 32,” bạn ấy nói. Kim đếm các hình dán trong hình. “Mình đếm được 17,” bạn ấy nói. Một dòng gồm các số và các dấu lại cho hai đáp số. Hai bạn không thể cùng đúng.

Kim nói đúng: Ben có 17 hình dán. Trong chương này bạn học vì sao, và bạn học cách dấu ngoặc làm thay đổi thứ tự.

## Mục tiêu

Trong chương này bạn học cách:

- nói vì sao một biểu thức phải có một giá trị;
- nhân và chia trước khi cộng và trừ;
- tính phần trong ngoặc trước;
- tính từ trái sang phải khi các dấu cùng một loại, như trong $20 - 5 - 3$ và $24 \div 4 \times 2$;
- viết một bài toán hai bước thành một biểu thức, có dấu ngoặc khi cần;
- dùng máy tính bỏ túi và biết máy có làm theo thứ tự này hay không.

## Trước khi bắt đầu

Bạn biết bảng cửu chương và các phép chia trong bảng (S3, Chương 3 đến 6). Bạn biết giải một bài toán hai bước, và bạn biết vẽ nó bằng sơ đồ đoạn thẳng (S3, Chương 11). Bạn biết cộng và trừ trên tia số (S2). Hãy chuẩn bị sẵn một vài vật để đếm hoặc cúc áo. Một chiếc máy tính bỏ túi sẽ giúp ích ở mục cuối.

::: note {for=parents}
Trong chương này trẻ học thứ tự thực hiện phép tính: trong ngoặc trước, rồi đến nhân và chia, rồi đến cộng và trừ, và các dấu cùng một loại thì tính từ trái sang phải. Thứ tự này là một quy ước, nhưng mỗi phần của nó đều có lý do, và chương sách cho thấy các lý do đó bằng vật để đếm và sơ đồ đoạn thẳng. Lỗi thường gặp nhất là lúc nào cũng tính từ trái sang phải, nên $5 + 3 \times 4$ thành 32. Lỗi thứ hai là làm tất cả các phép cộng trước tất cả các phép trừ, nên $20 - 5 + 3$ thành 12. Hãy đề nghị trẻ kể một câu chuyện cho biểu thức, và thử lại đáp số bằng câu chuyện đó. Một chiếc máy tính bỏ túi đơn giản tính từ trái sang phải, và đây là một điều thú vị để cùng nhau trao đổi.
:::
