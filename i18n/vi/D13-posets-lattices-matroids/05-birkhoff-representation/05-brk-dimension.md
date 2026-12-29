---
title: "Số chiều và độ rộng"
source: content/D13-posets-lattices-matroids/05-birkhoff-representation/05-brk-dimension.md
source_hash: "217fd242"
translator: agent
reviewed_by: ""
---

Chương 3 đo một tập sắp thứ tự bằng số chiều của nó: số nhỏ nhất các mở rộng tuyến tính có giao là thứ tự đã cho (@def:odm-dimension). Theo @prop:odm-embedding, với một tập sắp thứ tự hữu hạn khác rỗng $P$ và $d \ge 1$, ta có $\dim P \le d$ khi và chỉ khi $P$ có một phép nhúng thứ tự vào một tích của $d$ xích. Mục này tính số chiều của mọi dàn phân phối hữu hạn. Câu trả lời là một số mà Chương 1 tính bằng định lý Dilworth.

Nhắc lại từ @def:dlw-width rằng độ rộng $w(P)$ là kích thước lớn nhất của một phản xích của $P$. Theo @thm:dlw-dilworth, một tập sắp thứ tự hữu hạn có độ rộng $w$ là hợp của $w$ xích rời nhau.

::: theorem thm:brk-dimension (Số chiều và độ rộng) {lean="none: Mathlib has no order dimension; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn khác rỗng. Khi đó $\dim J(P) = w(P)$.
:::

::: proof
Đặt $w = w(P)$. Vì $P$ khác rỗng, nên $w \ge 1$.

Trước hết, $\dim J(P) \le w$. Theo @thm:dlw-dilworth, $P$ là hợp của các xích rời nhau $C_1, \dots, C_w$. Đặt $k_i = \lvert C_i \rvert$. Với một tập dưới $D$ và một chỉ số $i$, tập $D \cap C_i$ là một phần đầu của xích $C_i$: nếu $y \in D \cap C_i$ và $x \in C_i$ với $x < y$, thì $x \in D$. Vậy $D \cap C_i$ gồm $\lvert D \cap C_i \rvert$ phần tử nhỏ nhất của $C_i$. Đặt
$$ g(D) = \bigl( \lvert D \cap C_1 \rvert, \dots, \lvert D \cap C_w \rvert \bigr) . $$
Tọa độ thứ $i$ nằm trong xích $0 < 1 < \dots < k_i$. Nếu $D \subseteq E$, thì $g(D) \le g(E)$ ở mọi tọa độ. Ngược lại, cho $g(D) \le g(E)$. Khi đó, với mỗi $i$, phần đầu $D \cap C_i$ nằm trong phần đầu $E \cap C_i$. Các xích phủ kín $P$, nên $D \subseteq E$. Do đó $g$ là một phép nhúng thứ tự từ $J(P)$ vào một tích của $w$ xích, và @prop:odm-embedding cho $\dim J(P) \le w$.

Thứ hai, $\dim J(P) \ge w$. Với $w = 1$, điều này đúng, vì số chiều của một tập sắp thứ tự khác rỗng ít nhất là $1$. Cho $w \ge 2$, và cho $\{a_1, \dots, a_w\}$ là một phản xích của $P$. Với mỗi $i$, đặt
$$ D_i = \mathord{\downarrow} a_i , \qquad E_i = \bigcup_{k \ne i} \mathord{\downarrow} a_k . $$
Đây là các tập dưới. Ta khẳng định rằng $D_i \subseteq E_j$ khi và chỉ khi $i \ne j$. Nếu $i \ne j$, thì $D_i$ là một trong các tập của hợp $E_j$. Tập $E_i$ không chứa $a_i$, vì nếu $a_i \le a_k$ với $k \ne i$, thì hai phần tử của phản xích so sánh được. Vậy $D_i \not\subseteq E_i$. Ngoài ra $E_i \not\subseteq D_i$, vì $E_i$ chứa một $a_k$ nào đó với $k \ne i$, và $a_k \not\le a_i$. Vậy $D_i$ và $E_i$ không so sánh được trong $J(P)$.

Cho $L_1, \dots, L_t$ là một bộ hiện thực (realizer) của $J(P)$. Với mỗi $i$, cặp $D_i$, $E_i$ không so sánh được, nên có một $L_s$ đặt $E_i$ trước $D_i$. Ta chỉ ra rằng một danh sách không thể làm điều đó cho hai chỉ số $i \ne k$. Giả sử một mở rộng tuyến tính $L$ của $J(P)$ đặt $E_i$ trước $D_i$ và đặt $E_k$ trước $D_k$. Từ $D_i \subseteq E_k$ và $D_k \subseteq E_i$, theo thứ tự của $L$, ta được
$$ E_i <_L D_i \le_L E_k <_L D_k \le_L E_i . $$
Điều này nói rằng $E_i <_L E_i$, vô lý. Vậy $w$ chỉ số cần $w$ danh sách khác nhau, và $t \ge w$.
:::

Định lý cần $P \ne \varnothing$. Dàn $J(\varnothing)$ có một phần tử, nên số chiều của nó là $1$, nhưng $w(\varnothing) = 0$.

::: example ex:brk-zigzag-width (Tập sắp thứ tự zigzag trong một lưới)
Cho $Z$ là tập sắp thứ tự zigzag ở @ex:brk-zigzag, với $a < b$, $c < b$ và $c < d$. Tập $\{a, d\}$ là một phản xích, và các xích $\{a, b\}$ và $\{c, d\}$ phủ kín $Z$. Vậy $w(Z) = 2$, và $\dim J(Z) = 2$. @fig:brk-width cho thấy phép nhúng $g$ của chứng minh. Nó gửi tám tập dưới tới tám trong chín điểm của lưới $\{0, 1, 2\} \times \{0, 1, 2\}$. Điểm $(2, 0)$ bị bỏ sót, vì nó sẽ là tập $\{a, b\}$, mà tập này không phải là một tập dưới. Cận dưới dùng phản xích $\{a, d\}$: các tập dưới $\{a\}$ và $\{c, d\}$ không so sánh được, và mỗi danh sách của một bộ hiện thực chỉ đặt một trong hai tập đó lên trước.
:::

::: figure fig:brk-width {fig=d13-brk-width width=0.55}
Tám tập dưới của tập sắp thứ tự zigzag $Z$ như các điểm của một lưới. Mỗi tập dưới $D$ đi tới một điểm. Tọa độ thứ nhất là số phần tử của $D$ trong xích $a < b$. Tọa độ thứ hai là số phần tử của nó trong xích $c < d$. Một tập nằm trong một tập khác khi và chỉ khi điểm của nó nằm dưới và bên trái điểm kia. Hình tròn rỗng $(2, 0)$ không phải là điểm của một tập dưới.
:::

## Các hệ quả

Định lý cho số chiều của mọi dàn phân phối hữu hạn $L$ có ít nhất hai phần tử. Theo @thm:brk-birkhoff, $L \cong J(\operatorname{Irr}(L))$, và $\operatorname{Irr}(L)$ khác rỗng. Vậy
$$ \dim L = w(\operatorname{Irr}(L)) . $$ {#eq:brk-dimension}
Vậy $L$ có một phép nhúng thứ tự vào một tích của $d$ xích khi và chỉ khi $\operatorname{Irr}(L)$ là hợp của $d$ xích. Với $D_{360}$, tập sắp thứ tự $\operatorname{Irr}(D_{360})$ gồm ba xích không có quan hệ nào giữa chúng, nên $w = 3$ và $\dim D_{360} = 3$. Điều này khớp với cái hộp ở @fig:brk-divisors. Với một phản xích $P$ có $n \ge 1$ phần tử, $J(P) = B_n$ và $w(P) = n$, nên định lý lại cho $\dim B_n = n$, như ở @cor:odm-cube.

Định lý cũng cho lại cận $\dim P \le w(P)$ của @prop:odm-width. Theo @prop:brk-principal, $x \mapsto \mathord{\downarrow} x$ là một phép nhúng thứ tự từ $P$ vào $J(P)$. Một tập sắp thứ tự con có số chiều không lớn hơn số chiều của cả tập sắp thứ tự (@sec:odm-realizers). Vậy $\dim P \le \dim J(P) = w(P)$. Cận này có thể rất xa giá trị đúng. Một tập sắp thứ tự có số chiều $2$ có thể có độ rộng lớn, như phản xích có $n$ phần tử cho thấy. Dàn các tập dưới của nó có số chiều $n$.

Phép nhúng $g$ còn hơn một phép nhúng thứ tự. Vì $(D \cup E) \cap C_i = (D \cap C_i) \cup (E \cap C_i)$ và hai phần này là các phần đầu của $C_i$, nên tọa độ thứ $i$ của $g(D \cup E)$ là số lớn hơn trong hai tọa độ. Tương tự, giao cho các tọa độ nhỏ hơn. Vậy $g$ là một đồng cấu dàn đơn ánh vào một tích của các xích.

::: check chk:brk-dimension

1. Cho $P = 2 + 1$. Tính phép nhúng $g$ cho các xích $\{a, b\}$ và $\{c\}$, so sánh nó với @fig:brk-down-sets, và tìm $\dim J(2 + 1)$.
2. Tìm $\dim D_{n}$ với $n = 2^3 \cdot 3^2 \cdot 5 \cdot 7$.
3. Vì sao cận dưới trong chứng minh cần $w \ge 2$ cho các tập $E_i$?
:::
