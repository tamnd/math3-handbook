---
title: "Ghi chú và lịch sử"
source: content/N16-ergodic-theory/06-continued-fraction-digits/notes.md
source_hash: "74af3799"
translator: agent
reviewed_by: ""
---

## Lịch sử

Gauss tìm ra luật giới hạn và nêu nó trong bức thư năm 1812 gửi Laplace [@knuth1997; @shallit1992]. Kuzmin đưa ra chứng minh đầu tiên năm 1928 [@kuzmin1932], và Lévy đưa ra một chứng minh khác năm 1929 [@levy1929]. Năm 1974, Wirsing tìm ra tốc độ chính xác [@wirsing1974].

Borel xét độ lớn của các chữ số năm 1909 và một lần nữa năm 1912 [@borel1909; @borel1912]. Giữa hai bài báo ấy, Bernstein đến với câu hỏi này từ các quỹ đạo của các hành tinh [@bernstein1911]. Định lý Khinchin về xấp xỉ có từ một bài báo năm 1924 [@khinchin1924b]. Năm 1926, ông xét nhiều số cùng một lúc [@khinchin1926]. Năm 1935, ông nghiên cứu các trung bình của các chữ số [@khinchin1935], và Lévy nghiên cứu các mẫu số năm 1936 [@levy1936]. Ryll-Nardzewski suy ra các kết quả như vậy từ định lý ergodic năm 1951 [@ryllnardzewski1951]. Lochs so sánh các chữ số thập phân với liên phân số năm 1964 [@lochs1964].

Năm 1924, Artin dùng liên phân số để tìm một hệ cơ học có các quỹ đạo trù mật, trên mặt môđula [@artin1924b]. Series mô tả mối liên hệ giữa mặt này và liên phân số [@series1985]. Nakada đưa ra các mật độ bất biến của cả một họ ánh xạ, trong đó có ánh xạ của @exr:gkm-nearest [@nakada1981].

## Đi tiếp đến đâu

Chương 8 tính entropy của $G$, và nó bằng $\frac{\pi^2}{6 \log 2}$. Chương đó dùng @lem:gkm-distortion và giải thích con số của Lochs như một thương của hai entropy.

## Sách khác

Cuốn sách nhỏ của Khinchin trình bày cả phần số học và phần lý thuyết độ đo [@khinchin1964]. Iosifescu và Kraaikamp trình bày bài toán Gauss trong Chương 2 và lý thuyết ergodic trong Chương 4 [@iosifescukraaikamp2002]. Einsiedler và Ward trình bày liên phân số trong Chương 3 [@einsiedler2011].

Mathlib có liên phân số của một số thực dưới tên `GenContFract.of`. Nó có công thức định thức của @prop:gkm-convergents và sự hội tụ của các phân số hội tụ, nhưng ta không tìm thấy độ đo Gauss ở đó [@mathlib2026].
