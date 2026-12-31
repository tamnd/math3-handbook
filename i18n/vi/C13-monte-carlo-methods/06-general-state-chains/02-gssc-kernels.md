---
title: "Hạch và độ đo bất biến"
source: content/C13-monte-carlo-methods/06-general-state-chains/02-gssc-kernels.md
source_hash: "7f0205a2"
translator: agent
reviewed_by: ""
---

Cho $(E, \mathcal{E})$ là một không gian đo được, gọi là *không gian trạng thái*. Một [[markov-kernel|hạch Markov]] $P$ trên $E$ cho một xác suất $P(x, \cdot)$ trên $\mathcal{E}$ với mỗi $x \in E$, và $x \mapsto P(x, B)$ đo được với mỗi $B \in \mathcal{E}$ (@def:mkv-kernel). Một hạch tác động lên các hàm đo được bị chặn theo $Pf(x) = \int f(y) \, P(x, dy)$ và lên các độ đo theo $\mu P(B) = \int P(x, B) \, \mu(dx)$. Hạch $P^n$ là tích $n$ lần, với $P^0(x, \cdot) = \delta_x$. Theo @prop:mkv-kernel-compose, các phép toán này tuân theo các quy tắc của ma trận: $(PQ)f = P(Qf)$, $\mu(PQ) = (\mu P)Q$ và $\int Pf \, d\mu = \int f \, d(\mu P)$.

Với một phân phối ban đầu $\mu$, @thm:mkv-ionescu-tulcea cho một xác suất $\mathbb{P}_\mu$ trên không gian quỹ đạo $\Omega = E^{\mathbb{N}}$, dưới đó các tọa độ $X_0, X_1, \ldots$ tạo thành một xích với hạch $P$ và $X_0 \sim \mu$. Đây là [[canonical-markov-chain|xích chính tắc]] (@def:mkv-canonical). Ta viết $\mathbb{P}_x$ cho $\mathbb{P}_{\delta_x}$, và $\mathbb{E}_\mu$, $\mathbb{E}_x$ cho các trung bình. Khi đó $X_n$ có phân phối $\mu P^n$ dưới $\mathbb{P}_\mu$. Các phân phối hữu hạn chiều là các phân phối của @eq:mkv-fdd.

Với một tập $A \in \mathcal{E}$, ta dùng hai thời điểm của P4. *Thời điểm chạm* là $\tau_A = \inf\{n \ge 0 : X_n \in A\}$, và *thời điểm quay lại* là $\tau_A^+ = \inf\{n \ge 1 : X_n \in A\}$. Trên $\{X_0 \in A\}$, thời điểm chạm bằng $0$, và thời điểm quay lại mới là thời điểm cho ta biết điều gì đó.

## Độ đo bất biến

::: definition def:gssc-invariant-measure (Độ đo bất biến của hạch) {lean="none: the counterpart is ProbabilityTheory.Kernel.Invariant, which asks μ.bind κ = μ; no tie yet"}
Một độ đo σ-hữu hạn $\pi \ne 0$ trên $\mathcal{E}$ là một **độ đo bất biến của hạch** $P$ nếu $\pi P = \pi$, tức là
$$ \int P(x, B) \, \pi(dx) = \pi(B) \quad \text{với mọi } B \in \mathcal{E} . $$
Một *xác suất bất biến* là một độ đo bất biến với $\pi(E) = 1$.
:::

Trên một $E$ đếm được, đây là độ đo bất biến của xích trong P4 (@def:cmc-invariant-measure). Nếu $X_0 \sim \pi$ với một xác suất bất biến $\pi$, thì $X_n \sim \pi P^n = \pi$ với mọi $n$, nên xích là dừng. Theo @prop:mkv-kernel-compose, $\pi P = \pi$ khi và chỉ khi $\int Pf \, d\pi = \int f \, d\pi$ với mọi hàm đo được $f \ge 0$.

Trong chương này chữ $\pi$ là một phân phối bất biến. Số $3.14159\ldots$ chỉ xuất hiện trong thừa số $\sqrt{2\pi}$ của một mật độ chuẩn.

Xích của @sec:gssc-opening có hạch $P(x, \cdot) = \mathcal{N}(\rho x, s^2)$ với $s = \sqrt{1 - \rho^2}$ và một $\rho \in (-1, 1)$ cố định. Ta gọi nó là *xích AR(1)*. Đó là xích của @ex:mkv-ar1 với nhiễu được nhân với $s$.

::: proposition prop:gssc-ar1-invariant (Phân phối bất biến của AR(1)) {lean="none: the AR(1) kernel is not in Mathlib"}
Phân phối $\mathcal{N}(0, 1)$ là bất biến đối với xích AR(1). Với mỗi $x \in \mathbb{R}$ và $n \ge 0$,
$$ P^n(x, \cdot) = \mathcal{N}\bigl(\rho^n x, \; 1 - \rho^{2n}\bigr) . $$
:::

