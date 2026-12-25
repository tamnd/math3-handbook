---
title: "Bài tập"
source: content/C4-optimization/11-stochastic-gradient/exercises.md
source_hash: "328dd822"
translator: agent
reviewed_by: ""
---

::: exercise exr:sgd-mean-step {level=1}
Lấy ví dụ trung bình với các số $0, 1, 5$ và điểm $x = 4$. Tính bước của SGD với $\alpha = \frac12$ cho mỗi chỉ số trong ba chỉ số. Chứng minh rằng trung bình của ba điểm mới là bước của phương pháp hạ gradient với cùng $\alpha$, và rằng phương sai của chúng là $\alpha^2 \sigma^2$.
:::

::: exercise exr:sgd-row-unbiased {level=1}
Cho $f(x) = \frac{1}{2n} \lVert Ax - b \rVert^2$ với các hàng $a_1 = (1, 0)$, $a_2 = (0, 1)$, $a_3 = (1, 1)$ và $b = (1, 1, 3)$. Tính ba gradient ngẫu nhiên và $\nabla f$ tại $x = 0$, rồi kiểm tra @prop:sgd-unbiased. Tìm điểm cực tiểu $x^*$ và $\sigma^2(x^*)$. Vì sao $\sigma^2(x^*)$ không bằng $0$?
:::

::: exercise exr:sgd-robbins-monro-steps {level=1}
Những bước nào sau đây thỏa mãn điều kiện Robbins-Monro @eq:sgd-robbins-monro: $1/(k + 1)$, $1/\sqrt{k + 1}$, $(k + 1)^{-0.6}$, $1/\big((k + 1) \log(k + 2)\big)$, hằng số $0.01$, và $1/(k + 1)^2$?
:::

::: exercise exr:sgd-running-means {level=2}
Chạy SGD trên ví dụ trung bình với các bước $\alpha_k = 2/(k + 2)$.

1. Chứng minh rằng với $k \ge 1$, $x_k = \sum_{j=0}^{k-1} w_j a_{i_j}$ với các trọng số $w_j = 2(j + 1)/\big(k(k + 1)\big)$, có tổng bằng $1$.
2. Chứng minh rằng $\mathbb{E}(x_k - \bar a)^2 = \frac{2(2k + 1)}{3k(k + 1)} \sigma^2$, và so sánh với các bước $1/(k + 1)$ của @prop:sgd-mean-example.
3. Các số rút sau nhận trọng số lớn hơn. Khi nào điều này có thể có ích?
:::

::: exercise exr:sgd-minibatch-small {level=2}
Lấy ví dụ trung bình với các số $0, 1, 5$ và $b = 2$. Liệt kê mọi lô nhỏ lấy mẫu có hoàn lại và mọi lô nhỏ lấy mẫu không hoàn lại, cùng với gradient của chúng tại $x = \bar a$, và tính phương sai của gradient lô nhỏ trong mỗi trường hợp. So sánh với @prop:sgd-minibatch-variance.
:::

::: exercise exr:sgd-logistic {level=2}
Xét hồi quy logistic @eq:sgd-logistic.

1. Chứng minh rằng $\lVert \nabla f_i(x) \rVert \le \lVert a_i \rVert + \lambda \lVert x \rVert$.
2. Cho $\lambda = 0$, và giả sử một $w$ nào đó cho mọi mẫu một lề dương $y_i \langle a_i, w \rangle > 0$. Chứng minh rằng $f(tw) \to 0$ khi $t \to \infty$ và rằng $f$ không có điểm cực tiểu.
3. Cho $\lambda > 0$. Chứng minh rằng điểm cực tiểu thỏa mãn $\lVert x^* \rVert^2 \le 2 \log 2 / \lambda$. Tính cận này với $\lambda = 10^{-3}$ và so sánh nó với $\lVert x^* \rVert = 9.91$ cho bài toán của @fig:sgd-svrg.
:::

