---
title: "Các nhóm lũy linh"
source: content/G17-geometric-group-theory/03-growth/03-grow-nilpotent.md
source_hash: "2b24296b"
translator: agent
reviewed_by: ""
---

Trong một nhóm abel, ta có thể sắp xếp các chữ cái của một từ. Một từ có độ dài $n$ trong các chữ cái $s_1, \dots, s_k$ trở thành $s_1^{e_1} \cdots s_k^{e_k}$ với $0 \leq e_j \leq n$, nên $b(n) \leq (n + 1)^k$. Trong nhóm Heisenberg, việc sắp xếp có một cái giá. Vì $yx = xyz^{-1}$, mỗi phép đổi chỗ của $y$ và $x$ để lại một chữ cái $z^{-1}$. Nhưng $z$ giao hoán với mọi phần tử, nên cái giá chỉ là một lũy thừa của $z$ (@fig:grow-letters).

::: figure fig:grow-letters {fig=g17-grow-letters width=0.95}
Từ $yxyxxy$ trong $H(\mathbb{Z})$ và dạng đã sắp xếp của nó. (a) Các chữ cái $x$ chuyển sang trái. Mỗi chỗ cắt nhau của hai đường là một phép đổi chỗ $yx = xyz^{-1}$, và có $5$ chỗ như vậy. Do đó $yxyxxy = x^3y^3z^{-5}$. (b) Cũng các từ đó, xem như các đường đi trong mặt phẳng $(p, q)$. Diện tích giữa hai đường đi là $5$.
:::

Trong một nhóm lũy linh, phương pháp này vẫn dùng được, nhưng nó có nhiều vòng hơn. Các phép đổi chỗ tạo ra các hoán tử, và các phép đổi chỗ với hoán tử tạo ra các hoán tử dài hơn. Dãy tâm dưới $G = \gamma_1 \supseteq \gamma_2 \supseteq \dots$ với $\gamma_{i+1} = [G, \gamma_i]$ cho biết khi nào quá trình này kết thúc. Lớp của $G$ không quá $c$ khi và chỉ khi $\gamma_{c+1} = 1$ (@def:solv-lower-central, @prop:solv-lower-upper).

::: theorem thm:grow-nilpotent (Sự tăng trưởng của các nhóm lũy linh)
Mỗi nhóm lũy linh hữu hạn sinh có tăng trưởng đa thức.
:::

::: proof
Cho $G$ có lớp không quá $c$. Đặt $T_1 = S$, và cho $T_{i+1}$ là tập mọi $[s, t]$ và $[s, t]^{-1}$ với $s \in S$ và $t \in T_i$. Ta gọi các phần tử của $T_i$ là *các chữ cái có trọng số* $i$. Mỗi $T_i$ là hữu hạn và đối xứng, $T_i \subseteq \gamma_i$, và $T_i = \{ 1 \}$ với $i > c$.

