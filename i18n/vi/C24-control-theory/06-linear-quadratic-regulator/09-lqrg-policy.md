---
title: Học độ lợi
source: content/C24-control-theory/06-linear-quadratic-regulator/09-lqrg-policy.md
source_hash: "a8b0f0a4"
translator: agent
reviewed_by: ""
---

Giả sử bạn không biết $A$ và $B$, nhưng bạn có thể chạy hệ với một độ lợi $K$ và đo chi phí. Bạn có thể cải thiện $K$ bằng các bước xuống dốc, như trong phương pháp hạ gradient, mà không giải phương trình Riccati nào không? Chi phí không phải là một hàm lồi của $K$, và tập các độ lợi làm ổn định không lồi. Dù vậy, phương pháp hạ gradient vẫn tìm được độ lợi tối ưu. Một phương pháp cải thiện độ lợi dọc theo gradient của chi phí của nó là một **phương pháp gradient chính sách**. Mục này chứng minh rằng phương pháp đó hội tụ trong thời gian rời rạc, như Fazel, Ge, Kakade và Mesbahi đã làm năm 2018.

## Chi phí của một độ lợi

Cho $A$, $B$ như trong @sec:lqrg-discrete, với $Q \succ 0$ và $R \succ 0$. Điểm xuất phát $x_0$ là ngẫu nhiên với $\mathbb{E}[x_0 x_0^{\mathsf T}] = \Sigma_0 \succ 0$. Với một độ lợi $K$, đặt $A_K = A + BK$, khi đó $x_k = A_K^k x_0$ và $u_k = K x_k$. Chi phí kỳ vọng là
$$ C(K) = \mathbb{E} \sum_{k=0}^\infty \bigl( x_k^{\mathsf T} Q x_k + u_k^{\mathsf T} R u_k \bigr) = \sum_{k=0}^\infty \operatorname{tr} \bigl( (Q + K^{\mathsf T} R K) A_K^k \Sigma_0 (A_K^{\mathsf T})^k \bigr) \in [0, \infty] . $$ {#eq:lqrg-policy-cost}
Đẳng thức thứ hai cũng đúng khi chi phí bằng $+\infty$: các số hạng của tổng lớn hơn hoặc bằng $0$, nên theo định lý hội tụ đơn điệu ta có thể đổi chỗ kỳ vọng và tổng. Cho $\mathcal{S}$ là tập các độ lợi $K$ mà mọi trị riêng của $A_K$ nằm trong hình tròn đơn vị mở. Ta giả thiết $\mathcal{S}$ khác rỗng. Với $K \in \mathcal{S}$, @lem:lqrg-stein cho hai ma trận
$$ P_K = \sum_{k=0}^\infty (A_K^{\mathsf T})^k (Q + K^{\mathsf T} R K) A_K^k , \qquad \Sigma_K = \sum_{k=0}^\infty A_K^k \Sigma_0 (A_K^{\mathsf T})^k , $$
là nghiệm của $P_K = A_K^{\mathsf T} P_K A_K + Q + K^{\mathsf T} R K$ và $\Sigma_K = A_K \Sigma_K A_K^{\mathsf T} + \Sigma_0$. Khi đó $C(K) = \operatorname{tr}(P_K \Sigma_0) = \operatorname{tr}((Q + K^{\mathsf T} R K) \Sigma_K)$. Ta cũng đặt $M_K = R + B^{\mathsf T} P_K B$ và
$$ E_K = M_K K + B^{\mathsf T} P_K A . $$

Trước hết là bốn kết quả về $C$.

1. $C(K) < \infty$ khi và chỉ khi $K \in \mathcal{S}$. Thật vậy, mỗi số hạng của @eq:lqrg-policy-cost lớn hơn hoặc bằng $\sigma_{\min}(Q) \, \sigma_{\min}(\Sigma_0) \, \|A_K^k\|_F^2$. Nếu tổng hữu hạn thì $A_K^k \to 0$. Nếu $A_K v = \lambda v$ với $v \ne 0$ thì $\lambda^k v = A_K^k v \to 0$, nên $|\lambda| < 1$ và $K \in \mathcal{S}$. Ngược lại, với $K \in \mathcal{S}$ chuỗi hội tụ theo @lem:lqrg-stein.
2. Tập $\mathcal{S}$ mở. Cho $K \in \mathcal{S}$ và $X = \sum_k (A_K^{\mathsf T})^k A_K^k$, nên $A_K^{\mathsf T} X A_K = X - I$ và $X \succeq I$. Với $K'$ gần $K$, $A_{K'}^{\mathsf T} X A_{K'} \preceq X - \frac12 I \preceq (1 - \frac{1}{2\|X\|}) X$. Nếu $A_{K'} v = \lambda v$ với $v \ne 0$ thì $|\lambda|^2 v^* X v \le (1 - \frac{1}{2\|X\|}) v^* X v$, nên $|\lambda| < 1$.
3. Trên $\mathcal{S}$, hàm $C$ là một hàm hữu tỉ của các phần tử của $K$ không có cực điểm, nên nó khả vi vô hạn lần. Thật vậy, $\Sigma_K$ là nghiệm của một hệ tuyến tính mà ma trận của nó có các phần tử là đa thức theo $K$, và hệ có đúng một nghiệm. Theo quy tắc Cramer, các phần tử của nghiệm là thương của các đa thức.
4. Theo @thm:lqrg-discrete, với điều kiện (b) đúng vì $Q \succ 0$, độ lợi $K^* = K_P$ nằm trong $\mathcal{S}$, và $P_{K^*} = P$. Với mỗi điểm xuất phát, chi phí của mỗi độ lợi lớn hơn hoặc bằng $x_0^{\mathsf T} P x_0$. Lấy kỳ vọng, điều này được phép vì cả hai chi phí đều lớn hơn hoặc bằng $0$, ta có $C(K) \ge \operatorname{tr}(P \Sigma_0) = C(K^*) = C^*$.

