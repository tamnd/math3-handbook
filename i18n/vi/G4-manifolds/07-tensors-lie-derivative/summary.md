---
title: Tóm tắt
source: content/G4-manifolds/07-tensors-lie-derivative/summary.md
source_hash: "bdb629b3"
translator: agent
reviewed_by: ""
---

- Một trường đối vectơ gán cho mỗi điểm một đối vectơ $\omega_p \in T_p^*M$ (@def:tlie-covector-field). Vi phân $df$ là một trường như vậy, và một vi phân thỏa điều kiện @eq:tlie-closed. Một ánh xạ trơn kéo lùi các trường đối vectơ, và tích phân đường của các trường đối vectơ tuân theo các quy tắc của @def:tlie-line-integral. Dạng góc trên $\mathbb{R}^2 \setminus \{0\}$ thỏa điều kiện này nhưng vẫn không phải là một vi phân (@prop:tlie-angle-form).
- Các $k$-tensor hiệp biến trên $T_pM$ tạo thành phân thớ tensor $T^kT^*M$, với phép đổi thành phần @eq:tlie-change-of-components. Một trường tensor là một lát cắt của phân thớ này (@def:tlie-tensor-field), và các ánh xạ trơn kéo lùi các trường tensor.
- Một mêtric Riemann là một trường tensor đối xứng trơn cấp $2$, xác định dương tại mỗi điểm (@def:tlie-riemannian-metric). Một phép dìm kéo lùi một mêtric thành một mêtric (@prop:tlie-induced-metric). Mêtric tròn của $S^2$ là $4(du^2 + dv^2)/(1 + u^2 + v^2)^2$ trong bản đồ chiếu nổi (@prop:tlie-round-metric). Mặt xuyến mang mêtric dẹt và mêtric của mặt xuyến tròn xoay.
- Mọi đa tạp đều có một mêtric Riemann, dán từ các mêtric địa phương bằng một phân hoạch đơn vị (@thm:tlie-metric-exists).
- Một mêtric cho độ dài của các đường cong (@def:tlie-length) và khoảng cách Riemann (@def:tlie-riemannian-distance). Khoảng cách này là một mêtric sinh ra tôpô của đa tạp (@thm:tlie-distance-metrizes). Trên $S^2$ với mêtric tròn, nó là góc $\arccos(p \cdot q)$.
- Một phép đẳng cự giữ nguyên mêtric (@def:tlie-isometry). Các ánh xạ trực giao là các phép đẳng cự của $S^2$.
- Các đẳng cấu nhạc hạ và nâng chỉ số bằng một mêtric. Gradient $\operatorname{grad} f = (df)^\sharp$ có các thành phần @eq:tlie-gradient-coordinates (@def:tlie-gradient). Trên một đa tạp con của $\mathbb{R}^N$, nó là hình chiếu của gradient Euclid (@prop:tlie-gradient-height). Hàm độ cao của mặt xuyến dựng đứng có gradient với bốn không điểm.
- Đạo hàm Lie $\mathcal{L}_X A$ là đạo hàm tại $t = 0$ của kéo lùi $\theta_t^* A$ theo dòng của $X$ (@def:tlie-lie-derivative). Trên các hàm nó là $Xf$, và trên các trường vectơ nó là móc Lie $[X, Y]$ (@thm:tlie-lie-bracket).
- Quy tắc tích và công thức @eq:tlie-lie-formula tính đạo hàm Lie mà không cần dòng (@prop:tlie-product-rule), và $\mathcal{L}_X df = d(Xf)$ (@prop:tlie-lie-d). Một trường tensor bất biến dưới một dòng khi và chỉ khi đạo hàm Lie của nó bằng $0$ (@thm:tlie-invariance).
- Một trường Killing là một trường với $\mathcal{L}_X g = 0$ (@def:tlie-killing), và các trường Killing tạo thành một đại số Lie. Trên $\mathbb{R}^n$, chúng là các trường $A\mathbf{x} + \mathbf{b}$ với $A$ phản đối xứng (@prop:tlie-killing-plane). Trên $S^2$ với mêtric tròn, chúng là các trường quay $V_{\mathbf{a}}$ (@thm:tlie-killing-sphere). Mặt xuyến dẹt có hai trường Killing độc lập, còn mặt xuyến tròn xoay có một (@ex:tlie-killing-tori).
- Dạng cơ bản thứ nhất của G3 là mêtric cảm sinh của một mặt, và Theorema Egregium biến độ cong Gauss thành một hàm của mêtric (@sec:tlie-link-g3).
- Trên máy tính, độ dài của đường cong được tính bằng công thức Simpson (@alg:tlie-length), và đạo hàm Lie của một mêtric được tính bằng công thức hoặc bằng dòng (@alg:tlie-lie-derivative).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathfrak{X}^*(M)$ | không gian vectơ các trường đối vectơ trơn trên một đa tạp $M$ | @sec:tlie-covectors |
| $T^k(V^*)$ | không gian vectơ các $k$-tensor hiệp biến trên một không gian vectơ $V$ | @sec:tlie-tensor-bundles |
| $T^kT^*M$ | phân thớ các $k$-tensor hiệp biến trên các không gian tiếp xúc của $M$ | @sec:tlie-tensor-bundles |
| $F^*A$ | kéo lùi của một trường tensor hiệp biến $A$ theo một ánh xạ trơn $F$ | @sec:tlie-tensor-bundles |
| $\langle v, w \rangle_g$ | tích trong của một mêtric Riemann $g$ trên một không gian tiếp xúc | @sec:tlie-metrics |
| $\lvert v \rvert_g$ | độ dài của một vectơ tiếp xúc theo mêtric $g$ | @sec:tlie-metrics |
| $L_g(\gamma)$ | độ dài của một đường cong trơn từng khúc $\gamma$ theo mêtric $g$ | @sec:tlie-metrics |
| $d_g(p, q)$ | khoảng cách Riemann của mêtric $g$ | @sec:tlie-metrics |
| $v^\flat$ | đối vectơ $g(v, \cdot)$ nhận được bằng cách hạ chỉ số của $v$ | @sec:tlie-gradient |
| $\omega^\sharp$ | vectơ tiếp xúc nhận được bằng cách nâng chỉ số của đối vectơ $\omega$ | @sec:tlie-gradient |
| $\operatorname{grad} f$ | gradient của $f$ trên một đa tạp Riemann | @sec:tlie-gradient |
| $\theta_t^*$ | kéo lùi các trường tensor theo dòng của một trường vectơ | @sec:tlie-lie-derivative |
| $\mathcal{L}_X$ | đạo hàm Lie dọc theo trường vectơ $X$ | @sec:tlie-lie-derivative |
