---
title: "Ghi chú"
source: content/N24-integral-equations/12-numerical-methods/notes.md
source_hash: "769feda4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Evert Nyström công bố phương pháp của ông năm 1930, trong một bài báo bằng tiếng Đức về “việc giải các phương trình tích phân trong thực hành” [@nystrom1930]. Phương pháp này có ba bước của @alg:nyst-solve: một công thức cầu phương thay cho tích phân, một hệ tuyến tính đối với các giá trị tại các nút, và chính phương trình làm công thức cho mọi điểm khác. Bài báo áp dụng phương pháp vào các bài toán giá trị biên.

Các tập toán tử compact chung bắt nguồn từ công trình của Philip Anselone và Ramon Moore về nghiệm gần đúng của các phương trình tích phân [@anselonemoore1964]. Bài báo năm 1968 của Anselone và Theodore Palmer nêu công trình đó là nguồn gốc, và nghiên cứu các phổ [@anselonepalmer1968]. Giả sử các toán tử $T_n$ là compact chung và $T_n u \to Tu$ với mỗi $u$. Khi đó, với mỗi lân cận cho trước của phổ của $T$, kể từ một $n$ nào đó, phổ của $T_n$ nằm trong lân cận này. Với một trị riêng đơn, @exr:nyst-eigenvalue cho một tốc độ.

Người ta thường trích dẫn các trọng số đặc biệt cho lôgarit dưới tên Kress, nhưng chúng có từ trước đó. Bài tổng quan [@hao2014] nói rằng lược đồ này là của Martensen [@martensen1963] và Kussmaul [@kussmaul1969]. Năm 1990, Rainer Kress bổ sung một phép đổi biến đặt nhiều nút ở gần một điểm gãy [@kress1990]. Cũng bài tổng quan đó so sánh bốn công thức cầu phương cho các nhân lôgarit. Lược đồ của chương này hội tụ nhanh nhất, nhưng nó cần sự phân tách của nhân bằng một công thức, và nó không kết hợp trực tiếp được với phương pháp đa cực nhanh. Trong số các công thức chỉ thay đổi một vài trọng số, công thức của Alpert [@alpert1999] cho nhiều hơn từ 2 đến 8 chữ số đúng so với công thức của Kapur và Rokhlin [@kapurrokhlin1997] với cùng số nút.

Năm 1985, Vladimir Rokhlin công bố một phương pháp nhanh để giải các phương trình tích phân của lý thuyết thế vị [@rokhlin1985]. Bài báo năm 1987 viết cùng Leslie Greengard nói về các lực giữa nhiều hạt [@greengardrokhlin1987]. Dạng cho các điểm phân bố không đều, với một cây mịn hơn ở nơi các điểm dày đặc, ra đời sau đó, năm 1988 [@carrier1988].

Cầu phương bằng khai triển có từ năm 2013 [@klockner2013]. Bài báo có một định lý về tổng của hai sai số: một sai số do cắt cụt khai triển địa phương, và một sai số do công thức cầu phương dùng cho các hệ số của khai triển. Bài báo năm 2014 của Barnett giải thích sai số của tổng thường ở gần một đường cong giải tích và nghiên cứu các khai triển địa phương như một cách khắc phục [@barnett2014].

## Đi tiếp từ đây

Ta đã chứng minh các cận cho phương pháp nhanh với các điểm được rải đều. Với các điểm phân bố không đều, @sec:nyst-multipole chỉ nêu kết quả, và với cầu phương bằng khai triển cùng quy tắc của nó về khoảng cách, ta đã dẫn nguồn. Trong không gian, các lũy thừa của $z$ được thay bằng các hàm điều hòa cầu, và cây gồm các hình lập phương thay cho các hình vuông.

Các tập C1 và C3 trình bày các hệ tuyến tính nói chung. Cuốn sách dự kiến C26 về đại số tuyến tính số ngẫu nhiên hóa tìm các hạng thấp mà không cần một công thức cho nhân.

Phương trình loại một với nhân trơn nằm ngoài phạm vi của chương này. Càng thêm nút, số điều kiện của ma trận của nó càng xấu, và @sec:hske-tikhonov có cách khắc phục.

## Sách khác

Cuốn [@atkinson1997] là cả một cuốn sách về đề tài của chương này. Cuốn này có các nhân suy biến, các phương pháp chiếu, phương pháp Nyström, phép lặp, và các phương trình tích phân biên trong mặt phẳng và trong không gian. Cuốn [@kress2014] trình bày lý thuyết và các phương pháp số trong cùng một cuốn sách, với các nhân lôgarit của @sec:nyst-logarithm. Bài báo [@trefethen2014] là một bài viết dài và dễ đọc về công thức hình thang cho các hàm tuần hoàn. Về định thức, bài báo [@bornemann2010] có các cận sai số, các chương trình ngắn và một tổng quan về lịch sử.

Trong Mathlib [@mathlib2026], công thức hình thang là `trapezoidal_integral`. Định lý `trapezoidal_error_le_of_c2` là cận sai số của công thức này cho một hàm có hai đạo hàm liên tục, và `trapezoidal_error_le` có các giả thiết yếu hơn. Bổ đề `isUnit_one_sub_of_norm_lt_one` cho phần tử nghịch đảo của $I - B$ khi $\lVert B \rVert < 1$, như trong chứng minh của @thm:nyst-anselone. Định lý `isCompactOperator_of_tendsto` nói rằng một giới hạn theo chuẩn của các toán tử compact là compact. Theo @prop:nyst-no-norm, định lý này không áp dụng được cho các toán tử $K_n$ của một công thức cầu phương. Mathlib không có các tập toán tử compact chung, không có phương pháp Nyström và không có phương pháp đa cực nhanh.