::: example ex:lqrg-nonconvex (Tập các độ lợi làm ổn định không lồi)
Cho $A = 0$, $B = I_2$ và $Q = R = \Sigma_0 = I_2$. Các độ lợi $K_1 = \begin{bmatrix} 0 & a \\ 0 & 0 \end{bmatrix}$ và $K_2 = \begin{bmatrix} 0 & 0 \\ a & 0 \end{bmatrix}$ có $A_K^2 = 0$, nên chúng nằm trong $\mathcal{S}$, và $C(K_1) = C(K_2) = 2(1 + a^2)$. Trung bình của chúng $\begin{bmatrix} 0 & a/2 \\ a/2 & 0 \end{bmatrix}$ có các trị riêng $\pm a/2$. Với $a \ge 2$, nó không nằm trong $\mathcal{S}$, và chi phí của nó là vô hạn. Trên mặt phẳng các độ lợi $\begin{bmatrix} 0 & s \\ t & 0 \end{bmatrix}$ ta có $A_K^2 = st \, I$, nên độ lợi nằm trong $\mathcal{S}$ khi và chỉ khi $|st| < 1$. Cộng các số hạng chẵn và các số hạng lẻ của @eq:lqrg-policy-cost cho
$$ C = \frac{2 (1 + s^2)(1 + t^2)}{1 - s^2 t^2} . $$
Với $a = 2$, hai độ lợi có chi phí $10$, và với $a = 3$ chúng có chi phí $20$. @fig:lqrg-nonconvex cho thấy mặt phẳng này.
:::

::: figure fig:lqrg-nonconvex {fig=c24-lqrg-nonconvex width=0.6}
Mặt phẳng các độ lợi $\begin{bmatrix} 0 & s \\ t & 0 \end{bmatrix}$ với $A = 0$, $B = I_2$ và $Q = R = \Sigma_0 = I_2$. Các độ lợi làm ổn định lấp đầy miền $|st| < 1$ nằm giữa bốn nhánh của các hypebol $st = \pm 1$. Các đường cong là các đường mức $C = 3, 5, 10, 20$. Hai chấm tại $(2, 0)$ và $(0, 2)$ là các độ lợi làm ổn định có chi phí $10$; trung điểm $(1, 1)$ của chúng, đánh dấu bằng vòng tròn, nằm trên biên.
:::

## Gradient

::: theorem thm:lqrg-gradient (Gradient và tính trội của gradient) {lean="none: Mathlib chưa có các hệ điều khiển"}
Cho $K, K' \in \mathcal{S}$ và $D = K' - K$.

