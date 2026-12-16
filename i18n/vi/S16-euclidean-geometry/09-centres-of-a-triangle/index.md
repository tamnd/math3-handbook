---
title: "Vì sao ba đường thẳng đi qua một điểm? Các tâm của tam giác"
source: content/S16-euclidean-geometry/09-centres-of-a-triangle/index.md
source_hash: "56b247c7"
translator: agent
reviewed_by: ""
---

Phần mở đầu của cuốn sách này đã đặt ra một câu hỏi. Cắt một tam giác bằng giấy. Gấp nó qua một đỉnh sao cho cạnh đối diện chồng lên chính nó. Mở ra, rồi làm như vậy ở hai đỉnh còn lại. Ba nếp gấp đi qua một điểm (@fig:ctr-opening (a)). Với một tam giác dài và hẹp có một góc tù, các nếp gấp không gặp nhau trên tờ giấy. Nhưng các đường thẳng chứa nếp gấp, vẽ trên mặt bàn, vẫn đi qua một điểm (@fig:ctr-opening (b)).

::: figure fig:ctr-opening {fig=s16-ctr-opening width=0.87}
Ba nếp gấp của một tam giác bằng giấy. Mỗi nếp gấp đi qua một đỉnh và vuông góc với cạnh đối diện. Các đoạn chấm chấm kéo dài một cạnh ra ngoài tờ giấy. Trong mỗi tam giác, ba nếp gấp đi qua điểm $H$.
:::

Hai đường thẳng không song song thì luôn cắt nhau. Ba đường thẳng thì thường không đi qua một điểm: hai đường cắt nhau, và đường thứ ba không đi qua giao điểm đó. Vậy các nếp gấp ẩn chứa một lý do. Một hình vẽ có thể cho thấy điểm chung với một tam giác, chính xác đến độ rộng của một nét bút chì. Nó không thể cho thấy điều đó với mọi tam giác.

Một tam giác có bốn điểm như vậy, và mỗi điểm trả lời một câu hỏi cùng loại. Ba đường trung trực của ba cạnh đi qua một điểm, ba đường phân giác đi qua một điểm, và ba đường thẳng nối mỗi đỉnh với trung điểm cạnh đối diện đi qua một điểm. Các nếp gấp giấy là trường hợp thứ tư. Mỗi chứng minh dùng một định lý của một chương trước: các quỹ tích ở Chương 4, định lý đường trung bình ở Chương 5 và tam giác đồng dạng ở Chương 6. Ở @sec:ctr-orthocentre ta trả lời câu hỏi về các nếp gấp, và ở @sec:ctr-euler-line ta thấy rằng ba trong bốn điểm luôn nằm trên một đường thẳng.

## Mục tiêu

Sau chương này, bạn có thể:

1. nói ba đường thẳng đồng quy nghĩa là gì, và chứng minh điều đó bằng cách tìm giao điểm của hai đường rồi kiểm tra nó nằm trên đường thứ ba;
2. chứng minh rằng ba đường trung trực của một tam giác đi qua tâm của đường tròn đi qua ba đỉnh, và tìm điểm này với tam giác nhọn, tam giác vuông và tam giác tù;
3. chứng minh rằng ba đường phân giác đi qua tâm của đường tròn tiếp xúc với ba cạnh, và tính bán kính của nó từ diện tích;
4. chứng minh rằng ba đường trung tuyến đi qua một điểm chia mỗi đường theo tỉ số $2 : 1$;
5. chứng minh rằng ba đường cao đi qua một điểm, và giải thích các nếp gấp giấy ở phần mở đầu;
6. chứng minh rằng tâm đường tròn ngoại tiếp, trọng tâm và trực tâm nằm trên đường thẳng Euler, với $GH = 2\,OG$.

## Những gì bạn cần

Từ Chương 1, bạn cần định lý Pasch (@exr:prf-pasch) và hai phía của một đường thẳng (@lem:prf-ray-one-side). Từ Chương 3, bạn cần tiên đề song song (@def:pll-axiom-parallel) và các hệ quả của nó về đường thẳng song song và đường thẳng vuông góc. Từ Chương 4, bạn cần định lý đường trung trực (@thm:iso-perp-bisector), định lý đường phân giác (@thm:iso-angle-bisector) và khoảng cách ngắn nhất đến một đường thẳng (@thm:iso-shortest). Từ Chương 5, bạn cần định lý đường trung bình (@thm:pgm-midpoint) và các tính chất của hình bình hành (@thm:pgm-properties), và từ Chương 6, các trường hợp đồng dạng g.g và c.g.c (@thm:smr-aa và @thm:smr-sas).

::: note {for=teachers}
Chương này có một phương pháp, phát biểu ở @rem:ctr-method: tìm giao điểm của hai đường, rồi chỉ ra rằng nó có tính chất xác định đường thứ ba. Mỗi định lý trong bốn định lý chính đều dùng phương pháp này. Các chứng minh ngắn vì Chương 4 đến Chương 6 đã làm phần việc chính. @sec:ctr-concurrent thêm hai bổ đề về các đường thẳng cắt nhau bên trong một tam giác. Chúng lấp một lỗ hổng mà phần lớn sách giáo khoa bỏ ngỏ, nhưng cả lớp có thể chấp nhận chúng và quay lại chứng minh sau. Chứng minh về tâm đường tròn nội tiếp kiểm tra điều kiện về chân đường vuông góc ở @thm:iso-angle-bisector (b), như Chương 4 đã hứa. Chứng minh về trực tâm bằng một tam giác lớn hơn (@thm:ctr-orthocentre) làm phần lớn học sinh thích thú; nên để các em thử chứng minh trực tiếp kết quả trước. Giấy, kéo và một chiếc ê ke là đủ cho phần mở đầu, và cả lớp có thể gấp cả bốn loại đường (@exr:ctr-folds). Mục 1 và Mục 2 mỗi mục vừa một tiết, Mục 3 đến Mục 5 mỗi mục một tiết, và Mục 6 một tiết, với đường tròn chín điểm là phần thêm.
:::
