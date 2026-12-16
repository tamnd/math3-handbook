---
title: "Ghi chú"
source: content/D3-graph-theory/07-list-coloring/notes.md
source_hash: "ed51680e"
translator: agent
reviewed_by: ""
---


## Lịch sử

V. G. Vizing đưa ra các cách tô màu theo danh sách năm 1976 [@vizing1976], và P. Erdős, A. L. Rubin và H. Taylor nghiên cứu chúng một cách độc lập năm 1979 [@erdos1979]. Erdős, Rubin và Taylor đã đặc trưng các đồ thị 2-chọn được, chứng minh rằng $K_{m,m}$ với $m = \binom{2k-1}{k}$ không $k$-chọn được, và tìm ra các đồ thị chọn được theo bậc. Họ cũng hỏi liệu mọi đồ thị phẳng có 5-chọn được không và liệu có đồ thị phẳng nào không 4-chọn được không. C. Thomassen trả lời câu hỏi thứ nhất năm 1994 bằng chứng minh của @sec:lcol-thomassen [@thomassen1994], và M. Voigt trả lời câu hỏi thứ hai năm 1993 bằng một đồ thị có 238 đỉnh [@voigt1993]. S. Gutner tìm ra các ví dụ nhỏ hơn và chỉ ra rằng việc quyết định tính 4-chọn được của các đồ thị phẳng là khó [@gutner1996]. J. Kratochvíl và Zs. Tuza đã ghi nhận cận cho các đồ thị phẳng không có tam giác [@kratochvil1994].

N. Alon và M. Tarsi chứng minh định lý của họ năm 1992 bằng một phương pháp về đa thức [@alon1992]. Về sau Alon phát biểu phương pháp này thành Combinatorial Nullstellensatz. J. H. Dinitz đặt câu hỏi của ông về các bảng năm 1979, và F. Galvin giải nó năm 1995 [@galvin1995]. Chứng minh của Galvin kết hợp phương pháp nhân, xuất phát từ lý thuyết trò chơi và từ các công trình về đồ thị hoàn hảo, với các cặp ghép ổn định của D. Gale và L. S. Shapley [@gale1962].

## Đi tiếp từ đây

Giả thuyết tô màu theo danh sách còn mở. J. Kahn đã chứng minh rằng $\operatorname{ch}'(G) = (1 + o(1)) \Delta(G)$ bằng các phương pháp xác suất của D4 Phương pháp xác suất. Chương 9 nghiên cứu các giải đấu và nhân của chúng, và Chương 12 chứng minh các sự kiện về tam giác phân phẳng và hệ quay mà @sec:lcol-thomassen sử dụng.

## Sách khác

[@west2001, Section 8.4] trình bày tô màu theo danh sách và tính chọn được với nhiều bài tập. [@diestel2017, Section 5.4] chứng minh định lý Thomassen và định lý Galvin bằng nhân, như chương này làm. [@bondy2008, Section 14.5] trình bày tô màu theo danh sách.
