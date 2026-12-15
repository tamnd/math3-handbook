---
title: "Tô màu đỉnh: định lý Brooks, các đồ thị Mycielski và các đồ thị tới hạn"
source: content/D3-graph-theory/05-vertex-coloring/index.md
source_hash: "70217657"
translator: agent
reviewed_by: ""
---

Một tam giác cần ba màu, và $K_4$ cần bốn màu. Có phải một đồ thị chỉ cần nhiều màu khi nó chứa một clique lớn? @fig:vcol-opening nói là không. Đồ thị trong hình có 11 đỉnh và không có tam giác, nên clique lớn nhất của nó có hai đỉnh. Tuy vậy, không có cách tô màu đúng nào bằng ba màu, và hình cho một cách tô bằng bốn màu.

::: figure fig:vcol-opening {fig=d3-vcol-opening width=0.5}
Đồ thị Grötzsch, với một cách tô màu đúng bằng bốn màu. Nó không có tam giác, và một phép tìm kiếm qua tất cả $3^{11}$ cách tô bằng ba màu không tìm được cách tô đúng nào.
:::

D1 đã cho các cận đầu tiên của [[chromatic-number|sắc số]] $\chi(G)$ và phát biểu định lý Brooks. Chương này chứng minh định lý Brooks và hỏi $\chi(G)$ có thể cách các cận đó bao xa. Mycielski và Erdős cho các đồ thị không có chu trình ngắn và có sắc số lớn. Tiếp theo là các đồ thị tới hạn, đa thức sắc độ, đa thức đếm các cách tô màu, và các đồ thị hoàn hảo, với chúng cận clique là chính xác.

## Mục tiêu

Học xong chương này, bạn có thể:

- chặn $\chi(G)$ bằng bậc nhỏ nhất lớn nhất của một đồ thị con, và tô màu các đồ thị khoảng bằng ít màu nhất;
- chứng minh định lý Brooks, và tìm một cách tô bằng $\Delta(G)$ màu bằng một chương trình;
- dựng các đồ thị không có tam giác với sắc số bất kỳ, và giải thích vì sao tồn tại các đồ thị có chu vi vòng lớn và sắc số lớn;
- chứng minh rằng các đồ thị tới hạn có bậc nhỏ nhất lớn, không có clique tách và có độ liên thông cạnh cao;
- tính các đa thức sắc độ bằng phép xóa và phép co;
- nhận ra các đồ thị dây cung bằng một thứ tự khử hoàn hảo, và tô màu chúng bằng $\omega(G)$ màu.

## Kiến thức cần có

Từ D1 bạn cần [[coloring|các cách tô màu]], sắc số với các cận dưới của nó (@prop:col-lower-bounds), [[greedy-coloring|tô màu tham lam]] (@alg:greedy-coloring, @thm:greedy-bound), định lý Brooks như được phát biểu trong @thm:brooks với trường hợp @prop:col-brooks-nonregular, và định lý Kőnig (@thm:konig). Mục 5.4 dùng xác suất hữu hạn của D1, Chương 15: tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite) và bất đẳng thức Markov (@prop:dp-markov). Từ Chương 1 bạn cần [[cut-vertex|các đỉnh cắt]], [[graph-block|các khối]] và các khối lá, [[edge-connectivity|độ liên thông cạnh]] và [[edge-contraction|phép co cạnh]] $G/e$.
