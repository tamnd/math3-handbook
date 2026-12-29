---
title: "Từ nhiễu đến mặt"
source: content/D9-boolean-functions/10-majority-is-stablest/08-mjst-isoperimetry.md
source_hash: "960db213"
translator: agent
reviewed_by: ""
---

Cho $\rho$ dần tới $1$ trong định lý Borell. Khi đó $G$ và $G'$ gần nhau, nên một trong hai điểm chỉ có thể nằm trong một tập $A$ còn điểm kia nằm ngoài $A$ khi chúng ở gần biên của $A$. Vì thế ta chờ đợi rằng định lý Borell cho một cận dưới của biên. Mục này chứng minh một cận như vậy và khép lại cuốn sách.

Cho $A \subseteq \mathbb{R}^n$ đo được, và cho $d(x, A)$ là cận dưới đúng của $\lvert x - y \rvert$ theo $y \in A$. Với $t > 0$, đặt $A_t = \{ x : d(x, A) < t \}$. Tập mở này chứa $A$, và $A_c \subseteq A_t$ với $c \le t$. *Độ đo biên Gauss* của $A$ là
$$ \gamma_n^+(A) = \liminf_{t \to 0^+} \frac{\gamma_n(A_t) - \gamma_n(A)}{t} \in [0, \infty] . $$ {#eq:mjst-boundary}
Độ đo này có thể vô hạn: tập các số hữu tỉ $A = \mathbb{Q}$ có $\gamma_1(A) = 0$ và $A_t = \mathbb{R}$. Vậy độ đo này thay đổi khi $A$ thay đổi trên một tập có độ đo không; O'Donnell so sánh nó với các định nghĩa khác [@odonnell2014, Section 11.4].

Với nửa không gian $H = \{ \langle w, x \rangle \le s \}$, trong đó $w$ là một vectơ đơn vị, khoảng cách tới $H$ là $\max(0, \langle w, x \rangle - s)$, nên $H_t = \{ \langle w, x \rangle < s + t \}$. Theo phần 1 của @prop:mjst-lambda, $\gamma_n(H) = \Phi(s)$ và $\gamma_n(H_t) = \Phi(s + t)$. Vậy
$$ \gamma_n^+(H) = \lim_{t \to 0^+} \frac{\Phi(s + t) - \Phi(s)}{t} = \varphi(s) = I(\gamma_n(H)) , $$ {#eq:mjst-halfspace-boundary}
với $I(a) = \varphi(\Phi^{-1}(a))$ khi $0 < a < 1$ và $I(0) = I(1) = 0$. Bước chuyển từ nhiễu sang mặt dựa vào một cận cho độ thay đổi của một hàm trơn dọc theo một phần tư đường tròn.

::: lemma lem:mjst-path (Độ thay đổi dọc theo một phép quay) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Cho $u \colon \mathbb{R}^n \to \mathbb{R}$ có các đạo hàm riêng liên tục. Cho $X$ và $X'$ độc lập có phân phối $\gamma_n$, và cho $Z(\tau) = X \cos \tau + X' \sin \tau$. Khi đó với $\theta \ge 0$,
$$ \mathbb{E}\lvert u(Z(\theta)) - u(X) \rvert \le \theta \sqrt{2/\pi} \; \mathbb{E}\lvert \nabla u(X) \rvert . $$ {#eq:mjst-path}
:::

::: proof
Cố định $X$ và $X'$. Theo quy tắc dây chuyền (@thm:chain-rule-rn), $g(\tau) = u(Z(\tau))$ có đạo hàm liên tục $\langle \nabla u(Z(\tau)), Z'(\tau) \rangle$ với $Z'(\tau) = -X \sin \tau + X' \cos \tau$. Vậy $\lvert g(\theta) - g(0) \rvert \le \int_0^\theta \lvert g'(\tau) \rvert \, d\tau$. Lấy trung bình và dùng định lý Tonelli (@thm:fub-tonelli):
$$ \mathbb{E}\lvert u(Z(\theta)) - u(X) \rvert \le \int_0^\theta \mathbb{E}\big\lvert \langle \nabla u(Z(\tau)), Z'(\tau) \rangle \big\rvert \, d\tau . $$
Với mỗi $i$, cặp $(Z_i(\tau), Z'_i(\tau))$ là ảnh của $(X_i, X'_i)$ qua một phép quay. Một phép quay giữ nguyên độ đo Lebesgue (@prop:cvar-rotation) và mật độ $(2\pi)^{-1} e^{-(x^2 + y^2)/2}$. Vậy $(Z(\tau), Z'(\tau))$ có phân phối của $(X, X')$, và với mỗi $\tau$, trung bình dưới dấu tích phân bằng $\mathbb{E}\lvert \langle \nabla u(X), X' \rangle \rvert$. Với $X = x$ cố định, biến $\langle \nabla u(x), X' \rangle$ có phân phối chuẩn với trung bình $0$ và phương sai $\lvert \nabla u(x) \rvert^2$. Giá trị tuyệt đối của biến này có trung bình $\lvert \nabla u(x) \rvert \sqrt{2/\pi}$, vì $2 \int_0^\infty x \varphi(x) \, dx = 2\varphi(0)$. Định lý Tonelli cho @eq:mjst-path.
:::

::: corollary cor:mjst-isoperimetry (Bất đẳng thức đẳng chu Gauss) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Cho $A \subseteq \mathbb{R}^n$ đo được với $\gamma_n(A) = a$. Khi đó $\gamma_n^+(A) \ge I(a)$, trong đó vế trái có thể bằng $\infty$. Mỗi nửa không gian có độ đo $a$ có $\gamma_n^+ = I(a)$.
:::

::: proof
Khẳng định cuối là @eq:mjst-halfspace-boundary. Nếu $a$ bằng $0$ hoặc $1$, thì $I(a) = 0 \le \gamma_n^+(A)$, vì $A \subseteq A_t$. Nếu $\gamma_n^+(A) = \infty$, thì không có gì phải chứng minh. Vậy cho $0 < a < 1$, $s = \Phi^{-1}(a)$, $\sigma = \gamma_n^+(A) < \infty$ và $m(t) = \gamma_n(A_t) - a$. Cho $X$, $X'$ và $Z(\tau)$ như trong @lem:mjst-path, và cho $0 < t < 1$ và $0 < \theta \le \pi/2$.

*Bước 1: một hàm trơn có sườn dốc hẹp.* Cho $0 < b < c < t$. Đặt $h(x) = \psi(d(x, A))$, trong đó $\psi = 1$ trên $[0, b]$, $\psi(r) = (c - r)/(c - b)$ trên $[b, c]$ và $\psi = 0$ trên $[c, \infty)$. Theo bất đẳng thức tam giác, khoảng cách $d(\cdot, A)$ Lipschitz với hằng số $1$. Vậy $h$ Lipschitz với hằng số $1/(c - b)$, $h = 1$ trên $A$, và $h = 0$ ngoài $A_c$. Cho $k$ là một hàm làm trơn (@def:lsp-mollifier), cho $0 < \delta < \min(b, t - c)$, và đặt $u(x) = \int h(y) \, k_\delta(x - y) \, dy$. Các đạo hàm của $k_\delta$ liên tục và bằng $0$ ngoài một hình cầu. Vậy ta có thể lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative), và theo @thm:mct-dominated, $u$ có các đạo hàm riêng liên tục.

Vì $u(x) = \int h(x - y) k_\delta(y) \, dy$ là một trung bình của các hàm tịnh tiến của $h$, hàm $u$ Lipschitz với hằng số $1/(c - b)$, nên $\lvert \nabla u \rvert \le 1/(c - b)$. Ngoài ra $\lvert u - h \rvert \le \delta/(c - b)$. Nếu $d(x, A) < b - \delta$, thì $h = 1$ trên hình cầu bán kính $\delta$ quanh mỗi điểm gần $x$, nên $u = 1$ gần $x$ và $\nabla u(x) = 0$. Tương tự, $\nabla u(x) = 0$ nếu $d(x, A) > c + \delta$. Trong trường hợp còn lại, $0 < b - \delta \le d(x, A) \le c + \delta < t$, nên $x \in A_t \setminus A$. Do đó $\mathbb{E}\lvert \nabla u(X) \rvert \le m(t)/(c - b)$.

*Bước 2: đường đi.* Theo @lem:mjst-path và $\lvert u - h \rvert \le \delta/(c - b)$,
$$ \mathbb{E}\lvert h(Z(\theta)) - h(X) \rvert \le \frac{\theta \sqrt{2/\pi} \, m(t) + 2\delta}{c - b} . $$
Ở đây $h$ không phụ thuộc vào $\delta$, nên ta có thể cho $\delta \to 0$ và bỏ số hạng $2\delta$.

*Bước 3: lớp biên.* Nếu $X \in A$ và $Z(\theta) \notin A$, thì hoặc $d(Z(\theta), A) \ge c$, khi đó $h(X) - h(Z(\theta)) = 1$, hoặc $Z(\theta) \in A_c \setminus A$. Vậy
$$ \Pr[X \in A, \ Z(\theta) \notin A] \le \mathbb{E}\big[ (h(X) - h(Z(\theta)))^+ \big] + m(c) . $$
Cả $X$ và $Z(\theta)$ đều có phân phối $\gamma_n$, nên $\mathbb{E}[h(X) - h(Z(\theta))] = 0$. Vì $y^+ = (\lvert y \rvert + y)/2$, số hạng thứ nhất bằng một nửa trung bình trong Bước 2. Bây giờ dùng $m(c) \le m(t)$, rồi cho $b \to 0$ và $c \to t$:
$$ \Pr[X \in A, \ Z(\theta) \notin A] \le m(t) \Big( \frac{\theta}{\sqrt{2\pi} \, t} + 1 \Big) . $$ {#eq:mjst-layer}

*Bước 4: định lý Borell.* Đặt $\rho = \cos \theta \in [0, 1)$. Khi đó $Z(\theta) = \rho X + \sqrt{1 - \rho^2} \, X'$, nên $(X, Z(\theta))$ là một cặp tương quan với hệ số $\rho$. Phần 1 của @cor:mjst-borell-stability cho $\Pr[X \in A, Z(\theta) \in A] \le \Lambda_\rho(a, a)$, nên vế trái của @eq:mjst-layer không nhỏ hơn $a - \Lambda_\rho(a, a)$. Để tính đại lượng này, nhớ lại rằng $\Lambda_r(a, a) \to a$ khi $r \to 1$ (@exr:mjst-lambda-ends). Theo phần 4 của @prop:mjst-lambda và mật độ của @def:bivariate-normal tại $(s, s)$,
$$ a - \Lambda_{\cos \theta}(a, a) = \int_{\cos \theta}^1 \frac{e^{-s^2/(1 + r)}}{2\pi \sqrt{1 - r^2}} \, dr = \frac{1}{2\pi} \int_0^\theta e^{-s^2/(1 + \cos v)} \, dv , $$
với $r = \cos v$. Hàm dưới dấu tích phân giảm theo $v$ trên $[0, \frac{\pi}{2}]$, nên $a - \Lambda_{\cos \theta}(a, a) \ge \theta e^{-s^2/(1 + \cos \theta)}/(2\pi)$.

*Bước 5: giới hạn.* Ghép Bước 4 với @eq:mjst-layer và nhân với $\sqrt{2\pi}/\theta$. Sau đó đặt $\theta = \sqrt{t}$, một số không vượt quá $\pi/2$:
$$ \frac{1}{\sqrt{2\pi}} \, e^{-s^2/(1 + \cos \sqrt{t})} \le \frac{m(t)}{t} \big( 1 + \sqrt{2\pi t} \big) \qquad (0 < t < 1) . $$ {#eq:mjst-isoperimetry-t}
Lấy $t_k \to 0$ sao cho $m(t_k)/t_k \to \sigma$. Vế trái dần tới $\varphi(s)$ và thừa số cuối dần tới $1$, nên $\varphi(s) \le \sigma$.
:::

Trong mặt phẳng, hình tròn $D = \{ \lvert x \rvert \le R \}$ có $\gamma_2(D) = 1 - e^{-R^2/2}$, tính bằng tọa độ cực (@thm:polar-integral). Vậy $(\gamma_2(D_t) - \gamma_2(D))/t \to R e^{-R^2/2}$. @fig:mjst-boundary so sánh hình tròn này với một nửa không gian có cùng độ đo $0.3$. Lớp biên của hình tròn nằm ở nơi mật độ lớn, và lớp này có độ đo lớn hơn.

::: figure fig:mjst-boundary {fig=d9-mjst-boundary width=0.9 panels=2}
(a) Nửa không gian $H = \{ x_1 \le -0.524 \}$ có độ đo Gauss $0.3$, và dải $H_t \setminus H$ với $t = 0.3$, có độ đo $0.111$. (b) Hình tròn $D$ bán kính $0.845$ có cùng độ đo, và vành khuyên $D_t \setminus D$ của nó, có độ đo $0.181$. Các đường tròn chấm chấm có bán kính $1$ và $2$. Các độ đo biên là $\varphi(-0.524) = 0.348$ và $0.845 \, e^{-0.357} = 0.591$.
:::

O'Donnell suy ra bất đẳng thức này theo cùng cách, cho diện tích mặt theo nghĩa của ông [@odonnell2014, Section 11.4]. Phần ghi chú trình bày lịch sử của bất đẳng thức.

::: check chk:mjst-isoperimetry

Cho $D$ là hình tròn tâm $0$ trong mặt phẳng với $\gamma_2(D) = \frac{1}{2}$. Hãy tìm bán kính của nó và $\gamma_2^+(D)$, và so sánh $\gamma_2^+(D)$ với cận của @cor:mjst-isoperimetry.
:::

## Những gì đã biết

Mục 10.7 đã giả sử giả thuyết trò chơi duy nhất đúng. Một khẳng định yếu hơn là một định lý. Một thể hiện của *trò chơi hai đối hai* trên $\mathbb{F}_2^\ell$ là một danh sách các phương trình $x_i + x_j \in \{ c_{ij}, c'_{ij} \}$, với các ẩn $x_i$ và các hằng số $c_{ij} \ne c'_{ij}$ trong $\mathbb{F}_2^\ell$. Giá trị của thể hiện là tỉ lệ lớn nhất của các phương trình mà một phép gán thỏa mãn. Một thuật toán $(\alpha, \beta)$-xấp xỉ cho ra, trên mỗi thể hiện có giá trị ít nhất $\beta$, một phép gán thỏa mãn ít nhất tỉ lệ $\alpha$ các phương trình.

::: theorem thm:mjst-two-to-two (Định lý về trò chơi hai đối hai) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Với mọi $\varepsilon > 0$, có một $\ell$ sao cho việc $(\varepsilon, 1 - \varepsilon)$-xấp xỉ các trò chơi hai đối hai trên $\mathbb{F}_2^\ell$ là NP-khó.
:::

Định lý này chỉ được phát biểu, không được chứng minh ở đây. Khot, Minzer và Safra hoàn thành chứng minh của định lý, sau công trình chung với Dinur và Kindler [@khotminzersafra2023]. Bước cuối của chứng minh là một định lý về tính nở của các tập trong đồ thị Grassmann. Ta theo bài tổng quan của Khot [@khot2019]. Các thể hiện tốt của định lý có giá trị $1 - \varepsilon$, không phải $1$. Ta tách mỗi phương trình thành hai ràng buộc $x_i + x_j = c_{ij}$ và $x_i + x_j = c'_{ij}$ của trò chơi duy nhất với $2^\ell$ nhãn. Một phép gán thỏa mãn một trong hai ràng buộc, và không bao giờ thỏa mãn cả hai, khi và chỉ khi nó thỏa mãn phương trình cũ. Vậy việc $(\frac{\varepsilon}{2}, \frac{1}{2} - \frac{\varepsilon}{2})$-xấp xỉ các trò chơi duy nhất là NP-khó, còn giả thuyết đòi hỏi $1 - \delta$ thay cho $\frac{1}{2} - \delta$.

Nguyên lý bất biến của Mossel, O'Donnell và Oleszkiewicz đúng trên nhiều không gian xác suất tích, không chỉ trên hình lập phương [@mosselodonnelloleszkiewicz2010]. Mossel và Neeman chứng minh rằng một tập có độ ổn định gần bằng độ ổn định của một nửa không gian thì gần với một nửa không gian [@mosselneeman2015]. De, Mossel và Neeman chứng minh định lý Borell và định lý “hàm đa số là ổn định nhất” bằng quy nạp trên hình lập phương, và họ không dùng nguyên lý bất biến [@demosselneeman2013]. O'Donnell nhận xét rằng đối với định lý thứ hai, một số khía cạnh của chứng minh cũ vẫn còn [@odonnell2014, Section 11.4].

## Đi tiếp từ đây

Chương này khép lại cuốn sách. Ba cuốn sách khác đi tiếp từ đây. P8 Xác suất nhiều chiều phát biểu, không chứng minh, bất đẳng thức đẳng chu của không gian Gauss ở dạng $\gamma_n(A_t) \ge \Phi(\Phi^{-1}(a) + t)$ với mọi $t > 0$, mạnh hơn dạng giới hạn của mục này. P8 chứng minh sự tập trung của các hàm Lipschitz của một vectơ Gauss bằng phép quay hai bản sao độc lập, ý tưởng của @lem:mjst-path. D24 Độ phức tạp mạch và chứng minh và D25 Chứng minh kiểm tra được theo xác suất chưa có chương nào vào lúc cuốn sách này được viết. Trang “Đi tiếp từ đây” cho biết D24 và D25 dùng những gì của cuốn sách này.

Cuốn sách bắt đầu với các hàm trên hình lập phương và các khai triển Walsh của chúng. Cuốn sách kết thúc với một định lý trên hình lập phương mà cuốn sách chứng minh qua không gian Gauss, và các hệ quả của định lý nói về các cuộc bỏ phiếu, các lát cắt và các mặt. Câu hỏi của @sec:mjst-opening đã có câu trả lời. Trong giới hạn, không quy tắc cân bằng nào ổn định hơn hàm đa số, sai khác một sai số dần tới $0$ cùng với độ ảnh hưởng lớn nhất.
