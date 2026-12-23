---
title: "Lời giải"
source: content/G17-geometric-group-theory/04-hyperbolic-groups/solutions.md
source_hash: "82bdc083"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hypg-opening
1. Ở đây $\sin\theta = \frac45$, nên $\sinh s = \frac{1 - 3/5}{4/5} = \frac12$ và $s = \operatorname{arsinh} \frac12 = 0.4812$.
2. Một cạnh cách hai cạnh kia không quá $0.05$. Điểm giữa của cạnh dài có khoảng cách này. Trong mọi không gian, các điểm của một tam giác nhỏ đều gần nhau, vì đường kính nhỏ. Một điều kiện về các tam giác chỉ nói lên điều gì đó nếu một cận đúng cho mọi kích thước.
:::

::: answer chk:hypg-slim
1. Với $(n, 0)$ và $(0, n)$, khoảng cách là $2n$, và tích là $\frac12(n + n - 2n) = 0$. Với $(n, n)$ và $(n, 0)$, khoảng cách là $n$, và tích là $\frac12(2n + n - n) = n$.
2. Hai cặp cạnh đối, mỗi cặp cho $n + n = 2n$, và hai đường chéo cho $2n + 2n = 4n$. Tổng lớn nhất trừ tổng lớn thứ hai là $2n$, nên $\eta \geq n$.
3. Đường tròn có độ dài $1$ bị chặn, nên nó là hyperbolic. Các đường tròn được nối với nhau thì không. Đường tròn có độ dài $n$ có hai đường trắc địa với độ dài $\frac n2$ giữa hai điểm đối nhau, và điểm giữa của đường này cách đường kia một khoảng $\frac n4$. Đây là một tam giác có một cạnh dài $0$.
:::

::: answer chk:hypg-morse
1. Nó nói rằng $D \leq \frac12$. Thật ra $D = 0$: trong một cây, một đường đi từ $p$ đến $q$ đi qua mỗi điểm của $[p, q]$. Số $\frac12$ đến từ bước đầu của phép quy nạp trong @lem:hypg-exponential.
2. Với $\delta = 0$, mọi $k > 0$ đều được phép, và phần 3 cho $d(c(s), c(t)) = |s - t|$. Vậy trong một cây, nếu một đường đi là đường trắc địa ở lân cận mỗi điểm, thì nó là một đường trắc địa.
3. Với đường tròn này, không $\delta$ nào nhỏ hơn $\frac14$ dùng được, nên định lý cần $k > 2$. Đường đi này chỉ là một đường trắc địa $k$-địa phương khi $k \leq \frac12$. Kết luận của định lý sai với nó, vì nó khép kín.
:::

::: answer chk:hypg-dehn
1. Không. Từ $w = a^2b^2a^{-2}b^{-2}$ bằng $1$ trong $\mathbb{Z}^2$. Các từ của $R^{\pm}$ có $4$ chữ cái, nên $u$ phải có ít nhất $3$ chữ cái. Mỗi đoạn gồm $3$ chữ cái của $w$ chứa $aa$, $bb$, $a^{-1}a^{-1}$ hoặc $b^{-1}b^{-1}$, và không từ nào của $R^{\pm}$ chứa một đoạn như vậy.
2. Chỉ các từ trở thành từ rỗng khi ta xóa các đoạn $ss^{-1}$ và $s^{-1}s$. Theo @lem:hypg-surface-dehn, một từ rút gọn khác rỗng và bằng $1$ có ít nhất $6$ chữ cái.
3. Điều kiện nói về mọi từ rút gọn bằng $1$ trong $G$. Phép chứng minh viết mỗi từ như vậy thành một tích các liên hợp của các từ của $R^{\pm}$. Vậy hạt nhân của $F(S) \to G$ là bao đóng chuẩn tắc của $R$.
:::

::: answer chk:hypg-subgroups
1. Cho $v$ là từ rút gọn ở giữa. Nó khác rỗng, và chữ cái đầu tiên của nó không phải là nghịch đảo của chữ cái cuối cùng. Vậy phần đầu chung của $u = xvx^{-1}$ và $u^{-1} = xv^{-1}x^{-1}$ đúng bằng $x$. Do đó $(u \mid u^{-1})_1 = |x|$, và $|u| = 2|x| + |v| > 2|x|$.
2. Ta có $E(a^2) = \langle a \rangle$. Nhóm $E(a^2)$ chứa $a$, và nó tự do, vì nó là một nhóm con của một nhóm tự do. Vì $\langle a^2 \rangle$ có chỉ số hữu hạn trong nó, hạng của nó là $1$. Vậy nó là $\langle c \rangle$ với $a = c^k$. Trong $\mathbb{Z}^2$, là thương của $F(a, b)$ theo các hoán tử, phần tử $a$ không phải là bội của một phần tử khác. Vậy $k = \pm 1$.
3. Hai ánh xạ giao hoán khi và chỉ khi $(2^k - 1)e = (2^l - 1)d$. Một nhóm con $\mathbb{Z}^2$ mà trong đó mọi $k$ bằng $0$ sẽ nằm trong $\mathbb{Z}[\frac12]$. Điều này không thể xảy ra, vì trong nhóm sau, hai phần tử bất kỳ có một bội chung khác $0$, trừ khi một trong hai phần tử là $0$. Nếu một ánh xạ nào đó có $k \neq 0$, thì nó có đúng một điểm cố định $u_0$. Mỗi ánh xạ giao hoán với nó cũng cố định $u_0$, nên được xác định bởi số $l$ của nó. Vậy nhóm con này đẳng cấu với một nhóm con của $\mathbb{Z}$.
:::

