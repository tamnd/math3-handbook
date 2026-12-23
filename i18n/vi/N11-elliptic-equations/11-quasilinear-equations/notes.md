---
title: "Ghi chú"
source: content/N11-elliptic-equations/11-quasilinear-equations/notes.md
source_hash: "658b85f6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lagrange tìm ra phương trình của đồ thị có diện tích nhỏ nhất như một ví dụ cho phương pháp biến phân mới của ông [@lagrange1760]. Năm 1835, Scherk đưa ra các nghiệm mới, trong đó có @eq:eql-scherk [@scherk1835]. Vào thế kỷ mười chín, Plateau nhúng những sợi dây có nhiều hình dạng vào nước xà phòng, và lần nào cũng có một màng [@plateau1873]. Việc chứng minh rằng với mỗi sợi dây đều có một màng trở thành một bài toán của các nhà toán học, và bài toán này mang tên ông.

Năm 1912, Bernstein có ý tưởng trung tâm của chương này. Ông tìm cận cho nghiệm và gradient của nó trước khi có nghiệm, và ông làm điều đó nhờ các hàm so sánh [@bernstein1912b]. Phương pháp của ông dành cho hai biến. Năm 1927, Haar giải bài toán diện tích nhỏ nhất trên các miền phẳng lồi. Điều kiện của ông nói về các mặt phẳng qua ba điểm của đường cong biên [@haar1927]. Điều kiện độ dốc bị chặn với hai mặt phẳng tại mỗi điểm là dạng mà Hartman và Stampacchia dùng năm 1966 [@hartmanstampacchia1966].

Năm 1934, Leray và Schauder đưa ra định lý điểm bất động, và nhờ đó người ta có thể xử lý các phương trình với hệ số dạng tổng quát [@lerayschauder1934]. Chứng minh của họ dùng bậc của một ánh xạ, một số đếm các nghiệm và không thay đổi khi $t$ thay đổi. Năm 1955, Schaefer tìm ra chứng minh ngắn nhờ định lý Schauder [@schaefer1955]. Khi có nhiều hơn hai biến, vẫn còn thiếu một điều, đó là cận Hölder của gradient. Nó đến cùng với định lý của De Giorgi và Nash năm 1957.

Jenkins và Serrin tìm ra điều kiện đúng trên miền cho phương trình mặt cực tiểu [@jenkinsserrin1968]. Một năm sau, Serrin xét các phương trình tựa tuyến tính tổng quát, với một danh sách dài các ví dụ [@serrin1969]. Cận bên trong của gradient có lịch sử riêng, từ Finn [@finn1954] đến Bombieri, De Giorgi và Miranda [@bombieridegiorgimiranda1969] và Korevaar [@korevaar1986].

## Đi tiếp từ đây

Một nghiệm của phương trình mặt cực tiểu trên toàn bộ mặt phẳng là một hàm afin. Đây là một định lý của Bernstein [@bernstein1915]. Fleming, De Giorgi, Almgren và Simons chứng minh định lý này cho các hàm trên $\mathbb{R}^n$ với $n \le 7$. Với $n = 8$, Bombieri, De Giorgi và Giusti tìm ra một nghiệm không phải là hàm afin [@bombieri1969].

Một màng trong không gian không nhất thiết là một đồ thị. Douglas dùng các ánh xạ từ đĩa để giải bài toán Plateau cho mọi đường cong kín không tự cắt [@douglas1931]. G3 nghiên cứu hình học của các mặt này, và N20 xét các mặt có diện tích nhỏ nhất một cách tổng quát. N17 trực tiếp tìm các hàm làm cho một tích phân đạt giá trị nhỏ nhất. Ở đó, với một lớp lớn các mật độ, một hàm như thế tồn tại, và câu hỏi là nó có trơn hay không.

Chương 12 chuyển sang các hệ. Ở đó nguyên lý so sánh không còn đúng, và do đó mọi lập luận của @sec:eql-boundary-gradient và @sec:eql-interior-gradient cũng không còn dùng được.

## Sách khác

[@gilbargtrudinger2001] là tài liệu chuẩn về chủ đề này. Chương 11 của cuốn đó có các định lý điểm bất động, và Chương 13 có cận Hölder của gradient. Các Chương 14 và 15 tìm cận của gradient tại biên và ở bên trong, và Chương 16 xét các phương trình về độ cong trung bình. Các phương trình ở đó có thể chứa $x$ và $u$. [@evans2010, Mục 9.2] có định lý Schaefer với một ví dụ. [@hanlin2011, Chương 6] so sánh nhiều phương pháp để chứng minh sự tồn tại.

Mathlib có định lý điểm bất động cho các ánh xạ co, nhưng không có định lý Schauder, và do đó không có @thm:eql-leray-schauder [@mathlib2026]. Nó cũng không có phương trình mặt cực tiểu. Tích phân đầu của đường dây xích trong @exr:eql-lean-catenary chỉ cần đạo hàm của cosin hyperbolic.
