---
title: "Sự bão hòa, và sự hội tụ chậm"
source: content/N23-special-functions-asymptotics-approximation/13-jackson-and-bernstein/08-jkbn-saturation.md
source_hash: "3e84db80"
translator: agent
reviewed_by: ""
---

## Một phương pháp có giới hạn

Sai số của các đa thức Bernstein có cỡ $\frac1n$ đối với $x^2$, và không có cỡ nhỏ hơn đối với bất kỳ hàm nào không phải là hàm bậc nhất (@exr:jkbn-bernstein-saturation). Các trung bình Fejér cho thấy cùng một hiện tượng. Gọi $\sigma_n f = \frac{1}{n+1} \sum_{k=0}^n S_k f$ là trung bình của các tổng riêng của chuỗi Fourier (@def:fejr-cesaro-mean). Đó là một hàm của $\mathcal{T}_n$, và $\sigma_n f \to f$ đều (@thm:fejr-fejer).

::: proposition prop:jkbn-saturation (Sự bão hòa của các trung bình Fejér) {lean="none: Mathlib có sự hội tụ của các trung bình Fejér và không có tốc độ nào; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $f$ là một hàm liên tục có chu kỳ $2\pi$.

1. Nếu $\lVert \sigma_n f - f \rVert = o(\frac1n)$ khi $n \to \infty$, thì $f$ là hằng số.
2. Nếu $\sum_{k \in \mathbb{Z}} |k| \, |\hat f(k)| < \infty$, thì $\lVert \sigma_n f - f \rVert \le \frac{1}{n+1} \sum_{k \in \mathbb{Z}} |k| \, |\hat f(k)|$.
:::

::: proof
Trung bình $\sigma_n f$ có các hệ số Fourier $(1 - \frac{|k|}{n+1}) \hat f(k)$ với $|k| \le n$ và 0 với $|k| > n$.

1. Cho $k \ne 0$ và $n \ge |k|$. Hệ số Fourier của $\sigma_n f - f$ tại $k$ là $-\frac{|k|}{n+1} \hat f(k)$, và giá trị tuyệt đối của hệ số này không vượt quá $\lVert \sigma_n f - f \rVert$. Vậy $|k| \, |\hat f(k)| \le (n+1) \lVert \sigma_n f - f \rVert \to 0$, và $\hat f(k) = 0$. Một hàm liên tục được xác định bởi các hệ số Fourier của nó (@thm:ltwo-parseval-fejer). Vậy $f$ là hằng số $\hat f(0)$.
2. Điều kiện này kéo theo $\sum |\hat f(k)| < \infty$. Vậy $f$ là tổng của chuỗi Fourier của nó (@thm:fser-absolute-convergence), và ta cộng các giá trị tuyệt đối của các hệ số của $\sigma_n f - f$. Các giá trị này là $\frac{|k|}{n+1} |\hat f(k)|$ với $|k| \le n$, và $|\hat f(k)| \le \frac{|k|}{n+1} |\hat f(k)|$ với $|k| > n$.
:::

Chẳng hạn, phần 2 đúng với mỗi $f$ có hai đạo hàm liên tục. Khi đó $f''$ có các hệ số $c_k = -k^2 \hat f(k)$, và $|k| \, |\hat f(k)| = \frac{|c_k|}{|k|} \le \frac12 \big( |c_k|^2 + \frac{1}{k^2} \big)$ với $k \ne 0$. Tổng theo $k$ là hữu hạn theo đẳng thức Parseval (@thm:ltwo-parseval-fejer). Với $f(t) = \cos t$, sai số là $\frac{1}{n+1}$, còn $E_n^*(f) = 0$ với $n \ge 1$.

::: definition def:jkbn-saturation (Sự bão hòa) {lean="none: Mathlib không có khái niệm bão hòa; định nghĩa này sẽ có cùng với tệp Lean của tập này"}
Cho $A_1, A_2, \dots$ là các ánh xạ tuyến tính từ một không gian các hàm liên tục vào chính nó, và cho $\phi_n > 0$ với $\phi_n \to 0$. Dãy này *bão hòa* với bậc $\phi_n$ nếu hai điều sau đúng.

1. Nếu $\lVert A_n f - f \rVert = o(\phi_n)$, thì $A_n f = f$ với mọi $n$.
2. Có một $f$ với $\lVert A_n f - f \rVert = O(\phi_n)$ và $A_n f \ne f$ với một $n$ nào đó.

**Lớp bão hòa** (saturation class) là tập mọi $f$ với $\lVert A_n f - f \rVert = O(\phi_n)$.
:::

Vậy các trung bình Fejér bão hòa với bậc $\frac1n$. Lớp bão hòa của chúng chứa mọi hàm có hai đạo hàm liên tục. Các đa thức Bernstein cũng bão hòa với bậc $\frac1n$. Nếu $n(B_n f - f) \to 0$ đều, thì $f$ là hàm bậc nhất (@exr:jkbn-bernstein-saturation), và $B_n f = f$ với $f$ là hàm bậc nhất.

Xấp xỉ tốt nhất không có sự bão hòa: $E_n^*(f)$ có thể tiến tới 0 nhanh tùy ý, chẳng hạn đối với các đa thức lượng giác. Vậy một phương pháp tuyến tính đơn giản có thể thua xấp xỉ tốt nhất đúng ở những hàm trơn nhất.

## Sự hội tụ chậm

Theo chiều kia thì không có giới hạn nào cả.

::: theorem thm:jkbn-lethargy (Định lý Bernstein về sự hội tụ chậm) {lean="none: Mathlib không có định lý như vậy; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $\varepsilon_0, \varepsilon_1, \dots$ là các số dương với $\varepsilon_n \to 0$. Có một $f \in C[-1, 1]$ sao cho $E_n(f) \ge \varepsilon_n$ với mọi $n \ge 0$.
:::

Đây là **định lý về sự hội tụ chậm tùy ý** (lethargy theorem).

::: proof
Đặt $\varepsilon_n' = \sup_{j \ge n} \varepsilon_j$. Các số này không tăng và tiến tới 0, và $\varepsilon_n' \ge \varepsilon_n$. Đặt
$$ a_0 = \varepsilon_0' - \varepsilon_1' , \qquad a_k = \varepsilon_{3^{k-1}}' - \varepsilon_{3^k}' \quad (k \ge 1) , \qquad f = \sum_{k=0}^\infty a_k T_{3^k} . $$
Khi đó $a_k \ge 0$ và $\sum a_k = \varepsilon_0'$. Vì $|T_{3^k}| \le 1$ trên $[-1, 1]$, chuỗi hội tụ đều, và $f$ liên tục.

*Giá trị của $E_n(f)$.* Gọi $m \ge 0$ là số nguyên nhỏ nhất với $3^m > n$, và đặt $p = \sum_{k < m} a_k T_{3^k} \in \mathcal{P}_n$. Đặt $x_j = \cos \frac{j\pi}{3^m}$ với $0 \le j \le 3^m$. Với $k \ge m$, số $3^{k-m}$ là số lẻ, nên $T_{3^k}(x_j) = \cos (3^{k-m} j \pi) = (-1)^j$. Do đó
$$ (f - p)(x_j) = (-1)^j \sum_{k \ge m} a_k . $$
Có $3^m + 1 \ge n + 2$ điểm như vậy. Vậy $E_n(f) \ge \sum_{k \ge m} a_k$ theo @prop:chba-lower-bound, và $p$ cho thấy dấu bằng xảy ra.

*Cận.* Với $n = 0$ ta có $m = 0$ và $E_0(f) = \varepsilon_0'$. Với $n \ge 1$ ta có $m \ge 1$ và $E_n(f) = \varepsilon_{3^{m-1}}' \ge \varepsilon_n'$, vì $3^{m-1} \le n$.
:::

Định lý Weierstrass nói rằng $E_n(f) \to 0$ với mỗi hàm liên tục $f$. Định lý về sự hội tụ chậm tùy ý nói rằng không có điều gì mạnh hơn đúng cho tất cả các hàm này. Theo định lý Jackson, một hàm $f$ chậm như vậy có một môđun liên tục cũng tiến tới 0 một cách chậm chạp.

::: example ex:jkbn-slow (Một hàm chậm)
Lấy $\varepsilon_n = \frac{1}{\ln(n + 3)}$. Khi đó $E_n(f) \ge \frac{1}{\ln (n + 3)}$ với mọi $n$. Để có sai số $0.05$, ta cần $\ln(n + 3) \ge 20$, tức là một bậc ít nhất là $4.8 \cdot 10^8$.
:::

::: check chk:jkbn-saturation
1. Với những $f$ nào thì $\lVert \sigma_n f - f \rVert \le \frac{1}{n^2}$ với mọi $n \ge 1$?
2. Vì sao chứng minh của @thm:jkbn-lethargy dùng các lũy thừa của 3 mà không dùng các lũy thừa của 2?
:::
