---
title: "Phép loại bỏ với một hàm kẹp"
source: content/C13-monte-carlo-methods/02-generating-random-variables/04-rvgn-rejection.md
source_hash: "375050de"
translator: agent
reviewed_by: ""
---

[[rejection-sampler|Bộ lấy mẫu loại bỏ]] của P1 (@def:rejection-sampler) cần một mật độ $g$ mà ta lấy mẫu được và một hằng số $M$ với $f \le M g$, như trong @eq:sim-envelope. Một vòng chấp nhận $Y \sim g$ khi $V M g(Y) \le f(Y)$ với một biến đều $V$. Theo @thm:rejection-correct, đầu ra có mật độ $f$, và số vòng $N$ có phân phối hình học với kỳ vọng $M$. Mục này làm cho phép loại bỏ rẻ hơn, rồi xây dựng một hàm bao cho cả một họ mật độ.

## Hàm kẹp

Mỗi vòng tính $f(Y)$, và việc tính $f$ thường tốn hơn phần còn lại của vòng. Một cận dưới của $f$ dễ tính có thể quyết định phần lớn các vòng.

::: definition def:rvgn-squeeze (Hàm kẹp) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $f \le M g$ như trong @eq:sim-envelope. Một **hàm kẹp** (squeeze) là một hàm đo được $s$ với $0 \le s \le f$. Bộ lấy mẫu loại bỏ với hàm kẹp $s$ chạy mỗi vòng như sau: lấy $Y$ và $V$; nếu $V M g(Y) \le s(Y)$, chấp nhận $Y$ mà không tính $f$. Trong trường hợp ngược lại, nó tính $f(Y)$, và chấp nhận $Y$ khi $V M g(Y) \le f(Y)$.
:::

::: proposition prop:rvgn-squeeze (Hàm kẹp chỉ thay đổi chi phí) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $f$ là một mật độ với $f \le M g$, và cho $s$ là một hàm kẹp.

1. Trong mỗi vòng, bộ lấy mẫu có hàm kẹp đưa ra cùng quyết định với bộ lấy mẫu thông thường. Vậy đầu ra của nó có mật độ $f$, và số vòng của nó có cùng phân phối.
2. Số lần tính $f$ trung bình là $M - \int s(x) \, dx$.
:::

::: proof
1. Vì $s \le f$, biến cố $\{ V M g(Y) \le s(Y) \}$ là một phần của biến cố $\{ V M g(Y) \le f(Y) \}$. Vậy một vòng mà hàm kẹp chấp nhận cũng được phép kiểm tra thông thường chấp nhận, và một vòng mà hàm kẹp không quyết định được thì phép kiểm tra thông thường quyết định.
2. Cho $(Y_r, V_r)$, $r = 1, 2, \dots$, là các cặp độc lập của các vòng, và cho $\xi_r$ là hàm chỉ thị của $\{ V_r M g(Y_r) > s(Y_r) \}$. Ở chỗ $g = 0$ ta có $f = 0$, nên $s = 0$. Do đó
$$ \mathbb{E} \xi_r = 1 - \int \frac{s(y)}{M g(y)} \, g(y) \, dy = 1 - \frac{1}{M} \int s(y) \, dy . $$
Bộ lấy mẫu tính $f$ ở vòng $r$ khi $N \ge r$ và $\xi_r = 1$. Biến cố $\{ N \ge r \}$ chỉ phụ thuộc vào các vòng $1, \dots, r - 1$, nên nó độc lập với $\xi_r$. Theo định lý Tonelli cho chuỗi, số lần tính trung bình là
$$ \sum_{r \ge 1} \mathbb{P}(N \ge r) \, \mathbb{E} \xi_r = \mathbb{E} N \Big( 1 - \frac{1}{M} \int s \Big) = M - \int s . $$
:::

Vậy một hàm kẹp nên chứa được càng nhiều diện tích càng tốt. Hàm kẹp tốt nhất $s = f$ cho $M - 1$ lần tính: một lần cho mỗi vòng bị loại bỏ.

::: example ex:rvgn-half-normal-squeeze (Phân phối nửa chuẩn với một hàm kẹp)
Trong @sec:rvgn-opening, phép kiểm tra là $V \le e^{-t}$ với $t = (Y - 1)^2 / 2$. Vì $e^{-t} \ge 1 - t$, phép kiểm tra $V \le 1 - t$ chấp nhận mà không cần hàm mũ. Theo ngôn ngữ của @def:rvgn-squeeze, hàm kẹp là $s(y) = M e^{-y} \max(0, 1 - (y - 1)^2 / 2)$. Một phép tính tích phân số cho $\int s = 0.9417871451$. Vậy hàm kẹp quyết định một vòng với xác suất $\int s / M = 0.7159$, và bộ lấy mẫu trung bình tính hàm mũ $M - \int s = 0.3737021019$ lần cho mỗi mẫu, thay vì $M = 1.3155$ lần. Với $10^6$ mẫu từ hạt giống $41$, chương trình của chúng tôi đo được $1.31596 \pm 0.00064$ vòng và $0.37433 \pm 0.00069$ lần tính cho mỗi mẫu.
:::

