---
title: Ghi chú
source: content/F4-formal-mathematics/01-lean-and-the-editor/notes.md
source_hash: "ab1c8924"
translator: agent
reviewed_by: ""
---

## Lịch sử

Chương trình đầu tiên được xây dựng để kiểm tra toán học từng dòng một là Automath. N. G. de Bruijn khởi đầu nó ở Eindhoven năm 1967, và bản mô tả đầu tiên in ra là từ năm 1970 [@debruijn1970]. Người dùng của nó viết định nghĩa, phát biểu và chứng minh trong một ngôn ngữ hình thức, và một chương trình kiểm tra từng dòng theo các quy tắc của ngôn ngữ đó. Văn bản lớn nhất thời đầu là luận án của L. S. van Benthem Jutting, hoàn thành năm 1977 [@vanbenthemjutting1977]. Luận án đưa toàn bộ cuốn *Grundlagen der Analysis* của Landau, phép xây dựng các hệ thống số từ số tự nhiên đến số phức, vào Automath, và máy tính đã kiểm tra nó. Chương 2 quay lại các ý tưởng của Automath, những ý tưởng vẫn sống tiếp trong Lean.

Leonardo de Moura khởi đầu Lean năm 2013 tại Microsoft Research. Lean 4, một phiên bản mới trong đó phần lớn Lean được viết bằng chính Lean, được mô tả năm 2021 [@demoura2021]. Mathlib bắt đầu năm 2017 như thư viện của Lean 3, được viết bởi một cộng đồng các nhà toán học và nhà khoa học máy tính [@mathlib2020]. Việc chuyển nó sang Lean 4 được tuyên bố hoàn tất ngày 16 tháng 7 năm 2023. Từ đó Mathlib lớn lên mỗi tuần, và phiên bản của nó được đặt theo tên phiên bản Lean mà nó cần, như trong @sec:ide-project.

Các thói quen của @sec:ide-help, kênh trò chuyện, ví dụ tối thiểu chạy được và tài liệu miễn phí, đến từ cộng đồng quanh Mathlib [@leancommunity2026].

## Đi tiếp từ đây

Chương 2 mở chiếc hộp mà chương này đã dùng như một công cụ. Nó nói một hạng thức và một kiểu là gì, vì sao `2 + 2 = 4` có kiểu `Prop`, và vì sao một chứng minh là một hạng thức. Chương 3 nói một tactic xây dựng gì, và nhân kiểm tra của Lean kiểm tra gì khi nó chấp nhận một chứng minh; ở đó bạn gặp lại `propext` và các tiên đề khác của `#print axioms`. Chương 6 biến sự trợ giúp của @sec:ide-help thành một phương pháp để tìm bất kỳ bổ đề nào của Mathlib. Chương 11 cho thấy một dự án Lake lớn, thư viện Lean của bộ sách này, và cách các phiên bản của nó được giữ đồng bộ với các cuốn sách. Ngoài cuốn sách này, F7 Lý thuyết kiểu đưa ra các quy tắc mà Lean kiểm tra.

## Sách khác

*Theorem Proving in Lean 4* [@avigad2024tpil] là hướng dẫn chuẩn về ngôn ngữ, và là sách đi kèm với Chương 2 đến 4 của cuốn sách này. *Mathematics in Lean* [@avigad2020mil] dạy chứng minh với Mathlib, từ bất đẳng thức đến tô pô, kèm một dự án bài tập. Cả hai đều miễn phí, và cả hai đều bắt đầu bằng phần cài đặt của chương này. Trang web của cộng đồng [@leancommunity2026] liệt kê thêm các khóa học, và tài liệu tham khảo ngôn ngữ ở `lean-lang.org` mô tả đầy đủ ngôn ngữ. Cuốn *The Mechanics of Proof* của Heather Macbeth [@macbeth2023] là một khóa học đầu tiên về chứng minh trong Lean, ở trình độ của F1. Natural Number Game [@buzzard2023] chạy trong trình duyệt web và không cần cài đặt; đó là một nơi tốt để luyện đọc khung infoview. Với phiên bản Mathlib mà bạn dùng, tài liệu [@mathlib2026] là nguồn tham khảo cho các tên và phát biểu.
