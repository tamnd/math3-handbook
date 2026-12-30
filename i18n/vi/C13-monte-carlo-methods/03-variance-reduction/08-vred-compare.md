---
title: "Phương pháp nào, khi nào"
source: content/C13-monte-carlo-methods/03-variance-reduction/08-vred-compare.md
source_hash: "2ed253e4"
translator: agent
reviewed_by: ""
---

Bây giờ ta chạy tất cả các phương pháp trên hai hàm dưới dấu tích phân với cùng ngân sách $n = 1024$ giá trị của $f$. Sau đó ta chứng minh một cận cho độ chệch của ước lượng điều khiển với hệ số ước lượng, điều mà @sec:vred-control còn để ngỏ.

## Hai hàm dưới dấu tích phân

Hàm dưới dấu tích phân thứ nhất là hàm tích $f$ của @eq:mcin-exp-product trong $d = 5$. Biến điều khiển là $h(x) = \sum_j x_j$ với kỳ vọng đã biết $\frac{5}{2}$, và phương pháp hình lập phương dùng $k = 4$, nên $n = 4^5 = 1024$. Hàm dưới dấu tích phân thứ hai là quyền chọn mua của @sec:vred-control, xem như một hàm của một biến đều $u$, với biến điều khiển $h = e^{-rT} S_T$. Với quyền chọn mua, phương pháp phân tầng dùng 1024 khoảng $[m/1024, (m + 1)/1024)$ với một điểm trong mỗi khoảng.

Chương trình chạy $4000$ giá trị ước lượng cho mỗi phương pháp, với các hạt giống $(17, i)$ cho hàm tích và $(19, i)$ cho quyền chọn mua, trong đó $i$ đếm các hàng từ 0. Bảng cho $n \operatorname{Var}$, phương sai nhân chi phí với chi phí được đếm bằng số giá trị của $f$. Các giá trị chính xác đến từ các công thức của @sec:vred-antithetic và @sec:vred-control, và biến điều khiển dùng $\beta^*$ tốt nhất ở đó.

| hàm dưới dấu tích phân | phương pháp | $n \operatorname{Var}$, mô phỏng | chính xác | hệ số lợi |
| --- | --- | --- | --- | --- |
| tích, $d = 5$ | thô | $0.4998 \pm 0.011$ | $0.4828$ | $1$ |
| tích, $d = 5$ | cặp đối nghịch | $0.1498 \pm 0.0035$ | $0.1443$ | $3.2$ |
| tích, $d = 5$ | biến điều khiển $\sum_j x_j$ | $0.0814 \pm 0.0018$ | $0.0796$ | $5.9$ |
| tích, $d = 5$ | một điểm trong mỗi hình lập phương | $0.0384 \pm 0.0009$ | | $12.6$ |
| tích, $d = 5$ | siêu lập phương Latin | $0.0713 \pm 0.0015$ | | $6.8$ |
| quyền chọn mua | thô | $216.4 \pm 4.8$ | $216.661$ | $1$ |
| quyền chọn mua | cặp đối nghịch | $111.2 \pm 2.6$ | $108.114$ | $1.9$ |
| quyền chọn mua | biến điều khiển $e^{-rT} S_T$ | $31.97 \pm 0.73$ | $31.479$ | $6.8$ |
| quyền chọn mua | 1024 tầng | $0.115 \pm 0.005$ | | $1887$ |

Các hệ số lợi là tỉ số giữa giá trị thô chính xác và giá trị mô phỏng của mỗi hàng. Mọi giá trị mô phỏng khớp với giá trị chính xác trong phạm vi hai sai số chuẩn. @fig:vred-compare cho thấy ba trong các hệ số lợi cho hàm tích thay đổi theo $d$ như thế nào.

::: figure fig:vred-compare {fig=c13-vred-compare width=0.95}
Phương sai nhân chi phí $n \operatorname{Var}$ cho hàm tích @eq:mcin-exp-product theo số chiều $d$, trên thang lôgarit. Ba đường cong là chính xác: lấy mẫu thô $\sigma_d^2$, cặp đối nghịch $\sigma_d^2 + 0.920674^d - 1$, và biến điều khiển tốt nhất $\sum_j x_j$, biến này để lại $\sigma_d^2 - 12 d \cdot 0.081977^2$. Các điểm rỗng là lấy mẫu siêu lập phương Latin với $n = 1024$, mỗi điểm từ 400 giá trị ước lượng lấy bằng bộ sinh của NumPy với hạt giống $3800 + d$. Tại $d = 1$, siêu lập phương Latin là một điểm trong mỗi khoảng. Chương trình cho $n\operatorname{Var} = 8.6 \cdot 10^{-8}$ tại đó, từ 2000 giá trị ước lượng với hạt giống $(29, 1)$, và điểm này không được vẽ.
:::

