---
title: "Các không gian đối xứng"
source: content/G8-riemannian-geometry/11-symmetric-spaces/index.md
source_hash: "0978602a"
translator: agent
reviewed_by: ""
---

Lấy một điểm $p$ của một mặt và lật ngược mỗi đường trắc địa qua $p$: $\exp_p(v) \mapsto \exp_p(-v)$. Trên một mặt ellipsoid, ánh xạ này làm thay đổi các khoảng cách gần hầu hết các điểm $p$. Trên mặt cầu, mặt phẳng và mặt phẳng hyperbolic, nó là một phép đẳng cự với mỗi $p$, như @fig:rsym-opening cho thấy. Một không gian đối xứng là một đa tạp Riemann có tính chất này. Tenxơ độ cong có dấu $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$, nên các mặt cầu có $K > 0$.

::: figure fig:rsym-opening {fig=g8-rsym-opening width=1.0}
Phép đối xứng tại $p$ đưa mỗi lá cờ đến lá cờ kia: (a) trên mặt cầu $S^2$, nhìn từ bên ngoài, (b) trong mặt phẳng, (c) trong mô hình đĩa của mặt phẳng hyperbolic. Mỗi đường trắc địa màu xanh lam qua $p$ biến thành chính nó, với hai đầu hoán đổi cho nhau.
:::

Điều kiện này trông như chỉ nói về khoảng cách. Nhưng nó chứa nhiều đại số. Các phép đối xứng sinh ra một nhóm đưa mỗi điểm đến mọi điểm khác, và tenxơ độ cong không đổi dưới phép vận chuyển song song. Vậy không gian tiếp xúc tại một điểm, cùng với một tenxơ, xác định không gian nếu ta không phân biệt các phủ. Không gian này là một thương $G/K$ của các nhóm Lie, và $R(X, Y)Z = -[[X, Y], Z]$ là một móc của các ma trận.

Các Mục 11.2 và 11.3 ở lại trong hình học Riemann. Các Mục 11.4 và 11.5 chuyển sang các cặp nhóm và tính độ cong bằng các móc. Mục 11.6 tách một không gian đối xứng đơn liên thành một không gian phẳng, một không gian compact và một không gian có độ cong $\le 0$. Mục này cũng liên hệ hai loại sau bằng một phép đối ngẫu. Mục 11.7 nghiên cứu các ma trận xác định dương. Mục 11.8 tìm các không gian con phẳng. Mục 11.9 có hai ứng dụng: các nhóm ma trận compact tối đại, và một trung bình của các ma trận xác định dương.

## Mục tiêu

Sau chương này, bạn có thể:

- xét xem một đa tạp Riemann cho trước có đối xứng hay không, và di chuyển dọc theo các đường trắc địa của nó bằng các phép đẳng cự;
- chứng minh rằng một đa tạp là đối xứng địa phương khi và chỉ khi $\nabla R = 0$;
- xây dựng một không gian đối xứng từ một nhóm Lie với một phép đối hợp, và tính độ cong của nó bằng các móc;
- phân biệt kiểu compact với kiểu không compact, và chuyển từ kiểu này sang kiểu kia;
- tính khoảng cách, đường trắc địa và trung bình của các ma trận xác định dương;
- tìm các không gian con phẳng tối đại của một không gian đối xứng, và hạng của nó;
- chứng minh rằng mỗi nhóm con compact của $\mathrm{SL}(n, \mathbb{R})$ liên hợp với một nhóm con của $\mathrm{SO}(n)$.

## Kiến thức cần có

Chương 1 của cuốn này: các không gian mô hình, $\mathbb{C}P^n$ và các mêtric song bất biến. Chương 2: phép vận chuyển song song và các trường Killing. Chương 3: tính cứng của các phép đẳng cự, các hình cầu chuẩn tắc và các đa tạp con hoàn toàn trắc địa. Chương 4: tenxơ độ cong, độ cong thiết diện và độ cong Ricci, các phương trình Gauss và Codazzi. Chương 5: các trường Jacobi và định lý địa phương của Cartan. Chương 6: các đa tạp đầy đủ và các phép đẳng cự địa phương. Mục 7.6: định lý Bonnet và Myers. Chương 8: các đa tạp Hadamard và định lý điểm bất động của Cartan. Từ G4: các nhóm Lie, ánh xạ mũ của chúng và các không gian thuần nhất. Từ G5: các phủ.
