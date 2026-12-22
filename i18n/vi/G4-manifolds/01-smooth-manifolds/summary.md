---
title: Tóm tắt
source: content/G4-manifolds/01-smooth-manifolds/summary.md
source_hash: "98b01baf"
translator: agent
reviewed_by: ""
---

- Mặt cầu, mặt xuyến, mặt phẳng xạ ảnh và nhóm các phép quay đều cần nhiều hơn một bản đồ. Nơi hai bản đồ chồng lên nhau, ánh xạ chuyển $\varphi_\beta \circ \varphi_\alpha^{-1}$ so sánh chúng. Với hai bản đồ chiếu nổi của $S^2$, nó là phép nghịch đảo $\mathbf{u} \mapsto \mathbf{u}/\lVert \mathbf{u} \rVert^2$, với định thức Jacobi $-1/\lVert \mathbf{u} \rVert^4$ (@prop:smf-stereographic-transition).
- Hai bản đồ tương thích trơn khi cả hai ánh xạ chuyển đều trơn. Một tập bản đồ trơn là một họ các bản đồ tương thích phủ một đa tạp tôpô. Mỗi tập bản đồ trơn nằm trong đúng một tập bản đồ tối đại (@thm:smf-maximal-atlas), và một đa tạp trơn là một đa tạp tôpô cùng với một tập bản đồ tối đại, gọi là cấu trúc trơn của nó (@def:smf-smooth-manifold).
- Bản đồ $t \mapsto t^3$ của $\mathbb{R}$ không tương thích với ánh xạ đồng nhất, nên nó cho một cấu trúc trơn thứ hai (@prop:smf-cube-root). Đường thẳng có hai gốc thỏa mọi điều kiện trừ tính Hausdorff (@prop:smf-two-origins).
- Bổ đề bản đồ cho đa tạp trơn dựng một đa tạp từ một tập hợp và các ánh xạ có ảnh mở, các ánh xạ chuyển trơn, một phủ đếm được và một điều kiện tách (@thm:smf-chart-lemma).
- Các tập con mở, như $\mathrm{GL}_n(\mathbb{R})$, đồ thị của các ánh xạ trơn và tích của các đa tạp đều là đa tạp. Mặt cầu $S^n$ có hai bản đồ chiếu nổi và $2n + 2$ bản đồ đồ thị, và chúng cho cùng một cấu trúc trơn (@thm:smf-sphere).
- Không gian xạ ảnh thực $\mathbb{R}P^n$ có $n + 1$ bản đồ afin, với các ánh xạ chuyển hữu tỉ (@thm:smf-projective). Đa tạp Grassmann $\mathrm{Gr}(k, \mathbb{R}^n)$ gồm các không gian con $k$ chiều có các bản đồ cho bởi đồ thị của các ánh xạ tuyến tính, và nó là một đa tạp có số chiều $k(n - k)$ (@prop:smf-grassmannian-dimension).
- Nhóm các phép quay $SO(3)$ là quả cầu đóng bán kính $\pi$ với các điểm biên đối nhau được dán lại, tức là $\mathbb{R}P^3$ (@prop:smf-so3-ball). Các bản đồ Cayley biến nó thành một đa tạp trơn compact có số chiều $3$, và bốn bản đồ trong số đó phủ nó (@thm:smf-so3).
- Một đa tạp có biên có các bản đồ vào nửa không gian trên đóng $\mathbb{H}^n$. Biên $\partial M$ của nó là một đa tạp không có biên với số chiều $n - 1$, và phần trong của nó là một đa tạp có số chiều $n$ (@thm:smf-boundary-manifold). Quả cầu đóng có biên $S^{n-1}$, còn hình vuông có các góc mà những bản đồ này không cho phép.
- Mỗi mặt chính quy của G3 là một $2$-đa tạp trơn, với các tham số hóa của nó là nghịch đảo của các bản đồ (@prop:smf-regular-surface).
- Bằng máy tính, ta có thể kiểm tra một ánh xạ chuyển và ma trận Jacobi của nó tại nhiều điểm. Ta cũng có thể tính trục và góc của một phép quay, điểm của nó trong quả cầu và vectơ Cayley của nó (@alg:smf-transition, @alg:smf-axis-angle).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{R}P^n$ | không gian xạ ảnh thực có số chiều $n$ | @sec:smf-projective |
| $\mathrm{Gr}(k, \mathbb{R}^n)$ | đa tạp Grassmann, tập các không gian con $k$ chiều của một không gian vectơ, như $\mathrm{Gr}(k, V)$ | @sec:smf-projective |
| $\mathbb{H}^n$ | nửa không gian trên đóng của $\mathbb{R}^n$, các điểm với $x^n \geq 0$ | @sec:smf-boundary |
| $\partial M$ | biên của một đa tạp có biên $M$ | @sec:smf-boundary |
| $\operatorname{Int} M$ | phần trong của một đa tạp có biên $M$ | @sec:smf-boundary |