1. $C(K') - C(K) = \operatorname{tr} \bigl( (D^{\mathsf T} E_K + E_K^{\mathsf T} D + D^{\mathsf T} M_K D) \Sigma_{K'} \bigr)$.
2. Gradient của $C$ theo tích trong $\langle X, Y \rangle = \operatorname{tr}(X^{\mathsf T} Y)$ là $\nabla C(K) = 2 E_K \Sigma_K$.
3. $C(K) - C^* \le \dfrac{\|\Sigma_{K^*}\|}{4 \, \sigma_{\min}(\Sigma_0)^2 \, \sigma_{\min}(R)} \, \|\nabla C(K)\|_F^2$.
4. $C(K) - C^* \ge \sigma_{\min}(R) \, \sigma_{\min}(\Sigma_0) \, \|K - K^*\|_F^2$.
:::

::: proof
Phần 1. Đặt $Y = Q + K'^{\mathsf T} R K' + A_{K'}^{\mathsf T} P_K A_{K'} - P_K$. Trừ $P_K$ khỏi cả hai vế của phương trình cho $P_{K'}$: $P_{K'} - P_K = A_{K'}^{\mathsf T} (P_{K'} - P_K) A_{K'} + Y$. Theo @lem:lqrg-stein, $P_{K'} - P_K = \sum_k (A_{K'}^{\mathsf T})^k Y A_{K'}^k$, nên $C(K') - C(K) = \operatorname{tr}(Y \Sigma_{K'})$. Thay $K' = K + D$, $A_{K'} = A_K + BD$ và $P_K = Q + K^{\mathsf T} R K + A_K^{\mathsf T} P_K A_K$ vào $Y$. Các số hạng không chứa $D$ triệt tiêu nhau, và
$$ Y = D^{\mathsf T} (R K + B^{\mathsf T} P_K A_K) + (R K + B^{\mathsf T} P_K A_K)^{\mathsf T} D + D^{\mathsf T} (R + B^{\mathsf T} P_K B) D . $$
Ở đây $R K + B^{\mathsf T} P_K A_K = M_K K + B^{\mathsf T} P_K A = E_K$.

Phần 2. Vì $\mathcal{S}$ mở nên $K + D \in \mathcal{S}$ với $D$ nhỏ, và $\Sigma_{K + D} \to \Sigma_K$ theo kết quả 3. Vì $\Sigma$ đối xứng nên $\operatorname{tr}(E_K^{\mathsf T} D \Sigma) = \operatorname{tr}(D^{\mathsf T} E_K \Sigma)$. Vậy phần 1 cho $C(K + D) - C(K) = 2 \operatorname{tr}(D^{\mathsf T} E_K \Sigma_K) + o(\|D\|)$.

Phần 3. Áp dụng phần 1 với $K' = K^*$, nên $D = K^* - K$, và đưa về bình phương đủ:
$$ D^{\mathsf T} E_K + E_K^{\mathsf T} D + D^{\mathsf T} M_K D = (D + M_K^{-1} E_K)^{\mathsf T} M_K (D + M_K^{-1} E_K) - E_K^{\mathsf T} M_K^{-1} E_K \succeq -E_K^{\mathsf T} M_K^{-1} E_K . $$
Với $U, W \succeq 0$ ta có $\operatorname{tr}(U W) \ge 0$ và $\operatorname{tr}(U W) \le \|W\| \operatorname{tr} U$. Cùng với $M_K \succeq R$, điều này cho
$$ C(K) - C^* \le \operatorname{tr}(E_K^{\mathsf T} M_K^{-1} E_K \Sigma_{K^*}) \le \frac{\|\Sigma_{K^*}\|}{\sigma_{\min}(R)} \, \|E_K\|_F^2 . $$
Cuối cùng $\Sigma_K \succeq \Sigma_0$, nên $\|\nabla C(K)\|_F^2 = 4 \operatorname{tr}(E_K \Sigma_K^2 E_K^{\mathsf T}) \ge 4 \sigma_{\min}(\Sigma_0)^2 \|E_K\|_F^2$.

Phần 4. Vì $P_{K^*} = P$ và $K^* = -M_P^{-1} B^{\mathsf T} P A$ nên $E_{K^*} = -B^{\mathsf T} P A + B^{\mathsf T} P A = 0$. Phần 1 với vai trò của $K$ và $K^*$ đổi cho nhau cho $C(K) - C^* = \operatorname{tr}(D^{\mathsf T} M_{K^*} D \Sigma_K)$ với $D = K - K^*$. Dùng $M_{K^*} \succeq R$ và $\Sigma_K \succeq \Sigma_0$.
:::

