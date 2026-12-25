---
title: Tóm tắt
source: content/G3-curves-and-surfaces/02-global-plane-curves/summary.md
source_hash: "24bee43d"
translator: agent
reviewed_by: ""
---

- Một đường cong phẳng theo độ dài cung có $\mathbf{T}' = \kappa_s J\mathbf{T}$, trong đó $J$ là phép quay một góc $\pi/2$. Với một tham số bất kỳ, $\kappa_s = \det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'')/\lVert \boldsymbol{\gamma}' \rVert^3$ (@def:gpc-signed-curvature, @prop:gpc-signed-formula).
- Một trường vectơ đơn vị liên tục dọc theo một đường cong có một hàm góc liên tục, duy nhất sai khác một bội của $2\pi$ (@thm:gpc-lifting). Góc của vectơ tiếp tuyến đơn vị có đạo hàm $\kappa_s$, và $\kappa_s$ xác định một đường cong phẳng sai khác một phép dời hình thuận (@prop:gpc-angle-derivative, @thm:gpc-plane-fundamental).
- Chỉ số quay của một đường cong đóng là độ thay đổi của hàm góc chia cho $2\pi$. Nó là một số nguyên, bằng $\frac{1}{2\pi}\int_0^L \kappa_s\,ds$, và không đổi qua một đồng luân chính quy (@thm:gpc-rotation-integer, @prop:gpc-homotopy-invariant). Theo định lý Whitney-Graustein, nó là bất biến duy nhất của đồng luân chính quy (@thm:gpc-whitney-graustein).
- Một đường cong đóng đơn có chỉ số quay $\pm 1$ (@thm:gpc-hopf). Khi có góc, tổng của tích phân của $\kappa_s$ và các góc ngoài bằng $\pm 2\pi$ (@thm:gpc-hopf-piecewise).
- Một đường cong đóng đơn là lồi khi và chỉ khi $\kappa_s$ không đổi dấu (@thm:gpc-convex). Một đường cong đóng trong không gian có độ cong toàn phần ít nhất là $2\pi$, với dấu bằng cho các đường cong lồi phẳng (@thm:gpc-fenchel), và một đường cong bị thắt nút có độ cong toàn phần lớn hơn $4\pi$ (@thm:gpc-fary-milnor).
- Một đường cong đóng đơn có độ dài $L$ bao một diện tích $A \le L^2/4\pi$, với dấu bằng chỉ xảy ra cho đường tròn (@thm:gpc-isoperimetric). Đa giác đều $n$ cạnh có tỉ số $\pi/(n\tan(\pi/n))$, tăng dần tới $1$ (@prop:gpc-polygons).
- Một đường oval thuộc lớp $C^3$ có ít nhất bốn đỉnh, là các điểm có $\kappa_s' = 0$ (@thm:gpc-four-vertex). Mọi hàm liên tục trên đường tròn có ít nhất hai cực đại địa phương và hai cực tiểu địa phương là độ cong của một đường cong đóng đơn (@thm:gpc-dahlberg).
- Các điểm lấy mẫu cho các góc quay, một chỉ số quay, một diện tích và một tỉ số đẳng chu. Chỉ số sai khi đường cong quay một góc $\pi$ hoặc lớn hơn giữa hai điểm mẫu (@alg:gpc-angle, @alg:gpc-rotation-index, @alg:gpc-isoperimetric).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\kappa_{s}(s)$ | độ cong có dấu của một đường cong phẳng tại tham số $s$ | @sec:gpc-signed |
| $\theta(s)$ | một hàm góc của vectơ tiếp tuyến đơn vị của một đường cong phẳng | @sec:gpc-signed |
