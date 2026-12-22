---
title: "Bài tập"
source: content/A9-lie-algebras/12-weyl-character-formula/exercises.md
source_hash: "c422807a"
translator: agent
reviewed_by: ""
---

::: exercise exr:wchf-dims-sl3 {level=1}
1. Tìm $\dim L(a, b)$ với $\mathfrak{sl}_3$ và mọi $a, b \geq 0$ có $a + b \leq 3$.
2. Vì sao $\tfrac12(a + 1)(b + 1)(a + b + 2)$ luôn là một số nguyên?
:::

::: exercise exr:wchf-product-sl2 {level=1}
Cho $x = e^{\omega_1}$ với $\mathfrak{sl}_2$.

1. Viết $\operatorname{ch}(V(2) \otimes V(1))$ thành một đa thức Laurent theo $x$.
2. Phân tích $V(2) \otimes V(1)$ thành các môđun bất khả quy.
:::

::: exercise exr:wchf-rho-g2 {level=1}
Cho $\alpha_1$ là nghiệm đơn ngắn của $G_2$. Liệt kê các nghiệm dương, và chứng tỏ rằng $\rho = 5\alpha_1 + 3\alpha_2$. Rồi dùng $\langle\alpha_1, \alpha_2\rangle = -1$ và $\langle\alpha_2, \alpha_1\rangle = -3$ để kiểm tra rằng $\langle\rho, \alpha_1\rangle = \langle\rho, \alpha_2\rangle = 1$.
:::

::: exercise exr:wchf-tensor-other-side {level=2}
Phân tích lại $L(1, 1) \otimes L(1, 0)$ với $\mathfrak{sl}_3$, bây giờ với các trọng của $L(1, 0)$ cộng vào $(1, 1) + \rho$. So sánh khối lượng tính toán với khối lượng trong @ex:wchf-tensor-adjoint.
:::

::: exercise exr:wchf-rho-pairs {level=2}
Chứng minh @prop:wchf-rho theo một cách khác, không tính $s_i\rho$.

1. Chứng tỏ rằng $\sum \langle\beta, \alpha_i\rangle = 0$, trong đó $\beta$ chạy qua các nghiệm dương khác $\alpha_i$. Ghép $\beta$ với $s_i\beta$ thành cặp.
2. Suy ra rằng $\langle\rho, \alpha_i\rangle = 1$ và $\rho = \omega_1 + \dots + \omega_\ell$.
:::

::: exercise exr:wchf-casimir-lowest {level=2}
Cho $\lambda \in \Lambda^+$, và cho $w_0$ là phần tử dài nhất của $W$.

1. Tính giá trị của phần tử Casimir của dạng Killing trên $L(\lambda)$ từ một vectơ $u \neq 0$ có trọng $w_0\lambda$. Chứng tỏ rằng câu trả lời là số trong @prop:wchf-casimir-value.
2. Tính phần tử Casimir của dạng $\operatorname{tr}(xy)$ của $\mathfrak{sl}_3$ trên vectơ $e_1 \in \mathbb{C}^3$ từ các ma trận $E_{ij}$. So sánh với @eq:wchf-casimir-sl3.
:::

::: exercise exr:wchf-zero-weight {level=2}
Dùng công thức Freudenthal để chứng tỏ rằng trọng $0$ của môđun $L(1, 1)$ của $\mathfrak{sl}_3$ có bội $2$.
:::

::: exercise exr:wchf-a2-denominator {level=2}
Chứng minh đồng nhất thức mẫu thức với $A_2$ bằng cách khai triển tích. Viết $a = e^{\alpha_1/2}$ và $b = e^{\alpha_2/2}$, và tìm phần tử $w$ cho mỗi số hạng trong sáu số hạng.
:::

::: exercise exr:wchf-g2-dims {level=2}
Với $G_2$ hãy lập một bảng gồm các số $(\lambda + \rho, \alpha)$ với sáu nghiệm dương $\alpha$ và với $\lambda = 0$, $(1, 0)$, $(0, 1)$, $(2, 0)$ và $(1, 1)$. Dùng $(\alpha_1, \alpha_1) = 2$. Suy ra các số chiều $7$, $14$, $27$ và $64$.
:::

::: exercise exr:wchf-linked {level=2}
Bài tập này chứng minh một chiều của @thm:wchf-harish-chandra.

