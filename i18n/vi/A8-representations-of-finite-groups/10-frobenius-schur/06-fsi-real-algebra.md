---
title: "Đại số nhóm thực và chỉ số Schur"
source: content/A8-representations-of-finite-groups/10-frobenius-schur/06-fsi-real-algebra.md
source_hash: "e1463c0d"
translator: agent
reviewed_by: ""
---

## Môđun thực và phức hóa của chúng

Theo @thm:msk-maschke, $\mathbb{R}[G]$ là nửa đơn. A6 đã tìm được $\mathbb{R}[S_3] \cong \mathbb{R} \times \mathbb{R} \times M_2(\mathbb{R})$ (A6, @prop:artw-cs3) và $\mathbb{R}[Q_8] \cong \mathbb{R}^4 \times \mathbb{H}$ (A6, @prop:artw-rq8). Ba kiểu giải thích các nhân tử này.

Với một biểu diễn thực $W$, đặt $W_{\mathbb{C}} = \mathbb{C} \otimes_{\mathbb{R}} W$. Một cơ sở thực của $W$ là một cơ sở phức của $W_{\mathbb{C}}$ với cùng các ma trận, nên các đặc trưng trùng nhau. Các ánh xạ đan xen $U \to W$ là nghiệm của các phương trình tuyến tính $f\rho_U(g) = \rho_W(g)f$, vốn có hệ số thực. Các nghiệm phức của một hệ tuyến tính thực là các tổ hợp phức của các nghiệm thực. Vậy
$$ \operatorname{Hom}_{\mathbb{C}G}(U_{\mathbb{C}}, W_{\mathbb{C}}) \cong \mathbb{C} \otimes_{\mathbb{R}} \operatorname{Hom}_{\mathbb{R}G}(U, W) , $$ {#eq:fsi-hom-complex}
và với $U = W$ đây là một đẳng cấu đại số.

::: theorem thm:fsi-real-wedderburn (Đại số nhóm thực) {lean="none: Mathlib có định lý Wedderburn-Artin nhưng chưa có phân tích đại số nhóm thực của một nhóm hữu hạn, và chứng minh được để lại cho một lượt sau"}
Cho $\chi_1, \dots, \chi_a$ là các đặc trưng bất khả quy kiểu thực của $G$ và $\psi_1, \dots, \psi_b$ là các đặc trưng bất khả quy kiểu quaternion, và cho $\{\theta_1, \overline{\theta_1}\}, \dots, \{\theta_c, \overline{\theta_c}\}$ là các cặp kiểu phức. Khi đó
$$ \mathbb{R}[G] \cong \prod_{s = 1}^{a} M_{\chi_s(1)}(\mathbb{R}) \times \prod_{t = 1}^{b} M_{\psi_t(1)/2}(\mathbb{H}) \times \prod_{u = 1}^{c} M_{\theta_u(1)}(\mathbb{C}) . $$
:::

::: proof
Theo A6, @thm:artw-artin-wedderburn, $\mathbb{R}[G] \cong \prod_i M_{n_i}(D_i)$, trong đó $W_i$ chạy qua các môđun đơn, $n_i$ là số bản sao của $W_i$ trong $\mathbb{R}[G]$, và $D_i$ là vành đối của đại số chia $E_i = \operatorname{End}_{\mathbb{R}G}(W_i)$. Theo A6, @thm:csa-frobenius, $E_i$ là $\mathbb{R}$, $\mathbb{C}$ hoặc $\mathbb{H}$, và mỗi đại số này đẳng cấu với vành đối của nó, qua phép liên hợp đối với $\mathbb{H}$. Với một $W$ đơn có $E = \operatorname{End}(W)$, @eq:fsi-hom-complex cho $\operatorname{End}(W_{\mathbb{C}}) \cong \mathbb{C} \otimes E$. Nếu $W_{\mathbb{C}} \cong \bigoplus_k V_k^{m_k}$ với các $V_k$ bất khả quy phân biệt, thì đại số này có số chiều $\sum_k m_k^2$.

Nếu $E = \mathbb{R}$, thì $\sum m_k^2 = 1$, nên $W_{\mathbb{C}}$ bất khả quy. Nó có các ma trận thực, nên nó có kiểu thực.

Nếu $E = \mathbb{C}$, thì $\sum m_k^2 = 2$, nên $W_{\mathbb{C}} = V_1 \oplus V_2$ với $V_1 \not\cong V_2$. Ánh xạ $c(z \otimes w) = \overline{z} \otimes w$ là phản tuyến tính, giao hoán với $G$, và giữ cố định đúng $W$. Vậy $c(V_1)$ là một biểu diễn con có đặc trưng $\overline{\chi_{V_1}}$. Nếu $\chi_{V_1}$ thực, thì $c(V_1) = V_1$, và $W \cap V_1$ sẽ là một biểu diễn con thực của $W$. Nó chứa $v + c(v)$ và $i(v - c(v))$ với $v \in V_1$, nên nó khác $0$, và nó khác $W$, vì $W$ sinh ra $W_{\mathbb{C}}$. Điều này không thể xảy ra, vì $W$ đơn. Vậy $V_1$ có kiểu phức, và $\chi_{V_2} = \overline{\chi_{V_1}}$.

Nếu $E = \mathbb{H}$, thì $\operatorname{End}(W_{\mathbb{C}}) \cong \mathbb{C} \otimes \mathbb{H} \cong M_2(\mathbb{C})$ theo A6, @prop:csa-h-tensor-c. Đại số này không giao hoán, nên $W_{\mathbb{C}} \cong V \oplus V$, và $V$ có đặc trưng thực $\frac{1}{2}\chi_W$.

Mỗi $V$ bất khả quy xuất hiện trong $\mathbb{C}[G] = \bigoplus_i (W_i)_{\mathbb{C}}^{n_i}$, và theo @eq:fsi-hom-complex nó chỉ xuất hiện trong một $(W_i)_{\mathbb{C}}$. Nếu $V$ có kiểu thực, thì $V = U_{\mathbb{C}}$ với $U$ đơn và $\operatorname{End}(U) = \mathbb{R}$. Vậy $V$ trong trường hợp $E = \mathbb{H}$ có kiểu quaternion, và ba trường hợp ứng với ba kiểu. Theo @thm:msk-regular, $V$ xuất hiện $\chi_V(1)$ lần trong $\mathbb{C}[G]$. Vậy $n_i = \chi_V(1)$ trong hai trường hợp đầu và $2n_i = \chi_V(1)$ trong trường hợp thứ ba.
:::

Với $Q_8$, định lý cho $\mathbb{R}[Q_8] \cong \mathbb{R}^4 \times \mathbb{H}$, như trong A6, và $\mathbb{C}[Q_8] \cong \mathbb{C}^4 \times M_2(\mathbb{C})$ (@fig:fsi-real-algebra). Ngoài ra $\mathbb{R}[C_3] \cong \mathbb{R} \times \mathbb{C}$, với $\mathbb{C}$ tác động trên mặt phẳng của @fig:fsi-rotation. Với $A_4$, ta được $\mathbb{R}[A_4] \cong \mathbb{R} \times \mathbb{C} \times M_3(\mathbb{R})$, và $12 = 1 + 2 + 9$.

::: figure fig:fsi-real-algebra {fig=a8-fsi-real-algebra width=0.95}
Các khối của $\mathbb{R}[Q_8] \cong \mathbb{R}^4 \times \mathbb{H}$ (trên) và $\mathbb{C}[Q_8] \cong \mathbb{C}^4 \times M_2(\mathbb{C})$ (dưới). Trên $\mathbb{C}$, khối $\mathbb{H}$ của $\psi$ trở thành $M_2(\mathbb{C})$.
:::

## Dạng thực là duy nhất

Một *dạng thực* của $V$ là một biểu diễn thực $U$ với $U_{\mathbb{C}} \cong V$. Cho $V$ bất khả quy kiểu thực, với hai dạng thực $\rho, \rho' : G \to \mathrm{GL}_n(\mathbb{R})$, và mở rộng chúng thành các ánh xạ đại số $f, f' : \mathbb{R}[G] \to M_n(\mathbb{R})$. Lũy đẳng $e_\chi$ của @thm:chor-central-idempotents là thực, và $f$ và $f'$ gửi nó tới $1$. Vậy $f(x) = f(e_\chi x)$, và tương tự với $f'$. Iđêan $A = e_\chi\mathbb{R}[G]$ là nhân tử $M_n(\mathbb{R})$ của @thm:fsi-real-wedderburn ứng với $\chi$, vì $e_\chi$ và phần tử đơn vị của nhân tử đó tác động như nhau trên mỗi biểu diễn bất khả quy. Theo định lý Skolem-Noether (A6, @thm:csa-skolem-noether) áp dụng cho $f$ và $f'$ trên $A$, có $u \in \mathrm{GL}_n(\mathbb{R})$ với $f'(x) = uf(x)u^{-1}$ trên $A$. Với $x = e_\chi g$, điều này cho $\rho'(g) = u\rho(g)u^{-1}$.

## Chỉ số Schur

Trên một trường con $F$ của $\mathbb{C}$, một biểu diễn có thể không viết được bằng các ma trận trên $F$, ngay cả khi $F$ chứa các giá trị của đặc trưng của nó. Schur đo sự thất bại này bằng một số nguyên [@schur1906].

::: definition def:fsi-schur-index (Chỉ số Schur)
Cho $\chi$ là một đặc trưng bất khả quy của $G$, và cho $F \subseteq \mathbb{C}$ là một trường chứa mọi giá trị của $\chi$. Khi đó **chỉ số Schur** $m_F(\chi)$ là số $m \ge 1$ nhỏ nhất sao cho $m\chi$ là đặc trưng của một biểu diễn trên $F$.
:::

::: lean def:fsi-schur-index
:::

Một số $m$ như vậy tồn tại, và $m_F(\chi) \le \chi(1)$. Thật vậy, $\chi(g^{-1}) = \overline{\chi(g)} \in F$, nên $e_\chi \in F[G]$. Iđêan trái $F[G]e_\chi$ là một biểu diễn trên $F$. Trên $\mathbb{C}$ nó trở thành $\mathbb{C}[G]e_\chi$, và iđêan này chứa $\chi(1)$ bản sao của $V$ theo @thm:chor-central-idempotents và @thm:msk-regular. Schur đã chứng minh rằng $m_F(\chi)$ chia hết $\chi(1)$ [@schur1906].

Với $\chi$ nhận giá trị thực, $m_{\mathbb{R}}(\chi)$ bằng $1$ với kiểu thực và bằng $2$ với kiểu quaternion, khi $W_{\mathbb{C}} \cong V \oplus V$. Với $F \subseteq \mathbb{R}$, $m_F(\chi) \ge m_{\mathbb{R}}(\chi)$.

Lấy $\psi$ của $Q_8$ và $F = \mathbb{Q}$. Vì $\nu(\psi) = -1$, ta có $m_{\mathbb{Q}}(\psi) \ge 2$. Các quaternion hữu tỉ $a + bi + cj + dk$ với $a, b, c, d \in \mathbb{Q}$ lập thành một biểu diễn của $Q_8$ trên $\mathbb{Q}$ có số chiều $4$, với $Q_8$ tác động bởi phép nhân bên trái. Phép nhân bên trái với $-1$ có vết $-4$, và với $\pm i$, $\pm j$, $\pm k$ nó có vết $0$. Vậy đặc trưng của nó là $2\psi$, và $m_{\mathbb{Q}}(\psi) = 2$. Trên $\mathbb{Q}(i)$, các ma trận $\sigma$ của @sec:fsi-opening cho $m_{\mathbb{Q}(i)}(\psi) = 1$.

## Trường hữu hạn

Cho $k$ là một trường hữu hạn có đặc số không chia hết $|G|$. Theo @thm:msk-maschke và A6, @thm:artw-artin-wedderburn, $k[G] \cong \prod_i M_{n_i}(D_i)$ với các vành chia hữu hạn $D_i$. Theo định lý nhỏ Wedderburn (A6, @thm:csa-little-wedderburn), mọi $D_i$ đều là trường. Vậy không có gì giống $\mathbb{H}$ xuất hiện, và theo nghĩa này mọi chỉ số Schur trên một trường hữu hạn đều bằng $1$. Chẳng hạn, lấy $Q_8$ bên trong $\mathrm{SL}_2(\mathbb{F}_3)$, như trong phần mở đầu của cuốn sách. Các ma trận $1$, $i$, $j$, $k$ của nó sinh ra $M_2(\mathbb{F}_3)$, và $\mathbb{F}_3[Q_8] \cong \mathbb{F}_3^4 \times M_2(\mathbb{F}_3)$.

::: check chk:fsi-real-algebra
1. Hãy viết $\mathbb{R}[C_4]$ thành một tích các trường.
2. Hãy kiểm tra rằng tổng các số chiều bằng $|G|$ trong @thm:fsi-real-wedderburn.
3. Hãy tìm $m_{\mathbb{R}}(\chi)$ với mỗi đặc trưng bất khả quy $\chi$ của $Q_8$.
:::
