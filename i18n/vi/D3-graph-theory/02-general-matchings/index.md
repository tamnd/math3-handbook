---
title: "Cặp ghép trong đồ thị tổng quát: định lý Tutte và phân tích Gallai-Edmonds"
source: content/D3-graph-theory/02-general-matchings/index.md
source_hash: "074e622b"
translator: agent
reviewed_by: ""
---

Mười hai sinh viên phải làm việc theo cặp, và hai sinh viên có thể ghép cặp khi họ quen nhau. Đồ thị của @fig:gmat-opening cho biết ai quen ai. Cả mười hai người có thể đều tìm được bạn cùng cặp không? Không. Nếu hai sinh viên $s$ và $t$ ở nhà thì những người còn lại chia thành bốn nhóm có số người lẻ. Trong mỗi nhóm lẻ, có một sinh viên phải ghép cặp với $s$ hoặc $t$, mà chỉ có hai người này.

::: figure fig:gmat-opening {fig=d3-gmat-opening width=0.8}
Mười hai sinh viên. Bỏ $s$ và $t$ đi thì còn lại bốn thành phần lẻ, tô bốn màu: các tam giác $abc$, $def$ và $hij$ và đỉnh đơn lẻ $g$. Vậy có ít nhất hai sinh viên không có bạn cùng cặp.
:::

Định lý Tutte nói rằng một tập sinh viên như vậy là trở ngại duy nhất cho một cặp ghép hoàn hảo. D1 đã chứng minh nửa dễ. Chương này chứng minh định lý, biến nó thành một công thức cho cỡ của một cặp ghép lớn nhất, và mô tả cấu trúc mà mọi cặp ghép lớn nhất đều có chung. Thuật toán bông hoa của Edmonds tìm một cặp ghép lớn nhất và tập chứng minh rằng nó lớn nhất.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh định lý Tutte và dùng nó để chỉ ra rằng một đồ thị có cặp ghép hoàn hảo;
- tính độ thiếu hụt của một đồ thị nhỏ và tìm một rào chắn, tức một tập chứng minh rằng một cặp ghép là cực đại;
- quyết định một đồ thị có tới hạn nhân tử hay không, và dựng một phân tích tai lẻ cho một đồ thị như vậy;
- tìm các tập Gallai-Edmonds $D$, $A$ và $C$ của một đồ thị, và dùng chúng mô tả mọi cặp ghép cực đại;
- chạy thuật toán bông hoa của Edmonds bằng tay: phát triển các cây xen kẽ, co các bông hoa và nâng các đường tăng;
- dùng các đẳng thức Gallai để biến một cặp ghép cực đại thành một phủ cạnh nhỏ nhất.

## Kiến thức cần có

Từ D1 bạn cần [[matching|cặp ghép]], [[perfect-matching|cặp ghép hoàn hảo]], [[vertex-cover|phủ đỉnh]] và [[augmenting-path|đường tăng]], cùng các định lý của Hall, Kőnig, Berge, Tutte và Petersen (Chương 12). Thuật toán của @alg:bipartite-matching và @pit:match-odd-cycles là điểm xuất phát của @sec:gmat-blossom. Từ Chương 1 bạn cần [[ear-decomposition|tai và tai đóng]] (@def:kcon-ear-decomposition). Các chương trình dùng kiểu đồ thị của D1 (@alg:graph-type).
