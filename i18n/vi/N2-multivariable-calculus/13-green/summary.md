---
title: Tóm tắt
source: content/N2-multivariable-calculus/13-green/summary.md
source_hash: "3aed3009"
translator: agent
reviewed_by: ""
---

- Biên định hướng dương $\partial D$ của một miền chạy sao cho $D$ ở bên trái: đường cong ngoài ngược chiều kim đồng hồ và các đường cong quanh các lỗ theo chiều kim đồng hồ (@def:positively-oriented-boundary). Rot vô hướng của $\mathbf{F} = (P, Q)$ là $\operatorname{curl} \mathbf{F} = Q_x - P_y$ (@def:scalar-curl).
- Định lý Green nói rằng $\int_{\partial D} P \, dx + Q \, dy = \iint_D (Q_x - P_y) \, dA$ với một trường thuộc lớp $C^1$ trên một tập mở chứa $D$. Với một hình chữ nhật, nó suy ra từ định lý cơ bản của giải tích trên mỗi đường thẳng và định lý Fubini (@thm:green-rectangle).
- Cùng một chứng minh dùng được cho một miền sơ cấp, là miền nằm giữa hai đồ thị trên trục $x$ và giữa hai đồ thị trên trục $y$ (@def:elementary-region, @thm:green-elementary).
- Với một miền được cắt thành các mảnh sơ cấp, các tích phân đường trên các cạnh trong triệt tiêu nhau, vì hai mảnh chạy dọc theo mỗi cạnh theo hai chiều ngược nhau (@prop:green-pieces). Với một hình vành khăn, điều này cho $\int_{C_2} - \int_{C_1} = \iint_A \operatorname{curl} \mathbf{F} \, dA$.
- Một đường cong đóng đơn cắt mặt phẳng thành một phần trong và một phần ngoài (@thm:jordan-curve), và định lý Green đúng cho phần trong của một đường cong đóng đơn $C^1$ từng khúc, có thể có lỗ (@thm:green-general).
- Trường góc có rot vô hướng bằng 0 nhưng có tích phân $2\pi$ quanh mỗi đường cong đóng đơn bao quanh gốc tọa độ; nó không xác định tại gốc tọa độ, nên định lý Green không áp dụng được ở đó (@prop:green-angle-field).
- Diện tích của một miền là $\int_{\partial D} x \, dy = -\int_{\partial D} y \, dx = \tfrac{1}{2} \int_{\partial D} x \, dy - y \, dx$ (@prop:area-line-integral). Với một đa giác, điều này cho công thức dây giày $\tfrac{1}{2} \sum (x_i y_{i+1} - x_{i+1} y_i)$ (@prop:shoelace, @alg:shoelace), và một máy đo diện tích tính cùng loại tích phân đường đó bằng cơ học.
- Lưu số $\int_{\partial D} \mathbf{F} \cdot \mathbf{T} \, ds$ là tích phân của rot vô hướng, và thông lượng $\int_{\partial D} \mathbf{F} \cdot \mathbf{n} \, ds$ là tích phân của độ phân kỳ $\operatorname{div} \mathbf{F} = P_x + Q_y$ (@def:flux-plane, @def:divergence-plane, @prop:green-flux-form). Rot vô hướng là lưu số trên một đơn vị diện tích, và độ phân kỳ là thông lượng trên một đơn vị diện tích.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{curl} \mathbf{F}$ | rot của một trường vectơ $\mathbf{F}$; trong mặt phẳng, đó là hàm $Q_x - P_y$ với $\mathbf{F} = (P, Q)$ | @sec:green-rectangle |
| $\operatorname{div} \mathbf{F}$ | độ phân kỳ của một trường vectơ $\mathbf{F}$, tổng các đạo hàm riêng của các tọa độ của nó | @sec:green-flux |
