---
title: "Thời gian đa thức, NP và phép quy dẫn"
source: content/D12-algorithms/11-np-reductions/index.md
source_hash: "b1fbbfe3"
translator: agent
reviewed_by: ""
---

Một máy tính thực hiện $10^9$ bước mỗi giây chạy một thuật toán $n^3$ bước trên một đầu vào kích thước $n = 60$ trong một phần nhỏ của một mili giây. Một thuật toán $2^n$ bước cần hơn 36 năm cho cùng đầu vào, và một thuật toán $n!$ bước đã vượt quá một năm ngay tại $n = 19$. @fig:npc-opening cho thấy ba đường cong. Bảng của Chương 8 cho bài toán người du lịch mất khoảng $2^n n^2$ bước, và chưa có thuật toán nào được biết cho bài toán đó chạy trong thời gian đa thức. Điều tương tự đúng với clique lớn nhất của một đồ thị và với bài toán tổng tập con. Chương này giải thích vì sao người ta tin các bài toán này là khó, và “khó” nghĩa là gì.

::: figure fig:npc-opening {fig=d12-npc-opening width=0.85}
Thời gian tính bằng giây của $n^3$, $2^n$ và $n!$ bước với tốc độ $10^9$ bước mỗi giây, trên một trục lôgarit. Các đường chấm chấm đánh dấu một giây và một năm. Đường bậc ba nằm dưới một mili giây với $n \le 60$.
:::

Trước hết chương này làm cho các câu hỏi trở nên chính xác. Một bài toán trở thành một tập các xâu nhị phân, và một thuật toán trở thành một máy Turing, mà các bước của nó có thể đếm được không chút nghi ngờ. Lớp P chứa các bài toán mà một máy giải được trong thời gian đa thức. Lớp NP chứa các bài toán mà các câu trả lời có của chúng có các chứng minh ngắn mà một máy kiểm tra được trong thời gian đa thức. Một phép quy dẫn biến một bài toán thành một bài toán khác, và các bài toán NP-đầy đủ là các bài toán khó nhất trong NP dưới phép quy dẫn. Chương này kết thúc với coNP và với điều còn mở, câu hỏi liệu P có bằng NP hay không.

Chương 12 chứng minh rằng tính thỏa được của các công thức Boole là NP-đầy đủ, và từ đó suy ra rằng clique, tổng tập con và bài toán chu trình Hamilton là NP-đầy đủ. Chương này chuẩn bị các công cụ: các lớp, các phép quy dẫn và các quy tắc của chúng.

Gói Go `examples/D12/np` chứa một bộ chạy máy Turing, các bộ kiểm chứng, các phép quy dẫn và phép tìm kiếm một clique, với các phép thử trên mọi đồ thị có nhiều nhất sáu đỉnh.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu một bài toán dưới dạng một bài toán quyết định trên các xâu nhị phân, và nhận biết khi nào hai mã hóa các thể hiện của nó liên hệ đa thức;
- định nghĩa một máy Turing một băng, chạy nó bằng tay, đếm số bước của nó, và định nghĩa lớp P;
- viết một bộ kiểm chứng và một chứng chỉ cho một bài toán, định nghĩa lớp NP, và chứng minh rằng P là một tập con của NP và NP là một tập con của EXP;
- dựng các phép quy dẫn thời gian đa thức, chứng minh chúng đúng theo cả hai chiều, và dùng tính bắc cầu của chúng;
- định nghĩa các bài toán NP-khó và NP-đầy đủ, và chứng minh rằng một bài toán NP-đầy đủ thuộc P cho P = NP;
- tìm một clique bằng một thủ tục chỉ trả lời có hoặc không;
- định nghĩa coNP, và phát biểu những gì đã biết và những gì còn mở về P, NP và coNP.

## Kiến thức cần có

Từ D1, bạn cần [[clique|clique]] và [[independent-set|tập độc lập]] (@def:col-clique-independent), [[complement-graph|đồ thị bù]] của một đồ thị (@def:complement-graph), [[vertex-cover|phủ đỉnh]] (@def:vertex-cover) và [[hamiltonian-cycle|chu trình Hamilton]] (@def:hamiltonian-cycle). Từ tập này, bạn cần máy RAM theo từ (@def:amz-word-ram), bảng giả đa thức cho bài toán tổng tập con (@def:dyp-pseudo-polynomial) và các thuật toán của các Chương 6 tới 9 như các ví dụ về thời gian đa thức.
