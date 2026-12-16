---
title: Tóm tắt
source: content/F4-formal-mathematics/10-large-projects/summary.md
source_hash: "f9544f48"
translator: agent
reviewed_by: ""
---

- Các chứng minh hình thức lớn bắt đầu với Automath và cuốn *Grundlagen* của Landau (1977). Sau đó là định lý bốn màu (2005) và định lý cấp lẻ (2012) trong Coq, và giả thuyết Kepler trong HOL Light và Isabelle (2014). Chúng dạy rằng một chứng minh lớn cần một thư viện lớn, nhiều người và một kế hoạch.
- Một bản thiết kế (@def:blue-blueprint) cắt một chứng minh thành các nút có nhãn, tên Lean và các nút mà mỗi nút dùng. Đồ thị phụ thuộc của nó (@def:blue-dependency-graph) không được có chu trình, và một thứ tự tô pô liệt kê mỗi nút sau các nút mà nó dùng.
- Một nút ở trạng thái đã chứng minh, đã phát biểu, sẵn sàng hoặc chờ. Trong một đồ thị hữu hạn không có chu trình, các nút sẵn sàng không bao giờ dùng nhau, và có một nút sẵn sàng khi vẫn còn việc (@prop:blue-ready-nodes). Vậy một bản thiết kế hợp lệ không bao giờ bị kẹt.
- Công cụ `leanblueprint` dựng bản thiết kế từ LaTeX với `\lean`, `\leanok` và `\uses`. Nó gọi một chứng minh là sẵn sàng khi các nút mà chứng minh dùng đã được phát biểu, vì Lean có thể dùng một bổ đề mà chứng minh của nó là `sorry`.
- Việc lập kế hoạch của @alg:blue-frontier giao cho mỗi người làm một nút sẵn sàng mỗi ngày, chuỗi dài nhất trước. Không kế hoạch nào nhanh hơn đường đi dài nhất hoặc $\lceil n/k \rceil$ ngày.
- Liquid Tensor Experiment (2020 tới 2022) kiểm tra một định lý mới của Scholze và cho thấy giá trị của các phát biểu hình thức như những ranh giới trừu tượng. Dự án PFR (2023) kiểm tra một chứng minh mới trong ba tuần, với hơn 20 người. Dự án FLT (từ 2024) quy Định lý lớn Fermat về các kết quả của những năm 1980 và đưa lý thuyết số hiện đại vào Mathlib.
- Để tham gia một dự án: đọc bản thiết kế, nhận một nút sẵn sàng, chứng minh nó trên một nhánh, kiểm tra nó bằng `lake build` và `#print axioms`, và đưa một pull request nhỏ qua vòng duyệt.
