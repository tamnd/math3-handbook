---
title: "Tóm tắt"
source: content/N16-ergodic-theory/03-ergodic-theorems/summary.md
source_hash: "f381328a"
translator: agent
reviewed_by: ""
---

- Với một toán tử co $U$ của một không gian Hilbert, $A_N f$ dần tới hình chiếu của $f$ lên các vectơ có $Uf = f$, đều theo thời điểm xuất phát.
- Các tổng $S_N f$ bị chặn trong $L^2$ khi và chỉ khi $f = h \circ T - h$ với $h \in L^2$.
- Với $\varepsilon > 0$, các thời điểm $n$ có $\mu(A \cap T^{-n}A) > \mu(A)^2 - \varepsilon$ có các khoảng hở bị chặn.
- Tích phân của $f$ trên tập mà tại đó có một trung bình dương là không âm. Vậy $\mu \{ \sup_N \lvert A_N f \rvert > \lambda \} \le \lVert f \rVert_1 / \lambda$.
- Với $f \in L^1$ các trung bình hội tụ hầu khắp nơi và trong $L^1$ tới $\mathbb{E}[f \mid \mathcal{I}]$. Trong một hệ ergodic, giới hạn này là $\int f \, d\mu$.
- Hầu mọi số là chuẩn tắc trong mỗi cơ số. Luật mạnh số lớn là một trường hợp đặc biệt.
- Nếu $g_{m+n} \le g_m + g_n \circ T^m$ và $g_1^+$ khả tích, thì $\frac{g_n}{n}$ hội tụ hầu khắp nơi. Vậy tích các ma trận ngẫu nhiên có một số mũ Lyapunov lớn nhất.
- Không có tốc độ chung cho mọi $f$, và chỉ $f = 0$ nhanh hơn $\frac1N$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S_N f$, $A_N f$ | tổng và trung bình của $f$ trên $N$ điểm của một quỹ đạo | @sec:bkh-opening |
| $\mathcal{I}$ | σ-đại số các tập bất biến | @sec:bkh-opening |
| $H^U$ | không gian các vectơ có $Uf = f$ | @sec:bkh-mean |
| $\lVert t \rVert_{\mathbb{Z}}$ | khoảng cách từ $t$ tới số nguyên gần nhất | @sec:bkh-khinchin |
| $T_b$ | ánh xạ $x \mapsto bx \bmod 1$ | @sec:bkh-ergodic |
| $M^{(n)}(x)$ | tích của $n$ ma trận dọc theo một quỹ đạo | @sec:bkh-kingman |
| $\log^+ t$ | $\max(\log t, 0)$ | @sec:bkh-kingman |
| $\lambda$ | số mũ Lyapunov lớn nhất | @sec:bkh-kingman |
