---
title: "Bài tập"
source: content/N12-spectral-theory/12-scattering/exercises.md
source_hash: "ec8a7351"
translator: agent
reviewed_by: ""
---

::: exercise exr:scat-free {level=1}
Chứng minh rằng $\Omega_\pm(H_0, H_0) = I$, và rằng $S = I$.
:::

::: exercise exr:scat-delta-unitarity {level=1}
Kiểm tra $|r|^2 + |t|^2 = 1$ cho tương tác điểm trực tiếp từ các công thức của @prop:scat-delta.
:::

::: exercise exr:scat-square-barrier {level=1}
Cho $V = V_0 > 0$ trên $(-a, a)$ và $0$ ở nơi khác, và cho $k^2 > V_0$. Tìm $|t(k)|^2$ từ @ex:scat-square-well, và các năng lượng ở phía trên rào thế mà tại đó rào trong suốt.
:::

::: exercise exr:scat-gaussian {level=1}
Trên $L^2(\mathbb{R})$ cho $\varphi(x) = e^{-x^2/2}$. Chứng minh rằng $u(t, x) = (1 + 2it)^{-1/2} e^{-x^2/(2(1 + 2it))}$ là nghiệm của $iu_t + u_{xx} = 0$ với $u(0) = \varphi$, nên $u(t) = e^{-itH_0} \varphi$. Tìm $|u(t, x)|^2$ và $\lVert u(t) \rVert_\infty$.
:::

::: exercise exr:scat-unitary-change {level=2}
Cho $U$ unita. Chứng minh rằng $\Omega_\pm(U H U^*, U H_0 U^*)$ tồn tại khi và chỉ khi $\Omega_\pm(H, H_0)$ tồn tại, và khi đó chúng bằng $U \Omega_\pm(H, H_0) U^*$.
:::

::: exercise exr:scat-commutes {level=2}
Giả sử $\Omega = \Omega_\pm$ tồn tại. Chứng minh rằng $f(H) \Omega = \Omega f(H_0)$ với mọi hàm Borel bị chặn $f$, trước hết cho $f = \hat g$ với $g \in L^1(\mathbb{R})$ từ phần 2 của @thm:scat-intertwining. Suy ra rằng $S$ giao hoán với mọi phép chiếu phổ của $H_0$ và chuyển $D(H_0)$ vào chính nó.
:::

::: exercise exr:scat-pole-bound {level=2}
Cho $\alpha < 0$. Xét cực điểm $k = i|\alpha|/2$ của $t$ và nghiệm Jost $f_+(x, k)$, được thác triển bằng cùng phép ghép khớp như trong @prop:scat-delta. Chứng minh rằng tại đó nghiệm này là một bội của $e^{-|\alpha| |x|/2}$, một hàm riêng với trị riêng $-\alpha^2/4$. Vì sao cực điểm khi $\alpha > 0$ không cho trị riêng nào?
:::

::: exercise exr:scat-constant {level=2}
Cho $c \ne 0$. Chứng minh rằng với mọi $H_0$ tự liên hợp, $\Omega_\pm(H_0 + c, H_0)$ không tồn tại. Giả thiết nào của @thm:scat-cook không được thỏa mãn?
:::

::: exercise exr:scat-transport {level=2}
Trên $L^2(\mathbb{R})$ cho $H_0 = -i \frac{d}{dx}$ trên $H^1(\mathbb{R})$ và $H = H_0 + V$ với $V$ thực, bị chặn và khả tích. Chứng minh rằng $(e^{-itH} \varphi)(x) = e^{-i \int_{x - t}^x V} \varphi(x - t)$, rằng $\Omega_\pm$ là các phép nhân với $e^{i \int_x^{\pm\infty} V}$, và rằng $S = e^{-i \int_{\mathbb{R}} V} I$.
:::

::: exercise exr:scat-factorization {level=3}
Cho $A = \frac{d}{dx} + \tanh x$ trên $H^1(\mathbb{R})$ và $H = -\frac{d^2}{dx^2} - 2 \operatorname{sech}^2 x$.

1. Chứng minh rằng $A^* A = H + 1$ và $A A^* = H_0 + 1$.
2. Chứng minh rằng $A^*$ biến các nghiệm của $-u'' = k^2 u$ thành các nghiệm của $-u'' - 2 \operatorname{sech}^2 x \, u = k^2 u$, và tìm $f_\pm$.
3. Suy ra @prop:scat-reflectionless, và chứng minh rằng $\ker A = \mathbb{C} \operatorname{sech} x$ là trạng thái liên kết.
:::

::: exercise exr:scat-chain-rule {level=3}
Giả sử $\Omega_\pm(A, B)$ và $\Omega_\pm(B, C)$ tồn tại. Chứng minh rằng $\Omega_\pm(A, C)$ tồn tại và bằng $\Omega_\pm(A, B) \Omega_\pm(B, C)$. Bây giờ giả sử $\Omega_+(A, B)$ tồn tại, $\operatorname*{s-lim}_{t \to \infty} e^{itB} e^{-itA} P_{ac}(A)$ tồn tại, và $B$ có phổ thuần túy liên tục tuyệt đối. Chứng minh rằng khi đó $\operatorname{ran} \Omega_+(A, B) = \mathcal{H}_{ac}(A)$.
:::

::: exercise exr:scat-cook-power {level=3}
Cho $|V(x)| \le C (1 + |x|)^{-\beta}$ trên $\mathbb{R}^3$ với $\beta > 1$, $V$ thực.

