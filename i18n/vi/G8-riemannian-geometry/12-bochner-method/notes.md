---
title: "Ghi chú"
source: content/G8-riemannian-geometry/12-bochner-method/notes.md
source_hash: "1a6a3735"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hodge phát triển lý thuyết các dạng điều hòa trong cuốn sách của ông [@hodge1941]. Công thức của Mục 12.3 mang tên Weitzenböck. Bochner dùng công thức cho $\frac12\Delta|X|^2$, với các trường điều hòa và với các trường Killing, để rút ra các kết luận từ dấu của độ cong Ricci [@bochner1946]. Một bài báo thứ hai bàn về độ cong và các số Betti [@bochner1948]. Cuốn sách [@yanobochner1953] cũng viết về chủ đề này. Obata chứng minh @thm:boch-obata cho các đa tạp đầy đủ, và chứng minh ước lượng cho các đa tạp Einstein compact [@obata1962]. Ước lượng này mang tên Lichnerowicz, tác giả của cuốn sách [@lichnerowicz1958]. Với toán tử độ cong dương, @thm:boch-meyer là của D. Meyer [@meyer1971]. Trường hợp toán tử không âm là của Gallot và Meyer [@gallotmeyer1975]. Phần lịch sử này dựa theo [@petersenwink2021], trong đó giả thiết về toán tử được làm yếu đi.

## Đi tiếp từ đây

Đây là chương cuối cùng. Giờ bạn có thể tính độ cong của một mêtric. Bạn cũng có ba cách để rút ra một kết luận về toàn bộ đa tạp: các trường Jacobi, biến phân bậc hai và công thức Bochner. Chương *Đi tiếp từ đây* ở cuối sách liệt kê các cuốn sách tiếp nối từ đây.

Cuốn G15, đang được lên kế hoạch, sẽ chứng minh phần chỉ được phát biểu của định lý Hodge bằng các ước lượng elliptic của N11. Sau đó, nó sẽ dùng phương pháp Bochner trên các đa tạp phức. Cuốn N19, đang được lên kế hoạch, sẽ nghiên cứu danh sách vô hạn các trị riêng của $\Delta$ và những điều mà danh sách này nói về $M$. Với toán tử độ cong dương, @thm:boch-meyer cho thấy $b_k = 0$ với $0 < k < n$, giống như với một mặt cầu. Cuốn G20, đang được lên kế hoạch, sẽ nghiên cứu dòng của các mêtric theo $\operatorname{Ric}$, và dòng này cho các kết quả mạnh hơn từ độ cong dương.

Tôpô của các dạng nằm trong Chương 10 của G4. Các mặt của @ex:boch-list nằm trong Chương 5 của G5.

## Sách khác

[@petersen2016] trình bày các trường Killing trong Chương 8 và kỹ thuật Bochner trong Chương 9. Chương 4 của [@gallot2004] bàn về giải tích và độ cong Ricci. [@demailly2012, Chapter VI] chứng minh định lý Hodge.

Mathlib chưa có toán tử Laplace-Hodge của một đa tạp Riemann và các định lý của chương này [@mathlib2026].
