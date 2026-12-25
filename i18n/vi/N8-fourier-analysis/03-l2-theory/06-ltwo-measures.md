---
title: "Độ đo và dãy xác định dương"
source: content/N8-fourier-analysis/03-l2-theory/06-ltwo-measures.md
source_hash: "7a585f84"
translator: agent
reviewed_by: ""
---

Một hệ số Fourier là một tích phân của $e^{-in\theta}$, và tích phân này có thể được lấy theo một độ đo thay cho $f(\theta) \, d\theta / 2\pi$. Đường tròn $\mathbb{T}$ là một không gian mêtric compact, nên mọi độ đo Borel hữu hạn trên nó là một độ đo Radon (@thm:rmk-regular). Một độ đo phức trên $\mathbb{T}$ là $\mu = \nu_1 + i \nu_2$ với $\nu_1, \nu_2$ là các độ đo có dấu (@def:radn-signed) trên các tập Borel, và $\int f \, d\mu = \int f \, d\nu_1 + i \int f \, d\nu_2$.

::: definition def:ltwo-fourier-stieltjes (Hệ số Fourier-Stieltjes) {lean="none: Mathlib has no Fourier-Stieltjes coefficients of complex measures on the circle"}
Cho $\mu$ là một độ đo phức trên $\mathbb{T}$. Ta gọi các số sau là **các hệ số Fourier-Stieltjes** của nó:
$$ \hat\mu(n) = \int_{\mathbb{T}} e^{-in\theta} \, d\mu(\theta) , \qquad n \in \mathbb{Z} . $$
:::

Không có thừa số $\frac{1}{2\pi}$. Nếu $d\mu = f(\theta) \, d\theta / 2\pi$ với $f \in L^1(\mathbb{T})$, thì $\hat\mu(n) = \hat f(n)$. Các hệ số bị chặn, với $|\hat\mu(n)| \le |\nu_1|(\mathbb{T}) + |\nu_2|(\mathbb{T})$, và $|\hat\mu(n)| \le \mu(\mathbb{T}) = \hat\mu(0)$ khi độ đo $\mu$ dương. Chúng không nhất thiết dần tới $0$. Độ đo Dirac $\delta_a$ có $\hat\delta_a(n) = e^{-ina}$, có môđun $1$ với mọi $n$, nên bổ đề Riemann-Lebesgue (@thm:fser-riemann-lebesgue) không còn đúng với các độ đo. @fig:ltwo-measure cho thấy một độ đo có hai nguyên tử.

::: figure fig:ltwo-measure {fig=n8-ltwo-measure width=0.95}
(a) Độ đo $\mu = \delta_0 + \delta_{\pi/2}$, gồm hai nguyên tử khối lượng $1$. (b) Các môđun $|\hat\mu(n)| = |1 + (-i)^n|$ với $|n| \le 12$. Các giá trị $2, \sqrt 2, 0, \sqrt 2$ lặp lại với chu kỳ $4$ và không giảm dần.
:::

Các hệ số xác định độ đo, như chúng xác định một hàm khả tích (@thm:fser-uniqueness).

::: proposition prop:ltwo-measure-unique (Tính duy nhất cho độ đo) {lean="none: Mathlib has no Fourier-Stieltjes coefficients of complex measures"}
Nếu $\mu$ là một độ đo phức trên $\mathbb{T}$ với $\hat\mu(n) = 0$ với mọi $n$, thì $\mu = 0$.
:::

::: proof
Theo tính tuyến tính, $\int p \, d\mu = 0$ với mọi đa thức lượng giác $p$. Cho $f$ liên tục trên $\mathbb{T}$. Các trung bình Fejér $\sigma_N f$ của nó hội tụ đều tới $f$ theo phần 1 của @thm:fejr-fejer, và
$$ \Big| \int f \, d\mu \Big| = \Big| \int (f - \sigma_N f) \, d\mu \Big| \le \lVert f - \sigma_N f \rVert_\infty \big( |\nu_1|(\mathbb{T}) + |\nu_2|(\mathbb{T}) \big) \to 0 . $$
Với $f$ thực, phần thực và phần ảo cho $\int f \, d\nu_1 = \int f \, d\nu_2 = 0$. Theo tính duy nhất trong @thm:rmk-dual, $\nu_1 = \nu_2 = 0$.
:::