1. Với $\varphi_{a, b}(x) = e^{-|x - a|^2/2 + i b \cdot x}$, chứng minh rằng $|e^{-itH_0} \varphi_{a, b}(x)| = s^{-3/2} e^{-|x - a - 2bt|^2/(2s^2)}$ với $s^2 = 1 + 4t^2$.
2. Chứng minh rằng $\lVert V e^{-itH_0} \varphi_{a, b} \rVert \le C' |t|^{-\gamma}$ khi $|t| \ge 1$, với $\gamma = \min(\beta, \frac54) > 1$.
3. Kết luận rằng $\Omega_\pm(H_0 + V, H_0)$ tồn tại.
:::

::: exercise exr:scat-step-barrier {level=3}
Viết một nghiệm của $-u'' + Vu = k^2 u$ dưới dạng $A_j e^{i\kappa_j x} + B_j e^{-i\kappa_j x}$ trên đoạn thứ $j$, nơi $V = V_j$ và $\kappa_j = \sqrt{k^2 - V_j}$.

1. Với một bậc thế tại $x_0$ từ $V_1$ đến $V_2$, cả hai đều nhỏ hơn $k^2$, tìm ma trận biến $(A_2, B_2)$ thành $(A_1, B_1)$.
2. Với bậc từ $0$ đến $V_0 < k^2$ tại $x_0 = 0$, tìm biên độ phản xạ $\frac{k - \kappa}{k + \kappa}$ và chứng minh rằng dòng truyền qua chiếm phần $\frac{4k\kappa}{(k + \kappa)^2}$ của dòng đi tới.
3. Nhân hai bậc với nhau để được rào thế của @exr:scat-square-barrier.
:::

::: exercise exr:scat-resonance-strength {level=3}
Với các rào thế của @ex:scat-two-barriers, chứng minh rằng với mỗi $n \ge 1$ và $\alpha$ lớn, có một cực điểm $k_n = \frac{n\pi}{d + 2/\alpha} - i \frac{2n^2\pi^2}{\alpha^2 d^3} + O(\alpha^{-3})$. So sánh với các giá trị khi $\alpha = 20$, và giải thích vì sao sai số tăng theo $n$.
:::

::: exercise exr:scat-cook1957 {level=4 source=cook1957}
Cook [@cook1957] chứng minh sự tồn tại của các toán tử sóng với $V \in L^2(\mathbb{R}^3)$ bằng lập luận của @thm:scat-cook.

1. Chứng minh rằng thế Yukawa $e^{-|x|}/|x|$ thuộc $L^2(\mathbb{R}^3)$ và thế Coulomb $1/|x|$ không thuộc $L^2 + L^r$ với bất kỳ $r \in [2, 3]$ nào.
2. Cho $V \in L^r(\mathbb{R}^3)$ với $2 < r < 3$ và $p = \frac{2r}{r - 2}$. Dùng @eq:scat-dispersive, tính unita và cận $\lVert u \rVert_p \le \lVert u \rVert_\infty^{2/r} \lVert u \rVert_2^{1 - 2/r}$ (cận này suy ra từ $|u|^p \le \lVert u \rVert_\infty^{p - 2} |u|^2$), hãy chứng minh rằng $\lVert e^{-itH_0} \varphi \rVert_p \le (4\pi |t|)^{-3/r} \lVert \varphi \rVert_1^{2/r} \lVert \varphi \rVert_2^{1 - 2/r}$, và suy ra rằng $\Omega_\pm$ tồn tại.
:::

::: exercise exr:scat-enss1978 {level=4 source=enss1978}
Enss [@enss1978] chứng minh tính đầy đủ tiệm cận bằng cách theo dõi một bó sóng theo thời gian. Hãy thực hiện lập luận của ông cho $H = H_0 + V$ trên $L^2(\mathbb{R})$ với $V$ bị chặn, thực và bằng không ở ngoài $[-1, 1]$.

1. Cho $\psi \in \mathcal{H}_c(H)$. Dùng @thm:ston-rage, tìm các thời điểm $t_n \to \infty$ sao cho $\lVert \chi_{[-R, R]} e^{-it_n H} \psi \rVert \to 0$ với mỗi $R$.
2. Tách phần ở xa của $e^{-it_n H} \psi$ theo dấu của động lượng $P = -i \frac{d}{dx}$ nhân với dấu của $x$, thành một phần đi ra và một phần đi vào. Chứng minh rằng dưới chuyển động tự do, một bó sóng đi ra xuất phát từ ngoài $[-R, R]$ gặp $[-1, 1]$ với một khối lượng dần tới $0$ khi $R \to \infty$. Chứng minh điều tương tự cho một bó sóng đi vào trong quá khứ.
3. Suy ra rằng $e^{-it_n H} \psi$ gần với $\operatorname{ran} \Omega_+$ khi $n$ lớn, và rằng $\psi \in \operatorname{ran} \Omega_+$.
:::

::: exercise exr:scat-compute {level=2 compute=true}
Bằng `Coefficients` và `BreitWigner` của `examples/N12/scattering`, tính $|t|^2$ cho các rào thế của @ex:scat-two-barriers với $\alpha = 10$, $20$ và $40$, khớp đỉnh thứ nhất, và so sánh $E_r$ và $\Gamma$ với cực điểm $k_1$.
:::

::: exercise exr:scat-lean {level=1 lean=true}
Chứng minh trong Lean rằng $\frac{\alpha^2}{4k^2 + \alpha^2} + \frac{4k^2}{4k^2 + \alpha^2} = 1$ với $\alpha$ thực và $k > 0$, tức là đẳng thức của @exr:scat-delta-unitarity, bằng `field_simp`.
:::

## Cùng trao đổi

- Các toán tử sóng so sánh hai chuyển động tại $t = \pm\infty$, thời điểm mà không thí nghiệm nào đạt tới. Vì sao đây vẫn là khái niệm đúng?
- Một cộng hưởng là một cực điểm nằm ngoài trục thực, không phải một trị riêng. Nó tồn tại theo nghĩa nào?
