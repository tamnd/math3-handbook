---
title: "Ghi chú"
source: content/D12-algorithms/01-ram-amortized/notes.md
source_hash: "86d7fa2c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1969, C. A. R. Hoare đưa ra một hệ quy tắc cho các chứng minh về chương trình [@hoare1969]. Quy tắc của ông cho một vòng lặp là phương pháp của @sec:amz-invariants: một khẳng định mà thân vòng lặp giữ đúng sẽ đúng khi vòng lặp kết thúc, cùng với phủ định của điều kiện lặp. Quy tắc chỉ chứng minh tính đúng bộ phận, tức là kết quả trong trường hợp vòng lặp dừng, và tính dừng cần một lập luận riêng.

E. W. Dijkstra xây dựng các chương trình cùng với chứng minh của chúng trong cuốn sách *A Discipline of Programming* năm 1976 [@dijkstra1976]. Các vòng lặp của ông đi kèm một bất biến và một hàm nguyên mà mỗi lượt làm giảm, tức là một biến thiên theo cách nói của chương này. Chương 14 của cuốn sách là bài toán lá cờ Hà Lan, mà @alg:amz-dutch-flag giải.

S. A. Cook và R. A. Reckhow định nghĩa máy truy cập ngẫu nhiên và chi phí của các phép tính trên nó vào năm 1973 [@cook1973]. Họ nghiên cứu cả chi phí 1 cho mỗi phép toán và một chi phí tăng theo độ dài của các số. Máy RAM theo từ của @def:amz-word-ram nằm giữa hai cách đó: chi phí đơn vị, nhưng chỉ cho các số có $w$ bit.

Năm 1985, R. E. Tarjan đặt tên cho phân tích khấu hao và mô tả hai cách nhìn của nó [@tarjan1985]. Cách nhìn của chủ ngân hàng lưu tín dụng trong cấu trúc, như trong @sec:amz-accounting, và cách nhìn của nhà vật lý dùng một thế năng, như trong @sec:amz-potential. @exr:amz-splay-path cho thấy chúng chứng minh được cùng các cận. Tarjan phát triển phương pháp này cho các cấu trúc tự điều chỉnh, như cây splay của @exr:amz-splay-path, mà các thao tác đơn lẻ có thể chậm nhưng các dãy thao tác thì nhanh.

D. E. Knuth phân tích phép tìm giá trị lớn nhất trong tập đầu tiên của *The Art of Computer Programming* [@knuth1968, Section 1.2.10]. Ông thấy rằng giá trị lớn nhất hiện thời thay đổi trung bình $H_n - 1$ lần, tức là số kỷ lục của @thm:amz-records trừ đi kỷ lục đầu tiên. Năm 1976, ông đề xuất các nghĩa của $\Omega$ và $\Theta$ mà D1 dùng [@knuth1976], và @exr:amz-knuth-omega so sánh chúng với nghĩa cũ hơn của $\Omega$.

## Đi tiếp từ đây

Chương 2 đếm số phép so sánh, dùng $\log_2 n! = n \log_2 n - \Theta(n)$ cho cận dưới của bài toán sắp xếp và tính chi phí kỳ vọng của sắp xếp nhanh bằng biến chỉ thị. Chương 3 nhân các số lớn trong mô hình bit của @sec:amz-ram. Phương pháp thế năng quay lại ở Chương 4 cho đống và bảng băm có thể lớn lên, ở Chương 5 cho union-find với cận theo hàm Ackermann ngược, và ở Chương 10 cho hàm tiền tố của một xâu. Kỳ vọng và biến chỉ thị được trình bày trong P1, Chương 4 và 5.

## Sách khác

T. H. Cormen, C. E. Leiserson, R. L. Rivest và C. Stein [@cormen2022] trình bày bất biến vòng lặp và máy RAM ở Chương 2, bài toán tuyển dụng và biến chỉ thị ở Chương 5, và ba phương pháp phân tích khấu hao ở Chương 16. Các ví dụ của họ là bộ đếm nhị phân, ngăn xếp với multipop và bảng động. Knuth [@knuth1968, Section 1.2.10] phân tích một thuật toán với đầy đủ chi tiết, gồm giá trị trung bình, phương sai và các trường hợp cực biên của chi phí.