::: proof
Cho $X_0 \sim \mathcal{N}(0, 1)$ và cho $Z_1$ là biến chuẩn tắc độc lập với $X_0$. Khi đó $X_1 = \rho X_0 + s Z_1$ có phân phối chuẩn với trung bình $0$ và phương sai $\rho^2 + s^2 = 1$. Vậy $\pi P = \pi$ với $\pi = \mathcal{N}(0, 1)$.

Với khẳng định thứ hai, xuất phát từ $X_0 = x$ và dùng các biến chuẩn tắc i.i.d. $Z_1, Z_2, \ldots$. Theo quy nạp theo $n$,
$$ X_n = \rho^n x + s \sum_{k=0}^{n-1} \rho^k Z_{n-k} . $$
Một tổng các biến chuẩn độc lập có phân phối chuẩn. Trung bình là $\rho^n x$, và phương sai là $s^2 (1 + \rho^2 + \cdots + \rho^{2(n-1)}) = (1 - \rho^2)(1 - \rho^{2n})/(1 - \rho^2) = 1 - \rho^{2n}$.
:::

Vậy phân phối của $X_n$ tiến tới $\pi$ từ mọi điểm xuất phát, và tiến nhanh: từ $x = 3$ với $\rho = 0.9$, phân phối tại $n = 30$ là $\mathcal{N}(0.1272, 0.9982)$. Chứng minh đã dùng các phân phối chuẩn. Với một hạch tổng quát ta cần một con đường khác, và các Mục 6.3 đến 6.7 xây dựng nó.

## Hạch khả nghịch

Phần lớn các xích của Monte Carlo được dựng sao cho một $\pi$ cho trước là bất biến, và cách dễ để kiểm tra điều này là một tính đối xứng.

::: definition def:gssc-reversible-kernel (Hạch khả nghịch) {lean="none: the counterpart is ProbabilityTheory.Kernel.IsReversible, the equality of ∫⁻ x in A, κ x B ∂π and ∫⁻ x in B, κ x A ∂π; no tie yet"}
Một hạch $P$ là *khả nghịch* đối với một độ đo σ-hữu hạn $\pi$ nếu độ đo $\pi(dx) P(x, dy)$ trên $E \times E$ là đối xứng:
$$ \int_A P(x, B) \, \pi(dx) = \int_B P(x, A) \, \pi(dx) \quad \text{với mọi } A, B \in \mathcal{E} . $$
:::

Nếu $X_0 \sim \pi$ với một xác suất $\pi$, thì hai vế là $\mathbb{P}(X_0 \in A, X_1 \in B)$ và $\mathbb{P}(X_0 \in B, X_1 \in A)$. Vậy cặp $(X_0, X_1)$ có phân phối của $(X_1, X_0)$. Trên một không gian đếm được, tính khả nghịch là [[detailed-balance|cân bằng chi tiết]] $\pi(x) P(x, y) = \pi(y) P(y, x)$.

::: proposition prop:gssc-reversible-invariant (Độ đo khả nghịch là bất biến) {lean="none: the counterpart is ProbabilityTheory.Kernel.IsReversible.invariant, for a Markov kernel; no tie yet"}
Nếu $P$ khả nghịch đối với $\pi$, thì $\pi$ là một độ đo bất biến của $P$.
:::

::: proof
Lấy $A = E$ trong @def:gssc-reversible-kernel. Với mỗi $B \in \mathcal{E}$, $\pi P(B) = \int_E P(x, B) \, \pi(dx) = \int_B P(x, E) \, \pi(dx) = \pi(B)$, vì $P(x, E) = 1$.
:::

Xích AR(1) khả nghịch đối với $\mathcal{N}(0, 1)$: dưới $\pi(dx) P(x, dy)$, cặp có phân phối chuẩn với các trung bình $0$, các phương sai $1$ và hệ số tương quan $\rho$, và phân phối này đối xứng (@exr:gssc-ar1-reversible). Chiều ngược lại của @prop:gssc-reversible-invariant không đúng. Xích trên ba điểm đi theo $1 \to 2 \to 3 \to 1$ có phân phối đều là một phân phối bất biến, nhưng nó không khả nghịch.

::: check chk:gssc-kernels

1. Cho $P(x, \cdot) = \mathcal{N}(x/2, 1)$ trên $\mathbb{R}$. Phân phối chuẩn nào là bất biến?
2. Trong chứng minh của @prop:gssc-reversible-invariant, ở đâu cần $P$ là một hạch Markov chứ không phải một hạch dưới Markov với $P(x, E) \le 1$?
3. Hãy tìm phân phối của $X_{10}$ đối với xích AR(1) với $\rho = 0.9$ và $X_0 = 3$.
:::
