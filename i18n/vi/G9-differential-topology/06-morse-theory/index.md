---
title: "Lý thuyết Morse"
source: content/G9-differential-topology/06-morse-theory/index.md
source_hash: "def82fd3"
translator: agent
reviewed_by: ""
---

Một chiếc vòng đứng trên mặt bàn trong một bể cạn. Nước chảy vào chậm, và tại mỗi thời điểm bạn chỉ nhìn phần của chiếc vòng nằm dưới nước. Trong phần lớn thời gian, phần này lớn lên mà không đổi hình dạng. Tại bốn thời điểm, và không tại thời điểm nào khác, có điều gì đó xảy ra với nó, như trong @fig:mrse-opening. Từ một danh sách các thời điểm như thế, bạn có thể biết được bao nhiêu về một đa tạp?

::: figure fig:mrse-opening {fig=g9-mrse-opening width=1.0}
Một mặt xuyến ở năm mực nước, cùng với bốn điểm tới hạn của độ cao. Phần dưới nước là một đĩa, rồi một hình vành khăn, rồi một mặt xuyến có một lỗ thủng, và cuối cùng là cả mặt xuyến. Trong (c), đường mức có một điểm kép. Các điểm rỗng nằm ở phía mà ta không nhìn thấy.
:::

Chương này trả lời câu hỏi trên cho một hàm trên một đa tạp bất kỳ, khi các điểm tới hạn của hàm đều không suy biến. Giữa các giá trị tới hạn, hình dạng giữ nguyên, và tại một điểm tới hạn có một ô được dán vào. Vậy một danh sách các điểm tới hạn cho ta một phức tế bào, các cận cho đồng điều, và trong một số trường hợp cho chính đồng điều.

## Mục tiêu

Sau chương này bạn có thể:

- tìm các điểm tới hạn của một hàm trên một đa tạp, xác định xem chúng có suy biến hay không, và tính các chỉ số của chúng;
- thay đổi một hàm một ít để nó trở thành một hàm Morse với các giá trị tới hạn khác nhau;
- so sánh hai đa tạp mức dưới bằng dòng của một trường kiểu gradient;
- mô tả sự thay đổi tại một điểm tới hạn như phép dán một ô, và dựng một phức tế bào hữu hạn từ một hàm Morse;
- dùng các bất đẳng thức Morse theo cả hai chiều: để chặn đồng điều, và để chặn số điểm tới hạn;
- tính đồng điều của các không gian xạ ảnh, của $SO(3)$ và của các phân thớ mặt cầu từ một hàm duy nhất;
- thay một hàm trên một lưới bằng một gradient rời rạc và tính đồng điều từ các ô tới hạn.

## Kiến thức cần có

Từ Chương 1 bạn cần định lý Sard (@thm:msrd-morse-sard), các tập mức dưới (@prop:msrd-sublevel) và phép nhúng đóng của một đa tạp (@thm:msrd-whitney). Từ Chương 5 bạn cần vành cổ của một biên (@thm:tubn-collar), phép dán các đa tạp (@prop:tubn-gluing) và đa tạp nhân đôi (@def:tubn-double). Từ G4 bạn cần các dòng (@thm:vff-fundamental-flows), [[smooth-partition-of-unity|phân hoạch đơn vị]] và [[exhaustion-function|hàm vét cạn]]. Từ G5 bạn cần [[cell-attachment|phép dán ô]], các [[cw-complex|phức CW]] với [[cellular-approximation-theorem|phép xấp xỉ tế bào]] (@thm:cell-approximation), và đồng điều tế bào (@thm:cell-cellular-singular). Luật quán tính cho các dạng toàn phương là @thm:form-sylvester.
