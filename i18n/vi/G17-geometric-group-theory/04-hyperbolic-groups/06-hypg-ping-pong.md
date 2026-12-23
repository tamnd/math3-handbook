---
title: "Bóng bàn"
source: content/G17-geometric-group-theory/04-hyperbolic-groups/06-hypg-ping-pong.md
source_hash: "b2006b1d"
translator: agent
reviewed_by: ""
---

Để chứng minh rằng hai phần tử $a, b$ là một cơ sở của một nhóm tự do, ta phải xét từng từ rút gọn theo $a$ và $b$. Bổ đề sau đây làm việc đó chỉ với một tác động và hai tập hợp. Hai phần tử ném một điểm từ tập này sang tập kia, như một quả bóng giữa hai người chơi.

::: lemma lem:hypg-ping-pong (Bổ đề bóng bàn)
Cho một nhóm tác động lên một tập hợp $X$, và cho $a, b$ là hai phần tử của nhóm. Cho $A, B \subseteq X$ là hai tập rời nhau và khác rỗng, với
$$ a^n(B) \subseteq A \quad \text{và} \quad b^n(A) \subseteq B \qquad \text{với mọi } n \neq 0 . $$
Khi đó $a$ và $b$ là một cơ sở của một nhóm tự do hạng $2$.
:::

Đây là **bổ đề bóng bàn** cho hai phần tử.

::: proof
Cho $w$ là một từ rút gọn khác rỗng theo $a, b$. Ta chứng tỏ rằng $w \neq 1$. Trước hết, giả sử $w = a^{n_1}b^{n_2}a^{n_3} \cdots a^{n_k}$ bắt đầu và kết thúc bằng một lũy thừa của $a$, với mọi $n_i \neq 0$. Lũy thừa cuối cùng ánh xạ $B$ vào $A$, lũy thừa đứng trước nó ánh xạ tập này vào $B$, và cứ thế tiếp tục. Vậy $w(B) \subseteq A$, và $w \neq 1$. Nếu $w$ có dạng khác, lấy $n$ lớn hơn giá trị tuyệt đối của mọi số mũ trong $w$. Khi đó $a^nwa^{-n}$ có dạng thứ nhất, nên nó khác $1$, và $w \neq 1$.
:::

::: example ex:hypg-sanov (Hai ma trận)
Các ma trận $a = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ và $b = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$ sinh ra một nhóm tự do hạng $2$. Chúng tác động lên $\mathbb{R}^2$ bởi $a^n(x, y) = (x + 2ny, y)$ và $b^n(x, y) = (x, y + 2nx)$. Cho $A$ là tập mọi $(x, y)$ với $|x| > |y|$, và $B$ là tập các điểm với $|x| < |y|$. Với $(x, y) \in B$ và $n \neq 0$, ta có $|x + 2ny| \geq 2|y| - |x| > |y|$, nên $a^n(B) \subseteq A$. Tương tự, $b^n(A) \subseteq B$. Trên $\mathbb{H}^2$, hai ma trận tác động bởi $z \mapsto z + 2$ và $z \mapsto \frac{z}{2z + 1}$ (@fig:hypg-pingpong).
:::

::: figure fig:hypg-pingpong {fig=g17-hypg-pingpong width=0.62}
Các phép dời hình $a$ và $b$ của @ex:hypg-sanov trong đĩa. Bốn nửa đĩa tiếp xúc nhau tại bốn điểm lý tưởng $-1, 0, 1, \infty$. Phép $a$ ánh xạ phần ngoài của $A_-$ lên $A_+$, và $b$ ánh xạ phần ngoài của $B_-$ lên $B_+$. Phần nằm giữa bốn nửa đĩa được mỗi $a^n$ với $n \neq 0$ ánh xạ vào $A_- \cup A_+$, và được mỗi $b^n$ như vậy ánh xạ vào $B_- \cup B_+$.
:::

::: pitfall
Giả thiết phải đúng với mọi $n \neq 0$, nên $a$ và $b$ có cấp vô hạn. Với các phần tử cấp hữu hạn, ta có thể đòi hỏi điều đó cho mọi $a^n \neq 1$ và $b^n \neq 1$. Khi đó ta được tích tự do của $\langle a \rangle$ và $\langle b \rangle$, nếu ít nhất một trong hai cấp không nhỏ hơn $3$. Với hai phần tử cấp $2$ thì điều này sai. Cho cả $a$ và $b$ là phép đổi chỗ hai điểm $1$ và $2$, với $A = \{ 1 \}$ và $B = \{ 2 \}$. Các bao hàm thức đều đúng, nhưng $ab = 1$.
:::

## Các nhóm con tự do của các nhóm hyperbolic

::: theorem thm:hypg-free-subgroup (Các nhóm con tự do)
Cho $G$ là một nhóm hyperbolic, cho $g \in G$ có cấp vô hạn, cho $x \in G$ với $x \notin E(g)$, và đặt $h = xgx^{-1}$. Khi đó $g^N$ và $h^N$ là một cơ sở của một nhóm tự do hạng $2$ với mọi $N$ đủ lớn. Vậy một nhóm hyperbolic hoặc hữu hạn, hoặc có một nhóm con chỉ số hữu hạn đẳng cấu với $\mathbb{Z}$, hoặc chứa một nhóm tự do hạng $2$.
:::

