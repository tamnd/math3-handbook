---
title: "Định lý cơ bản của hình học xạ ảnh"
source: content/G25-incidence-geometry-and-buildings/04-projective-fundamental-theorem/index.md
source_hash: "5db38ef2"
translator: agent
reviewed_by: ""
---

Bình phương mỗi tọa độ. Trên trường $\mathbb{F}_4$ có bốn phần tử, phép này biến điểm $[x : y : z]$ của mặt phẳng $\mathbf{P}^2(\mathbb{F}_4)$ thành $[x^2 : y^2 : z^2]$. Ánh xạ này là một song ánh trên $21$ điểm, và ánh xạ này biến các đường thẳng lên các đường thẳng. @fig:fprj-squares cho thấy bảy điểm bất động của ánh xạ này. Bốn trong số các điểm đó tạo thành một mục tiêu, và trên một trường, một ma trận cố định mỗi điểm của một mục tiêu thì cho ánh xạ đồng nhất. Vậy không ma trận nào cho ánh xạ này.

::: figure fig:fprj-squares {fig=g25-fprj-squares width=0.85}
$21$ điểm của $\mathbf{P}^2(\mathbb{F}_4)$. $16$ điểm $[x : y : 1]$ nằm trong một hình vuông, với $x$ và $y$ theo thứ tự $0, 1, \omega, \omega^2$. Năm điểm $[1 : m : 0]$ và $[0 : 1 : 0]$ của đường thẳng $z = 0$ nằm trong cột ở bên phải. Ánh xạ bình phương cố định bảy điểm có màu, và đổi chỗ hai đầu của mỗi cung.
:::

Định lý cơ bản nói rằng đây là điều mới duy nhất. Mỗi song ánh của một không gian xạ ảnh có số chiều ít nhất là $2$ biến các đường thẳng lên các đường thẳng là một ma trận cùng với một tự đẳng cấu của các số. Từ định lý này, ta được cấp của nhóm các phép cộng tuyến của một không gian hữu hạn và nhóm con ổn định của một mục tiêu. Ta cũng được các dạng nằm sau các phép đối xạ và các phép đối cực, và phiên bản afin. Trên một đường thẳng, các hàng điểm điều hòa của von Staudt thay cho các đường thẳng.

## Mục tiêu

Sau chương này, bạn có thể:

- tính toán với các ánh xạ nửa tuyến tính, và nói khi nào hai ánh xạ như vậy cho cùng một phép cộng tuyến;
- chứng minh định lý cơ bản của hình học xạ ảnh, kể cả trên $\mathbb{F}_2$ và với số chiều vô hạn;
- nêu cấp của nhóm gồm mọi phép cộng tuyến của $\mathbf{P}^{n-1}(\mathbb{F}_q)$;
- tìm nhóm con ổn định của một mục tiêu, kể cả trên các quaternion;
- viết mỗi phép elation thành một ma trận $I + u\varphi$, và chứng minh rằng các ma trận này sinh ra nhóm tuyến tính đặc biệt;
- chứng minh định lý von Staudt trên đường thẳng xạ ảnh;
- viết một phép đối xạ thành một dạng, và chia các phép đối cực thành các phép đối cực của dạng thay phiên và của dạng Hermite.

## Kiến thức cần có

Chương này dùng các không gian $\mathbf{P}(V)$ của Chương 3 cùng với các không gian con của chúng (@prop:vebl-linear, @prop:vebl-linear-dimension, @thm:vebl-basis, @lem:vebl-join) và các phép cộng tuyến có tâm của một không gian (@def:vebl-central, @lem:vebl-determined). Từ Chương 2, chương dùng đại số tuyến tính trên một [[division-ring|vành chia]] (@sec:dsrg-plane). Từ G2, chương dùng các phép biến đổi xạ ảnh, các mục tiêu và tỉ số kép (@sec:pmap-transformations, @sec:pmap-frames, @sec:pmap-cross-ratio), và định lý afin trên $\mathbb{R}$ (@thm:afg-fundamental). Từ A2, chương dùng các dạng thay phiên (@thm:form-symplectic-basis). Từ A5, chương dùng các tự đẳng cấu của một trường hữu hạn (@thm:ffld-galois-cyclic), và từ A6, chương dùng vành đối (@prop:lmod-right-is-left) và định lý nhỏ Wedderburn (@thm:csa-little-wedderburn).
