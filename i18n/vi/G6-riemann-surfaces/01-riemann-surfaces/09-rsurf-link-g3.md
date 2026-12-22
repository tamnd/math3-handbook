---
title: "Liên kết: tọa độ đẳng nhiệt"
source: content/G6-riemann-surfaces/01-riemann-surfaces/09-rsurf-link-g3.md
source_hash: "f188dcb7"
translator: agent
reviewed_by: ""
---

G3 nghiên cứu các mặt trong $\mathbb{R}^3$ cùng với dạng cơ bản thứ nhất của chúng. Mục này chứng tỏ rằng mỗi mặt chính quy định hướng liên thông là một mặt Riemann, và giống của G3 là giống của Mục 1.8. Các chương sau không phụ thuộc vào mục này.

## Tọa độ đẳng nhiệt {#sec:rsurf-link-g3-isothermal link=G3}

Một tham số hóa $\mathbf{x}(u, v)$ của một mặt chính quy $S$ có tọa độ đẳng nhiệt khi $E = G$ và $F = 0$ (@def:ffm-isothermal). Khi đó dạng cơ bản thứ nhất là $\lambda (du^2 + dv^2)$ với $\lambda > 0$, nên $\mathbf{x}$ bảo toàn góc. Theo @thm:ffm-isothermal-existence, mỗi điểm của $S$ nằm trong ảnh của một tham số hóa như vậy. G3 phát biểu định lý này mà không chứng minh, và @thm:msf-isothermal chứng minh nó cho các mặt cực tiểu.

Cho $S$ được định hướng, và chỉ dùng các tham số hóa đẳng nhiệt phù hợp với định hướng. Viết $z = u + i v$, để mỗi ánh xạ ngược $\mathbf{x}^{-1}$ là một bản đồ nhận giá trị trong $\mathbb{C}$. Cho $\mathbf{x}$ và $\mathbf{y}$ là hai tham số hóa như vậy, và $f = \mathbf{x}^{-1} \circ \mathbf{y}$ là ánh xạ chuyển của chúng. Cả hai đều kéo lùi dạng cơ bản thứ nhất thành một bội dương của $du^2 + dv^2$. Vậy đạo hàm của $f$ tại mỗi điểm là một bội dương của một ma trận trực giao. Định thức của nó dương, nên nó là một phép quay nhân với một phép vị tự, tức một ma trận $\begin{pmatrix} a & -b \\ b & a \end{pmatrix}$. Đây là các phương trình Cauchy-Riemann, nên $f$ chỉnh hình. Các bản đồ đẳng nhiệt phù hợp với định hướng tạo thành một tập bản đồ chỉnh hình trên $S$. Một mặt chính quy định hướng liên thông là Hausdorff và có cơ sở đếm được, vì là một không gian con của $\mathbb{R}^3$, nên nó là một mặt Riemann. Cấu trúc phức của nó chỉ phụ thuộc vào mêtric và định hướng: một phép đẳng cự bảo toàn định hướng là một ánh xạ song chỉnh hình.

Với một mặt cực tiểu, ta có nhiều hơn thế. Các hàm tọa độ của một tham số hóa đẳng nhiệt là điều hòa, nên gần mỗi điểm chúng là phần thực của các hàm chỉnh hình. Đây là biểu diễn Weierstrass của G3, Chương 11. Ngược lại, Chương 9 chứng tỏ rằng mỗi mặt Riemann mang một mêtric có độ cong hằng, tương thích với cấu trúc phức của nó.

## Giống của G3 {#sec:rsurf-link-g3-genus link=G3}

G3 định nghĩa giống của một mặt liên thông compact bằng các quai rời nhau của nó (@def:ggb-genus), và chứng tỏ rằng một mặt giống $g$ có đặc trưng Euler $2 - 2g$ (@thm:ggb-classification). Theo @eq:rsurf-euler-genus, cùng con số đó xác định giống của Mục 1.8. Vậy với một mặt chính quy định hướng liên thông compact $S$, giống của G3 là giống $g(S)$ của cấu trúc phức ở trên, và định lý Gauss-Bonnet toàn cục có dạng
$$ \iint_S K \, dA = 2 \pi (2 - 2 g(S)) , $$
theo @thm:ggb-gauss-bonnet. Định lý đó nói về các mặt trong $\mathbb{R}^3$, nhưng cùng công thức đúng cho một mêtric trên một mặt định hướng compact trừu tượng. Vậy trên một mặt Riemann compact với một mêtric có độ cong hằng $K$, giống xác định dấu của $K$: $K > 0$ khi $g = 0$, $K = 0$ khi $g = 1$ và $K < 0$ khi $g \ge 2$. Chương 10 dùng trường hợp cuối, với mặt phẳng hyperbolic.
