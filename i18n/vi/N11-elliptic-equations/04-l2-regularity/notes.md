---
title: "Ghi chú"
source: content/N11-elliptic-equations/04-l2-regularity/notes.md
source_hash: "08d80aa4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1900, trong Bài toán 19 của danh sách nổi tiếng của mình [@hilbert1902b], Hilbert hỏi liệu nghiệm của các bài toán biến phân chính quy có luôn giải tích hay không. Câu hỏi này làm cho tính chính quy trở thành một chủ đề riêng. Với toán tử Laplace, Weyl đưa ra khẳng định đầu tiên về nghiệm yếu vào năm 1940 [@weyl1940]. Friedrichs chỉ ra cách làm trơn một nghiệm yếu của một phương trình với các hệ số biến thiên bằng cách lấy trung bình với một nhân có giá nhỏ [@friedrichs1944].

Dùng tỉ sai phân thay cho trung bình làm cho các chứng minh trở nên ngắn. Nirenberg dùng chúng vào năm 1955 cho các phương trình có cấp chẵn bất kỳ, ở bên trong và tại biên [@nirenberg1955]. Chứng minh của ông vẫn là chứng minh chuẩn, và chương này đi theo chứng minh đó. Bất đẳng thức trong @prop:edq-caccioppoli mang tên Caccioppoli, theo một bài báo của ông năm 1951 [@caccioppoli1951].

Kadlec chứng minh định lý về các miền lồi vào năm 1964 [@kadlec1964]. Kondratiev xét các góc và các hình nón cho các phương trình có cấp bất kỳ vào năm 1967 [@kondratiev1967]. Ông khai triển nghiệm theo các lũy thừa của khoảng cách tới góc, giống như người ta khai triển nghiệm của một phương trình vi phân thường tại một điểm kỳ dị. Cuốn sách của Grisvard trình bày lý thuyết đầy đủ cho các đa giác [@grisvard1985].

Aubin và Nitsche tìm ra lập luận đối ngẫu cho phần tử hữu hạn một cách độc lập [@aubin1967; @nitsche1968]. Bài báo của Nitsche dài ba trang.

## Đi tiếp từ đây

Mỗi chương sau về tính chính quy thay đổi một từ của chương này. Chương 6 thay $L^2$ bằng các không gian Hölder, và Chương 7 thay nó bằng $L^p$. Chương 9 bỏ giả thiết $A$ trơn và bắt đầu lại từ bất đẳng thức Caccioppoli. Chương 8 dùng @cor:edq-smooth cho các hàm riêng của một miền trơn. Trong Chương 12, phương pháp này cũng dùng được cho các hệ phương trình, nhưng định lý De Giorgi thì không.

Cận của @thm:edq-convex và lập luận đối ngẫu được dùng trong phần lớn các ước lượng sai số cho phần tử hữu hạn. Các chương trình tự chọn lưới đặt các tam giác nhỏ ở các góc mà không cần công thức, dựa vào độ lớn của các bước nhảy của $\nabla u_\mathcal{T}$ qua các cạnh.

## Sách khác

[@evans2010, Mục 6.3] chứng minh tính chính quy bên trong và tới biên bằng cùng phương pháp, với mọi số hạng cấp thấp trong một phép tính. [@gilbargtrudinger2001, Các mục 7.11, 8.3 và 8.4] có tỉ sai phân và các định lý, cả với các giá trị biên khác $0$. [@grisvard1985, Chương 3] xét các miền lồi với các điều kiện biên khác, và Chương 4 ở đó xét các đa giác.

Mathlib có các không gian Sobolev trên toàn không gian, được định nghĩa bằng biến đổi Fourier [@mathlib2026]. Ở đó, bước đi từ $\Delta u \in L^2$ tới $u \in H^2$ là một khẳng định về thừa số $1 + |\xi|^2$. Vào lúc viết, chúng tôi không tìm thấy ở đó tỉ sai phân của đạo hàm yếu, cũng không thấy định lý chính quy nào trên các tập mở. Quy tắc @eq:edq-parts trên các số nguyên là một bài tập mở đầu (@exr:edq-lean-parts).
