---
title: "Tóm tắt"
source: content/G25-incidence-geometry-and-buildings/04-projective-fundamental-theorem/summary.md
source_hash: "378555c7"
translator: agent
reviewed_by: ""
---

- Một ánh xạ $\sigma$-nửa tuyến tính là cộng tính và có $f(x\alpha) = f(x)\sigma(\alpha)$ (@def:fprj-semilinear). Theo tọa độ, $f(x) = A\sigma(x)$ (@eq:fprj-coordinates). Ánh xạ $\mu_c(x) = xc$ cố định mỗi điểm (@ex:fprj-scalar).
- Với $\dim V \ge 3$, kể cả vô hạn, mỗi song ánh $\mathbf{P}(V) \to \mathbf{P}(V')$ biến các đường thẳng lên các đường thẳng là $\mathbf{P}(f)$ với một ánh xạ nửa tuyến tính song ánh $f$. Với $\dim V \ge 2$, $f$ là duy nhất sai khác một thừa số $c$ ở bên phải, và thừa số này đổi $\sigma$ thành $c^{-1}\sigma c$ (@thm:fprj-fundamental).
- $\mathrm{P}\Gamma\mathrm{L}(V) = \Gamma\mathrm{L}(V)/\{\mu_c\}$, và $\mathrm{PGL}_n(D)$ là một nhóm con chuẩn tắc với nhóm thương $\operatorname{Aut}(D)/\operatorname{Inn}(D)$ (@eq:fprj-quotient). Trên $\mathbb{F}_{p^e}$, thừa số là $e$ (@cor:fprj-order). Khi hai số chiều hữu hạn và bằng nhau, chỉ cần các điểm cùng nằm trên một đường thẳng đi tới các điểm cùng nằm trên một đường thẳng là đủ (@prop:fprj-one-way).
- $\mathrm{PGL}_{n+1}(D)$ bắc cầu trên các mục tiêu có thứ tự, với nhóm con ổn định $\{\mathbf{P}(aI)\} \cong \operatorname{Inn}(D)$. Trong nhóm gồm mọi phép cộng tuyến, nhóm con ổn định là $\operatorname{Aut}(D)$ với $n \ge 2$ (@thm:fprj-frames).
- Các ma trận $I + tE_{ij}$ sinh ra $\mathrm{SL}_m(F)$ (@lem:fprj-sl-generated). Các phép elation của $\mathbf{P}^n(F)$ là các ánh xạ $\mathbf{P}(I + u\varphi)$ với $\varphi u = 0$, và chúng sinh ra ảnh của $\mathrm{SL}_{n+1}(F)$ (@thm:fprj-elations).
- Mỗi song ánh của $\mathbf{P}^1(D)$ là nửa tuyến tính khi và chỉ khi $|D| \le 4$ (@prop:fprj-line). Nếu $2 \ne 0$, một song ánh giữa các đường thẳng bảo toàn các hàng điểm điều hòa là nửa tuyến tính (@thm:fprj-von-staudt).
- Với $\dim V \ge 3$, mỗi phép đối xạ là $U \mapsto U^{\perp}$ với một dạng nửa song tuyến không suy biến, duy nhất sai khác một thừa số ở bên trái. Phép đối xạ này là một phép đối cực khi và chỉ khi dạng này phản xạ (@thm:fprj-correlation).
- Với $\dim V \ge 2$, nếu một dạng phản xạ không suy biến là thay phiên, thì $D$ là một trường và $\dim V$ chẵn. Nếu không, dạng này là một bội của một dạng Hermite cho một phản tự đẳng cấu $\sigma'$ với $\sigma'^2 = 1$ (@thm:fprj-birkhoff-von-neumann).
- Với $\dim V \ge 2$ và $|D| \ge 3$, mỗi song ánh $V \to V'$ biến các đường thẳng lên các đường thẳng là $x \mapsto f(x) + b$ với $f$ nửa tuyến tính (@thm:fprj-affine).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbf{P}(f)$ | ánh xạ $[x] \mapsto [f(x)]$ trên các điểm cho một ánh xạ nửa tuyến tính đơn ánh $f$ | @sec:fprj-semilinear |
| $\mu_c$ | ánh xạ $x \mapsto xc$ của một không gian vectơ trên một vành chia | @sec:fprj-semilinear |
| $\Gamma\mathrm{L}(V)$ | nhóm các ánh xạ nửa tuyến tính song ánh của $V$ | @sec:fprj-groups |
| $\mathrm{P}\Gamma\mathrm{L}(V)$ | nhóm nửa tuyến tính xạ ảnh, gồm các phép cộng tuyến $\mathbf{P}(f)$ của $\mathbf{P}(V)$ | @sec:fprj-groups |
| $\mathrm{PGL}(V)$ | nhóm các phép biến đổi xạ ảnh $\mathbf{P}(A)$ của $\mathbf{P}(V)$ với $A$ tuyến tính | @sec:fprj-groups |
| $E_{ij}$ | ma trận có $1$ ở vị trí $(i, j)$ và $0$ ở mọi vị trí khác | @sec:fprj-elations |
| $V^{*}$ | không gian đối ngẫu, một không gian vectơ trái trên $D$ | @sec:fprj-polarities |
| $U^{\circ}$ | linh hóa tử của một không gian con trong không gian đối ngẫu, hoặc ngược lại trong $V$ | @sec:fprj-polarities |
| $U^{\perp}$ | các vectơ $y$ với $B(x, y) = 0$ với mọi $x \in U$ | @sec:fprj-polarities |
