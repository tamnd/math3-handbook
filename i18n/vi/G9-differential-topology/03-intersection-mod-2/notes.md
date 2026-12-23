---
title: "Ghi chú"
source: content/G9-differential-topology/03-intersection-mod-2/notes.md
source_hash: "664e604c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Brouwer định nghĩa bậc của một ánh xạ liên tục giữa các đa tạp [@brouwer1911] và dùng nó cho định lý điểm bất động của ông. Ông cũng dùng nó cho việc một mặt cầu chia cắt $\mathbb{R}^n$ [@brouwer1911c] và cho tính bất biến của các tập mở [@brouwer1912]. Lefschetz định nghĩa giao của các chu trình trên một đa tạp vào năm 1926 [@lefschetz1926]. Borsuk chứng minh @cor:mint-common-zero vào năm 1933 [@borsuk1933] và viết rằng Ulam đã nêu nó thành giả thuyết. Cũng bài báo đó chứa định lý về các tập đóng trong @exr:mint-lusternik, định lý này thường mang tên Lusternik và Schnirelmann. Bài báo ngắn của Samelson [@samelson1969] chứng minh trong hai trang rằng một siêu mặt của $\mathbb{R}^n$ là tập con đóng thì định hướng được, một trường hợp của @thm:mint-separation.

## Đi tiếp từ đây

Chương 4 gán cho mỗi giao điểm một dấu nếu các đa tạp có định hướng. Khi đó số giao là một số nguyên, và với đường chéo, nó là đặc trưng Euler, chứ không chỉ là tính chẵn lẻ của đặc trưng Euler. Chương 9 xét khi nào có thể loại bỏ hai giao điểm trái dấu bằng cách di chuyển chính đa tạp con.

G5 chứng minh định lý Borsuk-Ulam từ tích cup trong @sec:cup-borsuk-ulam. Tích cup cũng là dạng đại số của @def:mint-intersection-number: với các đa tạp con đóng, số giao là một tích của các lớp đối ngẫu Poincaré modulo $2$. Trên $\mathbb{C}$, định lý Bézout cho số điểm chính xác, tính cả bội. G7 chứng minh nó cho các đường cong phẳng (@thm:bzt-bezout).

Mathlib [@mathlib2026] có bổ đề về các đỉnh bậc lẻ trong một đồ thị ở @exr:mint-lean-parity, nhưng không có tính hoành, không có bậc của ánh xạ trơn và không có định lý Borsuk-Ulam.

## Sách khác

Guillemin và Pollack [@guillemin1974, Chương 2] trình bày cùng chủ đề này cho các đa tạp con của $\mathbb{R}^K$, với nhiều bài tập. Milnor [@milnor1965, Mục 4] trình bày bậc modulo $2$ trong vài trang. Bredon [@bredon1993, Chương II] trình bày các đa tạp trơn trước đồng điều và kết hợp hai chủ đề về sau. Matoušek [@matousek2003] cho thấy định lý Borsuk-Ulam làm được gì trong tổ hợp và hình học.
