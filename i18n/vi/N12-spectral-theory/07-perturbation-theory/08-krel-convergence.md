---
title: "Hội tụ theo nghĩa giải thức"
source: content/N12-spectral-theory/07-perturbation-theory/08-krel-convergence.md
source_hash: "24e002c3"
translator: agent
reviewed_by: ""
---

Các toán tử không bị chặn không hội tụ theo chuẩn, nhưng giải thức của chúng thì có thể. Ở đây $A_n$ và $A$ tự liên hợp, với các giải thức $R_n(z)$ và $R(z)$.

::: definition def:krel-norm-resolvent (Hội tụ theo chuẩn của giải thức)
$A_n \to A$ theo nghĩa chuẩn của giải thức nếu $\lVert R_n(z) - R(z) \rVert \to 0$ với mọi $z \in \mathbb{C} \setminus \mathbb{R}$. Đây là **hội tụ theo chuẩn của giải thức**.
:::

::: definition def:krel-strong-resolvent (Hội tụ mạnh của giải thức)
$A_n \to A$ theo nghĩa mạnh của giải thức nếu $R_n(z) x \to R(z) x$ với mọi $x \in \mathcal{H}$ và mọi $z \in \mathbb{C} \setminus \mathbb{R}$. Đây là **hội tụ mạnh của giải thức**.
:::

Hội tụ theo chuẩn của giải thức kéo theo hội tụ mạnh của giải thức. Với nghĩa chuẩn, chỉ cần $z = i$: nếu $\lVert R_n(i) - R(i) \rVert \to 0$ thì $W_n(z) \to W(z)$ theo chuẩn trong @eq:krel-resolvent-at-i, nên $W_n(z)^{-1} \to W(z)^{-1}$ và $R_n(z) \to R(z)$. Vậy @thm:krel-stability là một định lý về hội tụ theo chuẩn của giải thức.

Với $A$ tự liên hợp, $\lVert R(z) x \rVert^2 = \int |z - t|^{-2} \, d\mu_x(t)$ (@prop:spub-integral) cho $\lVert R(z) \rVert \le 1 / \operatorname{dist}(z, \sigma(A))$.

::: theorem thm:krel-spectral-continuity (Phổ khi qua giới hạn)
1. Nếu $A_n \to A$ theo nghĩa mạnh của giải thức và $\lambda \in \sigma(A)$ thì có các $\lambda_n \in \sigma(A_n)$ với $\lambda_n \to \lambda$.
2. Nếu $A_n \to A$ theo nghĩa chuẩn của giải thức và $\lambda \in \mathbb{R} \setminus \sigma(A)$ thì có một $\delta > 0$ sao cho $(\lambda - \delta, \lambda + \delta) \cap \sigma(A_n) = \emptyset$ với mọi $n$ đủ lớn. Vậy mọi giới hạn của một dãy $\lambda_{n_k} \in \sigma(A_{n_k})$ nằm trong $\sigma(A)$.
:::

::: proof
*Phần 1.* Nếu không thì có một $\delta > 0$ và một dãy con, vẫn viết là $A_n$, với $\operatorname{dist}(\lambda, \sigma(A_n)) \ge \delta$. Cho $0 < \eta < \delta / \sqrt2$ và $z = \lambda + i\eta$. Khi đó $\lVert R_n(z) \rVert \le (\delta^2 + \eta^2)^{-1/2} < \delta^{-1}$. Vì $\lambda$ thuộc giá của độ đo giá trị phép chiếu $E$ của $A$ (@prop:spub-spectrum-support), có một vectơ đơn vị $x$ với $E((\lambda - \eta, \lambda + \eta)) x = x$. Độ đo $\mu_x$ của nó tập trung trên $(\lambda - \eta, \lambda + \eta)$, nơi $|z - t|^2 \le 2\eta^2$, nên
$$ \lVert R(z) x \rVert^2 = \int |z - t|^{-2} \, d\mu_x(t) \ge \frac{1}{2\eta^2} > \frac{1}{\delta^2} . $$
Nhưng $\lVert R(z) x \rVert = \lim_n \lVert R_n(z) x \rVert \le \delta^{-1}$, mâu thuẫn.

*Phần 2.* Cho $2\delta = \operatorname{dist}(\lambda, \sigma(A))$ và $I = [\lambda - \delta, \lambda + \delta]$. Với $t \in I$, $W(t)$ của @eq:krel-resolvent-at-i khả nghịch và liên tục theo $t$, nên $\lVert W(t)^{-1} \rVert \le M$ trên $I$. Vì $\lVert W_n(t) - W(t) \rVert \le |t - i| \, \lVert R_n(i) - R(i) \rVert \to 0$ đều trên $I$, $W_n(t)$ khả nghịch với mọi $t \in I$ khi $n$ đủ lớn, và $I \subset \rho(A_n)$ theo @eq:krel-resolvent-at-i. Nếu $\lambda_{n_k} \to \lambda \notin \sigma(A)$ thì điều này sai với $k$ lớn.
:::

