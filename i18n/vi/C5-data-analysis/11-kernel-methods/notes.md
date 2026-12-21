---
title: "Ghi chú"
source: content/C5-data-analysis/11-kernel-methods/notes.md
source_hash: "b68344dc"
translator: agent
reviewed_by: ""
---

## Lịch sử

J. Mercer nghiên cứu các hạch của phương trình tích phân năm 1909 và chứng minh khai triển của @thm:krn-mercer [@mercer1909]. I. Schur chứng minh định lý tích năm 1911 [@schur1911], và S. Bochner mô tả các hạch bất biến với phép tịnh tiến như các biến đổi Fourier của các độ đo năm 1932 [@bochner1932]. E. H. Moore phát triển các hạch xác định dương trên các tập tổng quát trong những năm 1910, theo lời kể của Aronszajn [@aronszajn1950]. N. Aronszajn tập hợp lý thuyết về các hạch tái sinh năm 1950, với phép xây dựng của @thm:krn-moore-aronszajn và các quy tắc như @exr:krn-aronszajn [@aronszajn1950].

G. Kimeldorf và G. Wahba chứng minh năm 1971 rằng các spline làm trơn và các mô hình khớp có phạt khác trong một RKHS là các tổng hữu hạn của các hàm hạch [@kimeldorf1971]. B. Schölkopf, R. Herbrich và A. Smola chứng minh định lý biểu diễn tổng quát của @thm:krn-representer năm 2001 [@scholkopf2001].

B. Boser, I. Guyon và V. Vapnik kết hợp bộ phân loại lề cực đại với các hạch năm 1992 [@boser1992], và C. Cortes và V. Vapnik thêm lề mềm năm 1995 [@cortes1995]. J. Platt đưa ra phương pháp tối ưu cực tiểu tuần tự năm 1998 [@platt1998]. Cùng năm đó B. Schölkopf, A. Smola và K.-R. Müller đề xuất các thành phần chính hạch [@scholkopf1998]. A. Rahimi và B. Recht đưa ra các đặc trưng Fourier ngẫu nhiên năm 2007 [@rahimi2007].

## Đi tiếp từ đây

Tập C12 Toán học của học máy chặn sai số kiểm tra của các máy hạch bằng chuẩn trong RKHS. Tập đó cũng xem một hạch như hiệp phương sai của một quá trình Gauss. Khi đó hồi quy ridge hạch cho trung bình hậu nghiệm, còn mức phạt $\lambda$ ứng với phương sai của nhiễu.

## Sách khác

B. Schölkopf và A. Smola [@scholkopf2002] trình bày sâu về các hạch, máy vectơ hỗ trợ và các thành phần chính hạch, với nhiều hạch cho chuỗi ký tự và đồ thị. A. Berlinet và C. Thomas-Agnan [@berlinet2004] trình bày lý thuyết về các không gian Hilbert hạch tái sinh và cách dùng chúng trong xác suất và thống kê. T. Hastie, R. Tibshirani và J. Friedman [@hastie2009] đặt các phương pháp hạch bên cạnh các phương pháp khác của học thống kê, với các spline làm trơn là ví dụ chính.
