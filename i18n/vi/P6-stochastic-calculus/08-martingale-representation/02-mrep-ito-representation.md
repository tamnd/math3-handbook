---
title: "Định lý biểu diễn Itô"
source: content/P6-stochastic-calculus/08-martingale-representation/02-mrep-ito-representation.md
source_hash: "680a12e9"
translator: agent
reviewed_by: ""
---

Câu trả lời cho câu hỏi của Mục 8.1 phụ thuộc vào bộ lọc. Đặt $\mathcal{F}^0_t = \sigma(B_s : s \le t)$ là bộ lọc tự nhiên của $B$, và gọi $\mathcal{N}$ là họ các tập có độ đo không của $\mathcal{F}$.

::: definition def:mrep-brownian-filtration (Bộ lọc Brown)
**Bộ lọc Brown** của $B$ là
$$ \mathcal{F}_t = \bigcap_{u > t} \sigma(\mathcal{F}^0_u \cup \mathcal{N}) \qquad (t \ge 0) . $$
:::

Nó thỏa mãn các điều kiện thông thường (@def:ctm-usual-conditions): mỗi $\mathcal{F}_t$ chứa $\mathcal{N}$, và $\bigcap_{u > t} \mathcal{F}_u = \mathcal{F}_t$ theo định nghĩa. Ngoài ra, $B$ là một chuyển động Brown đối với $(\mathcal{F}_t)$. Thật vậy, với $t < t + \varepsilon < u$, số gia $B_u - B_{t + \varepsilon}$ độc lập với $\mathcal{F}^0_{t + \varepsilon}$, nên cũng độc lập với $\sigma(\mathcal{F}^0_{t + \varepsilon} \cup \mathcal{N})$, là σ-đại số chứa $\mathcal{F}_t$. Vậy $\mathbb{E}[\mathbf{1}_G e^{i \lambda (B_u - B_{t + \varepsilon})}] = \mathbb{P}(G) e^{-\lambda^2 (u - t - \varepsilon)/2}$ với $G \in \mathcal{F}_t$, và khi $\varepsilon \to 0$, hội tụ bị trội cho cùng đẳng thức đó với $B_u - B_t$ và $u - t$. @thm:mrep-ito chứng tỏ rằng phép giao trên các $u > t$ không thêm gì mới.

