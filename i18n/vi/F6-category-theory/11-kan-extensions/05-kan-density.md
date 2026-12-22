---
title: Định lý trù mật
source: content/F6-category-theory/11-kan-extensions/05-kan-density.md
source_hash: "df9af634"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng mỗi tiền bó là một đối giới hạn của các tiền bó biểu diễn được. Khi đó một hàm tử trên một phạm trù nhỏ mở rộng được dọc theo phép nhúng Yoneda tới mọi tiền bó, và mở rộng này là một liên hợp trái.

## Tiền bó như đối giới hạn của các tiền bó biểu diễn được

Cho $\mathcal{C}$ là phạm trù nhỏ, và cho $P$ là một tiền bó trên $\mathcal{C}$ (@def:yon-presheaf). Cho $\pi \colon \operatorname{el}(P) \to \mathcal{C}$ là phép chiếu $(c, p) \mapsto c$ từ phạm trù các phần tử (@def:yon-elements). Với mỗi vật $(c, p)$, bổ đề Yoneda (@thm:yon-lemma) cho phép biến đổi $\hat{p} \colon \mathsf{y}(c) \Rightarrow P$ với $\hat{p}_x(f) = P(f)(p)$ cho $f \colon x \to c$. Cho $f \colon (c', p') \to (c, p)$ là một cấu xạ của $\operatorname{el}(P)$, nên $P(f)(p) = p'$. Với $g \colon x \to c'$,
$$ \hat{p}_x(f \circ g) = P(g)(P(f)(p)) = P(g)(p') = \hat{p}'_x(g) . $$
Vậy $\hat{p} \circ \mathsf{y}(f) = \hat{p}'$, và các phép biến đổi $\hat{p}$ tạo thành một đối nón trên $\mathsf{y} \circ \pi$ có đỉnh $P$.

::: theorem thm:kan-density (Định lý trù mật)
Cho $\mathcal{C}$ là phạm trù nhỏ, và cho $P$ là một tiền bó trên $\mathcal{C}$. Đối nón $(\hat{p})$ là một đối nón đối giới hạn, nên
$$ P \cong \operatorname{colim}_{(c, p) \in \operatorname{el}(P)} \mathsf{y}(c) . $$ {#eq:kan-density}
Mỗi tiền bó là một đối giới hạn của các tiền bó biểu diễn được.
:::

::: proof
Theo dạng đối ngẫu của @thm:lim-pointwise, ta chỉ cần kiểm tra đối giới hạn tại mỗi vật $x$. Theo @prop:lim-set, đối giới hạn của các tập $\mathsf{y}(c)(x) = \mathcal{C}(x, c)$ là tập các cặp $[(c, p), f]$ với $f \colon x \to c$, lấy thương theo quan hệ sinh bởi $[(c', p'), g] \sim [(c, p), f \circ g]$ với mỗi cấu xạ $f \colon (c', p') \to (c, p)$. Đối nón biến $[(c, p), f]$ thành $P(f)(p)$. Cấu xạ $f \colon (x, P(f)(p)) \to (c, p)$ của $\operatorname{el}(P)$ cho $[(x, P(f)(p)), 1_x] \sim [(c, p), f]$. Vậy mỗi lớp chứa một cặp $[(x, q), 1_x]$, và ánh xạ biến cặp này thành $q$. Hai lớp có cùng ảnh $q$ đều chứa $[(x, q), 1_x]$, nên chúng bằng nhau, và ánh xạ là một song ánh.
:::

::: lean thm:kan-density
:::

Kết quả này là **định lý trù mật**: các tiền bó biểu diễn được là trù mật, vì mỗi tiền bó được dán từ chúng. @fig:kan-density tính đối giới hạn cho một tiền bó trên $\mathsf{2}$.

::: figure fig:kan-density {fig=f6-kan-density width=0.95}
Một tiền bó $P$ trên phạm trù $\mathsf{2}$ như một đối giới hạn của các tiền bó biểu diễn được. Bên trái: phạm trù các phần tử $\operatorname{el}(P)$ của tiền bó $P$ với $P(1) = \{a\}$, $P(0) = \{b, c\}$ và $P(u)(a) = b$, cho cấu xạ $u \colon 0 \to 1$. Nó có các vật $(0, b)$, $(0, c)$ và $(1, a)$, và một cấu xạ không phải là cấu xạ đồng nhất, $u \colon (0, b) \to (1, a)$. Bên phải: các tiền bó biểu diễn được $\mathsf{y}(0)$, $\mathsf{y}(0)$ và $\mathsf{y}(1)$, mỗi tiền bó ứng với một vật của $\operatorname{el}(P)$. Bản sao của $\mathsf{y}(0)$ tại $(0, b)$ được dán vào $\mathsf{y}(1)$ dọc theo $\mathsf{y}(u)$, còn bản sao tại $(0, c)$ đứng riêng. Chương trình tính đối giới hạn tại mỗi vật, và tìm được $2$ phần tử tại $0$ và $1$ phần tử tại $1$.
:::

Sau đây là ba ví dụ.

1. *Tiền bó trên $\mathsf{2}$.* Một tiền bó trên $\mathsf{2}$ là một ánh xạ $P(1) \to P(0)$. Theo @fig:kan-density, nó được dán từ một bản sao của $\mathsf{y}(1)$ cho mỗi phần tử của $P(1)$ và một bản sao của $\mathsf{y}(0)$ cho mỗi phần tử của $P(0)$.
2. *Đồ thị.* Với phạm trù có hai cấu xạ $s, t \colon 0 \to 1$, các tiền bó là các đồ thị có hướng. Tiền bó biểu diễn được $\mathsf{y}(0)$ là một đỉnh, và $\mathsf{y}(1)$ là một cạnh có hai đầu mút khác nhau. Định lý dựng mỗi đồ thị từ một đỉnh cho mỗi đỉnh và một cạnh cho mỗi cạnh, dán với nhau dọc theo các ánh xạ nguồn và đích.
3. *Nhóm.* Với một nhóm $G$, một tiền bó trên $\mathsf{B}G$ là một $G$-tập phải $X$, và $\mathsf{y}(\ast)$ là $G$ tác động lên chính nó từ bên phải. Một vật của $\operatorname{el}(X)$ là một phần tử $x$, và một cấu xạ $x' \to x$ là một $g$ với $x g = x'$. Vậy $X$ được dán từ một bản sao của $G$ cho mỗi phần tử, và một quỹ đạo $x G$ là $G$ lấy thương theo nhóm con ổn định của $x$.

## Mở rộng dọc theo phép nhúng Yoneda

::: theorem thm:kan-yoneda-extension (Mở rộng dọc theo phép nhúng Yoneda)
Cho $\mathcal{C}$ là phạm trù nhỏ, cho $\mathcal{E}$ là phạm trù nhỏ địa phương và đối đầy đủ, và cho $F \colon \mathcal{C} \to \mathcal{E}$ là một hàm tử.

1. Mở rộng Kan trái $\operatorname{Lan}_{\mathsf{y}} F$ tồn tại, nó là mở rộng theo điểm, và
$$ (\operatorname{Lan}_{\mathsf{y}} F)(P) = \operatorname{colim}_{(c, p) \in \operatorname{el}(P)} F(c) . $$ {#eq:kan-realization}
Đơn vị $F \Rightarrow (\operatorname{Lan}_{\mathsf{y}} F) \circ \mathsf{y}$ của nó là một đẳng cấu.
2. Hàm tử $\operatorname{Lan}_{\mathsf{y}} F$ là liên hợp trái của $R \colon \mathcal{E} \to [\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$ với $R(e) = \mathcal{E}(F(-), e)$.
3. Mỗi hàm tử $L \colon [\mathcal{C}^{\mathrm{op}}, \mathsf{Set}] \to \mathcal{E}$ bảo toàn đối giới hạn, với $L \circ \mathsf{y} \cong F$, đều đẳng cấu với $\operatorname{Lan}_{\mathsf{y}} F$.
:::

::: proof
Một vật của $(\mathsf{y} \downarrow P)$ là một cặp $(c, a)$ với $a \colon \mathsf{y}(c) \Rightarrow P$. Theo bổ đề Yoneda, $a = \hat{p}$ với đúng một $p \in P(c)$. Một cấu xạ $(c, \hat{p}) \to (c', \hat{p}')$ là một $f \colon c \to c'$ với $\hat{p}' \circ \mathsf{y}(f) = \hat{p}$, tức là với $P(f)(p') = p$. Vậy $(\mathsf{y} \downarrow P) \cong \operatorname{el}(P)$ trên $\mathcal{C}$. Phạm trù $\operatorname{el}(P)$ là nhỏ, nên đối giới hạn tồn tại, và @thm:kan-pointwise cho ý 1. Đơn vị là một đẳng cấu vì $\mathsf{y}$ đầy đủ và trung thành (@thm:yon-embedding), theo @sec:kan-pointwise.

Với ý 2, một cấu xạ từ đối giới hạn @eq:kan-realization tới $e$ là một đối nón, tức là một họ cấu xạ $F(c) \to e$, nghĩa là một họ phần tử của $R(e)(c)$. Điều kiện đối nón nói rằng họ này là một phép biến đổi tự nhiên $P \Rightarrow R(e)$, và @exr:kan-yoneda-unique kiểm tra các chi tiết.

Với ý 3, viết $P$ dưới dạng đối giới hạn @eq:kan-density. Khi đó $L(P) \cong \operatorname{colim} L(\mathsf{y}(c)) \cong \operatorname{colim} F(c)$, và các đẳng cấu này tự nhiên theo $P$.
:::

::: lean thm:kan-yoneda-extension
:::

Ý 3 nói rằng $[\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$ là đối đầy đủ hóa tự do của $\mathcal{C}$: một hàm tử từ nó bảo toàn đối giới hạn được xác định bởi các giá trị của nó trên các tiền bó biểu diễn được. @fig:kan-yoneda-extension tính một mở rộng.

::: figure fig:kan-yoneda-extension {fig=f6-kan-yoneda-extension width=0.95}
Mở rộng dọc theo phép nhúng Yoneda, cho phạm trù có hai cấu xạ $s, t \colon 0 \to 1$. Bên trái: một tiền bó $P$ trên phạm trù này là một đồ thị có hướng, với tập đỉnh $P(0)$, tập cạnh $P(1)$, và các ánh xạ $P(s)$ và $P(t)$ cho nguồn và đích của mỗi cạnh. Tam giác có $3$ đỉnh và $3$ cạnh. Bên phải: hàm tử $F$ biến $0$ thành một điểm, $1$ thành đoạn $[0, 1]$, và $s$ và $t$ thành hai đầu mút của đoạn này. Khi đó $\operatorname{Lan}_{\mathsf{y}} F$ dán một đoạn cho mỗi cạnh vào các điểm của hai đỉnh của cạnh đó, và biến tam giác thành một đường tròn. Chương trình dựng phạm trù các phần tử của tam giác, với $6$ vật và $6$ cấu xạ không phải là cấu xạ đồng nhất. Nó kiểm tra rằng không gian dán được là liên thông, có đặc trưng Euler $0$ và có hai đầu mút tại mỗi điểm.
:::

Sau đây là ba ví dụ.

1. *Hàm tử đồng nhất.* Với $F = \mathsf{y}$, đối giới hạn @eq:kan-realization là $P$ theo @thm:kan-density. Vậy $\operatorname{Lan}_{\mathsf{y}} \mathsf{y}$ là hàm tử đồng nhất, và $R$ là hàm tử đồng nhất, vì $R(Q)(c) = \operatorname{Nat}(\mathsf{y}(c), Q) \cong Q(c)$.
2. *Đồ thị và không gian.* Với $F$ như trong @fig:kan-yoneda-extension, $\operatorname{Lan}_{\mathsf{y}} F$ biến một đồ thị thành không gian có một điểm cho mỗi đỉnh và một đoạn cho mỗi cạnh. Liên hợp phải $R$ biến một không gian $X$ thành đồ thị có các điểm của $X$ làm đỉnh và các đường đi $[0, 1] \to X$ làm cạnh.
3. *Tập đơn hình.* Cho $\mathcal{C}$ là phạm trù đơn hình, với các xích $[n] = \{0 < 1 < \dots < n\}$ làm vật và các ánh xạ đơn điệu làm cấu xạ. Các tiền bó trên nó là các tập đơn hình. Với $F([n])$ là $n$-đơn hình chuẩn, $\operatorname{Lan}_{\mathsf{y}} F$ là hiện thực hình học, và $R$ là phức kỳ dị của một không gian. Với $F([n])$ là xích $[n]$ xem như một phạm trù, $R$ biến một phạm trù nhỏ thành thần kinh của nó.

Thần kinh là điểm xuất phát của các phương pháp đơn hình trong G5.

::: check chk:kan-density
1. Cho $P$ là tiền bó trên $\mathsf{2}$ với $P(1) = \{a, a'\}$ và $P(0) = \{b\}$. Liệt kê các vật của $\operatorname{el}(P)$ và các cấu xạ của nó không phải là cấu xạ đồng nhất.
2. Cho $P$ là đồ thị có một đỉnh và một khuyên. Mô tả $(\operatorname{Lan}_{\mathsf{y}} F)(P)$ với $F$ như trong @fig:kan-yoneda-extension.
3. Với hàm tử đồ thị $F$ của @fig:kan-yoneda-extension, mô tả các cạnh của $R(X)$ đi từ một đỉnh $x$ tới chính nó.
:::
