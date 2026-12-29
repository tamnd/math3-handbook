---
title: "Định lý Friedgut-Kalai"
source: content/D9-boolean-functions/08-sharp-thresholds/05-shth-friedgut-kalai.md
source_hash: "a8a804db"
translator: agent
reviewed_by: ""
---

Một cận dưới cho độ dốc của $\operatorname{logit}(\mu_p(A))$ cho một cận trên cho cửa sổ, theo định lý giá trị trung bình. Nếu độ dốc ít nhất là $c$, thì cửa sổ nhiều nhất là $2 \ln((1 - \varepsilon)/\varepsilon)/c$.

Phần 2 của @thm:shth-kkl cho một tốc độ $\ln n/(40 \, p \ln(1/p))$ phụ thuộc vào $p$. Gần $p_c$, tốc độ này vẫn gần giá trị của nó tại $p_c$, và điều này chặn phần cửa sổ ở dưới $p_c$. Ở trên $p_c$, thêm một bước nữa đưa $\mu_p$ đến gần $1$. Kết quả là **định lý Friedgut-Kalai**.

::: lemma lem:shth-union (Các bản sao của một tập trên) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Cho $A \subseteq \{0, 1\}^n$ là một tập trên, $k \ge 1$ là một số nguyên và $0 \le q \le 1$. Khi đó
$$ 1 - \mu_{\min(1, kq)}(A) \le (1 - \mu_q(A))^k . $$
:::

::: proof
Lấy $k$ điểm độc lập $x^{(1)}, \dots, x^{(k)}$ có phân phối $\mu_q$, và cho $y$ là OR của chúng, theo từng tọa độ. Các tọa độ của $y$ độc lập, và mỗi tọa độ bằng $1$ với xác suất $r = 1 - (1 - q)^k$, nên $y \sim \mu_r$. Vì $x^{(j)} \le y$ và $A$ là một tập trên, $y \notin A$ buộc $x^{(j)} \notin A$ với mọi $j$. Vậy $1 - \mu_r(A) \le (1 - \mu_q(A))^k$. Theo bất đẳng thức Bernoulli, $(1 - q)^k \ge 1 - kq$, nên $r \le \min(1, kq)$. Vì $\mu_p(A)$ không giảm theo $p$, $1 - \mu_{\min(1, kq)}(A) \le 1 - \mu_r(A)$.
:::

D4 chứng minh cùng khẳng định này cho các tính chất đồ thị và $p \le 1/k$ (@lem:gnp-union). Dạng ở trên cho phép $kq > 1$.

