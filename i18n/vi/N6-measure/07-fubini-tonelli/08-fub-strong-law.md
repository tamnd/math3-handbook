---
title: "Liên kết: luật mạnh số lớn"
source: content/N6-measure/07-fubini-tonelli/08-fub-strong-law.md
source_hash: "1fec3a9e"
translator: agent
reviewed_by: ""
---

P1 đã phát biểu luật mạnh số lớn (@thm:strong-law) và chỉ chứng minh nó khi mômen bậc bốn bị chặn. Bây giờ ta có đủ công cụ cho chứng minh đầy đủ. @fig:fub-strong-law cho thấy luật này nói gì về các chữ số của @thm:fub-binary-digits: với hầu hết mọi $x$, tỉ lệ các chữ số một trong $n$ chữ số đầu dần tới $\frac12$.

::: figure fig:fub-strong-law {fig=n6-fub-strong-law width=0.95}
Các trung bình chạy $(d_1 + \cdots + d_n)/n$ của các chữ số nhị phân của ba số ngẫu nhiên $x$, với $n$ từ $1$ tới $4000$ trên thang lôgarit. Chúng ổn định tại $\frac12$. Các đường nét đứt là $\frac12 \pm \frac{1}{\sqrt n}$, hai lần độ lệch chuẩn của trung bình.
:::

## Chứng minh của Etemadi {#sec:fub-strong-law-proof link=P1}

### Định lý

Etemadi đã tìm ra một chứng minh chỉ cần tính độc lập từng đôi [@etemadi1981]. Nó dùng phép cắt cụt, bất đẳng thức Chebyshev dọc theo một dãy thưa, bổ đề Borel và Cantelli, và một mẹo với các tổng đơn điệu.

::: theorem thm:fub-strong-law (Luật mạnh số lớn)
Cho $X_1, X_2, \dots$ là các biến ngẫu nhiên độc lập từng đôi có cùng một phân phối và $\mathbb{E}[|X_1|] < \infty$, và cho $\mu = \mathbb{E}[X_1]$. Khi đó $\frac1n (X_1 + \cdots + X_n) \to \mu$ hầu chắc chắn.
:::

Các biến độc lập thì độc lập từng đôi, nên điều này chứng minh @thm:strong-law.

### Chứng minh

::: proof
Bước 0: ta có thể giả sử $X_i \ge 0$. Các biến $X_i^+$ cũng độc lập từng đôi và có cùng một phân phối, và các $X_i^-$ cũng vậy. Nếu định lý đúng cho cả hai, thì nó đúng cho $X_i = X_i^+ - X_i^-$.

Bước 1: cắt cụt. Cho $Y_i = X_i \mathbf{1}_{\{X_i \le i\}}$ và $T_n = Y_1 + \cdots + Y_n$. Với $t \in (i - 1, i]$ ta có $\mathbb{P}(X_1 > i) \le \mathbb{P}(X_1 > t)$, nên theo @prop:fub-tail-formula
$$ \sum_{i \ge 1} \mathbb{P}(X_i \ne Y_i) = \sum_{i \ge 1} \mathbb{P}(X_1 > i) \le \int_0^\infty \mathbb{P}(X_1 > t) \, dt = \mathbb{E}[X_1] < \infty . $$
Theo @prop:mct-borel-cantelli, hầu chắc chắn $X_i = Y_i$ với mọi $i$ đủ lớn. Vậy chỉ cần chỉ ra $T_n / n \to \mu$ hầu chắc chắn.

Bước 2: các kỳ vọng. $\mathbb{E}[Y_i] = \mathbb{E}[X_1 \mathbf{1}_{\{X_1 \le i\}}]$ tăng tới $\mu$ theo @thm:mct-monotone. Vậy các trung bình $\mathbb{E}[T_n] / n$ cũng dần tới $\mu$.

