---
title: "Từ một nhóm con lên cả nhóm"
source: content/A8-representations-of-finite-groups/05-induction-reciprocity/01-indr-opening.md
source_hash: "0d27d83e"
translator: agent
reviewed_by: ""
---

Một nhóm con $H$ của $G$ và nhóm $G$ trao biểu diễn cho nhau theo hai chiều. Từ $G$ xuống $H$ bước đi rất dễ: giữ các ma trận của các phần tử của $H$ và bỏ đi các ma trận khác. Từ $H$ lên $G$ bước đi cần một phép dựng, như trong @fig:indr-opening, ở đó lấy một đường thẳng cho mỗi lớp kề ta được một không gian có số chiều $3$. Mục này xét chiều dễ. Phần còn lại của chương xét chiều kia.

Trong suốt chương này, $G$ là một nhóm hữu hạn, $H$ là một nhóm con, và các biểu diễn đều trên $\mathbb{C}$ và có số chiều hữu hạn.

## Thu hẹp

::: definition def:indr-restriction (Thu hẹp)
Cho $\rho: G \to \mathrm{GL}(V)$ là một biểu diễn. **Thu hẹp của biểu diễn** $\rho$ về $H$ là biểu diễn $\operatorname{Res}^G_H \rho = \rho|_H$ của $H$ trên cùng không gian $V$. Nếu $\rho$ có đặc trưng $\chi$, thì biểu diễn thu hẹp có đặc trưng thu hẹp $\operatorname{Res}^G_H \chi = \chi|_H$. Với một hàm lớp $\varphi$ trên $G$, ta cũng đặt $\operatorname{Res}^G_H \varphi = \varphi|_H$ theo cách ấy.
:::

::: lean def:indr-restriction
:::

Theo ngôn ngữ của A6, $\operatorname{Res}^G_H V$ là $\mathbb{C}[G]$-môđun $V$ với vô hướng được thu hẹp về $\mathbb{C}[H]$, tức là môđun mà A6 viết là $\operatorname{Res} V$. Ta bỏ $G$ và $H$ khỏi ký hiệu khi chúng đã rõ.

Phép thu hẹp giữ nguyên bậc, và nó biến tổng trực tiếp, đối ngẫu và tích tensor thành chính các phép toán ấy cho $H$. Vậy $\operatorname{Res}$ biến đặc trưng thành đặc trưng, và nó cộng tính và nhân tính trên các hàm lớp. Nếu $K \le H \le G$, thì $\operatorname{Res}^H_K \operatorname{Res}^G_H = \operatorname{Res}^G_K$. Một hàm lớp của $G$ thu hẹp thành một hàm lớp của $H$, vì các phần tử liên hợp trong $H$ thì liên hợp trong $G$. Chiều ngược lại không đúng: hai phần tử của $H$ có thể liên hợp trong $G$ mà không liên hợp trong $H$. Chẳng hạn, các $3$-chu trình $(1\ 2\ 3)$ và $(1\ 3\ 2)$ liên hợp trong $S_4$, nhưng không liên hợp trong $A_4$, như Mục 5.5 chỉ ra.

## Bất khả quy, rồi khả quy

Một biểu diễn bất khả quy có thể thu hẹp thành một biểu diễn khả quy. Cho $V$ là mặt phẳng của tam giác, với đặc trưng $\chi = 2, 0, -1$ của $S_3$ trên các lớp của $1$, $(1\ 2)$ và $(1\ 2\ 3)$. Nó bất khả quy theo @thm:chor-irreducibility, vì $\langle \chi, \chi \rangle = \frac{1}{6}(4 + 0 + 2) = 1$.

Thu hẹp $V$ về $C_3 = \langle r \rangle$ với $r = (1\ 2\ 3)$. Phép quay $r$ có các trị riêng $\omega$ và $\omega^2$, với $\omega = e^{2\pi i/3}$. Gọi $\lambda$ là đặc trưng tuyến tính của $C_3$ với $\lambda(r) = \omega$. Khi đó $\operatorname{Res}\chi$ có các giá trị $2, -1, -1$ tại $1, r, r^2$, và đây là các giá trị của $\lambda + \bar\lambda$, vì $\omega + \omega^2 = -1$. Vậy $\operatorname{Res}^{S_3}_{C_3} V$ là tổng của hai đường thẳng, chính là các đường thẳng riêng của $r$.

Thay vào đó, thu hẹp $V$ về $C_2 = \langle (1\ 2) \rangle$. Phép phản xạ $(1\ 2)$ có các trị riêng $1$ và $-1$. Vậy $\operatorname{Res}\chi = 1 + \varepsilon$, trong đó $\varepsilon$ là đặc trưng không tầm thường của $C_2$.

Trong cả hai trường hợp, bậc $2$ của $\chi$ được chia ra cho các đặc trưng bậc $1$. Các đặc trưng bất khả quy của một nhóm abel đều có bậc $1$ (@thm:rgal-abelian-degree-one), nên thu hẹp của mọi biểu diễn về một nhóm con abel là một tổng các đường thẳng. Mục 5.5 đảo ngược điều này: các thu hẹp về một nhóm con chặn bậc của các đặc trưng bất khả quy của $G$.

## Tích trong trên hai nhóm

Bây giờ có hai nhóm mang tích trong của các hàm lớp. Ta viết nhóm làm chỉ số dưới: $\langle \varphi, \psi \rangle_G$ cho các hàm lớp trên $G$, và $\langle \varphi, \psi \rangle_H$ cho các hàm lớp trên $H$, cả hai như trong @def:chor-inner-product. Bội của một đặc trưng bất khả quy $\psi$ của $H$ trong $\operatorname{Res}\chi$ là $\langle \operatorname{Res}\chi, \psi \rangle_H$ theo @cor:chor-multiplicity. Trong ví dụ trên, $\langle \operatorname{Res}\chi, \lambda \rangle_{C_3} = \frac{1}{3}(2 \cdot 1 + (-1)\bar\omega + (-1)\omega) = \frac{1}{3}(2 + 1) = 1$.

Cùng công thức ấy cho chuẩn của một thu hẹp. Với một $\chi$ bất khả quy,
$$ \langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_H = \frac{1}{|H|}\sum_{h \in H}|\chi(h)|^2 \le \frac{1}{|H|}\sum_{g \in G}|\chi(g)|^2 = [G : H]. $$
Vậy thu hẹp của một đặc trưng bất khả quy về một nhóm con có chỉ số $2$ có chuẩn $1$ hoặc $2$. Nó bất khả quy, hoặc nó là tổng của hai đặc trưng bất khả quy phân biệt. Với mặt phẳng của $S_3$ và $C_3$, chuẩn bằng $2$.

::: check chk:indr-opening
1. Thu hẹp đặc trưng $\chi_3 = 3, 1, -1, 0, -1$ của $S_4$ về $S_3$, nhóm con ổn định của điểm $4$. Kết quả là gì?
2. Chứng minh rằng một đặc trưng tuyến tính thu hẹp thành một đặc trưng tuyến tính.
3. Cho $\chi$ bất khả quy và $[G : H] = 2$. Chứng minh rằng $\operatorname{Res}\chi$ bất khả quy khi $\chi$ khác $0$ tại một phần tử nào đó nằm ngoài $H$.
:::
