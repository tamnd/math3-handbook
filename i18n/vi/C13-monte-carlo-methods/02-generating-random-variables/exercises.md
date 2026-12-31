---
title: "Bài tập"
source: content/C13-monte-carlo-methods/02-generating-random-variables/exercises.md
source_hash: "f617a63b"
translator: agent
reviewed_by: ""
---

::: exercise exr:rvgn-weibull {level=1}
Phân phối Weibull với tham số hình dạng $k > 0$ có hàm phân phối $F(x) = 1 - e^{-x^k}$ với $x \ge 0$. Hãy tìm $F^{-1}$, và tính mẫu ứng với $u = 0.5$ và $k = 2$.
:::

::: exercise exr:rvgn-geometric {level=1}
Cho $0 < p < 1$ và $U$ đều trên $(0, 1]$. Chỉ ra rằng $\lfloor \log U / \log(1 - p) \rfloor$ nhận giá trị $j \ge 0$ với xác suất $p (1 - p)^j$.
:::

::: exercise exr:rvgn-half-normal-rate {level=1}
Dùng hàm bao $\theta e^{-\theta x}$ cho mật độ nửa chuẩn $2 \varphi(x)$. Hãy tìm hằng số nhỏ nhất $M(\theta)$, và chỉ ra rằng $\theta = 1$ làm nó nhỏ nhất. Chỉ ra rằng khi đó tỉ lệ chấp nhận là $0.760173$.
:::

::: exercise exr:rvgn-exp-region {level=1}
Cho $h(x) = e^{-x}$ với $x \ge 0$. Chỉ ra rằng $C_h$ có diện tích $\frac12$ và nằm trong $[0, 1] \times [0, 2/e]$. Hãy tìm tỉ lệ chấp nhận của phương pháp tỉ số các biến đều với hình chữ nhật này.
:::

::: exercise exr:rvgn-box-muller {level=2}
Dùng @prop:rvgn-sphere với $d = 2$ để chứng minh phương pháp Box-Muller: với $U, V$ đều độc lập trên $(0, 1]$, các số $\sqrt{-2 \log U} \cos(2 \psi V)$ và $\sqrt{-2 \log U} \sin(2 \psi V)$ độc lập và có phân phối $\mathcal{N}(0, 1)$.
:::

::: exercise exr:rvgn-randu-recurrence {level=2}
Chỉ ra rằng mọi dãy RANDU thỏa mãn $x_{k+2} \equiv 6 x_{k+1} - 9 x_k \pmod{2^{31}}$. Hệ thức này cho vectơ $c$ nào của @thm:rvgn-lcg-lattice?
:::

::: exercise exr:rvgn-taylor-squeeze {level=2}
Với mật độ nửa chuẩn $f(x) = 2 \varphi(x)$, dùng $e^{-t} \ge 1 - t$ để chỉ ra rằng $s(x) = 2 \varphi(0) \max(0, 1 - x^2/2)$ là một hàm kẹp. Hãy tìm $\int s$ và số lần tính $f$ trung bình với hàm bao của @sec:rvgn-opening. Hãy so sánh với @ex:rvgn-half-normal-squeeze.
:::

::: exercise exr:rvgn-cauchy-ratio {level=2}
Chỉ ra rằng $C_h$ với $h(x) = 1 / (1 + x^2)$ là nửa hình tròn $\{ u > 0, \ u^2 + v^2 \le 1 \}$. Hãy kiểm tra phần 1 của @thm:rvgn-ratio-of-uniforms.
:::

::: exercise exr:rvgn-beta {level=2}
Cho $X \sim \operatorname{Gamma}(a)$ và $Y \sim \operatorname{Gamma}(b)$ độc lập. Chỉ ra rằng $X / (X + Y)$ có phân phối beta với các tham số $a$ và $b$, và nó độc lập với $X + Y$.
:::

