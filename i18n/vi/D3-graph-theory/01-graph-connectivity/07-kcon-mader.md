---
title: Đồ thị dày có đồ thị con liên thông cao
source: content/D3-graph-theory/01-graph-connectivity/07-kcon-mader.md
source_hash: "aeaa9e7b"
translator: agent
reviewed_by: ""
---

Hai bản sao rời nhau của $K_{100}$ có $\delta = 99$ và $\kappa = 0$, nhưng mỗi bản sao là 99-liên thông. Mader chứng minh rằng nhiều cạnh luôn buộc phải có một đồ thị con liên thông cao [@mader1972].

[Bậc trung bình]{.idx} của một đồ thị có $n$ đỉnh và $m$ cạnh là $2m/n$, theo bổ đề bắt tay (@thm:handshake). Với một đồ thị con $H$ ta viết $n_H$ và $m_H$ cho số đỉnh và số cạnh của nó.

::: theorem thm:kcon-mader (Định lý Mader) {lean="none: needs the vertex connectivity of subgraphs; the extremal proof is long"}
Cho $k \ge 1$. Mọi đồ thị $G$ có bậc trung bình ít nhất $4k$ đều có một đồ thị con $(k + 1)$-liên thông $H$ với $m_H/n_H > m/n - k$.
:::

Chứng minh dưới đây là chứng minh trong [@diestel2017, Section 1.4]. Nó chọn một đồ thị con nhỏ nhất dày theo một nghĩa thích hợp. Một tập tách gồm nhiều nhất $k$ đỉnh sẽ chia nó thành hai phần, và một trong hai phần sẽ dày theo cùng nghĩa đó.

::: proof
Đặt $\gamma = m/n \ge 2k$. Gọi một đồ thị con $H$ của $G$ là [giàu]{.idx} khi
$$ n_H \ge 2k \quad \text{và} \quad m_H > \gamma\,(n_H - k) . $$ {#eq:kcon-rich}
Đồ thị $G$ là giàu: nó có một đỉnh bậc ít nhất $4k$, nên $n \ge 4k + 1$, và $m = \gamma n > \gamma(n - k)$. Chọn một đồ thị con giàu $H$ có ít đỉnh nhất có thể.

Không đồ thị con giàu nào có đúng $2k$ đỉnh, vì khi đó nó sẽ có nhiều hơn $\gamma k \ge 2k^2$ cạnh, trong khi $K_{2k}$ có $k(2k - 1) < 2k^2$ cạnh. Vậy $n_H \ge 2k + 1$. Nếu một đỉnh $v$ của $H$ có bậc nhiều nhất $\gamma$ trong $H$, thì $H - v$ sẽ có $n_H - 1 \ge 2k$ đỉnh và
$$ m_{H - v} \ge m_H - \gamma > \gamma(n_H - k) - \gamma = \gamma\bigl((n_H - 1) - k\bigr) $$
cạnh, nên $H - v$ sẽ giàu mà có ít đỉnh hơn. Do đó mọi đỉnh của $H$ có bậc lớn hơn $\gamma$ trong $H$, và $n_H > \gamma$.

Giả sử $H$ không $(k + 1)$-liên thông. Vì $n_H \ge 2k + 1 > k + 1$, có một tập $S$ gồm nhiều nhất $k$ đỉnh sao cho $H - S$ không liên thông. Gọi $V_1$ là tập đỉnh của một thành phần liên thông của $H - S$ và $V_2$ là phần còn lại của $H - S$. Gọi $H_1$ là đồ thị con của $H$ cảm sinh bởi $V_1 \cup S$, và $H_2$ là đồ thị con cảm sinh bởi $V_2 \cup S$. Mọi cạnh của $H$ nằm trong $H_1$ hoặc trong $H_2$, vì không cạnh nào nối $V_1$ với $V_2$. Một đỉnh $v \in V_1$ có mọi láng giềng nằm trong $H_1$, nên $n_{H_1} \ge \deg_H(v) + 1 > \gamma \ge 2k$, và theo cùng cách $n_{H_2} \ge 2k$. Vậy $H_1$ và $H_2$ thỏa điều kiện thứ nhất của @eq:kcon-rich, và chúng có ít đỉnh hơn $H$. Theo cách chọn $H$, chúng không giàu: $m_{H_i} \le \gamma(n_{H_i} - k)$. Khi đó
$$ m_H \le m_{H_1} + m_{H_2} \le \gamma\,(n_{H_1} + n_{H_2} - 2k) \le \gamma\,(n_H - k) , $$
vì $n_{H_1} + n_{H_2} = n_H + \lvert S \rvert \le n_H + k$. Điều này mâu thuẫn với tính giàu của $H$. Vậy $H$ là $(k + 1)$-liên thông.

Cuối cùng, $m_H > \gamma(n_H - k)$ cho $m_H/n_H > \gamma - \gamma k/n_H > \gamma - k$, vì $n_H > \gamma$.
:::

Hằng số 4 không phải là tốt nhất, nhưng chặn phải tăng tuyến tính theo $k$. Đồ thị $K_{k, N}$ có bậc trung bình gần $2k$, và nó không có đồ thị con $(k + 1)$-liên thông nào, vì một đỉnh ở phía lớn của nó có bậc $k$. @exr:kcon-edge-mader chứng minh kết quả tương tự cho độ liên thông cạnh.

::: check chk:kcon-mader
1. Chứng minh tìm ra đồ thị con nào trong $K_9$ với $k = 2$, và đồ thị con đó có 3-liên thông không?
2. Chứng minh dùng điều kiện $n_H \ge 2k$ của @eq:kcon-rich ở đâu? Không có nó thì điều gì sai với $K_1$?
:::
