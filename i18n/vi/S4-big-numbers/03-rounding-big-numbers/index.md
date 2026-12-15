---
title: Khoảng bao nhiêu? Làm tròn số
source: content/S4-big-numbers/03-rounding-big-numbers/index.md
source_hash: "dc95b1b2"
translator: agent
reviewed_by: ""
---

Lan, Ben và Kim đi xem một trận bóng đá ở thị trấn của các bạn ấy. Cuối trận, tấm bảng lớn của sân vận động cho biết có bao nhiêu người đến xem. Hãy nhìn @fig:s4-rnd4-opening.

::: figure fig:s4-rnd4-opening {fig=s4-rnd4-opening width=1}
Tấm bảng của sân vận động cho biết số người chính xác: $24\,873$. Ngày hôm sau, tờ báo của thị trấn viết “Khoảng $25\,000$ người đến xem trận đấu”.
:::

Ngày hôm sau, Ben đọc tờ báo của thị trấn. “Báo viết là có khoảng $25\,000$ người đến xem,” bạn ấy nói. “Nhưng tấm bảng ghi $24\,873$. Tờ báo viết sai à?”

“Không sai đâu,” Kim nói. “Báo viết là khoảng. $25\,000$ thì dễ nhớ, và nó gần với $24\,873$.”

“Gần đến mức nào?” Lan hỏi. Bạn ấy đếm thêm từ $24\,873$: thêm 127 nữa thì được $25\,000$. “Với nhiều người như thế thì như vậy là gần,” bạn ấy nói.

Tờ báo đã làm tròn con số. Ở S2 bạn đã làm tròn các số đến số tròn chục gần nhất và số tròn trăm gần nhất. Trong chương này bạn làm tròn các số lớn đến số tròn nghìn, tròn chục nghìn, tròn trăm nghìn và tròn triệu gần nhất.

## Mục tiêu

Trong chương này bạn học cách:

- làm tròn một số đến số tròn chục, tròn trăm hoặc tròn nghìn gần nhất, bằng tia số và bằng các chữ số;
- làm tròn các số lớn đến số tròn chục nghìn, tròn trăm nghìn hoặc tròn triệu gần nhất;
- chỉ nhìn một chữ số, chữ số ngay sau hàng làm tròn, và chỉ làm tròn một lần;
- làm tròn một số như 9960, trong đó các chữ số 9 biến thành 0;
- tìm mọi số được làm tròn thành một số cho trước;
- đọc các số đã làm tròn trên báo chí.

## Trước khi bắt đầu

Bạn biết làm tròn một số không quá 1000 đến số tròn chục gần nhất và số tròn trăm gần nhất, và bạn biết rằng một số ở giữa được làm tròn lên (S2, Chương 7). Bạn biết đọc các số lớn theo từng nhóm ba chữ số và nói được giá trị của mỗi chữ số (Chương 2).

::: note {for=parents}
Làm tròn là đặt một số đơn giản vào chỗ của một số chính xác: bội gần nhất của 10, 100, 1000, v.v. Tia số cho thấy vì sao quy tắc đúng, còn các chữ số cho một cách làm nhanh. Có ba lỗi hay gặp. Lỗi thứ nhất là cắt bỏ các chữ số thay vì làm tròn, nên 4372 thành 4300. Lỗi thứ hai là làm tròn từng bước từ bên phải, nên 4349 thành 4350 rồi thành 4400. Lỗi thứ ba là quên các chữ số 0, nên $24\,873$ làm tròn đến số tròn nghìn gần nhất lại thành 25. Hãy đề nghị trẻ nói ra hai số mà số đó nằm giữa trước khi chọn.
:::
