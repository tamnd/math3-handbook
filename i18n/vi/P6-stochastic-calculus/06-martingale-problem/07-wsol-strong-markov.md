---
title: Tính Markov mạnh
source: content/P6-stochastic-calculus/06-martingale-problem/07-wsol-strong-markov.md
source_hash: "83aace62"
translator: agent
reviewed_by: ""
---

Với một nghiệm mạnh, tính Markov đến từ luồng của các nghiệm (@thm:ssde-markov). Một nghiệm yếu không có luồng, nhưng một bài toán martingale đặt chỉnh có thứ thay thế: sau một thời điểm dừng, quỹ đạo lại giải bài toán martingale, bây giờ xuất phát từ vị trí của nó tại thời điểm đó, và chỉ có một phân phối như vậy. Ta ký hiệu $\theta_\tau X$ là quỹ đạo $t \mapsto X_{\tau + t}$ trên $\{\tau < \infty\}$.

::: theorem thm:wsol-strong-markov (Tính Markov mạnh)
Cho $a$ và $b$ bị chặn trên các tập compact, giả sử bài toán martingale cho $(a, b)$ là đặt chỉnh với các nghiệm $\mathbb{P}_x$, và giả sử $x \mapsto \mathbb{P}_x(A)$ là hàm Borel với mỗi $A \in \mathcal{C}$. Cho $\tau$ là một thời điểm dừng của $(\mathcal{C}_t)$. Khi đó với mọi $A \in \mathcal{C}$,
$$ \mathbb{P}_x ( \tau < \infty, \, \theta_\tau X \in A \mid \mathcal{C}_\tau ) = \mathbb{P}_{X_\tau}(A) \qquad \mathbb{P}_x\text{-hầu chắc chắn trên } \{\tau < \infty\} . $$ {#eq:wsol-strong-markov}
:::

::: proof
Viết $\mathbb{P} = \mathbb{P}_x$. Nếu $\mathbb{P}(\tau < \infty) = 0$ thì không có gì phải chứng minh, nên ta giả sử $\mathbb{P}(\tau < \infty) > 0$ và đặt $\tilde{\mathbb{P}} = \mathbb{P}(\cdot \mid \tau < \infty)$. *Bước 1: phân phối có điều kiện.* Ánh xạ $\theta_\tau X$ từ $\{\tau < \infty\}$ vào $C^d$ đo được, vì mỗi $X_{\tau + t}$ đo được. Không gian $C^d$ là một không gian Ba Lan, nên theo nhận xét sau @thm:cexp-regular-exists, có một hạch $(Q_\omega)$ sao cho, với mỗi $A \in \mathcal{C}$, $Q_\omega(A) = \tilde{\mathbb{P}}(\theta_\tau X \in A \mid \mathcal{C}_\tau)(\omega)$ với $\tilde{\mathbb{P}}$-hầu mọi $\omega$. Vì $\{\tau < \infty\} \in \mathcal{C}_\tau$, điều này có nghĩa là $\mathbb{P}(G \cap \{\tau < \infty, \theta_\tau X \in A\}) = \mathbb{E}[\mathbf{1}_{G \cap \{\tau < \infty\}} Q(A)]$ với $G \in \mathcal{C}_\tau$. Như với mọi quá trình liên tục và thích nghi, $X_\tau$ đo được đối với $\mathcal{C}_\tau$ trên $\{\tau < \infty\}$, nên $Q_\omega(X_0 = X_\tau(\omega)) = 1$ với $\tilde{\mathbb{P}}$-hầu mọi $\omega$.

*Bước 2: một phép thử.* Cố định $f \in C_c^\infty$, $s < t$ và $B \in \mathcal{C}_s$. Vì $f$ có giá compact, $f$ và $\mathcal{L} f$ bị chặn, nên $M^f$ bị chặn trên các tập thời gian bị chặn. Trên quỹ đạo đã dịch, $M^f_t(\theta_\tau X) = M^f_{\tau + t}(X) - M^f_\tau(X)$. Với $r \le s$, thời điểm $\tau + r$ là một thời điểm dừng với $\mathcal{C}_{\tau + r} \subseteq \mathcal{C}_{\tau + s}$, nên $\{\theta_\tau X \in B\} \in \mathcal{C}_{\tau + s}$. Cho $G \in \mathcal{C}_\tau$ và $n \in \mathbb{N}$. Tập $G_n = G \cap \{\tau \le n\}$ thuộc $\mathcal{C}_{\tau \wedge n}$, và trên tập này $\tau = \tau \wedge n$. Định lý dừng tùy chọn (@thm:ctm-optional-stopping), áp dụng cho các thời điểm bị chặn $\tau \wedge n + s \le \tau \wedge n + t$, cho ta
$$ \mathbb{E} \bigl[ \mathbf{1}_{G_n} \mathbf{1}_{\{\theta_\tau X \in B\}} ( M^f_{\tau + t} - M^f_{\tau + s} ) \bigr] = 0 . $$
Khi $n \to \infty$, $G_n$ tăng tới $G \cap \{\tau < \infty\}$; ta cho $n \to \infty$ theo định lý hội tụ bị chặn. Theo Bước 1, điều này có nghĩa là $\mathbb{E}^{\tilde{\mathbb{P}}} [ \mathbf{1}_G \, \mathbb{E}^{Q_\omega} [ \mathbf{1}_B (M^f_t - M^f_s) ] ] = 0$ với mọi $G \in \mathcal{C}_\tau$. Trung bình bên trong đo được đối với $\mathcal{C}_\tau$, nên nó triệt tiêu với $\omega$ ở ngoài một tập $N(f, s, t, B)$ có $\tilde{\mathbb{P}}$-độ đo không.

*Bước 3: đếm được phép thử.* Cho $s < t$ hữu tỉ, và cho $B$ chạy qua π-hệ đếm được gồm các tập $\{X_{r_1} \in U_1, \dots, X_{r_k} \in U_k\}$ với $r_i \le s$ hữu tỉ và các hộp $U_i$ có đỉnh hữu tỉ; π-hệ này sinh ra $\mathcal{C}_s$. Với mỗi $R \in \mathbb{N}$, các hàm trong $C_c^\infty$ có giá nằm trong hình cầu bán kính $R$ lập thành một không gian khả li theo chuẩn $\lVert f \rVert_\infty + \lVert \nabla f \rVert_\infty + \lVert \nabla^2 f \rVert_\infty$, nên chúng có một tập con đếm được trù mật $D_R$. Gọi $N$ là hợp của tập có độ đo không ở Bước 1 và các tập có độ đo không $N(f, s, t, B)$ ứng với đếm được lựa chọn này, và cố định $\omega \in \{\tau < \infty\} \setminus N$. Nếu $f_k \in D_R$ dần tới $f$ theo chuẩn này, thì $M^{f_k} \to M^f$ và bị chặn đều trên $[0, t]$, vì $a$ và $b$ bị chặn trên hình cầu. Vậy đẳng thức của Bước 2 đúng dưới $Q_\omega$ với mọi $f \in C_c^\infty$ và mọi $s < t$ hữu tỉ. Các tập $B$ mà đẳng thức này đúng lập thành một λ-hệ, nên theo @thm:salg-pi-lambda, nó đúng với mọi $B \in \mathcal{C}_s$. Với $s < t$ thực, lấy $s_k \downarrow s$ và $t_k \downarrow t$ hữu tỉ; khi đó $\mathcal{C}_s \subseteq \mathcal{C}_{s_k}$, và các quỹ đạo của $M^f$ liên tục và bị chặn. Vậy $M^f$ là một martingale dưới $Q_\omega$, và $Q_\omega$ giải bài toán martingale xuất phát từ $X_\tau(\omega)$.

*Bước 4.* Vì bài toán là đặt chỉnh, $Q_\omega = \mathbb{P}_{X_\tau(\omega)}$ với $\omega \in \{\tau < \infty\} \setminus N$. Hàm $\mathbb{P}_{X_\tau}(A)$ trên $\{\tau < \infty\}$ đo được đối với $\mathcal{C}_\tau$ vì $x \mapsto \mathbb{P}_x(A)$ là hàm Borel, và theo Bước 1, $\mathbb{P}(G \cap \{\tau < \infty, \theta_\tau X \in A\}) = \mathbb{E}[\mathbf{1}_{G \cap \{\tau < \infty\}} \mathbb{P}_{X_\tau}(A)]$ với mọi $G \in \mathcal{C}_\tau$. Điều này chứng minh @eq:wsol-strong-markov.
:::

Với $\tau = s$ và $A = \{X_t \in E\}$, định lý cho tính Markov với hàm chuyển $P_t(x, E) = \mathbb{P}_x(X_t \in E)$. Điều tương tự đúng với các nghiệm yếu của @eq:wsol-sde. Giả sử các nghiệm yếu tồn tại và duy nhất theo phân phối với mọi điểm xuất phát, và giả sử $x \mapsto \mathbb{P}_x(A)$ là hàm Borel. Khi đó, theo dạng tổng quát của phần 3, phân phối của nghiệm sau $\tau$, khi biết quá khứ của $X$ cho tới $\tau$, là phân phối của một nghiệm xuất phát từ $X_\tau$. Điều này đúng với mọi không gian xác suất và mọi chuyển động Brown.

Dưới giả thiết của @thm:wsol-uniqueness, điều kiện Borel tự động được thỏa mãn. Vì $u_f(t, y) = \mathbb{E}_y f(X_t)$ và $C_c^\infty$ trù mật trong không gian các hàm liên tục có giá compact theo chuẩn supremum, $y \mapsto \mathbb{E}_y g(X_t)$ liên tục với mọi $g$ như vậy. Cũng nhờ phép xấp xỉ đều đó, $\mathbb{E}_x[g(X_t) \mid \mathcal{C}_s] = \mathbb{E}_{X_s} g(X_{t - s})$ với mọi $g$ như vậy, nên phép quy nạp chạy trên các hàm liên tục có giá compact. Quy nạp với $g = f_{n-1} \, u_{f_n}(t_n - t_{n-1}, \cdot)$ cho thấy $x \mapsto \mathbb{E}_x \prod_k f_k(X_{t_k})$ liên tục. Các tập $A$ mà $x \mapsto \mathbb{P}_x(A)$ là hàm Borel lập thành một λ-hệ, và các tập trụ lập thành một π-hệ sinh ra $\mathcal{C}$. Trong trường hợp tổng quát, riêng tính đặt chỉnh đã kéo theo ánh xạ này là Borel [@stroockvaradhan1979, Chapter 6], [@karatzasshreve1991, Section 5.4].

@fig:wsol-markov minh họa định lý với phương trình $dX_t = \sigma(X_t) \, dB_t$ có $\sigma(y) = 1 + \min(1, \sqrt{\lvert y \rvert})$ của @ex:wsol-scheme-law. Ở đây $a = \sigma^2$ liên tục, bị chặn và không nhỏ hơn $1$, nên bài toán martingale là đặt chỉnh theo @thm:wsol-stroock-varadhan. Thời điểm $\tau$ mà quỹ đạo đạt tới $1$ lần đầu tiên là một thời điểm dừng theo @prop:ctm-hitting-times. Sau $\tau$, quỹ đạo là một nghiệm xuất phát từ $1$, dù trước đó quỹ đạo như thế nào.

::: figure fig:wsol-markov {fig=p6-wsol-markov width=0.95}
Một quỹ đạo của lược đồ với bước $1/512$ cho $dX_t = \sigma(X_t) \, dB_t$, $\sigma(y) = 1 + \min(1, \sqrt{\lvert y \rvert})$, từ $0$ cho tới thời điểm $\tau$ mà nó đạt tới $1$ lần đầu tiên (nét đậm), và sáu phần nối tiếp từ $(\tau, 1)$ với các số gia mới (nét mảnh). Theo @thm:wsol-strong-markov, nếu bỏ qua sai số của lược đồ, mỗi phần nối tiếp sau khi dịch đi $\tau$ là một mẫu của $\mathbb{P}_1$.
:::

::: check chk:wsol-strong-markov
1. Ở đâu trong chứng minh ta dùng tính đặt chỉnh, và ở đâu ta chỉ dùng sự tồn tại?
2. Vì sao chứng minh lấy $G \cap \{\tau \le n\}$ mà không lấy chính $G$?
:::