::: theorem thm:shth-friedgut-kalai (Friedgut và Kalai) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Cho $n \ge 2$, cho $A \subseteq \{0, 1\}^n$ là một tập trên bắc cầu không tầm thường, và cho $\lambda_c = \min(p_c, 1 - p_c)$. Khi đó với $0 < \varepsilon < \frac{1}{2}$,
$$ W_A(\varepsilon) \le 320 \ln(1/\varepsilon) \, \frac{\lambda_c \ln(1/\lambda_c)}{\ln n} . $$ {#eq:shth-fk}
:::

::: proof
*Kế hoạch.* Với $p_c \le \frac{1}{2}$, ta chặn dưới độ dốc của $\operatorname{logit}(\mu_p)$ trên một khoảng $(0, q]$ vượt qua $p_c$, và áp dụng định lý giá trị trung bình. Nếu $p_{1 - \varepsilon}$ lớn hơn $q$, @lem:shth-union hoàn tất chứng minh. Với $p_c > \frac{1}{2}$, ta chuyển sang một tập trên đối ngẫu.

*Trường hợp $p_c \le \frac{1}{2}$.* Khi đó $\lambda_c = p_c$. Cho $h(p) = p \ln(1/p)$, $B = h(p_c) > 0$ và $q = \min(2 p_c, \frac{3}{4})$. Cho $w(p) = p(1 - p) \ln(1/\min(p, 1 - p))$, thừa số của phần 1 của @thm:shth-kkl.

Bước 1: $w \le 2B$ trên $(0, q]$. Hàm $h$ tăng trên $(0, 1/e]$ và giảm trên $[1/e, 1]$, với giá trị lớn nhất $1/e$. @fig:shth-factor cho thấy $h$ và $w$.

1. Cho $p \le p_c$. Khi đó $w(p) \le h(p)$. Nếu $p_c \le 1/e$, thì $h(p) \le h(p_c) = B$. Nếu $1/e < p_c \le \frac{1}{2}$, thì $B \ge h(\frac{1}{2}) = \frac{1}{2} \ln 2$, và $h(p) \le 1/e \le 1.062 B$.
2. Cho $p_c \le p \le \min(2p_c, \frac{1}{2})$. Khi đó $w(p) \le p \ln(1/p) \le 2 p_c \ln(1/p_c) = 2B$.
3. Cho $\frac{1}{2} < p \le q$. Khi đó $q > \frac{1}{2}$ buộc $p_c > \frac{1}{4}$. Ở đây $w(p) \le \frac{1}{4} \ln 4 = \frac{1}{2} \ln 2$, vì $p(1 - p) \le \frac{1}{4}$ và $1 - p \ge \frac{1}{4}$. Hàm $h$ lõm và bằng $\frac{1}{2} \ln 2$ tại $\frac{1}{4}$ và tại $\frac{1}{2}$, nên $B \ge \frac{1}{2} \ln 2$.

::: figure fig:shth-factor {fig=d9-shth-factor width=0.75}
Hàm $h(p) = p \ln(1/p)$, nét liền, và thừa số $w(p) = p(1 - p) \ln(1/\min(p, 1 - p))$, nét đứt. Các chấm đánh dấu giá trị lớn nhất $h(1/e) = 1/e = 0.36788$ và giá trị $h(\frac{1}{2}) = \frac{1}{2} \ln 2 = 0.34657$. Thương của chúng là $1.06148$.
:::

Bước 2: độ dốc. Cho $g(p) = \operatorname{logit}(\mu_p(A))$ và $\delta = 80 B/\ln n$. Theo @thm:shth-margulis-russo và phần 1 của @thm:shth-kkl, với $0 < p \le q$,

$$ g'(p) = \frac{\mathbf{I}^{(p)}[A]}{\mu_p (1 - \mu_p)} \ge \frac{\ln n}{40 \, w(p)} \ge \frac{\ln n}{80 B} = \frac{1}{\delta} . $$

Bước 3: dưới $p_c$. Đặt $\Lambda = \ln((1 - \varepsilon)/\varepsilon)$, nên $0 < \Lambda < \ln(1/\varepsilon)$. Khi đó $g(p_c) - g(p_\varepsilon) = 0 - \operatorname{logit}(\varepsilon) = \Lambda$. Theo định lý giá trị trung bình, số này ít nhất là $(p_c - p_\varepsilon)/\delta$, nên $p_c - p_\varepsilon \le \delta \Lambda$.

Bước 4: trên $p_c$. Nếu $p_{1 - \varepsilon} \le q$, cùng lập luận đó cho $p_{1 - \varepsilon} - p_c \le \delta \Lambda$, nên $W(\varepsilon) \le 2\delta\Lambda$. Trong trường hợp ngược lại, $\mu_q < 1 - \varepsilon$, nên $g(q) < \Lambda$, và định lý giá trị trung bình cho $q - p_c < \delta \Lambda$.

- Nếu $q = \frac{3}{4}$, thì $q - p_c \ge \frac{1}{4}$, nên $\delta \Lambda > \frac{1}{4}$ và $W(\varepsilon) < 1 < 4 \delta \Lambda$.
- Nếu $q = 2p_c$, thì $p_c < \delta\Lambda$. Ngoài ra $g(q) \ge p_c/\delta$, nên $1 - \mu_q = 1/(1 + e^{g(q)}) < e^{-p_c/\delta}$. Cho $k = \lceil \delta \ln(1/\varepsilon)/p_c \rceil$. Theo @lem:shth-union, $1 - \mu_{\min(1, kq)} < e^{-k p_c/\delta} \le \varepsilon$. Vậy $p_{1 - \varepsilon} < \min(1, kq) \le kq < 2\delta \ln(1/\varepsilon) + 2p_c$. Cùng với Bước 3, $W(\varepsilon) < 2\delta \ln(1/\varepsilon) + p_c + \delta\Lambda < 2\delta \ln(1/\varepsilon) + 2\delta\Lambda$.

Trong mỗi trường hợp, $W(\varepsilon) < 4 \delta \ln(1/\varepsilon) = 320 \ln(1/\varepsilon) \, B/\ln n$, và đây là @eq:shth-fk.

*Trường hợp $p_c > \frac{1}{2}$.* Cho $\bar{x} = 1 - x$, điểm có mọi bit bị đổi giá trị, và $A^* = \{ x : \bar{x} \notin A \}$. Nếu $x \le y$ và $x \in A^*$, thì $\bar{y} \le \bar{x}$ và $\bar{x} \notin A$, nên $\bar{y} \notin A$ và $y \in A^*$. Vậy $A^*$ là một tập trên. Nó rỗng khi và chỉ khi $A$ là toàn bộ hình lập phương, và là toàn bộ hình lập phương khi và chỉ khi $A$ rỗng. Một hoán vị giữ nguyên $A$ thì giữ nguyên $A^*$, vì $\overline{x \circ \pi} = \bar{x} \circ \pi$. Nếu $x \sim \mu_p$, thì $\bar{x} \sim \mu_{1 - p}$, nên $\mu_p(A^*) = 1 - \mu_{1 - p}(A)$. Do đó $p_t(A^*) = 1 - p_{1 - t}(A)$, nên $p_c(A^*) = 1 - p_c(A) < \frac{1}{2}$ và $W_{A^*}(\varepsilon) = W_A(\varepsilon)$. Trường hợp thứ nhất cho $A^*$ cho @eq:shth-fk với $A$, với cùng $\lambda_c$.
:::

## Ngưỡng sắc và ngưỡng thô

Định lý là một khẳng định cho một giá trị $n$. Khái niệm ngưỡng sắc hay thô nói về các dãy. Với các dãy số dương, $a_m = o(b_m)$ nghĩa là $a_m/b_m \to 0$ khi $m \to \infty$.

::: definition def:shth-sharp (Ngưỡng sắc và ngưỡng thô của một dãy) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Cho $A_m \subseteq \{0, 1\}^{n_m}$ là các tập trên không tầm thường với $m = 1, 2, \dots$, với $n_m \to \infty$, và cho $\lambda_c(m) = \lambda_c(A_m)$. Dãy có một [[sharp-threshold|ngưỡng sắc]] nếu $W_{A_m}(\varepsilon) = o(\lambda_c(m))$ với mỗi $\varepsilon \in (0, \frac{1}{2})$. Trong trường hợp ngược lại, dãy có một **ngưỡng thô**: với một $\varepsilon$ nào đó, $W_{A_m}(\varepsilon)/\lambda_c(m)$ không dần tới $0$.
:::

Sách của O'Donnell dùng một định nghĩa gần với định nghĩa này, với $4 p_c (1 - p_c)$ thay cho $\lambda_c$ và với một $\varepsilon$ cố định [@odonnell2014, Exercise 8.28]. Vì $\lambda_c/2 \le p_c(1 - p_c) \le \lambda_c$, thay đổi thứ nhất không có ảnh hưởng gì.

::: corollary cor:shth-sharp (Tính đối xứng dẫn tới một ngưỡng sắc) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Cho $A_m$ như trong @def:shth-sharp, và cho mỗi $A_m$ là bắc cầu. Nếu $\ln(1/\lambda_c(m)) = o(\ln n_m)$, thì dãy có một ngưỡng sắc.
:::

::: proof
Theo @thm:shth-friedgut-kalai, $W_{A_m}(\varepsilon)/\lambda_c(m) \le 320 \ln(1/\varepsilon) \ln(1/\lambda_c(m))/\ln n_m$, và số này dần tới $0$ với mỗi $\varepsilon$.
:::

Điều kiện này đúng khi $\lambda_c$ luôn lớn hơn một hằng số dương, và cũng đúng khi $\lambda_c = 1/\ln n$. Nó sai khi $\lambda_c = n^{-a}$ với $a > 0$. Khi đó định lý chỉ chặn $W/\lambda_c$ bởi một hằng số, điều mà @cor:shth-window đã làm được.

::: remark rem:shth-d4 (Định nghĩa của D4)
D4 gọi một hàm $p^*$ là một ngưỡng sắc của một dãy nếu $\mu_p \to 0$ với $p \le (1 - \eta) p^*$ và $\mu_p \to 1$ với $p \ge (1 + \eta) p^*$, với mỗi $\eta > 0$ (@def:gnp-sharp-threshold). Cho $p_c(m) \le \frac{1}{2}$ với mọi $m$. Khi đó dãy có một ngưỡng sắc theo nghĩa của @def:shth-sharp khi và chỉ khi $p_c$ là một ngưỡng sắc theo nghĩa của D4.

Cho $W(\varepsilon)/p_c \to 0$ với mỗi $\varepsilon$, và cố định $\eta$ và $\varepsilon$. Với $m$ lớn, $W(\varepsilon) < \eta p_c$. Vì $p_\varepsilon \le p_c \le p_{1 - \varepsilon}$, khi đó $p \ge (1 + \eta) p_c$ cho $p > p_{1 - \varepsilon}$ và $\mu_p > 1 - \varepsilon$, và $p \le (1 - \eta) p_c$ cho $\mu_p < \varepsilon$. Ngược lại, cho $p_c$ là một ngưỡng sắc theo nghĩa của D4, và cho $0 < \eta \le 1$. Với $m$ lớn, $\mu_{(1 + \eta) p_c} > 1 - \varepsilon$ và $\mu_{(1 - \eta) p_c} < \varepsilon$, nên $W(\varepsilon) < 2 \eta p_c$. Vì $\eta$ tùy ý, $W(\varepsilon)/p_c \to 0$.

Với $p_c > \frac{1}{2}$, hai định nghĩa khác nhau: D4 so sánh với $p_c$, còn chương này so sánh với $1 - p_c$. Hàm AND của $n$ bit, $A = \{1\}$, có $\mu_p = p^n$ và $p_c = 2^{-1/n} \to 1$. Theo nghĩa của D4, $p_c$ là một ngưỡng sắc: $(1 + \eta) p_c > 1$ với $n$ lớn, nên điều kiện thứ hai là rỗng, và $((1 - \eta) p_c)^n \to 0$. Theo nghĩa của chương này, ngưỡng là thô (@exr:shth-and). D4 cũng gọi một hàm ngưỡng là *thô* nếu, sai khác một thừa số hằng, nó không phải là một ngưỡng sắc. Cách dùng đó nói về các hàm ngưỡng, không nói về một dãy cửa sổ.
:::

## Tính chất đồ thị

Một tính chất đồ thị trên $n$ đỉnh là một tập các điểm có $N = \binom{n}{2}$ bit, mỗi bit cho một cặp. Mỗi hoán vị của các đỉnh cảm sinh một hoán vị của các cặp, và một tính chất đồ thị được giữ nguyên bởi mọi hoán vị như vậy. Các hoán vị này đưa một cặp bất kỳ đến một cặp bất kỳ khác (@exr:shth-transitive), nên một tính chất đồ thị tăng không tầm thường (@def:gnp-monotone) là một tập trên bắc cầu trên $N$ bit. Một tính chất giảm là phần bù của một tính chất tăng. @thm:shth-friedgut-kalai áp dụng được với $N$ thay cho $n$, và $\ln N = 2 \ln n + \ln((n - 1)/(2n))$, nên $\ln N/\ln n \to 2$.

::: corollary cor:shth-graphs (Tính chất đồ thị) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Với mỗi $n \ge 2$, cho $A_n$ là một tính chất đồ thị tăng không tầm thường trên $n$ đỉnh. Nếu $\ln(1/\lambda_c(A_n)) = o(\ln n)$, thì $(A_n)$ có một ngưỡng sắc.
:::

::: proof
Tính chất này là bắc cầu trên $N = \binom{n}{2}$ bit, và $\ln(1/\lambda_c)/\ln N \to 0$ vì $\ln N \ge \ln n$ với $n \ge 3$. Áp dụng @cor:shth-sharp.
:::

Nhiều tính chất có $\ln(1/p_c)/\ln n \to a$ với một $a > 0$ nào đó. Tính chất chứa một tam giác có $p_c \approx 1.61/n$ và tính liên thông có $p_c \approx \ln n/n$, cả hai đều với $a = 1$. Khi đó $\ln(1/p_c)/\ln N \to a/2$, và @thm:shth-friedgut-kalai chỉ cho $\limsup W(\varepsilon)/p_c \le 160 \, a \ln(1/\varepsilon)$. Định lý không phân biệt được tam giác với tính liên thông; mục tiếp theo làm được điều đó.

Sách của O'Donnell chứng minh một dạng của định lý với $0 < \varepsilon < \frac{1}{4}$, với một hằng số phổ dụng mà sách không nêu ra. Sách ghi công định lý này cho Friedgut và Kalai [@odonnell2014, Theorem 10.29] [@friedgutkalai1996]. Bourgain và Kalai đã thông báo một cửa sổ ngắn hơn cho các tính chất đồ thị [@bourgainkalai1998]. Với mỗi $\delta > 0$ có một hằng số $C_\delta$ sao cho mỗi tính chất đồ thị tăng không tầm thường trên $n$ đỉnh có $W(\varepsilon) \le C_\delta \ln(1/\varepsilon)/(\ln n)^{2 - \delta}$. Đây là cận cho độ dài của cửa sổ, không phải cho thương của nó với $\lambda_c$. Hai ông nói thêm rằng số mũ $2$ là đúng: tính chất “chứa một clique có kích thước khoảng $\ln n$” có cửa sổ cỡ $1/(\ln n)^2$. Ta không chứng minh điều này. Chúng tôi đã đọc bản thông báo, không đọc toàn văn bài báo [@bourgainkalai1997].

::: check chk:shth-friedgut-kalai

1. Một tập trên bắc cầu trên $n = 10^{9}$ bit có $p_c = \frac{1}{2}$. @eq:shth-fk cho gì với $W(0.1)$? Cận này có dùng được không?
2. Trong Bước 4, vì sao $k \ge 1$, và vì sao chứng minh cần $\min(1, kq)$?
3. Tìm $A^*$ với hàm đa số của $3$ bit và với tập các điểm có $x_1 = x_2 = 1$.
:::
