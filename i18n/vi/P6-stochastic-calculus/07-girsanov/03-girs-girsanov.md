---
title: "Định lý Girsanov"
source: content/P6-stochastic-calculus/07-girsanov/03-girs-girsanov.md
source_hash: "3ffabeed"
translator: agent
reviewed_by: ""
---

Cho $L$ là một martingale địa phương liên tục với $L_0 = 0$. Theo @thm:itof-exponential, $\mathcal{E}(L)$ là một martingale địa phương liên tục, dương và là một martingale trên, nên $\mathbb{E} \, \mathcal{E}(L)_t \le 1$. Nếu $\mathbb{E} \, \mathcal{E}(L)_T = 1$ tại một thời điểm $T < \infty$, thì quá trình được dừng $\mathcal{E}(L)^T$ là một martingale: một martingale trên có trung bình không giảm thì không thể giảm ở đâu cả, vì bất đẳng thức $\mathbb{E}[\mathcal{E}(L)_T \mid \mathcal{F}_t] \le \mathcal{E}(L)_t$ với hai trung bình bằng nhau buộc phải là đẳng thức. Vậy $\mathcal{E}(L)_T$ là mật độ của một xác suất, và quá trình mật độ của xác suất đó là $\mathcal{E}(L)^T$. Định lý cho biết phép đổi độ đo này tác động lên các martingale địa phương thế nào.

::: theorem thm:girs-girsanov (Định lý Girsanov)
Cho $L$ là một martingale địa phương liên tục với $L_0 = 0$, cho $T \in (0, \infty)$ với $\mathbb{E} \, \mathcal{E}(L)_T = 1$, và cho $\mathbb{Q}$ là xác suất trên $\mathcal{F}_\infty$ với $d\mathbb{Q}/d\mathbb{P} = \mathcal{E}(L)_T$.