Phần 3 là một [[polyak-lojasiewicz-inequality|bất đẳng thức Polyak-Łojasiewicz]]: ở nơi gradient nhỏ, chi phí gần giá trị nhỏ nhất của nó. Một hàm không lồi có thể có tính chất này, và đó là điều mà các phương pháp gradient cần.

## Dòng gradient và phương pháp hạ gradient

::: theorem thm:lqrg-policy (Phương pháp gradient chính sách hội tụ) {lean="none: Mathlib chưa có các hệ điều khiển"}
Cho $K_0 \in \mathcal{S}$ và $\gamma = 4 \, \sigma_{\min}(\Sigma_0)^2 \, \sigma_{\min}(R) / \|\Sigma_{K^*}\|$.

1. Với mỗi $c$, tập $\mathcal{L}_c = \{ K \in \mathcal{S} : C(K) \le c \}$ là tập compact.
2. Dòng gradient $\frac{d}{dt} K(t) = -\nabla C(K(t))$ với $K(0) = K_0$ có một nghiệm trên $[0, \infty)$ nằm trong $\mathcal{S}$, và $C(K(t)) - C^* \le e^{-\gamma t} (C(K_0) - C^*)$.
3. Có $\bar\eta > 0$, phụ thuộc vào dữ liệu và vào $C(K_0)$, sao cho với mỗi $\eta \in (0, \bar\eta]$ các bước $K_{j+1} = K_j - \eta \nabla C(K_j)$ nằm trong $\mathcal{S}$, và $C(K_j) - C^* \le (1 - \eta\gamma/2)^j (C(K_0) - C^*)$.

Ở các phần 2 và 3, các độ lợi hội tụ tới $K^*$, theo phần 4 của @thm:lqrg-gradient.
:::

Hướng chứng minh có bốn ý.

- Số hạng đầu tiên của @eq:lqrg-policy-cost chặn $\|K\|_F$ trên $\mathcal{L}_c$, và các tổng riêng chỉ ra rằng $\mathcal{L}_c$ đóng.
- Chi phí giảm dọc theo dòng, nên dòng nằm trong tập compact $\mathcal{L}_{C(K_0)}$ và không thể kết thúc trong thời gian hữu hạn.
- Dọc theo dòng, @thm:lqrg-gradient (3) biến $\frac{d}{dt} C = -\|\nabla C\|_F^2$ thành một sự giảm theo hàm mũ.
- Một bước nhỏ nằm trong một lân cận compact của $\mathcal{L}_{C(K_0)}$ bên trong $\mathcal{S}$, nơi đạo hàm cấp hai của $C$ bị chặn, và mỗi bước giữ được một phần cố định của lượng giảm.

::: proof
Phần 1. Số hạng với $k = 0$ của @eq:lqrg-policy-cost cho $C(K) \ge \operatorname{tr}(K^{\mathsf T} R K \Sigma_0) \ge \sigma_{\min}(R) \, \sigma_{\min}(\Sigma_0) \|K\|_F^2$, nên $\mathcal{L}_c$ bị chặn. Cho $K_i \in \mathcal{L}_c$ hội tụ tới $K$. Tổng riêng $C_N$ của $N$ số hạng đầu tiên của @eq:lqrg-policy-cost là một đa thức theo $K$, và $C_N(K_i) \le C(K_i) \le c$. Vậy $C_N(K) \le c$ với mọi $N$, do đó $C(K) \le c$, và theo kết quả 1, $K \in \mathcal{S}$. Vậy $\mathcal{L}_c$ đóng.

