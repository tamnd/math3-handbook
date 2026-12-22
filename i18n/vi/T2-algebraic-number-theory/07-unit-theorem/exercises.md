---
title: "Bài tập"
source: content/T2-algebraic-number-theory/07-unit-theorem/exercises.md
source_hash: "10f40810"
translator: agent
reviewed_by: ""
---

::: exercise exr:unth-ranks {level=1}
Tìm hạng của nhóm các phần tử khả nghịch của $\mathbb{Q}(\zeta_7)$, $\mathbb{Q}(\sqrt[3]2)$ và $\mathbb{Q}(\sqrt2, \sqrt3)$.
:::

::: exercise exr:unth-minus-three {level=1}
Tìm mọi phần tử khả nghịch của $\mathbb{Q}(\sqrt{-3})$ từ phương trình $\operatorname{N}(u) = 1$, không dùng định lý.
:::

::: exercise exr:unth-not-square {level=1}
Chứng tỏ rằng cả $1 + \sqrt2$ lẫn $-(1 + \sqrt2)$ đều không phải là bình phương trong $\mathbb{Z}[\sqrt2]$.
:::

::: exercise exr:unth-finite {level=1}
Chứng tỏ rằng một trường số có hữu hạn phần tử khả nghịch là $\mathbb{Q}$ hoặc một trường bậc hai ảo.
:::

::: exercise exr:unth-fundamental {level=2}
Chứng minh @cor:unth-fundamental.
:::

::: exercise exr:unth-regulator {level=2}
Chứng minh @prop:unth-regulator. Gợi ý cho các phần 1 và 3: thêm hàng $(1, \dots, 1)/\sqrt{r+1}$ vào $M$ và cộng mọi cột vào một cột.
:::

::: exercise exr:unth-minus-23 {level=2}
Cho $a = 1.324\ldots$ là nghiệm thực của $x^3 - x - 1$ và $K = \mathbb{Q}(a)$.

1. Chứng tỏ rằng $d_K = -23$, và viết phần tử khả nghịch $a^2 - 1$ thành một lũy thừa của $a$.
2. Cho $\varepsilon$ là một phần tử khả nghịch với $1 < \varepsilon \leq a$ và có đa thức đặc trưng $g = x^3 - sx^2 + tx - 1$. Chứng tỏ $s \geq 0$ và $t \leq s - 1$. Tính $g(a)$ với $a^3 = a + 1$, và suy ra $\varepsilon = a$.
:::

::: exercise exr:unth-sqrt-ten {level=2}
Chứng tỏ rằng số điều chỉnh của $\mathbb{Q}(\sqrt{10})$ là $\log(3 + \sqrt{10})$.
:::

::: exercise exr:unth-gauss-s-units {level=2}
Cho $K = \mathbb{Q}(i)$ và cho $S$ gồm các iđêan nguyên tố trên $2$ và trên $5$. Tìm hạng và các phần tử sinh của nhóm các phần tử $S$-khả nghịch. Viết $\frac{3 + i}{10}$ theo các phần tử sinh của bạn.
:::

::: exercise exr:unth-finite-index {level=2}
Cho $r \geq 1$ và cho $\eta_1, \dots, \eta_r$ là các phần tử khả nghịch của $K$ có các vectơ $\operatorname{Log}_K(\eta_i)$ độc lập tuyến tính. Chứng minh rằng $\mu_K\langle\eta_1, \dots, \eta_r\rangle$ có chỉ số hữu hạn trong $\mathcal{O}_K^{\times}$, và chứng minh @eq:unth-index.
:::

::: exercise exr:unth-artin {level=3}
Chứng minh @lem:unth-artin. Cho $x = \sqrt u$, cho $x^{-1}e^{\pm i\varphi}$ là các liên hợp kia của $u$, và đặt $c = \cos\varphi$ và $2\xi = x^3 + x^{-3}$.

1. Chứng tỏ rằng $\mathbb{Z}[u]$ có chỉ số hữu hạn trong $\mathcal{O}_K$, và $\lvert\operatorname{disc}\mathbb{Z}[u]\rvert = 16(1 - c^2)(\xi - c)^2$.
2. Chứng tỏ rằng hàm này của $c \in [-1, 1]$ đạt giá trị lớn nhất tại một không điểm $c_0 \in (-\frac12, 0)$ của $2c^2 - \xi c - 1$, và giá trị lớn nhất là $16(\xi^2 + 1 - c_0^2 - c_0^4)$.
3. Chứng tỏ $c_0 < -\frac1{2x^3}$, và hoàn thành chứng minh.
:::

