---
title: Đi tiếp từ đây
source: content/D5-coding-theory/99-back/02-d5-where-next.md
source_hash: "2f0520b1"
translator: agent
reviewed_by: ""
---

Bây giờ bạn có thể dựng một mã tuyến tính, tìm khoảng cách của nó và giải mã nó bằng hội chứng, và bạn có thể nói nó tới gần các cận đến mức nào. Bạn có thể xem một mã cyclic là một iđêan, và giải mã một mã Reed-Solomon tới một nửa khoảng cách bằng cách tìm đa thức có các nghiệm đánh dấu các lỗi. Bạn có thể tính các trọng số của một mã đối ngẫu bằng đồng nhất thức MacWilliams và tìm các thiết kế trong các từ của một mã. Bạn có thể giải mã một mã giãn nở trong thời gian tuyến tính. Bạn đã đọc chứng minh thuật toán Guruswami-Sudan, thuật toán vượt quá một nửa khoảng cách và trả về một danh sách ngắn. Các kỹ năng này mở ra nhiều con đường.

## P19 Lý thuyết mã hiện đại

Chương 1 đã chứng minh rằng tồn tại các mã tốt cho kênh đối xứng nhị phân, nhưng chứng minh của nó chọn chúng một cách ngẫu nhiên. P19 dựng những mã tới gần giới hạn trong thực hành. Nó trình bày các mã có phép kiểm tra thưa của Chương 12 cùng một bộ giải mã truyền các xác suất dọc theo các cạnh của đồ thị, gọi là lan truyền niềm tin. Nó tiếp tục các mã Reed-Solomon gấp mà Mục 13.8 đã nêu tên, và các mã có thể đọc hoặc kiểm tra từ một vài ký hiệu. Cột mốc của nó là định lý Arıkan (2009) rằng các mã cực đạt dung lượng của mọi kênh không nhớ đối xứng nhị phân. Nó cũng cần P5 Lý thuyết thông tin.

## D16 Giả ngẫu nhiên

Chương 12 đã dùng đồ thị giãn nở, và Chương 13 đã giải mã ra một danh sách. D16 chỉ ra rằng đồ thị giãn nở, mã giải được theo danh sách, bộ trích ngẫu nhiên và bộ sinh giả ngẫu nhiên là một loại đối tượng nhìn theo bốn cách. Nó dựng các bộ trích từ mã bằng cách dựng của Trevisan, và các đồ thị giãn nở tường minh bằng tích zig-zag. Cột mốc của nó là định lý Reingold (2008): có thể kiểm tra hai đỉnh của một đồ thị vô hướng có nối được với nhau không bằng bộ nhớ cỡ lôgarit và không cần bit ngẫu nhiên. Nó cũng cần D14 Độ phức tạp tính toán.

## D19 Thiết kế và Phân tích

Chương 11 đã tìm thấy hệ Steiner $S(5, 8, 24)$ trong mã Golay. Những thiết kế nhỏ đến từ đại số như vậy thì hiếm, và mã không cho một thiết kế với mọi cách chọn tham số. D19 hỏi khi nào một thiết kế tồn tại, và trả lời bằng lựa chọn ngẫu nhiên và phép hấp thụ. Nó trình bày hình học hữu hạn, tập hiệu, hình vuông Latin và các phân tích của đồ thị. Cột mốc của nó là sự tồn tại của các thiết kế, do Keevash chứng minh năm 2014: mọi tập đủ lớn có cỡ thỏa mãn các điều kiện chia hết đều mang một hệ Steiner. Nó cũng cần D7 Tổ hợp cực trị.

## C38 Tính toán lượng tử

Mục 2.4 đã xét các mã nằm trong mã đối ngẫu của chúng. Một máy tính lượng tử cần những mã sửa lỗi mà không đọc dữ liệu, và các cặp mã cổ điển, trong đó mỗi mã chứa đối ngẫu của mã kia, cho những mã như vậy. C38 trình bày các qubit, các thuật toán của Shor và Grover, và việc sửa lỗi lượng tử. Cột mốc của nó là sự tồn tại của các mã lượng tử tốt có phép kiểm tra thưa, của Panteleev và Kalachev và của Leverrier và Zémor (2022). Nó cũng cần C14 và D14.

## D22 và D25

Hai cuốn sách về sau bắt đầu từ D16. D22 Lý thuyết đồ thị phổ và đồ thị giãn nở trở lại với các trị riêng của Mục 12.6. Nó dựng các đồ thị có trị riêng nhỏ nhất có thể, và kết thúc bằng lời giải bài toán Kadison-Singer của Marcus, Spielman và Srivastava. D25 Chứng minh kiểm tra được theo xác suất viết một chứng minh thành một từ của một mã, để một người kiểm tra chỉ đọc vài ký hiệu cũng bắt được lỗi với xác suất cao. Nó dùng các mã Hadamard và Reed-Muller của Chương 9. Nó cũng cần D9 Hàm Boole.

## Song song với cuốn sách này

P5 Lý thuyết thông tin trình bày entropy và dung lượng kênh, và chứng minh định lý Shannon cho mọi kênh rời rạc không nhớ; Chương 1 đã chứng minh nó cho một kênh. D4 Phương pháp xác suất chứng minh cận Gilbert-Varshamov bằng cách xóa các từ khỏi một mã ngẫu nhiên, còn Chương 4 chọn từng từ một. G2 Hình học cổ điển trình bày các mặt phẳng xạ ảnh hữu hạn, mà Chương 3 và 11 đã gặp dưới dạng bảy bộ ba của mã Hamming. T1 Lý thuyết số sơ cấp chứng minh luật thuận nghịch bậc hai. Luật này cho biết khi nào một số nguyên tố $q$ là một bình phương modulo một số nguyên tố $p$, và Mục 6.6 đã trả lời câu hỏi này cho $q = 2$. A8 Biểu diễn của nhóm hữu hạn trình bày các đặc trưng của mọi nhóm hữu hạn, còn Chương 10 đã dùng các đặc trưng của nhóm cộng của một trường.

## Sách

MacWilliams và Sloane, The Theory of Error-Correcting Codes, là tài liệu tham khảo chuẩn cho Chương 3 đến 11, với các bảng và những danh sách kết quả dài [@macwilliams1977]. Roth, Introduction to Coding Theory, gần với cuốn sách này nhất trong cách trình bày các mã Reed-Solomon, các bộ giải mã của chúng và giải mã danh sách [@roth2006]. Huffman và Pless, Fundamentals of Error-Correcting Codes, trình bày đầy đủ các mã tuyến tính, mã tự đối ngẫu và thiết kế, với nhiều bài tập [@huffmanpless2003].
