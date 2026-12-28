---
title: "Kiểu đường chéo"
source: content/A15-finite-group-theory/10-onan-scott/05-onan-diagonal.md
source_hash: "34b97b57"
translator: agent
reviewed_by: ""
---

Trong mục này, $T$ là một nhóm đơn hữu hạn không abel, $k \ge 2$ và $N = T^k$. Ta lấy một nhóm con chéo đầy đủ của $N$ làm nhóm con ổn định của một điểm, và hỏi những nhóm lớn hơn nào là nguyên thủy.

## Các điểm và đế

Cho $D = \{(t, \dots, t) : t \in T\}$ là nhóm con chéo tiêu chuẩn, và cho $X = N/D$ là tập các lớp kề của nó. Ta viết $[t_1, \dots, t_k]$ cho lớp kề $(t_1, \dots, t_k)D$. Vậy
$$
[t_1, \dots, t_k] = [t_1s, \dots, t_ks] \qquad \text{với } s \in T ,
$$ {#eq:onan-points}
và $X$ có $|T|^{k-1}$ điểm. Nhóm $N$ tác động bằng phép nhân trái. Mỗi điểm có đúng một tên với tọa độ cuối bằng $1$, nên ta có thể coi $X$ là tập $T^{k-1}$.

Với $k = 2$, điểm $[t_1, t_2] = [t_1t_2^{-1}, 1]$ là phần tử $x = t_1t_2^{-1}$ của $T$. Khi đó $(a, b) \in T^2$ gửi $x$ tới $axb^{-1}$. Đây là tác động của @ex:prim-two-minimal.

Với $k = 3$, các điểm $[x, y, 1]$ tạo thành một hình vuông với các cạnh là $T$ và $T$. Nhân tử thứ nhất của $T^3$ thay đổi $x$, và nhân tử thứ hai thay đổi $y$. Nhân tử thứ ba gửi $[x, y, 1]$ tới $[x, y, s] = [xs^{-1}, ys^{-1}, 1]$. Nó di chuyển các điểm dọc theo một họ đường thẳng thứ ba, xem @fig:onan-diagonal. Ở đây không có nhân tử nào đặc biệt: định nghĩa @eq:onan-points đối xử với mọi tọa độ theo cùng một cách.

::: figure fig:onan-diagonal {fig=a15-onan-diagonal width=0.55}
Các điểm $[x, y, 1]$ với $k = 3$ dưới dạng một hình vuông. Qua mỗi điểm có ba đường thẳng, là các quỹ đạo của ba nhân tử của $T^3$. Nhân tử thứ nhất di chuyển các điểm trên các đường nằm ngang, và nhân tử thứ hai trên các đường thẳng đứng. Nhân tử thứ ba di chuyển chúng trên các đường mà trên đó $xy^{-1}$ không đổi. Một đường xiên đi ra khỏi hình vuông ở phía trên thì đi tiếp ở phía dưới. Hình được vẽ với nhóm cyclic cấp 7 thay cho $T$.
:::

## Nhóm lớn nhất

Những hoán vị nào của $X$ chuẩn hóa $N$? Có hai loại thấy được ngay. Một tự đẳng cấu $a$ của $T$ gửi $[t_1, \dots, t_k]$ tới $[a(t_1), \dots, a(t_k)]$. Một hoán vị $\sigma \in S_k$ chuyển phần tử ở vị trí $i$ tới vị trí $\sigma(i)$, như trong @eq:sdp-shuffle. Cả hai giữ cố định điểm $[1, \dots, 1]$. Cùng với $N$, chúng sinh ra một nhóm. Các phần tử của nhóm này có dạng
$$
[t_1, \dots, t_k] \mapsto [n_1a(t_{\sigma^{-1}(1)}), \dots, n_ka(t_{\sigma^{-1}(k)})] , \qquad n_i \in T, \ a \in \operatorname{Aut}(T), \ \sigma \in S_k .
$$ {#eq:onan-diagonal-action}

::: definition def:onan-diagonal (Kiểu đường chéo) {lean="none: không có trong Mathlib"}
Nhóm gồm mọi hoán vị @eq:onan-diagonal-action của $X$ là *nhóm đường chéo lớn nhất* $W(T, k)$. Cho $T$ là một nhóm đơn hữu hạn không abel và $k \ge 2$. Một **nhóm nguyên thủy kiểu đường chéo** là một nhóm nguyên thủy $G$ đẳng cấu hoán vị với một nhóm nằm giữa $T^k$ và $W(T, k)$. Ta cũng nói rằng $G$ thuộc kiểu đường chéo.
:::

::: proposition prop:onan-normalizer (Chuẩn hóa tử của đế) {lean="none: không có trong Mathlib"}

1. Nhóm $N = T^k$ tác động trung thành lên $X$, và tâm hóa tử của nó trong $\operatorname{Sym}(X)$ là $1$.
2. $W(T, k)$ là chuẩn hóa tử của $N$ trong $\operatorname{Sym}(X)$.
3. Nhóm con ổn định của $x = [1, \dots, 1]$ trong $W(T, k)$ là $\operatorname{Aut}(T) \times S_k$. Vậy $W(T, k)$ có cấp $|T|^k \cdot |\operatorname{Out}(T)| \cdot k!$, và $W(T, k)/N \cong \operatorname{Out}(T) \times S_k$.
:::

::: proof
1. Hạt nhân của tác động của $N$ là một nhóm con chuẩn tắc $R$ của $N$ nằm trong $D$. Nếu $(t, \dots, t) \in R$, thì hoán tử của nó với $(u, 1, \dots, 1)$ là $([t, u], 1, \dots, 1)$. Hoán tử này nằm trong $R \le D$, nên nó là $1$ vì $k \ge 2$. Vậy $t \in Z(T) = 1$. Theo @thm:prim-centralizer, tâm hóa tử của $N$ trong $\operatorname{Sym}(X)$ đẳng cấu với $N_N(D)/D$, và nhóm này là $1$ theo @lem:onan-self-normalizing.
2. Cho $M$ là chuẩn hóa tử đó. Các ánh xạ với $n_i = 1$ trong @eq:onan-diagonal-action tác động lên $N$ bằng phép liên hợp như các tự đẳng cấu $(t_i) \mapsto (a(t_{\sigma^{-1}(i)}))$. Vậy $W(T, k) \le M$. Với chiều kia, $M$ tác động lên $N$ bằng phép liên hợp, và hạt nhân là $1$ theo phần 1. Vì $N$ bắc cầu, $M = NM_x$. Cho $g \in M_x$. Theo @thm:gfit-power, nó tác động lên $N$ như $(t_i) \mapsto (a_i(t_{\sigma^{-1}(i)}))$ với $a_i \in \operatorname{Aut}(T)$ và $\sigma \in S_k$. Vì $g$ giữ cố định $x$, nó chuẩn hóa $N_x = D$. Vậy $(a_1(t), \dots, a_k(t))$ nằm trong $D$ với mỗi $t \in T$, và $a_1 = \dots = a_k$. Do đó $g$ tác động lên $N$ giống như một phần tử của $W(T, k)$. Vì hạt nhân là $1$, $g$ chính là phần tử này. Vậy $M_x \le W(T, k)$.
3. Theo chứng minh của phần 2, nhóm con ổn định gồm các cặp $(a, \sigma)$. Các cặp khác nhau tác động lên $N$ theo những cách khác nhau, và $a$ giao hoán với $\sigma$. Vậy nhóm con ổn định là $\operatorname{Aut}(T) \times S_k$. Cấp của $W(T, k)$ bằng $|X|$ nhân với cấp của nhóm này, tức là $|T|^{k-1}|\operatorname{Aut}(T)| \, k!$, và $|\operatorname{Aut}(T)| = |T| \cdot |\operatorname{Out}(T)|$. Trong nhóm con ổn định, $D$ là nhóm $\operatorname{Inn}(T)$. Vì $W(T, k) = NW(T, k)_x$, nhóm thương là $(\operatorname{Aut}(T) \times S_k)/\operatorname{Inn}(T)$.
:::

Vậy một nhóm với đế này và tác động này được xác định bởi một nhóm con của nhóm nhỏ $\operatorname{Out}(T) \times S_k$. Khi nào nó nguyên thủy?

## Những nhóm đường chéo nào là nguyên thủy

Cho $N \le G \le W(T, k)$. Nhóm $G$ hoán vị các nhân tử $T_1, \dots, T_k$ của $N$, và điều này cho một đồng cấu $G \to S_k$. Cho $P$ là ảnh của nó, gọi là *nhóm đỉnh* (top group).

::: theorem thm:onan-diagonal (Nhóm nguyên thủy kiểu đường chéo) {lean="none: không có trong Mathlib"}
Cho $k \ge 2$ và $T^k \le G \le W(T, k)$, và cho $P \le S_k$ là nhóm đỉnh của $G$. Khi đó $G$ nguyên thủy trên $X$ khi và chỉ khi một trong các điều kiện sau đúng:

1. $P$ nguyên thủy trên $\{1, \dots, k\}$.
2. $k = 2$ và $P = 1$.

Trong trường hợp 1, nhóm $N = T^k$ là nhóm con chuẩn tắc tối tiểu duy nhất của $G$. Trong trường hợp 2, hai nhân tử là các nhóm con chuẩn tắc tối tiểu. Trong cả hai trường hợp, $\operatorname{Soc}(G) = N$.
:::

Theo @lem:onan-maximal-invariant, ta phải tìm các nhóm con $G_x$-bất biến nằm giữa $D$ và $N$. Bổ đề Scott chuyển chúng thành các phân hoạch của $\{1, \dots, k\}$.

::: proof
Với một phân hoạch $\Pi$ của $\{1, \dots, k\}$, cho
$$
D_\Pi = \{(t_1, \dots, t_k) \in T^k : t_i = t_j \text{ nếu } i \text{ và } j \text{ nằm trong cùng một khối của } \Pi\} .
$$ {#eq:onan-partition-group}

*Các nhóm con nằm giữa $D$ và $N$ là các nhóm $D_\Pi$.* Cho $D \le J \le N$. Khi đó $J$ là một tích trực tiếp con, vì $D$ là một tích trực tiếp con. Theo @lem:onan-scott, $J$ là một tích của các nhóm con chéo đầy đủ $J_\Delta$ ứng với các khối $\Delta$ của một phân hoạch $\Pi$. Với mỗi $t \in T$, các phần tử của $D$ cho thấy rằng họ hằng $(t)_{i \in \Delta}$ nằm trong $J_\Delta$. Có $|T|$ họ như thế, và $|J_\Delta| = |T|$. Vậy $J_\Delta$ gồm các họ hằng, và $J = D_\Pi$. Các phân hoạch khác nhau cho các nhóm khác nhau.

*Tác động của $G_x$.* Một phần tử $(a, \sigma) \in G_x$ biến $D_\Pi$ thành $D_{\sigma(\Pi)}$. Vì $N$ bắc cầu, $G = NG_x$, và $G_x$ cho cùng những hoán vị của các nhân tử như $G$. Vậy $D_\Pi$ là $G_x$-bất biến khi và chỉ khi $\Pi$ được $P$ giữ nguyên. Theo @lem:onan-maximal-invariant, $G$ nguyên thủy khi và chỉ khi $P$ chỉ giữ nguyên hai phân hoạch tầm thường. Đó là phân hoạch có một khối, ứng với $D$, và phân hoạch thành từng điểm, ứng với $N$.

*Trường hợp 1.* Nếu $P$ bắc cầu, thì các phân hoạch mà nó giữ nguyên là các hệ khối của nó. Vậy điều kiện nói rằng $P$ là nguyên thủy.

*Trường hợp 2.* Cho $P$ không bắc cầu. Với $k = 2$, ta có $P = 1$, và $\{1, 2\}$ chỉ có hai phân hoạch tầm thường. Vậy $G$ nguyên thủy. Với $k \ge 3$, ta chỉ ra một phân hoạch không tầm thường mà $P$ giữ nguyên. Nếu $P$ có một quỹ đạo $O$ với ít nhất hai điểm, hãy lấy khối $O$ và để các điểm còn lại thành từng khối riêng. Phân hoạch này không tầm thường, vì $O$ không phải là cả tập. Nếu mọi quỹ đạo đều chỉ có một điểm, thì $P = 1$, và ta lấy $\{1, 2\}$ và để các điểm còn lại thành từng khối riêng.

*Đế.* Theo phần 1 của @prop:onan-normalizer, $C_G(N) = 1$. Trong trường hợp 1, nhóm $P$ bắc cầu. Một nhóm con chuẩn tắc của $G$ nằm trong $N$ là một tích của một số nhân tử (@thm:prim-minimal-normal), nên nó là $1$ hoặc $N$. Do đó $N$ là một nhóm con chuẩn tắc tối tiểu. Một nhóm khác như thế sẽ giao hoán với mọi phần tử của $N$, nên không có nhóm nào khác. Trong trường hợp 2, cả hai nhân tử đều chuẩn tắc trong $G$ và đơn, nên chúng là các nhóm con chuẩn tắc tối tiểu. Theo @thm:prim-two-minimal, có nhiều nhất hai nhóm như thế.
:::

Nhóm tầm thường trên hai điểm không bắc cầu, nên trường hợp 2 là một ngoại lệ thật sự của trường hợp 1. Nhóm $S_2$ trên hai điểm là nguyên thủy, nên với $k = 2$, mọi nhóm $G$ nằm giữa $T^2$ và $W(T, 2)$ đều nguyên thủy. Với $k = 3$, nhóm $P$ phải là $A_3$ hoặc $S_3$. Với $k = 4$, nó phải là $A_4$ hoặc $S_4$. Số $k$ không nhất thiết là một số nguyên tố.

::: example ex:onan-a5-sixty (Năm nhóm trên 60 điểm)
Cho $T = A_5$ và $k = 2$, nên $|X| = 60$. Các điểm là các phần tử của $A_5$. Ta có $\operatorname{Out}(T) \times S_2 \cong \mathbb{Z}/2 \times \mathbb{Z}/2$. Nhóm này có năm nhóm con, nên có năm nhóm $G$, và mọi nhóm đều nguyên thủy. Nhóm $W(T, 2)$ được sinh bởi các ánh xạ $x \mapsto axb^{-1}$, bởi $\tau \colon x \mapsto (1\ 2)x(1\ 2)$ và bởi $\iota \colon x \mapsto x^{-1}$, ánh xạ đổi chỗ các nhân tử.

| Nhóm | Cấp | Số nhóm con chuẩn tắc tối tiểu | Hạng |
| --- | --- | --- | --- |
| $N = A_5 \times A_5$ | 3600 | 2 | 5 |
| $N\langle \tau \rangle$ | 7200 | 2 | 4 |
| $N\langle \iota \rangle$ | 7200 | 1 | 5 |
| $N\langle \tau\iota \rangle$ | 7200 | 1 | 4 |
| $W(A_5, 2) = N\langle \tau, \iota \rangle$ | 14400 | 1 | 4 |

Hạng là số quỹ đạo của nhóm con ổn định của điểm $1$. Với $N$, đó là các lớp liên hợp của $A_5$: phần tử đơn vị, 15 phần tử cấp 2, 20 phần tử cấp 3, và hai lớp, mỗi lớp có 12 phần tử cấp 5. Ánh xạ $\tau$ đổi chỗ hai lớp cuối. Mỗi phần tử của $A_5$ liên hợp với phần tử nghịch đảo của nó, nên $\iota$ biến mỗi lớp thành chính nó. Không có hai nhóm nào trong năm nhóm đẳng cấu hoán vị với nhau. Một đẳng cấu như thế sẽ chuẩn hóa $N$, nên nó sẽ nằm trong $W(A_5, 2)$. Nhưng nhóm thương $W(A_5, 2)/N$ là abel, và phép liên hợp trong nó biến mỗi nhóm con thành chính nó. Chương trình xác nhận các cấp, các hạng và các kiểu trong `TestDiagonalPairs`.
:::

::: example ex:onan-cube (Các nhóm có đế $A_5^3$)
Với $k = 3$, bậc là $60^2 = 3600$. Nhóm $T^3$ không nguyên thủy, và khi thêm phép đổi chỗ hai nhân tử, nó cũng không nguyên thủy. Một chu trình của ba nhân tử làm cho nó nguyên thủy. Nhóm nguyên thủy nhỏ nhất thuộc loại này là $T^3 \rtimes \mathbb{Z}/3$ cấp $216000 \cdot 3 = 648000$. Phép kiểm thử `TestDegree3600` kiểm tra các khẳng định này bằng hai phương pháp của Chương 1.
:::

::: check chk:onan-diagonal
1. Bậc nhỏ nhất của một nhóm nguyên thủy kiểu đường chéo là bao nhiêu?
2. Cho $T = A_5$ và $k = 4$, và cho nhóm đỉnh là cyclic cấp 4. Hãy nêu một phân hoạch cho thấy $G$ không nguyên thủy.
3. Tìm cấp của $W(A_6, 2)$.
:::
