---
title: "Bài tập"
source: content/D9-boolean-functions/08-sharp-thresholds/exercises.md
source_hash: "e5eee7a4"
translator: agent
reviewed_by: ""
---

::: exercise exr:shth-and {level=1}
Cho $A = \{1\}$ trong $\{0, 1\}^n$, hàm AND của $n$ bit. Tìm $\mu_p(A)$ và đạo hàm của nó, và kiểm tra @eq:shth-margulis-russo. Tìm $p_c$ và $W(\varepsilon)$, và chỉ ra rằng $W(\varepsilon)/\lambda_c \to \ln((1 - \varepsilon)/\varepsilon)/\ln 2$.
:::

::: exercise exr:shth-dictator {level=1}
Cho $A = \{ x : x_1 = 1 \}$ trong $\{0, 1\}^n$. Tìm mọi hệ số lệch $p$ của $1_A$ và mọi $\operatorname{Inf}_i^{(p)}[A]$. Kiểm tra @cor:shth-influence-fourier, và chỉ ra rằng phần 1 của @cor:shth-window là một đẳng thức.
:::

::: exercise exr:shth-phi {level=1}
Cho $p = \frac{1}{4}$. Viết $x_1 x_2$ trên $\{0, 1\}^2$ trong cơ sở $\varphi_S$, và kiểm tra đẳng thức Parseval cho nó.
:::

::: exercise exr:shth-or-coefficients {level=2}
Cho $A$ là hàm OR của $n$ bit, $f = 1_A$ và $0 < p < 1$. Dùng $1 - x_i = (1 - p) - \sigma \varphi(x_i)$ để tìm mọi hệ số lệch $p$ của $f$. Kiểm tra @cor:shth-influence-fourier với $\operatorname{Inf}_i^{(p)}[A] = (1 - p)^{n - 1}$.
:::

::: exercise exr:shth-signed {level=2}
Cho $A \subseteq \{0, 1\}^n$ là một tập bất kỳ, $f = 1_A$ và $0 < p < 1$. Chỉ ra rằng $\frac{d}{dp} \mu_p(A) = \sigma^{-1} \sum_{i = 1}^n \hat{f}(\{i\})$, với các hệ số tại giá trị $p$ này. Kiểm tra công thức với hàm OR loại trừ của hai bit.
:::

::: exercise exr:shth-union {level=1}
Chỉ ra rằng @lem:shth-union là một đẳng thức với hàm OR của $n$ bit khi thay $\min(1, kq)$ bằng $r = 1 - (1 - q)^k$. Sau đó cho $A = \{ x : x_1 = x_2 = 1 \}$ trên $2$ bit, $k = 2$ và $q = \frac{1}{2}$, và chỉ ra rằng $1 - \mu_r(A) < (1 - \mu_q(A))^k$.
:::

::: exercise exr:shth-transitive {level=2}
Cho $n \ge 2$ và $N = \binom{n}{2}$.

1. Chỉ ra rằng các hoán vị của $n$ đỉnh đưa một cặp bất kỳ đến một cặp bất kỳ khác.
2. Chỉ ra rằng $n$ phép quay $v \mapsto v + c \bmod n$ của các đỉnh có $\lfloor n/2 \rfloor$ quỹ đạo trên các cặp. Với những $n$ nào thì nhóm này bắc cầu trên các cặp?
3. Chỉ ra rằng $n^2/4 \le N < n^2/2$, và $\ln N/\ln n \to 2$.
:::

::: exercise exr:shth-no-symmetry {level=2}
Cho $1 \le k \le n$ và $A = \{ x : x_1 = \dots = x_k = 1 \}$. Tính $p(1 - p) \mathbf{I}^{(p)}[A]$ và $\mu(1 - \mu)$. Chỉ ra rằng thương của chúng không phụ thuộc vào $n$, nên @eq:shth-kkl sai khi $n$ lớn. Phần nào của chứng minh của @thm:shth-kkl không còn đúng? Chỉ ra thêm rằng với $k$ cố định, dãy có một ngưỡng thô.
:::

::: exercise exr:shth-tribes {level=2}
Cho $A$ là hàm bộ lạc gồm $s$ khối có độ rộng $w$, như trong @sec:shth-kkl, với $w$ cố định và $s \to \infty$.

1. Chỉ ra rằng $s \, p_t^w \to \ln(1/(1 - t))$ và $p_t/p_c \to (\log_2(1/(1 - t)))^{1/w}$. Tính giới hạn của $W(0.1)/p_c$ với $w = 1$, $2$ và $3$.
2. Chỉ ra rằng $\mu'(p_c) = w \, s(2^{1/s} - 1)/(2 p_c)$ và $\ln(1/p_c)/\ln n \to 1/w$. Suy ra giới hạn $\frac{1}{2} \ln 2$ của @sec:shth-kkl.
:::

::: exercise exr:shth-runs {level=2}
Cho $r = \lceil \log_2 n \rceil$ và cho $A \subseteq \{0, 1\}^n$ là tập các điểm có $r$ số một liên tiếp, với các bit nằm trên một vòng tròn. Chỉ ra rằng $\mu_{1/4}(A) \le n 4^{-r} \le 1/n$, nên $p_c > \frac{1}{4}$ với $n \ge 3$. Dùng $\lfloor n/r \rfloor$ khối rời nhau để chỉ ra $p_c < \frac{3}{4}$ với $n$ lớn. Kết luận rằng dãy có một ngưỡng sắc.
:::

