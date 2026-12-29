---
title: "Ghi chú"
source: content/D13-posets-lattices-matroids/01-chains-and-antichains/notes.md
source_hash: "740198db"
translator: agent
reviewed_by: ""
---

## Lịch sử

R. P. Dilworth công bố định lý của ông năm 1950 [@dilworth1950]. D. R. Fulkerson nối nó với các cặp ghép trong đồ thị hai phía năm 1956 [@fulkerson1956], và mối liên hệ này là cơ sở của @sec:dlw-matchings. Năm 1960 T. Gallai và A. N. Milgram chứng minh định lý của họ về các phủ bằng đường đi của đồ thị có hướng, và định lý Dilworth là trường hợp của định lý ấy cho các tập sắp thứ tự [@diestel2025, Section 2.5].

Năm 1960 Dilworth công bố một bài báo với nhan đề “Some combinatorial problems on partially ordered sets” [@dilworth1960]. Một bài báo của R. Freese từ năm 1974 có cụm từ “Dilworth's lattice of maximal antichains” trong nhan đề [@freese1974]. Định lý đối ngẫu, về các phủ bằng phản xích, xuất hiện muộn hơn định lý Dilworth nhiều năm, dù chứng minh của nó ngắn hơn. L. Mirsky công bố nó năm 1971 [@mirsky1971].

C. Greene và D. J. Kleitman công bố “The structure of Sperner $k$-families” năm 1976 [@greenekleitman1976b]. M. Saks công bố “A short proof of the existence of $k$-saturated partitions of partially ordered sets” năm 1979 [@saks1979]. Cùng với nửa thứ nhất của @prop:dlw-perfect, định lý đồ thị hoàn hảo của L. Lovász, từ năm 1972, cho nửa thứ hai [@lovasz1972b]. Phép quy nạp của @sec:dlw-dilworth là của F. Galvin, người đã công bố nó năm 1994 [@galvin1994]. Định lý Sperner cũ hơn tất cả các kết quả này; nó xuất hiện năm 1928 [@sperner1928].

## Đi tiếp từ đây

Chương 2 nghiên cứu các mở rộng tuyến tính của một tập sắp thứ tự, tức là các cách xếp mọi phần tử của nó thành một hàng, và chứng minh giả thuyết $1/3$-$2/3$ cho các tập sắp thứ tự có độ rộng $2$. Chương 3 dùng định lý Dilworth để chặn số chiều của một tập sắp thứ tự theo độ rộng của nó. Chương 4 định nghĩa các dàn phân phối, và Chương 5 trở lại với dàn $\mathfrak{A}(P)$ của @sec:dlw-maximum, một trong ba dàn phân phối từ các chương trước. Chương 5 cũng chứng minh kết quả của Dilworth rằng các tập dưới của một tập sắp thứ tự có độ rộng $w$ lập thành một dàn có số chiều $w$.

Ngoài cuốn sách này, cuốn sách về tổ hợp cực trị (D7) chứng minh định lý Sperner bằng các xích gồm các tập con. Cuốn sách về tối ưu tổ hợp (C7) chứng minh lại định lý Dilworth bằng các ma trận unimodular hoàn toàn. Cuốn sách về tổ hợp Olympic (D11) dùng các phản xích trong các bài toán.

## Sách khác

[@stanley2012, Chapter 3] trình bày các tập sắp thứ tự và các dàn, trong đó có các dàn phân phối gồm các tập dưới. [@diestel2025, Section 2.5] chứng minh định lý Gallai-Milgram và suy ra định lý Dilworth từ đó, như @exr:dlw-gallai-milgram làm. Cuốn sách của W. T. Trotter về số chiều của tập sắp thứ tự và cuốn sách của B. A. Davey và H. A. Priestley về dàn và thứ tự là những sách nhập môn khác.

Mathlib có các vị từ `IsChain` và `IsAntichain` [@mathlib2026], và @exr:dlw-lean-easy dùng chúng. Nó có cận của Sperner dưới tên `IsAntichain.sperner`, nhưng không có định lý Dilworth hay định lý Mirsky.
