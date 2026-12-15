---
title: Ghi chú
source: content/S16-euclidean-geometry/01-what-is-a-proof/notes.md
source_hash: "0f776c3f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euclid viết bộ *Cơ sở* ở Alexandria vào khoảng năm 300 trước Công nguyên. Quyển I mở đầu bằng 23 định nghĩa, 5 tiên đề và 5 khái niệm chung, rồi chứng minh 48 mệnh đề, mỗi mệnh đề từ các mệnh đề trước nó [@heath1908]. Trong hơn hai nghìn năm, đó là hình mẫu của một chứng minh. Những định nghĩa đầu tiên của nó, như “điểm là cái không có phần nào”, không giúp ích gì trong chứng minh nào, và các chứng minh không bao giờ dùng đến chúng. Trong cuốn sách này, điểm và đường thẳng là các khái niệm không định nghĩa, và các tiên đề làm phần việc đó.

Bộ *Cơ sở* cũng có những lỗ hổng. Mệnh đề đầu tiên của nó vẽ hai đường tròn và dùng giao điểm của chúng, nhưng không có tiên đề nào nói rằng chúng cắt nhau. Không có tiên đề nào nói về thứ tự của các điểm trên một đường thẳng, nên những sự kiện như @exr:prf-pasch được dùng mà không chứng minh. Moritz Pasch nhận ra điều này vào năm 1882 và viết các tiên đề cho quan hệ “nằm giữa” [@oconnor2006pa], và Tiên đề 2 và 3 của chúng ta lấp cùng lỗ hổng đó.

David Hilbert đưa ra một danh sách đầy đủ các tiên đề cho hình học Euclid vào năm 1899, gồm năm nhóm: liên thuộc, thứ tự, song song, bằng nhau và liên tục [@hilbert1902]. Các lần xuất bản sau đặt nhóm bằng nhau trước nhóm song song. Các khái niệm không định nghĩa của ông là điểm, đường thẳng, mặt phẳng, “nằm trên”, “nằm giữa” và “bằng nhau”, và các tiên đề của ông chỉ nói chúng tuân theo những quy tắc nào. Năm 1891, trên đường về nhà sau một buổi giảng ở Halle, ông nói rằng lúc nào ta cũng phải nói được “cái bàn, cái ghế và cốc bia” thay cho “điểm, đường thẳng và mặt phẳng” [@reid1970; @toepell1999]. Thế giới bốn điểm của @exr:prf-four-point-model mang tinh thần đó: nó có những thứ khác thay cho điểm và đường thẳng, và một số tiên đề vẫn đúng.

George Birkhoff chọn một con đường ngắn hơn vào năm 1932 [@birkhoff1932]. Ông đưa các số thực vào hình học ngay từ đầu, với một thước thẳng cho khoảng cách và một thước đo góc cho góc, và ông chỉ cần bốn tiên đề. Các sự kiện về thứ tự mà Hilbert chứng minh bằng nhiều tiên đề thì ở đây đến từ các số trên thước thẳng, như trong @prop:prf-between-numbers. Sau năm 1955, nhiều chương trình phổ thông xây dựng trên thước thẳng và thước đo góc của Birkhoff và thêm một tiên đề về hai phía của một đường thẳng [@venema2012]. Tiên đề 1 đến 4 của chúng ta thuộc loại này.

Như vậy, ba hệ tiên đề khác nhau ở chỗ chúng coi điều gì là đã cho. Euclid lấy nhiều điều từ hình vẽ mà không nói ra. Hilbert nói ra mọi điều và chứng minh thứ tự và độ dài đoạn thẳng từ các tiên đề của ông, với rất nhiều công sức. Birkhoff coi các số thực là đã biết, nên các chứng minh của ông ngắn, và cuốn sách này đi theo ông.

::: note {for=teachers}
Bạn có biết? Chứng minh của @thm:prf-vertical-angles là Mệnh đề 15 của Quyển I bộ *Cơ sở*, và lý do của Euclid cũng giống lý do của chúng ta: hai góc tại một đường thẳng cộng lại bằng hai góc vuông [@heath1908]. Hãy cho cả lớp đọc một mệnh đề của Quyển I và tìm những chỗ mà Euclid dùng một sự kiện lấy từ hình vẽ.
:::

## Kiến thức này dẫn tới đâu

Chương 2 thêm tiên đề thứ năm, c.g.c, và chứng minh theo hai cột những sự kiện đầu tiên về hai tam giác bằng nhau. Chương 3 thêm tiên đề về đường thẳng song song. Chương đó kể lại việc các nhà toán học đã cố gắng trong hai nghìn năm để chứng minh tiên đề này từ các tiên đề khác, và vì sao cuối cùng họ tìm ra những hình học trong đó nó sai. Các phương pháp chứng minh của chương này trở lại trong giáo trình về chứng minh, F1, với nhiều logic hơn: chứng minh trực tiếp, chứng minh bằng phản chứng, mệnh đề phản đảo và mệnh đề đảo.

## Sách tham khảo

Kiselev [@kiselev2006] mở đầu hình học phẳng bằng những chứng minh ngắn cho mỗi sự kiện từ các sự kiện trước nó, theo cách của Euclid. Jacobs [@jacobs2003] có một chương nhẹ nhàng về lập luận, với nhiều mệnh đề nếu-thì và mệnh đề đảo của chúng lấy từ đời sống. Hadamard [@hadamard2008] chứng minh hình học phổ thông từ đầu một cách rất cẩn thận, và có nhiều bài toán khó hơn.
