---
title: "Liên kết: các hàm chỉnh hình như một không gian Fréchet"
source: content/N7-functional-analysis/12-schwartz-distributions/08-lcvx-link-n5.md
source_hash: "0f268aaf"
translator: agent
reviewed_by: ""
---

Mục này dùng N5. Chương 10 của N5 đã cho các hàm chỉnh hình trên một tập mở một mêtric và chứng minh định lý Montel. Ở đây không gian đó trở thành một không gian Fréchet không có chuẩn. Không phần nào khác của cuốn sách này phụ thuộc vào mục này.

## Các nửa chuẩn của hội tụ compact {#sec:lcvx-holomorphic link=N5}

Cho $U \subseteq \mathbb{C}$ là một tập mở khác rỗng, và cho $H(U)$ là không gian các hàm chỉnh hình trên $U$, như trong N5. Cho $(K_n)$ là một dãy vét cạn của $U$ (@def:rmt-exhaustion): mỗi $K_n$ là compact và nằm trong phần trong của $K_{n+1}$, và hợp của chúng là $U$. Khi đó mỗi tập con compact của $U$ nằm trong một $K_n$ nào đó. Đặt
$$ p_n(f) = \sup_{z \in K_n} |f(z)| \qquad (f \in H(U)) . $$
Mỗi $p_n$ là một nửa chuẩn, và họ này tách điểm. Theo @def:cif-locally-uniform, $p_n(f_k - f) \to 0$ với mỗi $n$ khi và chỉ khi $f_k \to f$ đều địa phương trên $U$.

::: proposition prop:lcvx-holomorphic-frechet (Các hàm chỉnh hình lập thành một không gian Fréchet) {lean="none: Mathlib has no theorem of Montel for holomorphic functions and no metric on their space"}
Cho $U \subseteq \mathbb{C}$ là một tập mở khác rỗng, với $H(U)$ và $p_n$ như trên.

1. $H(U)$ với các nửa chuẩn $p_n$ là một không gian Fréchet. Mêtric @eq:lcvx-metric của nó là mêtric @eq:rmt-metric của N5.
2. Cho $B \subseteq H(U)$ đóng, và bị chặn theo nghĩa mỗi $p_n$ bị chặn trên $B$. Khi đó $B$ là compact.
3. Không có chuẩn nào trên $H(U)$ cho tôpô của nó.
:::

::: proof
Phần 1. Hai mêtric có cùng công thức. Cho $p_n(f_k - f_j) \to 0$ với mỗi $n$. Khi đó $(f_k)$ hội tụ đều trên mỗi $K_n$ tới một hàm $f$, nên hội tụ đều địa phương trên $U$. Theo định lý Weierstrass (@thm:cif-weierstrass), $f$ chỉnh hình, nên $f \in H(U)$, và $f_k \to f$ trong $H(U)$.

Phần 2. Tập $B$ bị chặn địa phương. Theo định lý Montel (@thm:rmt-montel), mỗi dãy trong $B$ có một dãy con hội tụ đều địa phương, và giới hạn của nó nằm trong $B$ vì $B$ đóng. Trong không gian mêtric $H(U)$, điều này có nghĩa là $B$ compact.

Phần 3. Giả sử một chuẩn $\lVert \cdot \rVert$ cho tôpô đó. Mỗi $p_n$ liên tục đối với nó, nên $p_n \le C_n \lVert \cdot \rVert$ theo @prop:lcvx-continuity. Vậy hình cầu đơn vị đóng của chuẩn này bị chặn và đóng, và nó compact theo phần 2. Theo @cor:nsp-compact-ball, khi đó $H(U)$ hữu hạn chiều. Nhưng các hàm $1, z, z^2, \ldots$ độc lập tuyến tính trong $H(U)$.
:::

Vậy $H(U)$ là một không gian Fréchet với mêtric @eq:rmt-metric, như Chương 10 của N5 đã báo trước.

## Không gian Montel {#sec:lcvx-montel link=N5}

Một không gian Fréchet mà trong đó mỗi tập đóng bị chặn là compact được gọi là một không gian Montel. Phần 2 nói rằng $H(U)$ là một không gian như vậy. Theo @cor:nsp-compact-ball, một không gian định chuẩn vô hạn chiều không bao giờ là không gian Montel, và đây là lý do của phần 3.

::: check chk:lcvx-link-n5
1. Với $U = \mathbb{C}$ và $K_n = \{ |z| \le n \}$, tìm $p_n(e^z)$ và $p_n(z^k)$.
2. Tập $\{ z^k : k \ge 1 \}$ có bị chặn trong $H(\mathbb{C})$ không? Nó có bị chặn trong $H(D)$ với đĩa đơn vị $D$ không?
3. Dãy $f_k(z) = z^k$ có hội tụ trong $H(D)$ không? Tìm giới hạn.
:::
