---
title: "Chứng minh nào tốt hơn? Nhìn lại"
source: content/S16-euclidean-geometry/12-coordinate-proofs/06-cop-compare.md
source_hash: "5ef18645"
translator: agent
reviewed_by: ""
---

Bây giờ ta có hai cách để chứng minh một định lý của hình học phẳng. Một chứng minh tổng hợp làm việc trên hình: các tam giác bằng nhau, các tam giác đồng dạng, các đường thẳng song song và các đường tròn. Một chứng minh bằng tọa độ đặt hình lên hệ trục rồi tính toán. Cả hai đều dựa trên cùng các tiên đề, nên cả hai đều cho các định lý đúng. Câu hỏi là với một định lý cho trước, cách nào ngắn hơn và rõ ràng hơn.

## Khi tọa độ là công cụ tốt hơn

Tọa độ làm tốt khi mệnh đề nói về trung điểm, tỉ số trên một đường thẳng, đường thẳng song song, đường thẳng vuông góc và độ dài. Những điều này trở thành các công thức ngắn: trung điểm là một trung bình cộng, các đường thẳng song song có hệ số góc bằng nhau, và các hệ số góc vuông góc có tích bằng $-1$. Chứng minh của định lý đường trung bình (@ex:cop-midpoint-theorem), định lý Varignon (@thm:cop-varignon) và định lý Apollonius (@thm:cop-apollonius) mỗi cái chỉ dài vài dòng.

Tọa độ cũng loại bỏ các trường hợp. Một chứng minh tổng hợp thường phụ thuộc vào thứ tự các điểm trên một đường thẳng hoặc vào các phía của một đường thẳng, và khi đó nó phải xét từng trường hợp. Chứng minh đường thẳng Euler ở Chương 9 cần một lập luận riêng khi $O$ nằm trên một đường trung tuyến, và chứng minh định lý Varignon ở Chương 5 chỉ dành cho tứ giác lồi. Các chứng minh bằng tọa độ (@thm:cop-euler-line và @thm:cop-varignon) đúng cho mọi trường hợp cùng một lúc.

Tọa độ cho ta một phương pháp, và phương pháp này không cần một ý tưởng mới cho mỗi bài toán mới. Để tìm trực tâm, ta không cần tam giác lớn của Chương 9; ta viết hai phương trình và giải chúng.

## Khi chứng minh tổng hợp là công cụ tốt hơn

Một chứng minh tổng hợp làm tốt khi mệnh đề nói về góc. Định lý góc nội tiếp (@thm:cir-inscribed) nói rằng mọi góc nội tiếp chắn cùng một cung thì bằng nhau. Với tọa độ, một góc rất khó viết ra: trong cuốn sách này, ta chỉ nói được nó có phải là góc vuông hay không. Chứng minh tổng hợp ở Chương 8 dùng các tam giác cân và tổng các góc, và nó ngắn.

Căn bậc hai làm các phép tính dài ra. Tâm đường tròn nội tiếp của một tam giác nằm trên các đường phân giác của các góc. Tọa độ của nó chứa độ dài các cạnh, và đó là các căn bậc hai (@exr:cop-incentre). Chứng minh của @thm:ctr-incentre ở Chương 9 chỉ dùng các tam giác bằng nhau.

Một chứng minh tổng hợp thường cho thấy vì sao một định lý đúng. Chứng minh đường thẳng Euler ở Chương 9 chỉ ra các tam giác $GAH$ và $GDO$ với tỉ số 2, và điều này giải thích số 2 trong $GH = 2\,OG$. Chứng minh bằng tọa độ cho thấy số 2 là đúng, nhưng phần đại số không cho thấy nó đến từ đâu.

Cách chọn hệ trục tồi trong @pit:cop-special-position là một rủi ro của phương pháp tọa độ. Chứng minh tổng hợp cũng có rủi ro riêng: một hình vẽ chỉ cho thấy một trường hợp, chẳng hạn một tam giác nhọn, trong khi định lý cũng nói về các tam giác tù.

::: remark rem:cop-both (Hãy dùng cả hai)
Nhiều chứng minh hay dùng cả hai công cụ. Chúng chọn hệ trục nhờ một ý tưởng tổng hợp, chẳng hạn lấy đường cao kẻ từ $A$ làm trục tung như ở @sec:cop-centres. Hoặc chúng tìm ra một sự kiện bằng tính toán rồi tìm một lý do tổng hợp ngắn gọn. Một kết quả tìm được bằng tọa độ thường gợi ý chứng minh tổng hợp, và một hình vẽ thường gợi ý cách chọn hệ trục tốt.
:::

