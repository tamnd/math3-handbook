---
title: Mật độ trên một bộ lọc
source: content/P6-stochastic-calculus/07-girsanov/02-girs-density.md
source_hash: "24a69ba4"
translator: agent
reviewed_by: ""
---

Cho $T \in (0, \infty]$, và cho $\mathbb{Q}$ là một xác suất trên $\mathcal{F}_T$ với $\mathbb{Q} \ll \mathbb{P}$ trên $\mathcal{F}_T$. Theo định lý Radon-Nikodym (@thm:radn-radon-nikodym) có một hàm $D \ge 0$, $\mathcal{F}_T$-đo được, với $\mathbb{Q}(A) = \mathbb{E}[D \mathbf{1}_A]$ khi $A \in \mathcal{F}_T$, nên $\mathbb{E} D = 1$ và $D = d\mathbb{Q}/d\mathbb{P}$ theo nghĩa của @def:pexp-change-measure. Một phép đổi độ đo trên một bộ lọc có mật độ trên mỗi $\mathcal{F}_t$, và các mật độ này lập thành một martingale.

::: definition def:girs-density-process (Quá trình mật độ)
Quá trình mật độ của $\mathbb{Q}$ đối với $\mathbb{P}$ trên $[0, T]$ là một bản sửa đổi càdlàg $(Z_t)_{t \le T}$ của martingale $\mathbb{E}[D \mid \mathcal{F}_t]$, với $Z_T = D$.
:::

Đây là **quá trình mật độ**. Bản sửa đổi này tồn tại theo @thm:ctm-cadlag. Ta có ngay ba sự kiện. Thứ nhất, $Z_t$ là mật độ của $\mathbb{Q}$ trên $\mathcal{F}_t$: với $A \in \mathcal{F}_t$, $\mathbb{Q}(A) = \mathbb{E}[D \mathbf{1}_A] = \mathbb{E}[Z_t \mathbf{1}_A]$ theo quy tắc tháp (@thm:cexp-properties). Thứ hai, $Z$ là một martingale đóng, được đóng bởi $D$, nên nó khả tích đều (@prop:mconv-cexp-ui, @thm:mconv-ui). Thứ ba, với một thời điểm dừng $\tau \le T$ bị chặn, $Z_\tau$ là mật độ của $\mathbb{Q}$ trên $\mathcal{F}_\tau$, theo định lý dừng tùy chọn (@thm:ctm-optional-stopping). Khi mỗi $\mathcal{F}_n$ sinh bởi một phân hoạch hữu hạn, $Z_n$ bằng tỉ số $\mathbb{Q}(A)/\mathbb{P}(A)$ trên mỗi khối $A$, và @prop:mconv-radon-nikodym là trường hợp mẫu của mục này.

::: example ex:girs-density-drift (Quá trình mật độ của một độ trôi)
Cho $B$ là một chuyển động Brown đối với $(\mathcal{F}_t)$, $\theta \in \mathbb{R}$, $T < \infty$, và $D = e^{\theta B_T - \theta^2 T/2}$. Vì $B_T - B_t$ độc lập với $\mathcal{F}_t$ và có phân phối $N(0, T - t)$,
$$ Z_t = e^{\theta B_t - \theta^2 T/2} \, \mathbb{E} \, e^{\theta (B_T - B_t)} = e^{\theta B_t - \theta^2 t/2} = \mathcal{E}(\theta B)_t , \qquad t \le T . $$
@fig:girs-density-process vẽ các quỹ đạo của $Z$ với $\theta = 1$. Trung bình của $Z_t$ luôn bằng $1$, trong khi trung vị $e^{-t/2}$ của nó giảm về $0$.
:::

::: figure fig:girs-density-process {fig=p6-girs-density-process width=0.95}
(a) Hai mươi quỹ đạo của quá trình mật độ $Z_t = e^{B_t - t/2}$ trong @ex:girs-density-drift trên $[0, 4]$, theo thang lôgarit, cùng với trung vị $e^{-t/2}$ (nét đứt). (b) Trung bình của $Z_t$ trên $2000$ quỹ đạo (nét liền), luôn ở gần $1$, và tỉ lệ các quỹ đạo này có $Z_t < 1$ (nét chấm), tăng tới $0.84$ tại $t = 4$.
:::

