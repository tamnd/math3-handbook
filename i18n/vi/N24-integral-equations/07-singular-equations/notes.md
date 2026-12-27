---
title: "Ghi chú"
source: content/N24-integral-equations/07-singular-equations/notes.md
source_hash: "d1a330d5"
translator: agent
reviewed_by: ""
---

## Lịch sử

David Hilbert và Henri Poincaré nghiên cứu các phương trình có giá trị chính gần như cùng một lúc. Một ví dụ sớm hơn trong luận án năm 1873 của Yulian Sokhotski đã không được ai chú ý [@eomsingular2026]. Trong các trường hợp đặc biệt, Poincaré và Hilbert cũng mô tả bước đi từ phương trình này đến một phương trình Fredholm, bước mà ta đã thực hiện bằng một toán tử chính quy hóa. Fritz Noether cho bước này dạng tổng quát, và ông đưa ra khái niệm chỉ số [@noether1920f]. Ba định lý về tính giải được mang tên ông, và trong một số tài liệu, các toán tử có chỉ số hữu hạn cũng vậy.

Noether, em trai của Emmy Noether, là giáo sư ở Breslau và mất chức vụ này năm 1933. Ông đến Tomsk ở Liên Xô, và ông bị bắt năm 1937. Ông bị xử bắn năm 1941. Năm 1988, Tòa án Tối cao Liên Xô tuyên bố rằng các cáo buộc là không có căn cứ [@oconnor2016no].

Đầu những năm 1920, Torsten Carleman đưa một số phương trình loại này về các bài toán giá trị biên cho hàm chỉnh hình. Năm 1922, ông giải phương trình với nhân $\log|x - t|$ trên một khoảng bằng một công thức [@carleman1922]. Trong những năm 1940, các nhà toán học ở Liên Xô mở rộng lý thuyết, và chuyên khảo của Nikoloz Muskhelishvili tập hợp lý thuyết này cho các hàm Hölder [@eomsingular2026; @muskhelishvili1977]. Năm 1951, F. G. Tricomi viết về toán tử $T$ trên một khoảng [@tricomi1951].

Sách giáo khoa của H. Glauert về lý thuyết cánh mỏng ra đời năm 1926 [@glauert1983]. Phần hữu hạn bắt nguồn từ các bài giảng của Jacques Hadamard về phương trình đạo hàm riêng [@hadamard1923]. Về các vết nứt, năm 1946, I. N. Sneddon tính ứng suất ở gần một vết nứt bị một áp suất hằng làm mở ra [@sneddon1946]. Năm 1963, G. T. Symm giải các bài toán thế vị bằng một nhân lôgarit trên máy tính số [@symm1963].

## Đi tiếp từ đây

Chương 8 tìm các nghiệm của $a\varphi + bS\varphi = f$ với các hàm $a$ và $b$ bằng một công thức (@thm:rhpr-dominant). Khi đó số $\dim \ker A - \dim \ker A^{\mathsf T}$ là số vòng quấn của $\frac{a - b}{a + b}$. Trong @thm:siec-fredholm, ta chỉ biết rằng số này hữu hạn. Chương 11 tìm lại số này theo một cách mới, từ chỉ số của các toán tử Toeplitz, và mở rộng kết quả cho các hệ phương trình.

Chương 9 xét các phương trình trên nửa đường thẳng, là tập có một đầu mút. Ở đó cũng vậy, dáng điệu tại đầu mút quyết định số nghiệm.

Chương 12 giải phương trình Symm trên các đường cong kín bằng một chương trình, với cách tách lôgarit mà chứng minh của @thm:siec-symm-curve đã dùng.

Trong cơ học, cũng các toán tử này xuất hiện khi hai vật đàn hồi tiếp xúc với nhau [@johnson1985]. Phương trình lôgarit và phương trình siêu kỳ dị còn mô tả các sóng gặp một màn chắn mỏng [@stephanwendland1984]. Biến đổi Hilbert hữu hạn xuất hiện trong chụp cắt lớp bằng tia X, khi máy quét chỉ thấy một phần của cơ thể [@noo2004].

## Sách khác

Cuốn [@muskhelishvili1977] có lý thuyết cho các hàm Hölder trên các đường cong kín và trên các cung. Cuốn [@kress2014] trình bày ngắn gọn các phương trình trên đường cong kín bằng các toán tử compact và chỉ số. Cuốn [@glauert1983] giải thích lý thuyết về cánh mà dùng ít toán học. Về các hoán tử và các không gian BMO và VMO, xem N13.

Trong Mathlib [@mathlib2026], `ContinuousLinearMap.IsFredholm` là tính chất trong @thm:siec-fredholm. Các đa thức Chebyshev là `Polynomial.Chebyshev.T` và `Polynomial.Chebyshev.U`, và `Polynomial.Chebyshev.T_real_cos` là công thức $T_n(\cos\theta) = \cos n\theta$. Mathlib không có giá trị chính trên một khoảng, không có tích phân phần hữu hạn và không có toán tử $S$.
