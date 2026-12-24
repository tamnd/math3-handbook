---
title: "Phần tử sinh"
source: content/G17-geometric-group-theory/10-mapping-class-groups/05-mcgs-generators.md
source_hash: "776c1b7a"
translator: agent
reviewed_by: ""
---

Các ma trận $T_a$ và $T_b$ sinh ra $\mathrm{SL}(2, \mathbb{Z})$. Thật vậy, $S = (T_aT_bT_a)^{-1}$ và $U = ST_a$ là hai phần tử sinh trong @thm:bsth-sl2. Với mỗi giống, hữu hạn phép xoắn sinh ra $\operatorname{Mod}(S_g)$. Chứng minh dùng một đồ thị liên thông gồm các đường cong.

::: lemma lem:mcgs-connected (Các đường cong cắt nhau đúng một lần) {lean="none: not in Mathlib"}
Cho $S$ có giống $g \geq 1$. Lấy các lớp đẳng luân của những đường cong không tách làm đỉnh, và nối $a$ với $b$ bằng một cạnh nếu $i(a, b) = 1$. Đồ thị này liên thông.
:::

::: proof
Cho $a$ và $b$ căng với nhau và có $n = i(a, b)$ giao điểm. Ta quy nạp theo $n$. Với $n = 1$ thì có một cạnh.

*$n = 0$.* Ta tìm một đường cong $c$ cắt $a$ đúng một lần và cắt $b$ đúng một lần. Nếu $a$ và $b$ đẳng luân với nhau, dùng @lem:mcgs-partner. Nếu không, cắt $S$ dọc theo $a$ và $b$. Nếu kết quả liên thông, thì có hai cung rời nhau như sau. Một cung đi từ phía phải của $a$ đến phía trái của $b$, và cung kia đi từ phía phải của $b$ đến phía trái của $a$. Nếu kết quả có hai mảnh, thì mỗi mảnh chứa một phía của $a$ và một phía của $b$, vì không đường cong nào trong hai đường cong tách mặt. Lấy một cung trong mỗi mảnh. Trong cả hai trường hợp, các cung tạo thành $c$.

*$n \geq 2$.* Cho $x$ và $y$ là hai giao điểm liên tiếp dọc theo $b$, và cho $\beta$ là cung của $b$ ở giữa chúng. Cho $a$ và $b$ các hướng.

Nếu các dấu tại $x$ và $y$ bằng nhau, cho $c$ gồm $\beta$ và một cung của $a$ từ $y$ đến $x$, được đẩy ra khỏi $a$ và $b$ một chút. Khi đó $c$ cắt $a$ đúng một lần, nên $c$ không tách và $i(a, c) = 1$. Nó cắt $b$ nhiều nhất $n - 1$ lần. Theo giả thiết quy nạp, $c$ được nối với $b$.

Nếu các dấu ngược nhau, thì $\beta$ rời $a$ và trở lại ở cùng một phía. Các điểm $x, y$ chia $a$ thành hai cung $\alpha_1, \alpha_2$. Cho $c_j$ gồm $\beta$ và $\alpha_j$, được đẩy về phía này của $a$. Khi đó $c_j$ rời với $a$, và nó cắt $b$ nhiều nhất $n - 2$ lần. Với các hướng thích hợp, các lớp của $c_1$ và $c_2$ trong đồng điều của mặt đóng $S_g$ có tổng là $a \neq 0$. Vậy một trong hai lớp khác $0$, và $c_j$ này không tách. Theo trường hợp $n = 0$, nó được nối với $a$, và theo giả thiết quy nạp, nó được nối với $b$.
:::

Để đi từ một mặt sang một mặt khác, ta cần một định lý mà ta không chứng minh [@farbmargalit2012]. Phần 1 là của Birman [@birman1969].

::: theorem thm:mcgs-birman (Các dãy khớp của Birman, phát biểu mà không chứng minh) {lean="none: not in Mathlib"}
1. Cho $S \setminus P$ có đặc trưng Euler âm, và cho $x \in S \setminus (\partial S \cup P)$. Cho $S^x$ là $S$ có thêm điểm đánh dấu $x$. Khi đó ánh xạ $\operatorname{PMod}(S^x) \to \operatorname{PMod}(S)$ quên $x$ là toàn ánh, và hạt nhân của nó đẳng cấu với $\pi_1(S \setminus P, x)$. Một vòng đơn $\gamma$ biến thành $T_{\gamma_1}T_{\gamma_2}^{-1}$ hoặc thành phần tử nghịch đảo của nó, với $\gamma_1, \gamma_2$ là hai đường cong biên của một hình vành khăn mỏng quanh $\gamma$.
2. Cho $d$ là một đường tròn của $\partial S$, và cho $S^\circ$ là $S$ với một đĩa có một điểm đánh dấu được dán vào $d$. Khi đó $\operatorname{PMod}(S) \to \operatorname{PMod}(S^\circ)$ là toàn ánh, và hạt nhân của nó được sinh bởi phép xoắn dọc theo một đường cong song song với $d$.
:::

Bạn có thể thấy công thức này như sau: đẩy $x$ một vòng quanh $\gamma$, và cho chuyển động đẩy yếu dần về phía các mép của hình vành khăn. Khi đó hai nửa của nó bị xoắn theo hai chiều ngược nhau.