## Tọa độ và các tiên đề

Trong @sec:cop-axes, ta đã dựng hệ trục từ các tiên đề của Chương 1 đến Chương 3. Mỗi điểm nhận được một cặp số (@thm:cop-coordinates), và khoảng cách giữa hai điểm được cho bởi công thức khoảng cách (@eq:cop-distance). Vậy một mặt phẳng thỏa mãn các tiên đề của ta là một bản sao của tập hợp mọi cặp số thực, với công thức khoảng cách làm khoảng cách.

Điều ngược lại cũng đúng. Lấy các cặp số thực làm điểm, lấy tập nghiệm của các phương trình $px + qy = r$ làm đường thẳng, và lấy công thức khoảng cách làm khoảng cách. Với một chút công sức, mà ta không làm ở đây, có thể kiểm tra rằng mô hình này thỏa mãn cả tám tiên đề của cuốn sách. Hilbert đã dùng một mô hình như vậy để chỉ ra rằng các tiên đề hình học của ông không mâu thuẫn với nhau, nếu các số thực không mâu thuẫn [@hilbert1902]. Vậy các tiên đề mô tả đúng một mặt phẳng, chỉ sai khác ở cách chọn hệ trục, và mặt phẳng tọa độ của S10 chính là mặt phẳng đó.

## Nhìn lại

Cuốn sách này bắt đầu với tám tiên đề. Chương 1 cho ta các điểm và đường thẳng, thước thẳng, hai phía của một đường thẳng và thước đo góc. Chương 2 thêm tiên đề c.g.c và chứng minh các trường hợp g.c.g và c.c.c. Chương 3 thêm tiên đề song song, và cùng với nó là tổng các góc của một tam giác. Từ đó, Chương 4 chứng minh các tính chất của tam giác cân, đường trung trực và bất đẳng thức tam giác, còn Chương 5 chứng minh các tính chất và dấu hiệu nhận biết hình bình hành cùng định lý đường trung bình.

Chương 6 dùng định lý Thales để chứng minh các trường hợp đồng dạng của tam giác, và Chương 7 chứng minh định lý Pythagore theo ba cách, với công thức khoảng cách là một hệ quả. Chương 8 chứng minh các định lý về đường tròn, và Chương 9 tìm ra bốn tâm của một tam giác và đường thẳng Euler. Chương 10 cho diện tích một tiên đề riêng và chứng minh các công thức diện tích. Chương 11 thêm tiên đề hai đường tròn cắt nhau, và hỏi những hình nào vẽ được bằng thước thẳng và compa. Chương này biến các tiên đề thành tọa độ, và nhờ đó nối hình học của cuốn sách này với đại số của S14 và S15.

Mỗi định lý của cuốn sách là một mắt xích trong một chuỗi dẫn ngược về các tiên đề. Những sự kiện về hình mà các tập trước tìm ra bằng cách đo, nay đã được chứng minh.

## Các ý tưởng đi tiếp đến đâu

Tọa độ là nền tảng của các tập tiếp theo. Ở S17, đồ thị của các hàm số nằm trong mặt phẳng tọa độ. Ở S23, một điểm trở thành một mũi tên đi từ gốc tọa độ, và tích vô hướng của hai mũi tên cho một cách kiểm tra ngắn gọn hai đường thẳng vuông góc, đồng thời đo được góc. Điều này khắc phục điểm yếu của tọa độ đối với góc. Trong giải tích, tiếp tuyến của một đường cong được tìm từ phương trình của nó, như ta đã tìm tiếp tuyến của đường tròn ở @sec:cop-circles. Trong đại số tuyến tính, hệ trục có thể có số chiều bất kỳ.

::: check chk:cop-compare
1. Hãy nêu một định lý của cuốn sách mà bạn nghĩ chứng minh bằng tọa độ tốt hơn, và một định lý mà chứng minh tổng hợp tốt hơn. Nêu lý do cho mỗi trường hợp.
2. Vì sao khó chứng minh định lý góc nội tiếp bằng các công cụ của chương này?
3. Chương nào đã thêm tiên đề song song, và chương này đã dùng nó ở đâu?
:::
