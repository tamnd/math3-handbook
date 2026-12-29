---
title: "Điểm co giãn"
source: content/C17-convex-analysis/12-path-following/06-pfol-scaling.md
source_hash: "9498a27f"
translator: agent
reviewed_by: ""
---

Một [[primal-dual-interior-point-method|phương pháp gốc-đối ngẫu]] di chuyển $x$ và $s$ cùng một lúc. Nó cần một metric đối xử với chúng như nhau. Trên đường trung tâm, $s = - \varphi'(x)/t$, và $-\varphi'$ là gradient của một hàm chắn, không phải một ánh xạ tuyến tính. Một metric tốt là một ánh xạ xác định dương đưa $x$ thành $s$. Với ba nón chính, một ánh xạ như vậy tồn tại, và nó là ma trận Hesse của hàm chắn tại một điểm.

Hàm chắn liên hợp là $\varphi_*(s) = \sup \{ - \langle s, x \rangle - \varphi(x) : x \in \operatorname{int} K \}$ trên $\operatorname{int} K^*$ (@thm:scbr-conjugate). Với $\varphi(X) = - \log \det X$ trên $\mathbb{S}^n_+$, cận trên đúng đạt tại $X = S^{-1}$, nên $\varphi_*(S) = - \log \det S - n$.

::: definition def:pfol-self-scaled (Hàm chắn tự co giãn) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $\varphi$ là một hàm chắn tự tương hợp thuần nhất lôgarit với tham số $\nu$ cho một nón chính thường $K$. Ta nói $\varphi$ là một **hàm chắn tự co giãn** nếu với mọi $w \in \operatorname{int} K$, ánh xạ $\varphi''(w)$ đưa $\operatorname{int} K$ vào $\operatorname{int} K^*$, và
$$ \varphi_*(\varphi''(w) x) = \varphi(x) - 2 \varphi(w) - \nu \qquad \text{với mọi } x \in \operatorname{int} K . $$
:::

Đây là dạng trong bài tổng quan của Nemirovski và Todd [@nemirovskitodd2008]. Hai ông quy khái niệm này cho Nesterov và dẫn chiếu các bài báo của Nesterov và Todd để biết chi tiết [@nesterovtodd1997; @nesterovtodd1998]. Với $\varphi(X) = - \log \det X$, ma trận Hesse là $\varphi''(W)[X] = W^{-1} X W^{-1}$, ánh xạ này đưa các ma trận xác định dương thành các ma trận xác định dương, và
$$ \varphi_*(W^{-1} X W^{-1}) = - \log \det X + 2 \log \det W - n = \varphi(X) - 2 \varphi(W) - n . $$
Vậy $- \log \det$ tự co giãn với $\nu = n$, và $- \sum_i \log x_i$ trên $\mathbb{R}^n_+$, hạn chế của nó lên các ma trận đường chéo, cũng vậy. Hàm chắn $- \log(x_0^2 - \lvert \bar x \rvert^2)$ của nón Lorentz cũng tự co giãn [@nemirovskitodd2008]. Ba nón này là các [[symmetric-cone|nón đối xứng]] (@def:cprg-symmetric-cone), và @thm:cprg-classification liệt kê tất cả các nón đối xứng.

