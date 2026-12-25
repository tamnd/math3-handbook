---
title: Chu trình Hamilton
source: content/D1-discrete-mathematics/10-connectivity/06-hamiltonian-cycles.md
source_hash: "62841015"
translator: agent
reviewed_by: ""
---

Câu hỏi của Euler tìm một chuyến đi vòng dùng mỗi cạnh một lần. Câu hỏi tương tự cho đỉnh tìm một chuyến đi vòng ghé qua mỗi đỉnh một lần. Nghe thì nó giống như anh em sinh đôi với câu hỏi của Euler, nhưng nó khó hơn nhiều. Ta chưa biết điều kiện nào mà một chương trình có thể kiểm tra nhanh, và các kết quả tổng quát tốt nhất chỉ cho những điều kiện đủ nhưng không cần.

## Trò chơi của Hamilton

::: definition def:hamiltonian-cycle (Chu trình Hamilton)
Một **chu trình Hamilton** của một đồ thị $G$ là một chu trình chứa mọi đỉnh của $G$. Một [đường đi Hamilton]{.idx} là một đường đi chứa mọi đỉnh. Một đồ thị có một chu trình Hamilton là một [đồ thị Hamilton]{.idx}.
:::

::: lean def:hamiltonian-cycle
:::

Năm 1857, Hamilton phát minh ra một trò chơi, trò chơi Icosian, trên các đỉnh của một khối mười hai mặt đều. Người chơi phải tìm một chuyến đi vòng theo các cạnh ghé qua cả 20 đỉnh. @fig:hamilton-dodecahedron cho thấy đồ thị này vẽ trên mặt phẳng và một lời giải. Các đồ thị $K_n$ và $C_n$ với $n \ge 3$ là đồ thị Hamilton. Siêu lập phương $Q_d$ với $d \ge 2$ cũng là đồ thị Hamilton, nhờ một danh sách các từ nhị phân trong đó hai từ liền nhau khác nhau ở một vị trí (@exr:conn-gray-code).

::: figure fig:hamilton-dodecahedron {fig=d1-hamilton-dodecahedron width=0.4}
Đồ thị của khối mười hai mặt đều, với 20 đỉnh và 30 cạnh, mỗi đỉnh có bậc 3. Các cạnh tô màu tạo thành một chu trình Hamilton.
:::

Để chứng tỏ một đồ thị là đồ thị Hamilton, hãy đưa ra một chu trình. Để chứng tỏ nó không phải, việc duyệt qua tất cả $n!$ thứ tự của các đỉnh chỉ làm được với $n$ nhỏ. Với một vài đồ thị, một lập luận đếm sẽ giúp ích.

::: proposition prop:conn-hamilton-components (Bỏ đỉnh khỏi một đồ thị Hamilton)
Cho $G$ là một đồ thị Hamilton và $S$ là một tập khác rỗng gồm $k$ đỉnh. Khi đó $G - S$, đồ thị bỏ đi các đỉnh của $S$ cùng các cạnh của chúng, có nhiều nhất $k$ thành phần.
:::

::: proof
Cho $C$ là một chu trình Hamilton. Bỏ $k$ đỉnh của $S$ khỏi $C$. Chu trình vỡ thành nhiều nhất $k$ mảnh, mỗi mảnh là một đường đi hoặc rỗng, và các đường đi này chứa mọi đỉnh của $G - S$. Mỗi đường đi nằm trong một thành phần của $G - S$, nên có nhiều nhất $k$ thành phần.
:::

::: lean prop:conn-hamilton-components
:::

Vì vậy $K_{p,q}$ với $p < q$ không phải là đồ thị Hamilton: bỏ đi $p$ đỉnh của phía nhỏ hơn còn lại $q$ đỉnh cô lập. Một đồ thị hai phía có số đỉnh lẻ cũng không phải là đồ thị Hamilton, vì một chu trình đi xen kẽ giữa hai phía và có độ dài chẵn. Đồ thị Petersen không phải là đồ thị Hamilton, nhưng không phép kiểm tra nào ở trên chỉ ra được điều đó. @exr:conn-petersen-hamilton đưa ra một chứng minh bằng cách xét các trường hợp.

Việc quyết định một đồ thị có phải là đồ thị Hamilton hay không thuộc lớp các bài toán gọi là NP-đầy đủ. Một thuật toán nhanh cho nó sẽ cho các thuật toán nhanh cho hàng nghìn bài toán khác, và không ai biết liệu có tồn tại một thuật toán như vậy hay không. Đây là câu hỏi P và NP, mà một tập sách sau sẽ bàn tới.

