---
title: Phép chia nhiều chữ số
source: content/S4-big-numbers/06-long-division/index.md
source_hash: "60e928a2"
translator: agent
reviewed_by: ""
---

Thư viện của trường có 936 cuốn sách mới. Số sách đó được chia cho 6 lớp của trường, và lớp nào cũng phải nhận được số sách bằng nhau. “Mỗi lớp nhận được bao nhiêu cuốn sách?” Lan hỏi.

Ben nghĩ nhanh. “Mỗi lớp nhận 100 cuốn,” bạn ấy nói. “Như vậy là 600 cuốn, và còn lại 336 cuốn.” Đến đây bạn ấy vẫn đúng, nhưng bạn ấy không biết làm gì với 336 cuốn sách còn lại.

Kim lấy các khối cơ số mười: 9 trăm, 3 chục và 6 đơn vị. Bạn ấy đặt ra 6 cái khay, mỗi lớp một khay, rồi chia đều các khối. Cuối cùng mỗi khay có 1 trăm, 5 chục và 6 đơn vị, như trong @fig:s4-ldiv-opening. “Mỗi lớp nhận được 156 cuốn sách,” bạn ấy nói.

::: figure fig:s4-ldiv-opening {fig=s4-ldiv-opening width=1}
Số 936 bằng các khối cơ số mười, chia đều vào 6 khay. Mỗi khay nhận được 1 trăm, 5 chục và 6 đơn vị, tức là 156.
:::

Lan thử lại đáp số bằng một phép nhân nhiều chữ số của Chương 5: $156 \times 6 = 936$. Vậy không thiếu cuốn nào và cũng không thừa cuốn nào.

Cách của Ben là một khởi đầu tốt. Bạn ấy đưa cho mỗi lớp 100 cuốn, rồi bạn ấy có thể đưa thêm 50 cuốn, rồi thêm 6 cuốn nữa. Các khối của Kim cũng làm đúng như vậy, mỗi lần một hàng. Trong chương này bạn học cách viết cách chia của Kim lên giấy. Cách viết này dùng được cho 936 cuốn sách, và cũng dùng được cho $9072$ cuốn sách.

## Mục tiêu

Trong chương này bạn học cách:

- chia đều một số lớn bằng các khối cơ số mười, từ hàng trăm đến hàng đơn vị, và đổi phần còn lại thành mười lần số đó ở hàng tiếp theo;
- chia một số lớn cho một số có một chữ số trên giấy, bằng phép chia nhiều chữ số, như $936 \div 6 = 156$;
- viết một chữ số 0 ở thương khi một hàng quá nhỏ để chia, như $816 \div 8 = 102$;
- thử lại một phép chia bằng một phép nhân: thương nhân với số chia, cộng với số dư, bằng số bị chia;
- chia cho một số có hai chữ số, và tìm mỗi chữ số bằng một ước lượng, như $936 \div 12 = 78$;
- quyết định số dư có nghĩa là gì trong một bài toán.

## Trước khi bắt đầu

Bạn biết các phép tính [[division|phép chia]] trong bảng cửu chương (S3, Chương 6). Bạn biết chia có dư, như $14 \div 4 = 3 \text{ r } 2$, và bạn biết rằng số dư nhỏ hơn số mà ta chia cho (S3, Chương 7). Bạn biết trừ theo cột (S2, Chương 6). Bạn biết nhân các số lớn theo cột (Chương 5), và bạn biết nhân với 10 và với 100 (Chương 4).

::: note {for=parents}
Chương này xây dựng cách chia viết trên giấy từ việc chia đều bằng các khối cơ số mười. Trẻ chia hàng trăm trước, đổi các trăm còn lại thành chục, chia các chục, và cứ thế tiếp tục. Phép chia nhiều chữ số viết trên giấy là bản ghi lại cách chia đều này. Hãy để trẻ dùng các khối hoặc hình vẽ cho đến khi mỗi bước viết trên giấy đều có nghĩa. Có hai điểm cần chú ý: chữ số 0 ở thương khi một hàng quá nhỏ để chia, và cách chọn mỗi chữ số khi số chia có hai chữ số. Mỗi phép chia đều kết thúc bằng một phép nhân để thử lại.
:::
