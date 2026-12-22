---
title: Đồ thị đơn
source: content/D1-discrete-mathematics/09-graphs/02-simple-graphs.md
source_hash: "5e2b12cc"
translator: agent
reviewed_by: ""
---

Mục này đưa ra định nghĩa đồ thị mà phần còn lại của tập sách dùng đến, cùng các từ ngữ đi kèm. Từ quan trọng nhất là bậc của một đỉnh: số cạnh tại đỉnh đó.

## Đỉnh và cạnh

::: definition def:simple-graph (Đồ thị đơn)
Một **đồ thị đơn** $G = (V, E)$ gồm một tập hữu hạn $V$ và một tập $E$ các tập con 2 phần tử của $V$. Các phần tử của $V$ là các **đỉnh** của $G$, và các phần tử của $E$ là các **cạnh** của $G$. Khi đang xét nhiều đồ thị cùng lúc, ta viết $V(G)$ và $E(G)$ cho hai tập này.
:::

::: lean def:simple-graph
:::

Một cạnh $\{u, v\}$ là một tập gồm hai đỉnh khác nhau, nên đồ thị đơn không có khuyên. Mỗi cạnh là một phần tử của tập $E$, nên không cạnh nào xuất hiện hai lần. Từ nay trở đi, **đồ thị** nghĩa là đồ thị đơn, và đa đồ thị chỉ quay lại ở những chỗ có nói rõ. Ta thường viết $n = \lvert V \rvert$ và $m = \lvert E \rvert$, và viết gọn cạnh $\{u, v\}$ thành $uv$. Khi đó $uv$ và $vu$ là cùng một cạnh.

::: definition def:graph-adjacent (Kề nhau, đỉnh kề)
Cho $G = (V, E)$ là một đồ thị. Hai đỉnh $u$ và $v$ là **kề nhau** khi $uv \in E$. Khi đó $u$ là một [đỉnh kề]{.idx} của $v$, cạnh $uv$ [nối]{.idx} $u$ với $v$, và $u$, $v$ là các [đầu mút]{.idx} của cạnh đó. **Lân cận** của $v$ là tập $N(v) = \{u \in V : uv \in E\}$ gồm các đỉnh kề của nó.
:::

::: lean def:graph-adjacent
:::

Một đồ thị chính là một quan hệ có hai tính chất. Gọi $R$ là [[relation|quan hệ]] trên $V$ sao cho $u \mathrel{R} v$ đúng khi và chỉ khi $uv \in E$. Khi đó $R$ là [[symmetric-relation|đối xứng]], vì $uv = vu$, và không đỉnh nào có quan hệ với chính nó, vì không có khuyên. Ngược lại, một quan hệ đối xứng trên một tập hữu hạn $V$ mà không phần tử nào có quan hệ với chính nó cho ta một đồ thị: lấy các tập $\{u, v\}$ với $u \mathrel{R} v$ làm cạnh. Vậy hai cách nhìn mang cùng một thông tin. Cách nhìn theo tập hợp thuận tiện hơn để đếm cạnh, còn cách nhìn theo quan hệ thuận tiện hơn cho các chứng minh về tính kề nhau.

::: example ex:graph-small (Một đồ thị có năm đỉnh)
Cho $V = \{1, 2, 3, 4, 5\}$ và $E = \{12, 13, 23, 34, 45\}$. Đây là đồ thị bên trái của @fig:adjacency ở mục cuối của chương: một tam giác $1, 2, 3$ với một cái đuôi $3, 4, 5$. Ở đây $N(3) = \{1, 2, 4\}$ và $N(5) = \{4\}$. Hai đỉnh 1 và 4 không kề nhau, và chúng có chung đỉnh kề 3.
:::

Một đồ thị có $n$ đỉnh có nhiều nhất $\binom{n}{2} = n(n-1)/2$ cạnh, vì mỗi cạnh là một tập con 2 phần tử của $V$ và có $\binom{n}{2}$ tập con như thế. Đồ thị có tất cả các cạnh đó là đồ thị đầy đủ của @sec:special-graphs.

## Bậc

::: definition def:degree (Bậc)
**Bậc** của một đỉnh $v$ trong đồ thị $G$ là số đỉnh kề của nó, $\deg(v) = \lvert N(v) \rvert$. Đó cũng là số cạnh chứa $v$. Khi cần nói rõ đồ thị, ta viết $\deg_G(v)$.
:::

::: lean def:degree
:::

Một đỉnh bậc 0 là một [đỉnh cô lập]{.idx}. Bậc nhỏ nhất của $G$ là $\delta(G)$ và bậc lớn nhất là $\Delta(G)$. **Dãy bậc** của $G$ là danh sách bậc của các đỉnh của nó, viết theo thứ tự giảm dần. Với đồ thị của @ex:graph-small, bậc của $1, 2, 3, 4, 5$ là $2, 2, 3, 2, 1$, nên dãy bậc của nó là $(3, 2, 2, 2, 1)$, với $\delta(G) = 1$ và $\Delta(G) = 3$.

::: definition def:graph-regular (Đồ thị chính quy)
Một đồ thị là **đồ thị chính quy** bậc $k$, hay $k$-chính quy, khi mọi đỉnh của nó đều có bậc $k$.
:::

::: lean def:graph-regular
:::

Một đồ thị 0-chính quy không có cạnh nào. Một đồ thị 1-chính quy là một tập các cạnh không có đầu mút chung, chẳng hạn các cặp nhảy trên sàn nhảy. Một đồ thị 2-chính quy là hợp của các chu trình, như Chương 10 sẽ chứng minh. Một đồ thị 3-chính quy còn được gọi là [đồ thị bậc ba]{.idx} (tiếng Anh: cubic, theo tên khối lập phương), vì các đỉnh và các cạnh của khối lập phương tạo thành một đồ thị 3-chính quy có 8 đỉnh.

Bậc là một con số mà mỗi đỉnh tự biết được: một người trong bữa tiệc biết mình đã bắt tay bao nhiêu lần. Nhiều câu hỏi về đồ thị là câu hỏi về bậc. Liệu 9 người có thể mỗi người bắt tay đúng 3 lần không? Trong một bữa tiệc, có nhất thiết có hai người đã bắt tay cùng số lần không? Mục sau trả lời câu hỏi thứ nhất cho mọi đồ thị cùng một lúc, và @exr:graph-same-degree trả lời câu hỏi thứ hai.

::: pitfall pit:graph-n-and-m (Các chữ n và m)
Trong tập sách này, $n$ là số đỉnh và $m$ là số cạnh, trừ khi có nói khác. Một số sách dùng $p$ và $q$, hoặc $\lvert G \rvert$ và $\lVert G \rVert$. Một đồ thị có $n$ đỉnh thỏa mãn $m \le n(n-1)/2$; một chặn như $m \le n$ đúng với một số họ đồ thị, chẳng hạn các cây, và sai với các họ khác.
:::

::: check chk:graph-simple
1. Hãy liệt kê lân cận của năm đỉnh trong @ex:graph-small, và kiểm tra rằng $\lvert N(v) \rvert$ cho các bậc $2, 2, 3, 2, 1$.
2. Một đồ thị có tập đỉnh $\{a, b, c, d\}$ và có mọi cặp làm cạnh, trừ $ad$. Hãy tìm dãy bậc, $\delta(G)$ và $\Delta(G)$ của nó.
3. Quan hệ “là đỉnh kề của” có phải là một quan hệ tương đương không? Nó có những tính chất nào trong ba tính chất?
:::
