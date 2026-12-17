---
title: "Các điểm cân bằng hút"
source: content/N4-ordinary-differential-equations/09-linearization/03-lzn-attracting.md
source_hash: "f0277ccd"
translator: agent
reviewed_by: ""
---

Với một hệ tuyến tính $\mathbf{y}' = A\mathbf{y}$, mọi nghiệm dần tới $\mathbf{0}$ đúng khi mọi trị riêng của $A$ có phần thực âm. @prop:stability chứng minh điều này cho một ma trận chéo hóa được, và chứng minh dưới đây cho kết quả trong trường hợp tổng quát. Mục này chứng minh rằng cùng điều kiện đó trên $A = D\mathbf{f}(\mathbf{p})$ làm cho một điểm cân bằng của một hệ phi tuyến hút mọi nghiệm xuất phát đủ gần, với tốc độ mũ. Chứng minh đo khoảng cách tới $\mathbf{p}$ bằng một chuẩn mà theo đó dòng tuyến tính co lại tại mọi thời điểm.

## Chuẩn Euclid có thể tăng

Cách tiếp cận hiển nhiên là chứng tỏ rằng $|\mathbf{y}(t)|^2$ giảm. Dọc theo một nghiệm của $\mathbf{y}' = A\mathbf{y}$,
$$ \frac{d}{dt} |\mathbf{y}|^2 = 2 \, \mathbf{y} \cdot A \mathbf{y} , $$
và đại lượng này không nhất thiết âm, ngay cả khi mọi trị riêng đều âm. Với
$$ A = \begin{pmatrix} -1 & 4 \\ 0 & -1 \end{pmatrix} $$
có trị riêng kép $-1$, dạng toàn phương $\mathbf{y} \cdot A\mathbf{y} = -y_1^2 + 4 y_1 y_2 - y_2^2$ dương ở gần đường chéo, chẳng hạn bằng $2$ tại $(1, 1)$. Nghiệm xuất phát từ $(0, 0.4)$ là $\big( 1.6 \, t e^{-t}, 0.4 \, e^{-t} \big)$. Nó dần tới $\mathbf{0}$, nhưng tại $t = 1$ độ dài của nó là $0.607$, gấp rưỡi lúc xuất phát. Ô bên trái của @fig:lzn-adapted-norm cho thấy nó cắt các đường tròn theo hướng đi ra. Cách khắc phục là dùng một tích trong khác, theo đó trường vectơ hướng vào trong ở mọi nơi.

