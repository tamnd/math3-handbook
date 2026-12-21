---
title: "Bài tập"
source: content/D4-probabilistic-method/10-discrepancy/exercises.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

::: exercise exr:dsc-subsets-four {level=1}
Cho $\mathcal{S}$ là hệ gồm 15 tập con khác rỗng của $[4]$. Chứng minh rằng $\operatorname{disc}(\mathcal{S}) = 2$. Sau đó chứng minh rằng hệ gồm mọi tập con khác rỗng của $[n]$ có độ lệch $\lceil n/2 \rceil$.
:::

::: exercise exr:dsc-set-sums {level=1}
Cho $n = 6$, với các tập $S_1 = \{1, 2, 3\}$, $S_2 = \{2, 4, 6\}$, $S_3 = \{1, 4, 5\}$ và $S_4 = \{3, 5, 6\}$, và cho $\chi = (1, -1, -1, 1, 1, -1)$. Tính bốn tổng $\chi(S_i)$ và $\operatorname{disc}(\mathcal{S}, \chi)$. Tìm một phép tô màu có độ lệch 1, và chứng minh rằng không phép tô màu nào có độ lệch 0.
:::

::: exercise exr:dsc-sylvester-four {level=1}
Viết ra ma trận Sylvester $H_4$ và kiểm tra rằng $H_4^{\mathsf T} H_4 = 4 I$. Tìm bốn tập của @thm:dsc-hadamard-lower và chứng minh rằng độ lệch của chúng là 2. Định lý cho cận nào?
:::

::: exercise exr:dsc-progression-count {level=1}
Liệt kê các cấp số cộng trong $[5]$, và kiểm tra rằng có 22 cấp số cộng. Chứng minh rằng mọi tập gồm hai điểm của $[n]$ là một cấp số cộng, nên $\mathcal{P}_n$ có ít nhất $n(n - 1)/2$ tập gồm hai điểm.
:::

::: exercise exr:dsc-binary-numbers {level=1}
Tính $h(0.1)$ và $h(0.2)$ chính xác đến ba chữ số thập phân, và tìm $n$ nhỏ nhất với $0.6 n - 1 > 0.469 n$. So sánh số điểm của $\{-1, 1\}^{20}$ có khoảng cách Hamming không quá 2 đến một điểm cho trước với cận $2^{20 h(0.1)}$ của @prop:dsc-binomial-sum.
:::

::: exercise exr:dsc-random-small-sets {level=2}
Cho $\mathcal{S}$ là một hệ gồm $m \ge 1$ tập, mỗi tập có không quá $s \ge 1$ điểm. Chứng minh rằng $\operatorname{disc}(\mathcal{S}) \le \sqrt{2 s \ln(2m)}$. Tính cận này cho $m = 10^6$ tập, mỗi tập có không quá 100 điểm, và so sánh nó với cận của @thm:dsc-random cho $n = 10^6$ điểm.
:::

::: exercise exr:dsc-binomial-lower {level=2}
Cho $0 < \alpha < 1$, và cho $k = \alpha n$ là một số nguyên. Chứng minh rằng
$$ \binom{n}{k} \ge \frac{2^{h(\alpha) n}}{n + 1} . $$
Chứng minh rằng phân phối nhị thức với các tham số $n$ và $\alpha$ có giá trị lớn nhất tại $k$. Điều này nói gì về @prop:dsc-binomial-sum?
:::

::: exercise exr:dsc-hadamard-weak {level=2}
Trong chứng minh của @thm:dsc-hadamard-lower, chỉ dùng $(s + x_1)^2 \ge 0$ thay cho bước dùng tính chẵn lẻ. Chứng minh rằng có một tập với $\lvert \chi(S_i) \rvert \ge \sqrt{n - 1}/2$, và rằng $\sqrt{n - 1}/2 \ge (\sqrt{n} - 1)/2$ với $n \ge 1$. Với ma trận Sylvester $H_8$, cận dưới nào suy ra từ @thm:dsc-hadamard-lower và việc độ lệch là một số nguyên?
:::

::: exercise exr:dsc-disc-lindisc {level=2}
Với hệ gồm một tập $S_1 = [n]$ với $n \ge 1$, tìm $\operatorname{disc}$, $\operatorname{herdisc}$ và $\operatorname{lindisc}$. Suy ra rằng hai cận $\operatorname{disc} \le \operatorname{lindisc}$ và $\operatorname{disc} \le \operatorname{herdisc}$ sau @def:dsc-hereditary có thể là bất đẳng thức thực sự. Chứng minh thêm rằng $\operatorname{lindisc}(\mathcal{S}) \ge 1$ với mọi hệ có một tập khác rỗng.
:::

::: exercise exr:dsc-lindisc-start {level=2}
Đặt $H = \operatorname{herdisc}(\mathcal{S})$, và cho $w$ có các phần tử thuộc $\{-1, -1/2, 0, 1/2, 1\}$. Tìm $x \in \{-1, 1\}^n$ với $\lvert \sum_{j \in S_i} (x_j - w_j) \rvert \le 3H/2$ với mỗi $i$, bằng một phép tô màu các điểm với $w_j = \pm 1/2$ rồi một phép tô màu các điểm vẫn còn ở 0.
:::

