---
title: "Tóm tắt"
source: content/N12-spectral-theory/01-unbounded-operators/summary.md
source_hash: "1dd0d6c3"
translator: agent
reviewed_by: ""
---

- Không có toán tử bị chặn nào thỏa $PQ - QP = -iI$ (@thm:ubd-wielandt), nên các toán tử của cơ học lượng tử không bị chặn và tác động trên một miền xác định trù mật (@cor:ubd-no-bounded-ccr).
- Một toán tử là một cặp gồm một miền xác định và một ánh xạ tuyến tính (@def:ubd-operator). Đạo hàm trên $(0, 1)$ cho bốn toán tử $A_c \subset A_0, A_{per} \subset A_{max}$.
- Một toán tử là đóng khi đồ thị của nó đóng, hay tương đương là khi miền xác định của nó đầy đủ theo chuẩn đồ thị (@def:ubd-graph-norm, @prop:ubd-closed-graph-norm). $A_0$, $A_{per}$ và $A_{max}$ đóng; $A_c$ thì không.
- Một toán tử là đóng hóa được khi bao đóng của đồ thị của nó là một đồ thị, hay khi nó có một mở rộng đóng (@def:ubd-closable, @prop:ubd-closable-criterion). Bao đóng $\overline{A}$ của nó là mở rộng đóng nhỏ nhất (@def:ubd-closure). Ánh xạ $f \mapsto f(0) h$ không đóng hóa được (@ex:ubd-not-closable).
- Một lõi của một toán tử đóng là một không gian con của miền xác định của nó, trù mật theo chuẩn đồ thị (@def:ubd-core). $C_c^\infty(\mathbb{R}^n)$ là một lõi của $-\Delta$ trên $H^2(\mathbb{R}^n)$ (@prop:ubd-laplacian-core).
- Phổ của một toán tử đóng là tập các $z$ mà $z - A$ không có nghịch đảo bị chặn (@def:ubd-spectrum). Nó đóng, và giải thức là giải tích trên phần bù của nó (@thm:ubd-resolvent-analytic). Nó có thể rỗng ($A_0$), bằng $2\pi i \mathbb{Z}$ ($A_{per}$) hoặc bằng $\mathbb{C}$ ($A_{max}$, và mọi toán tử không đóng) (@prop:ubd-spectrum-examples, @prop:ubd-not-closed).
- Giải thức của $A_0$ tăng như $e^a / (2a)$ khi $\operatorname{Re} z = a \to \infty$, nên phổ rỗng không có nghĩa là giải thức nhỏ.
- Phổ của một toán tử nhân $M_g$ là miền giá trị cốt yếu của $g$ (@def:ubd-essential-range, @thm:ubd-multiplication-spectrum). Đổi $g$ trên một tập có độ đo 0 không làm thay đổi cả hai.
- Nghịch đảo của một toán tử đóng và đơn ánh là đóng, và một toán tử đóng cộng một toán tử bị chặn là đóng (@prop:ubd-closed-inverse, @prop:ubd-closed-sum). Tổng và tích của các toán tử không bị chặn có thể mất tính đóng hóa được và có thể có miền xác định $\{0\}$ (@ex:ubd-product-not-closed, @rem:ubd-algebra-rules).
- Các ma trận sai phân $D_\alpha$ có các trị riêng trên một đường tròn (@prop:ubd-difference-eigenvalues). Với $\alpha = 1$ chúng tiến gần tới $\sigma(A_{per})$; với $\alpha = 0$ trị riêng $N$ không nói gì, nhưng chuẩn của giải thức hội tụ (@alg:ubd-difference-spectrum, @alg:ubd-resolvent-norm).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $D(A)$ | miền xác định của một toán tử $A$ | @sec:ubd-domains |
| $\Gamma(A)$ | đồ thị của $A$, một không gian con của $\mathcal{H} \oplus \mathcal{H}$ | @sec:ubd-domains |
| $M_g$ | phép nhân với $g$ trên miền xác định tối đại của nó | @sec:ubd-domains |
| $\lVert x \rVert_A$ | chuẩn đồ thị của $A$ | @sec:ubd-closed |
| $\overline{A}$ | bao đóng của một toán tử đóng hóa được $A$ | @sec:ubd-closable |
| $\sigma(A)$ | phổ của một toán tử đóng $A$ | @sec:ubd-spectrum |
| $\rho(A)$ | tập giải của $A$ | @sec:ubd-spectrum |
| $R(z)$ | giải thức $(z - A)^{-1}$ | @sec:ubd-spectrum |
| $\operatorname{ess\,ran} g$ | miền giá trị cốt yếu của $g$ | @sec:ubd-multiplication |
