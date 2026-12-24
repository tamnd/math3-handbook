---
title: "Phương pháp nhóm nhỏ"
source: content/A8-representations-of-finite-groups/06-mackey-theory/05-mck-little-group.md
source_hash: "e5b63d86"
translator: agent
reviewed_by: ""
---

Nhiều nhóm trong cuốn sách này là tích nửa trực tiếp $G = A \rtimes H$ với $A$ abel: các nhóm nhị diện, $A_4$, $S_4$, $F_{20}$ và các nhóm afin. Với chúng, tương ứng Clifford trở thành một quy trình hoàn chỉnh. Các đặc trưng của $A$ là tuyến tính, và $H$ hoán vị chúng. Mỗi quỹ đạo, cùng với các đặc trưng bất khả quy của nhóm con ổn định của nó, cho các đặc trưng bất khả quy của $G$.

## Phương pháp

Cho $A$ là một nhóm con chuẩn tắc abel của $G$, và $H$ là một nhóm con với $A \cap H = 1$ và $AH = G$. Theo A3, @thm:sdp-internal-semidirect, $G \cong A \rtimes H$, và mỗi $g \in G$ viết được thành $ah$ với đúng một cặp $a \in A$, $h \in H$. Đặt $\hat A = \operatorname{Irr}(A)$, một tập gồm $|A|$ đặc trưng tuyến tính (@thm:rgal-abelian-degree-one, @thm:chor-basis). Nhóm $H$ tác động lên $\hat A$ bởi ${}^h\lambda(a) = \lambda(h^{-1}ah)$, và mỗi phần tử của $A$ giữ cố định mỗi $\lambda$, vì $A$ abel. Vậy $I_G(\lambda) = AH_\lambda$, trong đó $H_\lambda$ là nhóm con ổn định của $\lambda$ trong $H$.

::: theorem thm:mck-little-group (Phương pháp nhóm nhỏ) {lean="none: Mathlib chưa có lý thuyết Clifford, và chứng minh được để lại cho một lượt sau"}
Cho $G = A \rtimes H$ với $A$ abel. Gọi $\lambda_1, \dots, \lambda_r$ là các đại diện của các quỹ đạo của $H$ trên $\hat A$. Gọi $H_i$ là nhóm con ổn định của $\lambda_i$ trong $H$, và đặt $G_i = AH_i$.

1. Hàm $\tilde\lambda_i(ah) = \lambda_i(a)$, với $a \in A$ và $h \in H_i$, là một đặc trưng tuyến tính của $G_i$.
2. Với $\rho \in \operatorname{Irr}(H_i)$, đặt $\tilde\rho(ah) = \rho(h)$ trên $G_i$. Khi đó $\theta_{i, \rho} = \operatorname{Ind}_{G_i}^G(\tilde\lambda_i\tilde\rho)$ bất khả quy, có bậc $[H : H_i]\rho(1)$.
3. Mỗi đặc trưng bất khả quy của $G$ là $\theta_{i, \rho}$ với đúng một cặp $(i, \rho)$.
:::

Các nhóm con $H_i$ là các nhóm nhỏ, và định lý này là **phương pháp nhóm nhỏ**. Nó bắt nguồn từ Wigner và Mackey [@serre1977, Section 8.2].