::: lemma lem:lzn-adapted (Một tích trong thích nghi)
Cho $A$ là một ma trận thực cỡ $n \times n$, cho $\alpha$ là phần thực lớn nhất của một trị riêng của $A$, và cho $\varepsilon > 0$. Có một tích trong $(\cdot, \cdot)_*$ trên $\mathbb{R}^n$, với chuẩn $|\mathbf{y}|_* = (\mathbf{y}, \mathbf{y})_*^{1/2}$, sao cho
$$ (A\mathbf{y}, \mathbf{y})_* \le (\alpha + \varepsilon) \, |\mathbf{y}|_*^2 \quad \text{với mọi } \mathbf{y} \in \mathbb{R}^n . $$ {#eq:lzn-adapted}
:::

::: proof
Lập luận giống như trong @lem:man-norm-near-rho. Theo @thm:spec-schur, $A = U T U^*$ với một ma trận phức unita $U$ và một ma trận tam giác trên $T$, có các phần tử đường chéo $t_{ii}$ là các trị riêng của $A$. Với $0 < s \le 1$ đặt $D = \operatorname{diag}(1, s, \dots, s^{n-1})$. Khi đó $B = D^{-1} T D = \Lambda + N$, trong đó $\Lambda = \operatorname{diag}(t_{11}, \dots, t_{nn})$ và $N$ có các phần tử $s^{j-i} t_{ij}$ với $j > i$ và $0$ ở những chỗ khác. Vì $s^{j-i} \le s$ với $j > i$, bất đẳng thức Cauchy-Schwarz cho $|N\mathbf{u}| \le s \, \|T\|_F \, |\mathbf{u}|$ với $\mathbf{u} \in \mathbb{C}^n$, trong đó $\|T\|_F$ là căn bậc hai của tổng các $|t_{ij}|^2$. Chọn $s$ với $s \|T\|_F \le \varepsilon$.

Đặt $S = U D$, sao cho $A = S B S^{-1}$, và định nghĩa
$$ (\mathbf{y}, \mathbf{z})_* = \operatorname{Re} \big( (S^{-1}\mathbf{z})^* (S^{-1}\mathbf{y}) \big) \qquad (\mathbf{y}, \mathbf{z} \in \mathbb{R}^n) . $$
Dạng này song tuyến tính trên $\mathbb{R}$ và đối xứng, và $(\mathbf{y}, \mathbf{y})_* = |S^{-1}\mathbf{y}|^2 > 0$ với $\mathbf{y} \ne \mathbf{0}$, nên nó là một tích trong. Với $\mathbf{y} \in \mathbb{R}^n$ đặt $\mathbf{u} = S^{-1}\mathbf{y}$. Khi đó $S^{-1} A \mathbf{y} = B\mathbf{u}$, và
$$ (A\mathbf{y}, \mathbf{y})_* = \operatorname{Re} (\mathbf{u}^* \Lambda \mathbf{u}) + \operatorname{Re} (\mathbf{u}^* N \mathbf{u}) \le \sum_i \operatorname{Re}(t_{ii}) \, |u_i|^2 + |\mathbf{u}| \, |N\mathbf{u}| \le (\alpha + \varepsilon) |\mathbf{u}|^2 . $$
Vì $|\mathbf{u}|^2 = |\mathbf{y}|_*^2$, đây chính là @eq:lzn-adapted.
:::

Với ma trận ở trên, $A$ đã là tam giác trên, và $D = \operatorname{diag}(1, \frac14)$ cho $D^{-1} A D = \begin{pmatrix} -1 & 1 \\ 0 & -1 \end{pmatrix}$. Chuẩn thích nghi là $|\mathbf{y}|_*^2 = y_1^2 + 16 y_2^2$, và $(A\mathbf{y}, \mathbf{y})_* = -u_1^2 + u_1 u_2 - u_2^2 \le -\frac12 |\mathbf{u}|^2$ với $\mathbf{u} = (y_1, 4y_2)$. Các tập mức của nó là các elip dẹt ở bên phải của @fig:lzn-adapted-norm, và mọi nghiệm cắt chúng theo hướng đi vào.

::: figure fig:lzn-adapted-norm {fig=n4-lzn-adapted-norm width=1.0}
Hệ $\mathbf{y}' = A\mathbf{y}$ với $A = \begin{pmatrix} -1 & 4 \\ 0 & -1 \end{pmatrix}$ và các nghiệm xuất phát từ $(0, \pm 0.4)$. Trái: các đường tròn tâm $\mathbf{0}$. Trên các cung màu nhấn, trường hướng ra ngoài, và các nghiệm rời đường tròn bán kính $0.45$ trước khi quay trở lại. Phải: các elip $y_1^2 + 16 y_2^2 = c^2$ của chuẩn thích nghi, mà các nghiệm chỉ cắt theo hướng đi vào.
:::

## Định lý

::: theorem thm:lzn-attracting (Các điểm cân bằng hút)
Cho $\mathbf{p}$ là một điểm cân bằng của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, và giả sử mọi trị riêng của $A = D\mathbf{f}(\mathbf{p})$ có phần thực âm. Cho $\alpha < 0$ là phần thực lớn nhất trong số đó và $0 < \mu < -\alpha$. Khi đó có $\delta > 0$ và $C \ge 1$ sao cho với mọi $\boldsymbol{\xi}$ với $|\boldsymbol{\xi} - \mathbf{p}| < \delta$, nghiệm $\varphi_t(\boldsymbol{\xi})$ tồn tại với mọi $t \ge 0$ và
$$ |\varphi_t(\boldsymbol{\xi}) - \mathbf{p}| \le C e^{-\mu t} |\boldsymbol{\xi} - \mathbf{p}| \qquad (t \ge 0) . $$ {#eq:lzn-exp-decay}
:::

::: proof
Đặt $\varepsilon = \frac12(-\alpha - \mu) > 0$, và lấy tích trong của @lem:lzn-adapted ứng với $\varepsilon$ này, sao cho $(A\mathbf{y}, \mathbf{y})_* \le (-\mu - \varepsilon) |\mathbf{y}|_*^2$. Mọi chuẩn trên $\mathbb{R}^n$ đều tương đương, nên có $c_1, c_2 > 0$ với $c_1 |\mathbf{y}| \le |\mathbf{y}|_* \le c_2 |\mathbf{y}|$. Theo @eq:lzn-remainder có $\rho > 0$ sao cho tập $K = \{ \mathbf{p} + \mathbf{y} : |\mathbf{y}|_* \le \rho \}$ nằm trong $W$ và $|\mathbf{r}(\mathbf{y})|_* \le \varepsilon |\mathbf{y}|_*$ với $|\mathbf{y}|_* \le \rho$. Tập $K$ đóng và bị chặn, nên nó compact.

Cho $|\boldsymbol{\xi} - \mathbf{p}|_* < \rho$, và đặt $\mathbf{y}(t) = \varphi_t(\boldsymbol{\xi}) - \mathbf{p}$ trên khoảng cực đại $[0, \omega_+)$. Tại mỗi thời điểm $t$ với $|\mathbf{y}(t)|_* \le \rho$, bất đẳng thức Cauchy-Schwarz cho $(\cdot, \cdot)_*$ cho
$$ \frac{d}{dt} |\mathbf{y}|_*^2 = 2 (A\mathbf{y}, \mathbf{y})_* + 2 (\mathbf{r}(\mathbf{y}), \mathbf{y})_* \le 2(-\mu - \varepsilon) |\mathbf{y}|_*^2 + 2 \varepsilon |\mathbf{y}|_*^2 = -2\mu |\mathbf{y}|_*^2 . $$
Vậy $e^{2\mu t} |\mathbf{y}(t)|_*^2$ không tăng trên mỗi khoảng $[0, t_1]$ mà trên đó $|\mathbf{y}|_* \le \rho$, và ở đó $|\mathbf{y}(t)|_* \le e^{-\mu t} |\mathbf{y}(0)|_*$.

Nghiệm không bao giờ chạm tới biên của $K$. Nếu $t_1$ là thời điểm đầu tiên với $|\mathbf{y}(t_1)|_* = \rho$, thì đánh giá trên $[0, t_1]$ sẽ cho $|\mathbf{y}(t_1)|_* \le |\mathbf{y}(0)|_* < \rho$. Vậy $\varphi_t(\boldsymbol{\xi}) \in K$ với mọi $t \in [0, \omega_+)$. Nếu $\omega_+$ hữu hạn, các điểm $(t, \varphi_t(\boldsymbol{\xi}))$ sẽ nằm trong tập compact $[0, \omega_+] \times K$, điều mà @thm:exu-blowup loại trừ. Vậy $\omega_+ = \infty$, và $|\mathbf{y}(t)|_* \le e^{-\mu t} |\mathbf{y}(0)|_*$ với mọi $t \ge 0$. Với sự tương đương của các chuẩn, $|\mathbf{y}(t)| \le c_1^{-1} |\mathbf{y}(t)|_* \le (c_2/c_1) e^{-\mu t} |\mathbf{y}(0)|$. Vậy định lý đúng với $C = c_2 / c_1$ và $\delta = \rho / c_2$, vì $|\boldsymbol{\xi} - \mathbf{p}| < \delta$ kéo theo $|\boldsymbol{\xi} - \mathbf{p}|_* < \rho$.
:::

Tốc độ là một $\mu$ bất kỳ nhỏ hơn $-\alpha$, tốc độ của dòng tuyến tính. Nói chung nó không thể bằng chính $-\alpha$: với $\mathbf{y}' = A\mathbf{y}$ với $A$ như ở trên, các nghiệm có dáng điệu như $t e^{-t}$ chứ không như $e^{-t}$. Nếu $A$ chéo hóa được trên $\mathbb{C}$, thì $N = 0$ trong chứng minh của bổ đề, và ở đó có thể lấy $\varepsilon$ bằng $0$. Một chứng minh khác dùng một dạng toàn phương $\mathbf{y}^\mathsf{T} P \mathbf{y}$ thay cho $|\mathbf{y}|_*^2$, với một ma trận $P$ là nghiệm của $A^\mathsf{T} P + P A = -I$. @exr:lzn-quadratic-form thực hiện điều này, và Chương 10 phát triển nó thành phương pháp hàm Lyapunov.

Trong các ví dụ, các điểm cân bằng $(3, 0)$ và $(0, 2)$ của hai loài cạnh tranh hút các điểm lân cận với mọi tốc độ $\mu < 1$, và điểm cân bằng dưới cùng $(0, 0)$ của con lắc với $c = \frac12$ hút với mọi tốc độ $\mu < \frac14$. Điểm cân bằng $(0, 0)$ của hai loài cạnh tranh có các trị riêng $3$ và $2$, và đảo ngược thời gian cho khẳng định ngược lại.

::: proposition prop:lzn-repelling (Các điểm cân bằng đẩy)
Cho $\mathbf{p}$ là một điểm cân bằng của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, và giả sử mọi trị riêng của $A = D\mathbf{f}(\mathbf{p})$ có phần thực dương. Cho $0 < \mu$ nhỏ hơn mọi phần thực đó. Khi đó có $\delta > 0$ và $C \ge 1$ sao cho với $|\boldsymbol{\xi} - \mathbf{p}| < \delta$, nghiệm $\varphi_t(\boldsymbol{\xi})$ tồn tại với mọi $t \le 0$, với $|\varphi_t(\boldsymbol{\xi}) - \mathbf{p}| \le C e^{\mu t} |\boldsymbol{\xi} - \mathbf{p}|$ với $t \le 0$. Mọi nghiệm với $\boldsymbol{\xi} \ne \mathbf{p}$ đều rời quả cầu bán kính $\delta$ tâm $\mathbf{p}$ tại một thời điểm $t > 0$ nào đó.
:::

::: proof
Nếu $\mathbf{x}(t)$ là nghiệm của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, thì $\mathbf{x}(-t)$ là nghiệm của $\mathbf{x}' = -\mathbf{f}(\mathbf{x})$. Vậy dòng của $-\mathbf{f}$ là $\psi_t = \varphi_{-t}$. Điểm $\mathbf{p}$ là một điểm cân bằng của $-\mathbf{f}$ với ma trận Jacobi $-A$, có các trị riêng là các số $-\lambda$, với phần thực nhỏ hơn $-\mu$. @thm:lzn-attracting cho $-\mathbf{f}$ cho khẳng định thứ nhất. Với khẳng định thứ hai, giả sử $|\varphi_t(\boldsymbol{\xi}) - \mathbf{p}| < \delta$ với mọi $t \ge 0$ trong khoảng tồn tại. Khi đó khoảng này chứa $[0, \infty)$ theo @thm:exu-blowup. Với mỗi $t \ge 0$, điểm $\boldsymbol{\eta} = \varphi_t(\boldsymbol{\xi})$ nằm trong quả cầu, và $\boldsymbol{\xi} = \varphi_{-t}(\boldsymbol{\eta})$. Khẳng định thứ nhất cho $|\boldsymbol{\xi} - \mathbf{p}| \le C e^{-\mu t} |\boldsymbol{\eta} - \mathbf{p}| \le C \delta e^{-\mu t}$. Khi $t \to \infty$ điều này buộc $\boldsymbol{\xi} = \mathbf{p}$.
:::

Nếu một trị riêng có phần thực dương và một trị riêng khác có phần thực âm, như tại một điểm yên ngựa, thì không kết quả nào áp dụng được. Một số nghiệm gần $\mathbf{p}$ dần tới nó và những nghiệm khác rời đi. @sec:lzn-hartman-grobman và @sec:lzn-stable-manifold mô tả cả hai loại. @exr:lzn-unstable-not-stable chứng tỏ rằng chỉ một trị riêng có phần thực dương đã làm cho một số nghiệm rời đi.

::: check chk:lzn-attracting
1. @thm:lzn-attracting có áp dụng được cho gốc tọa độ của $x' = -x + y^2$, $y' = -2y + x^2$ không? Với những tốc độ nào?
2. Với $A = \begin{pmatrix} -1 & 4 \\ 0 & -1 \end{pmatrix}$, hãy tìm giá trị lớn nhất của $|e^{tA} (0, 1)|$ với $t \ge 0$.
3. Vì sao @thm:lzn-attracting không nói gì về điểm cân bằng $(1, 1)$ của hệ vật săn mồi và con mồi của @ex:lzn-predator-prey?
:::