::: theorem thm:mrep-ito (Định lý biểu diễn Itô)
Cho $F \in L^2(\mathcal{F}_T)$. Tồn tại $H \in L^2(B^T)$ sao cho
$$ F = \mathbb{E} F + \int_0^T H_s \, dB_s \quad \text{hầu chắc chắn}, $$ {#eq:mrep-ito}
và $H$ là duy nhất nếu không kể một tập con của $[0, T] \times \Omega$ có độ đo $0$ đối với $ds \otimes \mathbb{P}$. Hơn nữa, $\mathcal{F}_T = \sigma(\mathcal{F}^0_T \cup \mathcal{N})$, và mọi tập của $\mathcal{F}_0$ có xác suất $0$ hoặc $1$.
:::

Đây là **định lý biểu diễn Itô**. Chứng minh của nó cần một bổ đề: một biến trực giao với mọi hàm mũ của quỹ đạo thì trực giao với mọi biến cố của quỹ đạo.

::: lemma lem:mrep-dense (Các hàm mũ xác định một biến)
Cho $S > 0$ và $Z \in L^2(\mathbb{P})$, và giả sử $\mathbb{E}[Z \exp(\sum_{j=1}^n \mu_j B_{t_j})] = 0$ với mọi $n \ge 1$, mọi thời điểm $t_1, \dots, t_n \in [0, S]$ và mọi số thực $\mu_1, \dots, \mu_n$. Khi đó $\mathbb{E}[Z \mathbf{1}_G] = 0$ với mọi $G \in \sigma(\mathcal{F}^0_S \cup \mathcal{N})$.
:::

::: proof
Cố định các thời điểm, đặt $Y = (B_{t_1}, \dots, B_{t_n})$ và lấy $u \in \mathbb{R}^n$. Với $s$ thực, các tổng riêng của $e^{s u \cdot Y} = \sum_k s^k (u \cdot Y)^k / k!$ bị chặn bởi $e^{\lvert s \rvert \lvert u \cdot Y \rvert}$. Biến $u \cdot Y$ có phân phối chuẩn, nên $\mathbb{E} e^{2 \lvert s \rvert \lvert u \cdot Y \rvert} < \infty$, và theo bất đẳng thức Cauchy-Schwarz, $\mathbb{E} \lvert Z \rvert e^{\lvert s \rvert \lvert u \cdot Y \rvert} < \infty$. Theo hội tụ bị trội (@thm:mct-dominated),
$$ 0 = \mathbb{E}[Z e^{s u \cdot Y}] = \sum_{k \ge 0} \frac{s^k}{k!} \mathbb{E}[Z (u \cdot Y)^k] \qquad (s \in \mathbb{R}) . $$
Một chuỗi lũy thừa bằng $0$ trên $\mathbb{R}$ có mọi hệ số bằng $0$, nên $\mathbb{E}[Z (u \cdot Y)^k] = 0$ với mọi $k$. Cùng hàm trội đó, với $i$ thay cho $s$, cho $\mathbb{E}[Z e^{i u \cdot Y}] = \sum_k i^k \mathbb{E}[Z (u \cdot Y)^k]/k! = 0$.

Đặt $\nu^\pm(A) = \mathbb{E}[Z^\pm \mathbf{1}_A(Y)]$ với các tập Borel $A \subseteq \mathbb{R}^n$, trong đó $Z^+$ và $Z^-$ là phần dương và phần âm của $Z$. Hai độ đo hữu hạn này có cùng biến đổi Fourier, và tại $u = 0$ chúng có cùng khối lượng $c$. Nếu $c > 0$ thì $\nu^+/c$ và $\nu^-/c$ là các phân phối có cùng hàm đặc trưng, nên bằng nhau theo @prop:chf-vector-uniqueness. Vậy $\nu^+ = \nu^-$, tức là $\mathbb{E}[Z \mathbf{1}_G] = 0$ với mọi $G \in \sigma(Y)$.

Gọi $\mathcal{P}$ là họ gồm các tập có độ đo không và các tập của $\sigma(B_{t_1}, \dots, B_{t_n})$ với mọi tập hữu hạn các thời điểm trong $[0, S]$. Hai tập thuộc loại thứ hai cùng nằm trong một σ-đại số như vậy, ứng với hợp của các thời điểm của chúng, và giao của một tập với một tập có độ đo không là một tập có độ đo không, nên $\mathcal{P}$ là một π-hệ. Các tập $G \in \mathcal{F}$ với $\mathbb{E}[Z \mathbf{1}_G] = 0$ lập thành một hệ Dynkin, nhờ hội tụ bị trội cho các hợp tăng, và hệ này chứa $\mathcal{P}$. Theo @thm:salg-pi-lambda, nó chứa $\sigma(\mathcal{P}) = \sigma(\mathcal{F}^0_S \cup \mathcal{N})$.
:::

::: proof (Chứng minh của @thm:mrep-ito)
Với $S > 0$, đặt $R_S = \{ c + \int_0^S H \, dB : c \in \mathbb{R}, \, H \in L^2(B^S) \}$, một không gian con tuyến tính của $L^2(\mathcal{F}_S)$.

Bước 1: $R_S$ đóng, và biểu diễn là duy nhất. Với $H \in L^2(B^S)$, tích phân $H \cdot B^S$ thuộc $\mathbb{H}^2$ (@thm:itoi-integral), nên nó là một martingale xuất phát từ $0$, và $\mathbb{E} \int_0^S H \, dB = 0$. Cùng với phép đẳng cự @eq:itoi-isometry, ta có
$$ \mathbb{E} \Big( c + \int_0^S H \, dB \Big)^2 = c^2 + \mathbb{E} \int_0^S H_s^2 \, ds . $$ {#eq:mrep-norm}
Vậy $(c, H) \mapsto c + \int_0^S H \, dB$ là một phép đẳng cự tuyến tính từ không gian Hilbert $\mathbb{R} \times L^2(B^S)$ lên $R_S$. Nếu các biến $c_k + \int_0^S H^k \, dB$ hội tụ trong $L^2$ thì $(c_k, H^k)$ là một dãy Cauchy, nó hội tụ tới một $(c, H)$ nào đó, và giới hạn là $c + \int_0^S H \, dB$. Vậy $R_S$ đóng. Nếu hai biểu diễn cho cùng một biến, thì @eq:mrep-norm áp dụng cho hiệu của chúng chứng tỏ rằng các hằng số bằng nhau và các hàm dưới dấu tích phân bằng nhau $ds \otimes \mathbb{P}$-hầu khắp nơi.

Bước 2: các hàm mũ nằm trong $R_S$. Cho $f = \sum_{j=1}^n a_j \mathbf{1}_{(s_{j-1}, s_j]}$ là một hàm bậc thang với $0 = s_0 < \dots < s_n = S$. Khi đó $X_t = \int_0^t f \, dB = \sum_j a_j (B_{t \wedge s_j} - B_{t \wedge s_{j-1}})$ là một martingale liên tục với $\langle X \rangle_t = V_t = \int_0^t f^2 \, ds$, và $X_t$ có phân phối $N(0, V_t)$. Theo @thm:itof-exponential và tính kết hợp (@eq:itoi-associativity), $Z_t = \exp(X_t - V_t/2)$ thỏa mãn
$$ Z_t = 1 + \int_0^t Z_r \, dX_r = 1 + \int_0^t Z_r f(r) \, dB_r . $$ {#eq:mrep-exponential}
Quá trình $Z f$ đo được lũy tiến, và $\mathbb{E} Z_r^2 = e^{-V_r} \mathbb{E} e^{2 X_r} = e^{V_r} \le e^{V_S}$, nên $\mathbb{E} \int_0^S Z_r^2 f(r)^2 \, dr \le S \max_j a_j^2 \, e^{V_S} < \infty$. Vậy $Z f \in L^2(B^S)$ và $Z_S \in R_S$. Với các thời điểm $t_j \in [0, S]$ và các số thực $\mu_j$, hàm bậc thang $f = \sum_j \mu_j \mathbf{1}_{(0, t_j]}$ có $X_S = \sum_j \mu_j B_{t_j}$, và $\exp(\sum_j \mu_j B_{t_j}) = e^{V_S/2} Z_S$ thuộc $R_S$.

Bước 3: $R_S$ chứa mọi $F \in L^2$ đo được đối với $\mathcal{G}_S = \sigma(\mathcal{F}^0_S \cup \mathcal{N})$. Áp dụng @thm:hilb-decomposition trong $L^2(\mathcal{F}_S)$, ta có $F = F_1 + Z$ với $F_1 \in R_S$ và $Z$ trực giao với $R_S$. Theo Bước 2, $Z$ trực giao với các hàm mũ, và theo @lem:mrep-dense, $\mathbb{E}[Z \mathbf{1}_G] = 0$ với mọi $G \in \mathcal{G}_S$. Các hàm đơn giản của $\mathcal{G}_S$ trù mật trong $L^2(\mathcal{G}_S)$ (@thm:lsp-dense), nên $\mathbb{E}[Z F] = 0$. Khi đó $\mathbb{E} Z^2 = \mathbb{E}[Z F] - \mathbb{E}[Z F_1] = 0$, và $F = F_1 \in R_S$.

Bước 4: định lý. Cho $F \in L^2(\mathcal{F}_T)$ và $S = T + 1$. Theo định nghĩa, $\mathcal{F}_T \subseteq \mathcal{G}_S$, nên Bước 3 cho $F = c + \int_0^S H \, dB$. Tích phân $H \cdot B^S$ là một martingale và $F$ là $\mathcal{F}_T$-đo được, nên $F = \mathbb{E}[F \mid \mathcal{F}_T] = c + \int_0^T H \, dB$, và $H$ trên $[0, T]$ thuộc $L^2(B^T)$. Lấy trung bình, ta được $c = \mathbb{E} F$, và Bước 1 với $S = T$ cho tính duy nhất.

Bước 5: bộ lọc. Các quỹ đạo của $H \cdot B$ liên tục, nên $\int_0^T H \, dB = \lim_k \int_0^{T - 1/k} H \, dB$ hầu chắc chắn. Mỗi số hạng đo được đối với $\mathcal{F}_{T - 1/k} \subseteq \mathcal{G}_T$, và $\mathcal{G}_T$ chứa các tập có độ đo không, nên $F$ hầu chắc chắn bằng một biến $\mathcal{G}_T$-đo được. Với $G \in \mathcal{F}_T$ và $F = \mathbf{1}_G$, điều này cho thấy $G$ chỉ khác một tập của $\mathcal{G}_T$ ở một tập có độ đo không, nên $G \in \mathcal{G}_T$. Cuối cùng, cho $G \in \mathcal{F}_0 \subseteq \mathcal{F}_T$, và viết $\mathbf{1}_G = \mathbb{P}(G) + \int_0^T H \, dB$. Lấy kỳ vọng có điều kiện theo $\mathcal{F}_0$, ta được $\mathbf{1}_G = \mathbb{P}(G)$ hầu chắc chắn, nên $\mathbb{P}(G)$ bằng $0$ hoặc $1$.
:::

Chứng minh có dạng như trong @fig:mrep-dense. Khẳng định cuối của định lý là luật 0-1 Blumenthal (@thm:bpth-blumenthal), được chứng minh lại ở đây từ sự biểu diễn: một biến cố mà quỹ đạo trên mỗi khoảng $[0, \varepsilon]$ đều đủ để quyết định thì có xác suất $0$ hoặc $1$.

::: example ex:mrep-exp (Hàm dưới dấu tích phân của $e^{B_1}$)
Lấy $S = 1$ và $f = 1$ trong @eq:mrep-exponential: $e^{B_1 - 1/2} = 1 + \int_0^1 e^{B_s - s/2} \, dB_s$. Nhân với $e^{1/2}$, ta được
$$ e^{B_1} = e^{1/2} + \int_0^1 e^{B_s + (1 - s)/2} \, dB_s . $$
Hàm dưới dấu tích phân lại là độ dốc theo $B_s$ của dự đoán tốt nhất $\mathbb{E}[e^{B_1} \mid \mathcal{F}_s] = e^{B_s + (1 - s)/2}$. Trên quỹ đạo của @ex:mrep-cube, $e^{B_1} = 3.1417$ và $e^{B_1} - e^{1/2} = 1.4930$, còn các tổng trái của hàm dưới dấu tích phân kết thúc tại $1.5189$.
:::

Định lý và chứng minh của nó vẫn đúng với một chuyển động Brown trong $\mathbb{R}^d$ cùng bộ lọc Brown của nó, trong đó $H$ là một vectơ gồm $d$ quá trình đo được lũy tiến và $\int H \cdot dB = \sum_i \int H^i \, dB^i$. Chỉ các hàm mũ thay đổi: $f$ là một hàm bậc thang nhận giá trị trong $\mathbb{R}^d$.

::: check chk:mrep-ito-representation
1. Chứng minh dùng ở đâu việc bộ lọc được sinh bởi $B$, chứ không phải là một bộ lọc lớn hơn?
2. Cho $F \in L^2(\mathcal{F}_{1/2})$ và viết $F = \mathbb{E} F + \int_0^1 H \, dB$. Vì sao $H = 0$ trên $(1/2, 1]$?
:::