::: proof
Với phần 1, lấy $a, a' \in A$ và $h, h' \in H_i$. Khi đó $(ah)(a'h') = a(ha'h^{-1}) \cdot hh'$, và $\lambda_i(ha'h^{-1}) = {}^{h^{-1}}\lambda_i(a') = \lambda_i(a')$, vì $h^{-1} \in H_i$. Vậy $\tilde\lambda_i$ có tính nhân. Hàm $\tilde\rho$ là nâng của $\rho$ dọc theo $G_i \to G_i/A \cong H_i$, nên nó bất khả quy theo @prop:ctab-lift.

Theo Mục 6.4, $I_G(\lambda_i) = G_i$. Theo @prop:mck-clifford-correspondence, chỉ cần chứng minh rằng $\rho \mapsto \tilde\lambda_i\tilde\rho$ là một song ánh từ $\operatorname{Irr}(H_i)$ lên $\operatorname{Irr}(G_i \mid \lambda_i)$. Vì $|\tilde\lambda_i(g)| = 1$, chuẩn của $\tilde\lambda_i\tilde\rho$ bằng chuẩn $1$ của $\tilde\rho$. Vậy $\tilde\lambda_i\tilde\rho$ bất khả quy, và thu hẹp của nó về $A$ là $\rho(1)\lambda_i$. Ánh xạ này là đơn ánh, vì $\tilde\lambda_i$ không triệt tiêu tại điểm nào. Lấy $\eta \in \operatorname{Irr}(G_i \mid \lambda_i)$. Đặc trưng $\lambda_i$ bất biến trong $G_i$, nên $\operatorname{Res}_A\eta = e\lambda_i$ theo @thm:mck-clifford. Khi đó $\eta' = \eta\overline{\tilde\lambda_i}$ bất khả quy, và $\eta'(a) = e = \eta'(1)$ với $a \in A$. Vậy $A \subseteq \ker\eta'$ (@def:ctab-kernel), và $\eta' = \tilde\rho$ với một $\rho \in \operatorname{Irr}(H_i)$ nào đó theo @prop:ctab-lift. Do đó $\eta = \tilde\lambda_i\tilde\rho$.

Với phần 3, lấy $\chi \in \operatorname{Irr}(G)$. Có một $\lambda \in \hat A$ là thành phần của $\operatorname{Res}_A\chi$. Theo @thm:mck-clifford các thành phần lập thành một quỹ đạo, nên $\chi$ nằm trên đúng một $\lambda_i$. Khi đó $\chi = \theta_{i, \rho}$ với đúng một $\rho$, theo song ánh ở trên.
:::

Các bậc khớp với phép đếm. Quỹ đạo của $\lambda_i$ có $[H : H_i]$ phần tử, nên
$$ \sum_{i, \rho}\theta_{i, \rho}(1)^2 = \sum_i [H : H_i]^2\sum_{\rho}\rho(1)^2 = \sum_i [H : H_i]^2|H_i| = |H|\sum_i [H : H_i] = |H|\,|A|, $$
và đó là $|G|$, đúng như @cor:chor-sum-squares đòi hỏi.

## Bốn ví dụ

Các nhóm nhị diện. Ở đây $D_n = C_n \rtimes \langle s \rangle$, và $s$ biến $\lambda_k$ thành $\lambda_{-k}$ (Mục 6.3). Với $n$ lẻ, các quỹ đạo là $\{\lambda_0\}$ và $(n - 1)/2$ cặp. Đặc trưng bất động $\lambda_0$ có nhóm nhỏ $C_2$, cho $2$ đặc trưng tuyến tính, và mỗi cặp cho một đặc trưng bậc $2$. Với $n$ chẵn, $\lambda_{n/2}$ cũng bất động. Điều này cho $4$ đặc trưng tuyến tính và $(n - 2)/2$ đặc trưng bậc $2$. Với $n = 6$, $4 + 2 \cdot 4 = 12$.

Nhóm $A_4 = V_4 \rtimes \langle (1\ 2\ 3) \rangle$. Các quỹ đạo trên $\hat V_4$ là $\{1\}$ và $\{\mu_1, \mu_2, \mu_3\}$ (Mục 6.4). Quỹ đạo thứ nhất có nhóm nhỏ $C_3$, với $3$ đặc trưng tuyến tính, và chúng cho $1, \lambda, \bar\lambda$. Quỹ đạo thứ hai có nhóm nhỏ $1$, và cho $\operatorname{Ind}_{V_4}^{A_4}\mu_1 = \psi$ có bậc $3$.

Nhóm $S_4 = V_4 \rtimes S_3$, với $S_3$ là nhóm con ổn định của điểm $4$. Quỹ đạo $\{1\}$ có nhóm nhỏ $S_3$, và các đặc trưng $1, \operatorname{sgn}$ cùng đặc trưng bậc $2$ của nó nâng lên thành $1$, $\operatorname{sgn}$ và $\chi_2$. Quỹ đạo $\{\mu_1, \mu_2, \mu_3\}$ có một nhóm nhỏ cấp $2$, và hai đặc trưng của nhóm này cho hai đặc trưng bậc $3 \cdot 1 = 3$, đó là $\chi_3$ và $\chi_3'$. Các bậc là $1, 1, 2, 3, 3$, đúng bảng của Chương 4.

Nhóm $F_{20} = T \rtimes C_4$, với $C_4 = \{x \mapsto ax\}$. Như trong Mục 6.3, $x \mapsto ax$ biến đặc trưng $\theta_c(x \mapsto x + b) = \zeta^{cb}$ thành $\theta_{c/a}$. Với $a = 2$ đây là $c \mapsto 3c$, chu trình $1 \to 3 \to 4 \to 2 \to 1$ (@fig:mck-little-group). Quỹ đạo $\{\theta_0\}$ cho $4$ đặc trưng tuyến tính của $C_4$, và quỹ đạo gồm bốn đặc trưng còn lại có nhóm nhỏ $1$. Nó cho một đặc trưng bậc $4$.

::: figure fig:mck-little-group {fig=a8-mck-little-group width=0.8}
Năm đặc trưng $\theta_c$ của $T \cong C_5$, đặt tại các giá trị $\theta_c(x \mapsto x + 1) = \zeta^c$ trên đường tròn đơn vị. Phần tử $x \mapsto 2x$ của $F_{20}$ biến $\theta_c$ thành $\theta_{3c}$, và các mũi tên cho thấy chu trình độ dài $4$ này. Vậy $C_4$ có hai quỹ đạo: $\{\theta_0\}$, với nhóm nhỏ $C_4$, và bốn đặc trưng còn lại, với nhóm nhỏ $1$.
:::

## Nhóm afin của một trường hữu hạn

Cho $F$ là một trường hữu hạn có $q$ phần tử. Nhóm afin $\operatorname{Aff}(F)$ là nhóm các ánh xạ $x \mapsto ax + b$ của $F$, với $a \ne 0$, có cấp $q(q - 1)$. Các phép tịnh tiến lập thành một nhóm con chuẩn tắc abel $A \cong (F, +)$, và các ánh xạ $x \mapsto ax$ lập thành một phần bù $H \cong F^{\times}$.

::: proposition prop:mck-affine-group (Nhóm afin) {lean="none: phát biểu liệt kê các đặc trưng bất khả quy của nhóm affine trên một trường hữu hạn, điều này cần phương pháp nhóm nhỏ và được để lại cho một lượt sau"}
Cho $q \ge 3$. Nhóm $\operatorname{Aff}(F)$ có $q - 1$ đặc trưng tuyến tính, nhận giá trị $1$ trên các phép tịnh tiến, và thêm một đặc trưng bất khả quy $\psi_{q-1}$, có bậc $q - 1$. Giá trị của nó là $q - 1$ tại $1$, $-1$ tại mỗi phép tịnh tiến $x \mapsto x + b$ với $b \ne 0$, và $0$ tại mỗi ánh xạ với $a \ne 1$.
:::

::: proof
Gọi $\tau$ là một đặc trưng tuyến tính của $(F, +)$ khác $1$. Nó tồn tại vì $|\hat A| = q \ge 2$. Với $c \in F$ đặt $\tau_c(b) = \tau(cb)$. Nếu $\tau_c = \tau_{c'}$ với $c \ne c'$, thì $\tau((c - c')b) = 1$ với mọi $b$, và $(c - c')b$ chạy khắp $F$, nên $\tau = 1$. Điều này sai. Vậy $q$ đặc trưng $\tau_c$ đôi một phân biệt, và $\hat A = \{\tau_c : c \in F\}$.

Gọi $h$ là ánh xạ $x \mapsto ax$, và $t_b$ là ánh xạ $x \mapsto x + b$. Khi đó $h^{-1}t_bh = t_{a^{-1}b}$, nên ${}^h\tau_c = \tau_{c/a}$. Các quỹ đạo của $H$ là $\{\tau_0\}$, với nhóm nhỏ $H$, và tập gồm $q - 1$ đặc trưng $\tau_c$ với $c \ne 0$, với nhóm nhỏ $1$. Theo @thm:mck-little-group, quỹ đạo thứ nhất cho $q - 1$ đặc trưng tuyến tính của nhóm abel $H$, được nâng lên $G$. Quỹ đạo thứ hai cho $\psi_{q-1} = \operatorname{Ind}_A^G\tau_1$, có bậc $q - 1$.

Về các giá trị, $A$ chuẩn tắc, nên $\psi_{q-1} = 0$ bên ngoài $A$ theo @thm:indr-induced-character. Các ánh xạ $x \mapsto ax$ là hệ đại diện của các lớp kề của $A$, nên theo dạng lớp kề $(\ast)$ của Mục 6.2,
$$ \psi_{q-1}(t_b) = \sum_{a \ne 0}\tau(a^{-1}b) = \sum_{c \ne 0}\tau(c) = -1 \qquad (b \ne 0), $$
vì $\sum_{c \in F}\tau(c) = |F|\langle \tau, 1 \rangle = 0$.
:::

Với $q = 5$ đây lại là bảng của $F_{20}$. Với $q = 7$, $\operatorname{Aff}(\mathbb{Z}/7)$ có cấp $42$, với $6$ đặc trưng tuyến tính và một đặc trưng bậc $6$, và $6 \cdot 1 + 36 = 42$. Nhóm này tác động lên $7$ điểm của $\mathbb{Z}/7$ (@fig:mck-affine). Nhóm con ổn định của $0$ là $H$, và nó tác động lên $6$ điểm còn lại như $F^{\times}$ tác động lên chính nó, không có điểm bất động. Vậy tác động là bắc cầu kép, và $\psi_6 = \pi - 1$ theo @thm:indr-doubly-transitive.

::: figure fig:mck-affine {fig=a8-mck-affine width=0.95}
Nhóm afin của $\mathbb{Z}/7$ tác động lên $7$ điểm. Bên trái: phép tịnh tiến $x \mapsto x + 1$ di chuyển mọi điểm, theo một chu trình độ dài $7$. Bên phải: ánh xạ $x \mapsto 3x$ giữ cố định $0$ và di chuyển sáu điểm còn lại theo chu trình $1 \to 3 \to 2 \to 6 \to 4 \to 5 \to 1$, vì $3$ sinh ra $(\mathbb{Z}/7)^{\times}$.
:::

::: check chk:mck-little-group
1. Dùng phương pháp nhóm nhỏ để tìm các bậc của các đặc trưng bất khả quy của $D_4$.
2. Cho $G = A \times H$ là một tích trực tiếp với $A$ abel. Các quỹ đạo và các nhóm nhỏ là gì?
3. Nhóm $\operatorname{Aff}(F)$ có bao nhiêu đặc trưng bất khả quy? So sánh với số lớp của nó.
:::