::: answer chk:hypg-ping-pong
1. Không. Ta có $ab^{-1}a = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$. Bình phương của nó là $-1$ và lũy thừa bậc bốn của nó là $1$. Một nhóm tự do không có phần tử nào như vậy.
2. Trong $\mathbb{Z}/2 * \mathbb{Z}/2 = \langle s, u \rangle$, phần tử $su$ sinh ra một nhóm con $\mathbb{Z}$ chỉ số $2$. Nhóm $\pi_1(M_2)$ có thương $\mathbb{Z}^4$ theo các hoán tử của nó. Một nhóm có một nhóm con cyclic chỉ số hữu hạn không có thương $\mathbb{Z}^2$. Vậy trường hợp thứ ba đúng, và $\pi_1(M_2)$ chứa một nhóm tự do hạng $2$.
:::

::: answer chk:hypg-boundary
1. Một không gian bị chặn không có tia nào, nên biên của nó rỗng. Nhóm $\mathbb{Z} \times \mathbb{Z}/2$ tựa đẳng cự với một đường thẳng, nên biên của nó có hai điểm.
2. Hai tia khác nhau từ $0$ rời xa nhau, nên tập này là đường tròn các hướng. Không có tia trắc địa nào luôn ở khoảng cách bị chặn đến đường xoắn ốc, vì hướng của đường xoắn ốc không bao giờ ổn định. Hệ quả cần một không gian hyperbolic, và mặt phẳng không phải là không gian như vậy.
3. Phần đầu chung là $ab$. Vậy khoảng cách là $0$ khi $t \leq 2$ và là $2(t - 2)$ khi $t \geq 2$.
:::

::: answer chk:hypg-common
1. Phức $P_1(\mathbb{Z})$ là đường thẳng, với một cạnh giữa $n$ và $n + 1$. Các đơn hình lớn nhất của $P_r(\mathbb{Z})$ là $\{ n, n + 1, \dots, n + r \}$, nên số chiều là $r$.
2. Mô hình chọn $3^5 = 243$ từ quan hệ. Có $4 \cdot 3^9 = 78{,}732$ từ rút gọn có độ dài $10$.
:::

::: answer chk:hypg-computing
1. Đáp số là $\binom{65}{4} = 677{,}040$.
2. Cả bốn điểm. Các tổng là $2$, $2$ và $4$, và một nửa của hiệu là $1$.
3. Hàm trả về chính từ đó và số $0$. Không có đoạn nào có $5$ chữ cái, và từ này rút gọn. Vậy $aca^{-1}c^{-1} \neq 1$, và $a$ và $c$ không giao hoán.
:::

## Bài tập

::: solution exr:hypg-cycle
Hai điểm của đường tròn có khoảng cách không quá $3$. Cho $p$ nằm trên cạnh $[x, y]$ của một tam giác. Khi đó $d(p, x) + d(p, y) = d(x, y) \leq 3$, nên $p$ cách $x$ hoặc $y$ không quá $\frac32$. Hai điểm này nằm trên các cạnh kia. Vậy $\delta = \frac32$ là đủ.

Bây giờ cho $x = 0$ và $y = z = 3$. Lấy một nửa của đường tròn làm $[x, y]$, nửa kia làm $[z, x]$, và điểm $3$ làm $[y, z]$. Điểm giữa của $[x, y]$ cách hai đầu của cạnh này một khoảng $\frac32$, và mọi điểm khác của nửa kia ở xa hơn. Vậy không thể có $\delta$ nào nhỏ hơn.
:::

::: solution exr:hypg-three-words
Phần đầu chung của $abba^{-1}$ và $aba$ là $ab$, nên $(g \mid h)_1 = 2$. Từ $k$ bắt đầu bằng $b$, nên $(h \mid k)_1 = (g \mid k)_1 = 0$. Các tích tại hai đỉnh $1$ và $g$ có tổng là $|g| = 4$, nên $(1 \mid h)_g = 2$.

