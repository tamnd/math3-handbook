---
title: "Ghi chú"
source: content/S16-euclidean-geometry/10-area-of-polygons/notes.md
source_hash: "1362bdaf"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euclid chưa bao giờ gán một con số cho một diện tích. Trong Quyển I của bộ *Cơ sở*, hai hình là “bằng nhau” khi chúng có cùng độ lớn, và các quy tắc của ông cho sự bằng nhau này gần với Tiên đề 7 (b) và (c) [@heath1908]. Các hình bằng nhau thì bằng nhau, cộng những cái bằng nhau vào những cái bằng nhau thì được những cái bằng nhau, bớt những cái bằng nhau khỏi những cái bằng nhau thì được những cái bằng nhau. Các Mệnh đề 35 đến 41 của Quyển I là các định lý của @sec:ara-formulas và @sec:ara-same-base trong ngôn ngữ này. Các hình bình hành có cùng đáy và nằm giữa hai đường thẳng song song thì bằng nhau, các tam giác có cùng đáy và nằm giữa hai đường thẳng song song thì bằng nhau, và một tam giác bằng một nửa hình bình hành có cùng đáy và nằm giữa hai đường thẳng song song đó [@joyce1996c]. Các Mệnh đề 42 đến 45 dựng một hình bình hành bằng một đa giác cho trước, và Quyển II, Mệnh đề 14, dựng một hình vuông bằng đa giác đó. Đây là bước đi từ một đa giác đến một hình vuông mà @sec:ara-bolyai thực hiện bằng các mảnh.

Chứng minh Mệnh đề 35 của Euclid dùng phép trừ: từ hai hình bằng nhau, ông bỏ đi một phần chung [@joyce1996i35]. Mệnh đề 37 suy ra từ đó [@joyce1996i37]. Đó là chứng minh của @thm:ara-parallelogram, ở đó ta đã thêm vào một tam giác chung. Nó chỉ ra rằng hai hình có diện tích bằng nhau, nhưng không chỉ ra rằng có thể cắt hình này thành các mảnh ghép lại được thành hình kia. Hilbert đã nghiên cứu kỹ sự khác biệt này trong cuốn *Cơ sở của hình học* [@hilbert1902]. Ông gọi các hình là tương đương cắt ghép khi chúng có thể cắt thành các mảnh bằng nhau, và “bằng nhau về nội dung” khi có thể thêm vào cả hai hình những mảnh bằng nhau để chúng trở thành tương đương cắt ghép. Trong mặt phẳng, với các tiên đề của chúng ta, hai khái niệm này trùng nhau, và đó là định lý Bolyai-Gerwien. Hilbert cũng chứng minh rằng tổng của nửa tích đáy và chiều cao theo các tam giác của một cách cắt không phụ thuộc vào cách cắt, nên một hàm diện tích tồn tại.

Câu hỏi của @sec:ara-bolyai bắt nguồn từ William Wallace, người đã đặt ra nó năm 1807, và John Lowry đưa ra chứng minh đầu tiên năm 1814 [@ciesielska2018]. Farkas Bolyai, cha của János Bolyai trong phần ghi chú của Chương 3, công bố một chứng minh năm 1832 [@oconnor2004b], và Paul Gerwien công bố một chứng minh khác năm 1833 [@gerwien1833]. Bài giảng năm 1900 của Hilbert đặt cùng câu hỏi đó trong không gian, là bài toán thứ ba của ông [@hilbert1902b], và Max Dehn trả lời nó ngay lập tức [@oconnor2014d; @dehn1901]. Bất biến Dehn dùng độ dài các cạnh của một khối và các góc giữa các mặt của nó. Năm 1965, Jean-Pierre Sydler chứng minh rằng hai khối có cùng thể tích và cùng bất biến Dehn thì tương đương cắt ghép [@sydler1965].

Các tiên đề diện tích giống như của chúng ta, với một số cho mỗi miền đa giác và công thức hình chữ nhật là một tiên đề, bắt nguồn từ các chương trình hình học phổ thông những năm 1960 ở Hoa Kỳ [@smsg1961]. Kiselev [@kiselev2006] chứng minh công thức hình chữ nhật bằng một phép kẹp, như ở @rem:ara-rectangle-axiom, và các công thức khác từ đó. Jacobs [@jacobs2003] lấy các tính chất của diện tích làm tiên đề, như chúng ta. Hadamard [@hadamard2008] trình bày diện tích theo cùng thứ tự và thêm nhiều bài toán.

## Đi tiếp đến đâu

Chương 11 hỏi những độ dài nào có thể vẽ được bằng thước thẳng và compa. Phép dựng của Euclid cho một hình vuông bằng một đa giác là một câu trả lời: cạnh của hình vuông là một độ dài dựng được. Hình tròn là một chuyện khác. Không có cách cắt hữu hạn nào biến một hình tròn thành một hình vuông, và trong một tập sau, bạn sẽ gặp chứng minh rằng $\pi$ không phải là một số dựng được. Vậy không có phép dựng nào bằng thước thẳng và compa tạo ra một hình vuông có diện tích bằng một hình tròn cho trước.

Chương 12 tính diện tích bằng tọa độ. Công thức của @exr:ara-shoelace trở thành diện tích của một đa giác bất kỳ tính từ tọa độ các đỉnh của nó. Ở S23, số $x_1 y_2 - x_2 y_1$ là định thức của một ma trận $2 \times 2$, và diện tích ảnh của một hình vuông qua một ánh xạ tuyến tính là giá trị tuyệt đối của định thức. Với các miền có biên cong, diện tích cần đến giới hạn. Phép kẹp ở @rem:ara-rectangle-axiom, với các hình chữ nhật nằm trong và nằm ngoài một miền, là khởi đầu của tích phân trong giải tích.
