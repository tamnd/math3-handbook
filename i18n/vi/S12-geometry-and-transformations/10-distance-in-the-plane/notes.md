---
title: Ghi chú
source: content/S12-geometry-and-transformations/10-distance-in-the-plane/notes.md
source_hash: "79f2310e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ý tưởng gọi tên một điểm bằng hai số đã có từ lâu. Các tác giả Hy Lạp như Apollonius mô tả các đường cong bằng những độ dài đo từ các đường thẳng cố định [@stillwell2010]. Nhưng phương pháp của chương này, biến một hình thành một phương trình, đến từ nước Pháp vào những năm 1630. Pierre de Fermat viết về các đường thẳng và đường cong với hai độ dài chưa biết vào những năm 1630, nhưng công trình của ông chỉ được in sau khi ông mất [@oconnor2002f]. René Descartes xuất bản *La Géométrie* năm 1637, như một phụ lục của cuốn *Luận về phương pháp* [@oconnor1997d]. Tên gọi “tọa độ Descartes” (tiếng Anh: Cartesian coordinates) đến từ dạng Latinh của tên ông, Cartesius.

Cả Fermat lẫn Descartes đều không vẽ các trục như ta vẽ ngày nay. Họ dùng một đường thẳng và đo độ dài thứ hai theo một góc với nó. Các tọa độ âm và hai trục vuông góc với nhau xuất hiện muộn hơn. Stillwell [@stillwell2010] kể lại cách phương pháp mới này nối đại số với hình học, để một bài toán về đường tròn có thể trở thành một bài toán về phương trình.

::: note {for=history}
Bạn có biết? Câu đầu tiên của *La Géométrie* nói rằng mọi bài toán hình học đều có thể quy về độ dài của một số đoạn thẳng. Sau đó Descartes dùng phương pháp của mình cho một bài toán cũ của Pappus về các đường thẳng, mà các nhà hình học Hy Lạp đã bỏ ngỏ [@oconnor1997d].
:::

## Những gì tiếp theo

S14 dùng bình phương của các khoảng cách để kiểm tra góc vuông và để tìm những điểm cách đều. S15 gặp đường tròn $x^2 + y^2 = 13$ và tìm chỗ nó cắt một parabol, với khoảng cách từ gốc tọa độ $\sqrt{x^2 + y^2}$ của @prop:dist-origin. S16 chứng minh các định lý hình học bằng tọa độ và công thức khoảng cách. Trong S23, một vectơ từ $(x_1, y_1)$ đến $(x_2, y_2)$ có độ dài cho bởi @thm:dist-formula, và trong không gian, độ dài của một vectơ có ba bình phương, như trong @thm:dist-space-diagonal. Một cuốn sách về lượng giác ở phía sau viết các điểm của đường tròn $x^2 + y^2 = r^2$ dưới dạng $(r\cos t, r\sin t)$.

Trong thư viện Lean Mathlib, mặt phẳng của chương này là `EuclideanSpace ℝ (Fin 2)`. Định lý `EuclideanSpace.dist_eq` nói rằng khoảng cách là căn của tổng các bình phương của hiệu các tọa độ, tức là @thm:dist-formula. Điểm `midpoint ℝ A B` là trung điểm, và `Metric.sphere C r` là đường tròn có tâm $C$ và bán kính $r$ [@mathlib2026]. Mathlib cũng có tích `ℝ × ℝ`, nhưng khoảng cách của nó là số lớn hơn trong hai hiệu, không phải khoảng cách của chương này.

## Sách khác

Gelfand, Glagoleva và Kirillov [@gelfand1990] viết một cuốn sách ngắn về phương pháp tọa độ cho học sinh phổ thông, với khoảng cách, đường tròn và các điểm trong không gian. Kodaira [@kodaira1996] trình bày công thức khoảng cách, trung điểm và phương trình đường tròn ở lớp 10 của Nhật Bản. Jacobs [@jacobs2003] có một chương về hình học tọa độ với nhiều bài toán về khoảng cách và trung điểm.
