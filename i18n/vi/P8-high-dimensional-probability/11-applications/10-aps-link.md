---
title: "Lấy mẫu nén trong C6"
source: content/P8-high-dimensional-probability/11-applications/10-aps-link.md
source_hash: "e0c2e527"
translator: agent
reviewed_by: ""
---

## Ma trận cho trước và ma trận ngẫu nhiên {#sec:aps-c6-link link=C6}

Cuốn C6 xét cùng bài toán khôi phục từ phía ma trận. Trong cuốn đó, $k$ là số phần tử khác $0$ và $N$ là số chiều. Một ma trận cho trước khôi phục được mọi vectơ $k$-thưa khi và chỉ khi không có vectơ khác $0$ nào trong hạt nhân của ma trận có ít nhất một nửa chuẩn $\ell^1$ nằm trong $k$ phần tử (@def:cpsr-null-space-property, @thm:cpsr-null-space). Đây là @prop:aps-kernel cho mọi giá có cỡ $k$ cùng một lúc, và @eq:aps-null-space là bất đẳng thức ngược lại cho một vectơ của hạt nhân.

Các hằng số đẳng cự của C6 dùng các bình phương $\lVert Ax \rVert^2$ và đặt nhân tử $1/\sqrt m$ vào trong ma trận (@def:cpsr-isometry). Với các hằng số này, việc khôi phục chỉ cần $2k$ tọa độ chứ không cần $3k$, nhờ một chứng minh tinh tế hơn (@thm:cpsr-exact-recovery). Với mục đích này, không thể cải thiện cỡ của $m$ trong @thm:aps-isometry. Nếu một ma trận khôi phục được mọi vectơ $2k$-thưa thì $m \ge k \log(N/(4k))/\log 9$ (@thm:cpsr-lower-bound). Cuốn C6 cũng có các thuật toán mà các kỹ sư sử dụng.