## Định lý Dirac

Một đồ thị có nhiều cạnh hẳn phải là đồ thị Hamilton. Dirac làm cho điều này trở nên chính xác vào năm 1952 [@dirac1952].

::: theorem thm:dirac (Định lý Dirac)
Cho $G$ là một đồ thị có $n \ge 3$ đỉnh và $\delta(G) \ge n/2$. Khi đó $G$ là đồ thị Hamilton.
:::

::: proof
Vì $n/2 \ge (n - 1)/2$, $G$ liên thông theo @ex:conn-large-degree. Cho $P = (v_1, \dots, v_k)$ là một đường đi dài nhất trong $G$. Mọi đỉnh kề của $v_1$ đều nằm trên $P$, vì nếu không, một đường đi dài hơn sẽ bắt đầu tại đỉnh kề đó. Điều tương tự đúng với $v_k$. Vì vậy $k \ge \delta(G) + 1 \ge n/2 + 1$, và $k \ge 3$ vì $n \ge 3$.

Gọi $A$ là tập các $i \in \{1, \dots, k - 1\}$ có $v_1 v_{i+1} \in E$, và gọi $B$ là tập các $i \in \{1, \dots, k - 1\}$ có $v_i v_k \in E$. Khi đó $\lvert A \rvert = \deg(v_1) \ge n/2$ và $\lvert B \rvert = \deg(v_k) \ge n/2$. Cả hai đều là tập con của một tập có $k - 1 < n$ phần tử, nên chúng có một phần tử chung $i$. Với $i$ này,
$$ C = (v_1, v_2, \dots, v_i, v_k, v_{k-1}, \dots, v_{i+1}, v_1) $$
là một chu trình đi qua cả $k$ đỉnh của $P$, như @fig:dirac-rotation cho thấy.

Giả sử $k < n$. Vì $G$ liên thông, có một đỉnh $w$ nằm ngoài $C$ kề với một đỉnh $v_j$ của $C$. Bắt đầu tại $w$, đi tới $v_j$, rồi đi vòng theo $C$ theo một chiều tới đỉnh kề với $v_j$ trên $C$. Đường đi này có $k + 1$ đỉnh, mâu thuẫn với cách chọn $P$. Vì vậy $k = n$, và $C$ là một chu trình Hamilton.
:::

::: lean thm:dirac
:::

::: figure fig:dirac-rotation {fig=d1-dirac-rotation width=0.75}
Bước then chốt trong chứng minh định lý Dirac. Đường đi dài nhất $v_1, \dots, v_k$ nằm trên đường thẳng. Các cạnh $v_1 v_{i+1}$ và $v_i v_k$ thay thế cạnh nét đứt $v_i v_{i+1}$, và kết quả là một chu trình đi qua mọi đỉnh của đường đi.
:::

Không thể hạ cận $n/2$ xuống. Đồ thị $K_{k, k+1}$ có $n = 2k + 1$ đỉnh và $\delta = k = (n - 1)/2$, và theo @prop:conn-hamilton-components nó không phải là đồ thị Hamilton. Ore tìm ra một định lý mạnh hơn với cùng chứng minh đó [@ore1960], và Bondy và Chvátal tìm ra một định lý còn mạnh hơn nữa [@bondy1976]. @exr:conn-ore-closure dẫn bạn đi qua cả hai.

::: pitfall pit:conn-dirac-converse (Điều kiện Dirac không phải là điều kiện cần)
Định lý cho một điều kiện đủ, không phải một điều kiện cần. Chu trình $C_{100}$ là đồ thị Hamilton và có $\delta = 2$. Nếu một đồ thị không thỏa mãn điều kiện của Dirac, bạn vẫn chưa biết gì cả.
:::

::: check chk:conn-hamilton
1. $K_{3,3}$ có phải là đồ thị Hamilton không? $K_{3,4}$ thì sao?
2. Định lý Dirac có chỉ ra rằng $Q_3$ là đồ thị Hamilton không? Nó có thực sự là đồ thị Hamilton không?
3. Một đồ thị có 10 đỉnh có mọi bậc đều ít nhất là 5. Hãy giải thích vì sao nó có một đường đi Hamilton.
:::
