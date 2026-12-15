---
title: Ghi chú
source: content/A1-linear-algebra/13-svd/notes.md
source_hash: "e2a90be7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phân tích giá trị kỳ dị được tìm ra hai lần trong vòng hai năm. Eugenio Beltrami, một nhà hình học người Ý, công bố nó năm 1873 cho các ma trận vuông thực có các giá trị kỳ dị phân biệt, trong một bài báo về dạng song tuyến tính viết cho sinh viên [@beltrami1873]. Ông đặt câu hỏi làm thế nào chọn các phép đổi biến trực giao cho $\mathbf{x}$ và $\mathbf{y}$ để biến dạng $\mathbf{y}^{\mathsf T}A\mathbf{x}$ thành một tổng $\sigma_1x_1y_1 + \dots + \sigma_nx_ny_n$, và ông tìm ra các $\sigma_i^2$ là nghiệm của $\det(A^{\mathsf T}A - \lambda I)$, như ta đã làm. Camille Jordan đạt cùng kết quả năm 1874 theo một con đường khác, gần với cách dùng giá trị lớn nhất ở @prop:ellipse, và ông cũng xét cả trường hợp các giá trị lặp lại [@jordan1874]. Sylvester quay lại câu hỏi này năm 1889, và năm 1907 Erhard Schmidt mở rộng nó cho phương trình tích phân, nơi nó cho xấp xỉ tốt nhất của @thm:eckart-young [@schmidt1907]. Gilbert Stewart kể lại giai đoạn lịch sử ban đầu này [@stewart1993].

Tên gọi giá trị kỳ dị đến từ lý thuyết phương trình tích phân, và phân tích này nằm trong toán học thuần túy suốt nửa thế kỷ. Năm 1936, Carl Eckart và Gale Young, khi làm việc với dữ liệu trắc nghiệm tâm lý, chứng minh lại rằng tổng bị cắt cụt là xấp xỉ tốt nhất với hạng thấp hơn [@eckart1936]. Giả nghịch đảo có hai cha đẻ: E. H. Moore mô tả nó năm 1920 trong một bài báo dài mà ít người đọc, và Roger Penrose tìm lại nó năm 1955 cùng với bốn phương trình của ông [@penrose1955].

Với máy tính, phân tích này chỉ trở nên hữu ích khi có thể tính nó một cách ổn định. Magnus Hestenes đề xuất phương pháp Jacobi một phía của @alg:svd-jacobi năm 1958 [@hestenes1958]. Gene Golub và William Kahan công bố phương pháp đi qua ma trận hai đường chéo năm 1965 [@golub1965]. Chương trình của Golub và Christian Reinsch năm 1970 là tổ tiên của các thủ tục SVD trong LAPACK và trong phần lớn các thư viện. Các phương pháp ngẫu nhiên hóa ở cuối @sec:image-compression ra đời trong những năm 2000 [@halko2011].

## Đi tiếp từ đây

Chương 14 áp dụng SVD cho một bảng dữ liệu. Khi các cột của bảng đã được quy tâm, các vectơ kỳ dị phải là các thành phần chính, và @thm:eckart-young nói rằng chúng sinh ra không gian con tốt nhất cho dữ liệu. Tập C3 xây dựng tiếp trên số điều kiện và SVD của chương này: nó nghiên cứu sai số của các thuật toán trong số học dấu phẩy động và các phương pháp của LAPACK. Trong thống kê, giả nghịch đảo cho nghiệm bình phương tối thiểu có độ dài nhỏ nhất, và SVD là cách chuẩn để khớp một mô hình tuyến tính có các cột gần phụ thuộc tuyến tính. Trong học máy, xấp xỉ hạng thấp xuất hiện trong các hệ gợi ý, nơi một bảng đánh giá lớn được thay bằng tích của hai ma trận mảnh, và trong việc nén các ma trận trọng số của mạng nơ-ron.

SVD cũng tồn tại cho các ánh xạ tuyến tính giữa các không gian tích trong hữu hạn chiều, với các cơ sở trực chuẩn thay cho các ma trận trực giao. Với các toán tử trên không gian vô hạn chiều, nó trở thành phân tích Schmidt của các toán tử compact, một chủ đề của giải tích hàm.

## Sách khác

[@strang2023, Chapter 7] đặt SVD vào trung tâm của đại số tuyến tính, với hình vẽ bốn không gian con của @fig:svd-subspaces và nhiều ứng dụng. [@trefethenbau1997, Lectures 4 and 5] trình bày ngắn gọn và rõ ràng về SVD và các ứng dụng của nó trong tính toán số, và Bài giảng 31 giải thích phương pháp của Golub và Kahan. [@golubvanloan2013, Chapter 8] trình bày sâu các thuật toán, kể cả các phương pháp Jacobi. [@higham2002, Chapter 7] phân tích số điều kiện của hệ phương trình tuyến tính. [@hornjohnson2013, Chapter 7] chứng minh các bất đẳng thức giữa các giá trị kỳ dị, trong đó có @lem:weyl-singular và tính đan xen của @exr:svd-interlacing.
