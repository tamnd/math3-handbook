---
title: Ghi chú
source: content/A1-linear-algebra/07-determinants/notes.md
source_hash: "a4df91f2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Định thức ra đời trước ma trận hơn 150 năm. Chúng xuất phát từ việc giải các hệ phương trình, từ lâu trước khi có ai viết các hệ số thành một bảng. Ở Nhật Bản, Seki Takakazu mô tả các định thức cấp nhỏ vào năm 1683, như một công cụ để khử ẩn khỏi các hệ phương trình đa thức [@oconnor1996]. Ở châu Âu, năm 1693 Gottfried Leibniz viết thư cho Guillaume de l'Hôpital về ba phương trình tuyến tính hai ẩn. Ông đánh số các hệ số bằng hai chỉ số, như ta làm ngày nay, và đưa ra điều kiện để hệ có nghiệm, đó là một định thức $3 \times 3$ bằng 0. Bức thư chỉ được công bố vào thế kỷ mười chín, nên vào thời đó nó không có ảnh hưởng gì.

Gabriel Cramer công bố quy tắc của mình năm 1750, trong một cuốn sách về đường cong đại số, để tìm đường cong có bậc cho trước đi qua các điểm cho trước. Ông mô tả các số hạng của tử số và mẫu số cùng dấu của chúng bằng cách đếm nghịch thế, chính là @def:permutation-sign. Alexandre-Théophile Vandermonde là người đầu tiên nghiên cứu định thức như những hàm số tự thân, trong một bài báo năm 1771. Pierre-Simon Laplace đưa ra khai triển theo định thức con năm 1772, ở dạng tổng quát hơn @prop:cofactor-expansion. Năm 1773, Joseph-Louis Lagrange tính thể tích tứ diện bằng định thức $3 \times 3$, mối liên hệ đầu tiên giữa định thức và thể tích.

Carl Friedrich Gauss dùng từ “định thức” năm 1801 cho một số quyết định các tính chất của một dạng toàn phương; nói chung đó không phải là định thức theo nghĩa của ta. Augustin-Louis Cauchy cho từ này ý nghĩa hiện nay vào năm 1812. Trong cùng bản báo cáo đó, ông viết các phần tử thành một bảng vuông với hai chỉ số, nghiên cứu dấu của hoán vị, và chứng minh quy tắc tích @thm:det-product. Jacques Binet cũng tìm ra quy tắc tích vào cùng thời điểm. Carl Gustav Jacobi viết về định thức của các hàm số năm 1841, những định thức dùng để đổi biến trong tích phân. Cũng trong năm đó, Arthur Cayley đặt định thức giữa hai gạch đứng, chính là cách viết với hai gạch đứng của chương này. Charles Dodgson, nổi tiếng hơn với tên tác giả Lewis Carroll, công bố phương pháp cô đặc của mình năm 1867 [@dodgson1867], phương pháp của @exr:dodgson-condensation.

Thế kỷ mười chín đã viết hàng nghìn bài báo về các định thức đặc biệt. Thomas Muir tập hợp chúng trong một bộ lịch sử bốn tập, từ thuở ban đầu đến năm 1900 [@muir1906]. Sang thế kỷ hai mươi, trật tự của môn học đảo ngược. Ma trận và ánh xạ tuyến tính đến trước, và định thức trở thành một tính chất của ma trận vuông, con số của @thm:det-unique.

## Đi tiếp từ đây

@thm:change-of-basis chỉ ra rằng các ma trận $A$ và $S^{-1}AS$ mô tả cùng một ánh xạ tuyến tính trong hai cơ sở. Theo quy tắc tích, chúng có cùng định thức, nên một ánh xạ tuyến tính từ một không gian vào chính nó có một định thức không phụ thuộc vào cơ sở. Chương 8 tìm các số $\lambda$ làm cho $A - \lambda I$ suy biến. Theo @thm:det-invertible, đó là các nghiệm của $\det(A - \lambda I)$, một đa thức bậc $n$ theo $\lambda$, và @eq:det-formula là cách để thấy đó là một đa thức. Chương 11 đo một hình bình hành trong $\mathbb{R}^3$, hay một hình hộp $k$ chiều bất kỳ trong $\mathbb{R}^n$, bằng $\sqrt{\det(A^{\mathsf T}A)}$, như @pit:volume-not-dimension đã nói.

Trong giải tích nhiều biến, phép đổi biến trong tích phân hai lớp hay ba lớp nhân thêm giá trị tuyệt đối của một định thức, định thức Jacobi của phép đổi biến. Lý do là @thm:det-volume áp dụng cho xấp xỉ tuyến tính tốt nhất của phép đổi biến trên mỗi ô nhỏ. Trong tính toán số, định thức hiếm khi là công cụ thích hợp. Một ma trận có định thức nhỏ có thể ở xa các ma trận suy biến, và Chương 13 thay vào đó đo khoảng cách tới các ma trận suy biến bằng số điều kiện. Trong tổ hợp, định thức đếm các họ đường đi không gặp nhau, như trong @exr:lindstrom-gessel-viennot, và đếm các cây khung của đồ thị.

## Sách khác

[@axler2024, Chapter 9] định nghĩa định thức của một toán tử bằng các dạng đa tuyến tính thay phiên, giống như @thm:det-unique làm với các hàng, và chứng minh quy tắc tích từ định nghĩa đó; hãy đọc sau Chương 6 của tập này. [@strang2023, Chapter 5] bắt đầu từ cùng ba quy tắc và đưa ra nhiều ví dụ về công thức phần bù đại số, về quy tắc Cramer và về thể tích. [@hoffmankunze1971, Chapter 5] trình bày định thức trên một vành giao hoán, với định lý duy nhất và công thức hoán vị được chứng minh đầy đủ chi tiết. [@higham2002, Chapter 1] so sánh quy tắc Cramer với phép khử khi máy tính làm tròn.
