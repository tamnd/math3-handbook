---
title: "Tô màu cạnh và định lý Vizing"
source: content/D3-graph-theory/06-edge-coloring/index.md
source_hash: "07793480"
translator: agent
reviewed_by: ""
---

Mỗi đỉnh của đồ thị Petersen có ba cạnh, nên một cách tô màu cạnh cần ít nhất ba màu. Ba màu không đủ. @fig:ecol-opening cho một cách tô bằng bốn màu, và màu thứ tư chỉ nằm trên hai cạnh. Một phép tìm kiếm cho thấy không có cách tô bằng bốn màu nào làm tốt hơn.

::: figure fig:ecol-opening {fig=d3-ecol-opening width=0.42}
Đồ thị Petersen với một cách tô màu cạnh bằng bốn màu. Không có hai cạnh nào tại cùng một đỉnh có cùng màu. Màu thứ tư nằm trên hai cạnh, và một phép tìm kiếm cho thấy một cạnh là không đủ.
:::

D1 đã định nghĩa [[chromatic-index|chỉ số sắc]] $\chi'(G)$ và phát biểu định lý Vizing: mọi đồ thị đều có $\Delta(G) \le \chi'(G) \le \Delta(G) + 1$. Vậy mỗi đồ thị thuộc một trong hai lớp, và lớp thứ hai là lớp khó. Chương này chứng minh định lý Vizing bằng một thuật toán, chứng minh định lý Kőnig rằng các đồ thị hai phía thuộc lớp thứ nhất, và tìm các đồ thị thuộc lớp thứ hai. Các đa đồ thị cần nhiều màu hơn, và cận Shannon cho biết cần bao nhiêu. Chương kết thúc với mối liên hệ của Tait giữa các cách tô màu cạnh bằng ba màu và định lý bốn màu.

## Mục tiêu

Học xong chương này, bạn có thể:

- chuyển qua lại giữa các cách tô màu cạnh của $G$ và các cách tô màu đỉnh của đồ thị đường của nó, và suy ra định lý Menger cho cạnh từ dạng cho đỉnh;
- tô màu các cạnh của một đồ thị hai phía bằng $\Delta$ màu nhờ các đường đi luân phiên;
- chứng minh định lý Vizing bằng các quạt và các đường đi luân phiên, và chạy thuật toán Misra-Gries;
- chỉ ra rằng một đồ thị thuộc lớp thứ hai bằng cách đếm cạnh hoặc bằng tính chẵn lẻ, và chứng minh rằng đồ thị Petersen thuộc lớp đó;
- chứng minh cận Shannon cho các đa đồ thị;
- chứng minh định lý Tait, định lý biến định lý bốn màu thành một phát biểu về các cách tô màu cạnh của các đồ thị bậc ba.

## Kiến thức cần có

Từ D1 bạn cần [[edge-coloring|các cách tô màu cạnh]] và chỉ số sắc (@def:edge-coloring), cận dưới @eq:col-index-lower, các cách tô màu của đồ thị đầy đủ (@prop:col-round-robin), [[greedy-coloring|tô màu tham lam]] (@thm:greedy-bound), [[kempe-chain|các xích Kempe]] (@def:col-kempe-chain), [[plane-graph|các đồ thị phẳng đã vẽ]] cùng các mặt của chúng, và định lý bốn màu (@thm:four-color). Từ Chương 1 bạn cần định lý Menger (@thm:kcon-menger). Từ Chương 3 bạn cần [[one-factorization|các phân tích 1-nhân tử]] và định lý Kőnig về các đồ thị hai phía chính quy (@thm:fctr-regular-bipartite). Từ Chương 4 bạn cần biết rằng đồ thị Petersen không Hamilton (@thm:ham-petersen).
