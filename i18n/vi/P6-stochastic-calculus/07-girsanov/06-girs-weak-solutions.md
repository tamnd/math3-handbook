---
title: Nghiệm yếu nhờ một phép đổi độ đo
source: content/P6-stochastic-calculus/07-girsanov/06-girs-weak-solutions.md
source_hash: "68f8e6da"
translator: agent
reviewed_by: ""
---

@thm:wsol-existence cần một độ trôi liên tục. Một phép đổi độ đo thì không cần tính liên tục. Hãy bắt đầu với một chuyển động Brown và đổi độ đo để nó nhận độ trôi $b(X)$: quỹ đạo vẫn như cũ, và dưới độ đo mới nó là nghiệm của phương trình.

::: theorem thm:girs-weak-existence (Nghiệm yếu với độ trôi bị chặn)
Cho $b \colon \mathbb{R}^d \to \mathbb{R}^d$ là hàm Borel thỏa mãn $\lvert b(y) \rvert \le K$ với mọi $y$, và cho $x \in \mathbb{R}^d$. Khi đó phương trình
$$ dX_t = b(X_t) \, dt + dB_t $$ {#eq:girs-bounded-drift}
có một nghiệm yếu xuất phát từ $x$, và có tính duy nhất theo phân phối với điểm xuất phát $x$. Với mọi nghiệm yếu $(X, B)$ xuất phát từ $x$, mọi $n$ và mọi hàm bị chặn, $\mathcal{C}_n$-đo được $F \colon C^d \to \mathbb{R}$,
$$ \mathbb{E} \, F(X) = \mathbb{E}\Big[ F(x + W) \exp\Big( \int_0^n b(x + W_s) \cdot dW_s - \frac12 \int_0^n \lvert b(x + W_s) \rvert^2 \, ds \Big) \Big] $$ {#eq:girs-bounded-drift-law}
trong đó $W$ là một chuyển động Brown trong $\mathbb{R}^d$.
:::

::: proof
*Sự tồn tại.* Cho $\mathbb{P}^x$ là phân phối của $x + W$ trên $C^d$, cho $X$ là quá trình tọa độ, và cho $(\mathcal{G}_t)$ là bộ lọc $(\mathcal{C}_t)$ được đầy đủ hóa và làm cho liên tục phải dưới $\mathbb{P}^x$, như trong Mục 6.4. Phân phối $\mathbb{P}^x$ là nghiệm của bài toán martingale cho $(I, 0)$ theo phần 1 của @thm:wsol-equivalence, nên theo phần 2 và đặc trưng Lévy (@thm:bdg-levy), $X - x$ là một chuyển động Brown đối với $(\mathcal{G}_t)$ dưới $\mathbb{P}^x$. Đặt $L = \int b(X) \cdot dX$. Khi đó $\langle L \rangle_t = \int_0^t \lvert b(X_s) \rvert^2 \, ds \le K^2 t$, nên điều kiện Novikov (@thm:girs-novikov) đúng trên mọi $[0, n]$ và $\mathbb{Q}_n = \mathcal{E}(L)_n \cdot \mathbb{P}^x$ là một xác suất. Với $m \le n$, tính chất martingale cho $\mathbb{E}[\mathcal{E}(L)_n \mid \mathcal{G}_m] = \mathcal{E}(L)_m$, nên $\mathbb{Q}_n = \mathbb{Q}_m$ trên $\mathcal{G}_m$. Theo @cor:girs-brownian với $\theta = b(X)$, quá trình $W^{(n)}_t = X_t - x - \int_0^{t \wedge n} b(X_s) \, ds$ là một chuyển động Brown đối với $(\mathcal{G}_t)$ dưới $\mathbb{Q}_n$.

Ta cần một phân phối $\mathbb{Q}$ trên $\mathcal{C}$ bằng $\mathbb{Q}_n$ trên mỗi $\mathcal{C}_n$. Phân phối này không có mật độ đối với $\mathbb{P}^x$ trên $\mathcal{C}$: với $b \ne 0$ là hằng số, nó là phân phối của $x + bt + W_t$, kỳ dị đối với $\mathbb{P}^x$ (@exr:girs-singular). Vì vậy ta dán các $\mathbb{Q}_n$ lại với nhau nhờ @thm:kext-extension. Đặt $S = C([0, 1], \mathbb{R}^d)$, một không gian Ba Lan, và $T = \{1, 2, \ldots\}$. Cắt một quỹ đạo $w \in C^d$ thành các đoạn có độ dài đơn vị $y_k(u) = w(k - 1 + u)$ với $u \in [0, 1]$. Các đoạn $y_1, \ldots, y_n$ sinh ra $\mathcal{C}_n$. Cho $\mu_n$ là phân phối của chúng dưới $\mathbb{Q}_n$, một xác suất trên $S^{\{1, \ldots, n\}}$, và cho $\mu_J$ là ảnh của nó với $J \subseteq \{1, \ldots, n\}$. Vì $\mathbb{Q}_n = \mathbb{Q}_m$ trên $\mathcal{C}_m$, họ $(\mu_J)$ không phụ thuộc vào cách chọn $n$ và là một họ xạ ảnh. Cho $\mu$ là xác suất trên $S^T$ có từ @thm:kext-extension. Dưới $\mu_n$, các đoạn khớp nhau tại các đầu mút, tức là $y_k(1) = y_{k+1}(0)$ với $k < n$, hầu chắc chắn, vì chúng được cắt từ cùng một quỹ đạo. Mỗi biến cố này chỉ liên quan đến hai tọa độ, nên có $\mu$-độ đo $1$, và giao đếm được $E$ của chúng cũng vậy. Với $y \in E$, cho $G(y)$ là quỹ đạo được dán lại, $G(y)(t) = y_k(t - k + 1)$ với $t \in [k - 1, k]$, quỹ đạo này thuộc $C^d$, và ở ngoài $E$ cho $G(y)$ là quỹ đạo hằng $x$. Mỗi tọa độ $G(y)(t)$ đo được, nên $G$ đo được, và $\mathbb{Q} = \mu \circ G^{-1}$ là một xác suất trên $(C^d, \mathcal{C})$. Một tập $A \in \mathcal{C}_n$ có dạng $\{(y_1, \ldots, y_n) \in D\}$ với một tập Borel $D$, và trên $E$ các đoạn của $G(y)$ chính là các $y_k$. Vậy $\mathbb{Q}(A) = \mu_n(D) = \mathbb{Q}_n(A)$: độ đo $\mathbb{Q}$ bằng $\mathbb{Q}_n$ trên $\mathcal{C}_n$.

Bây giờ $\mathbb{Q}$ là nghiệm của bài toán martingale cho $(I, b)$ xuất phát từ $x$, với $\mathcal{L} f = b \cdot \nabla f + \frac12 \Delta f$ như trong @eq:wsol-generator. Thật vậy, $\mathbb{Q}(X_0 = x) = \mathbb{Q}_1(X_0 = x) = 1$. Cho $f \in C_c^\infty(\mathbb{R}^d)$, $s \le t$, $A \in \mathcal{C}_s$, và $n \ge t$. Trên $[0, n]$, $X = x + \int b(X) \, ds + W^{(n)}$ dưới $\mathbb{Q}_n$, và công thức Itô (@thm:itof-ito) cho $M^f_t = \int_0^t \nabla f(X_r) \cdot dW^{(n)}_r$ với $M^f$ của @eq:wsol-mf. Đây là một martingale trên $[0, n]$, vì hàm dưới dấu tích phân bị chặn (@prop:qvs-h2-bracket). Biến $(M^f_t - M^f_s) \mathbf{1}_A$ bị chặn và $\mathcal{C}_n$-đo được, nên
$$ \mathbb{E}_{\mathbb{Q}}[(M^f_t - M^f_s) \mathbf{1}_A] = \mathbb{E}_{\mathbb{Q}_n}[(M^f_t - M^f_s) \mathbf{1}_A] = 0 . $$
Độ trôi $b$ là hàm Borel bị chặn và $\sigma = I$ khả nghịch, nên theo phần 3 của @thm:wsol-equivalence, $\mathbb{Q}$ là phân phối của một nghiệm yếu xuất phát từ $x$.

*Tính duy nhất theo phân phối.* Cho $(X, B)$ là một nghiệm yếu xuất phát từ $x$ trên một không gian với xác suất $\mathbb{P}$, và cố định $n$. Đặt $N = -\int b(X) \cdot dB$, với $\langle N \rangle_n \le K^2 n$, và đặt $\mathbb{R} = \mathcal{E}(N)_n \cdot \mathbb{P}$, một xác suất theo tiêu chuẩn Novikov. Theo @cor:girs-brownian với $\theta = -b(X)$, quá trình $W_t = B_t + \int_0^{t \wedge n} b(X_s) \, ds$ là một chuyển động Brown đối với $(\mathcal{F}_t)$ dưới $\mathbb{R}$, và $X_t = x + W_t$ với $t \le n$. Đặt $X' = x + W$, sao cho $X' = X$ trên $[0, n]$. Dưới $\mathbb{P}$, $W$ là một semimartingale, và @def:itoi-semimartingale-integral cho $\int_0^n b(X) \cdot dW = \int_0^n b(X) \cdot dB + \int_0^n \lvert b(X_s) \rvert^2 \, ds$. Do đó
$$ \frac{1}{\mathcal{E}(N)_n} = \exp\Big( \int_0^n b(X'_s) \cdot dW_s - \frac12 \int_0^n \lvert b(X'_s) \rvert^2 \, ds \Big) = \Lambda , $$
trong đó, theo phần 4 của @thm:girs-girsanov, với $H = b(X')$ là một hàm Borel bị chặn của một quá trình thích nghi liên tục, tích phân này như nhau dưới $\mathbb{P}$ và dưới $\mathbb{R}$. Với $F$ bị chặn và $\mathcal{C}_n$-đo được, $F(X) = F(X')$, và
$$ \mathbb{E} \, F(X) = \mathbb{E}_{\mathbb{R}}\big[ F(X') \, \Lambda \big] . $$
Dưới $\mathbb{R}$, cặp $(X', W) = (x + W, W)$ có phân phối của $(x + w, w)$ dưới độ đo Wiener, như nhau với mọi nghiệm. Áp dụng phần 1 của @lem:wsol-law với ma trận $\sigma$ có hàng đầu là $b^{\mathsf T}$ và các hàng khác bằng $0$. Khi đó phân phối đồng thời của $X'$, $W$ và $\int b(X') \cdot dW$ dưới $\mathbb{R}$ như nhau với mọi nghiệm, và $F(X') \Lambda$ là một hàm của ba đại lượng này. Điều này chứng minh @eq:girs-bounded-drift-law, trong đó chuyển động Brown là $W$ dưới $\mathbb{R}$. Vậy phân phối của $X$ trên mỗi $\mathcal{C}_n$ không phụ thuộc vào nghiệm. Hợp của các $\mathcal{C}_n$ là một π-hệ sinh ra $\mathcal{C}$, nên theo @thm:salg-pi-lambda, phân phối của $X$ trên $\mathcal{C}$ không phụ thuộc vào nghiệm.
:::

Định lý cho phân phối của nghiệm, chứ không cho nghiệm như một hàm của $B$. Thật ra ta có nhiều hơn thế. Zvonkin với $d = 1$ [@zvonkin1974], và Veretennikov với mọi $d$ [@veretennikov1981], đã chứng minh rằng @eq:girs-bounded-drift có tính duy nhất theo quỹ đạo khi $b$ là hàm Borel bị chặn. Các kết quả này được phát biểu ở đây mà không chứng minh. Khi có tính duy nhất theo quỹ đạo, định lý Yamada-Watanabe (@thm:wsol-yamada-watanabe) cho biết nghiệm là một hàm cố định $F(B)$ của nhiễu, thích nghi với bộ lọc đầy đủ hóa của $B$ trên mọi không gian. Vì vậy, một độ trôi bị chặn cùng với nhiễu $dB$ có tính chất tốt hơn phương trình Tanaka (@prop:wsol-tanaka), trong đó nhiễu là $\operatorname{sgn}(X) \, dB$: ở đó một nghiệm yếu tồn tại và duy nhất theo phân phối, nhưng tính duy nhất theo quỹ đạo không đúng.

::: example ex:girs-sgn-drift (Một độ trôi hướng về 0)
Cho $d = 1$ và $b(y) = -\operatorname{sgn}(y)$, với quy ước $\operatorname{sgn}(0) = -1$ của P6. Độ trôi gián đoạn tại $0$, nên cả lý thuyết Lipschitz của Chương 5 lẫn @thm:wsol-existence đều không áp dụng được. Theo @thm:girs-weak-existence, phương trình $dX_t = -\operatorname{sgn}(X_t) \, dt + dB_t$ có một nghiệm yếu, duy nhất theo phân phối, và theo định lý Zvonkin nó có tính duy nhất theo quỹ đạo. Độ trôi đẩy quỹ đạo về phía $0$ với vận tốc đơn vị từ cả hai phía. Mật độ $p(y) = e^{-2 \lvert y \rvert}$, có trung bình $0$ và phương sai $\frac12$, thỏa mãn $\int \mathcal{L} f \, p \, dy = 0$ với mọi $f \in C_c^\infty(\mathbb{R})$ (@exr:girs-sgn-stationary), phương trình của một phân phối bất biến mà Chương 12 nghiên cứu. @fig:girs-bounded-drift cho thấy các quỹ đạo của phương trình và phân phối của $X_8$, vốn đã gần với $p$.
:::

::: figure fig:girs-bounded-drift {fig=p6-girs-bounded-drift width=0.95}
(a) Năm quỹ đạo của $dX_t = -\operatorname{sgn}(X_t) \, dt + dB_t$ xuất phát từ $2$ trên $[0, 8]$, theo lược đồ Euler với bước $0.01$. (b) Biểu đồ tần suất của $X_8$ trên $5000$ quỹ đạo như vậy, so với mật độ $e^{-2 \lvert y \rvert}$.
:::

::: check chk:girs-weak-solutions
1. Trong chứng minh sự tồn tại, giả thiết $b$ bị chặn, chứ không chỉ $\int_0^t \lvert b(X_s) \rvert^2 \, ds < \infty$, được dùng ở đâu?
2. Với $b = \mu$ là hằng số, @eq:girs-bounded-drift-law nói gì khi lấy $F(w) = \mathbf{1}\{w(1) \le c\}$ với $n = 1$ và $x = 0$?
:::