Bước 3: một dãy thưa. Cố định $\alpha > 1$ và cho $k_n = \lfloor \alpha^n \rfloor$. Các $Y_i$ độc lập từng đôi, nên hiệp phương sai của chúng bằng không (@thm:expectation-product-independent), và @thm:variance-of-sum cho $\operatorname{Var}(T_k) = \sum_{i \le k} \operatorname{Var}(Y_i) \le \sum_{i \le k} \mathbb{E}[Y_i^2]$. Cho $\varepsilon > 0$. Theo bất đẳng thức Chebyshev (@thm:chebyshev-inequality), và với các tổng được đổi chỗ như định lý Tonelli cho phép với các số hạng $\ge 0$,
$$ \sum_{n \ge 1} \mathbb{P}\big(|T_{k_n} - \mathbb{E}[T_{k_n}]| > \varepsilon k_n\big) \le \frac{1}{\varepsilon^2} \sum_{n \ge 1} \frac{1}{k_n^2} \sum_{i \le k_n} \mathbb{E}[Y_i^2] = \frac{1}{\varepsilon^2} \sum_{i \ge 1} \mathbb{E}[Y_i^2] \sum_{n : k_n \ge i} \frac{1}{k_n^2} . $$
Vì $\alpha^n \ge k_n \ge \frac{\alpha^n}{2}$, tổng bên trong không quá $\sum_{n : \alpha^n \ge i} 4 \alpha^{-2n} \le \frac{c}{i^2}$ với $c = \frac{4}{1 - \alpha^{-2}}$. Tiếp theo, định lý Tonelli cho tổng và kỳ vọng cho
$$ \sum_{i \ge 1} \frac{\mathbb{E}[Y_i^2]}{i^2} = \mathbb{E}\Big[ X_1^2 \sum_{i \ge \max(X_1, 1)} \frac{1}{i^2} \Big] \le \mathbb{E}\Big[ X_1^2 \cdot \frac{2}{\max(X_1, 1)} \Big] \le 2 \, \mathbb{E}[X_1] < \infty , $$
trong đó ta dùng $\sum_{i \ge j} \frac{1}{i^2} \le \frac{2}{j}$ với $j$ là số nguyên nhỏ nhất $\ge \max(X_1, 1)$. Vậy chuỗi các xác suất hội tụ, và theo @prop:mct-borel-cantelli, hầu chắc chắn $|T_{k_n} - \mathbb{E}[T_{k_n}]| \le \varepsilon k_n$ với mọi $n$ đủ lớn. Lấy $\varepsilon = \frac1r$ với $r = 1, 2, \dots$: một hợp đếm được các tập không là tập không. Cùng với Bước 2, $T_{k_n} / k_n \to \mu$ hầu chắc chắn.

Bước 4: giữa các số hạng của dãy. Vì $Y_i \ge 0$, $T_m$ tăng theo $m$. Với $k_n \le m \le k_{n+1}$,
$$ \frac{T_{k_n}}{k_{n+1}} \le \frac{T_m}{m} \le \frac{T_{k_{n+1}}}{k_n} . $$
Khi $n \to \infty$, $\frac{k_{n+1}}{k_n} \to \alpha$, nên hầu chắc chắn $\frac{\mu}{\alpha} \le \liminf_m \frac{T_m}{m} \le \limsup_m \frac{T_m}{m} \le \alpha \mu$. Lấy $\alpha = 1 + \frac1r$ với $r = 1, 2, \dots$. Khi đó $T_m / m \to \mu$ hầu chắc chắn.
:::

### Số chuẩn tắc

Với các chữ số của $x \in [0, 1)$, định lý nói rằng $\frac1n (d_1(x) + \cdots + d_n(x)) \to \frac12$ với hầu hết mọi $x$. Borel đã chứng minh điều này năm 1909 [@borel1909]. Các bài kiểm thử Go kiểm tra nó cho một dòng $2^{20}$ chữ số ngẫu nhiên, có trung bình cách $\frac12$ không quá $0.005$. Cùng lập luận đó cho các khối chữ số, và cho mọi cơ số, chỉ ra rằng hầu hết mọi số đều chuẩn tắc: mỗi khối $j$ chữ số trong cơ số $b$ xuất hiện với tần suất $b^{-j}$ (@exr:fub-normal).

::: check chk:fub-strong-law
1. Trong Bước 1, vì sao ta có thể thay $\mathbb{P}(X_i > i)$ bằng $\mathbb{P}(X_1 > i)$?
2. Tìm $k_1, \dots, k_5$ với $\alpha = 1.5$. Vì sao dãy $k_n$ được gọi là thưa?
3. Sau Bước 0, chứng minh dùng việc các $X_i \ge 0$ ở đâu?
:::
