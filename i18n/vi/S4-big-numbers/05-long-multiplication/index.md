---
title: Phép nhân nhiều chữ số
source: content/S4-big-numbers/05-long-multiplication/index.md
source_hash: "421ea900"
translator: agent
reviewed_by: ""
---

Hội trường của trường có một sàn mới lát gạch vuông. Lan, Ben và Kim đếm số viên gạch dọc theo một bức tường: có 46 viên. Dọc theo bức tường kia có 25 viên. “Trên sàn có bao nhiêu viên gạch?” Lan hỏi. Hãy nhìn @fig:s4-lmul-opening.

::: figure fig:s4-lmul-opening {fig=s4-lmul-opening width=1}
Sàn hội trường: 46 viên gạch theo chiều dọc và 25 viên gạch theo chiều ngang. Cứ sau mười viên gạch lại có một đường kẻ đậm hơn. Ben có một đáp án và Kim có một đáp án khác.
:::

Sàn có 25 hàng, mỗi hàng 46 viên gạch, nên đáp án là $46 \times 25$. Ben viết hai số theo cột. Bạn ấy tính $46 \times 5 = 230$ và $46 \times 2 = 92$, rồi cộng chúng lại: $230 + 92 = 322$. Kim tìm được 1150.

Lan nhìn lại sàn nhà. “Nhìn các đường kẻ đậm này,” bạn ấy nói. “Có hơn 20 hàng, và mỗi hàng có hơn 40 viên gạch. 20 hàng, mỗi hàng 40 viên gạch, là 800 viên gạch. Vậy sàn có hơn 800 viên gạch, và 322 là quá nhỏ.”

Lan nói đúng, và đáp án của Kim đúng. Nhưng cách của Ben gần như là cách đúng. Bạn ấy mắc một lỗi nhỏ, và nhiều người học cũng mắc đúng lỗi đó. Trong chương này bạn học cách nhân các số lớn trên giấy, và bạn học vì sao mỗi bước lại đúng. Đến cuối chương, bạn có thể tự tìm ra lỗi của Ben.

## Mục tiêu

Trong chương này bạn học cách:

- nhân một số có ba hoặc bốn chữ số với một số có một chữ số theo cột, như $3 \times 246 = 738$;
- nhân hai số có hai chữ số bằng một lưới bốn phần, như $24 \times 15 = 360$;
- nhân hai số có hai chữ số theo cột, bằng phép nhân nhiều chữ số, như $46 \times 25 = 1150$;
- giải thích vì sao dòng thứ hai của một phép nhân nhiều chữ số có tận cùng là 0;
- nhân một số có ba hoặc bốn chữ số với một số có hai chữ số, như $4836 \times 27 = 130\,572$;
- kiểm tra một tích bằng một ước lượng, và bằng cách đổi chỗ hai thừa số.

## Trước khi bắt đầu

Bạn biết các bảng nhân (S3, Chương 3 và 5). Bạn biết nhân một số có hai chữ số với một số có một chữ số bằng lưới và theo cột, và bạn biết nhớ các chục mới (S3, Chương 8). Bạn biết rằng có thể đổi chỗ các [[factor|thừa số]]: $3 \times 4 = 4 \times 3$ (S3, Chương 4). Bạn biết tìm diện tích của một hình chữ nhật trên giấy kẻ ô vuông (S3, Chương 9). Trong sách này bạn đã nhân với 10, 100 và 1000, và bạn đã nhân số tròn chục với số tròn chục, như $30 \times 40 = 1200$ (Chương 4). Bạn biết cộng các số lớn theo cột (S2, Chương 4).

::: note {for=parents}
Chương này xây dựng cách nhân viết từ hình ảnh một hình chữ nhật. Trước hết trẻ tách một số lớn theo các hàng của nó và nhân mỗi hàng với một số có một chữ số, như ở S3. Sau đó trẻ tách cả hai số của $46 \times 25$ thành chục và đơn vị, và tách hình chữ nhật thành bốn phần với các tích 800, 120, 200 và 30. Phép nhân nhiều chữ số đặt các phần này vào hai dòng: $46 \times 5 = 230$ và $46 \times 20 = 920$. Lỗi thường gặp là viết 92 ở dòng thứ hai, như Ben. Chữ số 2 của 25 là 2 chục, nên dòng đó là 920, và chữ số 0 giữ chỗ cho hàng đơn vị. Ở mỗi dòng thứ hai, hãy hỏi trẻ “Chữ số 2 có giá trị bao nhiêu?” Một ước lượng nhanh cũng có ích: $46 \times 25$ lớn hơn $40 \times 20 = 800$, nên 322 không thể đúng.
:::
