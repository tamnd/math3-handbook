---
title: Định thức Hankel
source: content/D2-combinatorics/02-lgv/05-lgv-hankel.md
source_hash: "993de664"
translator: agent
reviewed_by: ""
---

Các ma trận cho tới giờ có các phần tử là hệ số nhị thức. Mục này lấy một dãy số, đặt nó vào một ma trận không đổi dọc theo các đường chéo phụ, và tính định thức bằng các đường đi. Với các số Catalan của @def:catalan-number, mọi định thức này đều bằng 1.

## Ma trận Hankel của một dãy

::: definition def:lgv-hankel-determinant (Định thức Hankel)
Cho $\mu_0, \mu_1, \mu_2, \dots$ là một dãy số, và cho $n \ge 1$ và $s \ge 0$. Ma trận Hankel cấp $n$ với độ dịch $s$ là ma trận $n \times n$ $(\mu_{i+j+s})_{i,j=0}^{n-1}$. Định thức của nó là một **định thức Hankel** của dãy. Ta viết $H_n = \det(\mu_{i+j})_{i,j=0}^{n-1}$ cho độ dịch 0.
:::

::: lean def:lgv-hankel-determinant
:::

Ở đây ta đánh số các hàng và các cột từ 0, để phần tử ở góc là $\mu_0$. Với các số Catalan $1, 1, 2, 5, 14, 42, \dots$, ba định thức Hankel đầu tiên với độ dịch 0 là
$$ \det(1) = 1 , \qquad \det \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix} = 1 , \qquad \det \begin{pmatrix} 1 & 1 & 2 \\ 1 & 2 & 5 \\ 2 & 5 & 14 \end{pmatrix} = 1 . $$

## Các số Catalan

Lấy đồ thị của @def:invol-dyck-path: các điểm $(x, y)$ với $y \ge 0$ và $x + y$ chẵn, và các bước $U = (1, 1)$ và $D = (1, -1)$. Mỗi bước tăng $x$ thêm 1, nên đồ thị không có chu trình. Đặt $A_i = (-2i, 0)$ và $B_j = (2j, 0)$ với $i, j = 0, \dots, n - 1$. Một đường đi từ $A_i$ tới $B_j$ là một đường Dyck nửa độ dài $i + j$, dịch sang trái $2i$. Vậy theo @prop:gf-dyck-count có $C_{i+j}$ đường như vậy, và ma trận đường đi là ma trận Hankel của các số Catalan.

::: theorem thm:lgv-catalan-hankel (Định thức Hankel của các số Catalan) {lean="none: thư viện này chỉ có các trường hợp n = 1, 2, 3, chưa có n bất kỳ"}
Với mọi $n \ge 1$,
$$ \det(C_{i+j})_{i,j=0}^{n-1} = 1 \qquad \text{và} \qquad \det(C_{i+j+1})_{i,j=0}^{n-1} = 1 . $$
:::

::: proof
Ta chứng minh đẳng thức thứ nhất bằng đồ thị trên và @thm:lgv-lemma. Đẳng thức thứ hai là @exr:lgv-hankel-shifted. Cho $(\sigma, \mathbf{P})$ là một họ không giao nhau. Mỗi đường đi $P_i$ đi từ $x = -2i \le 0$ tới $x = 2\sigma(i) \ge 0$, nên nó có đúng một điểm trên đường thẳng $x = 0$. Gọi độ cao của điểm đó là $y_i$. Độ cao này là số chẵn, vì $x + y$ chẵn. Một đường đi đi lên từ $A_i$ trong $2i$ bước đạt tới độ cao nhiều nhất là $2i$, và tương tự nó phải đi xuống tới $B_{\sigma(i)}$ trong $2\sigma(i)$ bước. Vậy $y_i \le 2 \min(i, \sigma(i))$.

Các đường đi không gặp nhau, nên $n$ độ cao $y_0, \dots, y_{n-1}$ là các số chẵn đôi một khác nhau trong $\{0, 2, \dots, 2n - 2\}$. Có $n$ số như vậy, nên mỗi số xuất hiện đúng một lần. Chỉ một đường đi với $\min(i, \sigma(i)) = n - 1$ mới đạt tới được độ cao $2n - 2$, nên $\sigma(n - 1) = n - 1$ và $y_{n-1} = 2n - 2$. Khi đó độ cao $2n - 4$ cần $\min(i, \sigma(i)) \ge n - 2$ với $i \ne n - 1$, nên $\sigma(n - 2) = n - 2$ và $y_{n-2} = 2n - 4$. Đi xuống theo cách này ta được $\sigma = \mathrm{id}$ và $y_i = 2i$ với mọi $i$.

Một đường đi từ $(-2i, 0)$ tới $(0, 2i)$ trong $2i$ bước chỉ có thể dùng các bước $U$, và một đường đi từ $(0, 2i)$ tới $(2i, 0)$ chỉ dùng các bước $D$. Vậy $P_i$ là hình lều $U^{2i} D^{2i}$. Các hình lều không gặp nhau, vì $P_i$ ở độ cao $2i - \lvert x \rvert$ trên đường thẳng $x$. Vậy có đúng một họ không giao nhau, với dấu $+1$ và trọng số 1, và định thức bằng 1.
:::