Theo @thm:rmk-dual, áp dụng cho phần thực và phần ảo, các phiếm hàm tuyến tính bị chặn trên $C(\mathbb{T})$ là các ánh xạ $f \mapsto \int f \, d\mu$. Vậy các độ đo phức tạo thành không gian đối ngẫu của $C(\mathbb{T})$, và $\hat\mu(n)$ là giá trị của phiếm hàm tại $e_{-n}$. Những dãy nào là dãy hệ số của một độ đo dương? Câu trả lời là một điều kiện dương trên các ma trận hữu hạn.

::: definition def:ltwo-positive-definite (Dãy xác định dương)
Một dãy $(c_n)_{n \in \mathbb{Z}}$ các số phức được gọi là một **dãy xác định dương** nếu
$$ \sum_{j, k = 0}^{N} c_{j-k} \, z_j \, \overline{z_k} \ge 0 \qquad \text{với mọi } N \ge 0 \text{ và mọi } z_0, \dots, z_N \in \mathbb{C} . $$
:::

::: lean def:ltwo-positive-definite
:::

Vậy mỗi ma trận Toeplitz $(c_{j-k})_{j,k=0}^{N}$ là nửa xác định dương. Với $N = 0$, ta được $c_0 \ge 0$. Vì dạng này nhận giá trị thực, các ma trận là Hermite, nên $c_{-m} = \overline{c_m}$. Ma trận $2 \times 2$ ứng với các chỉ số $0$ và $m$ có định thức $c_0^2 - |c_m|^2 \ge 0$, nên $|c_m| \le c_0$.

::: theorem thm:ltwo-herglotz (Định lý Herglotz) {lean="none: Mathlib has no positive definite sequences and no Herglotz theorem"}
Một dãy $(c_n)_{n \in \mathbb{Z}}$ là xác định dương khi và chỉ khi có một độ đo Borel dương hữu hạn $\mu$ trên $\mathbb{T}$ với $\hat\mu(n) = c_n$ với mọi $n$. Độ đo này là duy nhất, và $\mu(\mathbb{T}) = c_0$.
:::

Đây là **định lý Herglotz** [@herglotz1911]. Một chiều chỉ là một phép tính. Chiều ngược lại xây dựng độ đo như giới hạn của các mật độ dương $p_N$ dưới đây, chính là các trung bình Fejér của chuỗi hình thức $\sum c_n e_n$. Giới hạn là một phiếm hàm dương trên $C(\mathbb{T})$, và @thm:rmk-riesz biến nó thành một độ đo.

::: proof
Cho $\mu$ là một độ đo dương hữu hạn với $\hat\mu = c$. Vì $e^{-i(j-k)\theta} = e^{-ij\theta} \, \overline{e^{-ik\theta}}$,
$$ \sum_{j,k=0}^{N} c_{j-k} \, z_j \, \overline{z_k} = \int_{\mathbb{T}} \Big| \sum_{j=0}^{N} z_j e^{-ij\theta} \Big|^2 d\mu(\theta) \ge 0 . $$
Chiều này không cần đến các trung bình Fejér.

