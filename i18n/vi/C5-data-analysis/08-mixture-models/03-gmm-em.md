---
title: "Thuật toán EM"
source: content/C5-data-analysis/08-mixture-models/03-gmm-em.md
source_hash: "53f1c0a7"
translator: agent
reviewed_by: ""
---

Thuật toán EM dùng được cho mọi mô hình có một biến ẩn, nên ta phát biểu nó ở dạng tổng quát. Viết $x$ cho toàn bộ dữ liệu quan sát được và $z$ cho toàn bộ các biến ẩn, nhận giá trị trong một tập hữu hạn $\mathcal{Z}$. Mô hình cho một mật độ đồng thời $f(x, z; \theta)$, và ta giả sử rằng $f(x, z; \theta) > 0$ với mọi $z$ và mọi $\theta$. Với một hỗn hợp, điều này đúng khi mọi trọng số $\pi_j$ đều dương, và ta chọn chúng như vậy. Dữ liệu có mật độ
$$ f(x; \theta) = \sum_{z \in \mathcal{Z}} f(x, z; \theta) , $$
và hàm log hợp lý là $\ell(\theta) = \log f(x; \theta)$. [[conditional-density|Phân phối có điều kiện]] của $z$ khi biết dữ liệu là $f(z \mid x; \theta) = f(x, z; \theta) / f(x; \theta)$.

## Hợp lý của dữ liệu đầy đủ

::: definition def:gmm-complete-likelihood (Hợp lý của dữ liệu đầy đủ)
**Hợp lý của dữ liệu đầy đủ** là $f(x, z; \theta)$, hàm hợp lý mà ta có thể dùng nếu $z$ được quan sát, và lôgarit của nó $\ell_c(\theta; z) = \log f(x, z; \theta)$ là log hợp lý của dữ liệu đầy đủ.
:::

::: lean def:gmm-complete-likelihood
:::

