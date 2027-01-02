---
title: "Biểu diễn và nhóm con ổn định"
source: content/A11-algebraic-groups/01-affine-group-schemes/04-agsc-representations.md
source_hash: "8fa2dcc9"
translator: agent
reviewed_by: ""
---

Mỗi biểu diễn hữu hạn chiều nằm bên trong một tổng trực tiếp của các bản sao của biểu diễn chính quy, và mỗi lược đồ nhóm con đóng là nhóm con ổn định của một không gian con.

## Đối môđun và biểu diễn chính quy

Theo @thm:tnag-comodules, một biểu diễn của $G$ trên $V$ là một đối môđun phải $\rho \colon V \to V \otimes A$, và $g \in G(R)$ tác động bởi $(\mathrm{id} \otimes g)\rho$ (@eq:tnag-action). Theo @thm:rphf-finiteness, mỗi phần tử của một đối môđun nằm trong một đối môđun con hữu hạn chiều. *Biểu diễn chính quy* là $A$ với $\rho = \Delta$; ở đó $g$ tác động bởi $\rho_g$, và $\rho_g\rho_h = \rho_{gh}$, vì $(\rho_g\rho_h f)(x) = f(xgh)$.

::: proposition prop:agsc-regular (Nhúng vào biểu diễn chính quy) {lean="none: Mathlib has no regular comodule embedding"}
Cho $V$ là một biểu diễn của $G$ có số chiều hữu hạn $m$, với đối tác động $\rho$. Cho $\xi_1, \dots, \xi_m$ là một cơ sở của $V^*$, và đặt
$$ \psi(v) = \big( (\xi_1 \otimes \mathrm{id})\rho(v), \dots, (\xi_m \otimes \mathrm{id})\rho(v) \big) \in A^m . $$
Khi đó $\psi$ là một ánh xạ đơn ánh giữa các biểu diễn, từ $V$ đến tổng trực tiếp $A^m$ của $m$ bản sao của biểu diễn chính quy.
:::

::: proof
Cho $e_1, \dots, e_m$ là cơ sở của $V$ đối ngẫu với các $\xi_i$, và viết $\rho(e_j) = \sum_i e_i \otimes c_{ij}$ với $c_{ij} \in A$. Khi đó $\psi(e_j) = (c_{1j}, \dots, c_{mj})$. Tính đối kết hợp, $(\rho \otimes \mathrm{id})\rho = (\mathrm{id} \otimes \Delta)\rho$, áp dụng cho $e_j$ cho
$$ \sum_{i, l} e_i \otimes c_{il} \otimes c_{lj} = \sum_i e_i \otimes \Delta(c_{ij}) , \quad \text{nên} \quad \Delta(c_{ij}) = \sum_l c_{il} \otimes c_{lj} . $$
Đối tác động của $A^m$ là $\Delta$ trên từng tọa độ. Vậy
$$ (\psi \otimes \mathrm{id})\rho(e_j) = \sum_l \psi(e_l) \otimes c_{lj} = \Big( \sum_l c_{il} \otimes c_{lj} \Big)_i = \big(\Delta(c_{ij})\big)_i , $$
và đây là đối tác động của $A^m$ áp dụng cho $\psi(e_j)$. Vậy $\psi$ là một ánh xạ đối môđun, và theo phần 2 của @thm:tnag-comodules, đó cũng là một ánh xạ giữa các biểu diễn. Luật đối đơn vị $(\mathrm{id} \otimes \varepsilon)\rho = \mathrm{id}$ cho $\varepsilon(c_{ij}) = \delta_{ij}$. Vậy $\varepsilon$ áp dụng cho các tọa độ của $\psi(v)$ cho $(\xi_1(v), \dots, \xi_m(v))$, và $\psi(v) = 0$ kéo theo $v = 0$.
:::

## Nhóm con ổn định

Với một biểu diễn $V$ và một không gian con $W$, các $g \in G(R)$ với $g(W \otimes R) = W \otimes R$ tạo thành *nhóm con ổn định* của $W$. Ví dụ, trong $\mathrm{SL}_2$, không gian $V = kc + kd$ ổn định dưới $\Delta$ theo @ex:agsc-sl2-hopf, và $\rho_g(c \otimes 1) = c \otimes a(g) + d \otimes c(g)$. Vậy nhóm con ổn định của $kc$ là nhóm tam giác trên $V((c))$, vì $a(g)d(g) = 1$ khi $c(g) = 0$. Ta theo chứng minh của [@milne2015a, Theorem 4.19].

::: proposition prop:agsc-stabilizer (Nhóm con đóng là nhóm con ổn định) {lean="none: Mathlib has no closed subgroup schemes"}
Cho $G$ là một lược đồ nhóm đại số với $A = \mathcal{O}(G)$, và $H$ là một lược đồ nhóm con đóng với iđêan $J_H \subseteq A$.

1. Có một không gian con hữu hạn chiều $V \subseteq A$ sao cho $\Delta(V) \subseteq V \otimes A$ và không gian con này chứa một tập phần tử sinh của iđêan $J_H$.
2. Cho $V$ như trong phần 1 và $W = V \cap J_H$. Khi đó với mọi $k$-đại số $R$
$$ H(R) = \{ g \in G(R) : \rho_g(W \otimes R) = W \otimes R \} = \{ g \in G(R) : \rho_g(W \otimes R) \subseteq W \otimes R \} . $$
:::

