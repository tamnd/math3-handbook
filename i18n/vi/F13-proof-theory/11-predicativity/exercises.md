---
title: "Bài tập"
source: content/F13-proof-theory/11-predicativity/exercises.md
source_hash: "fd918c74"
translator: agent
reviewed_by: ""
---

::: exercise exr:pdic-sort {level=1}
Sắp xếp theo độ lớn: $\varepsilon_0^2$, $\varepsilon_1$, $\omega^{\varepsilon_0 + 1}$ và $\varphi_2(0)$. Viết mỗi số dưới dạng một mã.
:::

::: exercise exr:pdic-normal-forms {level=1}
Viết dưới dạng mã: $\omega^{\omega^{\varepsilon_2}}$, tổng $\omega + \varepsilon_0 + \omega^{\varepsilon_0}$, và $\varphi_1(\varphi_3(1) + \varepsilon_0) \cdot \omega$.
:::

::: exercise exr:pdic-tree-pairs {level=1}
Quyết định bằng tay xem cây thứ nhất có nhúng được vào cây thứ hai hay không.

1. Trong $S$, gốc có hai con là một lá và một nút có hai lá. Trong $T$, gốc có hai con là một lá và một nút có một con, và con này có hai lá.
2. Trong $S$, gốc có hai con, và mỗi con có một lá. Trong $T$, gốc có hai con là một lá và một nút có ba lá.
:::

::: exercise exr:pdic-rank {level=1}
Cho $C(x)$ là công thức $\forall X^1 \, ( X^1(x) \rightarrow X^1(0) )$. Những $x$ nào thỏa mãn nó? Tìm hạng của $\forall x \, ( C(x) \rightarrow x = 0 )$. Tìm một tập $A$ ở tầng 0 sao cho trường hợp riêng với $A$ đã đủ cho thấy $C(5)$ là sai, và cho biết hạng của trường hợp riêng này. Chính $C$ có được đứng ở chỗ của $X^1$ không?
:::

::: exercise exr:pdic-epsilon-table {level=2}
Cho $e_0 = \varepsilon_0$, cho $e_{\beta + 1}$ là giới hạn của tháp $e_\beta + 1, \; \omega^{e_\beta + 1}, \; \omega^{\omega^{e_\beta + 1}}, \dots$, và cho $e_\lambda = \sup_{\beta < \lambda} e_\beta$ với các số giới hạn $\lambda$. Chỉ ra rằng $\varphi_1(\beta) = e_\beta$ với mọi $\beta$.
:::

::: exercise exr:pdic-gamma-normal {level=2}
Chỉ ra rằng $\alpha \mapsto \varphi_{\alpha}(0)$ là một hàm chuẩn tắc. Từ đó kết luận rằng hàm này có một điểm bất động ở trên mỗi số thứ tự, và mô tả một dãy có giới hạn là điểm bất động kế tiếp sau $\Gamma_0$.
:::

::: exercise exr:pdic-two-powers {level=2}
Chỉ ra trên $\mathsf{RCA}_0$ rằng $\mathsf{ACA}_0$ tương đương với mệnh đề “nếu $X$ là một thứ tự tốt thì $\omega^{\omega^X}$ là một thứ tự tốt”. Dùng @thm:pdic-girard-hirst cho cả hai chiều.
:::

::: exercise exr:pdic-product {level=2}
Cho $Q$ và $R$ là các tựa thứ tự tốt. Chỉ ra rằng các cặp $(q, r)$, với $(q, r) \le (q', r')$ nếu $q \le q'$ và $r \le r'$, là một tựa thứ tự tốt. Từ đó suy ra phần 2 của bổ đề Dickson (@thm:noeth-dickson).
:::

::: exercise exr:pdic-special-case {level=2}
Cho $g(T)$ được định nghĩa như $h(T)$ trong @sec:pdic-kruskal, nhưng không có trường hợp đặc biệt: với ba con, luôn lấy $\varphi_{a_2}(a_1)$. Tìm các cây $S$ và $T$ sao cho $S$ nhúng được vào $T$ và $g(S) > g(T)$. *Gợi ý.* Hãy bắt đầu với một con có số thứ tự là $\varphi_2(0)$.
:::

