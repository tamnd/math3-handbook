---
title: "Ghi chú"
source: content/C4-optimization/08-newton-quasi-newton/notes.md
source_hash: "d5e857c6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phương pháp Newton cho phương trình có từ I. Newton và J. Raphson ở thế kỷ mười bảy, và phần ghi chú của N1 kể lịch sử của nó. Với bài toán cực tiểu, phương pháp được áp dụng cho $\nabla f = 0$. C. F. Gauss tính quỹ đạo của các hành tinh và sao chổi bằng bình phương tối thiểu, và trong cuốn sách năm 1809 ông suy ra bình phương tối thiểu từ luật phân phối chuẩn của sai số [@gauss1809]. Phương pháp Gauss-Newton mang tên ông. K. Levenberg thêm một bội của ma trận đơn vị vào ma trận của nó năm 1944, để bước trở nên ngắn hơn và quay về phía gradient âm [@levenberg1944]. D. Marquardt tìm ra cùng bước đó năm 1963 và đưa ra một quy tắc thay đổi độ tắt dần từ bước này sang bước sau [@marquardt1963].

W. Davidon, một nhà vật lý tại Phòng thí nghiệm Quốc gia Argonne, viết phương pháp tựa Newton đầu tiên trong một báo cáo năm 1959 [@davidon1959]. Phương pháp của ông giữ một xấp xỉ của nghịch đảo ma trận Hesse và thay đổi nó sau mỗi bước từ sự thay đổi của gradient. Báo cáo được công bố trong số đầu tiên của SIAM Journal on Optimization năm 1991. R. Fletcher và M. Powell nghiên cứu phương pháp năm 1963, và cập nhật của nó nay được gọi là DFP. Năm 1970 bốn bài báo tìm ra cập nhật BFGS, mỗi bài bằng lập luận riêng của mình [@broyden1970; @fletcher1970; @goldfarb1970; @shanno1970]. Broyden nghiên cứu một họ cập nhật hạng hai, Fletcher một họ giữ các ma trận xác định dương, Goldfarb sự thay đổi ít nhất trong một chuẩn có trọng số, và Shanno số điều kiện của các ma trận.

P. Wolfe phát biểu các điều kiện giảm đủ và điều kiện độ cong năm 1969 và chứng minh rằng chúng cho sự hội tụ [@wolfe1969]. J. Dennis và J. Moré chứng minh năm 1974 rằng một phương pháp tựa Newton với các bước đơn vị hội tụ siêu tuyến tính khi và chỉ khi các ma trận của nó tác động như ma trận Hesse dọc theo các bước [@dennis1974]. J. Nocedal chỉ giữ $m$ cặp $(s_i, y_i)$ cuối cùng năm 1980 và áp dụng cập nhật nghịch đảo bằng phép đệ quy hai vòng [@nocedal1980]. Với thay đổi này phương pháp chỉ cần bộ nhớ $O(mn)$, và nó trở thành phương pháp thông dụng cho các bài toán trơn lớn.

Phân tích phương pháp Newton tắt dần trong @sec:qnwt-damped theo S. Boyd và L. Vandenberghe [@boyd2004, Section 9.5]. Y. Nesterov và A. Nemirovski định nghĩa các hàm tự tương hợp, mà với chúng các cận chỉ phụ thuộc vào độ giảm Newton.

## Đi về đâu

Chương 9 thực hiện các bước Newton tắt dần trên các hàm chắn. Tính tự tương hợp kiểm soát các bước này, và độ giảm của @def:qnwt-decrement cho biết khi nào một bước định tâm hoàn tất. Chương 10 thay ma trận Hesse trong mô hình bậc hai bằng $L I$ và thêm một số hạng không trơn. Chương 11 thay gradient bằng một ước lượng ngẫu nhiên. Hiệu của các ước lượng như vậy có nhiễu, nên các cặp $(s_k, y_k)$ của một phương pháp tựa Newton khó dùng ở đó. Chương 12 xét các bài toán không lồi, nơi ma trận Hesse không nhất thiết xác định dương và các ý tưởng của @sec:qnwt-modified trở lại.

## Các sách khác

J. Nocedal và S. Wright [@nocedal2006] là tài liệu tham khảo chuẩn cho các phương pháp của chương này. Chương 3 bàn về tìm kiếm theo đường, Chương 4 về vùng tin cậy, Chương 6 và 7 về các phương pháp tựa Newton và L-BFGS, và Chương 10 về bình phương tối thiểu. S. Boyd và L. Vandenberghe [@boyd2004, Chapter 9] trình bày phương pháp Newton cho các bài toán lồi với độ giảm và tính tự tương hợp.
