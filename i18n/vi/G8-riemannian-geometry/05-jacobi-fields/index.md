---
title: "Trường Jacobi và điểm liên hợp"
source: content/G8-riemannian-geometry/05-jacobi-fields/index.md
source_hash: "4f66fd84"
translator: agent
reviewed_by: ""
---

Trong chương này $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$, nên mặt cầu đơn vị có độ cong $+1$. Hai người xuất phát từ cùng một điểm và đi theo hai đường trắc địa có hướng lệch nhau một góc nhỏ. Trên một mặt cầu, họ gặp lại nhau sau nửa vòng. Trên một mặt phẳng, họ không bao giờ gặp lại, và khoảng cách giữa họ tăng tỉ lệ với độ dài quãng đường. Trên một mặt phẳng hyperbolic, khoảng cách đó tăng theo hàm mũ (@fig:jac-opening).

::: figure fig:jac-opening {fig=g8-jac-opening width=1.0}
Hình quạt giữa hai đường trắc địa có góc $\varepsilon = \frac{1}{2}$. (a) Trên mặt cầu đơn vị, hình quạt khép lại tại điểm đối tâm. (b) Các hình quạt của ba mặt phẳng mô hình, được vẽ duỗi thẳng dọc theo đường giữa của chúng. Chiều cao tại $r$ là độ dài $\frac{1}{2} \sin r$, $\frac{1}{2} r$ hoặc $\frac{1}{2} \sinh r$ của cung tròn.
:::

Chương này tìm phương trình cho khoảng cách giữa các đường trắc địa gần nhau. Phương trình đó tuyến tính, và hệ số duy nhất của nó là độ cong. Vì thế độ cong quyết định ba điều: các đường trắc địa từ một điểm có gặp lại nhau không, các hình cầu lớn bao nhiêu, và những mêtric nào trùng nhau gần một điểm.

## Mục tiêu

Sau chương này, bạn có thể:

- viết ra và giải phương trình Jacobi trong các không gian có độ cong hằng và trong $\mathbb{C}P^n$;
- tính đạo hàm của $\exp_p$ từ các trường Jacobi;
- tìm các điểm liên hợp và bội của chúng;
- chứng minh rằng không có điểm liên hợp nào nếu $K \le 0$;
- chặn mật độ thể tích trong tọa độ cực bởi độ cong Ricci;
- dùng định lý Cartan để quyết định xem hai mêtric có đẳng cự gần hai điểm hay không;
- tìm các tiêu điểm của một đa tạp con của $\mathbb{R}^n$.

## Kiến thức cần có

Từ Chương 2, bạn cần đạo hàm hiệp biến dọc theo một đường cong (@thm:lcc-along-curve) và [[parallel-transport|phép vận chuyển song song]]. Từ Chương 3, bạn cần dòng trắc địa (@thm:rgeo-geodesic-flow), ánh xạ mũ (@def:rgeo-exp) và bổ đề Gauss (@thm:rgeo-gauss-lemma). Từ Chương 4, bạn cần [[riemann-curvature-tensor|tensor độ cong]] với các tính đối xứng của nó, [[sectional-curvature|độ cong thiết diện]] và [[ricci-curvature|độ cong Ricci]]. Từ G3, bạn cần tọa độ cực trên một mặt (@thm:geo-jacobi-polar). Từ G4, bạn cần dòng và trường Killing.