Bảng và hình cho thấy một quy luật.

1. Với một biến, phân tầng thắng xa. Với quyền chọn mua, hệ số lợi của nó gần 1900.
2. Với năm biến, một điểm trong mỗi hình lập phương vẫn thắng, nhưng $n$ phải là một lũy thừa bậc năm $k^5$.
3. Lấy mẫu siêu lập phương Latin dùng được với mọi $n$. Hệ số lợi của nó phụ thuộc vào mức độ gần của $f$ với một hàm cộng tính.
4. Cặp đối nghịch chỉ cần tính đơn điệu, nhưng hệ số lợi của chúng giảm nhanh nhất theo $d$.
5. Một biến điều khiển cần một hàm có kỳ vọng đã biết và đi theo $f$.

Để kết hợp phân tầng với một biến điều khiển, ta áp dụng ước lượng phân tầng cho $f - \beta(h - \mu_h)$ với một $\beta$ cố định. Theo @eq:vred-stratified-variance, phương sai của nó là $\sum_k p_k^2 \operatorname{Var}_k(f - \beta h)/n_k$, trong đó $\operatorname{Var}_k$ là phương sai đối với $\pi_k$. Vậy bây giờ biến điều khiển chỉ tác động lên sự biến thiên của $f$ bên trong các tầng.

## Ước lượng hồi quy

Ước lượng $\hat{\theta}_{\hat{\beta}}$ của @sec:vred-control chia cho $S_{hh}$, và số này có thể gần 0. Một ngưỡng dưới cho $S_{hh}$ giữ cho hệ số bị chặn, và khi đó độ chệch có bậc $1/n$.

::: proposition prop:vred-regression-estimator (Độ chệch của ước lượng hồi quy) {lean="none: not in Mathlib"}
Cho $X_1, \dots, X_n$ độc lập với phân phối $\pi$, với $n \ge 2$. Cho $\lvert f \rvert \le M$ và $\lvert h - \mu_h \rvert \le B$, đặt $v = \operatorname{Var} h > 0$, và cố định $\tau \in (0, v)$. Đặt $\hat{\beta} = S_{fh}/S_{hh}$ nếu $S_{hh} \ge \tau$ và $\hat{\beta} = 0$ trong trường hợp ngược lại, với $S_{fh}$ và $S_{hh}$ như trong @sec:vred-control. Khi đó **ước lượng hồi quy** $\hat{\theta}_{\mathrm{reg}} = \bar{f} - \hat{\beta}(\bar{h} - \mu_h)$ thỏa

$$ \lvert \mathbb{E} \hat{\theta}_{\mathrm{reg}} - \theta \rvert \le \frac{C}{n} , $$

trong đó $C$ chỉ phụ thuộc vào $M$, $B$, $\tau$ và $v$. Một cách chọn là $C = \sqrt{D v}$, với $D$ như trong @eq:vred-regression-constant ở dưới.
:::

::: proof
Đặt $a_i = f(X_i) - \theta$ và $b_i = h(X_i) - \mu_h$, với các trung bình $\bar{a}$ và $\bar{b}$, và đặt $\beta^* = \operatorname{Cov}(f, h)/v$. Khi đó $\lvert a_i \rvert \le 2M$, và $\lvert \beta^* \rvert \le \sqrt{\operatorname{Var} f}/\sqrt{v} \le M/\sqrt{v}$ theo bất đẳng thức Cauchy-Schwarz.

*Độ chệch.* Vì $\mathbb{E}\bar{a} = 0$ và $\mathbb{E}\bar{b} = 0$,

$$ \mathbb{E}\hat{\theta}_{\mathrm{reg}} - \theta = -\mathbb{E}[\hat{\beta}\bar{b}] = -\mathbb{E}[(\hat{\beta} - \beta^*)\bar{b}] . $$

Theo bất đẳng thức Cauchy-Schwarz và $\mathbb{E}\bar{b}^2 = v/n$, độ chệch không quá $(\mathbb{E}(\hat{\beta} - \beta^*)^2)^{1/2} \sqrt{v/n}$. Vậy chỉ cần chỉ ra rằng $\mathbb{E}(\hat{\beta} - \beta^*)^2 \le D/n$.

*Trên biến cố $S_{hh} \ge \tau$.* Đặt $e_i = a_i - \beta^* b_i$. Khi đó $\mathbb{E}[e_1 b_1] = \operatorname{Cov}(f, h) - \beta^* v = 0$, và $\lvert e_i \rvert \le E_\infty = 2M + MB/\sqrt{v}$. Khai triển các tổng:

$$ S_{fh} - \beta^* S_{hh} = \frac{1}{n}\sum_{i=1}^{n} (e_i - \bar{e})(b_i - \bar{b}) = \frac{1}{n}\sum_{i=1}^{n} e_i b_i - \bar{e}\bar{b} . $$