::: theorem thm:mcgs-dehn-lickorish (Dehn, Lickorish) {lean="none: not in Mathlib"}
Với $g \geq 1$ và $n \geq 0$, nhóm $\operatorname{PMod}(S_{g,n})$ được sinh bởi hữu hạn phép xoắn Dehn dọc theo các đường cong không tách. Nói riêng, $\operatorname{Mod}(S_g)$ hữu hạn sinh.
:::

::: proof
*Bước đầu.* Với $(g, n) = (1, 0)$ và $(1, 1)$, nhóm này là $\mathrm{SL}(2, \mathbb{Z})$ theo @thm:mcgs-torus, và $T_a, T_b$ sinh ra nó.

*Từ $n$ đến $n + 1$.* Cho khẳng định đúng với $(g, n) \neq (1, 0)$, nên đặc trưng Euler $2 - 2g - n$ âm. Ta có thể chọn các đường cong của các phần tử sinh tránh điểm mới $x$, nên các phép xoắn của chúng nâng lên được $S_{g,n+1}$. Còn lại, ta phải sinh ra hạt nhân $\pi_1(S_g \setminus P, x)$. Nhóm này được sinh bởi các vòng đơn $\alpha_1, \beta_1, \dots, \alpha_g, \beta_g$ không tách $S_g$, và bởi các vòng đơn $\delta_j$ quanh các điểm đánh dấu. Ta thay $\delta_j$ bởi một vòng đơn cho $\alpha_1\delta_j$. Trong $S_g$, vòng này có lớp của $\alpha_1$, nên nó cũng không tách. Theo @thm:mcgs-birman, mỗi vòng trong các vòng này biến thành một tích của hai phép xoắn dọc theo các đường cong có cùng lớp.

*Từ $g - 1$ đến $g$, với $n = 0$ và $g \geq 2$.* Cho $a, b$ cắt nhau đúng một lần trong $S_g$. Cắt dọc theo $a$, và cho $S'$ là kết quả, có giống $g - 1$ và hai đường tròn biên. Nếu ta dán các đĩa có điểm đánh dấu vào chúng, ta được $S_{g-1,2}$. Theo giả thiết quy nạp và phần 2 của @thm:mcgs-birman, dùng hai lần, hữu hạn phép xoắn sinh ra $\operatorname{PMod}(S')$. Đó là các phép xoắn dọc theo những đường cong không tách $S'$, và các phép xoắn dọc theo hai đường tròn. Nếu ta dán lại hai đường tròn, thì hai phép xoắn sau trở thành $T_a$. Cho $G_0 \subseteq \operatorname{Mod}(S_g)$ là nhóm con được sinh bởi ảnh của mọi phép xoắn này và bởi $T_b$.

Một lớp $f$ thỏa mãn $f(a) = a$ và bảo toàn hướng của $a$ thì có thể được di chuyển để cố định mỗi điểm của $a$. Khi đó nó bảo toàn các phía của $a$ và đến từ $\operatorname{PMod}(S')$, nên $f \in G_0$. Phần tử $(T_aT_bT_a)^2 \in G_0$ đảo ngược $a$. Vậy $G_0$ chứa mỗi $f$ với $f(a) = a$.

Bây giờ cho $f \in \operatorname{Mod}(S_g)$. Theo @lem:mcgs-connected, có các đường cong $a = v_0, v_1, \dots, v_m = f(a)$ với $i(v_{j}, v_{j+1}) = 1$. Ta chứng tỏ bằng quy nạp rằng $v_j = h_j(a)$ với một $h_j \in G_0$. Đường cong $h_j^{-1}(v_{j+1})$ cắt $a$ đúng một lần. Theo @prop:mcgs-change, có $\varphi$ với $\varphi(a) = a$ và $\varphi(b) = h_j^{-1}(v_{j+1})$, và $\varphi \in G_0$. Theo @prop:mcgs-braid-relation, $v_{j+1} = h_j\varphi(b) = h_j\varphi T_aT_b(a)$, nên lấy $h_{j+1} = h_j\varphi T_aT_b$. Cuối cùng, $h_m^{-1}f$ bảo toàn $a$, nên nó thuộc $G_0$, và $f$ cũng vậy.
:::

Dehn đã tìm ra một tập hữu hạn gồm các phép xoắn sinh ra nhóm này [@dehn1938], và Lickorish đã tìm ra một tập có $3g - 1$ phần tử [@lickorish1964]. Humphries đã chứng tỏ rằng $2g + 1$ phép xoắn của @fig:mcgs-chain là đủ, và rằng không có số phép xoắn nhỏ hơn nào sinh ra $\operatorname{Mod}(S_g)$ với $g \geq 2$ [@humphries1979]. Trong @exr:mcgs-humphries, bạn đi từ các phần tử sinh của Lickorish đến các phần tử sinh của Humphries.

::: figure fig:mcgs-chain {fig=g17-mcgs-chain width=1.0}
Họ $2g + 1$ đường cong của Humphries, ở đây với $g = 4$. Các đường cong kề nhau trong dây chuyền $b_1, a_1, c_1, a_2, c_2, a_3, c_3, a_4$ cắt nhau đúng một lần, và $b_2$ cắt $a_2$ đúng một lần. Mọi cặp khác đều rời nhau.
:::

::: check chk:mcgs-generators
1. Vì sao bước từ $n$ đến $n + 1$ không bắt đầu tại $(1, 0)$, và vì sao ta không mất gì?
2. Trong chứng minh của @lem:mcgs-connected, bạn được đường cong $c$ nào trên mặt xuyến với các hệ số góc $\frac10$ và $\frac12$?
:::