1. $\mathbb{Q} \sim \mathbb{P}$ trên $\mathcal{F}_\infty$, và quá trình mật độ của $\mathbb{Q}$ là $Z = \mathcal{E}(L)^T$.
2. Với mọi martingale địa phương liên tục $M$ dưới $\mathbb{P}$, quá trình
$$ \widetilde M = M - \langle M, L \rangle^T $$ {#eq:girs-new-martingale}
là một martingale địa phương liên tục dưới $\mathbb{Q}$.
3. Với các $\mathbb{P}$-martingale địa phương liên tục $M$ và $N$, biến phân bậc hai chéo của $\widetilde M$ và $\widetilde N$ dưới $\mathbb{Q}$ là $\langle M, N \rangle$, biến phân bậc hai chéo dưới $\mathbb{P}$.
4. Cho $X$ là một $\mathbb{P}$-semimartingale liên tục, nên theo phần 2, $X$ cũng là một $\mathbb{Q}$-semimartingale. Nếu $H$ liên tục và thích nghi, hoặc $H_s = f(Y_s)$ với một quá trình thích nghi liên tục $Y$ trong $\mathbb{R}^d$ và một hàm Borel bị chặn $f$, thì $\int H \, dX$ là cùng một quá trình dưới $\mathbb{P}$ và dưới $\mathbb{Q}$, theo nghĩa không phân biệt được.
:::

::: proof
1. Mật độ $\mathcal{E}(L)_T$ dương, nên ta cũng có $\mathbb{P} \ll \mathbb{Q}$. Với $t \le T$, $\mathbb{E}[\mathcal{E}(L)_T \mid \mathcal{F}_t] = \mathcal{E}(L)_t$ theo tính chất martingale, và với $t \ge T$ mật độ là $\mathcal{F}_t$-đo được. Vì $\mathbb{Q} \sim \mathbb{P}$ trên $\mathcal{F}_\infty$, bộ lọc cũng thỏa mãn các điều kiện thông thường dưới $\mathbb{Q}$.

2. Trước hết là một bổ đề: nếu $X$ liên tục và thích nghi với $X_0 = 0$, và $XZ$ là một $\mathbb{P}$-martingale địa phương, thì $X$ là một $\mathbb{Q}$-martingale địa phương. Đặt $T_n = \inf\{t : \lvert X_t \rvert \ge n \text{ hoặc } \lvert X_t Z_t \rvert \ge n\}$. Khi đó $(XZ)^{T_n}$ là một martingale địa phương bị chặn, nên là một martingale (@prop:qvs-supermartingale). Cho $s \le t$. Trên $\{T_n \le s\}$ biến $X_{T_n \wedge t} = X_{T_n}$ là $\mathcal{F}_s$-đo được, nên ở đó $\mathbb{E}[X_{T_n \wedge t} Z_t \mid \mathcal{F}_s] = X_{T_n} Z_s$. Với $A \in \mathcal{F}_s$, biến cố $C = A \cap \{T_n > s\}$ thuộc $\mathcal{F}_{T_n \wedge s} \subseteq \mathcal{F}_{T_n \wedge t}$, và áp dụng định lý dừng tùy chọn cho $Z$ giữa $T_n \wedge t$ và $t$, ta được $\mathbb{E}[X_{T_n \wedge t} Z_t \mid \mathcal{F}_{T_n \wedge t}] = (XZ)_{T_n \wedge t}$. Vì $(XZ)^{T_n}$ là một martingale,
$$ \mathbb{E}[X_{T_n \wedge t} Z_t \mathbf{1}_C] = \mathbb{E}[(XZ)_{T_n \wedge t} \mathbf{1}_C] = \mathbb{E}[(XZ)_{T_n \wedge s} \mathbf{1}_C] = \mathbb{E}[X_{T_n \wedge s} Z_s \mathbf{1}_C] . $$
Vậy ta cũng có $\mathbb{E}[X_{T_n \wedge t} Z_t \mid \mathcal{F}_s] = X_{T_n \wedge s} Z_s$ trên $\{T_n > s\}$. Do đó $X^{T_n} Z$ là một $\mathbb{P}$-martingale, và $X^{T_n}$ là một $\mathbb{Q}$-martingale bị chặn theo tiêu chuẩn nêu sau @prop:girs-bayes. Vì $T_n \to \infty$, $X$ là một $\mathbb{Q}$-martingale địa phương.

Bây giờ cho $M$ bất kỳ; trừ đi $M_0$, ta có thể coi $M_0 = 0$. Theo @thm:itof-exponential, $Z = 1 + \int Z \, dL^T$, nên $\langle \widetilde M, Z \rangle = \langle M, Z \rangle = \int Z \, d\langle M, L \rangle^T$ theo @prop:itoi-stopping, vì một quá trình có biến phân hữu hạn không đóng góp gì vào biến phân bậc hai chéo (@thm:qvs-semimartingale-bracket). Quy tắc tích (@thm:itof-product) cho
$$ \widetilde M_t Z_t = \int_0^t \widetilde M_s \, dZ_s + \int_0^t Z_s \, dM_s - \int_0^t Z_s \, d\langle M, L \rangle^T_s + \langle \widetilde M, Z \rangle_t = \int_0^t \widetilde M_s \, dZ_s + \int_0^t Z_s \, dM_s , $$
và đây là một $\mathbb{P}$-martingale địa phương. Theo bổ đề, $\widetilde M$ là một $\mathbb{Q}$-martingale địa phương.

3. Cố định $t$ và các phân hoạch của $[0, t]$ có đường kính dần tới $0$. Dưới $\mathbb{P}$, $\widetilde M$ và $\widetilde N$ là các semimartingale có phần martingale là $M$ và $N$, nên tổng các tích của số gia của chúng dần tới $\langle M, N \rangle_t$ theo $\mathbb{P}$-xác suất (@thm:qvs-semimartingale-bracket). Dưới $\mathbb{Q}$ chúng là các martingale địa phương, và chính các tổng đó dần tới $\mathbb{Q}$-biến phân bậc hai chéo của chúng theo $\mathbb{Q}$-xác suất (@prop:qvs-covariation-properties). Một dãy hội tụ theo xác suất tới $X$ khi và chỉ khi mỗi dãy con của nó lại có một dãy con hội tụ hầu chắc chắn tới $X$, và các tập có độ đo không của $\mathbb{P}$ và $\mathbb{Q}$ là như nhau. Vậy hai giới hạn bằng nhau hầu chắc chắn với mỗi $t$, và với mọi $t$ cùng lúc do tính liên tục.

4. Bằng cùng lập luận, các tổng trái của @prop:itoi-riemann cho cùng một giới hạn dưới cả hai độ đo khi $H$ liên tục và thích nghi. Gọi $\mathcal{D}$ là lớp các tập Borel $A \subseteq \mathbb{R}^d$ sao cho khẳng định đúng với $f = \mathbf{1}_A$. Một tập mở $A$ thuộc $\mathcal{D}$: hàm $f_k(y) = \min(1, k \operatorname{dist}(y, A^c))$ liên tục và tăng tới $\mathbf{1}_A$, và @thm:itoi-dominated cho phép chuyển qua giới hạn theo xác suất dưới mỗi độ đo. Vì $\mathbf{1}_{A^c} = 1 - \mathbf{1}_A$ và các hợp tăng cũng chuyển qua giới hạn theo cách đó, $\mathcal{D}$ là một hệ Dynkin, và nó chứa mọi tập Borel theo định lý π-λ (@thm:salg-pi-lambda). Các tổ hợp tuyến tính và các giới hạn đều của hàm đơn giản cho mọi hàm Borel bị chặn $f$.
:::

Đây là **định lý Girsanov**. Một phép đổi độ đo với quá trình mật độ liên tục thêm độ trôi $\langle M, L \rangle$ vào mỗi martingale địa phương và giữ nguyên các móc. Vậy không thể thay đổi móc bằng một độ đo tương đương: phân phối của $B$ và của $2B$ trên $C[0, 1]$ kỳ dị lẫn nhau, vì $\langle B \rangle_1 = 1$ và $\langle 2B \rangle_1 = 4$ là giới hạn của các tổng dọc theo quỹ đạo.

::: corollary cor:girs-brownian (Một chuyển động Brown có độ trôi)
Cho $B$ là một chuyển động Brown trong $\mathbb{R}^d$ đối với $(\mathcal{F}_t)$, cho $\theta$ đo được lũy tiến, có giá trị trong $\mathbb{R}^d$ và $\int_0^T \lvert \theta_s \rvert^2 \, ds < \infty$ hầu chắc chắn, và cho $L = \int \mathbf{1}_{[0, T]} \theta \cdot dB$ với $\mathbb{E} \, \mathcal{E}(L)_T = 1$. Dưới $\mathbb{Q} = \mathcal{E}(L)_T \cdot \mathbb{P}$, quá trình
$$ W_t = B_t - \int_0^{t \wedge T} \theta_s \, ds $$ {#eq:girs-new-brownian}
là một chuyển động Brown trong $\mathbb{R}^d$ đối với $(\mathcal{F}_t)$.
:::

::: proof
Theo @prop:itoi-stopping, $\langle B^i, L \rangle = \sum_j \int \mathbf{1}_{[0, T]} \theta^j \, d\langle B^i, B^j \rangle = \int \mathbf{1}_{[0, T]} \theta^i \, ds$. Vậy $W^i = B^i - \langle B^i, L \rangle^T$ là một $\mathbb{Q}$-martingale địa phương liên tục theo @thm:girs-girsanov, với $W_0 = 0$ và $\langle W^i, W^j \rangle_t = \langle B^i, B^j \rangle_t = \delta_{ij} t$ dưới $\mathbb{Q}$. Theo đặc trưng Lévy (@thm:bdg-levy) dưới $\mathbb{Q}$, $W$ là một chuyển động Brown đối với $(\mathcal{F}_t)$.
:::

Vậy dưới $\mathbb{Q}$, quá trình $B$ là nghiệm của $dB_t = \theta_t \, dt + dW_t$ trên $[0, T]$: độ đo $\mathbb{Q}$ cho $B$ độ trôi $\theta$. Đọc theo chiều ngược lại, một quá trình có độ trôi trở thành một chuyển động Brown dưới độ đo có mật độ $\mathcal{E}(-\int \theta \cdot dB)_T$.

::: example ex:girs-constant-drift (Độ trôi hằng)
Với $\theta \in \mathbb{R}$ là hằng số, $\mathcal{E}(\theta B)$ là một martingale (@prop:itof-exp-bm), và dưới $\mathbb{Q} = e^{\theta B_T - \theta^2 T/2} \cdot \mathbb{P}$ quá trình $B_t - \theta t$ là một chuyển động Brown trên $[0, T]$. Vậy với mọi tập Borel $A$ gồm các quỹ đạo trên $[0, T]$,
$$ \mathbb{P}\big( (B_s + \theta s)_{s \le T} \in A \big) = \mathbb{Q}\big( (B_s)_{s \le T} \in A \big) = \mathbb{E}\big[ \mathbf{1}_A(B) \, e^{\theta B_T - \theta^2 T/2} \big] , $$
và đây chính là trọng số của Mục 7.1 với $\theta = -\frac12$. Với $A = \{x : x(T) \le c\}$, đẳng thức này là phép đổi mật độ chuẩn đã tính ở đó.
:::

::: check chk:girs-girsanov
1. Dưới $\mathbb{Q} = \mathcal{E}(\theta B)_T \cdot \mathbb{P}$, phần $\mathbb{Q}$-martingale địa phương của $B^2$ trên $[0, T]$ là gì?
2. Cho $M = \int H \, dB$. Phải trừ quá trình có biến phân hữu hạn nào khỏi $M$ để được một $\mathbb{Q}$-martingale địa phương?
:::
