---
title: "Ghi chú"
source: content/C1-numerical-analysis/06-quadrature/notes.md
source_hash: "0bacebce"
translator: agent
reviewed_by: ""
---

## Lịch sử

I. Newton và R. Cotes tìm ra các công thức mang tên họ vào đầu thế kỷ mười tám, bằng cách lấy tích phân đa thức nội suy tại các điểm cách đều. Năm 1814, C. F. Gauss nhận thấy rằng các nút tự do làm bậc tăng gấp đôi, và ông tính bằng tay các nút và các trọng số với đến 7 điểm; về sau, C. G. J. Jacobi giải thích các công thức này bằng các đa thức trực giao. L. Euler và C. Maclaurin tìm ra công thức tổng của @sec:qdr-euler-maclaurin một cách độc lập trong các thập niên 1730 và 1740, như một công cụ để tính tổng các chuỗi hội tụ chậm, không phải để lấy tích phân. Năm 1913, G. Peano đưa ra dạng nhân của sai số của một công thức.

C. W. Clenshaw và A. R. Curtis đề xuất công thức của @sec:qdr-clenshaw-curtis vào năm 1960 [@clenshaw1960], và năm 2008, Trefethen [@trefethen2008] giải thích vì sao nó chính xác gần như Gauss. Năm 1969, G. H. Golub và J. H. Welsch tính các công thức Gauss từ các giá trị riêng của ma trận Jacobi [@golub1969]. Năm 1967, J. N. Lyness và C. B. Moler dùng các giá trị phức của biến để lấy đạo hàm [@lynessmoler1967], và năm 1998, W. Squire và G. Trapp biến điều này thành đạo hàm bước phức của @sec:qdr-differences [@squire1998]. Thư viện QUADPACK [@piessens1983] năm 1983, xây dựng trên các cặp Gauss-Kronrod, vẫn nằm bên trong nhiều hệ thống, và năm 2000, Gander và Gautschi [@gander2000] chỉ ra các chương trình thích nghi đơn giản thất bại thế nào và cách sửa chúng.

## Đi tiếp từ đây

Chương 9 tính các giá trị riêng của các ma trận ba đường chéo đối xứng, điều này cho thuật toán Golub-Welsch của @sec:qdr-gauss tốc độ của nó. Các Chương 10 và 11 xây dựng các phương pháp cho phương trình vi phân thường từ các công thức của chương này. Một phương pháp Runge-Kutta là một công thức cầu phương cho $\int y'$ trên một bước với các giá trị được tính dọc đường. Một phương pháp Adams lấy tích phân đa thức nội suy của các giá trị trước đó của $y'$, giống như một công thức Newton-Cotes. Các sai phân hữu hạn của @sec:qdr-differences trở lại trong tập C10, Phương trình đạo hàm riêng số. Với các tích phân trong nhiều chiều, tập C13, Phương pháp Monte Carlo, tiếp nhận ở nơi các công thức tích dừng lại.

## Sách khác

Davis và Rabinowitz [@davis1984] là tài liệu tham khảo chuẩn về cầu phương, với lý thuyết sai số, nhiều công thức và các bảng. Süli và Mayers [@suli2003] trình bày các công thức Newton-Cotes, Gauss và ghép cùng công thức Euler-Maclaurin ở mức của chương này, với đầy đủ chứng minh. Trefethen [@trefethen2019] so sánh Gauss và Clenshaw-Curtis trong một chương ngắn có chương trình. Higham [@higham2002] bàn về các sai số làm tròn của sai phân hữu hạn và của phép lấy tổng trong các công thức cầu phương.
