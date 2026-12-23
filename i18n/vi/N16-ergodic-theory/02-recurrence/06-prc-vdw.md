---
title: "Nhiều lần quay lại cùng một lúc"
source: content/N16-ergodic-theory/02-recurrence/06-prc-vdw.md
source_hash: "8a63b459"
translator: agent
reviewed_by: ""
---

Hãy tô mỗi số nguyên dương màu đỏ hoặc màu xanh, theo cách tùy ý. Có nhất thiết phải có ba số $a, a + n, a + 2n$ cùng màu không? D1 đã phát biểu định lý van der Waerden, và định lý này trả lời là có với mỗi số màu và mỗi độ dài (@thm:van-der-waerden). Bây giờ ta chứng minh nó bằng tính hồi quy, không cần độ đo.

## Định lý Furstenberg và Weiss

::: theorem thm:prc-multiple-recurrence (Furstenberg và Weiss, cho các lũy thừa của một ánh xạ)
Cho $X$ là một không gian mêtric compact khác rỗng với khoảng cách $d$, cho $T \colon X \to X$ liên tục, $k \ge 1$ và $\varepsilon > 0$. Khi đó có một điểm $x \in X$ và một $n \ge 1$ với
$$ d(T^{jn} x, x) < \varepsilon \qquad \text{với } j = 1, 2, \dots, k . $$ {#eq:prc-multiple}
:::

Với $k = 1$, điều này được suy ra từ định lý hồi quy Birkhoff (@thm:erg-birkhoff-recurrence). Với $k$ lớn hơn ta cần một $n$ dùng chung cho mọi $j$.

*Kế hoạch.* Với một tập mở $U$ trong một tập cực tiểu $M$, có một danh sách hữu hạn các thời điểm như sau. Với *mỗi* điểm của $M$, trong danh sách có một thời điểm mà tại đó điểm ấy ở trong $U$. Ta dùng danh sách này làm tập các màu. Bằng quy nạp theo $k$ ta dựng các tập mở $V_0, V_1, \dots$ với các bước $n_1, n_2, \dots$, và gán cho mỗi tập một màu. Khi một màu xuất hiện hai lần, tổng các bước ở giữa là số $n$ mà ta muốn có.

::: lemma lem:prc-minimal-return (Sự quay lại trong một tập cực tiểu)
Cho $M$ là một tập cực tiểu của $T$, cho $U \subseteq M$ khác rỗng và mở trong $M$, và $k \ge 0$. Khi đó có một $n \ge 1$ sao cho $U \cap T^{-n}U \cap \dots \cap T^{-kn}U$ khác rỗng. Ở đây $T^{-c}U$ là tập các điểm $x \in M$ có $T^c x \in U$.
:::

::: proof
Tập $T(M)$ là một tập con đóng khác rỗng của $M$ mà $T$ ánh xạ vào chính nó, nên $T(M) = M$. Do đó $T^{-c}V \ne \emptyset$ với mỗi tập mở khác rỗng $V \subseteq M$. Mỗi quỹ đạo trù mật trong $M$ (@prop:erg-minimal-exists), nên các tập mở $T^{-c}U$ với $c \ge 0$ phủ $M$. Hữu hạn tập trong số đó đã đủ:
$$ M = T^{-c_1}U \cup \dots \cup T^{-c_q}U . $$ {#eq:prc-colors}
Ta quy nạp theo $k$. Với $k = 0$ không có gì phải chứng minh. Cho $k \ge 1$, và giả sử bổ đề đúng với $k - 1$ và mọi tập mở khác rỗng của $M$. Ta dựng các tập mở khác rỗng $V_s$, các số $n_s \ge 1$ và các màu $a_s \in \{c_1, \dots, c_q\}$ với
$$ V_s \subseteq T^{-a_s}U \; (s \ge 0) , \qquad T^{jn_s} V_s \subseteq V_{s-1} \; \text{ với } s \ge 1 \text{ và } 1 \le j \le k . $$ {#eq:prc-chain}
Cho $V_0 = T^{-c_1}U$ và $a_0 = c_1$. Nếu đã có $V_{s-1}$, bổ đề cho $k - 1$ và tập $V_{s-1}$ cho một $n_s \ge 1$ sao cho $W = V_{s-1} \cap T^{-n_s}V_{s-1} \cap \dots \cap T^{-(k-1)n_s}V_{s-1}$ khác rỗng. Tập $T^{-n_s}W$ mở và khác rỗng, nên nó gặp một trong các tập trong @eq:prc-colors, chẳng hạn $T^{-a_s}U$. Cho $V_s = T^{-n_s}W \cap T^{-a_s}U$. Nếu $y \in V_s$ và $1 \le j \le k$ thì $T^{n_s}y \in W$, nên $T^{jn_s}y = T^{(j-1)n_s}(T^{n_s}y) \in V_{s-1}$. Đó là @eq:prc-chain.

Trong $a_0, a_1, \dots, a_q$ có hai màu bằng nhau, chẳng hạn $a_s = a_t = a$ với $s < t$. Cho $n = n_{s+1} + \dots + n_t$, và lấy một điểm $y \in V_t$. Với $1 \le j \le k$, hãy dùng phần thứ hai của @eq:prc-chain cho $t, t - 1, \dots, s + 1$. Nó dẫn từ $V_t$ xuống tới $V_s$, nên $T^{jn}y \in V_s \subseteq T^{-a}U$. Ta cũng có $y \in V_t \subseteq T^{-a}U$. Vậy $z = T^a y$ thuộc $U$, và $T^{jn}z = T^a T^{jn} y$ thuộc $U$ với $1 \le j \le k$.
:::

::: proof {of=thm:prc-multiple-recurrence}
Theo @prop:erg-minimal-exists không gian $X$ chứa một tập cực tiểu $M$. Cho $U$ là hình cầu trong $M$ có bán kính $\frac\varepsilon2$ quanh một điểm của $M$. Bổ đề cho một $x \in U$ sao cho $T^{jn}x \in U$ với $1 \le j \le k$. Hai điểm của $U$ có khoảng cách nhỏ hơn $\varepsilon$.
:::

## Định lý van der Waerden

::: theorem thm:prc-vdw (Van der Waerden)
Cho $r, k \ge 1$. Nếu mỗi số nguyên dương có một trong $r$ màu thì có $a, n \ge 1$ sao cho $k$ số $a, a + n, \dots, a + (k-1)n$ có cùng một màu.
:::

::: proof
Với $k = 1$ không có gì phải chứng minh. Cho $k \ge 2$. Một cách tô màu $c$ là một điểm $s = (c(1), c(2), c(3), \dots)$ của không gian $\Sigma_r$ gồm mọi dãy của $r$ ký hiệu, và phép dịch $\sigma$ bỏ đi ký hiệu đầu tiên (@def:symb-shift). Không gian này compact (@prop:symb-cantor), và hai dãy có khoảng cách nhỏ hơn $1$ thì có cùng ký hiệu đầu tiên (@prop:symb-cylinders). Cho $X$ là bao đóng của quỹ đạo $\{ \sigma^m s : m \ge 0 \}$. Tập này compact và $\sigma(X) \subseteq X$.

Theo @thm:prc-multiple-recurrence cho $k - 1$ và $\varepsilon = 1$, có $x \in X$ và $n \ge 1$ sao cho $x, \sigma^n x, \dots, \sigma^{(k-1)n}x$ có cùng ký hiệu đầu tiên. Vậy $x$ có cùng một ký hiệu tại các vị trí $0, n, \dots, (k-1)n$. Các dãy trùng với $x$ tại $(k-1)n + 1$ vị trí đầu tiên tạo thành một tập mở quanh $x$, nên tập này chứa một $\sigma^m s$ nào đó. Ký hiệu của $\sigma^m s$ tại vị trí $i$ là $c(m + 1 + i)$. Vậy $a = m + 1$ và $n$ là các số ta cần.
:::

::: corollary cor:prc-vdw-finite (Dạng hữu hạn)
Với mọi $r, k \ge 1$ có một $N$ sao cho mỗi cách tô $1, \dots, N$ bằng $r$ màu đều có một cấp số cộng $k$ số hạng cùng một màu.
:::

Số $N$ nhỏ nhất như vậy là **số van der Waerden** $W(r, k)$. Dạng hữu hạn được suy ra bằng tính compact (@exr:prc-vdw-finite). D1 đã chứng minh rằng $W(2, 3) = 9$ (@exr:ram-vdw-9). Nếu không phân biệt hai cách tô chỉ khác nhau do đổi chỗ hai màu, có ba cách tô $1, \dots, 8$ không có cấp số cộng ba số hạng nào cùng một màu. Không cách nào kéo dài được tới $9$ (@fig:prc-vdw).

::: figure fig:prc-vdw {fig=n16-prc-vdw width=0.85}
Ba cách tô màu $1, \dots, 8$ không có ba màu bằng nhau lập thành cấp số cộng. Tại vị trí $9$, màu R hoàn thành cấp số cộng của các cung phía trên, và màu B hoàn thành cấp số cộng của các cung phía dưới.
:::

::: pitfall pit:prc-vdw (Dài, nhưng không vô hạn)
Định lý cho các cấp số cộng có độ dài hữu hạn tùy ý, chứ không cho một cấp số cộng vô hạn. Tô các khối $[2^m, 2^{m+1})$ màu đỏ với $m$ chẵn và màu xanh với $m$ lẻ. Một cấp số cộng với công sai $n$ gặp mỗi khối dài, nên nó có cả hai màu.
:::

Chứng minh không cho cận nào của $W(r, k)$. @exr:prc-gallai mở rộng nó cho nhiều ánh xạ giao hoán với nhau, và cho các hình mẫu trong mặt phẳng.

::: check chk:prc-vdw
1. Cho $T$ là phép quay của đường tròn theo $\alpha$. Những $n$ nào thỏa mãn @eq:prc-multiple, và với những điểm $x$ nào?
2. Tìm $W(r, 2)$ và $W(1, k)$.
:::
