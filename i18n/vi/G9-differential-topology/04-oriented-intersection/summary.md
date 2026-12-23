---
title: "Tóm tắt"
source: content/G9-differential-topology/04-oriented-intersection/summary.md
source_hash: "58cfe884"
translator: agent
reviewed_by: ""
---

- Không gian pháp đứng trước: $T_xX = H \oplus T_xW$ với $W = f^{-1}(Z)$, trong đó $H$ mang định hướng của không gian pháp của $Z$ (@def:oint-preimage-orientation). Khi đó $\partial(f^{-1}(Z)) = (-1)^k (\partial f)^{-1}(Z)$ với $k = \operatorname{codim} Z$ (@lem:oint-boundary-sign).
- Tổng $I(f, Z)$ các dấu của các giao điểm là một bất biến đồng luân khi $X$ compact, không có biên, và $Z$ là một tập con đóng (@def:oint-intersection-number, @thm:oint-homotopy). Tổng này là $0$ nếu $f$ mở rộng được lên một đa tạp compact có định hướng $V$ với $\partial V = X$ (@thm:oint-boundary).
- $I(g, f) = (-1)^{pq} I(f, g)$. Vậy trong một đa tạp có số chiều $2p$, một đa tạp con đóng có định hướng, có số chiều lẻ $p$ thỏa mãn $S \cdot S = 0$ (@prop:oint-symmetry). Trên mặt xuyến, các lớp $(a, b)$ và $(c, d)$ có số giao $ad - bc$ (@ex:oint-torus).
- Bậc là số giao của $f$ và một điểm. Nó trùng với bậc của G4, định nghĩa bằng tích phân, và với bậc của G5, định nghĩa bằng đồng điều (@lem:oint-degree-homology).
- Cho $M$ là một đa tạp đóng liên thông có định hướng, có số chiều $n$. Hai ánh xạ $M \to S^n$ đồng luân với nhau khi và chỉ khi bậc của chúng bằng nhau. Cho $W$ là một đa tạp compact liên thông có định hướng. Một ánh xạ $\partial W \to S^n$ mở rộng được lên $W$ khi và chỉ khi bậc của nó là $0$ (@thm:oint-hopf-degree).
- Chỉ số của một không điểm cô lập là bậc của hướng của trường trên một mặt cầu nhỏ. Nó không cần định hướng, và tại một không điểm không suy biến, nó là dấu của $\det dV_p$ (@def:oint-index, @lem:oint-index-diffeo). Tổng các chỉ số chỉ phụ thuộc vào trường trên $\partial M$ (@thm:oint-index-sum).
- Dạng đối ngẫu $\eta_S$ là một dạng đóng trong một ống quanh $S$ có tích phân $1$ dọc theo mỗi thớ. Nó thỏa mãn $\int_S \omega = \int_M \eta_S \wedge \omega$, và $S \cdot T = \int_M \eta_S \wedge \eta_T$ (@prop:oint-dual-form, @thm:oint-intersection-form).
- Số Euler $e(E)$ là số tự giao của lát cắt không, và nó là số không điểm của một lát cắt, đếm có dấu (@def:oint-euler-number). Với hàm dán $R_m$, số này là $m$ (@ex:oint-clutching).
- Với các điểm bất động không suy biến, $\sum \operatorname{sign} \det(1 - df_x) = L(f)$ (@thm:oint-lefschetz-count).
- Trên một đa tạp đóng, các chỉ số của một trường có hữu hạn không điểm có tổng là $\chi(M)$ (@thm:oint-poincare-hopf). Một đa tạp đóng liên thông có số chiều dương có một trường không có không điểm khi và chỉ khi $\chi(M) = 0$ (@thm:oint-hopf-field).
- Số móc nối là bậc của hướng từ $K$ đến $L$. Với các đường cong, nó đếm số lần $L$ đi xuyên qua một mặt có biên là $K$. Nó cũng là tích phân Gauss, và là một nửa của tổng các dấu của những điểm bắt chéo của $K$ với $L$ (@def:oint-linking-number, @prop:oint-linking-bound, @prop:oint-crossings).
- Hai đa giác với các đỉnh nguyên có một số móc nối chính xác, tính bằng dấu của các định thức (@alg:oint-linking). Các hệ số Bernstein cho số vòng quấn chính xác của một trường đa thức (@alg:oint-planar-index).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $-M$ | đa tạp $M$ với định hướng ngược lại | @sec:oint-orientation |
| $I(f, Z)$ | số giao định hướng của ánh xạ $f$ với đa tạp con $Z$ | @sec:oint-number |
| $S \cdot Z$ | cùng số đó cho phép bao hàm của một đa tạp con compact $S$ | @sec:oint-number |
| $\deg(f)$ | bậc của một ánh xạ, số nghịch ảnh của một điểm, đếm có dấu | @sec:oint-number |
| $\operatorname{ind}_p(V)$ | chỉ số của một không điểm cô lập $p$ của trường vectơ $V$ | @sec:oint-index |
| $\eta_S$ | một dạng đối ngẫu của đa tạp con $S$ | @sec:oint-duality |
| $e(E)$ | số Euler của một phân thớ vectơ có định hướng $E$ | @sec:oint-duality |
| $\operatorname{lk}(K, L)$ | số móc nối của $K$ và $L$ | @sec:oint-linking |