Ngược lại, cho $c$ xác định dương. Lấy $z_j = e^{ij\theta}$ và chia cho $N + 1$. Mỗi $n$ với $|n| \le N$ xuất hiện dưới dạng $j - k$ với $N + 1 - |n|$ cặp, nên
$$ p_N(\theta) = \frac{1}{N+1} \sum_{j,k=0}^{N} c_{j-k} \, e^{i(j-k)\theta} = \sum_{|n| \le N} \Big( 1 - \frac{|n|}{N+1} \Big) c_n e^{in\theta} \ge 0 . $$
Đây là các trọng của nhân Fejér trong phần 2 của @prop:fejr-fejer-formula. Với $f \in C(\mathbb{T})$, đặt $\Lambda_N f = \frac{1}{2\pi} \int_{-\pi}^{\pi} f p_N$. Khi đó $\Lambda_N$ dương, $\Lambda_N 1 = c_0$, và $|\Lambda_N f| \le c_0 \lVert f \rVert_\infty$. Với mỗi $n$, $\Lambda_N e_{-n} = (1 - \frac{|n|}{N+1}) c_n \to c_n$, nên $\Lambda_N p$ hội tụ với mọi đa thức lượng giác $p$.

Bây giờ ta lấy giới hạn yếu-sao. Cho $f \in C(\mathbb{T})$ và $\varepsilon > 0$. Theo phần 1 của @thm:fejr-fejer, có một đa thức lượng giác $p$ với $\lVert f - p \rVert_\infty < \varepsilon$. Khi đó
$$ |\Lambda_N f - \Lambda_M f| \le 2 c_0 \varepsilon + |\Lambda_N p - \Lambda_M p| , $$
và vế phải nhỏ hơn $(2 c_0 + 1) \varepsilon$ khi $N$ và $M$ lớn. Vậy $\Lambda f = \lim_N \Lambda_N f$ tồn tại, và $\Lambda_N \to \Lambda$ theo tôpô yếu-sao của đối ngẫu của $C(\mathbb{T})$ (@def:wtop-weak-star). Giới hạn $\Lambda$ tuyến tính và dương, và $\Lambda e_{-n} = c_n$.

Trên các hàm liên tục thực, $\Lambda$ là một phiếm hàm tuyến tính dương, và $\mathbb{T}$ compact. Theo @thm:rmk-riesz, có một độ đo Radon $\mu$ với $\Lambda f = \int f \, d\mu$ với mọi $f$ thực, do đó với mọi $f$ phức theo tính tuyến tính. Khi đó $\mu(\mathbb{T}) = \Lambda 1 = c_0$ và $\hat\mu(n) = \Lambda e_{-n} = c_n$. Nếu hai độ đo dương hữu hạn cùng có các hệ số $c_n$, thì hiệu của chúng có mọi hệ số bằng không, và @prop:ltwo-measure-unique cho thấy chúng bằng nhau.
:::

Dãy $c_n = (1 - \frac{|n|}{4})^{+}$, bằng $0$ khi $|n| \ge 4$, có $\sum_n c_n e^{in\theta} = F_3(\theta)$, nhân Fejér của @def:fejr-fejer-kernel. Vì $F_3 \ge 0$, dãy này xác định dương, với $d\mu = F_3(\theta) \, d\theta / 2\pi$ (@fig:ltwo-herglotz). Tương tự, các hệ số $r^{|n|}$ của nhân Poisson cho một dãy xác định dương (@exr:ltwo-poisson-positive).

::: figure fig:ltwo-herglotz {fig=n8-ltwo-herglotz width=0.95}
(a) Dãy xác định dương $c_n = (1 - |n|/4)^{+}$ với $|n| \le 6$. (b) Độ đo của nó có mật độ $F_3 \ge 0$, với $F_3(0) = 4$ và các không điểm tại $\pm \pi/2$ và $\pi$.
:::

::: check chk:ltwo-measures
1. Tính $\hat\delta_\pi(n)$. Dãy $((-1)^n)$ có xác định dương không?
2. Cho $c_0 = c_1 = c_{-1} = 1$ và $c_n = 0$ trong các trường hợp còn lại. Tính giá trị của dạng trong @def:ltwo-positive-definite với $N = 2$ và $z = (1, -1, 1)$. Dãy $c$ có phải là dãy hệ số của một độ đo dương không?
3. Độ đo nào có $\hat\mu(n) = 1$ với mọi $n$?
:::