Vậy khi qua giới hạn, phổ không thể đột ngột lớn thêm, và theo nghĩa chuẩn nó cũng không thể đột ngột nhỏ đi. Theo nghĩa mạnh thì có thể, như ví dụ dưới đây cho thấy.

Hội tụ mạnh dễ kiểm tra. Cho $D$ là một lõi của $A$ sao cho mỗi $\varphi \in D$ thuộc $D(A_n)$ với mọi $n$ đủ lớn, và $A_n \varphi \to A \varphi$. Với $z \notin \mathbb{R}$ và $y = (A - z) \varphi$,
$$ R_n(z) y - R(z) y = R_n(z) \big( (A - z) \varphi - (A_n - z) \varphi \big) = R_n(z) (A - A_n) \varphi \to 0 , $$ {#eq:krel-core-test}
vì $\lVert R_n(z) \rVert \le 1 / |\operatorname{Im} z|$ (@prop:sadj-resolvent-bound). Vì $D$ là một lõi và $\operatorname{ran}(A - z) = \mathcal{H}$, các $y$ này trù mật, và cũng cận ấy cho $R_n(z) x \to R(z) x$ với mọi $x$.

::: example ex:krel-boxes (Các hộp lớn dần)
Cho $A = -\frac{d^2}{dx^2}$ trên $H^2(\mathbb{R})$, với $\sigma(A) = [0, \infty)$. Với $L > 0$, cho $H_L$ là toán tử Laplace Dirichlet của $(-L, L)$ (@def:qfrm-dirichlet-laplacian) trên $L^2(-L, L)$, và là $-1$ nhân với toán tử đồng nhất trên $L^2(\mathbb{R} \setminus (-L, L))$. Theo @ex:qfrm-box với $a = 2L$, tịnh tiến đi $L$,
$$ \sigma(H_L) = \{ -1 \} \cup \Big\{ \Big( \frac{k \pi}{2L} \Big)^2 : k \ge 1 \Big\} . $$
Với $\varphi \in C_c^\infty(\mathbb{R})$ có giá trong $(-L, L)$, $H_L \varphi = -\varphi'' = A \varphi$. $C_c^\infty(\mathbb{R})$ là một lõi của $A$ (@prop:ubd-laplacian-core), nên @eq:krel-core-test cho $H_L \to A$ theo nghĩa mạnh của giải thức khi $L \to \infty$. Đúng như phần 1 của @thm:krel-spectral-continuity đòi hỏi, các trị riêng lấp đầy $[0, \infty)$ (@fig:krel-convergence): khoảng cách giữa chúng ở gần $\lambda$ vào khoảng $\pi \sqrt\lambda / L$. Nhưng $-1 \in \sigma(H_L)$ với mọi $L$ và $-1 \notin \sigma(A)$, nên theo phần 2, sự hội tụ này không phải theo chuẩn.
:::

::: figure fig:krel-convergence {fig=n12-krel-convergence width=0.95}
(a) Phổ của $H_L$ trong @ex:krel-boxes trên đoạn $[-1.5, 10]$ với $L = 1, 2, 4, 8$. Các trị riêng lấp đầy $[0, \infty)$, và điểm $-1$ vẫn ở lại. (b) Sai số $\lVert R_L(i) \varphi - R(i) \varphi \rVert$ với $\varphi = e^{-x^2}$ theo $L$, trên thang lôgarit, được tính bằng sai phân hữu hạn với bước $0.01$. Nó giảm như $e^{-cL}$, vì $R(i)\varphi$ giảm theo hàm mũ.
:::

::: proposition prop:krel-strong-functions (Các hàm khi có hội tụ mạnh)
Nếu $A_n \to A$ theo nghĩa mạnh của giải thức thì $f(A_n) x \to f(A) x$ với mọi hàm liên tục bị chặn $f \colon \mathbb{R} \to \mathbb{C}$ và mọi $x \in \mathcal{H}$.
:::

@exr:krel-strong-functions chứng minh mệnh đề này. Với $f(t) = e^{-ist}$, nó cho $e^{-isA_n} x \to e^{-isA} x$: các nhóm unita của @thm:ston-stone cũng hội tụ mạnh.

::: check chk:krel-convergence
1. Cho $A_n = n I$. Chứng minh rằng $R_n(i) \to 0$ theo chuẩn, và $0$ không phải là giải thức của một toán tử tự liên hợp nào.
2. Trong @ex:krel-boxes, lấy $\varphi \in C_c^\infty(\mathbb{R})$ có giá trong $(-1, 1)$. Với những $L$ nào thì $(H_L - A) \varphi = 0$?
:::
