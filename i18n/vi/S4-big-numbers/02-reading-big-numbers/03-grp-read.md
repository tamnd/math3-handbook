---
title: Đọc và viết các số lớn
source: content/S4-big-numbers/02-reading-big-numbers/03-grp-read.md
source_hash: "7ea33fa5"
translator: agent
reviewed_by: ""
---

Bạn đã đọc được mọi số từ 1 đến 999. Có các lớp, bạn chỉ cần thế để đọc những số lớn hơn nhiều.

## Đọc từng lớp, rồi nói tên lớp

Để đọc một số lớn, hãy bắt đầu từ bên trái. Đọc số ở lớp thứ nhất, rồi nói tên lớp. Sau đó làm như vậy với lớp tiếp theo. Không nói tên của lớp đơn vị. @fig:s4-grp-read cho thấy cách đọc $245\,368\,107$.

::: figure fig:s4-grp-read {fig=s4-grp-read width=0.9}
Đọc $245\,368\,107$ theo từng lớp: 245 triệu, 368 nghìn, 107.
:::

Vậy $245\,368\,107$ là “hai trăm bốn mươi lăm triệu ba trăm sáu mươi tám nghìn một trăm linh bảy”.

::: example ex:grp-read-aloud (Đọc to)
Đọc to $56\,020$ và $8\,400\,316$.

*Đáp án.* $56\,020$ có hai lớp, 56 và 020. Đọc là “năm mươi sáu nghìn không trăm hai mươi”. $8\,400\,316$ có ba lớp, 8, 400 và 316. Đọc là “tám triệu bốn trăm nghìn ba trăm mười sáu”.
:::

## Các chữ số 0 ở giữa một số

Bây giờ hãy đọc số trên tấm biển của Kim, $3\,040\,500$. Các lớp là 3, 040 và 500. Đọc lớp thứ nhất: “ba triệu”. Lớp tiếp theo là 040, tức là bốn mươi, nên đọc là “không trăm bốn mươi nghìn”. Lớp cuối là 500: “năm trăm”. Vậy số đó là “ba triệu không trăm bốn mươi nghìn năm trăm”.

Các chữ số 0 ở cuối một lớp không được đọc thành tiếng, nhưng chúng giữ chỗ cho các hàng. Hãy nhìn bảng trong @fig:s4-grp-zeros (a). Các chữ số 0 nói rằng không có trăm nghìn nào, không có nghìn nào, không có chục nào và không có đơn vị nào.

::: figure fig:s4-grp-zeros {fig=s4-grp-zeros width=1}
(a) $3\,040\,500$ trong bảng. (b) $5\,000\,207$ trong bảng. Các ô tô màu chứa chữ số 0. Một lớp gồm ba chữ số 0 thì không được đọc thành tiếng, nhưng phải viết đủ ba chữ số 0 của nó.
:::

Trong @fig:s4-grp-zeros (b), lớp nghìn là 000. Không có nghìn nào cả, nên ta không nói “nghìn”. Ta đọc $5\,000\,207$ là “năm triệu hai trăm linh bảy”.

## Từ chữ sang chữ số

Để viết một số từ chữ, hãy viết từng lớp một. Mỗi lớp sau lớp thứ nhất có ba chữ số. Điền chữ số 0 vào các hàng trống.

::: example ex:grp-words-to-digits (Viết bằng chữ số)
Viết bằng chữ số: “sáu triệu không trăm bảy mươi nghìn không trăm linh chín”.

*Đáp án.* Lớp triệu là 6. Lớp nghìn là bảy mươi, tức là 70, nhưng nó cần ba chữ số: 070. Lớp đơn vị là chín, tức là 9, nên nó là 009. Số đó là $6\,070\,009$. Nó có bảy chữ số, vì nó có hàng triệu.
:::

::: pitfall pit:grp-lost-zeros (Đừng làm mất các chữ số 0)
Lan nghe “năm triệu hai trăm linh bảy” và viết 5207. Nhưng 5207 nhỏ hơn mười nghìn, nên nó không có triệu nào. Một triệu có bảy chữ số, nên số đó phải có bảy chữ số. Lớp nghìn trống, và phải viết nó là 000: $5\,000\,207$.
:::

## Dạng khai triển

Ở S2, Chương 1, bạn đã viết một số ở [[expanded-form|dạng khai triển]]: tổng các giá trị của các chữ số của nó. Cách này cũng dùng được cho các số lớn. Bỏ qua các chữ số 0, vì chúng không có giá trị gì.

$$3\,040\,500 = 3\,000\,000 + 40\,000 + 500$$

@fig:s4-grp-expanded cho thấy điều này bằng các thẻ mũi tên. Mỗi thẻ ghi giá trị của một chữ số. Khi bạn đặt các thẻ chồng lên nhau, thẳng mép bên phải, các chữ số 0 của thẻ lớn bị các thẻ nhỏ che đi, và bạn thấy số đó.

::: figure fig:s4-grp-expanded {fig=s4-grp-expanded width=1}
(a) Ba thẻ mũi tên: $3\,000\,000$, $40\,000$ và 500. (b) Các thẻ chồng lên nhau, thẳng mép bên phải, cho thấy $3\,040\,500$.
:::

::: example ex:grp-from-expanded (Từ dạng khai triển trở lại)
Số nào là $2\,000\,000 + 600\,000 + 8000 + 30$?

*Đáp án.* Chữ số 2 ở hàng triệu, chữ số 6 ở hàng trăm nghìn, chữ số 8 ở hàng nghìn và chữ số 3 ở hàng chục. Mọi hàng khác đều là chữ số 0. Số đó là $2\,608\,030$.
:::

::: check chk:grp-read
1. Đọc to $407\,060$.
2. Viết bằng chữ số: “một triệu không trăm linh ba nghìn không trăm hai mươi”.
3. Viết $9\,050\,400$ ở dạng khai triển.
:::
