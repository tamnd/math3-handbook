---
title: "Cận yếu"
source: content/N11-elliptic-equations/07-lp-estimates/03-ecz-weak-bound.md
source_hash: "b400aa03"
translator: agent
reviewed_by: ""
---

## Toán tử

Cố định $i$ và $j$. Gọi $T$ là ánh xạ đưa $f$ tới $\partial_{ij} u$, trong đó $-\Delta u = f$. Biến đổi Fourier cho điều này một nghĩa chính xác. Theo @prop:fpde-laplacian-multiplier, phương trình là $4\pi^2 |\xi|^2 \hat u = \hat f$, và $\partial_{ij} u$ có biến đổi Fourier $-4\pi^2 \xi_i \xi_j \hat u$. Vậy gọi $T$ là toán tử trên $L^2(\mathbb{R}^n)$ với [[fourier-multiplier|nhân tử]]
$$ m(\xi) = -\frac{\xi_i \xi_j}{|\xi|^2} , \qquad \widehat{Tf} = m \hat f . $$ {#eq:ecz-multiplier}
Trong không gian, tại các điểm ở ngoài giá của $f$, cũng toán tử này là một tích phân với nhân $K = \partial_{ij} \Phi$. Với $x \ne 0$,
$$ K(x) = \frac{1}{n \omega_n} \Big( \frac{n x_i x_j}{|x|^{n+2}} - \frac{\delta_{ij}}{|x|^n} \Big) , \qquad |\nabla K(x)| \le \frac{C}{|x|^{n+1}} , $$ {#eq:ecz-kernel}
trong đó $\omega_n = |B_1|$. Nhân có độ lớn $|x|^{-n}$ và không khả tích, cả tại $0$ lẫn ở vô cực. Các dấu của nó cân bằng trên mỗi mặt cầu, như @fig:ecz-kernel cho thấy.

::: figure fig:ecz-kernel {fig=n11-ecz-kernel width=0.62}
Nhân $\partial_{12} \Phi = \frac{xy}{\pi r^4}$ trong mặt phẳng, dương trong hai góc phần tư (các đường mức nét liền) và âm trong hai góc phần tư kia (nét đứt). Tích phân trên mỗi đường tròn bằng $0$. Tích phân của giá trị tuyệt đối trên mỗi vành $\rho < r < 2\rho$ là $\frac{2}{\pi} \log 2$ với mọi $\rho$.
:::

::: proposition prop:ecz-operator (Toán tử trên $L^2$)
1. $\lVert Tf \rVert_2 \le \lVert f \rVert_2$ và $\int (Tf) g \, dx = \int f \, (Tg) \, dx$ với các hàm thực $f, g \in L^2(\mathbb{R}^n)$, và $Tf$ là hàm thực.
2. $\partial_{ij} u = -T(\Delta u)$ với $u \in C_c^\infty(\mathbb{R}^n)$. Nếu $f$ thuộc lớp $C^1$ với giá compact và $u$ là thế vị Newton của $f$, thì $Tf = \partial_{ij} u$.
3. Cho $f \in L^2(\mathbb{R}^n)$ bằng $0$ trên một tập mở $W$. Khi đó với hầu hết mọi $x \in W$,
$$ Tf(x) = \int_{\mathbb{R}^n} K(x - y) \, f(y) \, dy . $$ {#eq:ecz-off-support}
:::

::: proof
*Phần 1.* Ta có $|m| \le 1$, và $m$ là hàm thực và chẵn. Bây giờ dùng định lý Plancherel (@thm:plch-plancherel).

*Phần 2.* Với $u \in C_c^\infty$, lấy biến đổi Fourier của hai vế. Bây giờ cho $f$ thuộc lớp $C^1$ với giá compact. Theo @thm:pgn-newtonian, $u$ thuộc lớp $C^2$ với $-\Delta u = f$. Ngoài giá của $f$ ta có thể lấy đạo hàm dưới dấu tích phân, nên $V = \partial_{ij} u$ liên tục với $|V(x)| \le C|x|^{-n}$ khi $|x|$ lớn. Vậy $V \in L^2$. Với $\varphi \in C_c^\infty$,
$$ \int V \, \Delta \varphi \, dx = \int \Delta u \, \partial_{ij} \varphi \, dx = -\int f \, \partial_{ij} \varphi \, dx = \int (Tf) \, \Delta \varphi \, dx . $$
Bước cuối là định lý Plancherel: $m \hat f$ nhân với $-4\pi^2|\xi|^2 \, \overline{\hat\varphi}$ bằng $\hat f$ nhân với $4\pi^2 \xi_i \xi_j \, \overline{\hat\varphi}$. Vậy $h = V - Tf$ thuộc $L^2$ và điều hòa theo bổ đề Weyl (@thm:plp-weyl). Theo tính chất giá trị trung bình và bất đẳng thức Hölder, $|h(x)| \le |B_r|^{-1/2} \lVert h \rVert_2$ với mọi $r$. Do đó $h = 0$.

*Phần 3.* Chỉ cần xét một hình cầu $B_\rho(x_0)$ với $B_{3\rho}(x_0) \subset W$. Lấy $f_k$ thuộc lớp $C^1$ với giá compact, $f_k = 0$ trên $B_{2\rho}(x_0)$ và $f_k \to f$ trong $L^2$. Với $f_k$, công thức đúng theo phần 2, khi lấy các đạo hàm dưới dấu tích phân. Vì $K$ thuộc $L^2$ ngoài $B_\rho$, các tích phân hội tụ đều trên $B_\rho(x_0)$. Các vế trái hội tụ trong $L^2$.
:::

## Một hàm có trung bình bằng không

Cho $b$ là một hàm trên một hình lập phương $Q$ có tâm $y_Q$ và cạnh $s$, và cho $\int_Q b \, dx = 0$. Ở xa $Q$, tích phân $Tb(x)$ lấy tổng các giá trị của $b$ với trọng số $K(x - y)$, và trọng số này gần như không đổi với $y \in Q$. Một hằng số không đóng góp gì. Vậy chỉ có độ thay đổi của $K$ là đáng kể, và độ thay đổi này nhỏ hơn $K$ một thừa số $\frac{s}{|x - y_Q|}$ (@fig:ecz-cancellation). Điều này đủ để $Tb$ khả tích ở vô cực.

::: lemma lem:ecz-cancellation (Sự giảm nhờ triệt tiêu)
Cho $b \in L^2(\mathbb{R}^n)$ bằng $0$ ngoài hình lập phương $Q$ có tâm $y_Q$ và cạnh $s$, và cho $\int b \, dx = 0$. Gọi $B$ là hình cầu quanh $y_Q$ với bán kính $s\sqrt n$. Khi đó
$$ \int_{\mathbb{R}^n \setminus B} |Tb| \, dx \le C \, \lVert b \rVert_1 , $$ {#eq:ecz-cancellation}
trong đó $C$ chỉ phụ thuộc vào $n$.
:::

::: proof
Với $y \in Q$ ta có $|y - y_Q| \le \frac12 s \sqrt n$. Cho $x \notin B$. Khi đó mỗi điểm của đoạn thẳng từ $x - y$ tới $x - y_Q$ có chuẩn ít nhất là $\frac12 |x - y_Q|$. Với @eq:ecz-kernel,
$$ |K(x - y) - K(x - y_Q)| \le \frac{C \, |y - y_Q|}{|x - y_Q|^{n+1}} \le \frac{C s}{|x - y_Q|^{n+1}} . $$ {#eq:ecz-kernel-difference}
Theo @eq:ecz-off-support và $\int b \, dx = 0$, ta có $Tb(x) = \int_Q \big( K(x - y) - K(x - y_Q) \big) b(y) \, dy$ với hầu hết mọi $x \notin B$. Vậy
$$ \int_{\mathbb{R}^n \setminus B} |Tb| \, dx \le \lVert b \rVert_1 \int_{|z| > s\sqrt n} \frac{Cs}{|z|^{n+1}} \, dz = C \, n \omega_n \, \frac{s}{s \sqrt n} \, \lVert b \rVert_1 . $$
:::

::: figure fig:ecz-cancellation {fig=n11-ecz-cancellation width=0.9}
$T b$ trong mặt phẳng, với $T = T_{12}$ và hai hàm $b$ trên hình vuông đơn vị, dọc theo tia có hướng $(1, 1)$, với cả hai trục theo thang lôgarit. Với hàm chỉ thị (nét đứt), $|Tb|$ giảm như $r^{-2}$, và hàm này không khả tích. Với một hàm có trung bình $0$ (nét liền), nó giảm như $r^{-3}$ hoặc nhanh hơn.
:::

## Định lý

::: theorem thm:ecz-weak-bound (Cận yếu)
Tồn tại một hằng số $C$ chỉ phụ thuộc vào $n$ với
$$ \big| \{ x : |Tf(x)| > t \} \big| \le \frac{C}{t} \, \lVert f \rVert_1 \qquad \text{với mọi } f \in L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n) , \ t > 0 . $$ {#eq:ecz-weak-bound}
:::

::: proof
Gọi $Q_k$ là các hình lập phương dừng của $f$ ở mức $t$, và lấy $f = g + b$ như trong @lem:ecz-stopping-cubes. Ở nơi mà $|Tf| > t$, một trong hai đại lượng $|Tg|$ và $|Tb|$ lớn hơn $\frac t2$.

*Phần tốt.* Theo bất đẳng thức Markov, phần 1 của @prop:ecz-operator và @eq:ecz-good-l2,
$$ \big| \{ |Tg| > \tfrac t2 \} \big| \le \frac{4}{t^2} \lVert Tg \rVert_2^2 \le \frac{4}{t^2} \lVert g \rVert_2^2 \le \frac{2^{n+2}}{t} \lVert f \rVert_1 . $$

*Phần xấu.* Đặt $b_k = b$ trên $Q_k$ và $b_k = 0$ ở nơi khác. Gọi $B_k$ là hình cầu mà @lem:ecz-cancellation cho ứng với $Q_k$, và đặt $E = \bigcup_k B_k$. Theo @eq:ecz-stop-volume,
$$ |E| \le \sum_k |B_k| = \omega_n n^{n/2} \sum_k |Q_k| \le \frac Ct \lVert f \rVert_1 . $$
Ngoài $E$ ta lấy tích phân. Vì $b \in L^2$ và các $b_k$ chỉ khác $0$ trên những tập rời nhau, $\sum_k b_k = b$ trong $L^2$. Vậy $\sum_k T b_k = Tb$ trong $L^2$, và $|Tb| \le \sum_k |T b_k|$ hầu khắp nơi. Theo @eq:ecz-cancellation,
$$ \int_{\mathbb{R}^n \setminus E} |Tb| \, dx \le \sum_k \int_{\mathbb{R}^n \setminus B_k} |T b_k| \, dx \le C \sum_k \lVert b_k \rVert_1 = C \lVert b \rVert_1 \le 2C \lVert f \rVert_1 . $$
Theo bất đẳng thức Markov, tập các điểm ngoài $E$ mà tại đó $|Tb| > \frac t2$ có độ đo không vượt quá $\frac{4C}{t} \lVert f \rVert_1$.
:::

Chứng minh dùng ba sự kiện về $T$: cận trong $L^2$, công thức @eq:ecz-off-support ở ngoài giá, và ước lượng @eq:ecz-kernel-difference. Nó không dùng công thức của $K$. Vậy nó dùng được cho mọi toán tử có ba tính chất này.

::: check chk:ecz-weak-bound
1. Hãy kiểm tra @eq:ecz-kernel với $n = 2$, $i = 1$, $j = 2$.
2. Hãy tính $\{ x : |K(x)| > t \}$ với $K = \frac{xy}{\pi r^4}$, sai khác một thừa số hằng, và so sánh độ đo của tập này với @eq:ecz-weak-bound.
3. Trong chứng minh, điều kiện $b$ có trung bình $0$ trên từng hình lập phương, chứ không chỉ trên $\mathbb{R}^n$, được dùng ở đâu?
4. Vì sao $\sum_i T_{ii} f = -f$, trong đó $T_{ii}$ là toán tử với $i = j$?
:::
