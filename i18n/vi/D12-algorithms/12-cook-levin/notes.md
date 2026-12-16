---
title: "Ghi chú"
source: content/D12-algorithms/12-cook-levin/notes.md
source_hash: "474ab131"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1971 S. A. Cook chứng minh rằng mọi bài toán được chấp nhận bởi một máy không tất định trong thời gian đa thức đều quy dẫn về các hằng đúng ở dạng chuẩn tuyển, phần bù của tính thỏa được [@cook1971]. Ông cũng chứng minh rằng bài toán đồ thị con khó như vậy. L. A. Levin độc lập tìm ra cùng định lý cho các bài toán tìm kiếm, và liệt kê một số bài toán phổ dụng, trong đó có bài toán phủ một tập [@levin1973]. Năm 1972 R. M. Karp chỉ ra 21 bài toán là NP-đầy đủ bằng một cây các phép quy dẫn từ tính thỏa được [@karp1972]. Cây của ông chứa clique, phủ đỉnh, sắc số, chu trình Hamilton, cái túi và phân hoạch.

Năm 1973 L. Stockmeyer chứng minh rằng ba màu là khó ngay cả với đồ thị phẳng [@stockmeyer1973]. Năm 1976 M. R. Garey, D. S. Johnson và L. Stockmeyer làm đơn giản nhiều phép quy dẫn như vậy [@garey1976], và Garey và Johnson tập hợp các bài toán NP-đầy đủ đã biết trong cuốn sách năm 1979 của họ [@garey1979]. Năm 1984 C. A. Tovey chặn số lần xuất hiện của mỗi biến [@tovey1984]. Năm 1979 B. Aspvall, M. F. Plass và R. E. Tarjan đưa 2-SAT về thời gian tuyến tính [@aspvall1979].

Phương pháp của Davis và Putnam [@davis1960] và dạng quay lui của nó do Davis, Logemann và Loveland đưa ra [@davis1962] là nền tảng của các bộ giải hiện đại. Năm 1994 S. Kirkpatrick và B. Selman nghiên cứu ngưỡng của các công thức ngẫu nhiên [@kirkpatrick1994]. Năm 1999 U. Schöning đưa ra bước ngẫu nhiên của ông cho 3-SAT [@schoning1999], và năm 2003 G. J. Woeginger khảo sát các thuật toán chính xác cho các bài toán NP-khó [@woeginger2003].

## Đi tiếp từ đây

D14 Độ phức tạp tính toán trình bày không gian, phân cấp đa thức và mạch, và chứng minh thêm nhiều bài toán là đầy đủ cho các lớp của chúng. F2 Logic nghiên cứu các công thức mệnh đề và các bộ giải dựa trên DPLL. D15 Thuật toán ngẫu nhiên phân tích các bước ngẫu nhiên như bước ngẫu nhiên của Schöning. C7 Tối ưu tổ hợp đưa ra các thuật toán xấp xỉ cho các bài toán NP-khó, và D25 Chứng minh kiểm tra được theo xác suất chỉ ra rằng một số bài toán trong đó không thể xấp xỉ tốt.

## Sách khác

J. Kleinberg và É. Tardos [@kleinberg2006, Chapter 8] quy dẫn 3-SAT về tập độc lập, về chu trình Hamilton có hướng, về tô màu với ba màu và về tổng tập con với các khối ghép gần với các khối ghép của chương này, và xếp các bài toán NP-đầy đủ thành các họ. T. H. Cormen, C. E. Leiserson, R. L. Rivest và C. Stein [@cormen2022, Chapter 34] chứng minh tính khó của tính thỏa được của mạch trước, và quy dẫn từ nó về tính thỏa được, 3-SAT, clique, phủ đỉnh, chu trình Hamilton, bài toán người du lịch và tổng tập con.
