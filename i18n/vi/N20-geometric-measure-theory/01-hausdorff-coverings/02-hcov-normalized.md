---
title: "Hằng số ở trước"
source: content/N20-geometric-measure-theory/01-hausdorff-coverings/02-hcov-normalized.md
source_hash: "ff6d4d15"
translator: agent
reviewed_by: ""
---

Mục này đặt một hằng số trước các tổng của N6. Nó cũng định nghĩa một độ đo chỉ dùng các hình cầu.

## Độ đo Hausdorff với một hằng số

Hình cầu bán kính $r$ trong $\mathbb{R}^n$ có thể tích $\omega_n r^n$ với $\omega_n = \pi^{n/2} / \Gamma(\frac n2 + 1)$. Công thức có nghĩa với mọi số thực $s \ge 0$, nên ta đặt
$$ \omega_s = \frac{\pi^{s/2}}{\Gamma(\frac s2 + 1)} , \qquad \text{chẳng hạn} \quad \omega_0 = 1 , \quad \omega_1 = 2 , \quad \omega_2 = \pi , \quad \omega_3 = \tfrac{4\pi}{3} . $$ {#eq:hcov-omega}
Bây giờ chi phí của một tập có đường kính $d$ là thể tích của một hình cầu có đường kính $d$, tức là $\omega_s 2^{-s} d^s$.

::: definition def:hcov-hausdorff (Độ đo Hausdorff với hằng số)
Cho $s \ge 0$, $0 < \delta \le \infty$ và $A \subset \mathbb{R}^n$. Đặt
$$ \mathcal{H}^s_\delta(A) = \inf \Big\{ \frac{\omega_s}{2^s} \sum_j (\operatorname{diam} U_j)^s : A \subset \bigcup_j U_j , \ \operatorname{diam} U_j \le \delta \Big\} , \qquad \mathcal{H}^s(A) = \sup_{\delta > 0} \mathcal{H}^s_\delta(A) , $$ {#eq:hcov-hausdorff}
trong đó các $U_j$ là một số đếm được các tập con khác rỗng của $\mathbb{R}^n$, và $(\operatorname{diam} U)^0 = 1$. Số $\mathcal{H}^s_\infty(A)$ là *dung tích Hausdorff* (content) $s$ chiều của $A$, gọi tắt là dung tích.
:::

Vậy $\mathcal{H}^s$ là độ đo của @def:haus-measure nhân với $\omega_s 2^{-s}$. *Từ đây trở đi, $\mathcal{H}^s$ luôn có hằng số này.* Nhân tử này không làm thay đổi phát biểu nào về các tập có độ đo không, về độ đo vô hạn hay về số chiều. Đặc biệt, các sự kiện sau vẫn đúng.

- Các hàm $\mathcal{H}^s_\delta$ và $\mathcal{H}^s$ là các độ đo ngoài, mọi tập Borel đều đo được đối với $\mathcal{H}^s$, và chỉ cần dùng các tập đóng $U_j$ (@thm:haus-properties).
- Nếu $f$ là Lipschitz với hằng số $L$ trên $A$ thì $\mathcal{H}^s(f(A)) \le L^s \, \mathcal{H}^s(A)$ (@prop:haus-lipschitz), và $\mathcal{H}^s(rA) = r^s \, \mathcal{H}^s(A)$ với $r > 0$ (@prop:haus-scaling).
- Độ đo $\mathcal{H}^0$ là độ đo đếm, vì $\omega_0 = 1$ (@prop:haus-counting).

Với $s = 1$, hằng số là $\omega_1 / 2 = 1$, và không có gì thay đổi: $\mathcal{H}^1$ là độ dài trên đường thẳng (@prop:haus-lebesgue-line). Với $s = 2$, nó là $\pi/4$, diện tích của một hình tròn có đường kính $1$. @fig:hcov-constant cho thấy hằng số này với các giá trị khác của $s$.

::: figure fig:hcov-constant {fig=n20-hcov-constant width=0.8}
Hằng số $\omega_s 2^{-s}$ với $0 \le s \le 6$. Với $s$ nguyên, nó là thể tích của một hình cầu có đường kính $1$. Nó bằng $1$ tại $s = 0$ và tại $s = 1$, và không quá $1.039$ ở giữa. Sau đó nó giảm nhanh.
:::

::: example ex:hcov-cantor-value (Tập Cantor)
Cho $C$ là tập Cantor bỏ phần ba ở giữa và $s = \log 2 / \log 3 = 0.6309$. Độ đo của N6 cho $C$ một giá trị nằm giữa $\frac12$ và $1$ (@prop:haus-cantor), và @exr:haus-hausdorff chứng minh rằng giá trị đó là $1$. Với hằng số, ta được $\mathcal{H}^s(C) = \omega_s 2^{-s} = 1.0351$.
:::

## Phép phủ bằng các hình cầu

Điều gì thay đổi nếu một phép phủ chỉ được dùng các hình cầu?

::: definition def:hcov-spherical (Độ đo Hausdorff cầu)
Cho $s \ge 0$, $0 < \delta \le \infty$ và $A \subset \mathbb{R}^n$. Gọi $\mathcal{S}^s_\delta(A)$ là cận dưới đúng của $\omega_s \sum_j r_j^s$ trên mọi phép phủ đếm được của $A$ bằng các hình cầu đóng $\overline{B}(x_j, r_j)$ có $2 r_j \le \delta$. **Độ đo Hausdorff cầu** của $A$ là $\mathcal{S}^s(A) = \sup_{\delta > 0} \mathcal{S}^s_\delta(A)$.
:::

Các tâm không nhất thiết nằm trong $A$. Chứng minh của @thm:haus-properties dùng được từng chữ một, nên $\mathcal{S}^s$ là một độ đo ngoài và là một độ đo trên các tập Borel.

::: proposition prop:hcov-spherical (So sánh hai độ đo)
Với mọi $s \ge 0$ và mọi $A \subset \mathbb{R}^n$, ta có $\mathcal{H}^s(A) \le \mathcal{S}^s(A) \le 2^s \, \mathcal{H}^s(A)$.
:::

::: proof
Một hình cầu đóng bán kính $r$ có đường kính $2r$ và chi phí $\omega_s 2^{-s} (2r)^s = \omega_s r^s$. Vậy mọi phép phủ bằng hình cầu đều dùng được cho $\mathcal{H}^s_\delta$ với cùng tổng. Đây là bất đẳng thức thứ nhất.

Với bất đẳng thức thứ hai, cho $\varepsilon > 0$, và cho các tập khác rỗng $U_j$ có $d_j = \operatorname{diam} U_j \le \frac\delta2$ phủ $A$. Chọn $x_j \in U_j$. Nếu $d_j > 0$ thì $U_j \subset \overline{B}(x_j, d_j)$, đường kính của hình cầu này không quá $\delta$, và chi phí của nó là $\omega_s d_j^s = 2^s \cdot \omega_s 2^{-s} d_j^s$. Nếu $d_j = 0$ thì $U_j = \{ x_j \}$. Với $s > 0$, ta lấy một hình cầu quanh $x_j$ có chi phí nhỏ hơn $2^{-j} \varepsilon$. Với $s = 0$, hình cầu và điểm đều có chi phí $1$. Lấy tổng theo $j$, ta được $\mathcal{S}^s_\delta(A) \le 2^s \, \mathcal{H}^s_{\delta/2}(A) + \varepsilon$. Cho $\varepsilon \to 0$ rồi $\delta \to 0$.
:::

Vậy hai độ đo có cùng các tập có độ đo không và cùng các tập có độ đo vô hạn. Nhân tử $2^s$ không phải là tốt nhất. Theo @exr:hcov-jung, một tập có đường kính $d$ nằm trong một hình cầu bán kính $d \sqrt{n/(2n+2)}$, và điều này thay $2^s$ bằng $\big( \frac{2n}{n+1} \big)^{s/2}$. Với $s = n$ thì không cần nhân tử nào cả, như Mục 1.4 sẽ chứng minh.

::: check chk:hcov-normalized
1. Tính $\omega_s 2^{-s}$ với $s = 2$ và $s = 3$. Tìm $\mathcal{H}^2$ và $\mathcal{H}^3$ của một điểm.
2. Cho $A$ là một tập gồm hai điểm cách nhau một khoảng $1$. Tìm $\mathcal{H}^0(A)$, $\mathcal{H}^0_\delta(A)$ với $\delta < 1$, và $\mathcal{H}^0_\infty(A)$.
3. N6 định nghĩa $\mathcal{H}^s$ không có hằng số. Phát biểu nào trong các phát biểu sau thay đổi: $\mathcal{H}^s(A) = 0$, $\mathcal{H}^s(A) < \infty$, $\mathcal{H}^s(A) \le 1$, $\dim_H A = s$?
:::
