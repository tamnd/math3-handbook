---
title: "Các thuật toán tách"
source: content/C17-convex-analysis/05-monotone-operators/08-mxmn-splitting.md
source_hash: "c6db5df7"
translator: agent
reviewed_by: ""
---

Bạn muốn tìm một không điểm của $A + B$, trong đó bạn tính được $J_{\lambda A}$ và $J_{\lambda B}$ nhưng không tính được $J_{\lambda (A + B)}$. Chẳng hạn, $A = N_D$ với một hình tròn $D$ và $B$ là gradient của một hàm bậc hai. Mục này chứng minh sự hội tụ của ba phương pháp: thuật toán điểm gần kề, phương pháp tiến-lùi và phương pháp Douglas-Rachford. Mỗi chứng minh là một lần áp dụng @lem:mxmn-opial.

## Thuật toán điểm gần kề

::: theorem thm:mxmn-proximal-point (Thuật toán điểm gần kề) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $A$ đơn điệu cực đại với $\operatorname{zer} A \ne \emptyset$, cho $x_0 \in H$, và cho $\lambda_k > 0$. **Thuật toán điểm gần kề** là $x_k = J_{\lambda_k A} x_{k - 1}$ với $k \ge 1$.

1. Nếu $\sum_k \lambda_k^2 = \infty$, thì $(x_k)$ hội tụ yếu tới một điểm của $\operatorname{zer} A$.
2. Cho $A = \partial f$ với $f \in \Gamma_0(H)$, và cho $z$ là một điểm cực tiểu của $f$. Đặt $\sigma_k = \lambda_1 + \dots + \lambda_k$. Khi đó $f(x_k)$ không tăng với $k \ge 1$, và với các $k$ đó
$$ f(x_k) - f(z) \le \frac{\lVert x_0 - z \rVert^2}{2 \sigma_k} . $$ {#eq:mxmn-ppa-rate}
Nếu $\sum_k \lambda_k = \infty$, thì $(x_k)$ hội tụ yếu tới một điểm cực tiểu của $f$.
:::

::: proof
Đặt $u_k = (x_{k - 1} - x_k)/\lambda_k$, sao cho $u_k \in A x_k$. Cho $z \in \operatorname{zer} A$. Khi đó $J_{\lambda_k A} z = z$, và áp dụng @eq:mxmn-firm cho ánh xạ không giãn chặt $J_{\lambda_k A}$, ta được
$$ \lVert x_k - z \rVert^2 + \lambda_k^2 \lVert u_k \rVert^2 \le \lVert x_{k - 1} - z \rVert^2 . $$ {#eq:mxmn-ppa-fejer}
Vậy $(x_k)$ đơn điệu Fejér đối với $\operatorname{zer} A$, và $\sum_k \lambda_k^2 \lVert u_k \rVert^2 \le \lVert x_0 - z \rVert^2$.

(1) Tính đơn điệu trên $(x_k, u_k)$ và $(x_{k + 1}, u_{k + 1})$, với $x_k - x_{k + 1} = \lambda_{k + 1} u_{k + 1}$, cho $\langle u_{k + 1}, u_k - u_{k + 1} \rangle \ge 0$. Vậy $\lVert u_{k + 1} \rVert^2 \le \lVert u_{k + 1} \rVert \lVert u_k \rVert$, và $\lVert u_k \rVert$ không tăng. Do đó $\lVert u_k \rVert^2 \sum_{j \le k} \lambda_j^2 \le \lVert x_0 - z \rVert^2$, và $u_k \to 0$. Cho $x_{k_j} \rightharpoonup x$. Khi đó $(x_{k_j}, u_{k_j}) \in \operatorname{gra} A$ với $u_{k_j} \to 0$ theo chuẩn, và @prop:mxmn-closed-graph cho $0 \in A x$. @lem:mxmn-opial kết thúc chứng minh.

(2) Bất đẳng thức dưới gradient tại $x_k$ cho $f(x_{k - 1}) \ge f(x_k) + \lambda_k \lVert u_k \rVert^2$, nên $f(x_k)$ không tăng với $k \ge 1$. Nó cũng cho $f(z) \ge f(x_k) + \langle u_k, z - x_k \rangle$. Dùng đẳng thức $2 \langle a - b, b - z \rangle = \lVert a - z \rVert^2 - \lVert b - z \rVert^2 - \lVert a - b \rVert^2$ với $a = x_{k - 1}$ và $b = x_k$, ta được
$$ \lambda_k \bigl( f(x_k) - f(z) \bigr) \le \langle x_{k - 1} - x_k, x_k - z \rangle \le \tfrac12 \bigl( \lVert x_{k - 1} - z \rVert^2 - \lVert x_k - z \rVert^2 \bigr) . $$
Cộng theo $1, \dots, k$, và dùng $f(x_j) \ge f(x_k)$ với $j \le k$. Điều này cho @eq:mxmn-ppa-rate. Nếu $\sigma_k \to \infty$, cho $x$ là một điểm tụ yếu. Theo @prop:lcvf-weak-lsc, $f(x) \le \liminf f(x_k) = f(z)$, nên $x$ là một điểm cực tiểu. Dãy đơn điệu Fejér đối với tập các điểm cực tiểu, và ta áp dụng được @lem:mxmn-opial.
:::

```go file=examples/C17/splitting/splitting.go region=proximal-point
x := x0
for _, lam := range lambdas {
    x = j(x, lam) // x_k solves x_{k-1} in x_k + lambda_k A x_k
    xs = append(xs, x)
}
```

Trong (1), điều kiện về các bước là cần thiết. Với phép quay của @sec:mxmn-opening và $\lambda_k = 1/k$, mỗi bước nhân chuẩn với $(1 + 1/k^2)^{-1/2}$. Vậy $\lVert x_k \rVert$ dần tới $(\pi / \sinh \pi)^{1/2} \lVert x_0 \rVert = 0.5216 \lVert x_0 \rVert$, và các điểm cứ tiếp tục quay, vì $\sum_k \arctan(1/k) = \infty$. Ở đây $\sum \lambda_k = \infty$ và $\sum \lambda_k^2 < \infty$. Phép quay không là một dưới vi phân, nên (2) không áp dụng được.

Nói chung, sự hội tụ yếu trong (2) không thể cải thiện thành hội tụ theo chuẩn.

::: theorem thm:mxmn-guler (Ví dụ của Güler, chỉ phát biểu) {lean="none: chỉ phát biểu, không chứng minh"}
Có một không gian Hilbert $H$, một hàm $f \in \Gamma_0(H)$ có điểm cực tiểu, một điểm $x_0$ và các bước $\lambda_k > 0$ với hai tính chất. Tổng $\sum_k \lambda_k$ bằng vô cùng, và dãy điểm gần kề của @thm:mxmn-proximal-point không hội tụ theo chuẩn.

Định lý này được phát biểu theo Bačák [@bacak2013, Section 1.1], và tác giả này ghi công ví dụ đó cho Güler [@guler1991, Corollary 5.1]. Nó không được chứng minh ở đây.
:::

## Phương pháp tiến-lùi

Một ánh xạ $B \colon H \to H$ là *$\beta$-đồng bức*, với $\beta > 0$, khi $\langle B x - B y, x - y \rangle \ge \beta \lVert B x - B y \rVert^2$. Khi đó $\beta B$ không giãn chặt, nên $B$ đơn điệu và $(1/\beta)$-Lipschitz. Nếu $B = \nabla g$ với một hàm lồi $g$ có gradient $L$-Lipschitz, thì $B$ là $(1/L)$-đồng bức theo @thm:lcvf-baillon-haddad.

::: theorem thm:mxmn-forward-backward (Phương pháp tiến-lùi) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $A$ đơn điệu cực đại, cho $B$ là $\beta$-đồng bức, và cho $\operatorname{zer}(A + B) \ne \emptyset$. Cho $0 < \varepsilon \le \beta$ và $\gamma_k \in [\varepsilon, 2 \beta - \varepsilon]$. Khi đó dãy
$$ x_{k + 1} = J_{\gamma_k A} (x_k - \gamma_k B x_k) $$
hội tụ yếu tới một điểm của $\operatorname{zer}(A + B)$.
:::

::: proof
*Các bước là trung bình hóa.* Vì $\beta B$ không giãn chặt, $I - 2 \beta B$ không giãn theo @eq:mxmn-firm. Với $0 < \gamma < 2\beta$, viết $a = \gamma/(2 \beta)$. Khi đó $I - \gamma B = (1 - a) I + a (I - 2 \beta B)$ là $a$-trung bình hóa. Theo @prop:mxmn-composition với $\alpha_1 = \frac12$, ánh xạ $T_\gamma = J_{\gamma A}(I - \gamma B)$ là $\alpha$-trung bình hóa với
$$ \alpha = \frac{1/2}{1 - a/2} = \frac{2 \beta}{4 \beta - \gamma} , \qquad \frac{1 - \alpha}{\alpha} = \frac{2 \beta - \gamma}{2 \beta} \ge \frac{\varepsilon}{2 \beta} . $$

*Các điểm bất động.* $x = T_\gamma x$ có nghĩa là $x - \gamma B x \in x + \gamma A x$, tức là $-B x \in A x$. Vậy $\operatorname{Fix} T_\gamma = \operatorname{zer}(A + B)$ với mọi $\gamma$.

*Tính Fejér.* Cho $z \in \operatorname{zer}(A + B)$. Áp dụng @eq:mxmn-averaged cho $T_{\gamma_k}$, ta được $\lVert x_{k + 1} - z \rVert^2 + \frac{\varepsilon}{2 \beta} \lVert x_k - x_{k + 1} \rVert^2 \le \lVert x_k - z \rVert^2$. Vậy $(x_k)$ đơn điệu Fejér đối với $\operatorname{zer}(A + B)$, và $x_k - x_{k + 1} \to 0$.

*Các điểm tụ.* Đặt $u_{k + 1} = (x_k - x_{k + 1})/\gamma_k - B x_k$. Bước lặp nói rằng $u_{k + 1} \in A x_{k + 1}$. Khi đó $u_{k + 1} + B x_{k + 1} \in (A + B) x_{k + 1}$, và
$$ \lVert u_{k + 1} + B x_{k + 1} \rVert \le \frac{\lVert x_k - x_{k + 1} \rVert}{\gamma_k} + \lVert B x_{k + 1} - B x_k \rVert \le \Bigl( \frac{1}{\varepsilon} + \frac{1}{\beta} \Bigr) \lVert x_k - x_{k + 1} \rVert \to 0 . $$
$A + B$ đơn điệu cực đại theo @lem:mxmn-lipschitz-sum. Cho $x_{k_j + 1} \rightharpoonup x$. @prop:mxmn-closed-graph cho $0 \in (A + B) x$. @lem:mxmn-opial kết thúc chứng minh.
:::

```go file=examples/C17/splitting/splitting.go region=forward-backward
x := x0
for k := 0; k < n; k++ {
    x = j(Axpy(x, -gamma, b(x)), gamma) // a forward step on B, then a backward step on A
    xs = append(xs, x)
}
```

Với $A = \partial f$ và $B = \nabla g$, đây là [[proximal-gradient-method|phương pháp gradient gần kề]] của @def:prox-gradient-method, với các bước nhỏ hơn $2/L$.

::: example ex:mxmn-forward-backward (Năm bước trên một hình tròn)
Cực tiểu hóa $g(x) = \frac12 (x_1 - 2)^2 + 2 (x_2 - 1)^2$ trên hình tròn đơn vị đóng $D$. Ở đây $\nabla g(x) = (x_1 - 2, 4(x_2 - 1))$ là $4$-Lipschitz, nên $\beta = \frac14$. Lấy $A = N_D$, $J_{\gamma A} = P_D$, và $\gamma = 0.25 \in [\varepsilon, 2\beta - \varepsilon]$ với $\varepsilon = 0.25$. Nghiệm nằm trên đường tròn, ở đó $-\nabla g(x) = \mu x$ với $\mu \ge 0$. Điều này cho $x = (2/(1 + \mu), 4/(4 + \mu))$ với $\lVert x \rVert = 1$, nên $\mu = 1.7735$ và $x^\star = (0.7211, 0.6928)$. Từ $x_0 = 0$, bước đầu tiên là $P_D(0.5, 1) = (0.4472, 0.8944)$. Chương trình cho các điểm lặp sau.

| $k$ | $x_k$ | $\lVert x_k - x^\star \rVert$ |
| --- | --- | --- |
| $0$ | $(0, 0)$ | $1.00$ |
| $1$ | $(0.4472, 0.8944)$ | $3.40 \times 10^{-1}$ |
| $2$ | $(0.6411, 0.7674)$ | $1.09 \times 10^{-1}$ |
| $3$ | $(0.7002, 0.7139)$ | $2.97 \times 10^{-2}$ |
| $4$ | $(0.7158, 0.6983)$ | $7.57 \times 10^{-3}$ |
| $5$ | $(0.7198, 0.6942)$ | $1.90 \times 10^{-3}$ |

Trong các bước cuối của lần chạy này, mỗi bước chia sai số cho một số gần $4$.
:::

## Phương pháp Douglas-Rachford

Cho $A$ và $B$ đơn điệu cực đại với $\operatorname{zer}(A + B) \ne \emptyset$. Với một bước $\gamma > 0$, thay $A$ và $B$ bằng $\gamma A$ và $\gamma B$: tổng của chúng có cùng các không điểm. Vậy ta lấy $\gamma = 1$. **Phép tách Douglas-Rachford** bắt đầu tại $z_0 \in H$ và lặp lại
$$ x_k = J_B z_k , \qquad y_{k + 1} = J_A (2 x_k - z_k) , \qquad z_{k + 1} = z_k + y_{k + 1} - x_k . $$ {#eq:mxmn-dr}
Khi đó $z_{k + 1} = T z_k$ với $T = \frac12 (I + R_A R_B)$, vì $R_A R_B z_k = 2 y_{k + 1} - 2 x_k + z_k$.

```go file=examples/C17/splitting/splitting.go region=douglas-rachford
z := z0
for k := 0; k <= n; k++ {
    x := jb(z) // the shadow x_k
    zs, xs = append(zs, z), append(xs, x)
    y := ja(Sub(Axpy(x, 1, x), z)) // y_{k+1} = J_A(2 x_k - z_k)
    z = Axpy(z, 1, Sub(y, x))      // z_{k+1} = z_k + y_{k+1} - x_k
}
```

::: lemma lem:mxmn-weak-pairs (Các giới hạn yếu của hai đồ thị) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $A$ và $B$ đơn điệu cực đại. Cho $(x_n, b_n) \in \operatorname{gra} B$ và $(y_n, a_n) \in \operatorname{gra} A$ với $x_n \rightharpoonup x$, $y_n \rightharpoonup x$, $b_n \rightharpoonup b$ và $a_n \rightharpoonup -b$. Nếu $y_n - x_n \to 0$ và $a_n + b_n \to 0$ theo chuẩn, thì $b \in B x$ và $-b \in A x$.
:::

::: proof
Cho $(c, d) \in \operatorname{gra} B$ và $(e, f) \in \operatorname{gra} A$. Tính đơn điệu cho
$$ \langle x_n - c, b_n - d \rangle + \langle y_n - e, a_n - f \rangle \ge 0 . $$
Các số hạng duy nhất mà cả hai thừa số đều thay đổi theo chỉ số là $\langle x_n, b_n \rangle + \langle y_n, a_n \rangle = \langle x_n, a_n + b_n \rangle + \langle y_n - x_n, a_n \rangle$, và tổng này dần tới $0$ vì các dãy hội tụ yếu thì bị chặn. Các số hạng khác hội tụ. Trong giới hạn,
$$ \varphi_B(c, d) + \varphi_A(e, f) \ge 0 , \qquad \varphi_B(c, d) = \langle x - c, b - d \rangle , \quad \varphi_A(e, f) = \langle x - e, -b - f \rangle , $$
vì $-\langle x, b \rangle + \langle x, b \rangle = 0$. Vậy $\inf_{\operatorname{gra} B} \varphi_B + \inf_{\operatorname{gra} A} \varphi_A \ge 0$. Theo @thm:mxmn-minty, có $(c, d) \in \operatorname{gra} B$ với $c + d = x + b$. Khi đó $\varphi_B(c, d) = -\lVert x - c \rVert^2 \le 0$. Tương tự, $\inf \varphi_A \le 0$. Vậy cả hai infimum bằng $0$, tức là $\varphi_B \ge 0$ trên $\operatorname{gra} B$ và $\varphi_A \ge 0$ trên $\operatorname{gra} A$. Tính cực đại cho $b \in B x$ và $-b \in A x$.
:::

::: theorem thm:mxmn-douglas-rachford (Phương pháp Douglas-Rachford) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $A$ và $B$ đơn điệu cực đại với $\operatorname{zer}(A + B) \ne \emptyset$, và xét phép lặp @eq:mxmn-dr. Khi đó $z_k \rightharpoonup \bar z$ với một $\bar z$ nào đó mà $J_B \bar z \in \operatorname{zer}(A + B)$. Dãy bóng $x_k = J_B z_k$ hội tụ yếu tới $J_B \bar z$.
:::

::: proof
*Ánh xạ.* $R_A$ và $R_B$ không giãn theo @eq:mxmn-firm, nên $T = \frac12 (I + R_A R_B)$ là $\frac12$-trung bình hóa.

*Các điểm bất động.* Cho $z \in H$, $x = J_B z$, $b = z - x \in B x$ và $y = J_A(2x - z)$. Khi đó $T z = z$ có nghĩa là $y = x$, tức là $2 x - z \in x + A x$, tức là $-b \in A x$. Vậy
$$ \operatorname{Fix} T = \{ x + b : b \in B x, \ -b \in A x \} , $$
và $J_B$ biến $\operatorname{Fix} T$ thành toàn bộ $\operatorname{zer}(A + B)$. Nói riêng, $\operatorname{Fix} T \ne \emptyset$.

*Dãy chính.* @thm:mxmn-krasnoselskii-mann cho $z_k \rightharpoonup \bar z \in \operatorname{Fix} T$ và $z_k - z_{k + 1} = x_k - y_{k + 1} \to 0$. Vậy $J_B \bar z \in \operatorname{zer}(A + B)$.

*Bóng.* Dãy $x_k = J_B z_k$ bị chặn, vì $J_B$ không giãn. Đặt $b_k = z_k - x_k \in B x_k$ và $a_{k + 1} = 2 x_k - z_k - y_{k + 1} = x_k - b_k - y_{k + 1} \in A y_{k + 1}$. Khi đó $a_{k + 1} + b_k = x_k - y_{k + 1} \to 0$. Cho $x_{k_j} \rightharpoonup x$. Khi đó $y_{k_j + 1} \rightharpoonup x$, $b_{k_j} \rightharpoonup \bar z - x =: b$ và $a_{k_j + 1} \rightharpoonup -b$. @lem:mxmn-weak-pairs cho $b \in B x$, nên $\bar z = x + b \in x + B x$ và $x = J_B \bar z$. Vậy dãy bị chặn $(x_k)$ có điểm tụ yếu duy nhất $J_B \bar z$. Như ở cuối chứng minh của @lem:mxmn-opial, $x_k \rightharpoonup J_B \bar z$.
:::

Chứng minh không hề dùng tính liên tục yếu của $J_B$. Lions và Mercier [@lionsmercier1979] đã chứng minh sự hội tụ yếu của $(z_k)$, và sự hội tụ yếu của dãy bóng $(x_k)$ được Svaiter chứng minh [@svaiter2011]. Một chứng minh ngắn hơn có trong [@svaiter2018]. Ta lấy từ đó @lem:mxmn-weak-pairs, bổ đề mà Svaiter ghi công cho Bauschke. Ở chỗ Svaiter chứng tỏ một tính chất Fejér của các cặp $(x_k, b_k)$, ta dùng @thm:mxmn-krasnoselskii-mann cho $z_k$.

::: example ex:mxmn-two-lines (Hai đường thẳng)
Trong $\mathbb{R}^2$, cho $L_0$ là trục $x_1$ và $L_\theta$ là đường thẳng qua $0$ với góc $\theta \in (0, \pi/2)$. Lấy $B = N_{L_0}$ và $A = N_{L_\theta}$, sao cho $J_B = P_{L_0}$, $J_A = P_{L_\theta}$ và $\operatorname{zer}(A + B) = L_0 \cap L_\theta = \{ 0 \}$. Các phép phản xạ là $R_B = \operatorname{diag}(1, -1)$ và phép phản xạ $R_A$ qua $L_\theta$. Tích $R_A R_B$ của chúng là phép quay góc $2 \theta$. Do đó $T = \frac12 (I + R_A R_B)$ tác động trên $\mathbb{C} = \mathbb{R}^2$ như phép nhân với $\frac12 (1 + e^{2 i \theta}) = \cos \theta \, e^{i \theta}$. Vậy $T$ bằng $\cos \theta$ nhân với phép quay góc $\theta$, và $\lVert z_k \rVert = \cos^k \theta \, \lVert z_0 \rVert$. Với $\theta = \pi/6$ và $z_0 = (1, 1)$, chương trình cho:

| $k$ | $z_k$ | $\lVert z_k \rVert$ |
| --- | --- | --- |
| $0$ | $(1, 1)$ | $1.4142$ |
| $1$ | $(0.3170, 1.1830)$ | $1.2247$ |
| $2$ | $(-0.2745, 1.0245)$ | $1.0607$ |
| $3$ | $(-0.6495, 0.6495)$ | $0.9186$ |
| $4$ | $(-0.7684, 0.2059)$ | $0.7955$ |

Mỗi chuẩn bằng $\cos(\pi/6) = 0.8660$ nhân với chuẩn trước nó. Các điểm bóng $x_k = P_{L_0} z_k = (z_{k, 1}, 0)$ dần tới $0$ với cùng tốc độ. @fig:mxmn-two-lines cho thấy các điểm $z_k$ và bóng của chúng.
:::

::: figure fig:mxmn-two-lines {fig=c17-mxmn-two-lines width=0.7}
Phương pháp Douglas-Rachford cho hai đường thẳng $L_0$ và $L_{\pi/6}$ từ $z_0 = (1, 1)$. Các điểm $z_k$ quay $30°$ ở mỗi bước và co lại theo hệ số $\cos 30° = 0.866$. Bóng $x_k = P_{L_0} z_k$ của chúng nằm trên $L_0$.
:::

::: check chk:mxmn-splitting
1. Chạy hai bước của thuật toán điểm gần kề cho $A x = \{ x \}$ trên $\mathbb{R}$ với $\lambda_k = 1$ và $x_0 = 4$.
2. Trong @thm:mxmn-forward-backward với $\beta = 1$, những bước không đổi $\gamma$ nào được phép dùng? $\alpha$ bằng bao nhiêu với $\gamma = 1$?
3. Trong @ex:mxmn-two-lines, điều gì xảy ra với $\theta = \pi/2$? Với $\theta$ gần $0$ thì sao?
:::