1. Cho $\tau \in \Lambda$, cho $\alpha_i$ là một nghiệm đơn, và đặt $\tau' = s_i(\tau + \rho) - \rho$. Chứng tỏ rằng $\tau' = \tau - k\alpha_i$ với $k = \langle\tau + \rho, \alpha_i\rangle$.
2. Chứng tỏ rằng $\chi_\tau = \chi_{\tau'}$. Dùng @lem:hwm-simple-step khi $k \geq 1$.
3. Chứng tỏ rằng $\chi_\tau = \chi_{w(\tau + \rho) - \rho}$ với mọi $w \in W$ và mọi $\tau \in H^*$. Với $z$ cố định, trước hết chứng tỏ rằng $\chi_\tau(z)$ là một đa thức theo các tọa độ của $\tau$.
:::

::: exercise exr:wchf-strings {level=3}
Chứng minh @thm:wchf-freudenthal bằng các môđun của $\mathfrak{sl}_2$ thay cho @eq:wchf-trace-step. Cho $V = L(\lambda)$, cho $\mu \in \Lambda$ và $\alpha \in \Phi^+$, và cho $e, h, f$ là bộ ba của $\alpha$.

1. Trong $V(m)$ với cơ sở $v_0, \dots, v_m$ hãy chứng tỏ rằng $efv_i = (i + 1)(m - i)v_i$, và rằng số này là tổng các trị riêng của $h$ trên $v_0, \dots, v_i$.
2. Phân tích $\bigoplus_{k \in \mathbb{Z}} V_{\mu + k\alpha}$ dưới $e, h, f$. Chứng tỏ rằng vết của $ef$ trên $V_\mu$ là $\sum_{k \geq 0} \langle\mu + k\alpha, \alpha\rangle\, m(\mu + k\alpha)$. Chú ý đến các hạng tử trực tiếp $V(m)$ không có vectơ nào trong $V_\mu$.
3. Chứng minh công thức Freudenthal.
:::

::: exercise exr:wchf-laplacian {level=3}
Chứng minh @thm:wchf-character-formula không dùng các môđun Verma. Làm việc với các hệ số phức trong vành nhóm của $\tfrac12\Lambda$, và viết $\chi = \operatorname{ch} L(\lambda)$. Định nghĩa các ánh xạ tuyến tính bởi $\mathcal{L}(e^\mu) = (\mu, \mu)e^\mu$ và $\nabla_\alpha(e^\mu) = (\mu, \alpha)e^\mu$, và một ánh xạ song tuyến tính bởi $B(e^\mu, e^\nu) = (\mu, \nu)e^{\mu + \nu}$.

1. Chứng tỏ rằng $\mathcal{L}(fg) = \mathcal{L}(f)g + 2B(f, g) + f\mathcal{L}(g)$.
2. Cho $G_\alpha = \sum_\mu g_\alpha(\mu)e^\mu$ với các vết $g_\alpha(\mu)$ trong chứng minh của @thm:wchf-freudenthal. Chứng tỏ rằng $(1 - e^{-\alpha})G_\alpha = \nabla_\alpha(\chi)$ và $(\lambda, \lambda + 2\rho)\chi = \mathcal{L}(\chi) + \sum_{\alpha \in \Phi^+} (1 + e^{-\alpha})G_\alpha$.
3. Suy ra rằng $\mathcal{L}(D\chi) = \lvert\lambda + \rho\rvert^2D\chi$.
4. Chứng minh công thức đặc trưng.
:::

::: exercise exr:wchf-q-dimension {level=3}
Cho $\lambda \in \Lambda^+$. Với một trọng $\mu = \lambda - \sum k_i\alpha_i$ của $L(\lambda)$ ta gọi $\sum k_i$ là độ sâu của nó. Cho $d_j$ là tổng các bội của các trọng có độ sâu $j$.

1. Áp dụng đồng nhất thức mẫu thức cho hệ nghiệm đối ngẫu $\Phi^\vee$, và chứng minh với $q > 0$ thực và $q \neq 1$ rằng
$$ \sum_{j \geq 0} d_jq^j = \prod_{\alpha \in \Phi^+} \frac{1 - q^{\langle\lambda + \rho, \alpha\rangle}}{1 - q^{\langle\rho, \alpha\rangle}} . $$
2. Suy ra @thm:wchf-dimension bằng một giới hạn.
3. Tìm mọi $d_j$ của môđun $L(2, 2)$ của $\mathfrak{sl}_3$.
:::

::: exercise exr:wchf-kostant-recursion {level=3}
Chứng minh @prop:wchf-kostant từ công thức đặc trưng mà không chia cho $D$.

1. Chứng tỏ rằng $\sum_{w \in W} \varepsilon(w)\,m_\lambda(\mu + \rho - w\rho)$ là $\varepsilon(u)$ nếu $\mu + \rho = u(\lambda + \rho)$ với một $u \in W$ nào đó, và là $0$ nếu không.
2. Chứng tỏ rằng $\sum_{w \in W} \varepsilon(w)\,p(\gamma - (\rho - w\rho))$ là $1$ với $\gamma = 0$ và là $0$ với mọi $\gamma \in Q$ khác. Chỉ dùng @lem:wchf-verma-character và đồng nhất thức mẫu thức.
3. Chứng tỏ rằng vế phải của @eq:wchf-kostant có tính chất của phần 1. Suy ra mệnh đề bằng quy nạp từ trọng cao nhất trở xuống.
:::

::: exercise exr:wchf-kostant-source {level=4 source=kostant1959}
Bài báo của Kostant biểu diễn các bội qua hàm phân hoạch. Sau đây là hai hệ quả của công thức của ông.

1. Cho $\lambda \in \Lambda^+$ và $\gamma = \sum k_i\alpha_i \in Q^+$, và giả sử $\langle\lambda, \alpha_j\rangle \geq k_i$ với mọi $i$ và $j$. Chứng tỏ rằng $m_\lambda(\lambda - \gamma) = p(\gamma)$. Vậy gần trọng cao nhất, $L(\lambda)$ trông giống như môđun Verma.
2. Cho $\mathfrak{g} = \mathfrak{sl}_3$, và cho $\mu = \lambda - k\alpha_1 - l\alpha_2$ là trội với $\lambda = (a, b)$ và $k, l \geq 0$. Chứng tỏ rằng $m_\lambda(\mu) = \min(k, l, a, b) + 1$.
3. Kiểm tra phần 2 với năm trọng trội của $L(2, 2)$.
:::

::: exercise exr:wchf-adjoint-zero {level=4 source=freudenthal1954}
Bài tập này dùng công thức trong bài báo năm 1954 của Freudenthal. Cho $\mathfrak{g}$ là đơn, nên $\Phi$ bất khả quy.

1. Cho $\theta$ là nghiệm cao nhất, nên $\mathfrak{g} \cong L(\theta)$. Dùng công thức Freudenthal tại $\mu = 0$ để chứng tỏ rằng $\dim H = \sum_{\alpha \in \Phi} (\alpha, \alpha)$, và chứng minh phương trình này cả từ @eq:rtsp-form-as-sum.
2. Ta gọi các nghiệm có độ dài nhỏ nhất là ngắn. Chứng tỏ rằng đúng một nghiệm ngắn $\theta_s$ là trội.
3. Chứng tỏ rằng các trọng khác không của $L(\theta_s)$ là các nghiệm ngắn, với bội $1$. Rồi chứng tỏ rằng trọng $0$ có bội $N_s/(1 + \langle\rho, \theta_s\rangle)$, trong đó $N_s$ là số các nghiệm ngắn.
4. Tìm $\dim L(\theta_s)$ với $B_n$, $C_n$, $F_4$ và $G_2$. Với $F_4$ hãy dùng các nghiệm $\pm\varepsilon_i$, $\pm\varepsilon_i \pm \varepsilon_j$ và $\tfrac12(\pm\varepsilon_1 \pm \varepsilon_2 \pm \varepsilon_3 \pm \varepsilon_4)$, với $\rho = \tfrac12(11, 5, 3, 1)$.
:::

::: exercise exr:wchf-compute {level=2 compute=true}
1. Viết một chương trình cho @alg:wchf-freudenthal. Tìm các bội của các trọng trội của các môđun $L(2, 2)$ và $L(3, 3)$ của $\mathfrak{sl}_3$. Kiểm tra các số chiều $27$ và $64$.
2. Viết một chương trình cho @alg:wchf-dimension. Tìm $\dim L(\omega_8)$ và $\dim L(\omega_1)$ với $E_8$.
:::

::: exercise exr:wchf-lean {level=2 lean=true}
Chứng minh trong Lean rằng tích trên ba nghiệm dương của $\mathfrak{sl}_3$ trong công thức số chiều Weyl là $27$ tại $(2, 2)$ và $64$ tại $(3, 3)$.

```lean
import Mathlib

example :
    ((2 + 1) / 1 * ((2 + 1) / 1) * ((2 + 2 + 2) / 2) : ℚ) = 27 ∧
      ((3 + 1) / 1 * ((3 + 1) / 1) * ((3 + 3 + 2) / 2) : ℚ) = 64 := by
  sorry
```
:::
