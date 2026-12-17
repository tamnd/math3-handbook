---
title: "Ghi chú"
source: content/S16-euclidean-geometry/06-similar-triangles/notes.md
source_hash: "3835fef4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Thales xứ Miletus sống vào khoảng 600 năm trước Công nguyên, và người Hy Lạp coi ông là nhà toán học đầu tiên của họ. Không có tác phẩm nào của ông còn lại [@oconnor1999ts]. Câu chuyện về kim tự tháp đến từ những tác giả muộn hơn nhiều. Diogenes Laertius kể rằng Thales đo các kim tự tháp bằng bóng của chúng vào giờ mà bóng của một người dài bằng chính người đó. Plutarch kể phiên bản dùng một cây gậy vào giờ bất kỳ, phiên bản này cần đến các tỉ số bằng nhau của chương này [@heath1921v1]. Trong tiếng Đức, định lý này được gọi là định lý về các tia, còn ở Pháp nó mang tên Thales [@mathlog2018].

Lý thuyết về tam giác đồng dạng là Quyển VI trong bộ *Cơ sở* của Euclid [@heath1908]. Mệnh đề đầu tiên của nó là @lem:smr-same-height: các tam giác có cùng chiều cao thì tỉ lệ với nhau như các đáy của chúng. Mệnh đề thứ hai là định lý Thales và định lý đảo của nó, được chứng minh bằng diện tích như ở @sec:smr-intercept [@joyce1996vi2]. Mệnh đề thứ ba là định lý đường phân giác, mệnh đề thứ tư là trường hợp g.g [@joyce1996vi4], mệnh đề thứ năm là c.c.c và mệnh đề thứ sáu là c.g.c. Mệnh đề 19 nói rằng hai tam giác đồng dạng tỉ lệ với nhau theo “tỉ số bình phương” của các cạnh, tức là tỉ số $k^2$ ở @thm:smr-area-ratio.

Euclid chỉ làm được điều này sau Quyển V, lý thuyết về tỉ số [@joyce1996v]. Người Hy Lạp đã phát hiện rằng đường chéo và cạnh của một hình vuông không có độ đo chung: không có đoạn nào nằm vừa một số tự nhiên lần trong cả hai. Vậy tỉ số của hai độ dài không nhất thiết là tỉ số của hai số tự nhiên. Eudoxus xứ Cnidus, một học trò vào thời Plato [@oconnor1999eu], đã định nghĩa khi nào hai tỉ số bằng nhau bằng cách so sánh chúng với mọi tỉ số của các số tự nhiên, đó là phép kẹp ở @rem:smr-not-fractions. Hơn 2000 năm sau, Richard Dedekind đã dùng cùng ý tưởng đó để định nghĩa số thực [@oconnor1998de].

Năm 1663, John Wallis chỉ ra rằng tiên đề song song sẽ suy ra được nếu ta giả thiết rằng với mỗi tam giác đều có một tam giác đồng dạng với nó có kích thước bất kỳ [@oconnor1996ne]. Trong hình học của Lobachevsky và Bolyai, được mô tả trong phần ghi chú của Chương 3, không có hai tam giác đồng dạng nào ngoài các tam giác bằng nhau: ở đó, ba góc xác định kích thước của một tam giác.

Hilbert đã xây dựng cho hệ tiên đề của ông một lý thuyết về tỉ lệ không cần phép kẹp và không cần số thực, dựa trên một định lý của Pascal về sáu điểm nằm trên hai đường thẳng [@hilbert1902]. Birkhoff đi theo hướng ngược lại. Hệ tiên đề của ông chứa số thực thông qua thước thẳng và thước đo góc, và ông lấy trường hợp đồng dạng c.g.c làm một trong bốn tiên đề của mình [@birkhoff1932]. Các Tiên đề 1 đến 6 của ta nằm giữa hai cách đó: ta lấy số thực từ thước thẳng, như Birkhoff, và ta chứng minh trường hợp đồng dạng c.g.c từ tiên đề song song.

## Kiến thức này dẫn tới đâu

Chương 7 cộng hai đẳng thức của @ex:smr-altitude và chứng minh định lý Pythagore. Chương 8 dùng tam giác đồng dạng cho các dây cung và các cát tuyến cắt nhau: tích các đoạn của chúng bằng nhau. Chương 9 chỉ ra rằng ba đường trung tuyến của một tam giác gặp nhau tại một điểm chia mỗi đường theo tỉ số $2 : 1$, nhờ đường trung bình và một cặp tam giác đồng dạng. Chương 12 đặt mặt phẳng lên hệ tọa độ, ở đó phép vị tự tâm là gốc tọa độ, tỉ số $k$, là ánh xạ $(x, y) \mapsto (kx, ky)$.

Ở S19, các tỉ số giữa các cạnh của một tam giác vuông trở thành sin, côsin và tang của một góc. Các tỉ số này chỉ phụ thuộc vào góc, không phụ thuộc vào kích thước của tam giác, vì hai tam giác vuông có một góc nhọn bằng nhau thì đồng dạng theo @thm:smr-aa. Bản đồ và bản vẽ, tức là các hình vẽ theo tỉ lệ ở S9, Chương 10, cũng dựa trên các định lý này.

## Sách tham khảo

Kiselev [@kiselev2006] chứng minh định lý Thales trước hết cho các phân số rồi sau đó bằng giới hạn, theo thứ tự của @rem:smr-not-fractions, và có một phần về đa giác đồng dạng. Jacobs [@jacobs2003] đưa ra nhiều bài toán đo đạc bằng bóng nắng, gương và bản đồ. Hadamard [@hadamard2008] trình bày tỉ lệ thức một cách cẩn thận và có các bài tập khó về định lý đường phân giác và về phép chia theo một tỉ số cho trước. Rusczyk [@rusczyk2006] có một chương gồm các bài toán thi về tam giác đồng dạng, theo kiểu của @exr:smr-poles và @exr:smr-square-in-triangle.
