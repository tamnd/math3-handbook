---
title: "Ghi chú"
source: content/C6-signal-processing/08-image-processing/notes.md
source_hash: "d254f505"
translator: agent
reviewed_by: ""
---

## Lịch sử

Radon công bố công thức của ông năm 1917. Một bản dịch tiếng Anh ra đời năm 1986 [@radon1917]. Năm 1963 Cormack hỏi làm sao tính mật độ bên trong một vật thể từ sự suy yếu của tia X dọc theo các đường thẳng, và ông giải bài toán này mà không biết bài báo của Radon [@cormack1963]. Ramachandran và Lakshminarayanan đưa ra chiếu ngược có lọc cho các ảnh tia X và ảnh điện tử năm 1971, với các tích chập thay cho các biến đổi Fourier [@ramachandran1971]. Hounsfield mô tả máy quét đầu tiên cho phần đầu năm 1973 [@hounsfield1973].

Ahmed, Natarajan và Rao đưa ra biến đổi côsin loại II năm 1974 và so sánh nó với biến đổi Karhunen-Loève [@ahmed1974]. Wallace mô tả chuẩn JPEG, vốn dùng biến đổi này, năm 1992 [@wallace1992].

Marr và Hildreth tìm các cạnh tại các không điểm của toán tử Laplace của một ảnh đã làm trơn năm 1980 [@marrhildreth1980]. Witkin đưa ra tên gọi *không gian tỉ lệ* năm 1983 [@witkin1983]. Canny đi tìm bộ lọc tốt nhất cho một bước nhảy trong nhiễu năm 1986 [@canny1986]. Đạo hàm của một hàm Gauss xấp xỉ rất sát lời giải của ông, và hai ngưỡng là của ông.

Chambolle tìm ra phép chiếu trong bài toán đối ngẫu của khử nhiễu bằng biến phân toàn phần và một thuật toán cho nó năm 2004 [@chambolle2004]. Beck và Teboulle thêm phần tăng tốc [@beckteboulle2009].

## Đi tiếp từ đây

Một máy quét đo ít góc hơn thì cần ít bức xạ hơn. Chương 10 dựng lại bức ảnh của @fig:imgp-back-projection từ ít dữ liệu, bằng cách tìm bức ảnh có biến phân toàn phần nhỏ nhất, tức là có các hiệu thưa. Trong các mạng nơron tích chập, các phần tử của các mặt nạ không được chọn trước mà được tính từ nhiều ví dụ.

## Sách khác

[@mallat2009, Chapters 6, 10, 11 and 13] trình bày các cạnh qua sóng con, mã hóa bằng biến đổi, khử nhiễu và các bài toán ngược. [@natterer2001, Chapters 2 and 5] cho lý thuyết về biến đổi Radon, với các không gian hàm khác, các máy quét khác và các ước lượng sai số.

Mathlib có nhiều công cụ trong số này [@mathlib2026]. Mặt nạ $u v^{\mathsf T}$ là `Matrix.vecMulVec u v`. Biến đổi của một hàm Gauss trên đường thẳng là `fourier_gaussian_pi`. Một hàm liên tục trên một tập compact không rỗng đạt giá trị nhỏ nhất theo `IsCompact.exists_isMinOn`, và điều này cho trường $p^*$ trong @thm:imgp-chambolle. Chúng tôi không tìm thấy dạng nào của @thm:imgp-gaussian và cũng không tìm thấy biến đổi Radon trong Mathlib.
