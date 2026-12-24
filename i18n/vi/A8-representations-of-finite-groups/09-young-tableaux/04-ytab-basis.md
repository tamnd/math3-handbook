---
title: "Cơ sở chuẩn"
source: content/A8-representations-of-finite-groups/09-young-tableaux/04-ytab-basis.md
source_hash: "0514811d"
translator: agent
reviewed_by: ""
---

Các polytabloid sinh ra $S^\lambda$, nhưng có $n!$ polytabloid và chúng còn xa mới độc lập. Mục này chứng tỏ rằng các polytabloid của các bảng chuẩn lập thành một cơ sở. Tính độc lập đến từ một thứ tự trên các tabloid, còn tính sinh đến từ các hệ thức cho phép viết lại mọi polytabloid.

## Thứ tự trội cho các tabloid

Với một tabloid $\{t\}$ có hình dạng $\lambda$ và $k = 1, \dots, n$, cho $m_{ik}(t)$ là số các phần tử $\le k$ trong $i$ hàng đầu của $\{t\}$. Ta nói $\{s\}$ trội hơn $\{t\}$, và viết $\{s\} \trianglerighteq \{t\}$, nếu $m_{ik}(s) \ge m_{ik}(t)$ với mọi $i$ và $k$. Nếu mọi số này bằng nhau thì mỗi hàng chứa cùng các số, nên $\{s\} = \{t\}$. Vậy đây là một thứ tự bộ phận, và ta viết $\{s\} \triangleright \{t\}$ khi $\{s\} \trianglerighteq \{t\}$ và $\{s\} \ne \{t\}$. Các số nhỏ ở các hàng cao làm cho một tabloid lớn. @fig:ytab-dominance-tabloids vẽ thứ tự này trên sáu tabloid có hình dạng $(2, 2)$.

::: figure fig:ytab-dominance-tabloids {fig=a8-ytab-dominance-tabloids width=0.95}
Thứ tự trội trên sáu tabloid có hình dạng $(2, 2)$, các tabloid lớn hơn nằm cao hơn và mỗi quan hệ phủ có một cạnh. Tabloid $\{12|34\}$ lớn nhất và $\{34|12\}$ nhỏ nhất. Hai tabloid $\{14|23\}$ và $\{23|14\}$ không so sánh được.
:::

::: lemma lem:ytab-dominance-tabloids (Thứ tự trội cho các tabloid) {lean="none: phát biểu là một sự kiện tổ hợp về các phân hoạch và các cách điền số, chứng minh của nó dài và được để lại cho một lượt sau"}
Cho $t$ là một bảng Young có hình dạng $\lambda$.

1. Nếu $k < l$ và $k$ nằm trong $\{t\}$ ở một hàng thấp hơn hàng của $l$ thì $(k\ l)\{t\} \triangleright \{t\}$.
2. Nếu $t$ chuẩn và $q \in C_t$ với $q \ne 1$ thì $\{qt\} \triangleleft \{t\}$.
:::

