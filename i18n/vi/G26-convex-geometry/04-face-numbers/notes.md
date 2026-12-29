---
title: "Ghi chú"
source: content/G26-convex-geometry/04-face-numbers/notes.md
source_hash: "fd349b79"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bruggesser và Mani đã chứng minh rằng biên của một đa diện lồi bóc vỏ được. Chứng minh của họ đi từ một điểm gần tâm của một mặt tối đa ra tới vô cùng, rồi quay trở lại từ phía bên kia, như trong @thm:fltc-line-shelling [@kalai2017, Theorem 19.5.5]. Barvinok viết rằng Balinski đã chứng minh @thm:fltc-balinski năm 1961, và ông ghi công thuật toán của @thm:fltc-kalai cho G. Kalai [@barvinok2010, Sections 26 and 27]. Sổ tay ghi công định lý nói rằng các đa diện đơn được xác định bởi đồ thị của chúng cho Blind và Mani-Levitska, với một chứng minh đơn giản của Kalai [@kalai2017, Theorem 19.5.29].

Sổ tay gọi các hệ thức Dehn-Sommerville cho đa diện lồi là kinh điển. Sổ tay nói rằng McMullen là người đầu tiên chứng minh định lý chặn trên cho đa diện lồi, và Stanley đã mở rộng nó cho các mặt cầu [@billerabjorner2017, comments to Section 17.3].

Sổ tay phát biểu một định lý chặn trên tổng quát hơn, của Novik [@billerabjorner2017, Theorem 17.3.2 and the comments to Section 17.3]. Ở đó, một *đa tạp đồng điều* có số chiều $d - 1$ là một phức đơn hình thuần nhất liên thông có số chiều đó, trong đó phức liên kết (link) của mỗi mặt khác rỗng có các số Betti của một mặt cầu cùng số chiều. Số $\beta_i$ là số Betti rút gọn trên $\mathbb{Q}$, và $\chi(\Delta) = f_0 - f_1 + \dots + (-1)^{d-1} f_{d-1}$. Cho $\Delta$ là một phức như vậy với $n$ đỉnh. Giả sử rằng $d$ chẵn, hoặc $d = 2k + 1$ và ta có $\chi(\Delta) = 2$ hoặc $\beta_k \le 2 \beta_{k-1} + 2 \sum_{i=0}^{k-3} \beta_i$. Khi đó $f_j(\Delta) \le f_j(C(n, d))$ với $1 \le j \le d - 1$. Kết quả này không được chứng minh ở đây.

Trong số chiều $4$ không có kết quả nào giống @thm:fltc-steinitz. Định lý phổ dụng của Richter-Gebert nói rằng với mỗi tập nửa đại số sơ cấp cơ bản (basic primary semialgebraic set) $S$ xác định trên $\mathbb{Z}$, có một đa diện lồi có số chiều $4$ mà không gian thể hiện (realization space) của nó tương đương ổn định với $S$ [@henkrichtergebertziegler2017, Theorem 15.1.4]. Nói riêng, có những đa diện lồi có số chiều $4$ không có thể hiện nào mà mọi tọa độ đỉnh đều hữu tỉ. Kết quả này không được chứng minh ở đây.

## Đi tiếp từ đây

Chương 7 dùng @cor:fltc-facet-graph. Cuốn Lý thuyết đồ thị (D3) nghiên cứu đồ thị phẳng, là bối cảnh của @thm:fltc-steinitz. Cuốn Tôpô đại số (G5) nghiên cứu đặc trưng Euler, và @thm:fltc-euler là một trường hợp riêng của nó. Cuốn Giải tích lồi (C17) quay lại với các đường đi trên đa diện lồi và giả thuyết Hirsch. Cuốn Lý thuyết Hodge tổ hợp (X11) nghiên cứu các phương pháp đứng sau các chứng minh của g-định lý.

Mathlib [@mathlib2026] có `Matrix.det_vandermonde`, các thứ tự phân bậc dưới dạng `GradeOrder` và các đồ thị liên thông dưới dạng `SimpleGraph.Connected`. Với một nón chứa gốc tọa độ, Mathlib có các mặt dưới dạng `PointedCone.IsFaceOf` và dàn các mặt dưới dạng `PointedCone.Face`. Mathlib không có các mặt của đa diện lồi, nên chương này không có liên hệ nào với Lean ngoài @exr:fltc-lean-h-to-f.
