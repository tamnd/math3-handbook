---
title: "Các trọng số và các lược đồ con đóng"
source: content/G13-schemes/07-proj/03-prj-examples.md
source_hash: "8cd1216a"
translator: agent
reviewed_by: ""
---

## Các lược đồ con đóng từ các iđêan thuần nhất

Cho $I$ là một iđêan thuần nhất của $S_\bullet$, và cho $f$ là thuần nhất bậc $d \ge 1$. Thương $S_\bullet/I$ là phân bậc. Phép địa phương hóa bảo toàn các dãy khớp, và phép lấy phần bậc $0$ cũng vậy. Do đó
$$ (S_\bullet/I)_{(f)} = S_{(f)}/I_{(f)} , \qquad I_{(f)} = \{ a/f^m : m \ge 0, \ a \in I \cap S_{md} \} . $$ {#eq:prj-ideal-pieces}
Các đẳng cấu này tương thích với các phân thức. Vậy ta được một cấu xạ $\operatorname{Proj} S_\bullet/I \to \operatorname{Proj} S_\bullet$, và trên $D_+(f)$ nó là $\operatorname{Spec} S_{(f)}/I_{(f)} \to \operatorname{Spec} S_{(f)}$. Nó là một phép nhúng đóng với ảnh $V_+(I)$. Ta nói rằng $I$ *xác định* lược đồ con đóng này.

::: example ex:prj-two-ideals (Hai iđêan, một lược đồ con)
Trong $S_\bullet = k[x, y]$, cho $I = (x)$ và $J = (x^2, xy)$. Khi đó $J \subsetneq I$, vì $x \notin J$. Trên $D_+(x)$ cả hai chứa $x^2/x^2 = 1$, nên cả hai lược đồ con đều rỗng ở đó. Trên $D_+(y)$, đặt $u = x/y$. Khi đó $I_{(y)} = (u)$, và $J_{(y)} = (u^2, u) = (u)$. Vậy $I$ và $J$ xác định cùng một lược đồ con của $\mathbb{P}^1_k$, đó là điểm rút gọn $(0 : 1)$. Trong mặt phẳng $\operatorname{Spec} k[x, y]$, hai iđêan này xác định các lược đồ con khác nhau. Lược đồ con thứ hai có thêm một hướng tiếp xúc tại gốc tọa độ (@fig:prj-saturation), và gốc tọa độ chính là cái mà $\operatorname{Proj}$ bỏ đi.
:::

::: figure fig:prj-saturation {fig=g13-prj-saturation width=0.95}
Các iđêan $(x)$ và $(x^2, xy)$. Trái và giữa: các lược đồ con của mặt phẳng chỉ khác nhau tại gốc tọa độ, nơi lược đồ con thứ hai có một hàm lũy linh $x$. Phải: trong $\mathbb{P}^1$ cả hai cho cùng một điểm rút gọn.
:::

## Các tọa độ có trọng số

Cho $A$ là một vành và cho $a_0, \dots, a_n \ge 1$ là các số nguyên. **Không gian xạ ảnh có trọng số** $\mathbb{P}_A(a_0, \dots, a_n)$ là $\operatorname{Proj} A[x_0, \dots, x_n]$ với $\deg x_i = a_i$ và các phần tử của $A$ có bậc $0$. Các tập $D_+(x_i)$ phủ nó. Trên một trường đóng đại số $k$, các điểm của nó với giá trị trong $k$ là các vectơ khác không, trong đó $(x_0, \dots, x_n)$ và $(\lambda^{a_0}x_0, \dots, \lambda^{a_n}x_n)$ với $\lambda \in k^\times$ là cùng một điểm. Ta bỏ qua chứng minh và không dùng điều này.

Để so sánh các không gian như vậy, ta thay đổi phân bậc. Với $d \ge 1$, gọi $S_\bullet^{(d)}$ là vành phân bậc có $S_{nd}$ ở bậc $n$. Xem như một vành, nó là phần của $S_\bullet$ ở các bậc là bội của $d$.

::: proposition prop:prj-veronese (Các bội của một bậc) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với mỗi vành phân bậc $S_\bullet$ và mỗi $d \ge 1$, ánh xạ $\mathfrak{p} \mapsto \mathfrak{p} \cap S_\bullet^{(d)}$ là một đẳng cấu $\operatorname{Proj} S_\bullet \cong \operatorname{Proj} S_\bullet^{(d)}$ của các lược đồ trên $S_0$. Nó biến $D_+(f)$ thành $D_+(f^d)$.
:::

::: proof
Cho $f \in S_\bullet$ là thuần nhất bậc $e \ge 1$. Khi đó $D_+(f) = D_+(f^d)$ và $S_f = S_{f^d}$, nên $S_{(f)} = S_{(f^d)}$. Một phần tử của $S_{(f^d)}$ là $a/f^{dm}$ với $a \in S_{dem}$, và $a$ cùng $f^d$ nằm trong $S_\bullet^{(d)}$. Vậy $S_{(f^d)}$ cũng là vành của $D_+(f^d) \subseteq \operatorname{Proj} S_\bullet^{(d)}$. Với $\mathfrak{p} \in D_+(f)$, phân thức $a/f^{dm}$ nằm trong $\mathfrak{p}S_f$ đúng khi $a \in \mathfrak{p} \cap S_\bullet^{(d)}$, nên trên các điểm đẳng cấu là $\mathfrak{p} \mapsto \mathfrak{p} \cap S_\bullet^{(d)}$. Các đẳng thức này tương thích với các phân thức, và $f^dg^d = (fg)^d$, nên chúng dán thành một đẳng cấu lên hợp của các tập $D_+(f^d)$. Hợp này là toàn bộ $\operatorname{Proj} S_\bullet^{(d)}$, vì $D_+(g) = D_+(g^d)$ với mỗi phần tử thuần nhất $g \in S_\bullet^{(d)}$.
:::

::: proposition prop:prj-weighted (Một mặt phẳng có trọng số là một mặt nón) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $A$ là một vành. Không gian xạ ảnh có trọng số $\mathbb{P}_A(1, 1, 2)$ đẳng cấu trên $A$ với lược đồ con đóng của $\mathbb{P}^3_A$ được xác định bởi $xz - y^2$, trong đó $x, y, z, w$ là các tọa độ.
:::

::: proof
Cho $S_\bullet = A[u, v, w]$ với các bậc $1, 1, 2$. Các đơn thức $u^iv^jw^l$ với $i + j$ chẵn là một cơ sở của $S_\bullet^{(2)}$ trên $A$. Một đơn thức như vậy là một tích của các phần tử $u^2, uv, v^2, w$, và chúng có bậc $1$ trong $S_\bullet^{(2)}$. Vậy đồng cấu của các $A$-đại số phân bậc
$$ \Phi : A[x, y, z, w] \to S_\bullet^{(2)} , \qquad x \mapsto u^2 , \quad y \mapsto uv , \quad z \mapsto v^2 , \quad w \mapsto w $$ {#eq:prj-weighted}
là toàn ánh, và $xz - y^2$ nằm trong hạt nhân của nó. Modulo $xz - y^2$, mỗi đa thức là một tổ hợp của các đơn thức $x^az^bw^l$ và $x^ayz^bw^l$. Các ảnh của chúng là $u^{2a}v^{2b}w^l$ và $u^{2a + 1}v^{2b + 1}w^l$, và đây là các đơn thức khác nhau. Vậy tổ hợp chỉ được gửi đến $0$ nếu nó là $0$, và hạt nhân là $(xz - y^2)$. Khẳng định suy ra từ @prop:prj-veronese và @eq:prj-ideal-pieces.
:::

Chứng minh không cần giả thiết nào về $A$. Khi không có $w$, nó cho thấy $\mathbb{P}^1_A$ đẳng cấu với đường cônic $xz = y^2$ trong $\mathbb{P}^2_A$. Khi có $w$, ta được mặt nón trên đường cônic này (@fig:prj-weighted). Đỉnh $u = v = 0$ của nó là một bản sao của $\operatorname{Spec} A$, và trên một trường thì đỉnh là một điểm. Các mảnh khác là các mặt phẳng: $D_+(u) = \operatorname{Spec} A[v/u, w/u^2]$, và $D_+(v)$ cũng tương tự. Mảnh ở đỉnh là $\operatorname{Spec} A[u^2/w, uv/w, v^2/w]$.

::: figure fig:prj-weighted {fig=g13-prj-weighted width=0.95}
Mặt phẳng $\mathbb{P}(1, 1, 2)$ xem như mặt nón $xz = y^2$. Trái: các đường cong $v = cu$ của mặt phẳng có trọng số đều đi qua điểm $u = v = 0$. Phải: chúng là các đường thẳng của mặt nón đi qua đỉnh của nó.
:::

## Những iđêan nào xác định cùng một lược đồ con

Từ đây trở đi, cho $S_\bullet$ được sinh trên $S_0$ bởi hữu hạn phần tử $x_0, \dots, x_n$ bậc $1$. Vành $S_0$ là tùy ý. Các tập $D_+(x_i)$ phủ $\operatorname{Proj} S_\bullet$, và ta viết $S_{(i)}$ và $I_{(i)}$ thay cho $S_{(x_i)}$ và $I_{(x_i)}$.

::: definition def:prj-saturation (Phép bão hòa)
**Phép bão hòa của một iđêan thuần nhất** $I$ của $S_\bullet$ là
$$ I^{\mathrm{sat}} = \{ a \in S_\bullet : S_+^N a \subseteq I \text{ với một } N \ge 0 \} . $$ {#eq:prj-saturation}
Iđêan $I$ là *bão hòa* nếu $I = I^{\mathrm{sat}}$.
:::

::: lean def:prj-saturation
:::

Nó là một iđêan với $I \subseteq I^{\mathrm{sat}}$. Nó là thuần nhất, vì $S_+^N$ được sinh bởi các phần tử thuần nhất $b$, và $ba \in I$ kéo theo $ba_m \in I$ với mỗi thành phần $a_m$ của $a$. Các phần tử bậc $0$ cũng được phép: trong $\mathbb{Z}[x_0, \dots, x_n]$, iđêan $(2x_0, \dots, 2x_n)$ có phép bão hòa là $(2)$. Ta có
$$ a \in I^{\mathrm{sat}} \iff \text{với mỗi } i \text{ có một } N \text{ sao cho } x_i^Na \in I . $$ {#eq:prj-saturation-charts}
Chiều từ trái sang phải đúng theo định nghĩa. Ngược lại, lấy một $N$ chung cho cả $n + 1$ chỉ số. Iđêan $S_+^{(n + 1)N}$ được sinh bởi các đơn thức bậc $(n + 1)N$ theo các $x_i$, và mỗi đơn thức đó chia hết cho một $x_i^N$ nào đó.

::: theorem thm:prj-saturation (Các lược đồ con đóng và các iđêan bão hòa) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $S_\bullet$ được sinh trên $S_0$ bởi hữu hạn phần tử $x_0, \dots, x_n$ bậc $1$.

1. Mỗi lược đồ con đóng của $\operatorname{Proj} S_\bullet$ được xác định bởi một iđêan thuần nhất.
2. Hai iđêan thuần nhất $I$ và $J$ xác định cùng một lược đồ con đóng khi và chỉ khi $I^{\mathrm{sat}} = J^{\mathrm{sat}}$. Vậy các lược đồ con đóng của $\operatorname{Proj} S_\bullet$ tương ứng với các iđêan thuần nhất bão hòa.
3. Nếu $I \cap S_m = J \cap S_m$ với mọi $m$ đủ lớn thì $I$ và $J$ xác định cùng một lược đồ con. Điều ngược lại đúng nếu $S_0$ là Noether.
:::

::: proof
*Các phân thức.* Cho $a \in S_m$. Ta chứng tỏ
$$ a/x_i^m \in I_{(i)} \iff x_i^Na \in I \text{ với một } N . $$ {#eq:prj-chart-test}
Nếu $a/x_i^m = b/x_i^l$ với $b \in I \cap S_l$ thì $x_i^r(x_i^la - x_i^mb) = 0$ với một $r$ nào đó, nên $x_i^{r + l}a \in I$. Ngược lại, $a/x_i^m = x_i^Na/x_i^{m + N}$. Từ @eq:prj-saturation-charts, với mọi iđêan thuần nhất $I$ và mọi $a \in S_m$, ta được
$$ a \in I^{\mathrm{sat}} \iff a/x_i^m \in I_{(i)} \text{ với } i = 0, \dots, n . $$ {#eq:prj-sat-test}

*Phần 2.* Lược đồ con quyết định các iđêan $I_{(i)}$ (@thm:fpr-closed-affine), và theo @eq:prj-sat-test các iđêan này quyết định $I^{\mathrm{sat}}$. Ngược lại, $I$ và $I^{\mathrm{sat}}$ xác định cùng một lược đồ con. Ta có $I_{(i)} \subseteq (I^{\mathrm{sat}})_{(i)}$, và @eq:prj-sat-test cho bao hàm thức kia. Nói riêng, $(I^{\mathrm{sat}})^{\mathrm{sat}} = I^{\mathrm{sat}}$.

*Phần 1.* Cho $Z$ là một lược đồ con đóng, và gọi $\mathfrak{a}_i \subseteq S_{(i)}$ là iđêan của $Z \cap D_+(x_i)$. Gọi $I$ là tổng trực tiếp của các nhóm
$$ I_m = \{ a \in S_m : a/x_i^m \in \mathfrak{a}_i \text{ với } i = 0, \dots, n \} . $$ {#eq:prj-ideal-of-z}
Với $b \in S_l$ ta có $ba/x_i^{l + m} = (b/x_i^l)(a/x_i^m)$, nên $I$ là một iđêan thuần nhất. Theo cách dựng, $I_{(i)} \subseteq \mathfrak{a}_i$. Ta chứng tỏ hai iđêan này bằng nhau. Cho $a/x_i^m \in \mathfrak{a}_i$, và cho $j$ là một chỉ số bất kỳ. Trên $D_+(x_ix_j)$, các iđêan $\mathfrak{a}_i$ và $\mathfrak{a}_j$ sinh ra cùng một iđêan, đó là iđêan của $Z$. Iđêan này chứa $a/x_j^m = (a/x_i^m)(x_i/x_j)^m$. Vành của $D_+(x_ix_j)$ là $S_{(j)}$ sau khi làm cho $x_i/x_j$ khả nghịch (@thm:prj-proj, phần 2). Vậy có một $N_j$ với
$$ (x_i/x_j)^{N_j} \cdot a/x_j^m \in \mathfrak{a}_j . $$ {#eq:prj-extend}
Gọi $N$ là số lớn nhất trong $n + 1$ số $N_j$. Khi đó $x_i^Na/x_j^{m + N} \in \mathfrak{a}_j$ với mọi $j$, nên $x_i^Na \in I$ và $a/x_i^m \in I_{(i)}$.

*Phần 3.* Cho $I$ và $J$ trùng nhau ở mọi bậc $m \ge N$. Khi đó $S_+^NI \subseteq J$, vì một phần tử của vế trái chỉ có các thành phần bậc ít nhất là $N$, và chúng nằm trong $I$. Vậy $I \subseteq J^{\mathrm{sat}}$, và do đối xứng $I^{\mathrm{sat}} = J^{\mathrm{sat}}$. Với điều ngược lại, ta so sánh $I$ với $I^{\mathrm{sat}}$. Nếu $S_0$ là Noether thì $S_\bullet$ cũng vậy, và $I^{\mathrm{sat}}$ có hữu hạn phần tử sinh thuần nhất, với các bậc không quá $r$. Có một $N$ với $S_+^NI^{\mathrm{sat}} \subseteq I$. Với $m \ge r + N$, một phần tử bậc $m$ của $I^{\mathrm{sat}}$ là một tổng các tích của một phần tử sinh và một phần tử của $S_+^N$. Vậy nó nằm trong $I$.
:::

Hữu hạn mảnh cho một số mũ $N$ chung, và đây là chỗ dùng tính hữu hạn. Bậc $1$ cũng quan trọng. Trong $k[x, y]$ với $\deg x = 1$ và $\deg y = 2$, lấy các iđêan $(x)$ và $(x^2)$. Trên $D_+(x)$ cả hai chứa $1$. Vành của $D_+(y)$ là $k[x^2/y]$, và cả hai iđêan cho $(x^2/y)$ ở đó. Vậy chúng xác định cùng một lược đồ con. Nhưng cả hai đều bão hòa, vì $y^Na \in (x^i)$ kéo theo $a \in (x^i)$. Phần tử $x$ có bậc lẻ, và không phân thức nào với mẫu là một lũy thừa của $y$ nhận ra được nó.

::: check chk:prj-examples
1. Tìm phép bão hòa của $(x^2, xy)$ trong $k[x, y, z]$, với mọi biến có bậc $1$. So sánh với @ex:prj-two-ideals.
2. Những iđêan thuần nhất nào của $A[x_0, \dots, x_n]$ xác định lược đồ con rỗng của $\mathbb{P}^n_A$?
3. Cho $\ell_1, \ell_2 \in k[x, y]$ là hai dạng tuyến tính không phải là bội của nhau. Iđêan bão hòa nào xác định lược đồ con rút gọn của $\mathbb{P}^1_k$ gồm hai không điểm của chúng?
4. Mô tả $\mathbb{P}_A(d, d, \dots, d)$ với $d \ge 1$.
:::
