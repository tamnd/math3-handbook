---
title: "Liên kết: bất đẳng thức đẳng chu"
source: content/N11-elliptic-equations/02-sobolev-embeddings/10-esm-link-n20.md
source_hash: "5644a335"
translator: agent
reviewed_by: ""
---

## Bất đẳng thức đẳng chu {#sec:esm-n20-link}

Mục tùy chọn này nối chương này với N20 Lý thuyết độ đo hình học. Phần còn lại của cuốn sách không phụ thuộc vào mục này.

@prop:esm-isoperimetric biến bất đẳng thức Sobolev với $p = 1$ thành một bất đẳng thức cho các tập hợp. Chiều ngược lại cũng đúng, và hằng số vẫn như cũ. Cho $\kappa$ là một số với $|E|^{(n-1)/n} \le \kappa \, S(\partial E)$ với mọi tập mở bị chặn $E$ có biên trơn. Cho $u \ge 0$ là một hàm thử. (Với một hàm thử tổng quát, hãy dùng các bản làm trơn của $|u|$, vì $|u|$ có hai chuẩn giống như $u$.) Với hầu hết mọi $t > 0$, tập $E_t = \{ u > t \}$ có biên trơn, theo định lý Sard. Công thức đối diện tích (coarea formula) của N20 nói rằng
$$ \int_{\mathbb{R}^n} |\nabla u| \, dx = \int_0^\infty S(\partial E_t) \, dt . $$ {#eq:esm-coarea}
Vậy $\kappa \lVert \nabla u \rVert_{L^1} \ge \int_0^\infty |E_t|^{(n-1)/n} \, dt$. Tích phân cuối ít nhất là $\lVert u \rVert_{L^{n/(n-1)}}$: hãy viết $u = \int_0^\infty 1_{E_t} \, dt$, và dùng tính chất: chuẩn của một tích phân không vượt quá tích phân của các chuẩn.

Vậy hằng số tốt nhất cho các hàm chính là hằng số tốt nhất cho các tập hợp. Việc nó ứng với hình cầu, như trong @eq:esm-ball-quotient, là bất đẳng thức đẳng chu. N20 chứng minh nó cho mọi tập có chu vi hữu hạn, một lớp chứa các miền Lipschitz. Chứng minh của Talenti cho @eq:esm-best-constant xuất phát từ bất đẳng thức này (@exr:esm-talenti).
