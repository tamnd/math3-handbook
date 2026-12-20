---
title: "Ghi chú"
source: content/C5-data-analysis/07-k-means/notes.md
source_hash: "65d1f7c2"
translator: agent
reviewed_by: ""
---

## Lịch sử

H. Steinhaus đặt ra bài toán k-means năm 1956 cho một vật thể có mật độ cho trước. Ông tìm $k$ phần có tổng mômen quán tính quanh tâm của chúng nhỏ nhất, và ông đề xuất luân phiên giữa các phần và các tâm [@steinhaus1956]. S. Lloyd tìm ra cùng phép luân phiên đó năm 1957 cho các mức của một bộ lượng tử hóa trong điều chế xung mã. Bản ghi nhớ của ông tại Bell Laboratories mãi đến năm 1982 mới được công bố [@lloyd1982]. J. MacQueen đặt tên k-means cho phương pháp này năm 1967, trong một dạng cập nhật trung bình sau mỗi điểm [@macqueen1967].

J. Ward đề xuất năm 1963 việc gộp ở mỗi bước hai nhóm mà khi gộp thì hàm mục tiêu mất mát ít nhất, với tổng bình phương sai số là ví dụ chính của ông [@ward1963]. G. Lance và W. Williams đưa ra công thức cập nhật cho các liên kết thông dụng năm 1967 [@lance1967]. J. Gower và G. Ross chỉ ra năm 1969 rằng liên kết đơn chính là cây khung nhỏ nhất [@gower1969], mà cách dựng tham lam của nó đã được J. Kruskal chứng minh năm 1956 [@kruskal1956].

P. Rousseeuw đưa ra các silhouette năm 1987 [@rousseeuw1987], còn L. Hubert và P. Arabie hiệu chỉnh chỉ số Rand theo yếu tố ngẫu nhiên năm 1985 [@hubert1985]. R. Tibshirani, G. Walther và T. Hastie đề xuất thống kê khoảng cách năm 2001 [@tibshirani2001]. J. Kleinberg chứng minh định lý bất khả của ông năm 2002 [@kleinberg2002]. S. Dasgupta chỉ ra năm 2008 rằng bài toán là NP-khó với hai cụm trong số chiều cao [@dasgupta2008], và D. Aloise cùng các đồng tác giả đưa ra một chứng minh ngắn năm 2009 [@aloise2009]. Chứng minh đó thay cho một chứng minh không đúng của P. Drineas, A. Frieze, R. Kannan, S. Vempala và V. Vinay từ năm 2004. D. Arthur và S. Vassilvitskii đề xuất k-means++ năm 2007, với cận của @thm:kmc-plusplus [@arthur2007].

## Đi tiếp từ đây

Tập C12 Toán học của học máy xem phân cụm như một phần của học không giám sát.

## Sách khác

T. Hastie, R. Tibshirani và J. Friedman [@hastie2009, Chapter 14] trình bày k-means, phân cụm phân cấp và thống kê khoảng cách, với nhiều ví dụ. C. Bishop [@bishop2006, Chapter 9] suy ra k-means như một giới hạn của thuật toán EM cho các mô hình hỗn hợp. J. Kleinberg và É. Tardos [@kleinberg2006, Section 4.7] chứng minh rằng liên kết đơn làm cực đại độ giãn cách, với cây khung nhỏ nhất.
