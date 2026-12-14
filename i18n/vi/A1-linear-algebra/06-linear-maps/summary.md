---
title: Tóm tắt
source: content/A1-linear-algebra/06-linear-maps/summary.md
source_hash: "f9ab2da5"
translator: agent
reviewed_by: ""
---

- Ánh xạ tuyến tính $T \colon V \to W$ bảo toàn tổng và bội. Nó biến $\mathbf{0}$ thành $\mathbf{0}$ và biến mỗi tổ hợp tuyến tính thành tổ hợp cùng hệ số của các ảnh. Ma trận, phép lấy đạo hàm, phép lấy tích phân, phép lấy giá trị, phép chuyển vị, vết và các phép dịch dãy số đều là ánh xạ tuyến tính.
- Một ánh xạ tuyến tính được xác định bởi các giá trị của nó trên một cơ sở, và các giá trị này có thể chọn tùy ý (@prop:map-from-basis).
- Hạt nhân $\ker T$ và ảnh $\operatorname{im} T$ là các không gian con. Ánh xạ là đơn ánh khi và chỉ khi $\ker T = \{\mathbf{0}\}$. Các nghiệm của $T\mathbf{v} = \mathbf{w}$ là một nghiệm cộng với hạt nhân.
- Định lý hạng và số khuyết: $\dim V = \dim \ker T + \dim \operatorname{im} T$ với $V$ hữu hạn chiều. Một đơn ánh không thể làm giảm số chiều, một toàn ánh không thể làm tăng số chiều, và giữa hai không gian có cùng số chiều hữu hạn, đơn ánh và toàn ánh là như nhau.
- Mỗi ánh xạ tuyến tính từ $\mathbb{R}^n$ vào $\mathbb{R}^m$ là một ma trận, với các cột $T\mathbf{e}_j$. Theo các cơ sở $\mathcal{B}$ và $\mathcal{C}$, ma trận $[T]_{\mathcal{C}\mathcal{B}}$ có các cột $[T\mathbf{v}_j]_{\mathcal{C}}$, và $[T\mathbf{v}]_{\mathcal{C}} = [T]_{\mathcal{C}\mathcal{B}}[\mathbf{v}]_{\mathcal{B}}$. Ma trận của ánh xạ hợp là tích các ma trận.
- Ma trận chuyển cơ sở $P$ có các cột là các vectơ cơ sở mới viết theo tọa độ cũ. Nó biến tọa độ mới thành tọa độ cũ, và ma trận của một toán tử theo cơ sở mới là $P^{-1}AP$.
- Các ma trận của một toán tử theo các cơ sở khác nhau là đồng dạng. Các ma trận đồng dạng có cùng vết và cùng hạng, nhưng cùng vết và cùng hạng không làm cho các ma trận đồng dạng.
- Đẳng cấu là một ánh xạ tuyến tính song ánh, và ánh xạ ngược của nó là tuyến tính. Hai không gian hữu hạn chiều đẳng cấu với nhau khi và chỉ khi chúng có cùng số chiều.
- Với một ma trận vuông $A$, bảy khẳng định là cùng một tính chất. Đó là: $A$ khả nghịch, $A\mathbf{x} = \mathbf{0}$ chỉ có nghiệm $\mathbf{0}$, các cột độc lập tuyến tính, các cột sinh ra cả không gian, hạng đầy đủ, dạng rút gọn là $I$, và $A$ là tích của các ma trận sơ cấp.
- Tọa độ thuần nhất thêm một thành phần cuối bằng 1. Khi đó phép tịnh tiến, phép quay quanh một điểm bất kỳ và phép phối cảnh của camera trở thành ma trận, và cả một chuỗi bước trở thành một tích duy nhất.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\ker T$ | hạt nhân của một ánh xạ tuyến tính, gồm các vectơ bị nó biến thành 0 | @sec:kernel-and-image |
| $\operatorname{im} T$ | ảnh của một ánh xạ tuyến tính, gồm các vectơ $T\mathbf{v}$ mà nó đạt tới | @sec:kernel-and-image |
| $[T]_{\mathcal{C}\mathcal{B}}$ | ma trận của $T$ theo cơ sở $\mathcal{B}$ của tập nguồn và cơ sở $\mathcal{C}$ của tập đích | @sec:matrix-of-a-map |
| $V \cong W$ | hai không gian vectơ $V$ và $W$ đẳng cấu với nhau | @sec:isomorphisms |
