---
title: "Các đại số của cuốn sách này"
source: content/A9-lie-algebras/00-front/03-a9-algebras.md
source_hash: "d59c8b17"
translator: agent
reviewed_by: ""
---

Các đại số của trang này xuất hiện suốt cuốn sách. Mỗi chương gặp chúng trước khi phát biểu một định lý, và mỗi định lý được kiểm tra trên chúng. Trang này cho mỗi đại số cùng số chiều, các móc, tâm $Z(L)$, đại số dẫn xuất $[L, L]$, dạng Killing $\kappa$ của nó và các chương dùng nó. Gói Go `examples/A9/algebras` tính lại mọi con số của trang này từ các ma trận. @fig:a9-root-systems vẽ ba hệ nghiệm hạng 2 mà cuốn sách dùng nhiều nhất.

| Đại số | Số chiều | $Z(L)$ | $[L, L]$ | $\kappa$ |
| --- | --- | --- | --- | --- |
| $[x, y] = y$ | 2 | 0 | $\langle y \rangle$ | suy biến |
| $\mathfrak{b}_2$ | 3 | vô hướng | $\langle E_{12} \rangle$ | suy biến |
| Heisenberg | 3 | $\langle z \rangle$ | $\langle z \rangle$ | 0 |
| $\mathfrak{so}_3$ | 3 | 0 | $\mathfrak{so}_3$ | $-2\, u \cdot v$ |
| $\mathfrak{sl}_2$ | 3 | 0 | $\mathfrak{sl}_2$ | $4 \operatorname{tr}(xy)$ |
| $\mathfrak{gl}_n$ | $n^2$ | vô hướng | $\mathfrak{sl}_n$ | $2n \operatorname{tr}(xy) - 2 \operatorname{tr} x \operatorname{tr} y$ |
| $\mathfrak{sl}_3$ | 8 | 0 | $\mathfrak{sl}_3$ | $6 \operatorname{tr}(xy)$ |
| $\mathfrak{so}_4$ | 6 | 0 | $\mathfrak{so}_4$ | $2 \operatorname{tr}(xy)$ |
| $\mathfrak{sp}_4$ | 10 | 0 | $\mathfrak{sp}_4$ | $6 \operatorname{tr}(xy)$ |
| $\mathfrak{so}_5$ | 10 | 0 | $\mathfrak{so}_5$ | $3 \operatorname{tr}(xy)$ |

## Đại số hai chiều với $[x, y] = y$

Đại số này có cơ sở $x, y$ và một móc duy nhất $[x, y] = y$. Nó là đại số các ma trận $\begin{pmatrix} a & b \\ 0 & 0 \end{pmatrix}$, với $x = E_{11}$ và $y = E_{12}$. Tâm của nó là 0 và đại số dẫn xuất của nó là đường thẳng của $y$. Trong cơ sở $x, y$ ánh xạ $\operatorname{ad} x$ là $\operatorname{diag}(0, 1)$, nên $\kappa(x, x) = 1$, và $\kappa$ bằng 0 trên mọi cặp chứa $y$. Chương 1 chứng minh rằng mọi đại số Lie hai chiều không abel đều là đại số này. Nó giải được và không lũy linh, và các Chương 1, 3 và 4 dùng nó.

## Đại số tam giác trên $\mathfrak{b}_2$

$\mathfrak{b}_2$ là đại số các ma trận $2 \times 2$ tam giác trên, với cơ sở $E_{11}$, $E_{22}$ và $E_{12}$. Các móc của nó là $[E_{11}, E_{12}] = E_{12}$, $[E_{22}, E_{12}] = -E_{12}$ và $[E_{11}, E_{22}] = 0$. Tâm của nó là đường thẳng của ma trận đơn vị, và đại số dẫn xuất của nó là đường thẳng của $E_{12}$. Dạng Killing của nó là $\kappa(x, y) = (x_{11} - x_{22})(y_{11} - y_{22})$. Nó là tổng trực tiếp của tâm của nó và iđêan sinh bởi $E_{11}$ và $E_{12}$, chính là đại số của mục trước. Các Chương 1, 3, 4 và 5 dùng nó.