::: exercise exr:unth-cm {level=3}
Chứng minh @prop:unth-cm. Với phần 2, tìm hạt nhân của $u \mapsto u/\bar u$ trên $\mathcal{O}_K^{\times}$ và ảnh của $\mu_KE^+$.
:::

::: exercise exr:unth-cyclic-cubic {level=3}
Cho $K$ là một trường bậc ba là mở rộng Galois của $\mathbb{Q}$, cho $\sigma$ sinh ra nhóm Galois của nó, và cho $u \neq \pm1$ là một phần tử khả nghịch. Chứng minh rằng $\operatorname{Log}_K(u)$ và $\operatorname{Log}_K(\sigma(u))$ độc lập tuyến tính. Vậy $u$ và một liên hợp khác, cùng với $-1$, sinh ra một nhóm con có chỉ số hữu hạn trong nhóm các phần tử khả nghịch. Chứng tỏ bằng một ví dụ rằng phát biểu sai với các phần tử khả nghịch của các trường bậc hai thực.
:::

::: exercise exr:unth-zeta-8 {level=3}
Cho $K = \mathbb{Q}(\sqrt2, i)$. Quyết định xem chỉ số $[\mathcal{O}_K^{\times} : \mu_K\mathcal{O}_{K^+}^{\times}]$ là $1$ hay $2$, và tìm $R_K$. Gợi ý: $K = \mathbb{Q}(\zeta_8)$. So sánh một phần tử khả nghịch với $\lambda = 1 - \zeta_8$, có chuẩn $2$.
:::

::: exercise exr:unth-two-three {level=3}
Chứng minh @prop:unth-two-three.
:::

::: exercise exr:unth-remak {level=4 source=remak1952}
Remak chứng minh rằng $\lvert d_K\rvert$ bị chặn bởi một hàm của $R_K$ và bậc $n$ với mọi trường số không phải là trường CM [@remak1952]. Vậy số điều chỉnh có một cận dưới tăng theo biệt thức. Chứng minh các phần sau.

1. Với một trường bậc hai thực, $d_K \leq 4\cosh^2R_K$. Với những trường nào thì đẳng thức xảy ra?
2. Với một trường bậc ba có $d_K < 0$, ta có $\lvert d_K\rvert < 4e^{3R_K} + 24$.
3. Với các trường CM bậc $4$ không có cận nào như vậy: các trường $\mathbb{Q}(\sqrt2, \sqrt{-q})$ với các số nguyên tố lẻ $q$ có nhiều nhất hai số điều chỉnh khác nhau, nhưng biệt thức của chúng không bị chặn.
:::

::: exercise exr:unth-pure-table {level=2 compute=true}
Tính phần tử khả nghịch cơ bản và số điều chỉnh của $\mathbb{Q}(\sqrt[3]m)$ với mọi $m$ không có nhân tử lập phương với $2 \leq m \leq 30$. $m$ nào có số điều chỉnh nhỏ nhất, và số nào có số điều chỉnh lớn nhất? Với những $m$ nào thì cận $\varepsilon \leq A_K^2$ chứng minh ngay rằng phần tử khả nghịch là cơ bản? Phép tìm kiếm của @alg:unth-cubic quá chậm với $m = 29$. Ở đó, hãy rút gọn một cơ sở của dàn $j_K(\mathcal{O}_K)$ sau khi co giãn tọa độ thực với hệ số $e^{-s}$ và tọa độ phức với hệ số $e^{s/2}$, với $s$ tăng dần.
:::

::: exercise exr:unth-lean {level=2 lean=true}
Chứng minh rằng mọi lũy thừa $(1 + \sqrt2)^k$ với $k \in \mathbb{N}$ là một phần tử khả nghịch của $\mathbb{Z}[\sqrt2]$. Trong Mathlib, vành này là `ℤ√2`, và `⟨1, 1⟩` là phần tử $1 + \sqrt2$.

```lean
import Mathlib.NumberTheory.Zsqrtd.Basic

example (k : ℕ) : IsUnit ((⟨1, 1⟩ : ℤ√2) ^ k) := by
  sorry
```
:::