*Kế hoạch chứng minh.* Một điểm của $H$ bảo toàn $W$, vì $J_H$ là một iđêan Hopf. Ngược lại, đối đơn vị viết các phần tử của $W$ qua các hệ số ma trận mà một điểm như vậy triệt tiêu.

::: proof
*Phần 1.* Theo định lý cơ sở Hilbert, $A$ là Noether, nên $J_H$ có các phần tử sinh $h_1, \dots, h_s$. Theo @thm:rphf-finiteness, mỗi $h_i$ nằm trong một đối môđun con hữu hạn chiều $V_i$ của $(A, \Delta)$. Lấy $V = V_1 + \dots + V_s$.

*Phần 2.* Trước hết, với một không gian con hữu hạn chiều $U$ của $A$ và một không gian con bất kỳ $U'$ của $A$,
$$ (U \otimes R) \cap (U' \otimes R) = (U \cap U') \otimes R \quad \text{trong } A \otimes R . $$ {#eq:agsc-intersection}
Để thấy điều này, hãy mở rộng một cơ sở $w_1, \dots, w_a$ của $U \cap U'$ thành một cơ sở $w_1, \dots, w_b$ của $U$. Các lớp của $w_{a+1}, \dots, w_b$ trong $A/U'$ độc lập tuyến tính, vì một tổ hợp của chúng nằm trong $U'$ thì nằm trong $U \cap U'$. Vậy có các dạng tuyến tính $\lambda_j$ trên $A/U'$ với $\lambda_j(w_i) = \delta_{ij}$ với $a < i, j \leq b$. Vì $0 \to U' \to A \to A/U' \to 0$ chẻ ra, $U' \otimes R$ là hạt nhân của $A \otimes R \to (A/U') \otimes R$. Nếu $z = \sum_{i \leq b} w_i \otimes r_i$ nằm trong $U' \otimes R$, thì $\lambda_j \otimes \mathrm{id}$ gửi ảnh $0$ của phần tử này đến $r_j$, nên $r_j = 0$ với $j > a$ và $z \in (U \cap U') \otimes R$.

Cho $g \in H(R)$ và $w \in W$. Vì $J_H$ là một iđêan Hopf (@lem:agsc-closed-subgroup), $\Delta(w) \in J_H \otimes A + A \otimes J_H$, và $g$ triệt tiêu $J_H$, nên $\rho_g(w \otimes 1) = (\mathrm{id} \otimes g)\Delta(w) \in J_H \otimes R$. Ngoài ra $\Delta(w) \in V \otimes A$, nên $\rho_g(w \otimes 1) \in V \otimes R$, và theo @eq:agsc-intersection phần tử này nằm trong $W \otimes R$. Vậy $\rho_g(W \otimes R) \subseteq W \otimes R$, và điều tương tự cho $g^{-1}$ cho $W \otimes R = \rho_g\rho_{g^{-1}}(W \otimes R) \subseteq \rho_g(W \otimes R)$.

Ngược lại, cho $\rho_g(W \otimes R) \subseteq W \otimes R$. Lấy một cơ sở $e_1, \dots, e_b$ của $V$ mà $a$ phần tử đầu tiên là một cơ sở của $W$, và viết $\Delta(e_j) = \sum_i e_i \otimes a_{ij}$. Khi đó $\rho_g(e_j \otimes 1) = \sum_i e_i \otimes g(a_{ij})$ trong $R$-môđun tự do $V \otimes R$, nên $g(a_{ij}) = 0$ với $j \leq a < i$. Vì $e \in H(k)$, ta có $\varepsilon(e_i) = 0$ với $i \leq a$. Luật đối đơn vị $(\varepsilon \otimes \mathrm{id})\Delta = \mathrm{id}$ cho, với $j \leq a$,
$$ e_j = \sum_{i > a} \varepsilon(e_i)a_{ij} , \quad \text{nên} \quad g(e_j) = \sum_{i > a} \varepsilon(e_i)g(a_{ij}) = 0 . $$
Vậy $g$ triệt tiêu $W$, không gian này chứa các phần tử sinh của $J_H$, và $g \in H(R)$. Vậy cả hai tập đều bằng $H(R)$.
:::

Mệnh đề đúng với mọi $R$, và điều này quan trọng: với $H = \alpha_p$ trong $\mathbb{G}_a$, các điểm trên các trường không thể phân biệt $H$ với nhóm tầm thường. Trong Chương 5, $W$ trở thành một đường thẳng trong một lũy thừa ngoài của $V$, và cách này dựng các thương $G/H$.

::: check chk:agsc-representations
1. Tìm $\psi$ của @prop:agsc-regular cho biểu diễn của $\mathbb{G}_m$ trên $k$ cho bởi $\rho(1) = 1 \otimes x^2$.
2. Với $H = \alpha_p$ trong $\mathbb{G}_a$, hãy chứng minh rằng $V = k1 + kx + \dots + kx^p$ thỏa mãn phần 1 của @prop:agsc-stabilizer, và tìm $W$.
3. Với nhóm con tam giác trên $V((c))$ của $\mathrm{SL}_2$, tại sao ta không thể lấy $V = kc$?
:::
