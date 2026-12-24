---
title: "Ghi chú"
source: content/N20-geometric-measure-theory/04-rectifiable-sets/notes.md
source_hash: "5946942d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Besicovitch nghiên cứu các tập phẳng có độ dài hữu hạn trong ba bài báo năm 1928, 1938 và 1939 [@besicovitch1928a; @besicovitch1938; @besicovitch1939]. Trong đó có việc tách thành hai phần có tính chất khác nhau, cùng với các tiếp tuyến và các hình chiếu. Federer đưa lý thuyết này sang mọi số chiều vào năm 1947 [@federer1947], và định lý phép chiếu mang tên cả hai ông.

Gołąb công bố định lý của mình về độ dài của các giới hạn vào năm 1929 [@golab1929]. Eilenberg và Harrold nghiên cứu các continuum có độ dài hữu hạn vào năm 1943 [@eilenbergharrold1943]. Chứng minh trong @sec:rcfb-continua dùng các đường thẳng tiếp xúc và các mật độ của chương này.

Peter Jones liên hệ độ phẳng ở mọi tỉ lệ với độ dài của một đường cong ngắn nhất vào năm 1990 [@jones1990], và Okikiolu xét $\mathbb{R}^n$ vào năm 1992 [@okikiolu1992]. David và Semmes xây dựng lý thuyết định lượng [@davidsemmes1993]. Tiêu chuẩn của @thm:rcfb-azzam-tolsa xuất hiện vào năm 2015 [@tolsa2015; @azzamtolsa2015].

Chứng minh ngắn rằng hầu hết mọi hình chiếu của một tập bốn góc là các tập có độ đo không theo tinh thần của Peres, Simon và Solomyak [@peressimonsolomyak2003]. Trung bình của $|p_\theta(F_k)|$ tiến tới $0$ nhanh đến đâu là một câu hỏi khó hơn câu hỏi mà ta đã trả lời.

## Đi tiếp từ đây

Chương 5 hỏi mật độ nói gì về một tập. Các chương sau dùng các tập khả trường làm nơi mang các dòng, các varifold và biên của các tập có chu vi hữu hạn. Ở đó, công thức đối diện tích của @sec:rcfb-area cho các lát cắt.

## Sách khác

[@mattila1995, Chapters 15 to 18] trình bày các tập khả trường, các mặt phẳng tiếp xúc xấp xỉ, các mật độ và các phép chiếu. Tập bài giảng [@simon1983a] dùng các mặt phẳng tiếp xúc xấp xỉ cho các varifold. [@delellis2008] là một giáo trình về mật độ và các độ đo khả trường. [@ambrosiofuscopallara2000] dùng các tập khả trường cho các hàm có biến phân bị chặn. [@federer1969] là tài liệu tham khảo đầy đủ nhất.

Thư viện Mathlib [@mathlib2026] có độ đo Hausdorff, và có kết quả về số chiều của một ảnh Lipschitz dưới tên `LipschitzWith.dimH_image_le`. Ta không tìm thấy các tập khả trường hay các mặt phẳng tiếp xúc xấp xỉ ở đó.