Theo định nghĩa, $g^{-1}h = ab^{-2}a^{-1}aba = ab^{-1}a$ có độ dài $3$. Vậy $(g \mid h)_1 = \frac12(4 + 3 - 3) = 2$ và $(1 \mid h)_g = \frac12(4 + 3 - 3) = 2$.
:::

::: solution exr:hypg-two-words
Các chữ cái từ $2$ đến $9$ của từ thứ nhất là $b^{-1}cdc^{-1}d^{-1}aba^{-1}$. Đây là một hoán vị vòng quanh của $aba^{-1}b^{-1}cdc^{-1}d^{-1}$: hãy bắt đầu từ chữ cái thứ tư của từ này. Ta xóa đoạn đó và được $dd^{-1}$, rồi được từ rỗng. Vậy từ thứ nhất là $1$.

Trong từ thứ hai, các chữ cái từ $1$ đến $7$ là $aba^{-1}b^{-1}cdc^{-1}$. Phần còn lại của từ quan hệ là $d^{-1}$, nên đoạn này bằng $d$. Ta được $d\,d\,c^{-1}d^{-1}$. Từ này rút gọn và chỉ có $4$ chữ cái, nên nó không có đoạn nào gồm $6$ chữ cái của một từ quan hệ. Theo @lem:hypg-surface-dehn, từ thứ hai khác $1$.
:::

::: solution exr:hypg-four-groups
Nhóm $\mathbb{Z}$ tự do, nên nó là nhóm hyperbolic. Nhóm $\mathbb{Z} \times \mathbb{Z}/2$ có nhóm con $\mathbb{Z}$ chỉ số $2$. Phép nhúng chính tắc là một tựa đẳng cự (@prop:qiso-first), nên nhóm này là nhóm hyperbolic theo @cor:hypg-invariant. Nhóm $\mathbb{Z}^2$ không phải là nhóm hyperbolic theo @ex:hypg-lattice. Nếu $x$ là một phần tử của một cơ sở của $F_2$ và $z$ sinh ra $\mathbb{Z}$, thì $\langle x, z \rangle \cong \mathbb{Z}^2$ là một nhóm con của $F_2 \times \mathbb{Z}$. Theo @cor:hypg-no-plane, nhóm này không phải là nhóm hyperbolic.
:::