Với một mẫu $x_1, \dots, x_n$ từ một hỗn hợp Gauss, $z = (z_1, \dots, z_n)$ chứa các nhãn, nên $\mathcal{Z}$ có $k^n$ phần tử. Các cặp $(x_i, z_i)$ độc lập, nên
$$ \ell_c(\theta; z) = \sum_{i=1}^{n} \sum_{j=1}^{k} [z_i = j] \big( \log \pi_j + \log f(x_i; \mu_j, \Sigma_j) \big) , $$ {#eq:gmm-complete}
trong đó $[z_i = j]$ bằng 1 khi $z_i = j$ và bằng 0 trong trường hợp ngược lại. Nó tách thành một bài toán cho các trọng số và một bài toán cho mỗi thành phần, đó là bài toán dễ thứ nhất của @sec:gmm-opening. Phân phối có điều kiện của $z$ khi biết $x$ là một tích theo các điểm, với các thừa số $P(z_i = j \mid x_i) = \gamma_{ij}$ của @def:gmm-responsibility.

## Kỳ vọng và cực đại hóa

Ta không thấy $z$, nên ta thay $\ell_c$ bằng [[conditional-expectation|kỳ vọng có điều kiện]] của nó khi biết dữ liệu, tính với một lời đoán hiện tại $\theta'$.

::: definition def:gmm-em (Thuật toán EM)
Với hai tham số $\theta$ và $\theta'$, đặt
$$ Q(\theta \mid \theta') = \sum_{z \in \mathcal{Z}} f(z \mid x; \theta') \, \log f(x, z; \theta) . $$ {#eq:gmm-q}
**Thuật toán EM** bắt đầu từ $\theta_0$ và lặp lại hai bước với $t = 0, 1, 2, \dots$. Bước E tính hàm $Q(\cdot \mid \theta_t)$. Bước M đặt $\theta_{t+1}$ bằng một điểm cực đại của $Q(\theta \mid \theta_t)$ theo $\theta$. Một thuật toán EM tổng quát hóa chỉ đòi hỏi $Q(\theta_{t+1} \mid \theta_t) \ge Q(\theta_t \mid \theta_t)$.
:::

::: lean def:gmm-em
:::

Với một hỗn hợp Gauss, $[z_i = j]$ có kỳ vọng có điều kiện $\gamma_{ij}$, nên @eq:gmm-complete cho
$$ Q(\theta \mid \theta') = \sum_{i=1}^{n} \sum_{j=1}^{k} \gamma_{ij}(\theta') \big( \log \pi_j + \log f(x_i; \mu_j, \Sigma_j) \big) . $$ {#eq:gmm-q-mixture}
Vì vậy bước E tính $nk$ độ trách nhiệm $\gamma_{ij}(\theta_t)$, và bước M khớp mỗi thành phần với điểm $i$ được đếm $\gamma_{ij}$ lần.

## Mỗi bước đều nâng hàm hợp lý

::: theorem thm:gmm-em-ascent (EM không làm giảm hàm hợp lý)
Cho $\theta_{t+1}$ thỏa mãn $Q(\theta_{t+1} \mid \theta_t) \ge Q(\theta_t \mid \theta_t)$. Khi đó
$$ \ell(\theta_{t+1}) - \ell(\theta_t) \ge Q(\theta_{t+1} \mid \theta_t) - Q(\theta_t \mid \theta_t) \ge 0 . $$
Dấu bằng ở bất đẳng thức thứ nhất đòi hỏi $f(\cdot \mid x; \theta_{t+1}) = f(\cdot \mid x; \theta_t)$.
:::

::: proof
Với mọi $\theta$ và $z$, $\log f(x, z; \theta) = \ell(\theta) + \log f(z \mid x; \theta)$. Nhân với $f(z \mid x; \theta_t)$ và cộng theo $z$. Các trọng số có tổng bằng 1, nên
$$ Q(\theta \mid \theta_t) = \ell(\theta) + H(\theta \mid \theta_t) , \qquad H(\theta \mid \theta_t) = \sum_{z \in \mathcal{Z}} f(z \mid x; \theta_t) \log f(z \mid x; \theta) . $$
Trừ đẳng thức này tại $\theta = \theta_t$ khỏi đẳng thức tại $\theta = \theta_{t+1}$:
$$ \ell(\theta_{t+1}) - \ell(\theta_t) = \big( Q(\theta_{t+1} \mid \theta_t) - Q(\theta_t \mid \theta_t) \big) + \big( H(\theta_t \mid \theta_t) - H(\theta_{t+1} \mid \theta_t) \big) . $$
Ngoặc cuối cùng là $\sum_z f(z \mid x; \theta_t) \log \frac{f(z \mid x; \theta_t)}{f(z \mid x; \theta_{t+1})}$, tức [[kullback-leibler-divergence|độ phân kỳ Kullback-Leibler]] $D\big( f(\cdot \mid x; \theta_t) \,\|\, f(\cdot \mid x; \theta_{t+1}) \big)$ của @def:mle-kl. Bất đẳng thức Gibbs (@thm:mle-gibbs) nói rằng nó ít nhất là 0, với dấu bằng chỉ khi hai phân phối có điều kiện bằng nhau.
:::

::: lean thm:gmm-em-ascent
:::

Vì vậy $\ell(\theta_t)$ không bao giờ giảm, và nó hội tụ khi $\ell$ bị chặn trên, như khi có ngưỡng sàn của @thm:gmm-unbounded.

## Cận dưới của bằng chứng

Cho $q$ là một hàm khối xác suất bất kỳ trên $\mathcal{Z}$ sao cho $q(z) > 0$ với mọi $z$.

::: definition def:gmm-elbo (Cận dưới của bằng chứng)
**Cận dưới của bằng chứng**, hay **ELBO**, của $q$ và $\theta$ là
$$ F(q, \theta) = \sum_{z \in \mathcal{Z}} q(z) \log \frac{f(x, z; \theta)}{q(z)} . $$ {#eq:gmm-elbo}
:::

::: lean def:gmm-elbo
:::

Trong thống kê Bayes, $f(x; \theta)$ là bằng chứng cho mô hình.

::: proposition prop:gmm-elbo (ELBO là một cận dưới)
Với mọi $q$ và $\theta$, $F(q, \theta) \le \ell(\theta)$, với dấu bằng khi và chỉ khi $q = f(\cdot \mid x; \theta)$.
:::

::: proof
Với mọi $z$, $f(x, z; \theta) = f(x; \theta) f(z \mid x; \theta)$, nên
$$ \log \frac{f(x, z; \theta)}{q(z)} = \ell(\theta) - \log \frac{q(z)}{f(z \mid x; \theta)} . $$
Nhân với $q(z)$ và cộng theo $z$. Các $q(z)$ có tổng bằng 1, nên $\ell(\theta) - F(q, \theta) = D\big( q \,\|\, f(\cdot \mid x; \theta) \big)$, tức độ phân kỳ của @def:mle-kl. Bất đẳng thức Gibbs (@thm:mle-gibbs) nói rằng nó ít nhất là 0, với dấu bằng khi và chỉ khi $q = f(\cdot \mid x; \theta)$, vì $q(z) > 0$ với mọi $z$.
:::

::: lean prop:gmm-elbo
:::

@exr:gmm-elbo-kl cho một chứng minh thứ hai của bất đẳng thức, bằng bất đẳng thức Jensen.

::: proposition prop:gmm-coordinate-ascent (EM là phép tăng theo tọa độ trên ELBO)
1. Với $\theta$ cố định, giá trị lớn nhất của $F(q, \theta)$ theo $q$ là $\ell(\theta)$, đạt tại $q = f(\cdot \mid x; \theta)$.
2. Với $q_t = f(\cdot \mid x; \theta_t)$, ta có $F(q_t, \theta) = Q(\theta \mid \theta_t) + c_t$, trong đó $c_t$ không phụ thuộc vào $\theta$.
3. Vì vậy bước E cực đại hóa $F$ theo $q$ với $\theta = \theta_t$, bước M cực đại hóa $F$ theo $\theta$ với $q = q_t$, và $\ell(\theta_{t+1}) \ge F(q_t, \theta_{t+1}) \ge F(q_t, \theta_t) = \ell(\theta_t)$.
:::

::: proof
Phần 1 là @prop:gmm-elbo. Với phần 2, tách lôgarit trong @eq:gmm-elbo:
$$ F(q_t, \theta) = \sum_z q_t(z) \log f(x, z; \theta) - \sum_z q_t(z) \log q_t(z) , $$
và tổng thứ nhất là $Q(\theta \mid \theta_t)$ theo @eq:gmm-q. Trong phần 3, bất đẳng thức thứ nhất là @prop:gmm-elbo, bất đẳng thức thứ hai đúng vì $\theta_{t+1}$ cực đại hóa $Q(\cdot \mid \theta_t)$, do đó cực đại hóa $F(q_t, \cdot)$ theo phần 2, và đẳng thức là phần 1.
:::

::: lean prop:gmm-coordinate-ascent
:::

Đây là phép [[coordinate-descent|tăng theo tọa độ]] trên $F$ (@fig:gmm-elbo), với hai khối $q$ và $\theta$, và đó là cách nhìn của Neal và Hinton [@neal1998]. Phần 3 là một chứng minh thứ hai của @thm:gmm-em-ascent.

::: figure fig:gmm-elbo {fig=c5-gmm-elbo width=0.85}
EM trên 299 thời gian chờ với $k = 2$, khởi đầu tại các trọng số $\frac12$, các trung bình 84 và 50, và cả hai phương sai bằng 192.30. Đường cong liền là $\ell$ như một hàm của trung bình thứ hai $\mu_2$ khi các tham số khác cố định. Đường cong nét đứt là $F(q_0, \theta)$ dọc theo cùng đường thẳng đó, với $q_0$ là các độ trách nhiệm lúc khởi đầu. Nó nằm dưới $\ell$ và chạm nó tại $\mu_2 = 50$, nơi $\ell = -1268.08$. Đỉnh của nó ở $\mu_2 = 58.81$, nơi $\ell = -1232.45$.
:::

::: check chk:gmm-em
1. Với một hỗn hợp có $n = 299$ và $k = 2$, $\mathcal{Z}$ có bao nhiêu phần tử, và bước E tính bao nhiêu độ trách nhiệm?
2. Bất đẳng thức nào của P2 chứng minh @thm:gmm-em-ascent?
3. Nếu $q$ là phân phối có điều kiện của $z$ khi biết $x$ ứng với $\theta_t$, thì $F(q, \theta_t)$ bằng bao nhiêu?
:::