@fig:lgv-hankel-dyck cho thấy họ các hình lều với $n = 4$. Các bước ở đây không phải là các bước E và N, nên @lem:lgv-crossing không áp dụng được. Phép đếm các độ cao trên đường thẳng $x = 0$ thay thế nó: nó cho $\sigma = \mathrm{id}$ và họ đường đi trong cùng một lập luận.

::: figure fig:lgv-hankel-dyck {fig=d2-lgv-hankel-dyck width=1.0}
Họ không giao nhau duy nhất của $\det(C_{i+j})_{i,j=0}^{3}$. Đường đi $P_i$ là hình lều từ $A_i = (-2i, 0)$ tới $B_i = (2i, 0)$, tô màu theo $i$; $P_0$ là một điểm duy nhất tại gốc tọa độ. Trên đường thẳng $x = 0$ các hình lều có các độ cao 0, 2, 4 và 6.
:::

Với độ dịch 2, câu trả lời không phải là 1: phép kiểm thử `TestHankel` tìm được $\det(C_{i+j+2})_{i,j=0}^{n-1} = n + 1$ với $n \le 10$.

## Đường Motzkin và trọng số

Một [đường Motzkin]{.idx} độ dài $m$ dùng các bước $U$, $D$ và bước ngang $H = (1, 0)$, đi từ $(0, 0)$ tới $(m, 0)$, và không bao giờ đi xuống dưới trục. Các số Motzkin $M_m$ đếm các đường này: $1, 1, 2, 4, 9, 21, 51, \dots$ Đặt $A_i = (-i, 0)$ và $B_j = (j, 0)$. Chứng minh của @thm:lgv-catalan-hankel vẫn đúng với các độ cao $y_i \le \min(i, \sigma(i))$ trên đường thẳng $x = 0$, và cho $\det(M_{i+j})_{i,j=0}^{n-1} = 1$. Họ duy nhất lại là họ các hình lều $U^i D^i$. Độ dịch 1 thì khác, và @exr:lgv-motzkin-hankel tính nó.

Giờ gán cho mỗi bước $D$ kết thúc tại độ cao $k - 1$ trọng số $\lambda_k$, và mỗi bước $H$ tại độ cao $k$ trọng số $b_k$. Gọi $\mu_m$ là tổng trọng số của các đường Motzkin độ dài $m$. Cùng họ các hình lều đó là họ không giao nhau duy nhất, và hình lều $P_i$ có các bước $D$ kết thúc tại các độ cao $i - 1, \dots, 0$. Vậy
$$ \det(\mu_{i+j})_{i,j=0}^{n-1} = \prod_{i=1}^{n-1} \lambda_1 \lambda_2 \cdots \lambda_i = \lambda_1^{n-1} \lambda_2^{n-2} \cdots \lambda_{n-1} . $$ {#eq:lgv-weighted-hankel}
Các trọng số $b_k$ không xuất hiện. Viennot [@viennot1985] đã dùng các đường đi có trọng số này cho một lý thuyết tổ hợp về [đa thức trực giao]{.idx}. Trong lý thuyết này các $\mu_m$ là các mômen của một độ đo, còn các $\lambda_k$ và $b_k$ là các số trong hệ thức truy hồi ba số hạng của các đa thức của nó.

## Các định thức xác định điều gì

Một định thức Hankel là một đa thức theo các số hạng của dãy, và số hạng cuối cùng tham gia theo một cách đơn giản. Trong $H_n$ số hạng $\mu_{2n-2}$ chỉ xuất hiện ở phần tử góc tại $(n - 1, n - 1)$. Khai triển theo hàng cuối: $H_n = H_{n-1} \mu_{2n-2} + R$, trong đó $R$ chỉ phụ thuộc vào $\mu_0, \dots, \mu_{2n-3}$. Điều tương tự đúng với độ dịch 1, với $\mu_{2n-1}$ ở góc.

Vậy nếu mọi định thức Hankel với độ dịch 0 và 1 đều khác không, chúng xác định dãy số, từng số hạng một. Với các số Catalan chúng đều bằng 1, và các số Catalan là dãy duy nhất có tính chất này. Chẳng hạn, $\mu_0 = H_1 = 1$ và $\mu_1 = 1$, rồi $\mu_0 \mu_2 - \mu_1^2 = 1$ cho $\mu_2 = 2$, và $\mu_1 \mu_3 - \mu_2^2 = 1$ cho $\mu_3 = 5$.

::: check chk:lgv-hankel
1. Tính $\det(C_{i+j+1})_{i,j=0}^{1}$ và $\det(C_{i+j+2})_{i,j=0}^{1}$ từ các ma trận.
2. Dùng các số Motzkin $1, 1, 2, 4, 9$ để tính $\det(M_{i+j})_{i,j=0}^{2}$.
:::