## Đại số Heisenberg

Đại số Heisenberg $\mathfrak{n}_3$ là đại số các ma trận $3 \times 3$ tam giác trên ngặt. Với $x = E_{12}$, $y = E_{23}$ và $z = E_{13}$, móc duy nhất của nó là $[x, y] = z$. Tâm và đại số dẫn xuất của nó đều là đường thẳng của $z$. Nó lũy linh, và dạng Killing của nó bằng 0. Các phép suy dẫn của nó tạo thành một không gian có số chiều 6, và các phép suy dẫn trong tạo thành một không gian con có số chiều 2. Các Chương 1, 3, 4 và 6 dùng nó.

## Đại số $\mathfrak{so}_3$ và tích có hướng

$\mathbb{R}^3$ với tích có hướng là một đại số Lie, với $[e_1, e_2] = e_3$, $[e_2, e_3] = e_1$ và $[e_3, e_1] = e_2$. Ánh xạ gửi $u$ đến ma trận của $v \mapsto u \times v$ biến nó thành đại số $\mathfrak{so}_3$ các ma trận thực $3 \times 3$ phản đối xứng. Tâm của nó là 0, và nó bằng đại số dẫn xuất của nó. Dạng Killing của nó bằng $-2$ lần tích vô hướng, với định thức $-8$, nên nó xác định âm. Trên $\mathbb{C}$ đại số này trở thành $\mathfrak{sl}_2$. Các Chương 1, 4 và 5 dùng nó.

## Đại số $\mathfrak{sl}_2$

$\mathfrak{sl}_2$ là đại số các ma trận $2 \times 2$ có vết 0, với cơ sở $e = E_{12}$, $h = E_{11} - E_{22}$ và $f = E_{21}$. Các móc của nó là $[h, e] = 2e$, $[h, f] = -2f$ và $[e, f] = h$. Tâm của nó là 0, nó bằng đại số dẫn xuất của nó, và trên một trường đặc số khác 2 nó là đơn. Trong cơ sở $e, h, f$ ma trận của $\kappa$ là $\begin{pmatrix} 0 & 0 & 4 \\ 0 & 8 & 0 \\ 4 & 0 & 0 \end{pmatrix}$, với định thức $-128$, và $\kappa(x, y) = 4 \operatorname{tr}(xy)$. Mọi chương đều dùng nó.

## Các đại số $\mathfrak{gl}_n$ và $\mathfrak{sl}_n$

$\mathfrak{gl}_n$ là đại số mọi ma trận $n \times n$, có số chiều $n^2$. Tâm của nó là đường thẳng các ma trận vô hướng, và đại số dẫn xuất của nó là $\mathfrak{sl}_n$, có số chiều $n^2 - 1$. Dạng Killing của nó là $2n \operatorname{tr}(xy) - 2 \operatorname{tr} x \operatorname{tr} y$, bằng 0 khi $x$ là ma trận đơn vị. Các đại số cổ điển $\mathfrak{sl}_n$, $\mathfrak{so}_n$ và $\mathfrak{sp}_{2n}$ có các số chiều $n^2 - 1$, $n(n - 1)/2$ và $n(2n + 1)$. Các dạng Killing của chúng là $2n \operatorname{tr}(xy)$, $(n - 2) \operatorname{tr}(xy)$ và $(2n + 2) \operatorname{tr}(xy)$. Các Chương 1, 4, 5 và 6 dùng chúng.

## Đại số $\mathfrak{sl}_3$

$\mathfrak{sl}_3$ có số chiều 8, tâm 0, và nó bằng đại số dẫn xuất của nó. Dạng Killing của nó là $6 \operatorname{tr}(xy)$. Trong cơ sở gồm sáu ma trận $E_{ij}$ với $i \neq j$, rồi $E_{11} - E_{22}$ và $E_{22} - E_{33}$, ma trận của $\kappa$ có định thức $-5038848 = -3 \cdot 6^8$. Mọi phép suy dẫn của $\mathfrak{sl}_3$ là phép suy dẫn trong. Các ma trận chéo có vết 0 tác động lên $E_{ij}$ bằng sáu nghiệm $\varepsilon_i - \varepsilon_j$, tạo thành hệ nghiệm $A_2$. Các Chương 1, 2, 4, 5, 6, 7, 9, 11 và 12 dùng $\mathfrak{sl}_3$ và các môđun của nó.