*Bước 1: nhóm $\gamma_i$ được sinh bởi $T_i \cup T_{i+1} \cup \dots \cup T_c$.* Chỉ cần các ảnh của $T_i$ sinh ra $\gamma_i/\gamma_{i+1}$ với mỗi $i$. Khi đó $\gamma_i = \langle T_i \rangle \gamma_{i+1} = \langle T_i, T_{i+1} \rangle \gamma_{i+2}$ và cứ như vậy, cho đến khi $\gamma_{c+1} = 1$. Với $i = 1$ điều này đúng. Giả sử nó đúng với $i$. Với $g, g' \in G$ và $t, t' \in \gamma_i$, ta có
$$ [gg', t] = g [g', t] g^{-1} \cdot [g, t] , \qquad [g, tt'] = [g, t] \cdot t [g, t'] t^{-1} . $$ {#eq:grow-commutators}
Nhóm $\gamma_{i+1}/\gamma_{i+2}$ nằm trong tâm của $G/\gamma_{i+2}$. Vậy theo modulo $\gamma_{i+2}$, ta có thể bỏ các phép liên hợp, và $[g, t]$ có tính nhân theo $g$ và theo $t$. Ở đó nó tầm thường với $t \in \gamma_{i+1}$. Vậy $\gamma_{i+1}/\gamma_{i+2}$ được sinh bởi ảnh của các $[s, t]$ với $s \in S$ và $t \in T_i$.

*Bước 2: sắp xếp.* Cho $S = \{ s_1, \dots, s_k \}$, và giả sử $g$ được cho bởi một từ có độ dài $n \geq 1$ trong $S$. Trước hết, chuyển mọi chữ cái $s_1$ về đầu bên trái, lần lượt từng chữ cái một. Sau đó chuyển mọi chữ cái $s_2$ sang trái cho đến khi chúng đứng sau các chữ cái $s_1$, và cứ như vậy. Khi một chữ cái $s \in S$ chuyển qua một chữ cái $u$ có trọng số $j$, ta dùng
$$ u s = s \, u \, [u^{-1}, s^{-1}] . $$ {#eq:grow-exchange}
Nhân tử cuối là $[s^{-1}, u^{-1}]^{-1}$. Đó là một chữ cái có trọng số $j + 1$, và nó đứng bên phải $u$. Cuối cùng, ta có
$$ g = s_1^{e_1} s_2^{e_2} \cdots s_k^{e_k} \, h , \qquad 0 \leq e_j \leq n , $$
trong đó $h$ là một tích của các chữ cái có trọng số ít nhất $2$. Không có chữ cái trọng số $1$ nào được tạo ra hay mất đi, nên có không quá $n$ lần chuyển một chữ cái về chỗ của nó.

*Bước 3: đếm.* Cho $l_j$ là số chữ cái có trọng số $j$ trong từ. Lúc đầu $l_1 = n$ và $l_j = 0$ với $j \geq 2$. Một lần chuyển đi qua mỗi chữ cái không quá một lần, nên nó làm $l_{j+1}$ tăng không quá $l_j$. Ta khẳng định rằng $l_j \leq n^j$ tại mọi thời điểm. Điều này đúng với $j = 1$. Nếu nó đúng với $j$, thì mỗi lần trong không quá $n$ lần chuyển làm $l_{j+1}$ tăng không quá $n^j$, nên $l_{j+1} \leq n^{j+1}$. Các chữ cái có trọng số lớn hơn $c$ bằng $1$, và ta xóa chúng. Vậy $h$ có không quá $n^2 + \dots + n^c \leq cn^c$ chữ cái.

*Bước 4: quy nạp.* Ta chứng tỏ bằng quy nạp theo $c$ rằng một nhóm lũy linh hữu hạn sinh có lớp không quá $c$ thì có tăng trưởng đa thức. Với $c \leq 1$, ta có $h = 1$ và $b_G(n) \leq (n + 1)^k$. Cho $c \geq 2$. Theo Bước 1, nhóm $\gamma_2$ được sinh bởi tập hữu hạn đối xứng $T = T_2 \cup \dots \cup T_c$. Lớp của nó không quá $c - 1$: số hạng thứ $i$ của dãy tâm dưới của nó nằm trong $\gamma_{i+1}$, bằng quy nạp theo $i$, vì $[\gamma_2, \gamma_{i+1}] \subseteq \gamma_{i+2}$. Vậy $b_{\gamma_2}(m) \leq C m^d$ với $C, d$ nào đó và mọi $m \geq 1$. Bước 2 và Bước 3 cho
$$ b_G(n) \leq (n + 1)^k \, b_{\gamma_2}(cn^c) \leq (2n)^k \, C c^d \, n^{cd} \qquad \text{với } n \geq 1 . $$
:::

Một **nhóm lũy linh ảo** là một nhóm có một nhóm con lũy linh chỉ số hữu hạn. Nếu nhóm hữu hạn sinh, thì nhóm con cũng vậy, và nó có cùng kiểu tăng trưởng theo @prop:grow-invariant. Vậy mỗi nhóm lũy linh ảo hữu hạn sinh có tăng trưởng đa thức.

## Bậc

Cận trong chứng minh còn xa cận tốt nhất. Với $H(\mathbb{Z})$, nó cho $(n + 1)^4 (4n^2 + 1)$, vì $\gamma_2 = \langle z \rangle$. Bậc chính xác đã được biết. Với $G$ lũy linh có lớp $c$, cho $r_i$ là hạng của nhóm abel hữu hạn sinh $\gamma_i/\gamma_{i+1}$. Vậy nhóm này là $\mathbb{Z}^{r_i}$, sai khác một phần hữu hạn (@thm:fab-structure). Khi đó kiểu tăng trưởng của $G$ là $n^D$ với
$$ D = \sum_{i=1}^{c} i \, r_i . $$ {#eq:grow-bass}
Ta phát biểu *công thức Bass và Guivarc'h* này mà không chứng minh [@bass1972; @guivarch1973]. Một chữ cái có trọng số $i$ có thể xuất hiện khoảng $n^i$ lần trong một từ có độ dài $n$, như trong Bước 3, và điều này giải thích nhân tử $i$. Ta chứng minh công thức cho nhóm Heisenberg, trong đó $r_1 = 2$, $r_2 = 1$ và $D = 4$.

::: proposition prop:grow-heisenberg (Sự tăng trưởng của nhóm Heisenberg)
Với các phần tử sinh $x^{\pm 1}, y^{\pm 1}$ của $H(\mathbb{Z})$ và mọi $n \geq 1$, ta có
$$ \frac{n^4}{40000} \leq b(n) \leq 8n^4 . $$
:::

::: proof
*Cận trên.* Cho $(p, q, r) \in B(n)$. Một từ cho phần tử này có $i$ chữ cái $x^{\pm 1}$ và $j$ chữ cái $y^{\pm 1}$ với $i + j \leq n$. Vậy $|p| + |q| \leq n$. Mỗi chữ cái $y^{\pm 1}$ thay đổi số ở góc không quá $i$, nên $|r| \leq ij \leq \frac14 n^2$. Có $2n^2 + 2n + 1 \leq 5n^2$ cặp $(p, q)$ và không quá $\frac12 n^2 + 1 \leq \frac32 n^2$ giá trị của $r$. Tích của chúng nhỏ hơn $8n^4$.

*Cận dưới.* Cho $m \geq 1$. Theo @prop:wmet-heisenberg-centre, phần tử $x^p y^q z^r$ với $|p|, |q| \leq m$ và $0 \leq r \leq m^2$ có độ dài không quá $2m + 4m + 4 \leq 10m$. Các phần tử $(p, q, r + pq)$ này khác nhau, và có $(2m + 1)^2 (m^2 + 1) \geq 4m^4$ phần tử như vậy. Vậy $b(10m) \geq 4m^4$. Với $n \geq 10$, lấy $m = \lfloor n/10 \rfloor$. Khi đó $n < 10(m + 1) \leq 20m$, và $b(n) \geq 4 (n/20)^4 = n^4/40000$. Với $n < 10$, cận dưới nhỏ hơn $1$.
:::

Máy tính cho một hình ảnh tốt hơn: $b(n)/n^4$ nằm giữa $\frac13$ và $\frac12$ với $12 \leq n \leq 24$, và bằng $0.4257$ với $n = 24$.

::: example ex:grow-unipotent (Bốn hàng)
Cho $U_4(\mathbb{Z})$ là nhóm các ma trận nguyên có bốn hàng, với $1$ trên đường chéo và $0$ bên dưới nó. Các số cạnh đường chéo cho $\gamma_1/\gamma_2 \cong \mathbb{Z}^3$. Đường tiếp theo cho $\gamma_2/\gamma_3 \cong \mathbb{Z}^2$, và góc cho $\gamma_3 \cong \mathbb{Z}$. Vậy $D = 1 \cdot 3 + 2 \cdot 2 + 3 \cdot 1 = 10$, mặc dù một ma trận chỉ có $6$ số tự do.
:::

Bậc là một bất biến tựa đẳng cự theo @prop:grow-invariant. Vậy $H(\mathbb{Z})$ không tựa đẳng cự với $\mathbb{Z}^3$, mặc dù cả hai đều có ba tọa độ. Các nhóm $H(\mathbb{Z})$ và $\mathbb{Z}^4$ có cùng kiểu tăng trưởng, nên sự tăng trưởng không phân biệt được chúng.

::: check chk:grow-nilpotent
1. Sắp xếp từ $y^2x^2$ trong $H(\mathbb{Z})$. Cần bao nhiêu phép đổi chỗ?
2. Bậc của $H(\mathbb{Z}) \times \mathbb{Z}$ theo @eq:grow-bass là bao nhiêu? Hãy chứng minh điều đó từ @prop:grow-heisenberg.
3. Chứng minh của @thm:grow-nilpotent dùng ở đâu việc $G$ là lũy linh, chứ không chỉ việc $S$ hữu hạn?
:::
