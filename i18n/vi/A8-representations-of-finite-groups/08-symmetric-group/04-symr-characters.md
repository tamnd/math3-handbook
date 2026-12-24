---
title: "Các đặc trưng bất khả quy"
source: content/A8-representations-of-finite-groups/08-symmetric-group/04-symr-characters.md
source_hash: "e60a30dc"
translator: agent
reviewed_by: ""
---

Viết $\varepsilon = \operatorname{sgn}$ cho đặc trưng dấu của $S_n$. Với một phân hoạch $\mu$, công thức tích @prop:indr-push-pull với $\psi = 1$ và $\varphi = \varepsilon$ cho
$$ \varepsilon\xi^\mu = \varepsilon \cdot \operatorname{Ind}_{S_\mu}^{S_n} 1 = \operatorname{Ind}_{S_\mu}^{S_n}(\operatorname{Res}_{S_\mu}\varepsilon) . $$
Vậy $\varepsilon\xi^\mu$ được cảm sinh từ đặc trưng dấu của $S_\mu$. Mục này so sánh $\xi^\lambda$ với $\varepsilon\xi^{\mu'}$ bằng công thức Mackey, và câu trả lời gọi tên mọi đặc trưng bất khả quy của $S_n$.

## Lớp kép của nhóm con Young

Cho $\lambda$ có các khối $R_1, \dots, R_k$ và cho $\nu$ có các khối $B_1, \dots, B_l$, như trong @sec:symr-young-modules. Với $s \in S_n$, cho $A(s)$ là ma trận cỡ $k \times l$ với các phần tử
$$ A(s)_{ij} = |s(R_i) \cap B_j| . $$
Hàng $i$ của $A(s)$ có tổng $|s(R_i)| = \lambda_i$, và cột $j$ có tổng $|B_j| = \nu_j$.

::: lemma lem:symr-double-cosets (Lớp kép của nhóm con Young) {lean="none: phát biểu là một sự kiện tổ hợp về các phân hoạch và các cách điền số, chứng minh của nó dài và được để lại cho một lượt sau"}
Cho $\lambda$ và $\nu$ là các phân hoạch của $n$.

1. Quy tắc $S_\nu s S_\lambda \mapsto A(s)$ là một song ánh từ $S_\nu \backslash S_n / S_\lambda$ lên tập các ma trận số nguyên không âm có các tổng hàng $\lambda_1, \dots, \lambda_k$ và các tổng cột $\nu_1, \dots, \nu_l$.
2. Nhóm $S_\nu \cap sS_\lambda s^{-1}$ gồm các hoán vị ánh xạ mỗi tập $s(R_i) \cap B_j$ lên chính nó. Cấp của nó là $\prod_{i, j} A(s)_{ij}!$.
:::

::: proof
1. Cho $x \in S_\nu$ và $h \in S_\lambda$. Khi đó $(xsh)(R_i) = x(s(R_i))$, và $x$ ánh xạ $B_j$ lên chính nó, nên $|xs(R_i) \cap B_j| = |s(R_i) \cap B_j|$. Vậy quy tắc này được định nghĩa tốt. Cho $A(s) = A(t)$. Với mỗi $j$, các tập $s(R_i) \cap B_j$ và các tập $t(R_i) \cap B_j$, với $i = 1, \dots, k$, cắt $B_j$ thành các mảnh có cùng các cỡ. Vậy có $x \in S_\nu$ ánh xạ $s(R_i) \cap B_j$ lên $t(R_i) \cap B_j$ với mọi $i$ và $j$. Khi đó $xs(R_i) = t(R_i)$ với mọi $i$, nên $h = t^{-1}xs$ nằm trong $S_\lambda$, và $t = xsh^{-1}$ nằm trong $S_\nu sS_\lambda$. Vậy quy tắc này là đơn ánh. Với một ma trận $A$ có các tổng đã cho, cắt mỗi $B_j$ thành các mảnh $P_{ij}$ với $|P_{ij}| = A_{ij}$, và đặt $Q_i = \bigcup_j P_{ij}$. Khi đó $|Q_i| = \lambda_i$, nên có $s$ với $s(R_i) = Q_i$, và $A(s) = A$.
2. Nhóm $sS_\lambda s^{-1}$ là nhóm con ổn định của tất cả các tập $s(R_i)$. Một hoán vị giữ cố định mọi $s(R_i)$ và mọi $B_j$ như các tập hợp đúng khi nó giữ cố định mọi giao của chúng như các tập hợp. Các hoán vị của mỗi giao có thể được chọn tự do, và điều này cho cấp.
:::

## Thành phần chung

::: theorem thm:symr-unique-common (Một thành phần chung) {lean="none: chứng minh cần các tích vô hướng của các đặc trưng hoán vị Young và việc dựng các đặc trưng chi^lambda, phần này dài và được để lại cho một lượt sau"}
Cho $\lambda$ và $\mu$ là các phân hoạch của $n$.

1. $\langle \xi^\lambda, \varepsilon\xi^{\mu'} \rangle$ là số các ma trận với các phần tử $0$ và $1$, các tổng hàng $\lambda_1, \lambda_2, \dots$ và các tổng cột $\mu'_1, \mu'_2, \dots$.
2. Nếu $\langle \xi^\lambda, \varepsilon\xi^{\mu'} \rangle \ne 0$, thì $\mu \trianglerighteq \lambda$.
3. $\langle \xi^\lambda, \varepsilon\xi^{\lambda'} \rangle = 1$. Vậy $\xi^\lambda$ và $\varepsilon\xi^{\lambda'}$ có đúng một thành phần bất khả quy chung, và thành phần này xuất hiện một lần trong mỗi đặc trưng.
:::

::: proof
1. Đặt $H = S_\lambda$ và $K = S_{\mu'}$, và cho $S$ là một hệ đại diện của $K \backslash S_n / H$. Theo @cor:mck-intertwining với $\psi = 1$ và $\varphi = \operatorname{Res}_K\varepsilon$,
$$ \langle \xi^\lambda, \varepsilon\xi^{\mu'} \rangle = \sum_{s \in S}\langle 1, \varepsilon \rangle_{K_s}, \qquad K_s = K \cap sHs^{-1} . $$
Theo @lem:symr-double-cosets với $\nu = \mu'$, $K_s$ hoán vị mỗi tập $s(R_i) \cap B_j$ theo mọi cách. Nếu một trong các tập này có hai phần tử, $K_s$ chứa một phép chuyển vị, nên $\varepsilon$ không tầm thường trên $K_s$, và $\langle 1, \varepsilon \rangle_{K_s} = 0$ theo @thm:chor-orthogonality. Ngược lại thì $K_s = 1$ và số hạng bằng $1$. Vậy tổng đếm các lớp kép mà $A(s)$ là một ma trận gồm các số $0$ và $1$. Theo phần 1 của bổ đề, đây là số các ma trận như vậy.
2. Theo phần 1 có một ma trận $A$ gồm các số $0$ và $1$ với các tổng hàng và tổng cột này. Lấy $s$ với $A(s) = A$. Cho $t$ là cách điền của $\lambda$ với các số của $s(R_i)$ trong hàng $i$. Cột $j$ của $\mu$ có $\mu'_j = |B_j|$ ô, nên có một cách điền $u$ của $\mu$ với các số của $B_j$ trong cột $j$. Vì $A$ có các phần tử $0$ và $1$, hai số trong một hàng của $t$ không bao giờ nằm trong một cột của $u$. Theo @lem:symr-row-column, $\mu \trianglerighteq \lambda$.
3. Cho $\mu = \lambda$. Biểu đồ cho một ma trận như vậy: $A_{ij} = 1$ khi $j \le \lambda_i$, và bằng $0$ trong các trường hợp khác. Ngược lại, với mọi ma trận như vậy, phần 2 của @lem:symr-row-column áp dụng được cho các cách điền $t$ và $u$ ở trên. Vậy hàng $i$ của $t$ gặp đúng các cột $1, \dots, \lambda_i$ của $u$, và $A$ là biểu đồ. Vậy số này bằng $1$. Bây giờ viết $\xi^\lambda = \sum_\chi m_\chi\chi$ và $\varepsilon\xi^{\lambda'} = \sum_\chi n_\chi\chi$, với các tổng chạy trên $\operatorname{Irr}(S_n)$. Khi đó $\sum_\chi m_\chi n_\chi = 1$ với mọi $m_\chi, n_\chi \ge 0$ là số nguyên. Vậy có đúng một $\chi$ có $m_\chi n_\chi \ne 0$, và với nó $m_\chi = n_\chi = 1$.
:::

Ta viết $\chi^\lambda$ cho thành phần chung của $\xi^\lambda$ và $\varepsilon\xi^{\lambda'}$. Với $\lambda = (2, 2)$ ta có $\lambda' = (2, 2)$ và $\xi^{(2, 2)} = 1 + \chi_3 + \chi_2$ từ @sec:symr-young-modules. Phép xoắn dấu cho $\operatorname{sgn} + \chi_3' + \chi_2$, nên $\chi^{(2, 2)} = \chi_2$.

::: theorem thm:symr-irreducibles (Các đặc trưng bất khả quy của $S_n$) {lean="none: chứng minh cần các tích vô hướng của các đặc trưng hoán vị Young và việc dựng các đặc trưng chi^lambda, phần này dài và được để lại cho một lượt sau"}
Các đặc trưng $\chi^\lambda$, với $\lambda$ chạy trên các phân hoạch của $n$, đôi một phân biệt, và chúng là tất cả các đặc trưng bất khả quy của $S_n$.
:::

::: proof
Cho $\chi^\lambda = \chi^\mu$. Đặc trưng này là một thành phần của $\xi^\lambda$ và của $\varepsilon\xi^{\mu'}$, nên $\langle \xi^\lambda, \varepsilon\xi^{\mu'} \rangle \ge 1$. Theo @thm:symr-unique-common, $\mu \trianglerighteq \lambda$. Tương tự $\lambda \trianglerighteq \mu$, nên $\lambda = \mu$. Vậy ta có $p(n)$ đặc trưng bất khả quy phân biệt. Theo @prop:symr-class-count không còn đặc trưng nào khác.
:::

## Phân hoạch liên hợp

Phép liên hợp phân hoạch ứng với phép xoắn dấu của đặc trưng (@fig:symr-conjugate).

::: proposition prop:symr-conjugate (Đặc trưng tầm thường, đặc trưng dấu, đặc trưng chuẩn và phép liên hợp) {lean="none: chứng minh cần các tích vô hướng của các đặc trưng hoán vị Young và việc dựng các đặc trưng chi^lambda, phần này dài và được để lại cho một lượt sau"}
Cho $n \ge 2$, và cho $\pi$ là đặc trưng hoán vị của $S_n$ trên $\{1, \dots, n\}$.

1. $\chi^{(n)} = 1$ và $\chi^{(1^n)} = \varepsilon$.
2. $\chi^{(n - 1, 1)} = \pi - 1$, đặc trưng của biểu diễn chuẩn (@prop:rgal-sign-standard).
3. $\chi^{\lambda'} = \varepsilon\chi^\lambda$ với mọi phân hoạch $\lambda$ của $n$.
:::

::: figure fig:symr-conjugate {fig=a8-symr-conjugate width=0.95}
Biểu đồ của $\lambda = (4, 2, 1)$ và ảnh phản xạ của nó qua đường chéo, là biểu đồ của $\lambda' = (3, 2, 1, 1)$. Phép phản xạ đổi chỗ hàng và cột, và trên đặc trưng nó là phép nhân với dấu: $\chi^{\lambda'} = \varepsilon\chi^\lambda$. Các ô trên đường chéo giữ nguyên vị trí.
:::

::: proof
1. Vì $S_{(n)} = S_n$, ta có $\xi^{(n)} = 1$, và thành phần duy nhất của nó là $1$. Đặc trưng $\chi^{(1^n)}$ là một thành phần của $\varepsilon\xi^{(1^n)'} = \varepsilon\xi^{(n)} = \varepsilon$, nên nó bằng $\varepsilon$.
2. Theo @sec:symr-young-modules, $\xi^{(n - 1, 1)} = \pi$. Tác động của $S_n$ trên $n$ điểm là bắc cầu kép, nên $\pi = 1 + (\pi - 1)$ với $\pi - 1$ bất khả quy (@thm:indr-doubly-transitive). Thành phần $\chi^{(n - 1, 1)}$ của $\pi$ khác $\chi^{(n)} = 1$ theo @thm:symr-irreducibles, nên nó bằng $\pi - 1$.
3. Vì $\varepsilon^2 = 1$ và $|\varepsilon| = 1$, phép nhân với $\varepsilon$ giữ nguyên tích trong. Nó biến đặc trưng bất khả quy thành đặc trưng bất khả quy. Đặc trưng $\chi^{\lambda'}$ là một thành phần chung của $\xi^{\lambda'}$ và $\varepsilon\xi^{\lambda''} = \varepsilon\xi^\lambda$. Vậy $\varepsilon\chi^{\lambda'}$ là một thành phần chung của $\varepsilon\xi^{\lambda'}$ và $\xi^\lambda$. Theo @thm:symr-unique-common nó bằng $\chi^\lambda$, và $\chi^{\lambda'} = \varepsilon\chi^\lambda$.
:::

Điều này chứng minh các tên gọi của @sec:symr-opening. Với $S_4$, $\chi^{(3, 1)} = \pi - 1 = \chi_3$ và $\chi^{(2, 1, 1)} = \varepsilon\chi_3 = \chi_3'$, và còn lại $\chi^{(2, 2)} = \chi_2$. Với $S_3$, $\chi^{(2, 1)} = \pi - 1 = 2, 0, -1$. Khi $\lambda = \lambda'$, phần 3 nói rằng $\varepsilon\chi^\lambda = \chi^\lambda$, nên $\chi^\lambda$ triệt tiêu tại các hoán vị lẻ. Đặc trưng $\chi_2 = \chi^{(2, 2)}$ minh họa điều này.

::: check chk:symr-characters
1. Dùng @thm:symr-unique-common để tính $\langle \xi^{(3, 1)}, \varepsilon\xi^{(2, 1, 1)} \rangle$ và $\langle \xi^{(2, 2)}, \varepsilon\xi^{(3, 1)} \rangle$ với $S_4$.
2. Những $\chi^\lambda$ nào của $S_5$ triệt tiêu tại mọi hoán vị lẻ?
3. Chứng tỏ rằng $\chi^{(2, 1^{n - 2})} = \varepsilon(\pi - 1)$.
:::
