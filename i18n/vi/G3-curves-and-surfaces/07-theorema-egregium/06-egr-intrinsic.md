---
title: Nội tại và ngoại tại
source: content/G3-curves-and-surfaces/07-theorema-egregium/06-egr-intrinsic.md
source_hash: "1c9f638d"
translator: agent
reviewed_by: ""
---

Theorema Egregium chia các đại lượng của một mặt thành hai loại. Một số có thể được đo bởi một cư dân của mặt, người biết độ dài của các đường cong trên mặt và không biết gì về không gian xung quanh. Số khác cần đến không gian. Mục này làm cho cách phân loại đó chính xác, áp dụng nó cho các đại lượng của Chương 3 đến Chương 6, rồi bỏ hẳn không gian: một mặt có thể được cho chỉ bằng dạng cơ bản thứ nhất của nó.

## Hai loại

::: definition def:egr-intrinsic (Tính chất nội tại)
Giả sử với mỗi mặt chính quy có cho một đại lượng, dưới dạng một hàm trên mặt hay một số cho mỗi miền. Nó là một **tính chất nội tại** khi mọi phép đẳng cự địa phương đều giữ nguyên nó. Tức là, nếu $\boldsymbol{\varphi} \colon V \to \bar S$ là một phép đẳng cự địa phương, thì đại lượng của $\bar S$ tại $\boldsymbol{\varphi}(\mathbf{p})$ bằng đại lượng của $S$ tại $\mathbf{p}$. Một đại lượng không nội tại là [ngoại tại]{.idx}.
:::

::: lean def:egr-intrinsic
:::

Theo @thm:ffm-isometry-criterion một phép đẳng cự địa phương là một ánh xạ giữ nguyên $E$, $F$, $G$ trong các bản đồ tương ứng. Vậy một đại lượng là nội tại khi có một quy tắc tính nó trong mỗi bản đồ từ $E$, $F$, $G$ và các đạo hàm của chúng, và quy tắc đó như nhau cho mọi mặt. Độ dài của đường cong, góc giữa các đường cong và diện tích của các miền là nội tại theo Chương 4. Các ký hiệu Christoffel của một bản đồ là nội tại theo @prop:egr-christoffel-formulas, và độ cong Gauss là nội tại theo @thm:egr-theorema-egregium. Để chứng minh một đại lượng là ngoại tại, chỉ cần một cặp mặt đẳng cự địa phương trên đó nó khác nhau. Mặt phẳng và mặt trụ là một cặp như thế cho pháp tuyến $\mathbf{N}$, các độ cong chính và độ cong trung bình.

::: example ex:egr-sorting (Các đại lượng của Chương 3 đến Chương 6)
Bảng sau phân loại các đại lượng của các chương trước, và @fig:egr-intrinsic cho thấy chúng phụ thuộc vào nhau thế nào. Mỗi mục của cột phải không giữ được trên mặt phẳng và mặt trụ, hoặc trên mặt dây xích và mặt đinh ốc của @fig:egr-helicoid-catenoid. Ở đó các đường tiệm cận của một mặt đi tới các đường cong chính của mặt kia.

| Nội tại | Ngoại tại |
| --- | --- |
| độ dài của một đường cong, khoảng cách dọc theo mặt | pháp tuyến đơn vị $\mathbf{N}$ và ánh xạ Gauss |
| góc giữa hai đường cong | dạng cơ bản thứ hai $e$, $f$, $g$ |
| diện tích của một miền | các độ cong chính $k_1$, $k_2$ và các phương chính |
| $E$, $F$, $G$ trong các bản đồ tương ứng | độ cong trung bình $H$ |
| các ký hiệu Christoffel $\Gamma^k_{ij}$ | độ cong pháp tuyến của một đường cong |
| độ cong Gauss $K$ và $\iint K\,dA$ | các đường cong chính và các đường tiệm cận |
| tọa độ đẳng nhiệt và tọa độ trực giao | các điểm rốn, và loại của một điểm khi $K = 0$ |

Loại của một điểm khi $K \ne 0$ là nội tại, vì nó là dấu của $K$. Khi $K = 0$, mặt phẳng có các điểm dẹt còn mặt trụ có các điểm parabolic, nên phần đó là ngoại tại.
:::

::: figure fig:egr-intrinsic {fig=g3-egr-intrinsic width=1.0}
Các đại lượng của một mặt và dữ liệu mà chúng đến từ đó. Các đại lượng nội tại (trái) đến từ $E$, $F$, $G$; các mũi tên chỉ các công thức tính chúng. Các đại lượng ngoại tại (phải) cần thêm $e$, $f$, $g$. Độ cong Gauss có hai mũi tên: một từ toán tử hình dạng, như trong Chương 6, và một từ các ký hiệu Christoffel, tức phương trình Gauss của chương này.
:::

## Các mặt được cho bởi một mêtric

Các đại lượng nội tại chỉ cần $E$, $F$, $G$. Vậy ta có thể định nghĩa chúng cho ba hàm không đến từ ánh xạ nào vào không gian.

