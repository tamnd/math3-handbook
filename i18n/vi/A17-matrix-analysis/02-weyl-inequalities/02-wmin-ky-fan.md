---
title: Tổng các trị riêng lớn nhất
source: content/A17-matrix-analysis/02-weyl-inequalities/02-wmin-ky-fan.md
source_hash: "7d46fa0e"
translator: agent
reviewed_by: ""
---

Trị riêng lớn nhất là giá trị lớn nhất của $x^*Ax$ trên các vectơ đơn vị $x$. Trên hai vectơ trực chuẩn, giá trị lớn nhất của $x_1^*Ax_1 + x_2^*Ax_2$ là $\lambda_1(A) + \lambda_2(A)$. Cho $U$ là ma trận $n \times k$ có các cột $x_1, \dots, x_k$. Các cột trực chuẩn khi và chỉ khi $U^*U = I_k$, và khi đó
$$ \operatorname{tr}(U^*AU) = \sum_{j = 1}^k x_j^*Ax_j . $$
Mục 2.4 gọi $U^*AU$ là một ma trận nén của $A$.

::: theorem thm:wmin-ky-fan (Ky Fan) {lean="none: Mathlib có vết và các trị riêng của một ma trận Hermite, nhưng không có giá trị lớn nhất này"}
Cho $A \in H_n$ và $1 \le k \le n$. Khi đó
$$ \lambda_1(A) + \dots + \lambda_k(A) = \max \{ \operatorname{tr}(U^*AU) : U \in \mathbb{C}^{n \times k}, \ U^*U = I_k \} . $$ {#eq:wmin-ky-fan}
Giá trị lớn nhất đạt được tại $U = (u_1, \dots, u_k)$ với mỗi cơ sở riêng $u_1, \dots, u_n$ của $A$.
:::

Ta gọi @eq:wmin-ky-fan là **nguyên lý cực đại Ky Fan**. Với $k = 1$ nó là cận $x^*Ax \le \lambda_1(A)$ của @thm:rayleigh, cận này đúng trên $\mathbb{C}$ theo @eq:man-rayleigh-average. Chứng minh đưa định lý về một phát biểu về các trọng số.

::: proof
Cho $u_1, \dots, u_n$ là một cơ sở riêng của $A$, và cho $x_1, \dots, x_k$ là các cột của $U$. Mỗi $x_j$ có các tọa độ $u_i^*x_j$ trong cơ sở riêng, nên @eq:man-rayleigh-average cho
$$ \operatorname{tr}(U^*AU) = \sum_{j = 1}^k \sum_{i = 1}^n \lambda_i(A)|u_i^*x_j|^2 = \sum_{i = 1}^n \lambda_i(A) w_i, \qquad w_i = \sum_{j = 1}^k |u_i^*x_j|^2 = \lVert U^*u_i \rVert^2 . $$
Ta chỉ ra rằng $0 \le w_i \le 1$ và $w_1 + \dots + w_n = k$. Ma trận $P = UU^*$ thỏa $P^* = P$ và $P^2 = U(U^*U)U^* = P$. Với mỗi $v$, các vectơ $Pv$ và $v - Pv$ trực giao, vì $P^*(I - P) = P - P^2 = 0$. Vậy $\lVert v \rVert^2 = \lVert Pv \rVert^2 + \lVert v - Pv \rVert^2 \ge \lVert Pv \rVert^2$. Bây giờ $w_i = u_i^*Pu_i = \lVert Pu_i \rVert^2 \le \lVert u_i \rVert^2 = 1$. Cho $W$ là ma trận unita có các cột $u_i$. Khi đó
$$ \sum_i w_i = \operatorname{tr}(W^*PW) = \operatorname{tr}(P) = \operatorname{tr}(UU^*) = \operatorname{tr}(U^*U) = k . $$
Viết $\lambda_i$ thay cho $\lambda_i(A)$. Vì $\lambda_i \ge \lambda_k$ với $i \le k$ và $\lambda_i \le \lambda_k$ với $i > k$,
$$ \sum_{i = 1}^n \lambda_iw_i - \sum_{i = 1}^k \lambda_i = \sum_{i \le k} (\lambda_i - \lambda_k)(w_i - 1) + \sum_{i > k} (\lambda_i - \lambda_k)w_i + \lambda_k \Big( \sum_{i = 1}^n w_i - k \Big) . $$ {#eq:wmin-weights}
Trong tổng thứ nhất mỗi số hạng không lớn hơn $0$, vì $w_i \le 1$. Trong tổng thứ hai mỗi số hạng không lớn hơn $0$, vì $w_i \ge 0$. Số hạng cuối bằng $0$. Vậy $\operatorname{tr}(U^*AU) \le \lambda_1 + \dots + \lambda_k$. Với $U = (u_1, \dots, u_k)$, ma trận $U^*AU$ là $\operatorname{diag}(\lambda_1, \dots, \lambda_k)$, và vết bằng tổng đó.
:::

Chứng minh cũng cho thấy khi nào giá trị lớn nhất đạt được. Nếu $\lambda_k(A) > \lambda_{k + 1}(A)$ và vết bằng giá trị lớn nhất, thì tổng thứ hai của @eq:wmin-weights bằng $0$, nên $U^*u_i = 0$ với $i > k$. Vậy giá trị lớn nhất đạt được khi và chỉ khi các cột của $U$ sinh ra $\operatorname{span}(u_1, \dots, u_k)$.

::: example
Lấy $U = (e_{j_1}, \dots, e_{j_k})$ với các chỉ số đôi một khác nhau $j_1, \dots, j_k$. Khi đó $U^*AU$ là một ma trận con chính, và định lý cho
$$ a_{j_1j_1} + \dots + a_{j_kj_k} \le \lambda_1(A) + \dots + \lambda_k(A) . $$
Vậy tổng của $k$ phần tử chéo bất kỳ không vượt quá tổng của $k$ trị riêng lớn nhất. Đây là một nửa của định lý I. Schur về đường chéo, và Chương 4 chứng minh định lý này cùng với chiều đảo của nó, do A. Horn.
:::

Giá trị lớn nhất của các hàm tuyến tính là một hàm lồi. Đây là lý do của hệ quả tiếp theo.

::: corollary cor:wmin-fan-sum (Tổng các trị riêng lớn nhất) {lean="none: Mathlib không có nguyên lý cực đại Ky Fan"}
Cho $1 \le k \le n$ và đặt $f_k(A) = \lambda_1(A) + \dots + \lambda_k(A)$ với $A \in H_n$. Khi đó với $A, B \in H_n$ và $0 \le t \le 1$:

1. $f_k(A + B) \le f_k(A) + f_k(B)$, và $f_n(A + B) = f_n(A) + f_n(B)$;
2. $f_k((1 - t)A + tB) \le (1 - t)f_k(A) + tf_k(B)$, nên $f_k$ là một hàm lồi trên $H_n$.

Nói riêng, $\lambda_1$ lồi và $\lambda_n$ lõm trên $H_n$.
:::

::: proof
Cố định $U$ với $U^*U = I_k$. Khi đó $\operatorname{tr}(U^*(A + B)U) = \operatorname{tr}(U^*AU) + \operatorname{tr}(U^*BU) \le f_k(A) + f_k(B)$ theo @thm:wmin-ky-fan. Lấy giá trị lớn nhất theo $U$ ở vế trái. Với $k = n$, $f_n$ là vết, một hàm tuyến tính. Với phần 2, để ý rằng $\lambda_i(cA) = c\lambda_i(A)$ với $c \ge 0$, vì phép nhân với $c$ giữ nguyên thứ tự. Vậy $f_k(cA) = cf_k(A)$, và phần 1 cho $f_k((1 - t)A + tB) \le f_k((1 - t)A) + f_k(tB) = (1 - t)f_k(A) + tf_k(B)$. Cuối cùng $\lambda_n(A) = -\lambda_1(-A)$, và hàm đối của một hàm lồi là một hàm lõm.
:::

Phần 1 nói rằng $\lambda(A + B)$ có các tổng riêng không vượt quá các tổng riêng của $\lambda(A) + \lambda(B)$, với cùng tổng toàn bộ. Chương 3 gọi quan hệ này là tính trội. Nói chung, các trị riêng ở giữa không lồi cũng không lõm, và @exr:wmin-lambda2-not-convex cho một ví dụ.

::: check chk:wmin-ky-fan
1. Cho $A = \operatorname{diag}(3, 1, -2)$. Hãy viết ra một ma trận $U$ cỡ $3 \times 2$ với $U^*U = I$ và $\operatorname{tr}(U^*AU) = 4$, và một ma trận như vậy với $\operatorname{tr}(U^*AU) = 1$.
2. Một ma trận Hermite $3 \times 3$ có các phần tử chéo $4$, $1$ và $1$. Ví dụ trên cho những cận dưới nào của $\lambda_1(A)$ và của $\lambda_1(A) + \lambda_2(A)$?
3. Dùng @cor:wmin-fan-sum với $k = 1$ để chứng minh $\lambda_1(A + B) \le \lambda_1(A) + \lambda_1(B)$, và so sánh với @cor:man-weyl.
:::