::: solution exr:hypg-tree-morse
Nếu $p$ thuộc ảnh của $\gamma$, thì không có gì phải chứng minh. Nếu không, $T \setminus \{ p \}$ không liên thông, và $\gamma(a)$ và $\gamma(b)$ nằm trong hai thành phần khác nhau, vì đường trắc địa duy nhất giữa chúng đi qua $p$. Cho $U$ là thành phần chứa $\gamma(a)$, và cho $s$ là cận trên đúng của mọi $t$ với $\gamma(t) \in U$. Cho $\epsilon > 0$. Khi đó có các số $t \leq s \leq t'$ với $t' - t \leq \frac{\epsilon}{L}$, $\gamma(t) \in U$ và $\gamma(t') \notin U$. Nếu $\gamma(s) \in U$, lấy $t = s$ và $t'$ lớn hơn một chút. Nếu không, lấy $t' = s$ và $t$ nhỏ hơn một chút. Đường trắc địa từ $\gamma(t)$ đến $\gamma(t')$ đi qua $p$, nên ta có
$$ d(\gamma(t), p) + d(p, \gamma(t')) = d(\gamma(t), \gamma(t')) \leq L(t' - t) + C \leq C + \epsilon . $$
Một trong hai số ở vế trái không quá $\frac12(C + \epsilon)$.

*Ví dụ.* Cho $C > 0$ và $T = \mathbb{R}$. Cho $\gamma \colon [0, C] \to T$ bằng $0$ trên $[0, \frac C2)$ và bằng $C$ trên $[\frac C2, C]$. Mọi khoảng cách trong $[0, C]$ và trong ảnh đều nằm giữa $0$ và $C$, nên $\gamma$ là một đường tựa trắc địa với các hằng số $(1, C)$. Điểm $p = \frac C2$ cách ảnh một khoảng $\frac C2$.
:::

::: solution exr:hypg-finite-index
Cho $H$ là một nhóm con chỉ số hữu hạn. Theo @prop:qiso-first, $H$ hữu hạn sinh và phép nhúng chính tắc $H \to G$ là một tựa đẳng cự. Một đồ thị Cayley tựa đẳng cự với nhóm của nó mang mêtric từ. Vậy các đồ thị Cayley của $H$ và $G$ là hai không gian trắc địa tựa đẳng cự với nhau. Theo @cor:hypg-invariant, đồ thị này là hyperbolic khi và chỉ khi đồ thị kia là hyperbolic. Theo @prop:qiso-first, phép chiếu $G \to G/N$ cũng là một tựa đẳng cự, và cùng chứng minh đó dùng được.
:::

::: solution exr:hypg-bs
Hai ánh xạ này thỏa mãn hệ thức, vì $\frac nm \bigl( \frac mn u + m \bigr) = u + n$. Vậy $BS(m, n)$ tác động lên $\mathbb{R}$, và $a^k$ tác động bởi $u \mapsto u + k$. Do đó $a$ có cấp vô hạn. Giả sử $BS(m, n)$ là một nhóm con của một nhóm hyperbolic.

Nếu $m \neq n$, thì $ta^mt^{-1} = a^n$ mâu thuẫn với phần 3 của @thm:hypg-centralizer.

Nếu $m = n$, thì $a^m$ và $t$ giao hoán. Ngoài ra, phép đặt $a \mapsto (1, 0)$ và $t \mapsto (0, 1)$ tương thích với hệ thức, nên nó xác định một đồng cấu $BS(m, m) \to \mathbb{Z}^2$. Đồng cấu này đưa $a^{mi}t^j$ đến $(mi, j)$. Vậy $a^{mi}t^j = 1$ chỉ khi $i = j = 0$, và $\langle a^m, t \rangle \cong \mathbb{Z}^2$. Điều này mâu thuẫn với @cor:hypg-no-plane.
:::

::: solution exr:hypg-index
Ở đây $a^n(x, y) = (x + 3ny, y)$ và $b^n(x, y) = (x, y + 3nx)$. Cho $A$ là tập với $|x| > 1.4|y|$ và $B$ là tập với $|y| > 1.4|x|$. Hai tập này rời nhau. Giả sử $(x, y) \neq (0, 0)$ không thuộc $A$, và $n \neq 0$. Khi đó $y \neq 0$ và $|x + 3ny| \geq 3|y| - 1.4|y| > 1.4|y|$, nên $a^n(x, y) \in A$. Tương tự, $b^n$ với $n \neq 0$ ánh xạ mỗi vectơ $\neq 0$ nằm ngoài $B$ vào $B$. Nói riêng, bổ đề bóng bàn áp dụng được, và $a$ và $b$ là một cơ sở của một nhóm tự do $F$.

Chỉ số là vô hạn. Cho $C$ là tập các vectơ $\neq 0$ nằm ngoài $A \cup B$. Cho $w \neq 1$ là một từ rút gọn theo $a$ và $b$. Lũy thừa cuối cùng của nó ánh xạ $C$ vào $A$ hoặc $B$, và mỗi lũy thừa đứng trước ánh xạ tập vừa đạt được vào tập kia. Vậy $w(C) \subseteq A \cup B$, và $w(C)$ rời với $C$. Với $n \geq 3$, vectơ $v_n = (n, n + 1)$ thuộc $C$, vì $\frac{n+1}{n} \leq \frac43 < 1.4$. Vậy $w(v_n) \neq v_m$ với mọi $w \in F \setminus \{ 1 \}$ và mọi $m, n \geq 3$.

Ma trận $g_n = \begin{pmatrix} n & -1 \\ n + 1 & -1 \end{pmatrix}$ có định thức $1$ và ánh xạ $(1, 0)$ đến $v_n$. Nếu chỉ số hữu hạn, thì hai trong các ma trận này nằm trong cùng một lớp kề, nên $g_m = wg_n$ với $w \in F$ và $m \neq n$. Khi đó $w(v_n) = v_m \neq v_n$, nên $w \neq 1$, mâu thuẫn.
:::

::: solution exr:hypg-fixed-points
Theo @thm:hypg-centralizer, ánh xạ $s \mapsto g^{\lfloor s \rfloor}$ là một đường tựa trắc địa trên $\mathbb{R}$. Cho $R$ là số trong @thm:hypg-morse cho nó. Theo @cor:hypg-rays, có hai tia $c_+$ và $c_-$ từ $1$ sao cho mỗi điểm của $c_{\pm}$ cách một $g^{\pm n}$ nào đó với $n \geq 0$ không quá $R + 1$, và ngược lại. Cho $\xi_+$ và $\xi_-$ là các lớp của chúng.

*Hai lớp này khác nhau.* Giả sử $c_+$ và $c_-$ tương đương. Khi đó chúng cách nhau không quá $4\delta$, theo @lem:hypg-rays. Vậy mỗi $g^n$ với $n \geq 0$ cách một $g^{-k}$ nào đó với $k \geq 0$ không quá $2R + 2 + 4\delta$, và $|g^{n + k}|$ bị chặn với mọi $n$. Điều này mâu thuẫn với phần 1 của @thm:hypg-centralizer.

*Hai lớp này được cố định.* Mỗi điểm của $c_+$ cách một $g^n$ nào đó không quá $R + 1$. Vậy điểm tương ứng của $gc_+$ cách $g^{n+1}$ không quá $R + 1$, và phần tử này cách $g^n$ một khoảng $|g|$. Vậy $d(gc_+(t), c_+(t)) \leq 2R + 2 + |g|$ với mọi $t$. Điều tương tự đúng với $c_-$.

*Không có lớp thứ ba.* Cho $\xi$ là một điểm cố định với $\xi \neq \xi_{\pm}$, và cho $r$ là một tia từ $1$ trong lớp $\xi$. Ta khẳng định rằng các số $(r(s) \mid g^N)_1$ với $s \geq 0$ và $N \in \mathbb{Z}$ bị chặn. Nếu không, chúng không bị chặn với các $N$ có cùng một dấu, chẳng hạn với $N > 0$. Với mỗi $t \geq 0$, chọn $s$ và $N$ sao cho tích này ít nhất là $t$. Theo @lem:hypg-product, $r(t)$ cách một điểm của $[1, g^N]$ không quá $4\delta$. Điểm này cách một lũy thừa $g^n$ với $n \geq 0$ không quá $R$, và lũy thừa đó cách một điểm của $c_+$ không quá $R + 1$. Cận này không phụ thuộc vào $t$. Theo @lem:hypg-rays, $r$ và $c_+$ tương đương, nên $\xi = \xi_+$, mâu thuẫn.

Cho $m$ là một cận của các tích này, đặt $\eta = 3\delta$, và cố định $N$ với $|g^N| > 2m + 2\eta$. Cho $s > 2m + 2\eta$. Ta áp dụng @lem:hypg-broken cho các điểm $r(s)$, $1$, $g^N$, $g^Nr(s)$. Tích tại $1$ là $(r(s) \mid g^N)_1 \leq m$. Tích tại $g^N$ là $(1 \mid g^Nr(s))_{g^N} = (g^{-N} \mid r(s))_1 \leq m$. Vậy ta có
$$ d(r(s), g^Nr(s)) \geq 2s + |g^N| - 4(m + \eta) . $$
Đại lượng này dần tới $\infty$ khi $s \to \infty$. Nhưng $g^N\xi = \xi$, nên các tia $r$ và $g^Nr$ tương đương, và khoảng cách này bị chặn. Đó là một mâu thuẫn.
:::

::: solution exr:hypg-free-product
Đặt $G = A * B$ với tập phần tử sinh $S$ gồm mọi phần tử $\neq 1$ của $A$ và $B$. Ta dùng đồ thị Cayley đơn (Mục 1.3), với một cạnh giữa hai đỉnh kề nhau. Các khoảng cách giữa các phần tử không đổi, nên nó tựa đẳng cự với đồ thị Cayley và có cùng một biên. Mỗi $g \in G$ viết được theo đúng một cách thành một tích $s_1s_2 \cdots s_n$ của các phần tử của $S$ lần lượt thuộc $A$ và $B$ xen kẽ nhau, và $|g| = n$.

*$G$ là nhóm hyperbolic.* Với $g, h \in G$, cho $p$ là số nhân tử trong phần đầu chung dài nhất. Trong $g^{-1}h$, các nhân tử này triệt tiêu nhau. Hai nhân tử tiếp theo thuộc hai nhóm khác nhau, hoặc một trong hai không có. Khả năng còn lại là cả hai thuộc cùng một nhóm và cho một nhân tử của $g^{-1}h$. Vậy $|g^{-1}h|$ là $|g| + |h| - 2p$ hoặc $|g| + |h| - 2p - 1$, và $(g \mid h)_1$ là $p$ hoặc $p + \frac12$. Giả sử $g, h$ có một phần đầu chung gồm $p$ nhân tử và $h, k$ có một phần đầu chung gồm $q$ nhân tử. Khi đó $g, k$ có một phần đầu chung gồm $\min(p, q)$ nhân tử. Vậy @eq:hypg-four-points đúng tại $1$ với $\eta = \frac12$ cho mọi phần tử của $G$, và nhờ phép nhân bên trái, nó đúng tại mỗi phần tử. Mỗi điểm của đồ thị Cayley cách một phần tử nào đó không quá $\frac12$. Nếu ta dời các điểm một khoảng không quá $\frac12$, thì mỗi khoảng cách thay đổi không quá $1$ và mỗi tích thay đổi không quá $\frac32$. Vậy @eq:hypg-four-points đúng trong đồ thị Cayley với $\eta = \frac12 + 3$. Theo @prop:hypg-four-points, đồ thị này là hyperbolic.

*Các tia.* Một tia $c$ từ $1$ đi qua các phần tử $c(n)$ với $|c(n)| = n$. Vậy $c$ cũng chính là một dãy vô hạn $s_1, s_2, \dots$ trong $S$ với các phần tử của $A$ và $B$ xen kẽ nhau. Nếu hai dãy trùng nhau ở đúng $p$ số hạng đầu, thì khoảng cách giữa $c(n)$ và $c'(n)$ ít nhất là $2n - 2p - 1$, nên hai tia không tương đương. Vậy $\pi \colon \mathcal{R}_1 \to \partial G$ là một song ánh liên tục từ một không gian compact đến một không gian Hausdorff, và nó là một phép đồng phôi (@thm:tcpt-homeomorphism). Trong $\mathcal{R}_1$, các dãy hội tụ khi và chỉ khi mỗi số hạng không đổi sau một thời điểm nào đó.

*Tập Cantor.* Đặt $q = (|A| - 1)(|B| - 1)$. Theo giả thiết, $q \geq 2$. Trong một dãy bắt đầu bằng một phần tử của $A$, ta lấy các số hạng theo từng cặp. Số cặp có thể có là $q$, và mỗi dãy các cặp đều xuất hiện. Mã hóa các cặp bằng $0, 10, 110, \dots, 1 \cdots 10, 1 \cdots 11$. Như trong @ex:hypg-boundaries, điều này cho một phép đồng phôi đến $\{ 0, 1 \}^{\mathbb{N}}$. Điều tương tự đúng với các dãy bắt đầu bằng một phần tử của $B$. Viết thêm một chữ số $0$ hoặc $1$ ở đầu để phân biệt hai trường hợp. Vậy $\partial G \cong \{ 0, 1 \}^{\mathbb{N}}$, và đây là một tập Cantor (@thm:tych-cantor-cube).
:::

::: solution exr:hypg-conjugacy
Cho $x$ là một phần tử ngắn nhất với $u = x^{-1}vx$, đặt $n = |x|$ và $M = \max(|u|, |v|)$. Cho $t \mapsto x(t)$ là một đường trắc địa từ $1$ đến $x$. Khi đó $t \mapsto vx(t)$ là một đường trắc địa từ $v$ đến $vx = xu$.

*Hai đường trắc địa ở gần nhau.* Ta chứng minh $d(x(t), vx(t)) \leq c$ với $0 \leq t \leq n$. Trong tứ giác $1, x, xu, v$, điểm $x(t)$ cách một điểm $w$ trên một cạnh khác không quá $2\delta$.

- Cho $w = vx(t')$. Vì $|x(t)| = t$ và hai số $|vx(t')|$ và $t'$ khác nhau không quá $|v|$, ta có $|t - t'| \leq |v| + 2\delta$. Vậy $d(x(t), vx(t)) \leq 2\delta + |v| + 2\delta \leq c$.
- Cho $w \in [1, v]$. Khi đó $t \leq |v| + 2\delta$, và $d(x(t), vx(t)) \leq t + |v| + t \leq 3|v| + 4\delta \leq c$.
- Cho $w \in [x, xu]$. Khi đó $n - t \leq |u| + 2\delta$, và tương tự, khoảng cách không quá $2(n - t) + |u| \leq c$.

*Phép đếm.* Với $t = 0, 1, \dots, n$, các phần tử $x(t)^{-1}vx(t)$ nằm trong $B(c)$. Giả sử hai trong các phần tử đó bằng nhau, ứng với $y = x(t)$ và $z = x(t')$, trong đó $t < t'$. Khi đó $x' = yz^{-1}x$ thỏa mãn
$$ x'^{-1}vx' = x^{-1}z(y^{-1}vy)z^{-1}x = x^{-1}z(z^{-1}vz)z^{-1}x = u , $$
và $|x'| \leq t + (n - t') < n$, mâu thuẫn. Vậy $n + 1$ không quá số phần tử của $B(c)$.

*Thuật toán.* Nhóm, số $\delta$ và một phép trình bày Dehn được cố định. Cho hai từ, và cho $M$ là số chữ cái của từ dài hơn. Hình cầu $B(4\delta + 3M)$ có không quá $N = \sum_{i \leq 4\delta + 3M} (2|S|)^i$ phần tử. Với mỗi từ $x$ có không quá $N$ chữ cái, dùng @alg:hypg-dehn-algorithm để thử xem $x^{-1}vxu^{-1} = 1$ hay không. Nếu không $x$ nào thỏa mãn, thì hai phần tử không liên hợp với nhau. Nếu $u$ và $v$ không phải là các từ ngắn nhất của các phần tử của chúng, thì cận này vẫn đúng, vì $M$ chỉ lớn thêm.
:::

::: solution exr:hypg-cone-types
1. Cho $T(g)$ là tập mọi $h \in B(k)$ với $|gh| < |g|$, và giả sử $T(g) = T(g')$. Ta chứng minh bằng quy nạp theo $|h|$: nếu $h$ thuộc kiểu nón của $g$, thì nó thuộc kiểu nón của $g'$. Khi đó hai kiểu nón bằng nhau, do tính đối xứng. Với $h = 1$ điều này đúng. Cho $h = h_1s$ với $|h_1| = |h| - 1$ và $s \in S^{\pm1}$. Từ $|gh| = |g| + |h|$ ta được $|gh_1| = |g| + |h_1|$. Vậy theo giả thiết quy nạp, $|g'h_1| = |g'| + |h_1|$. Giả sử $h$ không thuộc kiểu nón của $g'$. Khi đó $|g'h| \leq |g'| + |h| - 1$, và $|g'h| \geq |g'h_1| - 1 \geq |g'| - 1$.

Cho $p$ là phần tử với $|p| = |g'| - 1$ trên một đường trắc địa $\sigma$ từ $1$ đến $g'h$. (Với $g' = 1$, mọi $h$ đều thuộc kiểu nón.) Khi đó $d(p, g'h) \leq |h|$. Phần tử $g'$ nằm trên một đường trắc địa từ $1$ đến $g'h_1$. Đường này là một cạnh của một tam giác với hai cạnh kia là $\sigma$ và một cạnh của đồ thị từ $g'h_1$ đến $g'h$. Vậy $g'$ cách một điểm $q \in \sigma$ không quá $\delta + 1$. Khi đó $|q|$ và $|g'|$ khác nhau không quá $\delta + 1$, nên $d(q, p) \leq \delta + 2$ và $d(g', p) \leq 2\delta + 3 \leq k$. Vậy $f = g'^{-1}p$ thuộc $T(g') = T(g)$. Do đó $|gf| < |g|$, và ta có
$$ |gh| \leq |gf| + |f^{-1}h| < |g| + d(p, g'h) \leq |g| + |h| . $$
Điều này mâu thuẫn với $|gh| = |g| + |h|$. Hình cầu $B(k)$ hữu hạn, nên chỉ có hữu hạn tập $T(g)$ và hữu hạn kiểu nón.

2. *Các từ tối tiểu.* Thêm vào các chữ cái $S^{\pm1}$ một chữ cái $e$ có giá trị $1$. Sắp thứ tự các chữ cái sao cho $e$ đứng đầu, và sắp các từ có độ dài bằng nhau theo thứ tự từ điển. Ta dùng $w'$ để chỉ các từ mà mọi chữ cái đều được phép, và $w$ để chỉ các từ không có $e$. Gọi $w$ là tối tiểu nếu không có $w' < w$ nào có cùng độ dài và cùng giá trị. Nếu $w$ không trắc địa, thì ta có thể viết một số chữ cái $e$ trước một từ ngắn hơn, và $w$ không tối tiểu. Vậy các từ tối tiểu là các từ trắc địa đứng đầu trong mọi từ trắc địa có cùng giá trị với chúng. Mỗi phần tử $g$ có đúng một từ tối tiểu, và độ dài của từ này là $|g|$. Mỗi phần đầu của một từ tối tiểu là tối tiểu, vì nếu không, ta có thể thay phần đầu đó. Vậy $s_n$ là số từ tối tiểu có độ dài $n$.

*Các trạng thái.* Viết $w(i)$ cho giá trị của $i$ chữ cái đầu tiên của $w$. Cho $K \geq 4\delta + 6$ là một số nguyên. Với một từ $w$ có độ dài $n$, cho $E(w)$ là tập mọi $h \in B(K)$ sao cho có một từ $w' < w$ có độ dài $n$ và giá trị $w(n)h$, thỏa mãn $d(w(i), w'(i)) \leq K$ với mọi $i \leq n$. Với từ rỗng, tập này rỗng. Ta có $w's' < ws$ khi và chỉ khi $w' < w$, hoặc $w' = w$ và $s' < s$. Vậy ta có
$$ E(ws) = B(K) \cap \bigl( \{ s^{-1}hs' : h \in E(w), \; s' \text{ là một chữ cái} \} \cup \{ s^{-1}s' : s' < s \} \bigr) . $$
Vậy $E(ws)$ chỉ phụ thuộc vào $E(w)$ và $s$.

*Khẳng định: cho $w$ là từ tối tiểu có độ dài $n$ và cho $s \neq e$ là một chữ cái. Khi đó $ws$ là tối tiểu khi và chỉ khi $1 \notin E(ws)$.* Nếu $1 \in E(ws)$, thì theo định nghĩa $ws$ không tối tiểu. Giả sử $ws$ không tối tiểu, và cho $v$ là từ tối tiểu có cùng giá trị với $ws$. Khi đó $n - 1 \leq \ell(v) \leq n + 1$. Viết $j = n + 1 - \ell(v)$ chữ cái $e$ trước $v$ để được một từ $w'$ có độ dài $n + 1$. Ta có $w' < ws$. Với $j > 0$, lý do là chữ cái đầu tiên của $ws$ không phải là $e$. Với $j = 0$, lý do là khi đó $ws$ trắc địa và $v$ là từ trắc địa đầu tiên. Ta phải chứng tỏ rằng hai đường đi cách nhau không quá $K$. Các từ $w$ và $v$ là trắc địa, và các đầu cuối của chúng có khoảng cách $1$. Vậy $(w(n) \mid v(\ell(v)))_1 \geq \frac12(n + n - 1 - 1) = n - 1$. Theo @lem:hypg-product, $d(w(i), v(i)) \leq 4\delta$ với $i \leq n - 1$. Với $i = n$ và $n + 1$, mỗi đường đi thêm không quá hai bước, và các chữ cái $e$ làm lệch thời gian không quá $2$. Vậy $d((ws)(i), w'(i)) \leq 4\delta + 4 + 2 \leq K$ với mọi $i$, và $1 \in E(ws)$.

*Chuỗi.* Máy bắt đầu với trạng thái $\emptyset$. Ở trạng thái $E$, nó đọc một chữ cái $s \neq e$ và tính tập tiếp theo $E'$ bằng công thức trên. Nếu $1 \in E'$, máy dừng. Theo khẳng định trên, nó đọc đến hết đúng các từ tối tiểu. Các trạng thái là các tập con của $B(K)$, nên chỉ có hữu hạn trạng thái. Cho $M$ là ma trận mà phần tử ứng với các trạng thái $E$ và $E'$ là số các chữ cái đưa $E$ đến $E'$. Khi đó $s_n$ là tổng các phần tử của $M^n$ trong hàng của $\emptyset$. Vậy $\sum_n s_nt^n$ là tổng các phần tử của $(1 - tM)^{-1}$ trong hàng này. Theo quy tắc Cramer, mỗi phần tử là một hàm hữu tỉ với mẫu $\det(1 - tM)$, và mẫu này bằng $1$ khi $t = 0$.

Với $F_2$ và một cơ sở, ta có $s_n = 4 \cdot 3^{n-1}$ với $n \geq 1$, và chuỗi là $\frac{1 + t}{1 - 3t}$.
:::

::: solution exr:hypg-octagon-constant
Chương trình cho $0$ với $B(1)$, gồm $9$ điểm, và với $B(2)$, gồm $65$ điểm. Vậy mọi bộ bốn điểm đều cho hằng số này. Các hình cầu này có các khoảng cách của một cây. Lý do là một từ rút gọn có không quá $4$ chữ cái là trắc địa, vì không có từ rút gọn nào có ít hơn $8$ chữ cái bằng $1$, trừ từ rỗng.

Với $B(3)$, chương trình cho $\eta = 2$. Nó kiểm tra $\binom{457}{4} \approx 1.8 \cdot 10^9$ tập bốn điểm trong vài phút. Lấy tám hình tám cạnh quanh một đỉnh của cách lát. Các tâm của chúng tạo thành một chu trình có độ dài $8$ trong đồ thị Cayley. Đánh số chúng bởi $-3, -2, \dots, 4$ sao cho số $0$ là phần tử $1$. Các điểm $-3, -1, 1, 3$ nằm trong $B(3)$. Trong bốn điểm này, hai điểm kề nhau có khoảng cách $2$, và hai cặp đối nhau có khoảng cách $4$. Ba tổng là $4$, $4$ và $8$, nên $\eta \geq 2$.

Với cả nhóm $\Gamma$, các con số này chỉ cho cận dưới $\eta \geq 2$. Không hình cầu hữu hạn nào cho một cận trên. Việc có một số $\eta$ dùng được cho cả $\Gamma$ suy ra từ @thm:qiso-octagon và @cor:hypg-invariant.
:::

::: solution exr:hypg-lean-sinh
Theo định nghĩa, $\sinh x = \frac12(e^x - e^{-x})$. Với $x = \log(1 + \sqrt2)$, giá trị này là $\frac12 \bigl( 1 + \sqrt2 - \frac{1}{1 + \sqrt2} \bigr)$, và $\frac{1}{1 + \sqrt2} = \sqrt2 - 1$.

```lean
import Mathlib

example : Real.sinh (Real.log (1 + √2)) = 1 := by
  have h : (0 : ℝ) < 1 + √2 := by positivity
  have h2 : √2 * √2 = (2 : ℝ) := Real.mul_self_sqrt (by norm_num)
  rw [Real.sinh_eq, Real.exp_neg, Real.exp_log h]
  field_simp
  linarith
```
:::