::: proof
1. Cho $l$ nằm ở hàng $a$ và $k$ ở hàng $b$, với $a < b$, và đặt $s = (k\ l)t$. Với $r < k$ và với $r \ge l$, các phần tử $\le r$ nằm ở cùng các hàng trong $s$ và $t$. Với $k \le r < l$, phần tử $k$ chuyển từ hàng $b$ lên hàng $a$, và các phần tử $\le r$ khác đứng yên. Vậy $m_{ir}(s) = m_{ir}(t) + 1$ với $a \le i < b$, và $m_{ir}(s) = m_{ir}(t)$ với các $i$ khác.
2. Ta gọi hai số trong một cột của một bảng là một nghịch thế nếu số lớn hơn nằm trên số nhỏ hơn. Ta chứng minh khẳng định cho $s = qt$ bằng quy nạp theo số nghịch thế của $s$. Các cột của $s$ chứa cùng các tập như các cột của $t$. Nếu $s$ không có nghịch thế nào thì các cột của nó tăng, nên $s = t$ và $q = 1$. Trong trường hợp còn lại, một cột nào đó của $s$ có hai ô kề nhau với $l$ ở trên $k$ và $k < l$. Đổi chỗ chúng cho ta $s' = (k\ l)s = (k\ l)q\,t$, với $(k\ l)q \in C_t$ và ít hơn một nghịch thế. Theo phần 1, $\{s\} \triangleleft \{s'\}$. Theo giả thiết quy nạp, $\{s'\} \trianglelefteq \{t\}$, với dấu bằng khi $s' = t$. Vậy $\{s\} \triangleleft \{t\}$.
:::

Vậy với $t$ chuẩn, tabloid $\{t\}$ xuất hiện trong $e_t$ với hệ số $1$, và mọi tabloid khác của $e_t$ nằm ngặt bên dưới nó.

## Hệ thức Garnir

Với một tập $A$ các số, cho $S_A$ là nhóm các hoán vị của $A$ giữ cố định mọi số khác.

::: proposition prop:ytab-garnir (Hệ thức Garnir) {lean="none: chứng minh cần lý thuyết các module Specht, mà Mathlib chưa có, và được để lại cho một lượt sau"}
Cho $t$ là một bảng Young có hình dạng $\lambda$. Cho $A$ là một tập các số ở cột $j$ của $t$ và $B$ là một tập các số ở cột $j + 1$, với $|A| + |B| > \lambda'_j$. Cho $\pi$ chạy khắp một hệ đại diện của các lớp kề trái của $S_A \times S_B$ trong $S_{A \cup B}$. Khi đó
$$ \sum_\pi \varepsilon(\pi)\, e_{\pi t} = 0 . $$ {#eq:ytab-garnir}
:::

::: proof
Đặt $G = S_{A \cup B}$ và $G^- = \sum_{\sigma \in G}\varepsilon(\sigma)\sigma$. Cho $q \in C_t$. Trong $qt$, các số của $A$ vẫn nằm ở cột $j$, và các số của $B$ ở cột $j + 1$, mỗi số ở một hàng khác nhau. Hai cột này có nhiều nhất $\lambda'_j$ hàng. Vì $|A| + |B| > \lambda'_j$, một hàng nào đó của $qt$ chứa một $a \in A$ và một $b \in B$. Phép chuyển vị $(a\ b)$ thuộc $G$ và giữ cố định $\{qt\}$. Như trong phần 1 của @lem:ytab-submodule, ta chia $G$ thành các lớp kề của $\{1, (a\ b)\}$ để được $G^-\{qt\} = 0$. Vậy $G^-e_t = \sum_q \varepsilon(q)G^-\{qt\} = 0$. Bây giờ cho $H = S_A \times S_B$ và $H^- = \sum_{h \in H}\varepsilon(h)h$. Khi đó $G^- = \sum_\pi \varepsilon(\pi)\pi H^-$. Vì $H \subseteq C_t$, @lem:ytab-polytabloid-action cho $H^-e_t = \sum_h \varepsilon(h)^2 e_t = |H|e_t$. Vậy $0 = G^-e_t = |H|\sum_\pi \varepsilon(\pi)\pi e_t$, đó chính là @eq:ytab-garnir.
:::

Mỗi đẳng thức @eq:ytab-garnir là một **hệ thức Garnir**. Ta dùng nó khi một hàng của $t$ có một chỗ giảm. Cho các cột của $t$ tăng, và cho $t(i, j) > t(i, j + 1)$. Ta lấy $A$ là các số ở cột $j$ từ hàng $i$ trở xuống, và $B$ là các số ở cột $j + 1$ từ hàng $1$ đến hàng $i$. Khi đó $|A| + |B| = \lambda'_j + 1$, và mọi số của $B$ đều nhỏ hơn mọi số của $A$:
$$ t(1, j + 1) < \dots < t(i, j + 1) < t(i, j) < t(i + 1, j) < \cdots . $$
Một lớp kề của $S_A \times S_B$ được xác định bởi tập các số chuyển vào các vị trí của $A$. Vậy ta có thể lấy $\pi$ là các hoán vị đổi chỗ một tập $A' \subseteq A$ với một tập $B' \subseteq B$ có cùng cỡ. Số hạng $\pi = 1$ là $e_t$, và hệ thức viết $e_t$ qua các số hạng còn lại. @fig:ytab-garnir vẽ trường hợp $t = 12|43$, với $A = \{4\}$ và $B = \{2, 3\}$. Các số hạng ứng với $(2\ 4)$ và $(3\ 4)$ cho $e_{12|43} = e_{14|23} + e_{12|34}$. Sắp xếp cột thứ hai của $14|23$ cho $e_{14|23} = -e_{13|24}$, nên
$$ e_{12|43} = e_{12|34} - e_{13|24} . $$

::: figure fig:ytab-garnir {fig=a8-ytab-garnir width=0.95}
Một bước duỗi thẳng với hình dạng $(2, 2)$. Bảng $12|43$ có chỗ giảm $4 > 3$ ở hàng thứ hai. Hệ thức Garnir với $A = \{4\}$ và $B = \{2, 3\}$ viết polytabloid của nó qua các bảng chuẩn $12|34$ và $13|24$.
:::

## Cơ sở

::: theorem thm:ytab-standard-basis (Cơ sở chuẩn) {lean="none: chứng minh cần lý thuyết các module Specht, mà Mathlib chưa có, và được để lại cho một lượt sau"}
Các polytabloid $e_t$ của các bảng chuẩn $t$ có hình dạng $\lambda$ lập thành một cơ sở của $S^\lambda$. Mọi polytabloid là một tổ hợp của chúng với hệ số nguyên.
:::

::: proof
Tính độc lập. Một bảng chuẩn có các hàng tăng, nên nó được xác định bởi tabloid của nó, và các bảng chuẩn phân biệt $t_1, \dots, t_m$ có các tabloid phân biệt. Giả sử $\sum_k c_k e_{t_k} = 0$ với một $c_k \ne 0$ nào đó. Trong các $t_k$ có $c_k \ne 0$, ta chọn một bảng, chẳng hạn $t_1$, với $\{t_1\}$ cực đại. Theo phần 2 của @lem:ytab-dominance-tabloids, mỗi tabloid của $e_{t_k}$ đều $\trianglelefteq \{t_k\}$. Vậy $\{t_1\}$ không xuất hiện trong $e_{t_k}$ nào khác có $c_k \ne 0$, vì $\{t_1\} \triangleleft \{t_k\}$ sẽ mâu thuẫn với tính cực đại. Hệ số của nó trong tổng là $c_1 \ne 0$, mâu thuẫn.

Tính sinh. Theo @lem:ytab-polytabloid-action, $e_{qt} = \pm e_t$ với $q \in C_t$. Vậy mọi polytabloid là $\pm e_t$ với một bảng $t$ có các cột tăng. Với một $t$ như vậy và với $k \le n$, cho $c_{jk}(t)$ là số các phần tử $\le k$ trong $j$ cột đầu. Ta viết $[s] \triangleright [t]$ nếu $c_{jk}(s) \ge c_{jk}(t)$ với mọi $j, k$, và có ít nhất một bất đẳng thức ngặt. Giả sử một $e_t$ nào đó không là tổ hợp nguyên của các polytabloid chuẩn, và ta chọn một $t$ như vậy với $[t]$ cực đại. Khi đó $t$ không chuẩn, nên một hàng có một chỗ giảm. Áp dụng hệ thức Garnir ở trên: $e_t = -\sum_{\pi \ne 1}\varepsilon(\pi)e_{\pi t}$, và $e_{\pi t} = \pm e_s$, trong đó $s$ là bảng nhận được khi sắp xếp các cột của $\pi t$. Bảng $\pi t$ đổi chỗ $A' \subseteq A$ ở cột $j$ với $B' \subseteq B$ ở cột $j + 1$, trong đó $|A'| = |B'| \ge 1$ và mọi số của $B'$ đều nhỏ hơn mọi số của $A'$. Với mỗi $k$, cột $j$ nhận được ít nhất bằng số phần tử $\le k$ mà nó mất đi, và nhận được nhiều hơn khi $k = \max B'$. Hai cột $j$ và $j + 1$ gộp lại vẫn giữ tập của chúng, và các cột khác cũng giữ tập của mình. Vậy $c_{jk}(s) \ge c_{jk}(t)$ với mọi $k$, với bất đẳng thức ngặt khi $k = \max B'$, các $c_{ik}$ khác không đổi, và $[s] \triangleright [t]$. Theo cách chọn $t$, mỗi $e_s$ là một tổ hợp nguyên của các polytabloid chuẩn, và khi đó $e_t$ cũng vậy, mâu thuẫn.
:::

::: corollary cor:ytab-dimension (Bậc của $\chi^\lambda$) {lean="none: chứng minh cần lý thuyết các module Specht, mà Mathlib chưa có, và được để lại cho một lượt sau"}
$\dim S^\lambda = \chi^\lambda(1) = f^\lambda$, số các bảng chuẩn có hình dạng $\lambda$. Trong cơ sở các polytabloid chuẩn, mọi $\sigma \in S_n$ tác động lên $S^\lambda$ bằng một ma trận số nguyên.
:::

::: proof
Khẳng định thứ nhất suy ra từ @thm:ytab-standard-basis và @thm:ytab-irreducible. Với khẳng định thứ hai, $\sigma e_t = e_{\sigma t}$ là một polytabloid, nên các tọa độ của nó là số nguyên theo @thm:ytab-standard-basis.
:::

Đây là biểu diễn tự nhiên của Young. Nó làm mạnh @cor:ytab-rational từ ma trận hữu tỉ lên ma trận nguyên.

## Tính các ma trận

Chứng minh tính độc lập cũng cho ta cách tìm tọa độ. Ta viết một tabloid thành từ gồm chỉ số hàng của $1, 2, \dots, n$. Nếu $\{s\} \triangleright \{t\}$ thì tại số đầu tiên $k$ nằm ở hai hàng khác nhau, định nghĩa của $m_{ik}$ cho thấy $k$ nằm cao hơn trong $\{s\}$. Vậy từ của $\{s\}$ nhỏ hơn theo thứ tự từ điển. Do đó, với $v = \sum_t c_t e_t$ lấy trên các $t$ chuẩn, tabloid của $v$ có từ nhỏ nhất là $\{t\}$ với một $t$ nào đó có $c_t \ne 0$, và hệ số của nó trong $v$ là $c_t$.

::: algorithm alg:ytab-specht (Các ma trận của một môđun Specht)
Đầu vào: một phân hoạch $\lambda$ của $n$ và $\sigma \in S_n$. Đầu ra: ma trận của $\sigma$ trên $S^\lambda$ trong cơ sở các polytabloid chuẩn.

1. Liệt kê các bảng chuẩn bằng @alg:ytab-standard.
2. Với mỗi $t$ chuẩn, cho $v = e_{\sigma t}$ trong cơ sở các tabloid. Lặp lại: lấy tabloid $\{s\}$ của $v$ có từ nhỏ nhất, ghi hệ số $c$ của nó làm tọa độ tại $s$, và trừ $ce_s$ khỏi $v$, cho đến khi $v = 0$.
3. Các tọa độ của $e_{\sigma t}$ lập thành cột của $t$.
:::

```go file=examples/A8/young/young.go region=specht
for len(w) > 0 {
    top := ""
    for k := range w {
        if top == "" || k < top {
            top = k
        }
    }
    s, ok := index[top]
    if !ok {
        panic("young: the vector is not in the Specht module")
    }
    c := w[top]
    x[s] = c
    for k, a := range Polytabloid(std[s]) {
        w[k] -= c * a
        if w[k] == 0 {
            delete(w, k)
        }
    }
}
```

Với $S^{(2, 1)}$, với cơ sở $e_{12|3}, e_{13|2}$, chương trình tìm được
$$ (1\ 2) \mapsto \begin{pmatrix} 1 & 0 \\ -1 & -1 \end{pmatrix}, \qquad (2\ 3) \mapsto \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$
Phép kiểm thử của gói kiểm tra, với $n \le 4$, rằng các ma trận này nhân với nhau như các hoán vị, và với $n \le 5$, rằng vết của chúng là các giá trị của $\chi^\lambda$.

::: check chk:ytab-basis
1. Có phải $\{13|24\} \trianglerighteq \{14|23\}$ không? Có phải $\{14|23\} \trianglerighteq \{23|14\}$ không?
2. Hãy viết $e_{21|3}$ trong cơ sở $e_{12|3}, e_{13|2}$.
3. Hãy tính vết của tích hai ma trận ở trên, và so sánh với $\chi^{(2, 1)}$ tại một $3$-chu trình.
:::
