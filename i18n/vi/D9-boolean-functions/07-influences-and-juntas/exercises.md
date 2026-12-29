---
title: "Bài tập"
source: content/D9-boolean-functions/07-influences-and-juntas/exercises.md
source_hash: "5a327c83"
translator: agent
reviewed_by: ""
---

::: exercise exr:kkln-thousand {level=1}
Cho $f$ là một hàm Boole cân bằng trên $n = 1000$ bit. Bất đẳng thức Poincaré (@thm:infl-poincare) cho cận dưới nào của $\operatorname{MaxInf}[f]$, và @thm:kkln-kkl cho cận dưới nào? So sánh cả hai với $\frac{1}{2} \ln n / n$, cận tiệm cận mà @sec:kkln-kkl trích từ sách của O'Donnell.
:::

::: exercise exr:kkln-transitive-check {level=1}
Cho $N \ge 3$. Trên $\binom{N}{2}$ bit của các đồ thị trên $[N]$, cho $f = -1$ khi đỉnh $1$ là đỉnh cô lập. Tìm các độ ảnh hưởng của $f$, và chỉ ra rằng $f$ không phải là hàm bắc cầu. Sau đó chỉ ra rằng $\mathrm{Maj}_n$ và $\mathrm{Tribes}_{w, s}$ là các hàm bắc cầu, và hàm trong ví dụ chi tiết của @sec:kkln-juntas thì không.
:::

::: exercise exr:kkln-edge-dictator {level=1}
Cho $f$ là hàm Boole với $\mathbf{I}[f] = \operatorname{Var}(f) > 0$. Dùng @prop:kkln-edge để chỉ ra rằng $f = x_i$ hoặc $f = -x_i$ với một $i$ nào đó. Mệnh đề cho cận dưới nào khi $\mathbf{I}[f] = 2 \operatorname{Var}(f)$?
:::

::: exercise exr:kkln-maj3-junta {level=1}
Cho $f = \mathrm{Maj}_3$. Với $J = \{1\}$ và với $J = \{1, 2\}$, tìm $h = \mathbb{E}_{\bar{J}} f$, hàm tốt nhất $g$ của các bit trong $J$, khoảng cách $\operatorname{dist}(f, g)$ và ba cận của @eq:kkln-best-junta. Những bất đẳng thức nào là đẳng thức?
:::

::: exercise exr:kkln-junta-influence {level=1}
Cho $f$ là một $k$-junta Boole. Chỉ ra rằng $\mathbf{I}[f] \le k$, với dấu bằng khi và chỉ khi $f = \pm \chi_J$ với một tập $J$ có $|J| = k$.
:::

::: exercise exr:kkln-friedgut-numbers {level=1}
Cho $\mathbf{I}[f] = 3$ và $\varepsilon = \frac{1}{2}$. Tìm $k$, $\tau$ và cận của $|J|$ trong phần 2 của @thm:kkln-friedgut, và so sánh cận này với $27^{\mathbf{I}[f]/\varepsilon}$.
:::

::: exercise exr:kkln-bounded {level=2}
Cho $f = (x_1 + \dots + x_n)/n$, với các giá trị trong $[-1, 1]$. Tìm $\operatorname{Var}(f)$ và $\operatorname{Inf}_i[f]$, và chỉ ra rằng cận của @eq:kkln-kkl không đúng với $f$ khi $n \ge 82$. Bước nào trong chứng minh của @thm:kkln-kkl cần các giá trị Boole? @thm:kkln-talagrand cho gì với hàm $f$ này?
:::

::: exercise exr:kkln-graph-property {level=2}
Cho $N \ge 3$, và cho $f$ là một tính chất của các đồ thị trên $[N]$, đóng với phép đẳng cấu và có $\Pr[f = -1] = \frac{1}{2}$. Chỉ ra rằng $\mathbf{I}[f] \ge \ln \binom{N}{2} / \ln 81 \ge \ln N / \ln 81$. Chỉ ra rằng “số cạnh là số chẵn” là một tính chất như vậy, và so sánh tổng độ ảnh hưởng của nó với cận này.
:::