::: exercise exr:shth-hamilton-six {level=2 compute=true}
Bằng một chương trình chạy trên cả $2^{15}$ đồ thị, đếm các đồ thị trên $6$ đỉnh được gán nhãn có một chu trình Hamilton theo số cạnh của chúng. Kiểm tra rằng có $60$ đồ thị như vậy với $6$ cạnh, và có $12$ chu trình Hamilton trên $5$ đỉnh. Tìm $p_c$ và $W(0.1)$.
:::

::: exercise exr:shth-triangle-second {level=3}
Cho $X$ là số tam giác trong $G(n, p)$ và $M = \binom{n}{3}$.

1. Chỉ ra rằng $\mathbb{E} X = M p^3$ và $\mathbb{E}[X^2] \le \mathbb{E} X + 3M(n - 3) p^5 + (\mathbb{E} X)^2$.
2. Dùng $\Pr[X > 0] \ge (\mathbb{E} X)^2/\mathbb{E}[X^2]$ để chỉ ra rằng $\liminf \mu_{c/n}(T_n) \ge a/(1 + a)$ với $a = c^3/6$.
3. Cùng với phần 1 của @prop:shth-triangle, chỉ ra $\liminf n W(\varepsilon) \ge (6 \ln(1/\varepsilon))^{1/3} - (6\varepsilon/(1 - \varepsilon))^{1/3}$. Tính số này với $\varepsilon = 0.1$, và chỉ ra rằng ngưỡng là thô mà không cần @prop:gnp-cycles-poisson.
:::

::: exercise exr:shth-isoperimetric {level=4 source=odonnell2014}
Cho $A \subseteq \{0, 1\}^n$ là một tập trên và $0 < p < 1$, với $0 \log_p 0 = 0$. Chứng minh rằng $p \, \frac{d}{dp} \mu_p(A) \ge \mu \log_p \mu$, trong đó $\mu = \mu_p(A)$. Sách của O'Donnell có một dạng của bất đẳng thức này cho mọi tập, với $\min(\mu, 1 - \mu)$ thay cho $\mu$ và một số hạng sai số khi $p \to 0$ [@odonnell2014, Exercise 10.27(c)].

1. Kiểm tra nó với $n = 0$.
2. Tách $A$ theo bit cuối cùng thành các tập trên $A_0 \subseteq A_1$ trên $n - 1$ bit, với $a = \mu_p(A_0) \le b = \mu_p(A_1)$. Chỉ ra rằng bước quy nạp suy ra từ $D(a) \ge 0$, trong đó, với $m = (1 - p) a + p b$,
$$ D(a) = m \ln m - (1 - p) a \ln a - p b \ln b - p (b - a) \ln p . $$
3. Chỉ ra rằng $D(0) = D(b) = 0$ và $D$ lõm trên $(0, b]$.
4. Chỉ ra rằng dấu bằng xảy ra với $A = \{ x : x_i = 1 \text{ với } i \in S \}$.
:::

::: exercise exr:shth-compare {level=2}
Cho $A$ là một tập trên khác rỗng và $0 < p < q < 1$. Dùng @exr:shth-isoperimetric để chỉ ra rằng $\mu_p(A) \le \mu_q(A)^{\ln p/\ln q}$. Bất đẳng thức này cho gì với $p = q^2$, và khi nào nó là một đẳng thức?
:::

::: exercise exr:shth-lean {level=2 lean=true}
Chứng minh trong Lean với Mathlib công thức Margulis-Russo cho hai bit, theo tọa độ $p$ của bit thứ nhất. Ở đây $a$, $b$, $c$ và $d$ là các giá trị của một hàm tại $00$, $10$, $01$ và $11$.

```lean
import Mathlib

def mu2 (a b c d p q : ℝ) : ℝ :=
  (1 - p) * (1 - q) * a + p * (1 - q) * b + (1 - p) * q * c + p * q * d

theorem russo_two_bits (a b c d q p : ℝ) :
    HasDerivAt (fun p => mu2 a b c d p q) ((1 - q) * (b - a) + q * (d - c)) p := by
  sorry
```
:::

## Cùng trao đổi

- Bài báo của Friedgut và Kalai có tiêu đề “Every monotone graph property has a sharp threshold” (Mọi tính chất đồ thị đơn điệu đều có ngưỡng sắc). Dùng tam giác và @cor:shth-graphs để nói tiêu đề này có nghĩa là gì.
- Vì sao chương này so sánh cửa sổ với $\lambda_c$ mà không so sánh với $p_c$? Dùng hàm AND và hàm OR.
- *Dạy lại cho người khác.* Giải thích trong mười phút vì sao tính đối xứng làm cho một ngưỡng trở thành sắc: trước hết là công thức Margulis-Russo, sau đó là @thm:shth-kkl, rồi đến phép lấy tích phân của logit. Dùng hàm đa số của $101$ bit làm ví dụ.
