---
title: Ghi chú
source: content/S12-geometry-and-transformations/09-pythagoras/notes.md
source_hash: "63d2e6a3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Định lý này cổ hơn Pythagore rất nhiều. Các nhà chép sổ ở Babylon đã dùng nó trong khoảng từ năm 1900 đến năm 1600 trước Công nguyên. Tấm đất sét YBC 7289 vẽ một hình vuông với đường chéo của nó và một giá trị của $\sqrt{2}$. Tấm đất sét Plimpton 322 có một bảng các số đến từ các bộ ba Pythagore, như 119, 120 và 169 [@oconnor2000py]. Các nhà chép sổ không đưa ra chứng minh.

Ở Trung Hoa, cuốn *Cửu chương toán thuật* (Chín chương về nghệ thuật toán học) có cả một chương về tam giác vuông. Tên tiếng Trung của định lý là *câu cổ*, từ tên của cạnh góc vuông ngắn (*câu*) và cạnh góc vuông dài (*cổ*). Chương này có các bài toán như cây tre gãy của @exr:pyth-bamboo. Vào năm 263, Lưu Huy giải thích quy tắc bằng cách cắt các hình vuông và di chuyển các mảnh [@shen1999].

Pythagore sống trên đảo Samos của Hy Lạp và ở miền nam nước Ý vào thế kỷ 6 trước Công nguyên. Không có bài viết nào của ông còn lại, và các tác giả về sau nói rằng ông đã chứng minh định lý. Họ cũng gán cho ông quy tắc cho các số lẻ của @prop:pyth-odd, và gán cho Platon một quy tắc cho các số chẵn giống như quy tắc trong @exr:pyth-even-rule [@heath1921v1]. Chứng minh cổ nhất mà ta còn giữ được nằm trong bộ *Cơ sở* của Euclid, vào khoảng năm 300 trước Công nguyên. Mệnh đề 47 của Quyển I là định lý, và Mệnh đề 48 là định lý đảo [@joyce1996c; @heath1908]. Chứng minh của Euclid cũng dùng các hình vuông trên ba cạnh, nhưng nó cắt hình vuông trên cạnh huyền thành hai hình chữ nhật.

::: note {for=history}
Bạn có biết? Có hàng trăm chứng minh khác nhau của định lý này. Chứng minh với hình thang trong @exr:pyth-trapezoid là một nửa của hình vẽ trong @fig:pyth-proof.
:::

## Đi tiếp đến đâu

Chương 10 dùng định lý để tìm khoảng cách giữa hai điểm trong mặt phẳng tọa độ, và đường chéo của một cái hộp. Chương 12 dùng nó để tìm đường sinh của một hình nón và thể tích của một hình cầu. Ở S14, khoảng cách từ một điểm đến một đường thẳng là độ dài của đường vuông góc, vì đường vuông góc là đường ngắn nhất (@prop:pyth-shortest). Ở S15, đường xoắn ốc của @fig:pyth-spiral vẽ mỗi căn $\sqrt{n}$ thành một độ dài, và các quy tắc về căn thức làm cho các đáp số của chương này gọn hơn. Một cuốn sách về lượng giác sau này viết định lý thành $\sin^2 x + \cos^2 x = 1$, và một cuốn sách về vectơ viết nó bằng tích vô hướng. Câu hỏi về các số tự nhiên thỏa mãn $a^n + b^n = c^n$ với $n \ge 3$ là định lý lớn Fermat, chỉ được chứng minh vào năm 1995.

Trong thư viện Lean Mathlib, định lý `EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two` nói về một tam giác với hai cạnh tại một đỉnh. Nó nói rằng bình phương của cạnh thứ ba bằng tổng bình phương của hai cạnh đó khi và chỉ khi góc tại đỉnh là một góc vuông. Đó là @thm:pyth-theorem và @thm:pyth-converse gộp lại. Vị từ `PythagoreanTriple` mô tả các bộ ba của @def:pyth-triple, và Mathlib chứng minh một công thức cho tất cả các bộ ba đó [@mathlib2026].

## Các sách khác

Kodaira [@kodaira1992b] chứng minh định lý ở lớp 9 của Nhật Bản bằng các hình vuông và diện tích, rồi dùng nó cho các hình phẳng và các hình khối. Kiselev [@kiselev2006] chứng minh nó bằng tam giác đồng dạng, một phương pháp của một chương sau. Jacobs [@jacobs2003] có một chương về định lý với nhiều bài toán.
