---
title: "Tóm tắt"
source: content/D3-graph-theory/12-kuratowski/summary.md
source_hash: "c85f7bf5"
translator: agent
reviewed_by: ""
---

- Đồ thị đối ngẫu $G^{*}$ của một đồ thị phẳng đã vẽ liên thông có một đỉnh trong mỗi mặt và một cạnh đi ngang qua mỗi cạnh. Nó có $f$ đỉnh, $m$ cạnh và $n$ mặt, và một cầu của $G$ cho một khuyên của $G^{*}$. Một tam giác phân phẳng với $n$ đỉnh có $3n - 6$ cạnh, và với $n \ge 4$ nó là 3-liên thông.
- $H$ là một minor tô pô của $G$ nếu $G$ chứa một phép chia nhỏ của $H$, và là một minor nếu $H$ có được qua các phép xóa và phép co. Một minor tô pô là một minor. Với $K_{3,3}$ chiều ngược lại đúng, và một minor $K_5$ cho một phép chia nhỏ của $K_5$ hoặc của $K_{3,3}$. Họ các đồ thị phẳng đóng với minor.
- Định lý Kuratowski: một đồ thị là phẳng khi và chỉ khi nó không có phép chia nhỏ nào của $K_5$ hoặc $K_{3,3}$. Chứng minh của Thomassen: một phản ví dụ nhỏ nhất là 3-liên thông, có một cạnh $e$ với $G/e$ là 3-liên thông, và một hình vẽ của $G/e$ mở rộng được cho $G$ trừ khi xuất hiện một đồ thị con Kuratowski. Định lý Wagner là cùng phát biểu đó bằng minor.
- Định lý Tutte: cố định một chu trình mặt của một đồ thị phẳng 3-liên thông trên một đa giác lồi và đặt mỗi đỉnh khác tại trung bình của các đỉnh kề của nó. Hệ tuyến tính có một nghiệm, và đó là một cách vẽ lồi. Suy ra định lý Fáry: mọi đồ thị phẳng có một hình vẽ với các cạnh thẳng.
- Phép kiểm tra của Demoucron, Malgrange và Pertuiset thêm từng đường đi của một mảnh, vào một mặt chấp nhận nó, và ưu tiên một mảnh chỉ có một mặt chấp nhận được. Nó quyết định tính phẳng trong thời gian đa thức. Xóa các cạnh không cần cho tính không phẳng để lại một đồ thị con Kuratowski làm chứng chỉ.
- Định lý bốn màu được chứng minh bằng một tập không tránh được gồm các cấu hình khả quy. Phóng điện bắt đầu từ các điện tích $\deg(v) - 6$, có tổng là $-12$. Định lý Wernicke: một tam giác phân có bậc nhỏ nhất 5 có một cạnh với các bậc 5 và 5, hoặc 5 và 6.
- Một hệ quay cho các đường đi mặt và giống $g = (2 - n + m - f)/2$, một số nguyên không âm. Các đồ thị có giống $g \ge 1$ là $H(g)$-tô màu được, và $K_{H(g)}$ chỉ ra rằng cận này là tốt nhất, theo định lý của Ringel và Youngs. $K_7$ nằm trên mặt xuyến.
- Chứng minh của Gonthier cho định lý bốn màu được Coq kiểm tra. Nó định nghĩa các bản đồ phẳng bằng công thức Euler và kiểm tra các cấu hình bằng tính toán bên trong chứng minh.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G^{*}$ | đồ thị đối ngẫu của một đồ thị phẳng đã vẽ G, với một đỉnh trong mỗi mặt của G và một cạnh đi ngang qua mỗi cạnh của G | @sec:kur-plane-graphs |
| $G/e$ | đồ thị G/e mà phép co cạnh e của G cho ra | @sec:kur-kuratowski |
| $\gamma(G)$ | giống của một đồ thị liên thông G, giống nhỏ nhất của một hệ quay của G, viết là gamma(G) | @sec:kur-heawood |
| $H(g)$ | số Heawood của giống g, phần nguyên của (7 + sqrt(1 + 48g))/2, viết là H(g) | @sec:kur-heawood |
