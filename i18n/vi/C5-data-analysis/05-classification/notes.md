---
title: "Ghi chú"
source: content/C5-data-analysis/05-classification/notes.md
source_hash: "e05c5203"
translator: agent
reviewed_by: ""
---

## Lịch sử

R. A. Fisher đưa ra biệt thức tuyến tính năm 1936, trên bốn số đo của hoa diên vĩ, như hướng tách hai loài tốt nhất so với độ phân tán bên trong mỗi loài [@fisher1936]. D. R. Cox đề xuất mô hình logistic cho một biến phản hồi nhị phân năm 1958 và khớp nó bằng hợp lý cực đại [@cox1958]. J. A. Nelder và R. W. M. Wedderburn xếp nó vào các mô hình tuyến tính suy rộng năm 1972, tất cả được khớp bằng một thuật toán bình phương tối thiểu có trọng số lặp [@nelder1972]. A. Albert và J. A. Anderson mô tả hiện tượng tách hoàn toàn và gần hoàn toàn và chứng minh @thm:clf-logistic-existence năm 1984 [@albert1984].

E. Fix và J. L. Hodges đề xuất các quy tắc láng giềng gần nhất trong một báo cáo cho Không quân Hoa Kỳ năm 1951. Họ chứng minh rằng quy tắc k-NN là nhất quán khi $k$ tăng theo $n$ và $k / n$ dần tới 0 [@fix1951]. T. Cover và P. Hart chứng minh chặn của @prop:clf-cover-hart năm 1967 [@cover1967]. Các đường cong ROC ra đời từ radar và phát hiện tín hiệu trong những năm 1950. J. A. Hanley và B. J. McNeil chỉ cho độc giả y khoa năm 1982 rằng diện tích dưới đường cong là xác suất xếp hạng đúng một cặp, kèm theo một sai số chuẩn [@hanley1982]. W. N. Street, W. H. Wolberg và O. L. Mangasarian đo các nhân tế bào của các khối u từ ảnh số [@street1993].

## Đi tiếp từ đây

Chương sau chọn hệ số phạt $\lambda$ và số $k$ bằng kiểm định chéo. Chương 11 của tập này dựng các biên cong bằng hạch và máy vectơ hỗ trợ. Tập C12 Toán học của học máy chặn lỗi kiểm tra của một bộ phân loại bằng lỗi huấn luyện của nó và cỡ của lớp các quy tắc của nó. Các mạng nơ-ron của tập đó kết thúc bằng hàm softmax của @def:clf-softmax.

## Sách khác

T. Hastie, R. Tibshirani và J. Friedman [@hastie2009] trình bày phân tích biệt thức, hồi quy logistic và láng giềng gần nhất cạnh nhau, với nhiều tập dữ liệu. C. M. Bishop [@bishop2006] trình bày cách nhìn xác suất về phân loại, với các mô hình sinh và các mô hình phân biệt. L. Devroye, L. Györfi và G. Lugosi [@devroye1996] chứng minh lý thuyết: sai số Bayes, tính nhất quán của các quy tắc láng giềng gần nhất và các chặn cho lỗi của mọi quy tắc.