Phần 2. Theo kết quả 3, $\nabla C$ khả vi liên tục trên tập mở $\mathcal{S}$, nên theo @prop:exu-c1-lipschitz nó Lipschitz địa phương. Theo @thm:exu-maximal, có một nghiệm cực đại trên $[0, \omega_+)$. Dọc theo nghiệm đó, $\frac{d}{dt} C(K(t)) = -\|\nabla C(K(t))\|_F^2 \le 0$, nên $K(t) \in \mathcal{L}_{C(K_0)}$. Nếu $\omega_+ < \infty$ thì tập compact $[0, \omega_+] \times \mathcal{L}_{C(K_0)}$ sẽ chứa $(t, K(t))$ với mọi $t$, mâu thuẫn với @thm:exu-blowup. Vậy $\omega_+ = \infty$. Theo @thm:lqrg-gradient (3), $\frac{d}{dt} (C - C^*) \le -\gamma (C - C^*)$. Vậy $e^{\gamma t} (C(K(t)) - C^*)$ không tăng, và đó là điều cần chứng minh.

Phần 3. Đặt $\mathcal{L} = \mathcal{L}_{C(K_0)}$. Tập compact $\mathcal{L}$ và phần bù đóng của $\mathcal{S}$ rời nhau, nên khoảng cách giữa chúng là một số $\delta > 0$; nếu $\mathcal{S}$ là toàn bộ không gian thì lấy $\delta = 1$. Tập $\mathcal{L}'$ gồm các điểm có khoảng cách tới $\mathcal{L}$ nhỏ hơn hoặc bằng $\delta/2$ là tập compact và nằm trong $\mathcal{S}$. Theo kết quả 3, có một cận $g \ge 1$ cho $\|\nabla C\|_F$ trên $\mathcal{L}'$ và một cận $\ell \ge 1$ cho chuẩn của đạo hàm cấp hai của $C$ trên $\mathcal{L}'$. Đặt $\bar\eta = \min(\delta / (2g), 1/\ell)$, và cho $0 < \eta \le \bar\eta$.

Cho $K \in \mathcal{L}$, $V = \nabla C(K)$ và $K_s = K - s \eta V$ với $s \in [0, 1]$. Khi đó $\|K_s - K\|_F \le \eta g \le \delta/2$, nên đoạn thẳng này nằm trong $\mathcal{L}'$. Dọc theo đoạn thẳng đó, $\|\nabla C(K_s) - V\|_F \le \ell s \eta \|V\|_F$. Vậy
$$ C(K_1) - C(K) = -\eta \int_0^1 \langle \nabla C(K_s), V \rangle \, ds \le -\eta \|V\|_F^2 + \frac{\ell \eta^2}{2} \|V\|_F^2 \le -\frac{\eta}{2} \|V\|_F^2 , $$
vì $\ell \eta \le 1$. Do đó $K_1 \in \mathcal{L}$, và theo @thm:lqrg-gradient (3), $C(K_1) - C^* \le (1 - \eta\gamma/2)(C(K) - C^*)$. Quy nạp theo $j$ cho điều cần chứng minh.
:::

Fazel, Ge, Kakade và Mesbahi đã chứng minh phần 3 với một độ dài bước tường minh, là đa thức theo dữ liệu và theo $C(K_0)$ [@fazel2018]. Họ cũng xét các gradient được ước lượng từ các lần chạy với một điểm xuất phát ngẫu nhiên bị chặn. Khi số lần chạy và độ dài của chúng là đa thức theo dữ liệu và theo $1/\varepsilon$, độ lợi đạt tới một chi phí cách $C^*$ không quá $\varepsilon$ với xác suất cao (Định lý 9 của bản arXiv). Ta phát biểu kết quả này mà không chứng minh. Mohammadi, Zare, Soltanolkotabi và Jovanović đã chứng minh cùng loại kết quả cho thời gian liên tục [@mohammadi2022].

::: example ex:lqrg-descent-scalar (Phương pháp hạ gradient cho một biến trạng thái)
Lấy $a = 2$, $b = 1$ và $q = r = \sigma_0 = 1$, như trong @ex:lqrg-discrete-scalar. Khi đó $\mathcal{S} = (-3, -1)$, và theo @lem:lqrg-stein
$$ C(k) = \frac{1 + k^2}{1 - (2 + k)^2} , \qquad C^* = 2 + \sqrt5 \text{ tại } k^* = -\frac{1 + \sqrt5}{2} . $$
Với $m = 2 + k \in (-1, 1)$ ta có $C = -1 + \frac{1}{1 - m} + \frac{5}{1 + m}$, nên ở đây chi phí lồi trên $\mathcal{S}$, và @ex:lqrg-nonconvex dùng hai biến trạng thái. Ví dụ này cho thấy ảnh hưởng của độ dài bước. Tại điểm xuất phát, $C(-2.5) = 29/3$ và $C'(-2.5) = -19.5556$. Với $\eta = 0.05$ từ $k_0 = -2.5$, các sai số $C(k_j) - C^*$ với $j = 0, 1, \dots, 5$ là $5.431$, $0.06228$, $0.004566$, $5.917 \cdot 10^{-4}$, $8.438 \cdot 10^{-5}$ và $1.241 \cdot 10^{-5}$, và với $j = 11$ sai số là $1.383 \cdot 10^{-10}$. Mỗi bước chia sai số cho khoảng $6.7$. Với $\eta = 0.1$, bước đầu tiên đi tới $k_1 = -0.544$, nằm ngoài $\mathcal{S}$, nơi chi phí là vô hạn. Vậy độ dài bước phải nhỏ, như phần 3 nói. @fig:lqrg-descent cho thấy các sai số.
:::