Trung bình có điều kiện dưới $\mathbb{Q}$ là trung bình có điều kiện dưới $\mathbb{P}$ với mật độ làm trọng số.

::: proposition prop:girs-bayes (Công thức Bayes)
Cho $s \le t \le T$ với $t < \infty$, và cho $X$ là $\mathcal{F}_t$-đo được với $\mathbb{E}_{\mathbb{Q}} \lvert X \rvert < \infty$. Khi đó $Z_s > 0$ $\mathbb{Q}$-hầu chắc chắn, và
$$ \mathbb{E}_{\mathbb{Q}}[X \mid \mathcal{F}_s] = \frac{\mathbb{E}[X Z_t \mid \mathcal{F}_s]}{Z_s} \qquad \mathbb{Q}\text{-hầu chắc chắn.} $$ {#eq:girs-bayes}
:::

::: proof
$\mathbb{Q}(Z_s = 0) = \mathbb{E}[Z_s \mathbf{1}\{Z_s = 0\}] = 0$. Biến $XZ_t$ là $\mathbb{P}$-khả tích, vì $\mathbb{E} \lvert X \rvert Z_t = \mathbb{E}_{\mathbb{Q}} \lvert X \rvert$. Gọi $R$ là biến bằng vế phải của @eq:girs-bayes trên $\{Z_s > 0\}$ và bằng $0$ ở nơi khác; biến này $\mathcal{F}_s$-đo được. Với $A \in \mathcal{F}_s$, đặt $A' = A \cap \{Z_s > 0\}$. Dùng mật độ $Z_s$ trên $\mathcal{F}_s$, mật độ $Z_t$ trên $\mathcal{F}_t$ và @thm:cexp-properties, ta có
$$ \mathbb{E}_{\mathbb{Q}}[R \mathbf{1}_A] = \mathbb{E}[Z_s R \mathbf{1}_{A'}] = \mathbb{E}\big[\mathbb{E}[X Z_t \mid \mathcal{F}_s] \mathbf{1}_{A'}\big] = \mathbb{E}[X Z_t \mathbf{1}_{A'}] = \mathbb{E}_{\mathbb{Q}}[X \mathbf{1}_{A'}] = \mathbb{E}_{\mathbb{Q}}[X \mathbf{1}_A] , $$
trong đó bước cuối đúng vì $\mathbb{Q}(A \setminus A') = 0$. Vậy $R$ là một phiên bản của $\mathbb{E}_{\mathbb{Q}}[X \mid \mathcal{F}_s]$.
:::

Do đó một quá trình thích nghi $Y$ với $\mathbb{E}_{\mathbb{Q}} \lvert Y_t \rvert < \infty$ là một $\mathbb{Q}$-martingale trên $[0, T]$ khi và chỉ khi $YZ$ là một $\mathbb{P}$-martingale trên $[0, T]$. Thật vậy, @eq:girs-bayes với $X = Y_t$ cho $\mathbb{E}_{\mathbb{Q}}[Y_t \mid \mathcal{F}_s] = Y_s$ khi và chỉ khi $\mathbb{E}[Y_t Z_t \mid \mathcal{F}_s] = Y_s Z_s$ trên $\{Z_s > 0\}$. Trên $\{Z_s = 0\}$ cả hai vế của đẳng thức thứ hai này đều bằng $0$, vì $\mathbb{E}[Z_t \mathbf{1}\{Z_s = 0\}] = \mathbb{E}[Z_s \mathbf{1}\{Z_s = 0\}] = 0$ và $Z_t \ge 0$ buộc $Z_t = 0$ ở đó.

Từ đây trở đi, $\mathbb{Q} \sim \mathbb{P}$ trên $\mathcal{F}_T$ và $\mathbb{Q} = \mathbb{P}$ trên $\mathcal{F}_0$, nên $Z_0 = 1$. Với bộ lọc của một chuyển động Brown, mọi martingale đều có một bản sửa đổi liên tục (Chương 8), và khi đó $Z$ cũng vậy.

::: proposition prop:girs-exponential-form (Một quá trình mật độ dương là một hàm mũ)
Cho $\mathbb{Q} \sim \mathbb{P}$ trên $\mathcal{F}_T$, và cho quá trình mật độ $Z$ liên tục với $Z_0 = 1$. Khi đó hầu chắc chắn $Z_t > 0$ với mọi $t \le T$, quá trình $L_t = \int_0^t Z_s^{-1} \, dZ_s$ là một martingale địa phương liên tục trên $[0, T]$, và $Z = \mathcal{E}(L)$. Đây là martingale địa phương liên tục $L$ duy nhất có $L_0 = 0$ và $Z = \mathcal{E}(L)$.
:::

::: proof
Đặt $\tau = \inf\{t \le T : Z_t = 0\}$, với $\inf \emptyset = \infty$, và cho $t \le T$ hữu hạn. Tập $\{\tau \le t\}$ thuộc $\mathcal{F}_{\tau \wedge t}$, và trên tập đó $Z_{\tau \wedge t} = 0$ do tính liên tục. Áp dụng định lý dừng tùy chọn với $\tau \wedge t \le t$, ta được
$$ \mathbb{Q}(\tau \le t) = \mathbb{E}[Z_t \mathbf{1}\{\tau \le t\}] = \mathbb{E}[Z_{\tau \wedge t} \mathbf{1}\{\tau \le t\}] = 0 . $$
Vì $\mathbb{P} \ll \mathbb{Q}$ trên $\mathcal{F}_t$, ta cũng có $\mathbb{P}(\tau \le t) = 0$. Cho $t$ chạy qua các số nguyên không vượt quá $T$ và chính $T$, ta được $\tau = \infty$ hầu chắc chắn. Vậy mỗi quỹ đạo của $Z$ dương và liên tục, nên có một cận dưới dương trên mỗi đoạn compact, và $Z^{-1}$ liên tục và thích nghi. Tích phân $L$ tồn tại, và $\langle L \rangle = \int Z^{-2} \, d\langle Z \rangle$ theo @prop:itoi-stopping.

Đặt $\tau_n = \inf\{t : Z_t \le 1/n\}$ và lấy $f \in C^2(\mathbb{R})$ với $f = \log$ trên $[1/n, \infty)$. Áp dụng công thức Itô (@thm:itof-ito) cho $f(Z^{\tau_n})$, ta được
$$ \log Z_t = \int_0^t \frac{dZ_s}{Z_s} - \frac12 \int_0^t \frac{d\langle Z \rangle_s}{Z_s^2} = L_t - \frac12 \langle L \rangle_t \qquad \text{với } t \le \tau_n , $$
và $\tau_n \to \infty$, nên $Z = \exp(L - \frac12 \langle L \rangle) = \mathcal{E}(L)$. Nếu ta cũng có $Z = \mathcal{E}(L')$, thì $L - L' = \frac12 (\langle L \rangle - \langle L' \rangle)$ là một martingale địa phương liên tục có biến phân hữu hạn và xuất phát từ $0$, nên bằng $0$ theo @thm:qvs-fv-constant.
:::

Trong @ex:girs-density-drift, $L = \theta B^T$. Nếu không có $\mathbb{P} \ll \mathbb{Q}$ thì quá trình mật độ có thể đạt tới $0$, như trong câu hỏi đầu tiên của @chk:girs-density.

::: check chk:girs-density
1. Cho $\mathbb{Q}$ có mật độ $D = 2 \cdot \mathbf{1}\{B_1 > 0\}$ trên $\mathcal{F}_1$. Hãy tìm $Z_t$ với $t \le 1$. Có phải $\mathbb{Q} \sim \mathbb{P}$ không?
2. Hãy chứng tỏ rằng $1/Z$ là một $\mathbb{Q}$-martingale trên $[0, T]$ khi $\mathbb{Q} \sim \mathbb{P}$, và tìm ý nghĩa của nó.
:::