Vậy trên biến cố này, $\lvert \hat{\beta} - \beta^* \rvert \le \lvert \frac{1}{n}\sum_i e_i b_i - \bar{e}\bar{b} \rvert/\tau$. Các số hạng $e_i b_i$ độc lập với kỳ vọng 0, nên $\mathbb{E}(\frac{1}{n}\sum_i e_i b_i)^2 \le E_\infty^2 B^2/n$. Ngoài ra $\mathbb{E}(\bar{e}\bar{b})^2 \le E_\infty^2 \mathbb{E}\bar{b}^2 = E_\infty^2 v/n$. Với $(x - y)^2 \le 2x^2 + 2y^2$,

$$ \mathbb{E}\big[(\hat{\beta} - \beta^*)^2 \mathbf{1}\{S_{hh} \ge \tau\}\big] \le \frac{2E_\infty^2 (B^2 + v)}{\tau^2 n} . $$

*Trên biến cố $S_{hh} < \tau$.* Ở đây $\hat{\beta} = 0$, nên $(\hat{\beta} - \beta^*)^2 = \beta^{*2}$. Vì $S_{hh} = \frac{1}{n}\sum_i b_i^2 - \bar{b}^2$, biến cố này kéo theo $\frac{1}{n}\sum_i b_i^2 - v \le -\frac{v - \tau}{2}$ hoặc $\bar{b}^2 \ge \frac{v - \tau}{2}$. Các biến $b_i^2$ có kỳ vọng $v$ và phương sai không quá $B^4$. Bất đẳng thức Chebyshev (@thm:chebyshev-inequality) cho biến cố thứ nhất, và bất đẳng thức Markov (@thm:markov-inequality) cho biến cố thứ hai, cho ta

$$ \mathbb{P}(S_{hh} < \tau) \le \frac{4B^4}{n(v - \tau)^2} + \frac{2v}{n(v - \tau)} = \frac{K}{n} . $$

*Gộp lại.* $\mathbb{E}(\hat{\beta} - \beta^*)^2 \le D/n$ với

$$ D = \frac{2E_\infty^2(B^2 + v)}{\tau^2} + \frac{M^2 K}{v} , \qquad E_\infty = 2M + \frac{MB}{\sqrt{v}} , \qquad K = \frac{4B^4}{(v - \tau)^2} + \frac{2v}{v - \tau} . $$ {#eq:vred-regression-constant}

Vậy độ chệch không quá $\sqrt{D/n}\sqrt{v/n} = \sqrt{Dv}/n$.
:::

Hằng số này thô, nhưng điều quan trọng là bậc. Chứng minh cần ngưỡng dưới ở một chỗ: trên $\{S_{hh} \ge \tau\}$, nó chia cho $\tau$. Không có ngưỡng dưới, $\hat{\beta}$ có thể rất lớn khi $S_{hh}$ gần 0, và kỳ vọng của nó có thể không tồn tại.

*Một ví dụ.* Cho $n = 2$, $\pi$ đều trên $[0, 1]$, $f(u) = u$ và $h(u) = (u - \frac{1}{2})^3$. Với $s = U_1 - \frac{1}{2}$ và $t = U_2 - \frac{1}{2}$, ta được $S_{hh} = \frac{1}{4}(s^3 - t^3)^2$ và $S_{fh} = \frac{1}{4}(s - t)(s^3 - t^3)$. Vậy khi không có ngưỡng dưới, $\hat{\beta} = (s - t)/(s^3 - t^3) = 1/(s^2 + st + t^2)$ khi $s \ne t$. Vì $st \le \frac{1}{2}(s^2 + t^2)$, ta có $\hat{\beta} \ge \frac{2}{3}(s^2 + t^2)^{-1}$. Trên tập $A_m = \{2^{-m-1} < \max(\lvert s \rvert, \lvert t \rvert) \le 2^{-m}\}$, có diện tích $3 \cdot 2^{-2m}$, ta có $s^2 + t^2 \le 2 \cdot 2^{-2m}$. Vậy $\mathbb{E}[\hat{\beta}\,\mathbf{1}_{A_m}] \ge \frac{2}{3} \cdot \frac{3}{2} = 1$ với mỗi $m \ge 1$, và $\mathbb{E}\hat{\beta} = \infty$.

::: check chk:vred-compare

1. Bạn cần $\int_{[0,1]^{20}} f$ cho một hàm $f$ trơn, với $n = 10^4$ giá trị. Bạn có thể dùng những phương pháp nào của chương này, và không thể dùng những phương pháp nào?
2. Trong chứng minh, điều kiện $\lvert h - \mu_h \rvert \le B$ được dùng ở đâu?
3. Mệnh đề có áp dụng được cho quyền chọn mua của @sec:vred-control không? Ở đó @thm:vred-control-estimated vẫn cho ta điều gì?
:::