::: figure fig:lqrg-descent {fig=c24-lqrg-descent width=0.7}
Phương pháp hạ gradient cho $x_{k+1} = 2 x_k + u_k$ với $q = r = \sigma_0 = 1$ từ $k_0 = -2.5$. Sai số $C(k_j) - C^*$ theo thang lôgarit với các độ dài bước $\eta = 0.01$, $0.02$ và $0.05$. Sau các bước đầu tiên, mỗi đường là một đường thẳng, như tốc độ tuyến tính của @thm:lqrg-policy dự đoán.
:::

Gói Go của chương này tính $P_K$ và $\Sigma_K$ bằng hai phương trình Stein, rồi tính gradient $2 E_K \Sigma_K$. Phép thử của gói so sánh gradient với các tỉ sai phân và lặp lại các số của @ex:lqrg-descent-scalar.

```go file=examples/C24/lqr/lqr.go region=gradient
// Policy holds the cost C(K) of Section 6.9 and the matrices behind it.
type Policy struct {
    Cost  float64       // C(K) = tr(P_K Sigma0)
    P     linsys.Matrix // P_K = sum_k (A_K^T)^k (Q + K^T R K) A_K^k
    Sigma linsys.Matrix // Sigma_K = sum_k A_K^k Sigma0 (A_K^T)^k
    Grad  linsys.Matrix // 2 E_K Sigma_K
}

// Evaluate returns the cost, the two Stein solutions and the gradient for a
// gain K with A + B K stable in discrete time.
func Evaluate(a, b, q, r, sigma0, k linsys.Matrix) Policy {
    ak := lin(1, a, 1, linsys.Mul(b, k))
    kt, bt := linsys.Transpose(k), linsys.Transpose(b)
    p := Stein(ak, lin(1, q, 1, linsys.Mul(linsys.Mul(kt, r), k)))
    sig := Stein(linsys.Transpose(ak), sigma0)
    mk := lin(1, r, 1, linsys.Mul(linsys.Mul(bt, p), b))
    e := lin(1, linsys.Mul(mk, k), 1, linsys.Mul(linsys.Mul(bt, p), a))
    return Policy{
        Cost:  Trace(linsys.Mul(p, sigma0)),
        P:     p,
        Sigma: sig,
        Grad:  linsys.Scale(2, linsys.Mul(e, sig)),
    }
}

// Descent runs K <- K - eta grad C(K) from K0 and returns the costs
// C(K_0), ..., C(K_steps).
func Descent(a, b, q, r, sigma0, k0 linsys.Matrix, eta float64, steps int) []float64 {
    k := k0
    var costs []float64
    for j := 0; j <= steps; j++ {
        pol := Evaluate(a, b, q, r, sigma0, k)
        costs = append(costs, pol.Cost)
        k = lin(1, k, -eta, pol.Grad)
    }
    return costs
}

```

::: check chk:lqrg-policy
1. Trong @ex:lqrg-nonconvex, tính $C$ tại $s = 0.5$ và $t = 0.8$.
2. Vì sao kết quả 1 cần $Q \succ 0$? Hãy cho một độ lợi có chi phí hữu hạn với $A = 2$, $B = 1$, $Q = 0$, $R = 1$ và $\Sigma_0 = 1$ mà không nằm trong $\mathcal{S}$.
3. Trong phần 2 của @thm:lqrg-policy, vì sao dòng không thể rời khỏi $\mathcal{S}$?
:::
