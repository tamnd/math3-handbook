---
title: "Tính tự tương hợp"
source: content/C4-optimization/09-interior-point/04-ipm-self-concordance.md
source_hash: "b8800a77"
translator: agent
reviewed_by: ""
---

Mỗi lần định tâm của phương pháp hàm chắn là một lần chạy phương pháp Newton tắt dần. Cận của @thm:qnwt-damped cho các bước của nó chứa các hằng số $\mu$, $M$ và $L$ của ma trận Hesse, và các hằng số này phụ thuộc vào hệ tọa độ. Một hàm chắn không có các hằng số như vậy: ma trận Hesse của nó tiến ra vô cùng tại biên. Y. Nesterov và A. Nemirovski đã tìm ra lớp hàm thích hợp [@nesterov1994]. Điều kiện của lớp này gắn đạo hàm bậc ba với đạo hàm bậc hai, và cả hai vế thay đổi theo cùng một cách khi đổi hệ tọa độ.

::: definition def:ipm-self-concordant (Hàm tự tương hợp)
Cho $f$ lồi và thuộc lớp $C^3$ trên một tập lồi mở $D \subseteq \mathbb{R}^n$. Khi đó $f$ là **tự tương hợp** nếu với mọi $x \in D$ và $v \in \mathbb{R}^n$, hàm $\phi(s) = f(x + sv)$ thỏa mãn
$$ \lvert \phi'''(s) \rvert \le 2 \, \phi''(s)^{3/2} $$ {#eq:ipm-self-concordant}
với mọi $s$ sao cho $x + sv \in D$.
:::

::: lean def:ipm-self-concordant
:::

Các hàm tuyến tính và các hàm bậc hai lồi là tự tương hợp, vì $\phi''' = 0$. Với $\phi(s) = -\log s$ ta được $\phi'' = 1/s^2$ và $\phi''' = -2/s^3$, nên @eq:ipm-self-concordant đúng với dấu bằng. Hằng số $2$ chỉ là một cách chọn thang đo, chọn sao cho $-\log$ thỏa mãn nó đúng với dấu bằng. Hàm $e^s$ không tự tương hợp, vì $\phi'''/\phi''^{3/2} = e^{-s/2}$ không bị chặn (@exr:ipm-log-self-concordant).

::: proposition prop:ipm-self-concordant-calculus (Các quy tắc cho tính tự tương hợp) {lean="none: ba quy tắc cần đạo hàm cấp ba của tổng và hợp, điều dài để xử lý trong Lean"}
1. Nếu $f$ tự tương hợp và $a \ge 1$ thì $a f$ tự tương hợp.
2. Nếu $f_1$ và $f_2$ tự tương hợp thì $f_1 + f_2$ tự tương hợp trên giao của các miền xác định của chúng.
3. Nếu $f$ tự tương hợp thì $x \mapsto f(Bx + d)$ tự tương hợp, với mọi ma trận $B$ và vectơ $d$.
:::

::: proof
1. $\lvert a \phi''' \rvert \le 2 a \phi''^{3/2} \le 2 (a \phi'')^{3/2}$, vì $a \le a^{3/2}$. 2. Với $u_k = \phi_k'' \ge 0$, ta có $\lvert \phi_1''' + \phi_2''' \rvert \le 2 (u_1^{3/2} + u_2^{3/2}) \le 2 (u_1 + u_2)^{3/2}$, vì $u \mapsto u^{3/2}$ lồi và bằng không tại $0$, do đó siêu cộng tính. 3. Thu hẹp của $x \mapsto f(Bx + d)$ lên một đường thẳng là thu hẹp của $f$ lên một đường thẳng.
:::

Vậy $t \langle c, x \rangle - \sum_i \log (b_i - a_i^{\mathsf T} x)$ tự tương hợp với mọi $t \ge 0$: mỗi số hạng là $-\log$ sau một phép thế afin, và số hạng tuyến tính không thêm gì vào $\phi''$ hay $\phi'''$. Điều này bao gồm mọi bài toán định tâm của một quy hoạch tuyến tính.

## Phương pháp Newton trên một hàm tự tương hợp

::: theorem thm:ipm-self-concordant-newton (Newton tắt dần trên một hàm tự tương hợp) {lean="none: Mathlib không có kết quả hội tụ cho phương pháp Newton trên các hàm tự tương hợp"}
Cho $f$ lồi ngặt và tự tương hợp, với các tập mức dưới đóng và giá trị nhỏ nhất $p^*$. Chạy @alg:qnwt-damped-newton với $\alpha \in (0, \frac12)$ và $\beta \in (0, 1)$, và đặt
$$ \eta = \frac{1 - 2\alpha}{4} , \qquad \gamma = \frac{\alpha \beta \eta^2}{1 + \eta} . $$

1. Nếu $\lambda(x_k) > \eta$ thì $f(x_{k+1}) \le f(x_k) - \gamma$.
2. Nếu $\lambda(x_k) \le \eta$ thì phép tìm kiếm theo đường lấy $t = 1$, và $2 \lambda(x_{k+1}) \le \big( 2 \lambda(x_k) \big)^2$.

Vậy $f(x_k) - p^* \le \varepsilon$ với mọi $k$ không nhỏ hơn $(f(x_0) - p^*)/\gamma + \log_2 \log_2 (1/\varepsilon)$, với $\varepsilon \in (0, \frac12)$.
:::