::: figure fig:a9-root-systems {fig=a9-front-root-systems width=0.95}
Các hệ nghiệm hạng 2 trong mặt phẳng, cùng một tỉ lệ: (a) $A_2$, (b) $B_2$ và (c) $G_2$. Các nghiệm đơn $\alpha_1$ và $\alpha_2$ được vẽ có màu, các nghiệm dương khác màu đen và các nghiệm âm màu xám. Các nghiệm ngắn có độ dài 1, và các nghiệm dài có độ dài $\sqrt{2}$ trong $B_2$ và $\sqrt{3}$ trong $G_2$.
:::

## Các đại số $\mathfrak{so}_4$, $\mathfrak{so}_5$ và $\mathfrak{sp}_4$

Trên $\mathbb{C}$ đại số $\mathfrak{so}_4$ có số chiều 6 là $\mathfrak{sl}_2 \times \mathfrak{sl}_2$. Bốn nghiệm $\pm(\varepsilon_1 - \varepsilon_2)$ và $\pm(\varepsilon_1 + \varepsilon_2)$ của nó tạo thành hai cặp trực giao, hệ nghiệm $A_1 \times A_1$. Vậy $\mathfrak{so}_4$ nửa đơn và không đơn. Các đại số $\mathfrak{sp}_4$ và $\mathfrak{so}_5$ đều có số chiều $10 = 2 + 8$ và tám nghiệm. Các nghiệm của $\mathfrak{sp}_4$ là $\pm 2\varepsilon_1$ và $\pm 2\varepsilon_2$, là các nghiệm dài, và $\pm \varepsilon_1 \pm \varepsilon_2$, là các nghiệm ngắn. Các nghiệm của $\mathfrak{so}_5$ là $\pm \varepsilon_1$ và $\pm \varepsilon_2$, là các nghiệm ngắn, và $\pm \varepsilon_1 \pm \varepsilon_2$, là các nghiệm dài. Một phép quay 45 độ và một phép đổi tỉ lệ mang tập này đến tập kia. Vậy các kiểu $B_2$ và $C_2$ trùng nhau, và theo định lý đẳng cấu của Chương 9 các đại số $\mathfrak{sp}_4$ và $\mathfrak{so}_5$ đẳng cấu. Các Chương 1, 4, 5, 6, 7, 9, 11 và 12 dùng một hoặc nhiều đại số trong số này.

## Các hệ nghiệm hạng 2, $G_2$ và $E_8$

Theo cách đánh số của Bourbaki, các ma trận Cartan của $A_2$, $B_2$ và $G_2$ là $\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$, $\begin{pmatrix} 2 & -2 \\ -1 & 2 \end{pmatrix}$ và $\begin{pmatrix} 2 & -1 \\ -3 & 2 \end{pmatrix}$, với các định thức 3, 2 và 1. Ba hệ này có 6, 8 và 12 nghiệm. Các nhóm Weyl của chúng là các nhóm nhị diện cấp 6, 8 và 12. Các nghiệm cao nhất là $\alpha_1 + \alpha_2$, $\alpha_1 + 2\alpha_2$ và $3\alpha_1 + 2\alpha_2$.

Đại số Lie đơn kiểu $G_2$ có một đại số con Cartan số chiều 2 và mười hai nghiệm, nên số chiều của nó là $2 + 12 = 14$. Hệ nghiệm $E_8$ trong $\mathbb{R}^8$ có 240 nghiệm, và đại số đơn kiểu $E_8$ có số chiều $8 + 240 = 248$. Nhóm Weyl của $E_8$ có cấp 696729600. Chương 9 thu được cả hai đại số từ định lý Serre, và các Chương 6, 7, 8, 9, 11 và 12 dùng $G_2$ làm ví dụ khó nhất của chúng trong mặt phẳng.