::: definition def:egr-abstract-metric (Mặt trừu tượng)
Một **mặt trừu tượng** được cho bởi một mêtric là một tập mở $U \subseteq \mathbb{R}^2$ cùng với ba hàm trơn $E$, $F$, $G$ trên $U$ sao cho $E > 0$ và $EG - F^2 > 0$. Ta viết mêtric là $ds^2 = E\,du^2 + 2F\,du\,dv + G\,dv^2$. Độ dài của một đường cong $\mathbf{c}(t) = (u(t), v(t))$, góc giữa hai đường cong và diện tích của một miền được cho bởi các công thức của Chương 4. Các ký hiệu Christoffel được cho bởi @eq:egr-christoffel-systems, và độ cong Gauss bởi @eq:egr-brioschi.
:::

::: lean def:egr-abstract-metric
:::

Một mặt chính quy với một bản đồ $\mathbf{x} \colon U \to S$ cho một mặt trừu tượng trên $U$, và hai mặt này có cùng các đại lượng nội tại. Một mặt trừu tượng không nhất thiết đến từ một mặt trong không gian. Khi nó đến từ một mặt như thế, bản đồ $\mathbf{x}$ với $\mathbf{x}_u \cdot \mathbf{x}_u = E$, $\mathbf{x}_u \cdot \mathbf{x}_v = F$, $\mathbf{x}_v \cdot \mathbf{x}_v = G$ là một ánh xạ đẳng cự của mêtric vào $\mathbb{R}^3$. Định lý Bonnet cho biết khi nào một ánh xạ như thế tồn tại với cả một dạng cơ bản thứ hai cho trước. Sau đây là ba mặt trừu tượng mà phần còn lại của cuốn sách dùng đến.

::: example ex:egr-half-plane (Nửa mặt phẳng với ds² = (du² + dv²)/v²)
Cho $U = \{ (u, v) : v > 0 \}$ với $E = G = 1/v^2$ và $F = 0$. Tọa độ là đẳng nhiệt với $\lambda = v^{-2}$, nên $\log\lambda = -2\log v$ và $\Delta(\log\lambda) = 2/v^2$. Theo @eq:egr-isothermal,
$$ K = -\frac{2/v^2}{2/v^2} = -1 $$
tại mọi điểm. Chương 12 gọi mặt trừu tượng này là mặt phẳng hyperbolic, và định lý Hilbert ở đó cho thấy rằng không có mặt chính quy nào trong không gian đẳng cự với toàn bộ nó.
:::

::: example ex:egr-flat-torus (Mặt xuyến dẹt)
Lấy $U = \mathbb{R}^2$ với $E = G = 1$ và $F = 0$, và quy ước rằng hai điểm có tọa độ sai khác một vectơ có tọa độ nguyên là cùng một điểm. Mêtric không đổi dưới các phép tịnh tiến này, nên độ dài, góc, diện tích và $K$ có nghĩa trên không gian thương, tức hình vuông đơn vị với các cạnh đối diện được dán lại. Vì $E$, $F$, $G$ là hằng, mọi ký hiệu Christoffel bằng $0$ và $K = 0$. Không gian thương là compact. Theo @cor:gcv-no-compact-nonpositive, không có mặt chính quy compact nào có $K \le 0$ tại mọi điểm. Vậy không có mặt chính quy nào trong không gian đẳng cự với mặt xuyến dẹt, dù mêtric này đơn giản hết mức một mêtric có thể. Mặt xuyến tròn xoay của @eq:gmap-torus là cùng không gian đó với một mêtric khác, với $K > 0$ ở phía ngoài và $K < 0$ ở phía trong.
:::

::: example ex:egr-cone-metric (Một mêtric dẹt theo hai cách)
Mêtric $ds^2 = du^2 + u^2\,dv^2$ trên $u > 0$ có $K = 0$ theo @eq:egr-orthogonal, vì $E_v = 0$ và $G_u/\sqrt{EG} = 2u/u = 2$ là hằng. Nó là mêtric của mặt phẳng trong tọa độ cực. Với $v$ trong một khoảng có độ dài $2\pi\sin\alpha$, cùng công thức đó mô tả một mặt nón có nửa góc ở đỉnh $\alpha$ được cắt dọc theo một đường thẳng từ đỉnh của nó rồi trải phẳng ra. Mặt nón và mặt phẳng đẳng cự địa phương, như @fig:egr-opening cho thấy. Quanh đỉnh thì chúng khác nhau: một đường tròn nhỏ quanh đỉnh của mặt nón có độ dài $2\pi\sin\alpha \cdot u$, không phải $2\pi u$. Chương 9 đo sự thiếu hụt này bằng định lý Gauss-Bonnet.
:::

Quan điểm nội tại cho một cách tính toán trên một mặt mà hoàn toàn không dùng đến không gian, và đó là quan điểm mà Chương 8 dùng cho các đường trắc địa. Gauss dùng nó năm 1827, và Riemann mở rộng nó cho số chiều bất kỳ năm 1854. Trong G8 một đa tạp Riemann là một không gian được dán từ các mặt trừu tượng như thế này, hoặc các tương tự của chúng ở số chiều cao hơn, với các phép đổi tọa độ đẳng cự.

::: check chk:egr-intrinsic
1. Độ dài của biên của một miền có nội tại không? Độ cong toàn phần $\iint_R K\,dA$ của một miền $R$ thì sao?
2. Tìm $K$ cho mêtric $ds^2 = du^2 + \cosh^2 u\,dv^2$, và cho $ds^2 = du^2 + \sin^2 u\,dv^2$ với $0 < u < \pi$.
:::
