---
title: "Tô màu theo danh sách và định lý năm-chọn-được của Thomassen"
source: content/D3-graph-theory/07-list-coloring/index.md
source_hash: "f0a11dc8"
translator: agent
reviewed_by: ""
---


Đồ thị $K_{3,3}$ là đồ thị hai phía, nên hai màu là đủ để tô nó. Bây giờ hãy để mỗi đỉnh chọn màu của nó từ một danh sách riêng. Trong @fig:lcol-opening, mỗi đỉnh có một danh sách gồm hai màu, và sáu đỉnh không thể cùng chọn được. Hai màu trên mỗi danh sách là ít hơn hai màu tổng cộng.

::: figure fig:lcol-opening {fig=d3-lcol-opening width=0.42}
Đồ thị $K_{3,3}$ với một danh sách gồm hai màu tại mỗi đỉnh. Cả hai phía mang các danh sách $\{1, 2\}$, $\{1, 3\}$ và $\{2, 3\}$. Không có cách chọn một màu từ mỗi danh sách nào cho hai đầu của mọi cạnh các màu khác nhau.
:::

Chương này nghiên cứu các cách tô màu từ danh sách. Kích thước danh sách nhỏ nhất luôn đủ dùng là số chọn $\operatorname{ch}(G)$. Nó ít nhất bằng sắc số, và có thể lớn hơn rất nhiều: có những đồ thị hai phía cần các danh sách lớn tùy ý. Kết quả chính là định lý Thomassen rằng mọi đồ thị phẳng đều có một cách tô màu từ các danh sách kích thước năm. Các danh sách kích thước bốn là không đủ, theo một đồ thị phẳng của Voigt. Chương kết thúc với định lý Galvin về các danh sách tại các cạnh của một đồ thị hai phía, mà chứng minh của nó dùng các cặp ghép ổn định của D1.

## Mục tiêu

Học xong chương này, bạn có thể:

- định nghĩa các cách tô màu theo danh sách và số chọn, và chặn nó bởi $\chi$ và bởi $\operatorname{col}$;
- chỉ ra rằng một đồ thị cho trước không $k$-chọn được bằng cách dựng các danh sách, và chứng minh rằng khoảng cách giữa $\operatorname{ch}$ và $\chi$ không bị chặn;
- chứng minh rằng các chu trình chẵn là 2-chọn được, và rút gọn một đồ thị về lõi của nó;
- chứng minh dạng danh sách của định lý Brooks cho các đồ thị 2-liên thông;
- chứng minh định lý Thomassen bằng quy nạp trên các gần tam giác phân, và chạy nó như một thuật toán;
- kiểm tra ví dụ của Voigt về một đồ thị phẳng không 4-chọn được;
- tô màu một đồ thị từ danh sách bằng một định hướng hoàn hảo nhân, và chứng minh định lý Galvin bằng các cặp ghép ổn định.

## Kiến thức cần có

Từ D1 bạn cần [[coloring|các cách tô màu]] và sắc số, và [[greedy-coloring|tô màu tham lam]] (@thm:greedy-bound). Bạn cũng cần [[plane-graph|các đồ thị phẳng đã vẽ]] cùng các mặt của chúng (@def:plane-graph, @def:face), các cận về số cạnh của đồ thị phẳng (@prop:planar-edge-bound), định lý năm màu (@thm:five-color), định lý Hall (@thm:hall) và [[stable-matching|các cặp ghép ổn định]] cùng thuật toán Gale-Shapley (@def:stable-matching, @thm:gale-shapley). Từ Chương 1 bạn cần [[graph-block|các khối]] (@def:kcon-block) và [[directed-graph|các đồ thị có hướng]] cùng bậc ra (@def:kcon-directed-graph). Từ Chương 5 bạn cần số tô màu $\operatorname{col}(G)$ (@def:vcol-degenerate) và định lý Brooks (@thm:vcol-brooks). Từ Chương 6 bạn cần đồ thị đường (@def:ecol-line-graph) và định lý Kőnig về tô màu cạnh (@thm:ecol-konig).
