---
title: Một thay đổi hạng một
source: content/A17-matrix-analysis/02-weyl-inequalities/05-wmin-rank-one.md
source_hash: "decfc4e2"
translator: agent
reviewed_by: ""
---

Cho $A \in H_n$ và $v \in \mathbb{C}^n$. Ma trận $vv^*$ nửa xác định dương và có hạng một (hoặc hạng không, nếu $v = 0$), và $A + vv^*$ là một thay đổi của $A$ theo một hướng. Các trị riêng dịch lên, và không trị riêng nào vượt qua chỗ cũ của trị riêng ở ngay trên nó.

::: theorem thm:wmin-rank-one (Một thay đổi hạng một) {lean="none: Mathlib không có định lý đan xen nào"}
Cho $A \in H_n$, $v \in \mathbb{C}^n$ và $B = A + vv^*$.

1. Các trị riêng đan xen:
$$ \lambda_1(B) \ge \lambda_1(A) \ge \lambda_2(B) \ge \lambda_2(A) \ge \dots \ge \lambda_n(B) \ge \lambda_n(A) . $$ {#eq:wmin-rank-one}
2. Ngược lại, cho $\beta_1 \ge \alpha_1 \ge \beta_2 \ge \alpha_2 \ge \dots \ge \beta_n \ge \alpha_n$ là các số thực. Khi đó có một vectơ thực $v$ sao cho $\operatorname{diag}(\alpha_1, \dots, \alpha_n) + vv^*$ có các trị riêng $\beta_1, \dots, \beta_n$.
:::

::: proof
Phần 1. Vì $vv^*$ nửa xác định dương, @cor:man-weyl cho $\lambda_k(B) \ge \lambda_k(A) + \lambda_n(vv^*) \ge \lambda_k(A)$. Với các bất đẳng thức còn lại, cho $1 \le k \le n - 1$, và cho $N$ là không gian con gồm các $x$ với $v^*x = 0$. Nó có số chiều ít nhất là $n - 1$, và $x^*Bx = x^*Ax + |v^*x|^2 = x^*Ax$ với $x \in N$. Cho $T$ là một không gian con có số chiều $k + 1$. Theo @lem:wmin-meet, $T \cap N$ có số chiều ít nhất là $k$, nên nó chứa một không gian con $T'$ có số chiều $k$. Khi đó
$$ \min_{x \in T, \, \lVert x \rVert = 1} x^*Bx \le \min_{x \in T', \, \lVert x \rVert = 1} x^*Bx = \min_{x \in T', \, \lVert x \rVert = 1} x^*Ax \le \lambda_k(A) , $$
theo @eq:wmin-courant-fischer cho $A$. Giá trị lớn nhất của vế trái trên các $T$ là $\lambda_{k + 1}(B)$, nên $\lambda_{k + 1}(B) \le \lambda_k(A)$.

Phần 2. Ta đi theo chứng minh của @thm:wmin-inverse-interlacing. Đặt $D = \operatorname{diag}(\alpha_1, \dots, \alpha_n)$, $f(x) = \prod_k (x - \beta_k)$ và $g(x) = \prod_l (x - \alpha_l)$. Với $x$ khác mọi $\alpha_l$, ma trận $xI - D$ khả nghịch, và
$$ xI - D - vv^* = (xI - D)\big(I - (xI - D)^{-1}vv^*\big) . $$
Với các vectơ $p$ và $q$, ma trận $pq^*$ có hạng không quá một, nên $0$ là trị riêng của nó ít nhất $n - 1$ lần, và trị riêng còn lại là vết $q^*p$. Vậy $\det(I - pq^*) = 1 - q^*p$. Với $p = (xI - D)^{-1}v$ và $q = v$, ta được
$$ \det(xI - D - vv^*) = g(x)\Big(1 - \sum_{i = 1}^n \frac{|v_i|^2}{x - \alpha_i}\Big) = g(x) - \sum_{i = 1}^n |v_i|^2 \prod_{l \ne i} (x - \alpha_l) , $$ {#eq:wmin-rank-one-det}
và hai vế là các đa thức, nên đẳng thức đúng với mọi $x$. Trước hết giả sử dãy bất đẳng thức là ngặt. Khi đó các $\alpha_l$ đôi một khác nhau, và $h = g - f$ có bậc không quá $n - 1$. Như trong chứng minh của @thm:wmin-inverse-interlacing, tại $n$ điểm $\alpha_i$, $h$ bằng $\sum_i c_i \prod_{l \ne i} (x - \alpha_l)$ với
$$ c_i = -\frac{f(\alpha_i)}{g'(\alpha_i)} , $$ {#eq:wmin-rank-one-weights}
nên hai đa thức bằng nhau. Dấu của $g'(\alpha_i)$ là $(-1)^{i - 1}$. Trong $f(\alpha_i)$, các thừa số với $k \le i$ âm, nên dấu của nó là $(-1)^i$. Vậy $c_i > 0$, và $v_i = \sqrt{c_i}$ cho $\det(xI - D - vv^*) = g - h = f$. Nếu dãy bất đẳng thức không ngặt, thì $\alpha_i = \beta_i$ hoặc $\alpha_i = \beta_{i + 1}$ với một $i$ nào đó. Xóa $\alpha_i$ và số $\beta$ bằng nó. Các dãy ngắn hơn đan xen theo cùng một mẫu, như trong Trường hợp 2 của @thm:wmin-inverse-interlacing. Lấy một vectơ $v'$ cho chúng, theo quy nạp theo $n$, và đặt $v_i = 0$. Khi đó $D + vv^*$ là ma trận của các dãy ngắn hơn, thêm phần tử $\alpha_i$ trên đường chéo và các số không ở mọi chỗ khác trong hàng và cột của nó. Với $n = 1$, vectơ $v = \sqrt{\beta_1 - \alpha_1}$ thỏa yêu cầu.
:::

Tổng các số $|v_i|^2$ chỉ cần đến các vết: $\operatorname{tr}(vv^*) = \lVert v \rVert^2$, nên
$$ \lVert v \rVert^2 = \sum_k \lambda_k(B) - \sum_k \lambda_k(A) . $$
Nói riêng, $\lambda_1(B) - \lambda_1(A) \le \lVert v \rVert^2$, và tổng độ dịch của mọi trị riêng là $\lVert v \rVert^2$.

::: example
Cho $A = \operatorname{diag}(3, 1, 0)$ và $v = \sqrt{2}\, e_2$, một vectơ riêng của $A$. Khi đó $A + vv^* = \operatorname{diag}(3, 3, 0)$. Trị riêng $1$ dịch tới $3$, và các trị riêng khác đứng yên. Dãy bất đẳng thức @eq:wmin-rank-one thành $3 \ge 3 \ge 3 \ge 1 \ge 0 \ge 0$. Tổng quát, nếu $Av = \alpha v$, thì $(A + vv^*)v = (\alpha + \lVert v \rVert^2)v$, và trên phần bù trực giao của $v$ hai ma trận bằng nhau. Vậy một thay đổi hạng một dọc theo một vectơ riêng chỉ dịch một trị riêng, và độ dịch là $\lVert v \rVert^2$.
:::

## Hàm thế kỷ

Cho $A = \operatorname{diag}(\alpha_1, \dots, \alpha_n)$ với $\alpha_1 > \dots > \alpha_n$, và cho mỗi $v_i$ khác không. Trong một cơ sở riêng, mỗi ma trận Hermite là ma trận chéo, và đoạn cuối của mục này xét các trị riêng lặp và các phần tử bằng không của $v$. Theo @eq:wmin-rank-one-det, các trị riêng của $A + vv^*$ là các nghiệm của hàm hữu tỉ
$$ \varphi(x) = 1 + \sum_{i = 1}^n \frac{|v_i|^2}{\alpha_i - x} . $$ {#eq:wmin-secular}
Hàm này có một cực điểm tại mỗi $\alpha_i$, và $\varphi'(x) = \sum_i |v_i|^2/(\alpha_i - x)^2 > 0$, nên $\varphi$ tăng trên mỗi khoảng giữa hai cực điểm. Gần $\alpha_i$, số hạng $|v_i|^2/(\alpha_i - x)$ trội hơn các số hạng khác. Vậy $\varphi$ dần tới $-\infty$ ở bên phải mỗi cực điểm và dần tới $+\infty$ ở bên trái. Trên khoảng $(\alpha_{i + 1}, \alpha_i)$, nó chạy từ $-\infty$ tới $+\infty$ và có đúng một nghiệm. Ở bên phải $\alpha_1$, nó chạy từ $-\infty$ lên tới giới hạn $1$ tại $+\infty$, và có một nghiệm. Ở bên trái $\alpha_n$, mọi số hạng đều dương và $\varphi > 1$. Đó là $n$ nghiệm, một nghiệm trong mỗi khe và một nghiệm ở trên $\alpha_1$, và chúng cho dạng ngặt của @eq:wmin-rank-one. @fig:wmin-secular vẽ đồ thị.

::: figure fig:wmin-secular {fig=a17-wmin-secular width=0.9}
Hàm thế kỷ $\varphi(x) = 1 + \sum_i |v_i|^2/(\alpha_i - x)$ với $\alpha = (3, 1, 0)$ và $|v_i|^2 = (5/24, 5/8, 7/6)$. Các đường nét đứt là các cực điểm $\alpha_i$. Hàm tăng trên mỗi mảnh, và các nghiệm $1/2$, $2$ và $7/2$ của nó là các trị riêng của $\operatorname{diag}(\alpha) + vv^*$. Đường chấm chấm là giới hạn $1$.
:::

Phương trình $\varphi(x) = 0$ được gọi là phương trình thế kỷ. Mỗi nghiệm nằm trong một khoảng đã biết, trên đó $\varphi$ tăng, nên dễ tính nghiệm đó. C3 dùng điều này trong phương pháp chia để trị cho ma trận ba đường chéo.

Nếu một $v_i = 0$, thì $\alpha_i$ vẫn là một trị riêng, với vectơ riêng $e_i$. Các trị riêng khác đến từ ma trận đã bỏ hàng $i$ và cột $i$. Một $\alpha_i$ lặp được đưa về trường hợp này bằng một phép đổi cơ sở unita trong không gian riêng của nó, sao cho ở đó $v$ còn nhiều nhất một phần tử khác không.

::: check chk:wmin-rank-one
1. Cho $A = \operatorname{diag}(2, 0)$ và $v = (1, 1)$. Hãy tìm các trị riêng của $A + vv^*$ và kiểm tra dãy bất đẳng thức @eq:wmin-rank-one.
2. Ma trận $\operatorname{diag}(4, 2) + vv^*$ có thể có các trị riêng $5$ và $1$ với một $v$ nào đó không?
3. Với $n = 1$, $\varphi(x)$ là gì, và nghiệm của nó là gì?
:::
