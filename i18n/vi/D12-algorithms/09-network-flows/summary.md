---
title: "Tóm tắt"
source: content/D12-algorithms/09-network-flows/summary.md
source_hash: "7f88f569"
translator: agent
reviewed_by: ""
---

- Một mạng luồng là một đồ thị có hướng với các khả năng thông qua, một đỉnh phát $s$ và một đỉnh thu $t$ (@def:flw-network). Một luồng tuân theo các khả năng thông qua và bảo toàn luồng tại mỗi đỉnh khác, và giá trị của nó là luồng ra ròng của $s$ (@def:flw-flow).
- Luồng ròng qua mỗi lát cắt $s$-$t$ bằng giá trị (@def:flw-cut, @lem:flw-cut-flow). Vậy mỗi luồng không vượt quá mỗi lát cắt, với dấu bằng khi và chỉ khi các cung thuận đầy và các cung nghịch trống (@prop:flw-weak-duality).
- Mạng thặng dư ghi lại phần còn trống trên mỗi cung và luồng có thể hủy bỏ (@def:flw-residual). Tăng luồng dọc theo một đường đi của nó làm giá trị tăng thêm khả năng thông qua thặng dư (@prop:flw-augment). Phương pháp Ford-Fulkerson lặp lại việc này cho tới khi không còn đường đi nào (@alg:flw-ford-fulkerson), và với các khả năng thông qua nguyên, nó dừng sau nhiều nhất $|f^*|$ lần tăng luồng (@prop:flw-ford-fulkerson-integer).
- Một luồng là cực đại khi và chỉ khi mạng thặng dư của nó không có đường tăng, và giá trị lớn nhất của một luồng bằng khả năng thông qua nhỏ nhất của một lát cắt (@thm:flw-max-flow-min-cut). Một phép tìm kiếm trong mạng thặng dư cuối cùng cho một lát cắt cực tiểu (@alg:flw-min-cut). Với các khả năng thông qua nguyên, có một luồng cực đại là luồng nguyên (@thm:flw-integrality).
- Một cách chọn đường đi tồi có thể cần $2C$ lần tăng luồng trên bốn đỉnh. Thuật toán Edmonds-Karp chọn các đường đi ngắn nhất (@alg:flw-edmonds-karp). Các khoảng cách trong mạng thặng dư không bao giờ giảm (@lem:flw-distances), nên nó thực hiện nhiều nhất $nm$ lần tăng luồng và chạy trong $O(nm^2)$ bước (@thm:flw-edmonds-karp). Thuật toán Dinitz gửi một luồng chặn trong mỗi pha, với nhiều nhất $n - 1$ pha, trong $O(n^2 m)$ bước (@alg:flw-dinitz).
- Một cặp ghép lớn nhất của một đồ thị hai phía là một luồng cực đại nguyên trong một mạng có các khả năng thông qua đơn vị (@thm:flw-bipartite-matching, @alg:flw-bipartite-matching). Một lát cắt cực tiểu cho các định lý Kőnig và Hall (@prop:flw-konig, @prop:flw-hall).
- Số lớn nhất các đường đi rời cung bằng số ít nhất các cung cắt mọi đường đi (@thm:flw-menger-arcs). Một lưu thông có nhu cầu tồn tại khi và chỉ khi mỗi tập đỉnh có thể nhận nhu cầu của nó (@def:flw-circulation, @prop:flw-circulation). Một lát cắt cực tiểu tìm ra tập dự án tốt nhất (@prop:flw-project-selection) và chỉ ra khi nào một đội bị loại.
- Mathlib không có luồng. Trong Lean, một mạng trên `Fin n` là một hàm khả năng thông qua, một luồng là một hàm có cùng miền xác định, và `Finset.sum` cho luồng ròng qua một lát cắt. Định lý Hall là `Finset.all_card_le_biUnion_card_iff_exists_injective`.
