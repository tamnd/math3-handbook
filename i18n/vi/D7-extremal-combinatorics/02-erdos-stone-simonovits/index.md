---
title: "Định lý Erdős-Stone-Simonovits"
source: content/D7-extremal-combinatorics/02-erdos-stone-simonovits/index.md
source_hash: "c21cdabb"
translator: agent
reviewed_by: ""
---

Một đồ thị trên $n$ đỉnh có thể có bao nhiêu cạnh nếu nó không chứa khối bát diện nào? Khối bát diện là đồ thị $K_{2,2,2}$. Nó có 6 đỉnh, 12 cạnh và 8 tam giác. Một tam giác xuất hiện ngay khi đồ thị có nhiều hơn $n^2/4$ cạnh. @fig:esst-opening cho thấy khối bát diện và đồ thị lớn nhất trên 6 đỉnh không chứa nó.

::: figure fig:esst-opening {fig=d7-esst-opening width=1}
(a) Khối bát diện $K_{2,2,2}$, với 12 cạnh. Ba đường nét đứt là các cặp đỉnh thuộc cùng một phần, và các cặp này không phải là cạnh. (b) Một đồ thị trên 6 đỉnh có 13 cạnh và không chứa khối bát diện. Hai đường nét đứt là hai cạnh duy nhất còn thiếu, và chúng gặp nhau tại một đỉnh.
:::

Với $n$ lớn, câu trả lời gây ngạc nhiên: khối bát diện chỉ cần nhiều hơn tam giác $o(n^2)$ cạnh. Điều này cũng đúng với mỗi đồ thị có sắc số 3, dù đồ thị đó lớn đến đâu. Lý do như sau. Một đồ thị vượt quá cận cho tam giác $\varepsilon n^2$ cạnh không chỉ có một tam giác. Các tam giác của nó chiếm một tỉ lệ dương trong tất cả các bộ ba. Một tập bộ ba dày như vậy chứa mọi mẫu có thể chia thành ba lớp.

Chương này làm cho điều đó trở nên chính xác, và làm việc với các siêu đồ thị ngay từ đầu. Khi đó định lý Erdős-Stone, mà D3 đã phát biểu không kèm chứng minh, là một hệ quả ngắn của định lý Turán. Với các siêu đồ thị, cùng những công cụ này cho các kết quả đầu tiên, và bài toán đầu tiên còn chưa có lời giải xuất hiện ngay khi chỉ có bốn đỉnh.

## Mục tiêu

Học xong chương này, bạn có thể:

- định nghĩa mật độ Turán của siêu đồ thị, và chặn nó từ một trường hợp nhỏ bằng phép lấy trung bình;
- chứng minh rằng một mật độ lớn hơn mật độ Turán cho một tỉ lệ dương trong tất cả các bản sao có thể có;
- chứng minh định lý của Erdős về các siêu đồ thị $k$-phần đầy đủ, và suy ra rằng một siêu đồ thị thổi phồng có cùng mật độ Turán với siêu đồ thị ban đầu;
- chứng minh định lý Erdős-Stone, kể cả với các phần có kích thước $c \log n$, và chỉ ra rằng kích thước này có cấp đúng;
- tìm số hạng thứ hai của $\operatorname{ex}(n, K_{2,2,2})$ từ phía dưới;
- chứng minh $5/9 \le \pi(K_4^{(3)}) \le 2/3$, và nói được điều gì đã biết và điều gì còn mở với các siêu đồ thị mà mỗi cạnh có 3 đỉnh.

## Kiến thức cần có

Từ D3, Chương 8, bạn cần [[extremal-number|số cực trị]] (@def:tur-extremal-number), [[turan-graph|đồ thị Turán]] $T_r(n)$ và số cạnh $t_r(n)$ của nó (@prop:tur-edge-count). Bạn cũng cần định lý Turán (@thm:tur-turan), cận Kővári-Sós-Turán (@thm:tur-kst) và [[turan-density|mật độ Turán]] của một đồ thị (@def:tur-turan-density). Từ D4, Chương 1, bạn cần [[uniform-hypergraph|siêu đồ thị đều]] (@def:fmm-hypergraph) và phương pháp mômen bậc nhất. Từ D4, Chương 4, bạn cần [[binomial-random-graph|đồ thị ngẫu nhiên nhị thức]] $G(n, p)$ (@def:gnp-model). Bất đẳng thức Jensen (@thm:jensen) và các bất đẳng thức Markov và Chebyshev (@thm:markov-inequality và @thm:chebyshev-inequality) lấy từ P1. Các chứng minh không cần Chương 1 của cuốn sách này, nhưng chương đó trả lời cùng loại câu hỏi cho các clique.
