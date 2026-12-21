---
title: Ghi chú
source: content/T4-elliptic-curves/10-complex-multiplication/notes.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Lịch sử

Gauss xây dựng lý thuyết các dạng toàn phương hai biến trong Phần V của *Disquisitiones Arithmeticae* [@gauss1801]. Ông rút gọn các dạng, đếm các lớp, và phỏng đoán rằng mỗi số lớp chỉ xuất hiện với hữu hạn định thức âm. Cũng trong những năm đó, ông tìm ra công thức cho số điểm của $y^2 = x^3 - x$ modulo $p$ mà Mục 10.6 chứng minh.

Kronecker nhận thấy rằng các môđun kỳ dị sinh ra các mở rộng abel của các trường bậc hai ảo, và ông hy vọng dựng được mọi mở rộng như vậy theo cách này. Cuốn *Lehrbuch der Algebra* của Weber phát triển chi tiết lý thuyết các đa thức lớp và lập bảng nhiều môđun kỳ dị [@weber1908]. Deuring phân loại các vành tự đồng cấu vào năm 1941 [@deuring1941], và về sau ông mô tả cách một đường cong CM rút gọn modulo $p$.

Heegner giải bài toán số lớp bằng một vào năm 1952 [@heegner1952], nhưng thoạt đầu bài báo của ông không được chấp nhận. Baker và Stark đưa ra các chứng minh độc lập vào năm 1966 và 1967 [@baker1966; @stark1967]. Sau đó, năm 1969, Stark chỉ ra rằng rốt cuộc chứng minh của Heegner là đúng.

## Sách khác

[@cox2013] kể toàn bộ câu chuyện, từ các dạng của Gauss tới lý thuyết trường các lớp và định lý Deuring, với các chứng minh mà ta trích dẫn. [@irelandrosen1990, Chapter 18] đếm điểm trên $y^2 = x^3 - x$ và $y^2 = x^3 + 1$ bằng các tổng Jacobi. [@washington2008, Chapter 10] trình bày phép nhân phức ở mức độ của chương này, với các ví dụ trên trường hữu hạn. [@silverman2009, Chapter VI] trình bày phía giải tích.

## Liên kết

N5, Chương 13, đã dựng $j$ và miền cơ bản được dùng cho phép rút gọn. A4, các Chương 3 và 4, cho các vành số nguyên bậc hai và tính phân tích duy nhất trong $\mathbb{Z}[\omega]$. T1, Chương 6, đếm các tổng hai bình phương, điều được dùng cho tính duy nhất trong @thm:cmul-gaussian-count.

## Đi tiếp từ đây

T2 nghiên cứu các trường bậc hai, vành các số nguyên của chúng và nhóm lớp của chúng, tức là phía iđêan của các dạng ở Mục 10.3. T6 dựng trường lớp Hilbert, mà @thm:cmul-integrality hướng tới. T16 chứng minh định lý chính của phép nhân phức và gặp các điểm Heegner, tức các điểm CM trên các đường cong modula, trong công trình của Gross, Zagier và Kolyvagin. Chương 7 đã dùng các đa thức lớp của Mục 10.5 cho các chứng minh tính nguyên tố.
