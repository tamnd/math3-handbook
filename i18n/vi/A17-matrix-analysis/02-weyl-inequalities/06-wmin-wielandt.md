---
title: Một tập trị riêng bất kỳ
source: content/A17-matrix-analysis/02-weyl-inequalities/06-wmin-wielandt.md
source_hash: "ddeba36e"
translator: agent
reviewed_by: ""
---

Định lý Courant và Fischer viết một trị riêng dưới dạng max-min, và nguyên lý cực đại Ky Fan viết tổng của $k$ trị riêng lớn nhất dưới dạng một giá trị lớn nhất. Năm 1955, H. Wielandt tìm ra một công thức chứa cả hai [@wielandt1955]. Công thức này xét một tổng bất kỳ của các trị riêng, với một xích các không gian con thay cho một không gian con.

::: theorem thm:wmin-wielandt (Wielandt) {lean="none: Mathlib không có định lý Courant và Fischer cho mọi trị riêng"}
Cho $A \in H_n$ và $1 \le i_1 < i_2 < \dots < i_k \le n$. Khi đó
$$ \sum_{j = 1}^k \lambda_{i_j}(A) = \max_{S_1 \subset \dots \subset S_k} \; \min \Big\{ \sum_{j = 1}^k x_j^*Ax_j : x_1, \dots, x_k \text{ trực chuẩn}, \ x_j \in S_j \Big\} , $$ {#eq:wmin-wielandt}
trong đó giá trị lớn nhất lấy trên các xích không gian con của $\mathbb{C}^n$ với $\dim S_j = i_j$.
:::

Ta gọi @eq:wmin-wielandt là **nguyên lý minimax Wielandt**. Giá trị nhỏ nhất tồn tại theo @thm:mcont-extreme-value, vì các dãy trực chuẩn với $x_j \in S_j$ tạo thành một tập đóng và bị chặn trong $\mathbb{C}^{nk} = \mathbb{R}^{2nk}$, và tập này compact theo @thm:cpt-heine-borel. Tập này khác rỗng: quá trình Gram-Schmidt (@alg:cip-gram-schmidt) áp dụng cho một cơ sở của $S_k$ bắt đầu bằng các cơ sở của $S_1, S_2, \dots$ cho một dãy như vậy, vì $\dim S_j \ge j$.

Với $k = 1$, công thức là dạng max-min của @eq:wmin-courant-fischer. Với $i_j = j$, dãy vectơ là một cơ sở trực chuẩn của $S_k$, tổng là một vết, và công thức là @thm:wmin-ky-fan.

Chứng minh cần một bổ đề về một xích tăng và một xích giảm các không gian con.

::: lemma lem:wmin-two-chains (Hai xích) {lean="none: Mathlib có các không gian con và số chiều của chúng, nhưng không có bổ đề này"}
Cho $S_1 \subset \dots \subset S_k$ và $W_1 \supset \dots \supset W_k$ là các không gian con của một không gian tích trong phức hữu hạn chiều, với
$$ \dim(S_l \cap W_j) \ge l - j + 1 \qquad \text{với } 1 \le j \le l \le k . $$ {#eq:wmin-two-chains-hyp}
Khi đó có một không gian con $X$ có số chiều $k$ với $\dim(X \cap S_l) \ge l$ và $\dim(X \cap W_l) \ge k - l + 1$ với $l = 1, \dots, k$.
:::

::: proof
Ta dùng quy nạp theo $k$. Mỗi bước cũng hạ số chiều của không gian đi một. Với $k = 1$, giả thiết nói rằng $S_1 \cap W_1 \ne 0$, và $X$ là bao tuyến tính của một vectơ khác không trong đó.

Cho $k \ge 2$. Theo @eq:wmin-two-chains-hyp với $j = l = 1$, có một vectơ đơn vị $a$ trong $S_1 \cap W_1$. Cho $r$ là chỉ số lớn nhất với $a \in W_r$. Cho $Y$ là phần bù trực giao của $a$ và $P$ là phép chiếu trực giao lên $Y$. Hạt nhân của nó là bao tuyến tính của $a$. Vậy với một không gian con $Z$, $\dim P(Z) = \dim Z - 1$ nếu $a \in Z$, và $\dim P(Z) = \dim Z$ nếu $a \notin Z$. Trong $Y$ ta lập hai xích có độ dài $k - 1$. Xích tăng là $S'_l = P(S_{l + 1})$. Xích giảm bỏ đi $W_r$: nó là $W'_j = P(W_j)$ với $j < r$ và $W'_j = P(W_{j + 1})$ với $r \le j \le k - 1$.

Ta kiểm tra @eq:wmin-two-chains-hyp cho các xích mới, với $j \le l \le k - 1$. Luôn có $P(Z \cap Z') \subset P(Z) \cap P(Z')$. Nếu $j < r$, thì $a \in S_{l + 1} \cap W_j$, nên
$$ \dim(S'_l \cap W'_j) \ge \dim P(S_{l + 1} \cap W_j) = \dim(S_{l + 1} \cap W_j) - 1 \ge (l + 1 - j + 1) - 1 = l - j + 1 . $$
Nếu $j \ge r$, thì $a \notin W_{j + 1}$, nên
$$ \dim(S'_l \cap W'_j) \ge \dim P(S_{l + 1} \cap W_{j + 1}) = \dim(S_{l + 1} \cap W_{j + 1}) \ge l - j + 1 . $$
Theo giả thiết quy nạp, có một không gian con $X'$ của $Y$ có số chiều $k - 1$ với $\dim(X' \cap S'_l) \ge l$ và $\dim(X' \cap W'_l) \ge k - l$. Đặt $X = X' + \operatorname{span}(a)$. Nó có số chiều $k$, và nó là tập các $z$ với $Pz \in X'$.

Với một không gian con $Z$, ánh xạ $P$ biến $X \cap Z$ lên toàn bộ $X' \cap P(Z)$. Thật vậy, nếu $y = Pz \in X'$ với $z \in Z$, thì $z \in X$. Vậy $\dim(X \cap Z) \ge \dim(X' \cap P(Z))$, và nếu $a \in Z$, thì $a$ sinh ra hạt nhân của $P$ trên $X \cap Z$ và $\dim(X \cap Z) = \dim(X' \cap P(Z)) + 1$. Bây giờ ta kiểm tra các khẳng định.

1. $a \in X \cap S_1$. Với $1 \le l \le k - 1$, $a \in S_{l + 1}$ và $\dim(X \cap S_{l + 1}) = \dim(X' \cap S'_l) + 1 \ge l + 1$.
2. Với $j < r$, $a \in W_j$ và $\dim(X \cap W_j) = \dim(X' \cap W'_j) + 1 \ge k - j + 1$.
3. Với $j > r$, $\dim(X \cap W_j) \ge \dim(X' \cap W'_{j - 1}) \ge k - j + 1$.
4. Với $j = r$: nếu $r = k$, thì $a \in X \cap W_k$. Nếu $r < k$, thì $X \cap W_r$ chứa $X \cap W_{r + 1}$, có số chiều ít nhất là $k - r$ theo phần 3, và cũng chứa $a$, là vectơ không nằm trong $W_{r + 1}$. Vậy $\dim(X \cap W_r) \ge k - r + 1$.
:::

::: proof (của @thm:wmin-wielandt)
Cho $u_1, \dots, u_n$ là một cơ sở riêng của $A$.

Giá trị lớn nhất ít nhất bằng tổng. Lấy $S_j = \operatorname{span}(u_1, \dots, u_{i_j})$. Nếu $x_j \in S_j$ là một vectơ đơn vị, thì $x_j^*Ax_j \ge \lambda_{i_j}(A)$ theo @lem:wmin-rayleigh. Vậy mỗi dãy trực chuẩn với $x_j \in S_j$ có $\sum_j x_j^*Ax_j \ge \sum_j \lambda_{i_j}(A)$.

Giá trị nhỏ nhất trên mỗi xích không vượt quá tổng. Cho $S_1 \subset \dots \subset S_k$ với $\dim S_j = i_j$, và đặt $W_j = \operatorname{span}(u_{i_j}, \dots, u_n)$, có số chiều $n - i_j + 1$. Theo @lem:wmin-meet,
$$ \dim(S_l \cap W_j) \ge i_l + (n - i_j + 1) - n = i_l - i_j + 1 \ge l - j + 1 , $$
vì các $i_j$ là các số nguyên tăng dần. Vậy @lem:wmin-two-chains cho một không gian con $X$ có số chiều $k$. Cho $Q$ là một ma trận $n \times k$ có các cột là một cơ sở trực chuẩn của $X$, và cho $\gamma_1 \ge \dots \ge \gamma_k$ là các trị riêng của ma trận nén $C = Q^*AQ$. Như trong chứng minh của @thm:wmin-interlacing, @eq:wmin-courant-fischer áp dụng cho $C$ trở thành
$$ \gamma_j = \min_{Z \subset X, \ \dim Z = k - j + 1} \; \max_{x \in Z, \, \lVert x \rVert = 1} x^*Ax . $$
Lấy $Z$ là một không gian con của $X \cap W_j$ có số chiều $k - j + 1$. Trên $W_j$ ta có $x^*Ax \le \lambda_{i_j}(A)$ theo @lem:wmin-rayleigh, nên $\gamma_j \le \lambda_{i_j}(A)$.

Bây giờ ta chọn các vectơ. Lấy một vectơ đơn vị $x_1$ trong $X \cap S_1$. Nếu đã chọn $x_1, \dots, x_{j - 1}$, thì chúng nằm trong $X \cap S_j$, là không gian có số chiều ít nhất là $j$. Vậy $X \cap S_j$ có một vectơ đơn vị $x_j$ trực giao với $x_1, \dots, x_{j - 1}$. Dãy $x_1, \dots, x_k$ là một cơ sở trực chuẩn của $X$. Vậy $R = (x_1, \dots, x_k)$ bằng $QU$ với một ma trận unita $U$ cỡ $k \times k$, và
$$ \sum_{j = 1}^k x_j^*Ax_j = \operatorname{tr}(R^*AR) = \operatorname{tr}(U^*CU) = \operatorname{tr}(C) = \sum_{j = 1}^k \gamma_j \le \sum_{j = 1}^k \lambda_{i_j}(A) . $$
Vậy giá trị nhỏ nhất trên xích này không vượt quá tổng. Theo phần đầu, nó bằng tổng với xích gồm các $\operatorname{span}(u_1, \dots, u_{i_j})$, và điều này chứng minh @eq:wmin-wielandt.
:::

@fig:wmin-chain vẽ hai xích trong một trường hợp với $k = 2$ không phải là một trường hợp của Ky Fan.

::: figure fig:wmin-chain {fig=a17-wmin-chain width=0.8}
Chứng minh của @thm:wmin-wielandt trong $\mathbb{R}^3$ với $i_1 = 1$ và $i_2 = 3$. Xích tăng là đường thẳng $S_1$ nằm trong $S_2 = \mathbb{R}^3$. Xích giảm là $W_1 = \mathbb{R}^3$ và đường thẳng $W_2$ sinh bởi vectơ riêng $u_3$. Không gian con $X$ (tô nền) là mặt phẳng đi qua $S_1$ và $W_2$. Vectơ đơn vị $x_1$ sinh ra $S_1$, và $x_2$ là một vectơ đơn vị của $X$ trực giao với nó.
:::

Mục 4.6 dùng định lý này để chứng minh định lý Lidskii về các trị riêng của $A + B$.

::: check chk:wmin-wielandt
1. Hãy viết @eq:wmin-wielandt với $n = 3$, $i_1 = 2$ và $i_2 = 3$. Với $A = \operatorname{diag}(3, 1, 0)$, xích trong phần đầu của chứng minh là gì?
2. Hãy kiểm tra @eq:wmin-two-chains-hyp với $k = 2$ trong $\mathbb{C}^2$, với $S_1 = W_2$ là một đường thẳng và $S_2 = W_1 = \mathbb{C}^2$, rồi tìm $X$.
3. Vì sao tập các dãy trực chuẩn với $x_j \in S_j$ là tập đóng?
:::
