---
title: "Ghi chú"
source: content/D13-posets-lattices-matroids/09-geometric-lattices/notes.md
source_hash: "12d7300c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các dàn các phẳng và các dàn hình học có từ những năm 1930. Chương này không mở các bài báo của những năm đó, nên các ghi chú này không nói ai là người đầu tiên thấy sự tương ứng của @thm:glt-correspondence.

Các bài giảng của R. P. Stanley về các sắp xếp siêu phẳng chứng minh định lý mạch khuyết (@thm:glt-broken-circuits) và tính thuần túy của các tập NBC trong @exr:glt-nbc-pure, và không đặt tên cho kết quả nào trong hai kết quả đó [@stanley2007, Theorem 4.12 and Corollary 4.6]. Cũng các bài giảng đó gọi @thm:glt-modular-factor là định lý phân tích thành nhân tử theo phần tử môđula. Với định lý này, các bài giảng dẫn bài báo năm 1971 của Stanley trên tạp chí Algebra Universalis có nhan đề “Modular elements of geometric lattices” (Các phần tử môđula của dàn hình học), và với một bổ đề trong chứng minh của định lý, các bài giảng dẫn một bài báo năm 1973 của C. Greene [@stanley2007, Theorem 4.13]. Các bài giảng chứng minh rằng một đồ thị có dàn các phẳng siêu giải được khi và chỉ khi nó có một thứ tự khử hoàn hảo. Các bài giảng nói thêm rằng các đồ thị này đã xuất hiện từ trước dưới các tên gọi chordal graph (đồ thị dây cung), rigid circuit graph (đồ thị mạch cứng) và triangulated graph (đồ thị được tam giác phân) [@stanley2007, Corollary 4.10].

Lời giải của Exercise 3.96 trong cuốn Enumerative Combinatorics của Stanley dựa theo một bài tổng quan của Greene về các hàm Möbius [@stanley2012, Exercise 3.96 and its solution]. Lời giải đó ghi công hoán vị của @lem:glt-permutation, ở dạng đối ngẫu với phép giao, cho T. A. Dowling và R. M. Wilson, Proceedings of the American Mathematical Society 47 (1975). Bất đẳng thức của @thm:glt-levels là Theorem 1 của cùng bài báo đó, và Greene chứng minh trường hợp $k = 1$ của nó năm 1970. Bài tập đó cũng ghi công cho Dowling và Wilson một dạng mạnh hơn của @exr:glt-greene: nếu đẳng thức xảy ra trong @eq:glt-levels với một $k \le r/2$, thì $L$ là dàn môđula. Trong ấn bản năm 2012, bất đẳng thức $W_k \le W_{r-k}$ có mức đánh giá [5], mức mà cuốn sách đó dùng cho một bài toán chưa có lời giải.

Bài tổng quan của T. Braden, J. P. Matherne và N. Proudfoot kể lại lịch sử của @cor:glt-lines và các kết quả kế tiếp nó [@bradenmatherneproudfoot2024]. N. G. de Bruijn và P. Erdős chứng minh năm 1948 rằng $n$ điểm của mặt phẳng, không cùng nằm trên một đường thẳng, cho ít nhất $n$ đường thẳng. Chứng minh của họ không dùng hình học: $m$ tập con của $n$ điểm, sao cho mỗi cặp điểm nằm trong đúng một tập con và không tập con nào chứa mọi điểm, thỏa mãn $m \ge n$. Với một tập hữu hạn các vectơ sinh ra một không gian có số chiều $d$, T. Motzkin chứng minh $W_1 \le W_{d-1}$ năm 1951. Năm 1968, J. G. Basterfield và L. M. Kelly nêu một chứng minh không dùng hình học xạ ảnh. Năm 1975, Dowling và Wilson chứng minh $W_0 + \dots + W_k \le W_{d-k} + \dots + W_d$ với $k \le d/2$. Trong một bài báo năm 1974, họ đã nêu giả thuyết $W_k \le W_{d-k}$.

Giả thuyết của Heron, Rota và Welsh về các hệ số và giả thuyết nặng phía trên đều được chứng minh từ năm 2015 trở về sau. @sec:glt-coefficients nêu các mốc thời gian và các nguồn.

## Đi tiếp từ đây

Chương 10 định nghĩa matroid đối ngẫu, phép xóa và phép co. Đoạn $[F, E]$ của $L(M)$ trở thành dàn các phẳng của matroid nhận được khi co $F$, và quy tắc @eq:glt-deletion-contraction trở thành một quy tắc cho mọi matroid. Chương 11 đặt $\chi(M, t)$ vào trong đa thức Tutte, một đa thức hai biến có cùng quy tắc xóa và co. Các bài giảng của Stanley dùng đa thức đặc trưng của dàn các giao của một tập siêu phẳng để đếm các miền được tạo ra khi các siêu phẳng đó chia một không gian thực [@stanley2007]. Cuốn Lý thuyết Hodge tổ hợp của bộ sách này, hiện chưa được viết, xét các vành và các môđun đứng sau @thm:glt-log-concave và @thm:glt-top-heavy.

## Sách khác

- R. P. Stanley, “An introduction to hyperplane arrangements” (Nhập môn về các sắp xếp siêu phẳng) [@stanley2007]. Bài giảng 3 trình bày matroid và dàn hình học, và Bài giảng 4 trình bày mạch khuyết, phần tử môđula và dàn siêu giải được, có kèm bài tập.
- R. P. Stanley, Enumerative Combinatorics (Tổ hợp đếm), Volume 1, ấn bản thứ hai [@stanley2012]. Chương 3, về các tập sắp thứ tự, trình bày hàm Möbius của một dàn, và các bài tập của chương đó chứa các kết quả của @sec:glt-levels kèm lời giải.
- T. Braden, J. P. Matherne và N. Proudfoot, “What is... the Dowling-Wilson conjecture?” (Giả thuyết Dowling-Wilson là gì?) [@bradenmatherneproudfoot2024]. Một bài tổng quan ngắn với lịch sử của các số Whitney và một phác thảo chứng minh của @thm:glt-top-heavy.
