---
title: "Các nhóm thay phiên"
source: content/A8-representations-of-finite-groups/08-symmetric-group/07-symr-alternating.md
source_hash: "ba308faa"
translator: agent
reviewed_by: ""
---

Nhóm $A_n$ có chỉ số $2$ trong $S_n$, và dấu $\varepsilon$ là đặc trưng tuyến tính có hạt nhân $A_n$. Vậy @cor:mck-index-two mô tả thu hẹp của mỗi $\chi^\lambda$ về $A_n$. Theo @prop:symr-conjugate, điều kiện $\chi^\lambda\varepsilon = \chi^\lambda$ ở đó có nghĩa là $\chi^{\lambda'} = \chi^\lambda$, tức là $\lambda' = \lambda$. Một phân hoạch với $\lambda' = \lambda$ được gọi là tự liên hợp.

::: proposition prop:symr-alternating-split (Các đặc trưng của $A_n$) {lean="none: Mathlib chưa có lý thuyết Clifford, và chứng minh được để lại cho một lượt sau"}
Cho $n \ge 2$, và cho $\lambda$ là một phân hoạch của $n$.

1. Nếu $\lambda' \ne \lambda$, thì $\operatorname{Res}_{A_n}\chi^\lambda = \operatorname{Res}_{A_n}\chi^{\lambda'}$ bất khả quy.
2. Nếu $\lambda' = \lambda$, thì $\operatorname{Res}_{A_n}\chi^\lambda$ là tổng của hai đặc trưng bất khả quy phân biệt có bậc $\chi^\lambda(1)/2$, liên hợp với nhau dưới $S_n$.
3. Các đặc trưng trong phần 1 và phần 2 là tất cả các đặc trưng bất khả quy của $A_n$, và chúng đôi một phân biệt: một đặc trưng cho mỗi cặp $\{\lambda, \lambda'\}$ với $\lambda \ne \lambda'$, và hai đặc trưng cho mỗi $\lambda$ với $\lambda = \lambda'$.
:::

::: proof
Phần 1 và phần 2 là @cor:mck-index-two cùng với điều kiện ở trên. Trong phần 1, $\operatorname{Res}\chi^{\lambda'} = \operatorname{Res}(\varepsilon\chi^\lambda) = \operatorname{Res}\chi^\lambda$, vì $\varepsilon = 1$ trên $A_n$. Với phần 3, cho $\chi$ và $\psi$ là các đặc trưng bất khả quy của $S_n$. Theo @thm:indr-frobenius-reciprocity và @prop:indr-push-pull,
$$ \langle \operatorname{Res}\chi, \operatorname{Res}\psi \rangle_{A_n} = \langle \chi, \psi \cdot \operatorname{Ind}_{A_n}^{S_n} 1 \rangle = \langle \chi, \psi + \varepsilon\psi \rangle . $$
Tích trong này bằng $0$ trừ khi $\chi = \psi$ hoặc $\chi = \varepsilon\psi$. Vậy các thu hẹp từ các cặp $\{\lambda, \lambda'\}$ khác nhau không có thành phần chung. Mọi đặc trưng bất khả quy $\theta$ của $A_n$ đều là thành phần của một thu hẹp: lấy một thành phần $\chi$ của $\operatorname{Ind}\theta$. Khi đó $\langle \operatorname{Res}\chi, \theta \rangle = \langle \chi, \operatorname{Ind}\theta \rangle \ne 0$.
:::

Số đặc trưng bất khả quy của $A_n$ bằng số lớp của $A_n$. Một lớp của $S_n$ nằm trong $A_n$ tách thành hai lớp của $A_n$ khi và chỉ khi các độ dài chu trình của nó đều lẻ và đôi một khác nhau (A3, @prop:alt-class-split). Các đặc trưng bị tách tương ứng với các phân hoạch tự liên hợp, và các lớp bị tách tương ứng với các phân hoạch của $n$ thành các phần lẻ đôi một khác nhau, nên hai số này phải bằng nhau. Sau đây là một song ánh. Cho $\lambda = \lambda'$, và gọi $d$ là số ô $(i, i)$ trên đường chéo. Móc tại $(i, i)$ gồm ô $(i, i)$ cùng các ô bên phải nó trong hàng $i$ và các ô bên dưới nó trong cột $i$. Với $i \le d$, móc này có $2(\lambda_i - i) + 1$ ô, vì $\lambda'_i = \lambda_i$. Biểu đồ được chia thành $d$ móc này, và độ dài của chúng lẻ và giảm ngặt. Ngược lại, các độ dài lẻ $h_1 > \dots > h_d$ cho lại các móc lồng nhau của một biểu đồ tự liên hợp. @fig:symr-alternating vẽ các phân hoạch tự liên hợp với $2 \le n \le 6$.

::: figure fig:symr-alternating {fig=a8-symr-alternating width=0.95}
Các phân hoạch tự liên hợp với $2 \le n \le 6$: $(2, 1)$, $(2, 2)$, $(3, 1, 1)$ và $(3, 2, 1)$, với các móc chéo của chúng được tô các sắc độ khác nhau. Bên dưới mỗi phân hoạch là lớp của $A_n$ bị tách, có các độ dài chu trình bằng các độ dài móc, và bậc của hai đặc trưng của $A_n$ sinh ra từ $\chi^\lambda$.
:::

Với $A_4$, các cặp $\{(4), (1^4)\}$ và $\{(3, 1), (2, 1, 1)\}$ cho các đặc trưng bậc $1$ và $3$. Phân hoạch tự liên hợp $(2, 2)$ cho hai đặc trưng bậc $1$, tức là hai đặc trưng tuyến tính cấp $3$ của $A_4$ trong @sec:mck-clifford, và lớp của $(1\ 2\ 3)$ bị tách. Với $A_5$, ba cặp cho các bậc $1, 4, 5$, và $(3, 1, 1)$ cho hai đặc trưng bậc $3$, như trong @thm:ctab-a5. Lớp các chu trình độ dài $5$ bị tách, với độ dài móc $5$. Với $A_6$, các cặp cho các bậc $1, 5, 9, 10, 5$, và phân hoạch tự liên hợp duy nhất $(3, 2, 1)$ cho hai đặc trưng bậc $8$. Lớp có các độ dài chu trình $5, 1$ bị tách. Tổng các bình phương là $1 + 25 + 81 + 100 + 25 + 64 + 64 = 360$.

::: check chk:symr-alternating
1. Tìm các phân hoạch tự liên hợp của $8$ và các phân hoạch tương ứng thành các phần lẻ đôi một khác nhau.
2. $A_7$ có bao nhiêu đặc trưng bất khả quy?
3. Vì sao $\chi^{(3, 2, 1)}$ triệt tiêu tại $(1\ 2)$?
:::
