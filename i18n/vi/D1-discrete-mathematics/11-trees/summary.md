---
title: Tóm tắt
source: content/D1-discrete-mathematics/11-trees/summary.md
source_hash: "a1c8b0ad"
translator: agent
reviewed_by: ""
---

- Một cây là một đồ thị liên thông không có chu trình, và một rừng là một đồ thị không có chu trình (@def:tree, @def:forest). Một rừng có $n$ đỉnh và $c$ thành phần liên thông có $n - c$ cạnh.
- Sáu cách mô tả một cây là như nhau: liên thông và không có chu trình; đường đi duy nhất; liên thông với $n - 1$ cạnh; không có chu trình với $n - 1$ cạnh; liên thông với mỗi cạnh là một cầu; không có chu trình, và mỗi cạnh mới khép một chu trình (@thm:tree-characterizations).
- Một cây có ít nhất 2 đỉnh có ít nhất 2 lá (@def:leaf, @prop:tree-two-leaves). Bỏ một lá thì phần còn lại là một cây, và đây là bước của phép quy nạp trên cây.
- Mỗi đồ thị liên thông có một cây khung (@def:spanning-tree, @thm:spanning-tree-exists). Một cạnh nằm ngoài một cây khung khép một chu trình, và bất kỳ cạnh nào của chu trình này cũng có thể rời đi để đổi lại.
- Một cạnh nhẹ nhất của một lát cắt nằm trong một cây khung nhỏ nhất (@def:minimum-spanning-tree, @thm:cut-property). Thuật toán Kruskal xét các cạnh từ nhẹ nhất trở lên và giữ những cạnh không khép chu trình nào (@thm:kruskal-correct). Union-find với hợp theo cỡ và nén đường đi làm cho phép thử này nhanh (@alg:union-find). Thuật toán Prim cho một cây lớn dần nhờ một đống (@alg:prim).
- Một cây có gốc có một đỉnh cha cho mỗi đỉnh trừ gốc (@def:rooted-tree). Số cây nhị phân có $n$ đỉnh là số Catalan $C_n$, và một cây nhị phân có $n$ đỉnh có chiều cao ít nhất là $\log_2(n + 1) - 1$.
- Mã Prüfer là một từ có độ dài $n - 2$, trong đó mỗi đỉnh $v$ xuất hiện $\deg v - 1$ lần (@def:pruefer-code, @prop:tree-code-degree). Nó là một song ánh, nên có $n^{n-2}$ cây trên $n$ đỉnh có nhãn (@thm:cayley-formula).
- Định lý ma trận và cây đếm các cây khung của một đồ thị bất kỳ bằng một định thức của ma trận Laplace của nó.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\tau(G)$ | số cây khung của một đồ thị G | @sec:spanning-trees |