::: exercise exr:rvgn-sphere-angles {level=2}
Cho $\Theta$ đều trên $S^2$. Dùng @exr:rvgn-beta để chỉ ra rằng $\Theta_3^2$ có phân phối $\operatorname{Beta}(\frac12, 1)$, rồi suy ra rằng $\Theta_3$ đều trên $[-1, 1]$. Chỉ ra rằng một góc cực đều trong $[0, \psi]$ cho $\mathbb{P}(\lvert \Theta_3 \rvert > 0.9) = 2 \arccos(0.9) / \psi$.
:::

::: exercise exr:rvgn-reservoir-count {level=2}
Trong @prop:rvgn-reservoir, chỉ ra rằng mỗi phần tử $x_t$ cuối cùng nằm trong các ô với xác suất $k / n$. Chỉ ra rằng $k \log \frac{n+1}{k+1} \le k (H_n - H_k) \le k \log \frac{n}{k}$.
:::

::: exercise exr:rvgn-three-samplers {level=2 compute=true}
Chạy phương pháp Box-Muller, phương pháp tỉ số các biến đều và ziggurat của examples/C13/rng, mỗi phương pháp cho $10^6$ giá trị. Hãy đo thời gian cho mỗi giá trị và tỉ lệ chấp nhận của mỗi vòng, kèm theo sai số chuẩn và hạt giống. Hãy so sánh với $0.7306$ và $0.9878$.
:::

::: exercise exr:rvgn-planes-2d {level=3}
Cho $m = 2^{31} - 1$, là một số nguyên tố, và $d = 2$. Chỉ ra rằng các cặp của một bộ sinh nhân tính nằm trên ít hơn $65536$ đường thẳng. Sau đó chỉ ra rằng với $a = 16807$, giá trị nhỏ nhất của $\lvert c_1 \rvert + \lvert c_2 \rvert$ trên các $c \ne 0$ với $c_1 + c_2 a \equiv 0 \pmod m$ là $16808$.
:::

::: exercise exr:rvgn-ppp-disc {level=3}
Cho $D$ là hình tròn đơn vị. Dùng @prop:ppp-conditional để lấy mẫu một quá trình điểm Poisson trên $D$ với cường độ $\rho \lambda$. Chỉ ra rằng $(\sqrt{U} \cos 2 \psi V, \sqrt{U} \sin 2 \psi V)$ đều trên $D$ với $U, V$ đều độc lập.
:::

::: exercise exr:rvgn-ziggurat-unique {level=4 source=marsaglia2000}
Cho $f$ như trong @eq:rvgn-ziggurat-layers với $f(0) = 1$. Với $r > 0$, cho $v(r) = r f(r) + \int_r^\infty f$, và tính $x_{N-2}, \dots, x_1$ theo chiều đi xuống từ $f(x_{i-1}) = f(x_i) + v / x_i$. Chỉ ra rằng có đúng một $r$ cho $f(x_1) + v / x_1 = 1$.
:::

::: exercise exr:rvgn-lean-uniform {level=2 lean=true}
Chỉ ra trên giấy rằng phân phối đều trên $\{0, \dots, n - 1\}$ có kỳ vọng $(n - 1)/2$. Sau đó chứng minh trong Lean rằng nó gán cho mỗi điểm khối lượng $1/n$, bằng `MeasureTheory.Measure.uniformOfFinset`.

```lean
open MeasureTheory

example (n : ℕ) {k : ℕ} (hk : k ∈ Finset.range n) :
    Measure.uniformOfFinset (Finset.range n) {k} = (n : ENNReal)⁻¹ := by
  sorry
```
:::

## Cùng trao đổi

- Một người bạn nói: “chương trình của tôi dùng các số ngẫu nhiên, nên kết quả của nó là ngẫu nhiên”. Với một bộ sinh khởi động từ một hạt giống, câu này đúng theo nghĩa nào?
- Hãy xếp hạng các bộ lấy mẫu chuẩn của chương này cho một người đọc cần mười giá trị, và cho một người cần $10^{10}$ giá trị.
- Tại sao một phép kiểm định mà bộ sinh qua được lại là bằng chứng yếu hơn một phép kiểm định mà nó không qua được?
- *Dạy lại cho người khác.* Vẽ @fig:rvgn-ziggurat và giải thích tại sao phần lớn các vòng chỉ cần một phép so sánh.
