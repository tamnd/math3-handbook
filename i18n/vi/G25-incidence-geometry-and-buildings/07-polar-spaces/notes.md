---
title: "Ghi chú"
source: content/G25-incidence-geometry-and-buildings/07-polar-spaces/notes.md
source_hash: "dc115b8e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cameron tóm tắt lịch sử của các tiên đề trong một câu. "Việc tiên đề hóa các không gian cực do Veldkamp bắt đầu, do Tits hoàn thành, và được Buekenhout, Shult, Hanssens và những người khác đơn giản hóa" [@cameronpps, Chapter 7]. Các tiên đề của Tits nói về các không gian con có mọi số chiều. Các tiên đề của Buekenhout và Shult chỉ nói về các điểm và các đường thẳng, và đó là các tiên đề của chương này, với thay đổi nhỏ được giải thích ở cuối @sec:shlt-axioms. Cameron gọi sự phân loại là "một kết quả lớn của Tits (dựa trên công trình trước đó của Veldkamp)" [@cameronpps, Section 7.3]. Ta không mở các bài báo của Veldkamp, của Tits và của Buekenhout và Shult, nên ta chỉ thuật lại các bài báo đó qua các bài giảng của Cameron.

Tên của tương ứng Klein nói đến Felix Klein, và các tọa độ $x_{ij}$ mang tên Plücker. Moorhouse dùng cả hai tên [@moorhouse2007, Section 25]. Ta không mở nguồn nào về lịch sử ban đầu của hình học đường thẳng, nên ta không nêu năm tháng nào cho lịch sử đó.

Cameron viết các số của @thm:shlt-counts với một tham số $\varepsilon$ trong Bảng 6.1 của ông [@cameronpps, Section 6.5]. Với hạng $2$, ông đưa ra các cấp $s = q$ và $t = q^{1 + \varepsilon}$, nên một đường thẳng có $q + 1$ điểm và một điểm nằm trên $q^{1 + \varepsilon} + 1$ đường thẳng [@cameronpps, Section 7.1]. Tham số $\varepsilon$ của ông và số $e$ của ta thỏa $e = 1 + \varepsilon$. Vậy các giá trị $\varepsilon = -1, 0, 1, -\frac{1}{2}, \frac{1}{2}$ của ông là các giá trị $e = 0, 1, 2, \frac{1}{2}, \frac{3}{2}$ của ta. Moorhouse viết hệ thức Plücker dưới dạng công thức (25.1) của ông [@moorhouse2007, Section 25]. Trong bản mà ta đã mở, tích cuối cùng ở đó được in là $\ell_{03} \ell_{02}$, và theo các tọa độ của ông, tích đó phải là $\ell_{03} \ell_{12}$. Điều này phù hợp với @eq:shlt-klein sau khi đổi tên các chỉ số.

## Đi tiếp từ đây

Chương 8 nghiên cứu các không gian cực có hạng $2$, tức các tứ giác suy rộng, và các đa giác suy rộng khác. @exr:shlt-three-points cho một kết quả đầu tiên thuộc loại đó. Trong Chương 11, các cờ tối đại gồm các không gian con kỳ dị của một không gian cực có hạng $n \ge 2$ tạo thành một building kiểu $C_n$. Một khung trải của $\mathbf{P}^3(\mathbb{F}_q)$ là một tập gồm $q^2 + 1$ đường thẳng phủ mỗi điểm đúng một lần. Moorhouse dùng tương ứng Klein để biến khung trải đó thành một tập gồm $q^2 + 1$ điểm của mặt bậc hai Klein, trong đó không có hai điểm nào nằm trên một đường thẳng của mặt bậc hai [@moorhouse2007, Section 25]. Một tập như vậy được gọi là một ovoid, và ovoid nối chương này với các khung trải của Chương 6.

Mathlib có các ánh xạ nửa song tuyến phản xạ và thay phiên (`LinearMap.IsRefl`, `LinearMap.IsAlt`), các ánh xạ toàn phương (`QuadraticMap`) và các ánh xạ toàn phương không đẳng hướng (`QuadraticMap.Anisotropic`), các dạng song tuyến tính không suy biến (`LinearMap.BilinForm.Nondegenerate`), và các điểm của $\mathbf{P}(V)$ (`Projectivization`) [@mathlib2026]. Tính đến ngày 2027-01-01, ta không tìm thấy định nghĩa nào của một không gian cực theo tiên đề trong phiên bản Mathlib mà các bài tập Lean của sách này dùng.

## Các sách khác

Các bài giảng của Cameron [@cameronpps] có một chương về các không gian cực của các dạng, một chương về các tiên đề, với một số chứng minh và nhiều khẳng định, và một chương về mặt bậc hai Klein và tính tam đối ngẫu. Các bài giảng này đọc được miễn phí. Các bài giảng của Moorhouse [@moorhouse2007] trình bày các không gian cực của các dạng trên các trường hữu hạn với nhiều ví dụ và phép đếm, và trình bày tương ứng Klein bằng đại số ngoài.