::: proof
Cố định $\delta$, và cho $R$ là số trong @thm:hypg-morse cho các đường tựa trắc địa $s \mapsto g^{\lfloor s \rfloor}$ và $s \mapsto h^{\lfloor s \rfloor}$.

*Các số $(g^i \mid h^j)_1$ với $i, j \neq 0$ bị chặn.* Giả sử không phải vậy. Khi đó chúng không bị chặn với một cách chọn dấu cố định nào đó của $i$ và $j$. Ta giả sử cả hai đều dương, vì các trường hợp khác cũng tương tự. Cho $l \geq 0$. Chọn $i, j > 0$ sao cho $(g^i \mid h^j)_1$ lớn hơn $|h^{j'}|$ với mọi $j' \leq l$ và lớn hơn $2|x| + |g^l| + R + 2\delta$. Khi đó $j > l$, vì $(g^i \mid h^j)_1 \leq |h^j|$. Đường tựa trắc địa $x, xg, \dots, xg^j$ đi qua $xg^l$, nên có một điểm $u \in [x, xg^j]$ cách $xg^l$ không quá $R$. Trong tứ giác $1, x, xg^j, h^j$, hai cạnh có độ dài $|x|$, vì $h^j = xg^jx^{-1}$. Vậy $u$ cách một điểm $u' \in [1, h^j]$ nào đó không quá $|x| + 2\delta$. Bây giờ ta có $|u'| \leq |x| + 2\delta + R + |xg^l| < (g^i \mid h^j)_1$. Theo @lem:hypg-product, $u'$ cách một điểm của $[1, g^i]$ không quá $4\delta$, và điểm này cách một lũy thừa của $g$ không quá $R$. Vậy $xg^l$ cách $\langle g \rangle$ không quá $T_0 = 2R + |x| + 6\delta$.

Do đó với mỗi $l \geq 0$ có một số nguyên $a_l$ và một phần tử $b_l \in B(T_0)$ với $xg^l = g^{a_l}b_l$. Vì hình cầu này hữu hạn, $b_l = b_{l'}$ với các số $l < l'$ nào đó. Khi đó $xg^{l' - l}x^{-1} = (xg^{l'})(xg^l)^{-1} = g^{a_{l'} - a_l}$. Phần tử này khác $1$, vì $g$ có cấp vô hạn. Vậy $x \in E(g)$, mâu thuẫn.

*Nhóm tự do.* Cho $m \geq R$ là một cận của mọi $(g^i \mid h^j)_1$ với $i, j \neq 0$. Với $i > 0$, điểm $1$ cách mỗi đường trắc địa từ $g^{-i}$ đến $g^i$ không quá $R$. Vậy $(g^{-i} \mid g^i)_1 \leq R \leq m$ theo @lem:hypg-product, và điều tương tự đúng với $h$. Theo phần 1 của @thm:hypg-centralizer, $|g^N|$ và $|h^N|$ lớn hơn $2m + 6\delta$ với mọi $N$ đủ lớn. Cho $w = s_1s_2 \cdots s_n$ với $n \geq 1$ là một từ rút gọn theo $g^N$ và $h^N$, trong đó mỗi $s_i$ là một trong hai phần tử này hoặc nghịch đảo của một trong hai. Các điểm $x_i = s_1 \cdots s_i$ thỏa mãn
$$ (x_{i-1} \mid x_{i+1})_{x_i} = (s_i^{-1} \mid s_{i+1})_1 \leq m , $$
vì $s_{i+1} \neq s_i^{-1}$. Theo @lem:hypg-broken với $\eta = 3\delta$, ta có $x_n \neq x_0$, nên $w \neq 1$.

*Ba trường hợp.* Nếu $G$ vô hạn, lấy $g$ từ @prop:hypg-infinite-order. Nếu $E(g) = G$, thì $\langle g \rangle$ có chỉ số hữu hạn trong $G$ (@thm:hypg-centralizer). Nếu không, có một phần tử $x$ như trên.
:::

Các lũy thừa của $g$ ở gần một đường trắc địa hai phía, và các lũy thừa của $h$ cũng vậy. Điều kiện $x \notin E(g)$ nói rằng hai đường này chỉ ở gần nhau trên một phần bị chặn (@fig:hypg-axes).

::: figure fig:hypg-axes {fig=g17-hypg-axes width=0.62}
Hai phép dời hình của nhóm hình tám cạnh và các trục của chúng trong đĩa. Mỗi phép dời hình dịch chuyển trục của nó dọc theo chính trục đó. Hai trục kết thúc tại bốn điểm khác nhau. Hai đĩa tô màu ở hai đầu của trục của $u$ cho thấy mỗi $u^n$ với $n \neq 0$ ánh xạ phần còn lại của đĩa vào đâu.
:::

::: check chk:hypg-ping-pong
1. Các ma trận $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ và $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ có sinh ra một nhóm tự do hạng $2$ không? Hãy tính $ab^{-1}a$ và các lũy thừa của nó.
2. Trường hợp nào trong ba trường hợp của @thm:hypg-free-subgroup đúng với $\mathbb{Z}/2 * \mathbb{Z}/2$, và trường hợp nào đúng với $\pi_1(M_2)$?
:::