::: exercise exr:pdic-closed-words {level=2}
Cho $W$ là một tập các từ trên một bảng chữ cái hữu hạn. Giả sử cùng với một từ $w$, tập này chứa mỗi từ mà ta nhận được khi đặt thêm các chữ cái vào $w$, ở những vị trí tùy ý. Chỉ ra rằng có hữu hạn từ $m_1, \dots, m_k$ sao cho $w \in W$ khi và chỉ khi tìm thấy được một $m_i$ nào đó trong $w$, theo nghĩa của @lem:pdic-higman với $=$ cho các chữ cái. Vì sao $W$ tính được, dù nó đã được định nghĩa như thế nào?
:::

::: exercise exr:pdic-not-well {level=2}
Chỉ ra rằng các tập hữu hạn số tự nhiên với $\subseteq$ không có dãy giảm vô hạn nào mà vẫn không phải là một tựa thứ tự tốt. Sau đó chỉ ra rằng một tựa thứ tự là một tựa thứ tự tốt khi và chỉ khi nó không có dãy giảm vô hạn và không có tập vô hạn những phần tử mà không có hai phần tử nào so sánh được. *Gợi ý.* Tô màu các cặp $i < j$ theo ba cách, và dùng @thm:indp-ramsey.
:::

::: exercise exr:pdic-epsilon-reachable {level=2}
Ta chỉ ra rằng $\varepsilon_0$ đạt tới được. Với một mã $a$ dưới $\varepsilon_0$, cho $J(a)$ là công thức $\forall X^1 \, \mathrm{TI}(a, X^1)$, với $\mathrm{TI}$ như trong @def:onot-ti-schema.

1. Hạng của $J(a)$ là bao nhiêu?
2. Chỉ ra rằng $\vdash^{\omega \cdot 2}_{\omega} \neg J(a), J(\omega^a)$. *Gợi ý.* Với một công thức $A$ ở tầng 0, hãy dùng @lem:gent-jump và @thm:gent-embedding.
3. Cho $\omega_0 = 1$ và $\omega_{n + 1} = \omega^{\omega_n}$. Chỉ ra rằng $\vdash^{\omega \cdot 2 + n}_{\omega + 1} J(\omega_n)$ với mỗi $n$.
4. Tìm một phép suy dẫn của $\mathrm{TI}_{\prec}(X)$ cho thứ tự $\prec$ của các mã dưới $\varepsilon_0$, với chiều cao nhỏ hơn $\omega \cdot 4$ và các hạng cắt nhỏ hơn $\omega + 1$.
:::

::: exercise exr:pdic-closed-ordinals {level=3}
Chỉ ra với mỗi số thứ tự $\kappa > 0$: ta có $\varphi_{\alpha}(\beta) < \kappa$ với mọi $\alpha, \beta < \kappa$ khi và chỉ khi $\varphi_{\kappa}(0) = \kappa$.
:::

::: exercise exr:pdic-epsilon-descent {level=3}
Cho $X$ là một thứ tự tuyến tính, và cho $s_0 > s_1 > s_2 > \dots$ là một dãy trong $\varepsilon_X$ (@sec:pdic-girard-hirst). Ta muốn có một dãy giảm trong $X$.

1. Cho $x$ là chỉ số lớn nhất của một ký hiệu $\varepsilon_x$ trong $s_0$. Chỉ ra rằng $s_0$ nằm dưới một trong các tháp $\varepsilon_x + 1, \; \omega^{\varepsilon_x + 1}, \; \omega^{\omega^{\varepsilon_x + 1}}, \dots$
2. Dùng @exr:onot-descent-back vài lần để được một dãy giảm các biểu thức mà tất cả đều nhỏ hơn $\varepsilon_x$. Bạn biết gì về các chỉ số của chúng?
3. Lặp lại việc này. Toàn bộ cách dựng dùng bao nhiêu bước nhảy của dãy $(s_i)$?
:::