::: exercise exr:sgd-floor {level=2}
Trong @eq:sgd-mean-floor, phần đến từ điểm xuất phát chạm mức nền khi $(1 - \alpha)^{2k} e_0 = F$.

1. Giải theo $k$, và chứng minh rằng $k \approx \frac{1}{2\alpha} \log(e_0/F)$ khi $\alpha$ nhỏ.
2. Tính $k$ cho dữ liệu của @fig:sgd-mean, với $\sigma^2 = 0.328754$ và $e_0 = 9.21870$, và với $\alpha = 0.1$, $0.01$ và $0.001$.
3. Một bước nhỏ hơn mười lần cho một mức nền thấp hơn khoảng mười lần. Cần lâu hơn bao nhiêu lần để chạm tới mức nền đó?
:::

::: exercise exr:sgd-svrg-unbiased {level=2}
Chứng minh từ @eq:sgd-svrg-gradient rằng $\mathbb{E}\, v = \nabla f(x)$. Sau đó chứng minh rằng trên ví dụ trung bình $v = x - \bar a$ với mọi chỉ số, nên SVRG thực hiện đúng các bước của phương pháp hạ gradient. Với bình phương tối thiểu, chứng minh rằng $v - \nabla f(x) = (a_i a_i^{\mathsf T} - H)(x - \tilde x)$ với $H = A^{\mathsf T} A / n$.
:::

::: exercise exr:sgd-fragile-steps {level=2}
Chạy SGD trên ví dụ trung bình, ở đó $\mu = 1$, với các bước $\alpha_k = \theta/(k + 1)$ cho một số $0 < \theta < \frac12$.

1. Chứng minh rằng $\mathbb{E}(x_k - \bar a)^2 \ge e_0 \prod_{j=0}^{k-1} \big( 1 - \frac{\theta}{j + 1} \big)^2$.
2. Dùng $\log(1 - u) \ge -u - u^2$ với $0 \le u \le \frac12$ để chứng minh rằng đại lượng này ít nhất là $c\, e_0 k^{-2\theta}$ với một số $c > 0$ chỉ phụ thuộc vào $\theta$.
3. Với $\theta = 0.1$, cần khoảng bao nhiêu bước để giảm phần đến từ điểm xuất phát đi $100$ lần? So sánh với $\theta = 1$.
:::

::: exercise exr:sgd-convex-rate-proof {level=3}
Chứng minh @thm:sgd-convex-rate.
:::

::: exercise exr:sgd-strong-rate-proof {level=3}
Chứng minh @thm:sgd-strong-rate.
:::

::: exercise exr:sgd-constant-step-proof {level=3}
Chứng minh @thm:sgd-constant-step.
:::

::: exercise exr:sgd-svrg-rate-proof {level=3}
Chứng minh @thm:sgd-svrg-rate.
:::

::: exercise exr:sgd-robbins-monro-paper {level=4 source=robbins1951}
H. Robbins và S. Monro tìm điểm $\theta$ tại đó một hàm tăng $M$ nhận một giá trị cho trước $c$, khi $M$ chỉ đo được kèm theo nhiễu [@robbins1951]. Phương pháp của họ đặt $x_{k+1} = x_k + a_k (c - y_k)$, trong đó $y_k$ là một phép đo có trung bình $M(x_k)$.

1. Chứng minh rằng SGD trên ví dụ trung bình chính là phương pháp của họ với $M(x) = x - \bar a$, $c = 0$ và $a_k = \alpha_k$.
2. Cho $0 \le \alpha_k \le 1$ thỏa mãn @eq:sgd-robbins-monro, và đặt $u_k = \mathbb{E}(x_k - \bar a)^2$. Chứng minh rằng $u_{k+1} \le (1 - \alpha_k) u_k + \alpha_k^2 \sigma^2$, và suy ra $u_k \to 0$.
3. Chứng minh rằng nếu $\sum_k \alpha_k < \infty$ và mọi $\alpha_k < 1$, thì $u_k$ không tiến tới $0$ khi $e_0 > 0$.
:::

