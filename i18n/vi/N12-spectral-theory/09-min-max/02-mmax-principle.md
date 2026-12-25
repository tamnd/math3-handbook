---
title: "Nguyên lý min-max"
source: content/N12-spectral-theory/09-min-max/02-mmax-principle.md
source_hash: "4194c7df"
translator: agent
reviewed_by: ""
---

Trong mục này, $A$ là một toán tử tự liên hợp trong $\mathcal{H}$, bị chặn dưới bởi $m$, với dạng đóng $q$ trên $Q(A)$. Với $k \ge 1$, đặt
$$ \mu_k(A) = \inf_{L} \, \sup \Big\{ \frac{q(u)}{\lVert u \rVert^2} : u \in L , \ u \ne 0 \Big\} , $$ {#eq:mmax-mu}
trong đó $L$ chạy qua các không gian con có số chiều $k$ của $Q(A)$, và $\mu_k(A) = \infty$ nếu không có không gian con nào như thế. Đặt $\Sigma = \inf \sigma_{ess}(A)$, với $\Sigma = \infty$ nếu $\sigma_{ess}(A) = \emptyset$.

Theo phần 3 của @thm:qfrm-representation và @prop:spub-integral, $q(u) = \int (t - m) \, d\mu_u(t) + m \lVert u \rVert^2$, tức là
$$ q(u) = \int t \, d\mu_u(t) \qquad (u \in Q(A)) . $$ {#eq:mmax-form-measure}
Vì $\mu_u(\Omega) = \lVert E(\Omega) u \rVert^2$ nên đẳng thức này cho hai bất đẳng thức với mỗi $t \in \mathbb{R}$. Nếu $u \in \operatorname{ran} E((-\infty, t])$ thì $\mu_u$ tập trung trên $[m, t]$, nên $\int s^2 \, d\mu_u(s) < \infty$, $u \in D(A)$ và $q(u) \le t \lVert u \rVert^2$. Nếu $u \in Q(A)$ và $E((-\infty, t)) u = 0$ thì $\mu_u$ tập trung trên $[t, \infty)$ và $q(u) \ge t \lVert u \rVert^2$.

Theo @def:essp-essential, ở dưới $\Sigma$ chỉ có các trị riêng cô lập có bội hữu hạn. Chỉ có hữu hạn trị riêng nằm dưới mỗi $t < \Sigma$, vì một điểm giới hạn trong $[m, t]$ sẽ thuộc $\sigma_{ess}(A)$ theo phần 3 của @prop:essp-characterization. Vậy ta liệt kê chúng theo thứ tự tăng, kể cả bội,
$$ \lambda_1 \le \lambda_2 \le \cdots < \Sigma , $$ {#eq:mmax-list}
thành một danh sách hữu hạn hoặc vô hạn. Với $t < \Sigma$, $E((-\infty, t])$ là tổng các phép chiếu riêng ứng với các trị riêng $\le t$ (phần 2 của @prop:spub-spectrum-support). Vì vậy hạng của nó là số các chỉ số $j$ với $\lambda_j \le t$, và hạng của $E((-\infty, t))$ là số các chỉ số $j$ với $\lambda_j < t$.

::: theorem thm:mmax-min-max (Nguyên lý min-max)
Cho $A$ là một toán tử tự liên hợp bị chặn dưới, với danh sách @eq:mmax-list. Với mọi $k \ge 1$:

1. nếu danh sách có ít nhất $k$ phần tử thì $\mu_k(A) = \lambda_k$, và cận dưới đúng trong @eq:mmax-mu đạt được tại không gian sinh bởi $k$ vectơ riêng trực chuẩn ứng với $\lambda_1, \ldots, \lambda_k$;
2. nếu danh sách có ít hơn $k$ phần tử thì $\mu_k(A) = \Sigma$.

Vì vậy $\mu_1(A) \le \mu_2(A) \le \cdots$, $\mu_1(A) = \inf \sigma(A)$, và $\mu_k(A) \to \Sigma$ khi $k \to \infty$.
:::

::: proof
*Hai cận.* Cho $t \in \mathbb{R}$. Nếu $\operatorname{ran} E((-\infty, t])$ có số chiều ít nhất là $k$, lấy một không gian con $L$ của nó có số chiều $k$. Khi đó $L \subset D(A) \subset Q(A)$ và $q(u) \le t \lVert u \rVert^2$ trên $L$, nên $\mu_k(A) \le t$. Nếu $\operatorname{ran} E((-\infty, t))$ có số chiều nhỏ hơn $k$, cho $L \subset Q(A)$ có số chiều $k$. Ánh xạ tuyến tính $u \mapsto E((-\infty, t)) u$ từ $L$ vào ảnh này có hạt nhân khác không, nên có $u \in L$, $u \ne 0$, với $E((-\infty, t)) u = 0$ và $q(u) \ge t \lVert u \rVert^2$. Vậy cận trên đúng trên mỗi $L$ như thế ít nhất là $t$, và $\mu_k(A) \ge t$.

*Phần 1.* Cho $t = \lambda_k$. Hạng của $E((-\infty, \lambda_k])$ ít nhất là $k$, và hạng của $E((-\infty, \lambda_k))$ không quá $k - 1$, vì chỉ $\lambda_1, \ldots, \lambda_{k-1}$ có thể nằm dưới $\lambda_k$. Hai cận vừa chứng minh cho $\mu_k(A) = \lambda_k$. Trên không gian $L$ sinh bởi các vectơ riêng, $q(u) = \sum_j \lambda_j |c_j|^2 \le \lambda_k \lVert u \rVert^2$ với $u = \sum_j c_j e_j$, nên cận trên đúng trên $L$ là $\lambda_k$.

*Phần 2.* Giả sử danh sách có $K < k$ phần tử. Với $t < \Sigma$, hạng của $E((-\infty, t))$ không quá $K$, nên $\mu_k(A) \ge t$, và $\mu_k(A) \ge \Sigma$. Nếu $\Sigma < \infty$ thì $\Sigma \in \sigma_{ess}(A)$, vì tập này đóng. Với $t > \Sigma$ và $\varepsilon = t - \Sigma$, khoảng $(\Sigma - \varepsilon, \Sigma + \varepsilon)$ nằm trong $(-\infty, t]$, và $E((\Sigma - \varepsilon, \Sigma + \varepsilon))$ có hạng vô hạn theo phần 2 của @prop:essp-characterization. Vậy $\mu_k(A) \le t$, và $\mu_k(A) \le \Sigma$.

*Các khẳng định còn lại.* Các $\lambda_k$ tăng và luôn ở dưới $\Sigma$, nên các $\mu_k$ tăng. Nếu danh sách rỗng thì $\sigma(A) \subset [\Sigma, \infty)$ và $\mu_1 = \Sigma = \inf \sigma(A)$; nếu không thì $\mu_1 = \lambda_1 = \inf \sigma(A)$. Nếu danh sách hữu hạn thì $\mu_k = \Sigma$ với $k$ lớn. Nếu danh sách vô hạn thì chỉ có hữu hạn $\lambda_j$ nằm dưới mỗi $t < \Sigma$, như đã chứng minh ở trên. Vậy $\lambda_k \ge t$ với $k$ lớn, và $\lambda_k \to \Sigma$, kể cả khi $\Sigma = \infty$.
:::

Đây là **nguyên lý min-max cho toán tử bị chặn một phía**. Trong trường hợp compact, nó là @thm:cst-min-max: với một toán tử tự liên hợp compact $T$, áp dụng nguyên lý cho $-T$, toán tử này có $\sigma_{ess}(-T) \subset \{0\}$, và các $\mu_k(-T)$ là các trị riêng dương của $T$ với dấu đổi ngược, hoặc $0$. Trong trường hợp hữu hạn chiều, nó là @thm:man-courant-fischer. Công thức @eq:mmax-mu không nhắc đến các vectơ riêng: $k$ hàm độc lập tuyến tính bất kỳ trong $Q(A)$ cho một cận trên của $\mu_k(A)$, và $\mu_k(A) < \Sigma$ có nghĩa là $A$ có ít nhất $k$ trị riêng ở dưới $\Sigma$ (@fig:mmax-principle).

::: figure fig:mmax-principle {fig=n12-mmax-principle width=0.95}
Các giá trị min-max của $A = -\frac{d^2}{dx^2} - 6 \operatorname{sech}^2 x$. (a) Phổ: các trị riêng $-4$ và $-1$ và phổ cốt yếu $[0, \infty)$. (b) $\mu_k(A)$ theo $k$: $\mu_1 = -4$ và $\mu_2 = -1$ là các trị riêng, và $\mu_k = \Sigma = 0$ với mọi $k \ge 3$.
:::

Các hàm trơn có giá compact là những hàm thử dễ dùng hơn so với các hàm bất kỳ trong miền xác định của dạng, và lõi nào của dạng cũng dùng được.

::: proposition prop:mmax-core (Min-max trên một lõi của dạng)
Cho $C$ là một lõi của dạng $q$. Khi đó với mọi $k \ge 1$,
$$ \mu_k(A) = \inf_{L \subset C, \ \dim L = k} \, \sup \Big\{ \frac{q(u)}{\lVert u \rVert^2} : u \in L , \ u \ne 0 \Big\} . $$
:::

::: proof
Gọi vế phải là $\mu_k^C$. Vì $C \subset Q(A)$ nên $\mu_k^C \ge \mu_k(A)$. Ngược lại, cho $L \subset Q(A)$ có số chiều $k$, một cơ sở trực chuẩn $u_1, \ldots, u_k$ và cận trên đúng $s$ trong @eq:mmax-mu. Với $\delta > 0$, chọn $v_j \in C$ sao cho $\lVert v_j - u_j \rVert_q < \delta$ theo chuẩn của dạng trong @def:qfrm-closed. Với $c \in \mathbb{C}^k$, $|c| = 1$, đặt $u = \sum_j c_j u_j$ và $v = \sum_j c_j v_j$. Khi đó $\lVert u \rVert = 1$ và, theo bất đẳng thức Cauchy-Schwarz, $\lVert v - u \rVert \le \lVert v - u \rVert_q \le \sqrt{k} \, \delta$. Vậy với $\delta < k^{-1/2}$, $v \ne 0$ và các $v_j$ sinh ra một không gian con $L'$ của $C$ có số chiều $k$. Với $M = \max_j \lVert u_j \rVert_q$, ta có $\lVert u \rVert_q \le \sqrt k M$ và
$$ \big| \lVert v \rVert_q^2 - \lVert u \rVert_q^2 \big| \le \sqrt k \, \delta \big( 2\sqrt k M + \sqrt k \, \delta \big) , \qquad \big| \lVert v \rVert^2 - 1 \big| \le \sqrt k \, \delta \big( 2 + \sqrt k \, \delta \big) . $$
Vì $q(w) = \lVert w \rVert_q^2 - (1 - m) \lVert w \rVert^2$ nên thương $q(v) / \lVert v \rVert^2$ dần tới $q(u) \le s$ khi $\delta \to 0$, đều theo $c$. Cho $\varepsilon > 0$. Cận trên đúng trên $L'$ không quá $s + \varepsilon$ khi $\delta$ nhỏ, và $\mu_k^C \le s + \varepsilon$. Lấy cận dưới đúng theo $L$ rồi cho $\varepsilon \to 0$, ta được $\mu_k^C \le \mu_k(A)$.
:::

Theo phần 2 của @thm:qfrm-representation, $C = D(A)$ là một lõi của dạng, và khi đó $q(u) = \langle u, A u \rangle$. Vậy có thể lấy các hàm thử trong $D(A)$, như với hiđrô trong @ex:mmax-gaussian. Với $-\Delta_U$, tập $C_c^\infty(U)$ là một lõi của dạng theo @def:qfrm-dirichlet-laplacian. Một không gian con trù mật mà không phải là lõi của dạng thì có thể cho những số khác (@exr:mmax-core).

::: check chk:mmax-principle
1. Cho $A$ là phép nhân với $x$ trên $L^2(0, 1)$. Tìm $\Sigma$ và mọi $\mu_k(A)$, và chứng minh rằng cận dưới đúng trong @eq:mmax-mu không bao giờ đạt được.
2. Cho $A$ có giải thức compact. Chứng minh rằng $\mu_k(A) \to \infty$.
:::
