---
title: Ghi chú
source: content/C3-numerical-linear-algebra/03-lu-cholesky/notes.md
source_hash: "8f43555d"
translator: agent
reviewed_by: ""
---

## Lịch sử

A.-L. Cholesky, một sĩ quan và nhà trắc địa người Pháp, đã tìm ra phương pháp của mình cho các phương trình chuẩn của phép bình sai trắc địa, và E. Benoit đã công bố nó năm 1924, sau khi Cholesky mất trong Chiến tranh thế giới thứ nhất [@benoit1924]. A. Turing đã mô tả phép khử như một phép phân tích thành các ma trận tam giác và đã nghiên cứu các sai số làm tròn của nó năm 1948 [@turing1948]. J. Wilkinson đã chứng minh cận sai số ngược của phép khử với hệ số tăng trưởng, đã đưa ra cận @eq:luc-complete-bound cho chọn trụ toàn phần, và đã dùng ma trận $W_n$ để chỉ ra rằng $2^{n - 1}$ là chặt cho chọn trụ một phần [@wilkinson1961].

Người ta đã phỏng đoán rằng chọn trụ toàn phần có $\rho_n \le n$ với các ma trận thực. N. Gould đã tìm ra một phản ví dụ cấp 13 bằng tối ưu hóa số [@gould1991], và A. Edelman đã xác nhận nó trong số học chính xác sau một thay đổi nhỏ của dữ liệu [@edelman1992]. Cận cho chọn trụ kiểu quân xe được chứng minh năm 1997 [@foster1997]. L. Trefethen và R. Schreiber đã đo sự tăng trưởng của các ma trận ngẫu nhiên và tìm ra các tốc độ $n^{2/3}$ và $n^{1/2}$ [@trefethenschreiber1990].

J. Bunch và B. Parlett đã dùng các trụ cấp 2 với một phép tìm kiếm trên toàn bộ khối đang xử lý năm 1971 [@bunchparlett1971]. J. Bunch và L. Kaufman đã thu gọn phép tìm kiếm xuống hai cột với hằng số $\alpha$ của @eq:luc-alpha [@bunch1977]. C. Ashcraft, R. Grimes và J. Lewis đã chỉ ra rằng nhân tử $L$ của chọn trụ Bunch-Kaufman có thể không bị chặn, và đã đề xuất các biến thể bị chặn. LAPACK hiện cung cấp một biến thể kiểu quân xe bên cạnh bản gốc [@ashcraft1998].

BLAS cấp 1 xuất hiện năm 1979 [@lawson1979], BLAS cấp 2 năm 1988 [@dongarra1988], và BLAS cấp 3 năm 1990 [@dongarra1990]. LAPACK được xây dựng trên các phép toán cấp 3, và LU khối của nó là thuật toán của @sec:luc-lu. W. Hager đã đề xuất phép ước lượng của @sec:luc-estimate năm 1984 [@hager1984], và N. Higham đã biến nó thành mã được LAPACK sử dụng [@higham1988]. C. Moler đã phân tích tinh chỉnh lặp với một phần dư trong độ chính xác mở rộng [@moler1967]. E. Carson và N. Higham đã đưa ra phép phân tích trong ba độ chính xác, điều làm cho tinh chỉnh với các nhân tử trong độ chính xác nửa trở nên thực dụng [@carsonhigham2018].

## Đi tiếp từ đây

Chương 4 thay phép khử bằng các phép biến đổi trực giao, không có hệ số tăng trưởng, với chi phí gấp đôi. Chương 11 hoàn tất câu chuyện của @sec:luc-refinement: GMRES với tiền điều kiện là các nhân tử trong độ chính xác thấp giải phương trình hiệu chỉnh cho các ma trận có $u_f \kappa(A) > 1$. Chương 13 dùng các nhân tử LU không đầy đủ và Cholesky không đầy đủ làm tiền điều kiện, và các phần bù Schur của @sec:luc-schur cho biết khi nào các nhân tử như vậy tồn tại.

## Sách khác

N. Higham [@higham2002, Chapters 9 to 12 and 15] trình bày đầy đủ chương này: LU và các hệ số tăng trưởng của nó, Cholesky và trường hợp đối xứng không xác định, tinh chỉnh lặp và ước lượng số điều kiện. G. Golub và C. Van Loan [@golubvanloan2013, Chapters 3 and 4] đưa ra các thứ tự vòng lặp, các thuật toán khối và các phân tích đối xứng cùng với chi phí của chúng. L. Trefethen và D. Bau [@trefethenbau1997, Lectures 20 to 23] đưa ra một trình bày ngắn về LU, chọn trụ, tính ổn định của phép khử và Cholesky, với sự tăng trưởng ngẫu nhiên của @fig:luc-growth-random.