::: exercise exr:sgd-polyak-paper {level=4 source=polyak1992}
B. Polyak và A. Juditsky đã chứng minh rằng việc lấy trung bình làm cho SGD trở thành tối ưu [@polyak1992]. Trên một hàm bậc hai, kết quả này cũng đúng với một cỡ bước hằng. Lấy ví dụ trung bình với cỡ bước hằng $0 < \alpha < 1$, đặt $d_0 = x_0 - \bar a$ và $z_s = a_{i_s} - \bar a$, và gọi $\bar x_k$ là trung bình @eq:sgd-average.

1. Chứng minh rằng $x_j - \bar a = (1 - \alpha)^j d_0 + \alpha \sum_{s=0}^{j-1} (1 - \alpha)^{j-1-s} z_s$.
2. Chứng minh rằng $\bar x_k - \bar a = \frac1k \sum_{j=1}^k (1 - \alpha)^j d_0 + \frac1k \sum_{s=0}^{k-1} \big( 1 - (1 - \alpha)^{k-s} \big) z_s$.
3. Suy ra $\mathbb{E}(\bar x_k - \bar a)^2 \le \Big( \frac{(1 - \alpha) \lvert d_0 \rvert}{\alpha k} \Big)^2 + \frac{\sigma^2}{k}$, và rằng tỉ số của hai vế tiến tới $1$ khi $k \to \infty$. So sánh với mức nền $F$ của điểm lặp cuối cùng.
:::

::: exercise exr:sgd-compute-passes {level=2 compute=true}
Dựng bài toán hồi quy logistic với $n = 10000$ mẫu trong $\mathbb{R}^{10}$ và $\lambda = 10^{-3}$, bằng hàm `RandomLogistic` của `examples/C4/stochastic/`, các thang đo cột `Scales(10)`, $w^\circ = (1, \dots, 1)$, nhiễu $0.5$ và hạt giống $5$. Tính $L$, $L_{\max}$ và $f^*$. Từ $x_0 = 0$, đếm số lượt mà phương pháp hạ gradient với bước $1/L$ và SVRG với $\eta = 1/(10 L_{\max})$ và $m = 2n$ cần để đạt các khoảng cách giá trị $10^{-4}$ và $10^{-8}$. Chạy SGD với các cỡ bước hằng $0.1$ và $0.01$ trong $50$ lượt. So sánh với @fig:sgd-svrg, ở đó $n = 1000$. Những số đếm nào phụ thuộc vào $n$?
:::

::: exercise exr:sgd-compute-floor {level=2 compute=true}
Lấy $1000$ số của @fig:sgd-mean, được tạo bởi `MeanData(1000, 1)` trong `examples/C4/stochastic/`. Chạy SGD với các cỡ bước hằng $\alpha = 0.2$, $0.1$, $0.05$, $0.02$ và $0.01$ trong $200000$ bước, và tính trung bình của $(x_k - \bar a)^2$ trên các bước $20000 \le k \le 200000$ của một lần chạy. So sánh với mức nền $F$ của @eq:sgd-mean-floor. Vì sao ở đây một lần chạy dài có thể thay cho nhiều lần chạy ngắn?
:::

::: exercise exr:sgd-lean-mean {level=2 lean=true}
Trung bình của các gradient ngẫu nhiên là tổng của các gradient, mỗi gradient với trọng số $1/n$. Hãy chứng minh điều này trong Lean bằng `Finset.mul_sum`.
```lean
import Mathlib
theorem sgd_mean_sum (n : ℕ) (g : Fin n → ℝ) :
    (1 / (n : ℝ)) * ∑ i, g i = ∑ i, (1 / (n : ℝ)) * g i := by
  sorry
```
:::

::: lean exr:sgd-lean-mean
:::
