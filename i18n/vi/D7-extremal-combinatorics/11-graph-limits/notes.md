---
title: "Ghi chú"
source: content/D7-extremal-combinatorics/11-graph-limits/notes.md
source_hash: "1b5b9e4a"
translator: agent
reviewed_by: ""
---

## Lịch sử

L. Lovász và B. Szegedy đưa ra graphon như là giới hạn của các đồ thị có mật độ hội tụ, và chứng minh rằng mỗi graphon là một giới hạn như vậy [@lovaszszegedy2006]. Tính compact của không gian, cùng với mối liên hệ với các bổ đề chính quy, là chủ đề của bài báo tiếp theo của họ [@lovaszszegedy2007]. C. Borgs, J. Chayes, L. Lovász, V. Sós và K. Vesztergombi phát triển khoảng cách lát cắt và chứng minh rằng sự hội tụ của các mật độ trùng với sự hội tụ theo khoảng cách này, với các cận tường minh [@borgs2008]. Bản thân chuẩn lát cắt xuất phát từ công trình của A. Frieze và R. Kannan về ma trận [@friezekannan1999]. Các đồ thị tựa ngẫu nhiên là trường hợp đầu tiên của lý thuyết này: giới hạn của chúng là các hằng số [@chunggrahamwilson1989].

A. Sidorenko nghiên cứu bất đẳng thức của ông cho các đồ thị hai phía bằng ngôn ngữ tích phân [@sidorenko1993]. Các kết quả về sau có trong @sec:glim-status. Chứng minh đầu tiên của @thm:glim-cfs là một lập luận khác, với các lựa chọn ngẫu nhiên trong một đồ thị hữu hạn [@conlonfoxsudakov2010]. Chứng minh bằng lôgarit là một trong nhiều chứng minh dùng entropy hoặc bất đẳng thức Jensen.

## Đi tiếp từ đây

Tập D18 Đồ thị ngẫu nhiên theo dõi các đồ thị ngẫu nhiên từ những đồ thị con đầu tiên đến các chu trình Hamilton. Các đồ thị có ít cạnh, chẳng hạn có $n^{3/2}$ cạnh, đều có giới hạn 0 trong lý thuyết của chương này. Chúng cần các loại giới hạn khác.

## Sách khác

Lovász viết cuốn sách chuẩn về chủ đề này [@lovasz2012]. Từ Chương 7 đến Chương 11, cuốn sách trình bày graphon, khoảng cách lát cắt, việc lấy mẫu và sự hội tụ, với các phát biểu tổng quát hơn và các hằng số tường minh. Zhao cho một phần giới thiệu ngắn và trình bày thêm về giả thuyết Sidorenko [@zhao2023, Chương 4 và Chương 5]. Bài tổng quan của Conlon và Fox về các bổ đề xóa bỏ so sánh các chứng minh của bổ đề xóa bỏ [@conlonfox2013].

Mathlib có sự hội tụ của các martingale mà @sec:glim-compactness cần: `MeasureTheory.Submartingale.ae_tendsto_limitProcess` cho giới hạn hầu khắp nơi của một martingale dưới bị chặn trong $L^1$ [@mathlib2026]. Theo những gì chúng tôi tìm được, graphon, chuẩn lát cắt và định lý về tính compact không có trong Mathlib.