Kế hoạch chứng minh gồm ba bước [@boyd2004, Section 9.6]. Cho $p$ là bước Newton tại $x$ và $\lambda = \lambda(x)$.

1. Lấy tích phân @eq:ipm-self-concordant hai lần dọc theo tia cho $f(x + sp) \le f(x) - s \lambda^2 - s \lambda - \log(1 - s\lambda)$ với $0 \le s < 1/\lambda$. Bước $s = 1/(1 + \lambda)$ qua phép thử Armijo, nên phép tìm kiếm quay lui dừng tại $s \ge \beta / (1 + \lambda)$. Khi đó mức giảm ít nhất là $\alpha \beta \lambda^2 / (1 + \lambda) \ge \gamma$ khi $\lambda > \eta$.
2. Với $\lambda \le \eta$, cận của bước 1 tại $s = 1$ qua phép thử. Cùng phép lấy tích phân đó cho gradient cho $\lambda(x + p) \le \lambda^2 / (1 - \lambda)^2 \le 2 \lambda^2$, vì $\lambda \le \frac14$.
3. Phần 1 chỉ có thể đúng cho nhiều nhất $(f(x_0) - p^*)/\gamma$ bước. Trong phần 2, số $2\lambda$ được bình phương ở mỗi bước, bắt đầu từ dưới $\frac12$, và $f(x) - p^* \le \lambda(x)^2$ khi $\lambda(x) \le 0.68$.

Cận này không chứa số chiều hay bất kỳ hằng số nào của $f$. Nó chỉ phụ thuộc vào $\alpha$, $\beta$ và khe ban đầu. Với $\alpha = 0.1$ và $\beta = 0.8$, hệ số $1/\gamma = (20 - 8\alpha)/\big(\alpha \beta (1 - 2\alpha)^2\big)$ bằng $375$, cao hơn nhiều so với các số đếm trong thực hành. Trong các lần chạy của @exr:ipm-barrier-counts-compute trên một quy hoạch tuyến tính với $100$ ràng buộc, mỗi lần định tâm tốn từ $1$ đến $12$ bước Newton.

Định lý áp dụng cho mỗi lần định tâm của một quy hoạch tuyến tính. Tại tâm cũ $x^*(t)$, hàm mới $\kappa t f + \varphi$ vượt giá trị nhỏ nhất của nó nhiều nhất $m(\kappa - 1 - \log \kappa)$. Với $\kappa = 1 + 1/\sqrt m$, lượng này nhỏ hơn $\frac12$, nên mỗi lần định tâm tốn một số bước Newton bị chặn. Khoảng $\sqrt m \log (m/(t_0 \varepsilon))$ lần định tâm là đủ, và tổng số bước Newton là $O(\sqrt m \log (m/(t_0 \varepsilon)))$ [@boyd2004, Section 11.5]. @sec:ipm-path-following chứng minh trực tiếp một cận dạng này cho các quy hoạch tuyến tính.

## Ellipsoid Dikin

Ma trận Hesse của một hàm tự tương hợp cũng cho biết một bước có thể đi xa tới đâu. Ellipsoid $\{ y : (y - x)^{\mathsf T} \nabla^2 f(x) (y - x) < 1 \}$ quanh $x$ nằm trong miền xác định của $f$ [@nesterov2018, Section 5.1]. I. Dikin đã dùng các ellipsoid này cho các quy hoạch tuyến tính năm 1967 [@dikin1967]. Với hàm chắn của một đa diện, chứng minh rất ngắn. Với $s_i = b_i - a_i^{\mathsf T} x$, @prop:ipm-barrier-convex cho
$$ (y - x)^{\mathsf T} \nabla^2 \varphi(x) (y - x) = \sum_i \Big( \frac{a_i^{\mathsf T} (y - x)}{s_i} \Big)^2 . $$
Nếu tổng này nhỏ hơn $1$ thì mỗi số hạng nhỏ hơn $1$, và $b_i - a_i^{\mathsf T} y = s_i - a_i^{\mathsf T}(y - x) > 0$. Vậy $y$ chấp nhận được ngặt. @fig:ipm-self-concordance cho thấy các ellipsoid như vậy.

::: figure fig:ipm-self-concordance {fig=c4-ipm-self-concordance width=0.75}
Các elip $(y - x)^{\mathsf T} \nabla^2 \varphi(x) (y - x) < 1$ của hàm chắn của tứ giác trong @fig:ipm-central-path, tại tâm giải tích, tại điểm $(1.5, 0.9)$ gần cạnh $3x + y = 6$, và tại $(0.25, 1.75)$ gần góc $(0, 2)$. Mỗi elip nằm trong tứ giác và mỏng theo các hướng của các cạnh ở gần.
:::

Bước Newton có độ dài $\lambda(x)$ trong chuẩn của ma trận Hesse. Vậy với $\lambda(x) < 1$, bước Newton trọn vẫn ở trong miền xác định, và đây là một lý do khiến pha thuần của định lý hoạt động.

::: check chk:ipm-self-concordance
Cho $f(x) = -\log x - \log(1 - x)$ trên $(0, 1)$. Tính $f''$ và $f'''$, và kiểm tra trực tiếp @eq:ipm-self-concordant tại $x = \frac14$. Tại $x = \frac14$, tìm khoảng $\{ y : f''(x) (y - x)^2 < 1 \}$, và kiểm tra rằng nó nằm trong $(0, 1)$.
:::
