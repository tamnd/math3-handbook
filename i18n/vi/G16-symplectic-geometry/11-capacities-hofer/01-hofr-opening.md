---
title: "Những kích thước mà các ánh xạ symplectic giữ nguyên"
source: content/G16-symplectic-geometry/11-capacities-hofer/01-hofr-opening.md
source_hash: "0997012b"
translator: agent
reviewed_by: ""
---

Một ánh xạ symplectic của $\mathbb{R}^{2n}$ giữ nguyên thể tích, nhưng thể tích không thấy được điều mà Chương 10 đã tìm ra. Mục này nói một kích thước tốt hơn phải có những tính chất nào, và một kích thước như vậy trả lời được những câu hỏi nào.

## Điều mà thể tích không thấy được

Thể tích của $Z(R)$ là vô hạn, và một hình cầu với bán kính bất kỳ có thể tích hữu hạn. Vậy thể tích cho phép đặt mỗi hình cầu vào mỗi hình trụ, và nó không thể cho định lý không nén được. Thể tích cũng thay đổi như $\lambda^{2n}$ dưới $z \mapsto \lambda z$, trong khi dạng $\omega_0$ thay đổi như $\lambda^2$.

Một kích thước dành cho hình học symplectic phải thay đổi như một diện tích. Nó không được tăng dưới các ánh xạ symplectic. Và nó phải hữu hạn và bằng nhau trên hình cầu $B^{2n}(1)$ và trên hình trụ $Z(1)$, vì định lý của Gromov nói rằng hai tập này lớn bằng nhau đối với các ánh xạ symplectic. Trong @sec:hofr-capacities ba quy tắc này trở thành định nghĩa của một dung lượng. Khi đó định lý của Gromov là phát biểu rằng các dung lượng tồn tại.

## Các ellipsoid có cùng thể tích

Trong @ex:slin-half-axes của Chương 1, hai ellipsoid của $\mathbb{R}^4$ với các nửa trục $1, 2, 3, 4$ có cùng thể tích. Ở dạng chuẩn Williamson chúng là $E(2\pi, 12\pi)$ và $E(3\pi, 8\pi)$, và các bề rộng tuyến tính của chúng là $2\pi$ và $3\pi$. Vậy không ánh xạ symplectic tuyến tính nào biến ellipsoid này thành ellipsoid kia. Chương 1 đã hỏi liệu một ánh xạ symplectic phi tuyến có làm được điều đó không.

@prop:hofr-ellipsoid trả lời câu hỏi này. Mỗi dung lượng có giá trị $2\pi$ trên ellipsoid thứ nhất và $3\pi$ trên ellipsoid thứ hai. Dưới các ánh xạ symplectic, một dung lượng không tăng theo chiều nào cả, nên nó bằng nhau trên hai tập mà một phép nhúng symplectic biến tập này thành tập kia. Do đó không phép nhúng symplectic nào của một tập mở biến ellipsoid thứ nhất thành ellipsoid thứ hai, dù tuyến tính hay không.

## Giới hạn của các ánh xạ symplectic

Câu hỏi thứ hai là về các giới hạn. Các phép trượt của @fig:hofr-limit giữ nguyên diện tích, và chúng hội tụ đều đến ánh xạ đồng nhất. Các đạo hàm của chúng
$$ d\varphi_k = \begin{pmatrix} 1 & \cos kp \\ 0 & 1 \end{pmatrix} $$ {#eq:hofr-shear-derivative}
không hội tụ tại bất kỳ điểm nào có $p \notin 2\pi\mathbb{Z}$. Trong ví dụ này giới hạn là symplectic, nhưng không có gì trong các đạo hàm cho ta biết vì sao. Giả sử một dãy các vi phôi symplectic hội tụ đều đến một vi phôi. Giới hạn có là symplectic không?

Trong mặt phẳng câu trả lời là có, và lý do là độ đo. Một ánh xạ giữ nguyên diện tích khi và chỉ khi nó giữ nguyên diện tích của mọi đĩa, và tính chất này được giữ khi lấy giới hạn đều (@exr:hofr-volume-limit). Điều này cho thấy đạo hàm có định thức $1$ hoặc $-1$. Việc dấu là $+1$ là một phần của @thm:hofr-eliashberg-gromov. Trong $\mathbb{R}^{2n}$ với $n \ge 2$, dạng $\omega_0$ không được xác định bởi thể tích của các tập. Một dung lượng thay chỗ cho độ đo, và câu trả lời lại là có (@thm:hofr-eliashberg-gromov). Lý do là định lý về các ánh xạ tuyến tính của Chương 1: một ánh xạ tuyến tính giữ nguyên dung lượng của mọi ellipsoid thì giữ nguyên $\omega_0$, sai khác một dấu.

## Năng lượng của một chuyển động

Câu hỏi thứ ba là về chuyển động. Theo @thm:darb-transitive một dòng Hamilton có thể đưa mỗi điểm của một đa tạp liên thông đến bất kỳ điểm nào khác. Nó cũng có thể dời một hình cầu $B^{2n}(r)$ của $\mathbb{R}^{2n}$ khỏi chính nó. Lấy $H = 2rp_1$ gần hình cầu và cắt nó về $0$ ở xa. Dòng của nó đưa hình cầu đi một đoạn $2r$ theo hướng của $q_1$ trong thời gian $1$. Trên hình cầu các giá trị của $H$ lấp đầy một khoảng có độ dài $4r^2$.

Độ dài của khoảng này đo năng lượng của chuyển động. Ta sẽ thấy rằng một hàm tốt hơn chỉ cần $\pi r^2$ (@prop:hofr-displace-ball), và không hàm nào cần ít hơn $\frac12\pi r^2$ (@thm:hofr-energy-capacity). Trong $\mathbb{R}^{2n}$ điều này cho một khoảng cách trên nhóm các vi phôi Hamilton, đó là mêtric Hofer.

::: check chk:hofr-opening
1. Chứng tỏ rằng $z \mapsto \lambda z$ nhân thể tích của mỗi tập với $\lambda^{2n}$. Nó cho lũy thừa nào của $\lambda$ đối với diện tích của một đĩa, nếu đĩa này là giao của tập với mặt phẳng của $z_1$?
2. Tính thể tích của $E(2\pi, 12\pi)$ và của $E(3\pi, 8\pi)$, và kiểm tra rằng chúng bằng nhau.
3. Cho $\varphi_k$ là phép trượt của @fig:hofr-limit. Tìm khoảng cách lớn nhất giữa $\varphi_k(z)$ và $z$, và các điểm mà tại đó $d\varphi_k$ là ánh xạ đồng nhất.
:::