::: exercise exr:pdic-low-trees {level=3}
*Chiều cao* của một cây là số cạnh lớn nhất trên một đường đi từ gốc đến một lá. Bằng @lem:pdic-higman, và không dùng một dãy xấu nhỏ nhất các cây, chỉ ra rằng các cây có chiều cao nhiều nhất là 2 là một tựa thứ tự tốt. Sau đó chỉ ra cùng điều ấy cho chiều cao nhiều nhất là $n$, với mỗi $n$. Vì sao điều này không chứng minh định lý Kruskal?
:::

::: exercise exr:pdic-epsilon-numbers {level=4 source=feferman2005}
Ta chỉ ra: nếu $\alpha \ge \omega^2$ và $\alpha + \omega$ đạt tới được thì $\varepsilon_{\alpha} + \omega$ đạt tới được. Ở đây $\alpha$ nhỏ hơn $\Gamma_0$, $\prec$ là thứ tự của các mã trong @def:pdic-code, và $J(a)$ là công thức $\forall X^1 \, \mathrm{TI}(a, X^1)$ cho các mã này. Bạn được phép dùng rằng @lem:gent-jump cũng đúng cho các mã này, với cùng chứng minh, và rằng mỗi công thức đóng, đúng, không có $X$ và không có lượng từ trên tập hợp đều có một phép suy dẫn với chiều cao hữu hạn và không có phép cắt.

1. *Một phép suy dẫn trực tiếp.* Cho $A(x)$ là một công thức có hạng nhỏ hơn $\omega \cdot 2$, và cho $\mathrm{Prog}(A)$ là $\forall x \, ( \forall y \prec x \; A(y) \rightarrow A(x) )$. Chỉ ra bằng quy nạp theo mã $x$, có số thứ tự là $\xi$, rằng
$$ \vdash^{\omega \cdot 2 + 5 \cdot (\xi + 1)}_{0} \neg \mathrm{Prog}(A), A(x) . $$ {#eq:pdic-direct}

2. *Một bước đi lên.* Cho $A(x) = J(\varepsilon_x)$. Chỉ ra rằng $\vdash^{\omega \cdot 3 + c}_{\omega + 1} \mathrm{Prog}(A)$ với một số $c$. *Gợi ý.* Mỗi mã dưới $\varepsilon_x$ nằm dưới một tháp các lũy thừa của $\omega$ bắt đầu bằng $1$ hoặc bằng $\varepsilon_y + 1$ với một $y \prec x$ nào đó.
3. Nối hai phép suy dẫn bằng một phép cắt. Chỉ ra rằng $J(\varepsilon_{\alpha})$ có một phép suy dẫn với chiều cao nhỏ hơn $\alpha + \omega$ và các hạng cắt nhỏ hơn $\omega \cdot 2$. Vì sao cần có $\alpha \ge \omega^2$?
4. Chuyển sang $J(\varepsilon_{\alpha} + \omega)$ và sang $\mathrm{TI}_{\sqsubset}(X)$ cho một thứ tự có kiểu này. Từ đó kết luận rằng mỗi số thứ tự dưới $\varphi_2(0)$ đạt tới được.
:::

::: exercise exr:pdic-longest-bad {level=2 compute=true}
Xét các dãy xấu $T_1, T_2, \dots, T_n$ gồm các cây, trong đó $T_i$ có nhiều nhất $k + i$ nút, như trong @thm:indp-friedman. Tìm một dãy dài nhất cho $k = 1$ và cho $k = 2$, trước hết bằng tay rồi bằng hàm `LongestBad` của gói `trees`. Vì sao việc tìm kiếm kết thúc với mỗi $k$ nếu ta cho nó đủ thời gian?
:::

::: exercise exr:pdic-lean-falling {level=1 lean=true}
Mathlib định nghĩa `WellQuasiOrdered r` bằng: với mỗi `f : ℕ → α` có `m < n` với `r (f m) (f n)`. Chứng minh trong Lean rằng một tựa thứ tự tốt không có dãy giảm vô hạn.

```lean
example {α : Type*} [Preorder α]
    (h : WellQuasiOrdered (fun x y : α => x ≤ y))
    (f : ℕ → α) : ¬ StrictAnti f := by
  sorry
```
:::
