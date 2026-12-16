---
title: Ghi chú
source: content/S16-euclidean-geometry/05-parallelograms/notes.md
source_hash: "00eb51f6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euclid chứng minh các tính chất của hình bình hành trong Quyển I của bộ *Cơ sở*. Mệnh đề 33 nói rằng các đoạn thẳng nối các đầu mút của hai đoạn thẳng bằng nhau và song song thì cũng bằng nhau và song song, đó là dấu hiệu (d) của ta. Mệnh đề 34 nói rằng các cạnh đối và các góc đối của một hình bình hành bằng nhau, và đường chéo chia đôi diện tích của nó [@heath1908, Volume 1]. Từ Euclid dùng cho hình bình hành là “miền hình bình hành”, và Heath nhận xét rằng Mệnh đề 34 là chỗ đầu tiên từ này xuất hiện. Euclid không phát biểu rằng hai đường chéo cắt nhau tại trung điểm của mỗi đường, và ông không chứng minh rằng hai đường chéo cắt nhau. Như phần lớn các tác giả trước thế kỷ mười chín, ông lấy những sự kiện về vị trí như vậy từ hình vẽ.

Năm 1882, Moritz Pasch là người đầu tiên nghiên cứu chi tiết các tiên đề mà những sự kiện về vị trí cần đến [@hilbert1902]. Tiên đề của ông nói rằng một đường thẳng đi vào một tam giác qua một cạnh thì phải đi ra qua một cạnh khác. Hilbert dùng nó trong cuốn *Cơ sở hình học* [@hilbert1902]. Tiên đề 3 của ta, về hai phía của một đường thẳng, tương đương với tiên đề Pasch, và @lem:pgm-diagonals là một trong những sự kiện mà nó cho ta.

Định lý đường trung bình không có trong Euclid dưới dạng này. Nó suy ra ngay từ Mệnh đề 2 của Quyển VI, về một đường thẳng song song với một cạnh của tam giác, mà Euclid chứng minh bằng diện tích và tỉ lệ. Các sách giáo khoa về sau phát biểu nó thành một định lý riêng, thường với chứng minh bằng hình bình hành mà chương này dùng. Pierre Varignon (1654 đến 1722) dạy toán ở Paris và nghiên cứu cơ học. Định lý của ông về hình bình hành trung điểm xuất hiện trong cuốn *Cơ sở toán học* của ông, in năm 1731, sau khi ông mất [@oconnor2007v]. Coxeter và Greitzer chứng minh nó trong vài dòng bằng định lý đường trung bình, và dùng nó cho những kết quả xa hơn về tứ giác [@coxeter1967].

## Kiến thức này dẫn tới đâu

Chương 6 dùng @thm:pgm-equal-intercepts để chứng minh rằng một đường thẳng song song với một cạnh của tam giác chia hai cạnh kia theo cùng một tỉ số. Điều này mở đầu lý thuyết về tam giác đồng dạng. Cũng chương đó mở rộng định lý đường trung bình: một đường thẳng cắt hai cạnh theo tỉ số $1 : k$ thì song song với cạnh thứ ba, và @exr:pgm-third là một trường hợp của điều này. Các đường trung tuyến của tam giác, cắt nhau tại một điểm theo @exr:pgm-centroid, trở lại cùng với các tâm khác của tam giác trong Chương 9. Chương 10 chứng minh khẳng định kia của Euclid, rằng một đường chéo cắt hình bình hành thành hai phần có diện tích bằng nhau, và tìm diện tích của hình bình hành.

Trong Chương 12, trung điểm của đoạn thẳng từ $(x_1, y_1)$ đến $(x_2, y_2)$ là $\left(\tfrac{x_1 + x_2}{2}, \tfrac{y_1 + y_2}{2}\right)$. Với công thức này, dấu hiệu (c) và định lý Varignon trở thành những phép tính ngắn. Trong ngôn ngữ vectơ của S23, $ABCD$ là hình bình hành khi vectơ từ $A$ đến $B$ và vectơ từ $D$ đến $C$ bằng nhau. Định lý đường trung bình nói rằng vectơ từ $M$ đến $N$ bằng một nửa vectơ từ $B$ đến $C$.

## Sách tham khảo

Kiselev [@kiselev2006] trình bày các tính chất và dấu hiệu của hình bình hành trong vài trang, cùng với định lý đường trung bình cho tam giác và hình thang, và nhiều bài toán dựng hình. Hadamard [@hadamard2008] thêm những bài toán khó hơn về các tứ giác đặc biệt. Jacobs [@jacobs2003] dành cả một chương cho tứ giác, với các chứng minh hai cột, và ông xử lý cẩn thận các mệnh đề đảo sai. Không ai trong số họ chứng minh rằng hai đường chéo của hình bình hành cắt nhau.
