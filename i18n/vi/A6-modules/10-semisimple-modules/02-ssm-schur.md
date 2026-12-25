---
title: Bổ đề Schur
source: content/A6-modules/10-semisimple-modules/02-ssm-schur.md
source_hash: "697a3fbb"
translator: agent
reviewed_by: ""
---

## Ánh xạ giữa các môđun đơn

Hạt nhân và ảnh của một đồng cấu là các môđun con. Khi nguồn và đích là môđun đơn, mỗi môđun con đó chỉ có hai khả năng, và điều này gần như không để lại gì (@fig:ssm-schur).

::: theorem thm:ssm-schur (Bổ đề Schur)
Cho $S$ và $T$ là các $R$-môđun trái đơn và $f : S \to T$ là một ánh xạ $R$-tuyến tính. Khi đó $f = 0$ hoặc $f$ là một đẳng cấu. Vậy $\operatorname{Hom}_R(S, T) = 0$ khi $S \not\cong T$, và $\operatorname{End}_R(S)$ là một vành chia.
:::

::: proof
Hạt nhân $\ker f$ là một môđun con của $S$, nên nó là $0$ hoặc $S$. Ảnh $f(S)$ là một môđun con của $T$, nên nó là $0$ hoặc $T$. Nếu $\ker f = S$, thì $f = 0$. Ngược lại thì $\ker f = 0$, nên $f(S) \neq 0$ vì $S \neq 0$. Khi đó $f(S) = T$, và $f$ là đơn ánh và toàn ánh.

Với $S = T$, mỗi $f \in \operatorname{End}_R(S)$ khác không đều là song ánh, và ánh xạ ngược của nó là $R$-tuyến tính. Vậy mỗi phần tử khác không của vành $\operatorname{End}_R(S)$ đều có nghịch đảo. Vành này khác $0$, vì ánh xạ đồng nhất của $S \neq 0$ khác $0$. Vậy nó là một vành chia.
:::

::: lean thm:ssm-schur
:::

Kết quả này là **bổ đề Schur**. Nó là lý do các vành chia xuất hiện trong lý thuyết môđun. Chúng xuất hiện dưới dạng các vành tự đồng cấu của các môđun đơn.

::: figure fig:ssm-schur {fig=a6-ssm-schur width=0.85}
Một ánh xạ $f : S \to T$ giữa các môđun đơn. Hạt nhân là một trong hai môđun con $0$ và $S$, và ảnh là một trong $0$ và $T$. Hoặc $f$ gửi toàn bộ $S$ về $0$ (bên trái), hoặc nó là đơn ánh và toàn ánh (bên phải).
:::

