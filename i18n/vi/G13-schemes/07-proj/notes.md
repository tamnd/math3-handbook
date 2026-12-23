---
title: "Ghi chú"
source: content/G13-schemes/07-proj/notes.md
source_hash: "2e0bcf6c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1955, Serre làm việc với các bó trên không gian xạ ảnh trên một trường đóng đại số. Trong bài báo của ông, một hàm trên $\mathbb{P}^r$, về mặt địa phương, là một phân thức $P/Q$ của hai đa thức thuần nhất cùng bậc. Các môđun phân bậc trên vành đa thức cho các bó trên $\mathbb{P}^r$ [@serre1955]. Grothendieck định nghĩa phổ của các iđêan nguyên tố thuần nhất cho mọi vành có phân bậc, trong Mục 2 của phần thứ hai của bộ *Éléments* [@grothendieck1961a]. Cũng trong phần ấy có các cấu xạ xạ ảnh (Định nghĩa 5.5.2) và định lý nói rằng chúng là riêng (Định lý 5.5.3). Phần này định nghĩa phép nổ một lược đồ con đóng là Proj của một đại số Rees (Định nghĩa 8.1.3).

Bộ *Éléments* đặt tên “bổ đề Chow” cho Định lý 5.6.1. Bài báo của chính Chow năm 1957 bàn về phép nhúng xạ ảnh của các đa tạp thuần nhất [@chow1957]. Các đa tạp riêng mà không xạ ảnh được Nagata tìm ra đầu tiên: bộ *Éléments* trích dẫn các ví dụ của ông trong Nhận xét 5.5.4. Đa tạp ba chiều trơn của @ex:prj-hironaka đến từ một bài báo của Hironaka về các biến dạng của các đa tạp phức [@hironaka1962].

## Đi tiếp từ đây

Chương 8 gắn một bó với mỗi môđun phân bậc, và các lược đồ con đóng trở thành các bó iđêan. Chương 9 mô tả các cấu xạ đến $\mathbb{P}^n$ bằng các phân thớ đường và chứng minh tính chất phổ dụng của phép nổ. Chương 12 mô tả các cấu xạ từ mọi lược đồ đến $\mathbb{P}^n$ như một hàm tử. Đại số Rees nằm trong Chương 8 của A7. Vành phân bậc $\bigoplus_n I^n/I^{n + 1}$ được định nghĩa ở đó và được nghiên cứu trong Chương 9, và đa thức Hilbert cũng nằm trong Chương 9. Phép khử nằm trong Chương 13 của cuốn ấy. Các đa tạp xạ ảnh, phép nhúng Segre và các phép nổ tại điểm nằm trong các Chương 2, 3 và 9 của G7.

Trong Mathlib [@mathlib2026], lược đồ này là `AlgebraicGeometry.Proj`. Đẳng cấu của @thm:prj-proj là `Proj.basicOpenIsoSpec`, và cấu xạ đến $\operatorname{Spec} S_0$ là `Proj.toSpecZero`. Thư viện chứng tỏ rằng cấu xạ này là tách, và nó là riêng nếu $S_\bullet$ là một đại số hữu hạn sinh trên $S_0$. Ta không tìm thấy phép nổ một lược đồ con đóng trong thư viện này.

## Sách khác

Hartshorne dựng Proj trong Chương II, Mục 2, và chứng tỏ trong Mục 4 rằng các cấu xạ xạ ảnh là riêng [@hartshorne1977]. Các phép nổ của ông trong Mục 7 dùng các bó iđêan mạch lạc trên các lược đồ Noether. Vakil trình bày Proj trong Chương 4 và các phép nổ trong Chương 22, và ông thường so sánh các định nghĩa khác nhau của từ “xạ ảnh” [@vakil2025]. Görtz và Wedhorn trình bày các cấu xạ xạ ảnh trong Chương 13 cho các đại số phân bậc tựa mạch lạc trên một cơ sở bất kỳ [@gortzwedhorn2010]. Eisenbud và Harris vẽ nhiều hình của các lược đồ xạ ảnh và của các phép nổ trên $\mathbb{Z}$ [@eisenbudharris2000]. Stacks Project phân biệt hai tên “projective” và “H-projective”: tên thứ hai là @def:prj-projective [@stacksproject2026].