::: exercise exr:kkln-no-isolated {level=2 compute=true}
Viết một chương trình cho tính chất “không có đỉnh nào cô lập” trên $N = 5$ đỉnh, như @sec:kkln-kkl làm với $N = 6$. Tìm số đồ thị có tính chất này, độ ảnh hưởng của một cạnh, $\operatorname{Var}(f)$ và $\mathbf{I}[f]$. So sánh độ ảnh hưởng của một cạnh với cận của @cor:kkln-transitive, với $N = 5$ và với $N = 6$.
:::

::: exercise exr:kkln-talagrand-four {level=2 compute=true}
Liệt kê $168$ hàm Boole tăng trên $4$ bit. Với mỗi hàm không phải hằng, tính tỉ số của $\operatorname{Var}(f)$ với vế phải của @eq:kkln-talagrand-boolean. Tỉ số lớn nhất là bao nhiêu, và hàm nào của hai bit đạt tỉ số đó?
:::

::: exercise exr:kkln-tribes-noise {level=2}
Cho $f_w = \mathrm{Tribes}_{w, s_w}$ trên $m = w s_w$ bit, và cho $q = 1 - 2^{-w}$. Chỉ ra rằng $\sum_i \operatorname{Inf}_i[f_w]^2 < w \ln 2 \cdot 2^{-w} / q^4$, nên tổng này dần tới $0$. Chỉ ra rằng tổng này không vượt quá $m^{-1/2}$ khi $w \ge 7$, và suy ra từ @prop:kkln-noise rằng dãy $(f_w)_{w \ge 7}$ nhạy với nhiễu.
:::

::: exercise exr:kkln-parity {level=2}
Cho $n \ge 1$ và $j \in [n]$. Chỉ ra rằng mỗi hàm Boole $g$ không phụ thuộc vào bit $j$ đều có $\operatorname{dist}(\chi_{[n]}, g) = \frac{1}{2}$. Chứng minh điều này bằng hai cách: bằng cách ghép cặp các điểm, và bằng @prop:kkln-best-junta.
:::

::: exercise exr:kkln-sensitivity-junta {level=2}
Cho $f$ là hàm Boole không phải hằng, với độ nhạy $s(f) \le s$ theo nghĩa của @def:dsen-sensitivity. Dùng @thm:dsen-sensitivity và @thm:dsen-nisan-szegedy để chỉ ra rằng $f$ là một junta của không quá $s^2 \, 2^{s^2 - 1}$ bit. @thm:kkln-friedgut cho gì dưới cùng giả thiết đó? So sánh hai kết quả.
:::

::: exercise exr:kkln-lean-junta {level=2 lean=true}
Chứng minh trong Lean một chiều của cách kiểm tra thứ hai ở @sec:kkln-juntas: nếu $f$ chỉ phụ thuộc vào $J$ và $S \not\subseteq J$, thì $\hat{f}(S) = 0$. Ở đây một điểm là một ánh xạ `Fin n → Bool`, giá trị `true` thay cho $-1$, và phát biểu bỏ đi thừa số $2^{-n}$.

```lean
import Mathlib.Tactic

open Finset

def chi {n : ℕ} (S : Finset (Fin n)) (x : Fin n → Bool) : ℝ :=
  ∏ i ∈ S, if x i then -1 else 1

theorem coeff_outside {n : ℕ} (J S : Finset (Fin n)) (f : (Fin n → Bool) → ℝ)
    (hf : ∀ x y : Fin n → Bool, (∀ i ∈ J, x i = y i) → f x = f y)
    (hS : ¬ S ⊆ J) :
    ∑ x : Fin n → Bool, f x * chi S x = 0 := by
  sorry
```
:::

::: exercise exr:kkln-from-talagrand {level=3}
Chứng minh đầy đủ rằng @eq:kkln-talagrand-boolean cho $\operatorname{MaxInf}[f] \ge \frac{1}{8} \operatorname{Var}(f) \ln n / n$ với mỗi hàm Boole $f$ trên $n$ bit, như @sec:kkln-talagrand đã phác họa. Xét các trường hợp $\operatorname{Var}(f) = 0$, $n = 1$, $M \le 1/\sqrt{n}$ và $M > 1/\sqrt{n}$, trong đó $M = \operatorname{MaxInf}[f]$, và chứng minh rằng $\ln n \le \sqrt{n}$ với mọi $n \ge 1$.
:::

