---
title: "Công thức Hopf"
source: content/A10-homological-algebra/10-grothendieck-spectral-sequence/06-grss-hopf.md
source_hash: "3404fbef"
translator: agent
reviewed_by: ""
---

## Hai nhóm đồng điều của một phép trình bày

Mọi nhóm $G$ là một nhóm thương $F/R$ của một nhóm tự do $F$. Nhóm đồng điều thứ nhất là $F/R[F, F]$, theo @prop:grco-h1-homology. Nhóm thứ hai cũng có một công thức theo $F$ và $R$. Cho $[F, R]$ là nhóm con sinh bởi mọi hoán tử $[x, r]$ với $x \in F$ và $r \in R$. Nó là chuẩn tắc, và nó nằm trong $R \cap [F, F]$.

::: theorem thm:grss-hopf (Công thức Hopf) {lean="none: chứng minh cần công thức Hopf cho đồng điều thứ hai của một nhóm, mà Mathlib không có"}
Cho $G = F/R$ với một nhóm tự do $F$ và một nhóm con chuẩn tắc $R$. Khi đó
$$ H_2(G, \mathbb{Z}) \cong (R \cap [F, F]) / [F, R] . $$ {#eq:grss-hopf}
:::

::: proof
Ta dùng năm số hạng @eq:grss-left-five cho $R \subseteq F$ với môđun tầm thường $\mathbb{Z}$:
$$ H_2(F, \mathbb{Z}) \to H_2(G, \mathbb{Z}) \to H_1(R, \mathbb{Z})_G \to H_1(F, \mathbb{Z}) \to H_1(G, \mathbb{Z}) \to 0 . $$ {#eq:grss-hopf-five}
Nhóm $H_2(F, \mathbb{Z})$ bằng $0$ theo @thm:grco-free. Tiếp theo, $H_1(R, \mathbb{Z}) = R/[R, R]$, và $G$ tác động bằng phép liên hợp, như trong @prop:grss-action-rows. Để có nhóm đối bất biến, ta chia cho mọi $xrx^{-1}r^{-1}$. Vậy $H_1(R, \mathbb{Z})_G = R/[F, R]$. Ánh xạ đến $H_1(F, \mathbb{Z}) = F/[F, F]$ là một cấu xạ cạnh, và nó được cảm sinh bởi $R \subseteq F$. Hạt nhân của nó là $(R \cap [F, F])/[F, R]$, và theo tính khớp, đây là $H_2(G, \mathbb{Z})$.
:::

@eq:grss-hopf là **công thức Hopf** [@hopf1942a]. @fig:grss-hopf cho thấy các nhóm con. Công thức nói rằng $H_2(G, \mathbb{Z})$ đo các hệ thức của $G$ là tích của các hoán tử, sai khác các hệ thức mà mọi nhóm đều có: một hoán tử $[x, r]$ với một hệ thức $r$ luôn là một hệ thức. Vế phải dường như không độc lập với $F$ và $R$, nhưng vế trái cho thấy nó độc lập. Với $G$ hữu hạn, nhóm này là *nhân tử Schur* của $G$.

::: figure fig:grss-hopf {fig=a10-grss-hopf width=0.95}
Các nhóm con trong công thức Hopf. Một đoạn thẳng nối một nhóm với một nhóm lớn hơn ở phía trên nó. Đoạn thẳng có màu là thương $H_2(G, \mathbb{Z})$, và đoạn thẳng phía trên $R[F, F]$ là $H_1(G, \mathbb{Z})$.
:::

## Hai phần tử giao hoán

::: example ex:grss-hopf-product (Hai nhóm cyclic)
Cho $G = C_m \times C_n$, cho $F$ là tự do trên $x$ và $y$, và cho $R$ là nhóm con chuẩn tắc sinh bởi $x^m$, $y^n$ và $z = [x, y]$. Đặt $d = \gcd(m, n)$. Ta chỉ ra rằng $H_2(G, \mathbb{Z}) \cong \mathbb{Z}/d$.

*Nhiều nhất là $d$.* Cho $E = F/[F, R]$. Ảnh của $R$ trong $E$ nằm trong tâm. Vậy nó được sinh bởi các ảnh của $x^m$, $y^n$ và $z$. Thương của $E$ theo nhóm con $\langle z \rangle$ của tâm được sinh bởi $x$ và $y$, và ở đó chúng giao hoán. Vậy $[E, E] = \langle z \rangle$, và $(R \cap [F, F])/[F, R] = \langle z \rangle$ là cyclic. Vì $z$ nằm trong tâm của $E$, ta có $[x^k, y] = z^k$. Nhưng $x^m$ nằm trong tâm, nên $z^m = [x^m, y] = 1$. Tương tự $z^n = [x, y^n] = 1$. Vậy cấp của $z$ là ước của $d$.

*Ít nhất là $d$.* Cho $U$ là nhóm các ma trận tam giác trên $3 \times 3$ trên $\mathbb{Z}/d$ với các số $1$ trên đường chéo. Cho $e_{ij}$ là ma trận chỉ có một số $1$ tại $(i, j)$. Gửi $x$ đến $X = 1 + e_{12}$ và $y$ đến $Y = 1 + e_{23}$. Khi đó $X^m = 1 + me_{12} = 1$ và $Y^n = 1$, và $[X, Y] = 1 + e_{13}$ nằm trong tâm và có cấp $d$. Vậy $R$ đi vào tâm của $U$, và $[F, R]$ đi đến $1$. Ta được một đồng cấu $E \to U$ gửi $z$ đến một phần tử cấp $d$.
:::

Vậy, nếu $\gcd(m, n) > 1$, hai phần tử giao hoán có cấp $m$ và $n$ có thể được nâng lên một mở rộng tâm trong đó chúng không giao hoán, và hoán tử của chúng có thể có mỗi cấp là ước của $\gcd(m, n)$. Đây là điều mà một lớp trong $H_2$ ghi lại. Định lý Künneth của Chương 5 cho cùng nhóm này dưới dạng $\mathbb{Z}/m \otimes \mathbb{Z}/n$.

::: check chk:grss-hopf
1. Dùng $F = G$ và $R = 1$ trong @eq:grss-hopf với một nhóm tự do $G$. Công thức nói gì?
2. Cho $G$ được cho bởi một phép trình bày với một hệ thức $r$, và giả sử $r \notin [F, F]$. Chỉ ra rằng $H_2(G, \mathbb{Z}) = 0$. Dùng việc $F/[F, F]$ không có xoắn.
3. Tìm $H_2(C_4 \times C_6, \mathbb{Z})$ và $H_2(\mathbb{Z}^2, \mathbb{Z})$.
:::