Hàm HalfNormalSqueeze của rejection.go cài đặt ví dụ này, và @fig:rvgn-squeeze minh họa nó.

::: figure fig:rvgn-squeeze {fig=c13-rvgn-squeeze width=0.8}
Mật độ nửa chuẩn $f$, hàm bao $M e^{-x}$ và hàm kẹp $s$ của @ex:rvgn-half-normal-squeeze trên $[0, 4]$. Một đề xuất nằm dưới $s$ được chấp nhận ngay. Một đề xuất nằm giữa $s$ và $f$ cần đến hàm mũ và được chấp nhận. Một đề xuất nằm giữa $f$ và hàm bao bị loại bỏ. Ba diện tích là $0.9418$, $0.0582$ và $0.3155$.
:::

## Một hàm bao cho mọi mật độ lõm loga

Việc tìm $g$ và $M$ tốn công cho mỗi mật độ mới. Với một họ mật độ, có một công thức chung duy nhất. Một mật độ $f$ trên $\mathbb{R}$ là lõm loga khi $\log f$ là hàm lõm, với quy ước $\log 0 = -\infty$. Các phân phối chuẩn, phân phối mũ và các phân phối gamma có tham số hình dạng ít nhất bằng $1$ là các ví dụ. Devroye đưa ra cận sau [@devroye1986, Section VII.2].

::: proposition prop:rvgn-log-concave-envelope (Một hàm bao cho các mật độ lõm loga) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $f$ là một mật độ lõm loga trên $\mathbb{R}$ với một mốt $m$, tức là $f(m) = \sup f$, và đặt $c = f(m)$. Khi đó
$$ f(x) \le c \min\big( 1, e^{1 - c \lvert x - m \rvert} \big) \quad \text{với mọi } x \in \mathbb{R} , $$
và vế phải có tích phân bằng $4$. Vậy phép loại bỏ từ hàm bao này chấp nhận với xác suất $\frac14$.
:::

Định lý 2.1 của ông xét trường hợp $m = 0$ và $c = 1$, và trường hợp tổng quát suy ra bằng phép đổi biến $x \mapsto m + x/c$. Ta chứng minh trực tiếp trường hợp tổng quát.

::: proof
Cố định $x > m$ với $f(x) > 0$; khi $f(x) = 0$ thì không có gì phải chứng minh, và $x < m$ là trường hợp đối xứng. Đặt $t = x - m$ và $r = \log(c / f(x)) \ge 0$. Với $y \in [m, x]$, tính lõm của $\log f$ cho
$$ f(y) \ge c \, e^{-r (y - m)/t} . $$
Lấy tích phân trên $[m, x]$. Vì $f$ là một mật độ, ta có $1 \ge c t (1 - e^{-r}) / r$ khi $r > 0$, và $1 \ge c t$ khi $r = 0$. Ta có $r / (1 - e^{-r}) \le r + 1$, vì bất đẳng thức này tương đương với $(1 + r) e^{-r} \le 1$, là điều đúng vì $e^{r} \ge 1 + r$. Vậy trong cả hai trường hợp $c t \le 1 + r$, tức là $f(x) = c e^{-r} \le c e^{1 - c t}$. Cùng với $f \le c$, ta được cận cần chứng minh. Hàm bao bằng $c$ trên $[m - 1/c, m + 1/c]$, với tích phân $2$, và mỗi đuôi có tích phân $\int_{1/c}^\infty c e^{1 - c u} \, du = 1$.
:::

Hàm bao này dễ lấy mẫu. Với xác suất $\frac12$, lấy một điểm đều của $[m - 1/c, m + 1/c]$; trong trường hợp ngược lại, lấy $m \pm (1 + E)/c$ với $E \sim \operatorname{Exp}(1)$ và một dấu công bằng. Với phân phối chuẩn, $c = (2\pi)^{-1/2}$, và hàm LogConcave của chúng tôi cần $3.99411 \pm 0.00346$ vòng cho mỗi mẫu, từ $10^6$ mẫu với hạt giống $42$. Hằng số $4$ đúng cho mọi mật độ lõm loga, nhưng một hàm bao được tinh chỉnh như hàm bao của @sec:rvgn-opening, với $M = 1.3155$, chỉ cần khoảng một phần ba số vòng đó.

::: check chk:rvgn-rejection

1. Trong @prop:rvgn-squeeze, số lần tính $f$ trung bình bằng bao nhiêu khi $s = 0$?
2. Mật độ Cauchy có lõm loga không?
3. Tại sao chứng minh của @prop:rvgn-log-concave-envelope cần $f$ là một mật độ, mà không chỉ cần $f$ lõm loga?
:::