::: exercise exr:kkln-talagrand-junta {level=3}
Chứng minh một dạng của định lý Friedgut từ bất đẳng thức Talagrand thay cho @lem:kkln-derivative. Cho $f$ là hàm Boole, $0 < \varepsilon < I = \mathbf{I}[f]$, $k = \lceil I/\varepsilon \rceil - 1$, $\tau = e^{2 - 4 k I/\varepsilon}$ và $J = \{i : \operatorname{Inf}_i[f] \ge \tau\}$. Dùng khẳng định thứ hai của @thm:kkln-talagrand để chỉ ra rằng trọng lượng bên ngoài $J$ không vượt quá $2 \varepsilon$. Suy ra rằng $f$ là $\varepsilon$-gần một junta của ít hơn $I e^{4 I^2/\varepsilon^2 - 2}$ bit, và so sánh với $27^{I/\varepsilon}$.
:::

::: exercise exr:kkln-increasing-junta {level=3}
Cho $f$ là hàm Boole tăng, cho $0 < \varepsilon \le 1$ với $\varepsilon < \mathbf{I}[f]$, và cho $\tau$ và $J$ như trong phần 2 của @thm:kkln-friedgut. Giả sử bạn có các số $a_i$ với $|a_i - \hat{f}(\{i\})| \le \tau/4$ với mỗi $i$, và đặt $J' = \{i : a_i \ge \tau/2\}$. Chỉ ra rằng $J \subseteq J'$, rằng $|J'| \le 4 \mathbf{I}[f]/\tau$, và rằng $\operatorname{sgn} \mathbb{E}_{\bar{J'}} f$ là $\varepsilon$-gần $f$. Dùng @thm:hoeffding để tìm số mẫu ngẫu nhiên $(x, f(x))$ cần dùng để có các số $a_i$ như vậy với xác suất ít nhất $1 - \delta$.
:::

::: exercise exr:kkln-coalition {level=4}
Cho $f$ là hàm Boole tăng và cân bằng trên $n \ge 2$ bit. Đặt $f_0 = f$. Nếu $\mathbb{E}[f_t] > -0.98$, lấy một tọa độ $i$ có độ ảnh hưởng lớn nhất trong $f_t$, và cho $f_{t + 1}$ là $f_t$ với $x_i$ cố định bằng $-1$. Chỉ ra rằng $\mathbb{E}[f_{t + 1}] = \mathbb{E}[f_t] - \operatorname{MaxInf}[f_t]$, và quá trình dừng sau không quá $108.76 \, n / \ln n + 1$ bước. Suy ra rằng có một tập gồm không quá chừng đó người bỏ phiếu, tất cả đều bị mua chuộc để bỏ phiếu $-1$, làm cho $\Pr[f = -1] \ge 0.99$.
:::

## Cùng trao đổi

- Định lý Kahn-Kalai-Linial yếu hơn bất đẳng thức Poincaré khi $n < 81$. Một định lý yếu trong mọi trường hợp nhỏ có còn hữu ích không? Hãy dùng các hàm bộ lạc và @fig:kkln-influences để trả lời.
- Cận $27^{\mathbf{I}[f]/\varepsilon}$ của Friedgut không phụ thuộc vào $n$, nhưng với $\mathbf{I}[f] = 3$ và $\varepsilon = 0.1$, nó lớn hơn $10^{42}$. Sự kiện nào trong hai sự kiện này quan trọng đối với Chương 8, và sự kiện nào quan trọng đối với một chương trình dùng để học các junta?
- *Dạy lại cho người khác.* Trong mười phút, hãy giải thích trên bảng tại sao một đạo hàm $D_i f$ bằng $0$ tại phần lớn các điểm thì có phần lớn trọng lượng ở các bậc cao. Dùng @lem:kkln-derivative cho một tọa độ của hàm bộ lạc, rồi lấy tổng theo các tọa độ như trong @prop:kkln-edge.