::: theorem thm:pfol-scaling-point (Điểm co giãn) {lean="none: Mathlib không có điểm co giãn của hai ma trận"}
Với các ma trận xác định dương $X$ và $S$ trong $\mathbb{S}^n$, có một ma trận xác định dương duy nhất $W$ với $W S W = X$, tức là $\varphi''(W)[X] = S$ với $\varphi = - \log \det$. Nó là
$$ W = S^{-1/2} \big( S^{1/2} X S^{1/2} \big)^{1/2} S^{-1/2} = X^{1/2} \big( X^{1/2} S X^{1/2} \big)^{-1/2} X^{1/2} . $$ {#eq:pfol-scaling-point}
Với $X$ và $S$ đường chéo, công thức này là $w_i = \sqrt{x_i / s_i}$.
:::

::: proof
Với $W$ xác định dương, đặt $P = S^{1/2} W S^{1/2}$, một ma trận xác định dương. Khi đó $W S W = X$ khi và chỉ khi $P^2 = S^{1/2} X S^{1/2}$. Một ma trận xác định dương có một căn bậc hai xác định dương duy nhất (@thm:spec-square-root). Vậy $P = (S^{1/2} X S^{1/2})^{1/2}$, và $W = S^{-1/2} P S^{-1/2}$ là nghiệm duy nhất. Công thức thứ hai cũng xác định dương, và với $R = X^{1/2} S X^{1/2}$ nó cho $W S W = X^{1/2} R^{-1/2} R R^{-1/2} X^{1/2} = X$. Do tính duy nhất, hai công thức bằng nhau.
:::

Với mọi hàm chắn tự co giãn, với mọi $x \in \operatorname{int} K$ và $s \in \operatorname{int} K^*$ tồn tại một $w \in \operatorname{int} K$ duy nhất với $\varphi''(w) x = s$ [@nemirovskitodd2008, Theorem 3.2]. Ta gọi $w$ là điểm co giãn của $x$ và $s$.

::: example ex:pfol-scaling (Một điểm co giãn)
Lấy $X = \left( \begin{smallmatrix} 6 & 4 \\ 4 & 3 \end{smallmatrix} \right)$ và $S = \operatorname{Diag}(1, 2)$. Khi đó $W = \left( \begin{smallmatrix} 2 & 1 \\ 1 & 1 \end{smallmatrix} \right)$, vì $W S = \left( \begin{smallmatrix} 2 & 2 \\ 1 & 2 \end{smallmatrix} \right)$ và $W S W = X$. Ma trận $X S$ có vết $12$ và định thức $4$, nên các giá trị riêng của nó là $6 \pm 4 \sqrt2$. Ma trận đã co giãn $V = W^{-1/2} X W^{-1/2} = W^{1/2} S W^{1/2}$ có $V^2$ đồng dạng với $X S$, nên các giá trị riêng của nó là $2 \pm \sqrt2$, và $\mu = \operatorname{tr}(X S)/2 = 6$.
:::

## Hướng Nesterov-Todd

Lấy một quy hoạch nửa xác định ở dạng (P) của @sec:pfol-primal-dual: cực tiểu hóa $\langle C, X \rangle$ với ràng buộc $\langle A_i, X \rangle = b_i$ và $X \succeq 0$, với biến bù đối ngẫu $S = C - \sum_i y_i A_i$. Cho $X$ và $S$ chấp nhận được ngặt, với $\mu = \langle X, S \rangle / n$, và cho $W$ là điểm co giãn của chúng. Với $0 < \sigma < 1$, **hướng Nesterov-Todd** $(\Delta X, \Delta y, \Delta S)$ là nghiệm của
$$ \langle A_i, \Delta X \rangle = 0 , \qquad \Delta S = - \sum_i \Delta y_i A_i , \qquad \Delta X + W \Delta S W = \sigma \mu S^{-1} - X . $$ {#eq:pfol-nt}
Trên đường, $X = S^{-1}/t$ và $W = X^{1/2} S^{-1/2}$, và phương trình cuối là một phép tuyến tính hóa của $X S = \sigma \mu I$ trong đó $W$ thay cho cả $X$ lẫn $S^{-1}$. Thế $\Delta S$ vào phương trình cuối và áp dụng từng $A_i$: ma trận $(\langle A_i, W A_j W \rangle)_{i, j}$ cho $\Delta y$. Nó xác định dương khi các $A_i$ độc lập tuyến tính. Ta đo khoảng cách đến đường bằng độ gần $\lVert X^{1/2} S X^{1/2} - \mu I \rVert_F / \mu$, số này bằng $0$ khi và chỉ khi điểm nằm trên đường.

::: lemma lem:pfol-real-eigenvalues (Ma trận có các giá trị riêng thực) {lean="none: cận này cho các giá trị riêng thực chưa được hình thức hóa"}
Cho $M$ là một ma trận thực cỡ $n \times n$ có các giá trị riêng thực $\lambda_1, \dots, \lambda_n$, cho $H(M) = (M + M^{\mathsf{T}})/2$, và cho $\mu \in \mathbb{R}$. Khi đó $\sum_i (\lambda_i - \mu)^2 \le \lVert H(M) - \mu I \rVert_F^2$, và $\lambda_i \ge \lambda_{\min}(H(M))$ với mỗi $i$.
:::

::: proof
Một giá trị riêng thực có một vectơ riêng đơn vị thực $q_1$. Trong một cơ sở trực chuẩn bắt đầu bằng $q_1$, ma trận $M$ có cột đầu tiên là $\lambda_1 e_1$, và khối dưới bên phải có các giá trị riêng còn lại. Phép quy nạp cho một ma trận trực giao $Q$ với $M = Q T Q^{\mathsf{T}}$, trong đó $T$ là ma trận tam giác trên có đường chéo $\lambda_1, \dots, \lambda_n$. Khi đó $H(M) - \mu I = Q (H(T) - \mu I) Q^{\mathsf{T}}$, và bình phương chuẩn Frobenius của nó không nhỏ hơn tổng bình phương các phần tử đường chéo $(\lambda_i - \mu)^2$. Ngoài ra $\lambda_i = e_i^{\mathsf{T}} H(T) e_i \ge \lambda_{\min}(H(T)) = \lambda_{\min}(H(M))$.
:::

::: theorem thm:pfol-nesterov-todd (Bước ngắn theo hướng Nesterov-Todd) {lean="none: Mathlib không có hướng Nesterov-Todd"}
Cho $X$ và $S$ chấp nhận được ngặt với độ gần không lớn hơn $\beta = 1/4$, và cho $\sigma = 1 - 1/(4 \sqrt{n})$. Khi đó $X^+ = X + \Delta X$ và $S^+ = S + \Delta S$ xác định dương, $\mu^+ = \sigma \mu$, và độ gần của $(X^+, S^+)$ không lớn hơn $1/4$. Vậy $k \ge 4 \sqrt{n} \log(n \mu_0 / \varepsilon)$ bước cho một khe đối ngẫu $n \mu_k \le \varepsilon$.
:::

::: proof
Co giãn bằng $W$. Đặt $V = W^{-1/2} X W^{-1/2} = W^{1/2} S W^{1/2}$, $\Delta \tilde X = W^{-1/2} \Delta X W^{-1/2}$ và $\Delta \tilde S = W^{1/2} \Delta S W^{1/2}$. Nhân phương trình cuối của @eq:pfol-nt với $W^{-1/2}$ ở bên trái và ở bên phải. Vì $W^{-1/2} S^{-1} W^{-1/2} = V^{-1}$, nó trở thành
$$ \Delta \tilde X + \Delta \tilde S = D , \qquad D = \sigma \mu V^{-1} - V . $$
Ngoài ra $\langle \Delta \tilde X, \Delta \tilde S \rangle = \langle \Delta X, \Delta S \rangle = 0$, vì $\Delta X$ nằm trong hạt nhân của $A$ và $\Delta S$ nằm trong ảnh của $A^*$.

Các ma trận $X^{1/2} S X^{1/2}$, $X S$ và $V^2$ đồng dạng. Vậy các giá trị riêng $\lambda_i$ của $V^2$ thỏa mãn $\sum_i \lambda_i = n \mu$ và $\sum_i (\lambda_i - \mu)^2 \le \beta^2 \mu^2$, do đó $\lambda_i \ge (1 - \beta) \mu$. Với $1 - \sigma = \delta/\sqrt{n}$ và $\delta = 1/4$,
$$ \lVert D \rVert_F^2 = \sum_i \frac{(\sigma \mu - \lambda_i)^2}{\lambda_i} \le \frac{\sum_i (\lambda_i - \mu)^2 + n (1 - \sigma)^2 \mu^2}{(1 - \beta) \mu} \le \frac{(\beta^2 + \delta^2) \mu}{1 - \beta} = \frac{\mu}{6} , $$
trong đó số hạng chéo triệt tiêu vì $\sum_i (\lambda_i - \mu) = 0$. Do tính trực giao, $\lVert \Delta \tilde X \rVert_F^2 + \lVert \Delta \tilde S \rVert_F^2 = \lVert D \rVert_F^2$, nên $\lVert \Delta \tilde X \Delta \tilde S \rVert_F \le \lVert \Delta \tilde X \rVert_F \lVert \Delta \tilde S \rVert_F \le \mu/12$.

Với $0 \le \alpha \le 1$, đặt $M(\alpha) = (V + \alpha \Delta \tilde X)(V + \alpha \Delta \tilde S)$. Vì $H(\Delta \tilde X V) = H(V \Delta \tilde X)$ và $H(V D) = \sigma \mu I - V^2$,
$$ H(M(\alpha)) = (1 - \alpha) V^2 + \alpha \sigma \mu I + \alpha^2 H(\Delta \tilde X \Delta \tilde S) , $$
nên $\lambda_{\min}(H(M(\alpha))) \ge \min(1 - \beta, \sigma) \mu - \mu/12 \ge 3\mu/4 - \mu/12 > 0$. Khi cả hai thừa số của $M(\alpha)$ còn xác định dương, $M(\alpha)$ đồng dạng với một ma trận đối xứng, nên các giá trị riêng của nó là thực và, theo @lem:pfol-real-eigenvalues, không nhỏ hơn $2\mu/3$. Nếu một thừa số trở thành suy biến tại một $\alpha^*$ đầu tiên thì $\det M(\alpha^*) = 0$, nhưng các giá trị riêng của $M(\alpha^*)$ là giới hạn của các giá trị riêng không nhỏ hơn $2\mu/3$. Vậy cả hai thừa số vẫn xác định dương cho đến $\alpha = 1$, và $X^+ = W^{1/2} (V + \Delta \tilde X) W^{1/2}$ và $S^+ = W^{-1/2} (V + \Delta \tilde S) W^{-1/2}$ cũng vậy.

Ma trận $X^+ S^+$ đồng dạng với $M = M(1)$. Vì $\operatorname{tr}(\Delta \tilde X \Delta \tilde S) = 0$, ta được $n \mu^+ = \operatorname{tr} M = \operatorname{tr} H(M) = n \sigma \mu$. Theo @lem:pfol-real-eigenvalues, độ gần của $(X^+, S^+)$ nhân với $\mu^+$ không lớn hơn $\lVert H(M) - \sigma \mu I \rVert_F \le \lVert \Delta \tilde X \Delta \tilde S \rVert_F \le \mu/12$. Vì $\sigma \ge 3/4$, số này nhỏ hơn $\sigma \mu / 4$. Để đếm số bước, $\log(1/\sigma) \ge 1 - \sigma = 1/(4 \sqrt{n})$, nên $\sigma^k n \mu_0 \le \varepsilon$ khi $k \ge 4 \sqrt{n} \log(n \mu_0 / \varepsilon)$.
:::

Với các ma trận tương quan, các ràng buộc là $x_{ii} = 1$, nên $A_i = e_i e_i^{\mathsf{T}}$ và $\Delta S = - \operatorname{Diag}(\Delta y)$. Đường chéo của $\Delta X = R + W \operatorname{Diag}(\Delta y) W$ phải triệt tiêu, trong đó $R = \sigma \mu S^{-1} - X$. Vậy $\Delta y$ là nghiệm của một hệ với ma trận có các phần tử $w_{ij}^2$.

```go file=examples/C17/pathfollowing/primaldual.go region=nt-step
w := ScalingPoint(p.X, p.S)
sinv := Apply(p.S, func(v float64) float64 { return 1 / v })
mu := p.Mu()
r := Zeros(n) // R = sigma mu S^{-1} - X
for i := range r {
    for j := range r {
        r[i][j] = sigma*mu*sinv[i][j] - p.X[i][j]
    }
}
h, rhs := Zeros(n), make(Vec, n) // (W o W) dy = -diag R
for i := range h {
    rhs[i] = -r[i][i]
    for j := range h {
        h[i][j] = w[i][j] * w[i][j]
    }
}
dy, err := Solve(h, rhs)
if err != nil {
    return PD{}, err
}
```

Trên bài toán của @ex:pfol-sdp-path, phương pháp bắt đầu với độ gần đúng bằng $1/4$ và $\mu = 5.65685$. Sau $40$ bước, $\mu = 0.00236$, tức là $\sigma^{40} \mu_0$ với $\sigma = 1 - 1/(4\sqrt2)$, và $x_{12} = 0.99882$. Trên bài toán của @fig:pfol-elliptope, $120$ bước cho $\mu = 1.04 \cdot 10^{-7}$ và các phần tử $(-0.25, -0.25, -0.875)$ đúng đến các chữ số được ghi.

::: check chk:pfol-scaling
(a) Hãy tìm điểm co giãn của $x = (1, 4)$ và $s = (4, 1)$ trong $\mathbb{R}^2_+$. (b) Kiểm tra rằng $W$ của @ex:pfol-scaling xác định dương. (c) Trong chứng minh của @thm:pfol-nesterov-todd, bước nào dùng $\langle \Delta X, \Delta S \rangle = 0$ hai lần?
:::
