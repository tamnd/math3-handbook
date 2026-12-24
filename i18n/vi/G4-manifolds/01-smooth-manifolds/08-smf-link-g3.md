---
title: Mặt chính quy là đa tạp
source: content/G4-manifolds/01-smooth-manifolds/08-smf-link-g3.md
source_hash: "ba2cc6fe"
translator: agent
reviewed_by: ""
---

Bạn đọc G3 đã gặp các mặt trơn, dưới dạng các tập con của $\mathbb{R}^3$. Mục này chứng minh rằng chúng là các đa tạp trơn có số chiều $2$, và cho biết định nghĩa mới thêm được gì.

## Mặt chính quy là đa tạp {#sec:smf-link-g3-surfaces link=G3}

G3 định nghĩa một [[regular-surface|mặt chính quy]] $S \subseteq \mathbb{R}^3$ bằng các tham số hóa địa phương (@def:rsf-regular-surface). Mỗi điểm $\mathbf{p} \in S$ nằm trong ảnh của một ánh xạ trơn $\mathbf{x} \colon U \to S$, xác định trên một tập mở $U$ của $\mathbb{R}^2$, là một phép đồng phôi lên một tập mở $\mathbf{x}(U)$ của $S$. Vi phân của $\mathbf{x}$ là đơn ánh tại mỗi điểm (@def:rsf-parametrization).

::: proposition prop:smf-regular-surface (Mặt chính quy là đa tạp trơn) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $S$ là một mặt chính quy. Các cặp $\big( \mathbf{x}(U), \mathbf{x}^{-1} \big)$, với $\mathbf{x} \colon U \to S$ chạy qua các tham số hóa, tạo thành một tập bản đồ trơn của $S$. Vậy $S$ là một $2$-đa tạp trơn.
:::

::: proof
$S$ có tôpô con của $\mathbb{R}^3$, nên nó Hausdorff và đếm được thứ hai. Mỗi $\mathbf{x}^{-1}$ là một phép đồng phôi từ tập mở $\mathbf{x}(U)$ của $S$ lên tập mở $U$ của $\mathbb{R}^2$, nên nó là một bản đồ, và các bản đồ này phủ $S$. Ánh xạ chuyển của hai bản đồ như vậy là $\mathbf{x}^{-1} \circ \mathbf{y}$, phép đổi tham số, vốn là một vi phôi theo @thm:rsf-change-of-parameters. Vậy các bản đồ tương thích trơn.
:::

Vậy mỗi mặt chính quy của G3 là một đa tạp trơn: các mặt cầu, các mặt xuyến tròn xoay và các mặt tròn xoay khác của @prop:rsf-revolution, và các tập mức ứng với giá trị chính quy của @thm:rsf-level-set. Với $S^2$, các bản đồ chiếu nổi của @prop:rsf-stereographic chính là các bản đồ của @sec:smf-charts. G3 chứng minh @thm:rsf-change-of-parameters bằng định lý hàm ngược, vì một tham số hóa trơn khi xem là ánh xạ vào $\mathbb{R}^3$, và có sẵn không gian bao quanh $S$. Một đa tạp trơn không có không gian bao quanh, nên tính tương thích này trở thành một phần của định nghĩa.

Định nghĩa mới thêm được gì? Thứ nhất, các không gian không được cho sẵn trong $\mathbb{R}^3$. Mặt phẳng xạ ảnh $\mathbb{R}P^2$ là một $2$-đa tạp trơn compact, theo @thm:smf-projective. Nó không phải là một mặt chính quy dù đặt ở vị trí nào: Chương 9 chứng minh rằng mỗi mặt chính quy compact đều định hướng được, còn $\mathbb{R}P^2$ thì không. Thứ hai, số chiều là tùy ý: $SO(3)$ và $\mathbb{R}P^3$ có số chiều $3$, và các đa tạp Grassmann có mọi số chiều dạng $k(n - k)$. Thứ ba, giờ đây các bản đồ là đối tượng chính, và các tham số hóa của G3 là nghịch đảo của chúng. Đổi lại, G4 không thể dùng vectơ pháp tuyến của một mặt hay dạng cơ bản thứ nhất thừa hưởng từ $\mathbb{R}^3$, như G3 đã làm. Chương 7 đặt một mêtric Riemann lên đa tạp như một cấu trúc bổ sung để thay thế chúng.

::: check chk:smf-link-g3
1. Bản đồ nào của $S^2$ ứng với tham số hóa $\mathbf{x}(u, v) = (u, v, \sqrt{1 - u^2 - v^2})$ của G3?
2. Mặt nón $z^2 = x^2 + y^2$ không phải là một mặt chính quy. Mặt nón bỏ đi đỉnh có phải là một đa tạp trơn không?
:::