::: exercise exr:dsc-lean-choose {level=2 lean=true}
Trong Lean 4 với Mathlib, chứng minh rằng $\binom{n}{k} \le n^k/k!$ trên các số thực và $\binom{n}{k} \le n^k$ trên các số tự nhiên. Dùng `Nat.choose_le_pow_div` và `Nat.choose_le_pow`. Chứng minh thêm $\sum_{i \le k} \binom{n}{i} \le \sum_{i \le k} n^i/i!$, và kiểm tra rằng $\sum_{i \le 2} \binom{20}{i} = 211$.
:::

::: exercise exr:dsc-compute-walk {level=2 compute=true}
Với các chương trình trong `examples/D4/discrepancy`, lấy một hệ ngẫu nhiên gồm 200 tập trên 200 điểm với xác suất liên thuộc $1/2$. Tính độ lệch của 20 phép tô màu ngẫu nhiên và của phép tô màu `Greedy`. Phép tô màu này lần lượt cho mỗi điểm màu làm cho tổng các bình phương của các tổng trên các tập nhỏ hơn. Làm tương tự với @alg:dsc-beck-fiala, và với @alg:dsc-walk với $\gamma = 0.05$, $\delta = \sqrt{n}/2$, $\sqrt{n}$ và $2 \sqrt{n}$, mỗi giá trị năm hạt giống. Phép tô màu nào tốt nhất, và chúng so với @thm:dsc-random ra sao?
:::

::: exercise exr:dsc-box-count-r {level=3}
Cho $r > 1$. Đổi @eq:dsc-box-condition thành $\sum_i \mathbb{E}[\log_2 (1/w_i(B_i))] \le cn/r$. Chứng minh rằng có một hộp chứa ít nhất $(1 - 1/r) \, 2^{(1 - c) n}$ phép tô màu. Kiểm tra rằng $r = 2$ cho @prop:dsc-box-count.
:::

::: exercise exr:dsc-partial-fifth {level=3}
Cho $n \ge 13$, $m \ge 1$ và $\lambda \ge 2$, với $m \, e^{-\lambda^2/2} (\lambda^2/\ln 2 + 6) \le n/10$. Chứng minh rằng một hệ gồm $m$ tập trên $n$ điểm có một phép tô màu một phần với ít nhất $n/5$ điểm được tô màu và $\lvert y(S_i) \rvert < \lambda \sqrt{n}$ với mỗi $i$. Dùng $h(0.2) < 0.722$.
:::

::: exercise exr:dsc-beck-fiala-lindisc {level=3}
Cho mỗi điểm nằm trong không quá $t \ge 1$ tập. Bắt đầu phép tô màu thả nổi của @thm:dsc-beck-fiala tại $w \in [-1, 1]^n$, với quy tắc $x(S) = w(S)$ cho các tập hoạt động. Chứng minh rằng nó kết thúc tại một phép tô màu $x$ với $\lvert \sum_{j \in S} (x_j - w_j) \rvert < 2t$ với mỗi tập $S$. Suy ra rằng $\operatorname{lindisc}(\mathcal{S}) < 2t$. So sánh với cận mà @thm:dsc-beck-fiala và @thm:dsc-lindisc cùng nhau cho ra.
:::

::: exercise exr:dsc-intervals {level=3}
Cho $\mathcal{S}$ là hệ gồm các khoảng của $[n]$. Chứng minh $\operatorname{lindisc}(\mathcal{S}) \le 2$ mà không dùng @thm:dsc-lindisc. Với $w \in [-1, 1]^n$, lần lượt chọn $x_1, x_2, \dots$ sao cho mọi tổng $P_k = \sum_{j \le k} (x_j - w_j)$ nằm trong $[-1, 1]$. Tìm thêm một vectơ $w$ cho thấy $\operatorname{lindisc}(\mathcal{S}) \ge 1$.
:::

::: exercise exr:dsc-six {level=4 source=spencer1985}
Dùng @exr:dsc-partial-fifth trong các vòng của @thm:dsc-spencer với $m = n$, với $\lambda_j \ge 2$ nhỏ nhất mà bài tập đó cho phép trong vòng $j$. Chứng minh rằng $n$ tập trên $n$ điểm có độ lệch nhỏ hơn $40 \sqrt{n}$ với mọi $n$ đủ lớn.
:::

::: exercise exr:dsc-beck-fiala-matrix {level=4 source=beckfiala1981}
Cho $A$ là một ma trận thực cỡ $m \times n$ có các cột thỏa $\sum_i \lvert a_{ij} \rvert \le 1$. Chứng minh rằng với mỗi $w \in [-1, 1]^n$ có một $x \in \{-1, 1\}^n$ với $\lvert (A (x - w))_i \rvert < 2$ với mỗi $i$. Suy ra @thm:dsc-beck-fiala.
:::
