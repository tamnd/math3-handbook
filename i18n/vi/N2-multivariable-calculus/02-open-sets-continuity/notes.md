---
title: Ghi chú
source: content/N2-multivariable-calculus/02-open-sets-continuity/notes.md
source_hash: "c7fad418"
translator: agent
reviewed_by: ""
---

## Lịch sử

Georg Cantor đưa ra các điểm giới hạn của một tập số năm 1872, trong một bài báo về chuỗi lượng giác, và trong những năm sau đó ông nghiên cứu các tập đóng và cấu trúc của chúng. Eduard Heine chứng minh năm 1872 rằng một hàm liên tục trên một khoảng đóng bị chặn là liên tục đều, định lý của @thm:uniform-continuity-rn với một biến.

Dạng của tính compact theo phủ ra đời từ cùng một vòng ý tưởng. Năm 1895 Émile Borel chứng minh rằng mỗi phủ của một khoảng đóng bị chặn bởi một dãy các khoảng mở có một phủ con hữu hạn, như một bước trong công trình của ông về chuỗi hàm [@borel1895]. Henri Lebesgue chứng minh điều này cho mỗi họ các khoảng mở trong các bài giảng của ông về tích phân [@lebesgue1904], với lập luận của @exr:top-lebesgue-number. Maurice Fréchet dùng từ compact trong luận án năm 1906 của ông cho các tập trong đó mỗi dãy có một dãy con hội tụ, định nghĩa của @def:compact-rn [@frechet1906].

Felix Hausdorff lấy các tập mở làm điểm xuất phát năm 1914 [@hausdorff1914]. Ông định nghĩa một không gian bằng các lân cận của nó và các tiên đề chúng thỏa mãn, và như vậy khởi đầu tô pô đại cương. Các tập liên thông đường ra đời từ việc nghiên cứu các đường cong, và khái niệm tập liên thông theo nghĩa của @rem:top-connected bắt nguồn từ Nels Lennes năm 1911 và từ Hausdorff.

## Đi tiếp từ đây

Chương 3 nghiên cứu các đường đi có vận tốc, các đường cong của $\mathbb{R}^n$. Chương 4 định nghĩa đạo hàm tại các điểm của một tập mở, vì cần một hình cầu quanh điểm để so sánh $\mathbf{f}(\mathbf{a} + \mathbf{h})$ với $\mathbf{f}(\mathbf{a})$ theo mỗi hướng. Việc tìm cực đại và cực tiểu trong Chương 7 và 9 bắt đầu từ @thm:extreme-value-rn. Một hàm liên tục trên một tập compact có một giá trị lớn nhất, và giá trị lớn nhất này đạt tại một điểm tới hạn ở phần trong hoặc trên biên. Chương 10 dùng @thm:uniform-continuity-rn để tích phân các hàm liên tục trên các hình hộp. Các tập sau về giải tích và tô pô định nghĩa tập mở trong không gian mêtric và trong không gian tô pô, nơi tính compact theo phủ và theo dãy nói chung không còn trùng nhau.

## Sách khác

[@spivak1965, Chapter 1] định nghĩa tính compact bằng phủ mở và chứng minh định lý Heine và Borel với chúng, trong vài trang. [@rudin1976, Chapters 2 and 4] trình bày tập mở, tập compact và tập liên thông trong một không gian mêtric, rồi tính liên tục, và chứng minh các kết quả của chương này ở mức tổng quát đó. Mathlib phát biểu chúng cho các không gian tô pô và mêtric, với `IsOpen`, `IsClosed`, `IsCompact` và `IsPathConnected` [@mathlib2026].
