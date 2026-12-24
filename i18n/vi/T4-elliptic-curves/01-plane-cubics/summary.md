---
title: Tóm tắt
source: content/T4-elliptic-curves/01-plane-cubics/summary.md
source_hash: "aa790be9"
translator: agent
reviewed_by: ""
---

- Một đường thẳng qua hai điểm hữu tỉ của một đường bậc ba cắt nó tại một điểm thứ ba; tiếp tuyến tại $(3, 5)$ trên $y^2 = x^3 - 2$ cho $(129/100, 383/1000)$ (@prop:cubc-fermat-tangent).
- Mặt phẳng xạ ảnh $\mathbb{P}^2(K)$ là tập các đường thẳng qua gốc tọa độ của $K^3$ (@def:cubc-projective-plane); $\mathbb{P}^2(\mathbb{F}_2)$ có bảy điểm và bảy đường thẳng (@prop:cubc-fp-plane). Một đường cong được cho bởi một đa thức thuần nhất (@def:cubc-projective-curve); một đường bậc ba Weierstrass có một điểm $O$ ở vô cực (@ex:cubc-weierstrass-infinity).
- Một đường thẳng không nằm trong một đường cong bậc $d$ cắt nó tại nhiều nhất $d$ điểm tính cả bội (@def:cubc-multiplicity), và đúng $d$ điểm trên một trường đóng đại số (@thm:cubc-line-cubic). Tiếp tuyến tại một điểm không kỳ dị $R$ là $F_X(R)X + F_Y(R)Y + F_Z(R)Z = 0$ (@lem:cubc-taylor), một điểm uốn là một điểm mà tại đó tiếp tuyến cắt đường cong ba lần (@def:cubc-flex), và $O$ là một điểm uốn (@ex:cubc-o-flex). Một cônic cắt một đường cong bậc $d$ tại $2d$ điểm (@prop:cubc-bezout-conic), là trường hợp $e = 2$ của định lý Bézout (@rem:cubc-bezout).
- Một điểm kỳ dị là một điểm mà tại đó gradient triệt tiêu (@def:cubc-singular), được kiểm tra trong bản đồ bằng $f = f_x = f_y = 0$ (@thm:cubc-singular-test). Nếu đường bậc ba không phải là ba đường thẳng đồng quy thì điểm kỳ dị là một điểm nút hoặc một điểm lùi (@def:cubc-node-cusp), và cả hai trường hợp đều được tham số hóa (@prop:cubc-node-cusp). Với $2 \neq 0$, $y^2 = f(x)$ không kỳ dị khi và chỉ khi $\Delta(f) \neq 0$ (@prop:cubc-weierstrass-smooth), nhưng điều này không đúng trong đặc số 2 (@pit:cubc-char-two).
- Một đường bậc ba không kỳ dị không chứa đường thẳng nào (@lem:cubc-no-line). Quy tắc cho $P * Q$ và $P + Q = O * (P * Q)$ (@def:cubc-chord-tangent), hữu tỉ khi $P$ và $Q$ hữu tỉ (@thm:cubc-rational-third), với các công thức của @sec:cubc-chord-tangent và @alg:cubc-third.
- Các điểm hữu tỉ của $y^2 = x^3 - x$ là $O$, $(0, 0)$ và $(\pm 1, 0)$ (@prop:cubc-e3-points). Vì vậy nó không có tham số hóa hữu tỉ (@thm:cubc-not-rational), và trường hàm của nó không siêu việt thuần túy (@cor:cubc-function-field).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{P}^2(K)$ | mặt phẳng xạ ảnh trên trường $K$ | @sec:cubc-projective |
| $\mathbb{P}^1(K)$ | đường thẳng xạ ảnh trên trường $K$ | @sec:cubc-projective |
| $[x : y : z]$ | điểm của mặt phẳng xạ ảnh sinh bởi $(x, y, z)$ | @sec:cubc-projective |
| $C(L)$ | các điểm của đường cong $C$ có tọa độ trong trường $L$ | @sec:cubc-projective |
| $O$ | điểm $[0 : 1 : 0]$ ở vô cực của một đường bậc ba Weierstrass | @sec:cubc-projective |
| $I_R(C, L)$ | bội giao của đường cong $C$ và đường thẳng $L$ tại $R$ | @sec:cubc-intersection |
| $\nabla F$ | gradient $(F_X, F_Y, F_Z)$ của một đa thức thuần nhất | @sec:cubc-intersection |
| $P * Q$ | điểm thứ ba của đường thẳng qua $P$ và $Q$ trên một đường bậc ba | @sec:cubc-chord-tangent |
| $P + Q$ | tổng $O * (P * Q)$ của hai điểm của một đường bậc ba Weierstrass | @sec:cubc-chord-tangent |
