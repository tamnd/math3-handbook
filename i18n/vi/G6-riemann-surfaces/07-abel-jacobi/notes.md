---
title: "Ghi chú"
source: content/G6-riemann-surfaces/07-abel-jacobi/notes.md
source_hash: "93676a59"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tháng 10 năm 1826, Abel nộp cho Viện Hàn lâm Paris bài báo lớn của ông về tổng các tích phân của các hàm đại số. Các người thẩm định không viết nhận xét về bài báo khi ông còn sống, và nó được in năm 1841 [@abel1841]. Bài báo xét tổng các tích phân của một hàm đại số, lấy tới các điểm mà một đường cong cắt một đường cong thứ hai biến thiên. @prop:ajac-trace là trường hợp của các vi phân chỉnh hình và các đường cong $f = t$. Abel cũng đã tìm ra hai chu kỳ của nghịch đảo của một tích phân eliptic [@abel1827b], và Jacobi khai triển các hàm này thành các chuỗi theta [@jacobi1829].

Năm 1832, Jacobi đặt vấn đề nghịch đảo các tích phân siêu eliptic và đặt tên Abel cho chúng [@jacobi1832]. Năm 1835, ông chứng minh rằng một hàm một biến không thể có ba chu kỳ độc lập. Ông cũng chỉ ra rằng phải nghịch đảo hai tích phân cùng lúc để được các hàm hai biến có bốn chu kỳ [@jacobi1835]. @exr:ajac-jacobi đi theo con đường này. Göpel và Rosenhain giải trường hợp giống $2$, và Weierstrass giải trường hợp siêu eliptic không lâu sau đó. Năm 1857, Riemann xét mọi hàm đại số [@riemann1857]. Ông cắt mở mặt, tìm ra các hệ thức song tuyến và dựng hàm theta $g$ biến từ các chu kỳ.

## Đi tiếp từ đây

Chương 8 chứng minh rằng mỗi mặt Riemann compact là một đường cong đại số. Chương 9 chứng minh định lý đơn trị hóa, cho một chứng minh thứ hai rằng một mặt giống $1$ là một xuyến.

Trong Mathlib [@mathlib2026], chúng tôi tìm thấy lưới của hai chu kỳ dưới tên `PeriodPair.lattice`, hàm `PeriodPair.weierstrassP` và phương trình vi phân của nó. Chúng tôi không tìm thấy ở đó ma trận chu kỳ của một mặt, đa tạp Jacobi, định lý Abel hay định lý nghịch đảo.

## Sách khác

Forster [@forster1981] chứng minh định lý Abel bằng các nghiệm trơn của @lem:ajac-weak-solution và suy ra định lý nghịch đảo như chúng tôi làm. Farkas và Kra [@farkaskra1992] cắt mở mặt và dùng các vi phân loại ba, và các ông trình bày chi tiết định lý của Riemann về các không điểm của hàm theta. Miranda [@miranda1995] đưa ra các chứng minh cho các đường cong đại số, còn McKean và Moll [@mckeanmoll1997] chỉ xét giống $1$. Các bài giảng của Mumford [@mumford1983] bắt đầu từ các hàm theta.