::: example ex:ssm-end-column (Các tự đồng cấu của môđun cột)
Cho $D$ là một vành chia, $R = M_n(D)$, và $S = D^n$. Với $d \in D$, đặt $\rho_d(v) = vd$. Ánh xạ này là $R$-tuyến tính, vì $A(vd) = (Av)d$. Ngược lại, cho $f \in \operatorname{End}_R(S)$ và $f(e_1) = w$. Vì $E_{11} e_1 = e_1$, ta được $w = f(E_{11} e_1) = E_{11} w$. Vậy $w = e_1 d$ với một $d \in D$ nào đó. Mỗi $v$ đều bằng $A e_1$, với $A$ là ma trận có cột thứ nhất là $v$ và các cột khác bằng $0$. Vậy $f(v) = A f(e_1) = A e_1 d = vd$, và $f = \rho_d$. Bây giờ $\rho_d \rho_{d'}(v) = v d' d$, nên $d \mapsto \rho_d$ đảo ngược thứ tự của tích. Vậy $\operatorname{End}_R(D^n) \cong D^{\mathrm{op}}$, vành đối (@def:lmod-opposite-ring).
:::

## Các tự đồng cấu trên một trường đóng đại số

Cho $k$ là một trường. Một $k$-đại số $R$ là một vành cùng với một đồng cấu vành $k \to R$ vào tâm của $R$. Khi đó một $R$-môđun là một $k$-không gian vectơ, và mỗi $c \in k$ tác động trên nó bởi một ánh xạ $R$-tuyến tính, vì $c$ giao hoán với $R$. Vậy $k$ nằm trong $\operatorname{End}_R(S)$ dưới dạng các ánh xạ vô hướng.

::: proposition prop:ssm-schur-closed (Bổ đề Schur trên một trường đóng đại số)
Cho $k$ là một trường đóng đại số, $R$ là một $k$-đại số, và $S$ là một $R$-môđun đơn với $\dim_k S$ hữu hạn. Khi đó mỗi ánh xạ $R$-tuyến tính $f : S \to S$ đều bằng $c \cdot \mathrm{id}$ với một $c \in k$ nào đó. Vậy $\operatorname{End}_R(S) = k$.
:::

::: proof
Ánh xạ $f$ là $k$-tuyến tính trên không gian hữu hạn chiều $S \neq 0$. Đa thức đặc trưng của nó có một nghiệm $c \in k$, vì $k$ đóng đại số. Vậy $f - c \cdot \mathrm{id}$ không phải là đơn ánh. Nó là $R$-tuyến tính, nên nó bằng $0$ theo @thm:ssm-schur.
:::

::: lean prop:ssm-schur-closed
:::

Điều kiện trên $k$ là cần thiết. Trên $\mathbb{R}$, môđun $S = \mathbb{R}[x]/(x^2 + 1)$ là đơn trên $A = \mathbb{R}[x]$, vì $x^2 + 1$ bất khả quy. Các ánh xạ $A$-tuyến tính của nó là các ánh xạ $s \mapsto as$ với $a$ thuộc vành giao hoán $S$ (@thm:lmod-end-of-r, với $R = S$, vì $A$ tác động thông qua $S$). Vậy $\operatorname{End}_A(S) \cong \mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$. Đây là một vành chia lớn hơn $\mathbb{R}$. Trong cơ sở $1, x$, lớp của $x$ tác động như phép quay $J$ một góc vuông. Các ánh xạ giao hoán với $J$ là các $a I + b J$, bản sao của $\mathbb{C}$ trong $M_2(\mathbb{R})$.

Điều tương tự xảy ra với một đại số nhóm. Nhóm cyclic $C_3 = \langle g \rangle$ tác động trên $S = \mathbb{Q}[x]/(x^2 + x + 1)$ bởi $g s = u s$, với $u$ là lớp của $x$. Một không gian con của $S$ bất biến dưới $u$ là $0$, một đường thẳng, hoặc $S$. Một đường thẳng $\mathbb{Q}s$ sẽ biến $s$ thành một vectơ riêng, mà $u$ không có trị riêng hữu tỉ nào. Vậy $S$ là một $\mathbb{Q}[C_3]$-môđun đơn, và $\operatorname{End}(S) \cong S \cong \mathbb{Q}(\omega)$ có số chiều $2$ trên $\mathbb{Q}$, với $\omega = e^{2\pi i/3}$. Trên $\mathbb{C}$, toán tử $u$ có hai trị riêng $\omega$ và $\omega^2$, và $\mathbb{C} \otimes_{\mathbb{Q}} S$ tách thành hai đường thẳng, mỗi đường thẳng có vành tự đồng cấu là $\mathbb{C}$.

Điều kiện hữu hạn chiều cũng là cần thiết. Trường $k(t)$ các hàm hữu tỉ là một môđun đơn trên chính nó, như mọi trường. Các tự đồng cấu của nó trên $k(t)$ là các phép nhân với các phần tử của $k(t)$, và trường này lớn hơn $k$ (@exr:ssm-which-simple).

::: pitfall pit:ssm-schur-converse (Điều ngược lại sai)
Một môđun có vành tự đồng cấu là vành chia không nhất thiết là môđun đơn. Cho $R = T_2(k)$ là vành các ma trận tam giác trên trên một trường $k$, và $M = k^2$ là môđun cột. Một ánh xạ $R$-tuyến tính là một ma trận $B$ giao hoán với $E_{11}$, $E_{12}$ và $E_{22}$. Điều kiện thứ nhất làm $B$ là ma trận chéo, $B = \operatorname{diag}(a, b)$, và điều kiện thứ hai cho $a = b$. Vậy $\operatorname{End}_R(M) = k$, một trường. Nhưng $k e_1$ là một môđun con, nên $M$ không đơn.
:::

::: check chk:ssm-schur
1. Tìm $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/p, \mathbb{Z}/q)$ với các số nguyên tố $p \neq q$, và $\operatorname{End}_{\mathbb{Z}}(\mathbb{Z}/p)$.
2. Tìm $\operatorname{End}_{\mathbb{Q}[x]}(\mathbb{Q}[x]/(x^2 - 2))$.
3. Cho $S$ là một $\mathbb{C}[x]$-môđun đơn. Vì sao $x$ tác động trên $S$ như một vô hướng?
:::
