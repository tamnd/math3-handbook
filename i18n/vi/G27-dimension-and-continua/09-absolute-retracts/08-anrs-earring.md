---
title: "Bông tai Hawaii"
source: content/G27-dimension-and-continua/09-absolute-retracts/08-anrs-earring.md
source_hash: "0c9430e5"
translator: agent
reviewed_by: ""
---

Bông tai Hawaii là một tập compact, liên thông đường và liên thông đường địa phương trong mặt phẳng, nhưng nó không phải là một ANR. Nhóm cơ bản của nó không đếm được, mặc dù mỗi phần hữu hạn của bông tai có một nhóm tự do.

Với $n \ge 1$, cho $C_n$ là đường tròn bán kính $1/n$ có tâm $(1/n, 0)$, và cho $W = \bigcup_{n \ge 1} C_n \subseteq \mathbb{R}^2$ (@prop:covr-hawaiian). Không gian này là **bông tai Hawaii**. Nó bị chặn, và nó đóng, vì các đường tròn co lại về điểm $0$, mà điểm này nằm trong $W$. Vậy $W$ compact. Chứng minh của @prop:covr-hawaiian cho các phép co rút $r_n \colon W \to C_n$: mỗi $r_n$ là ánh xạ đồng nhất trên $C_n$ và ánh xạ các đường tròn khác về $0$ (@fig:anrs-earring).

::: figure fig:anrs-earring {fig=g27-anrs-earring width=0.8}
Bông tai Hawaii $W$, vẽ với các đường tròn $C_1, \dots, C_{12}$. Phép co rút $r_2$ giữ nguyên đường tròn $C_2$ (màu đậm) và ánh xạ mọi đường tròn khác về điểm chung $0$. Mỗi đĩa quanh $0$ chứa mọi đường tròn trừ hữu hạn đường tròn.
:::

::: proposition prop:anrs-earring-not-anr (Bông tai không phải là một ANR) {lean="none: Mathlib has no Hawaiian earring; the tie waits for Math3/G27/Ch09Retracts.lean"}
Không có lân cận nào của $0$ trong $W$ co rút được trong $W$. Vậy $W$ không co rút được địa phương, và nó không phải là một ANR.
:::

::: proof
Cho $V$ là một lân cận của $0$ trong $W$, và giả sử $H \colon V \times I \to W$ là một đồng luân từ phép bao hàm tới một ánh xạ hằng. Tập $V$ chứa $W \cap B(0, \varepsilon)$ với một $\varepsilon > 0$ nào đó. Đường tròn $C_n$ nằm trong đĩa đóng bán kính $2/n$ quanh $0$, nên $C_n \subseteq V$ với một $n$ nào đó. Khi đó $(z, s) \mapsto r_n(H(z, s))$ với $z \in C_n$ là một đồng luân trong $C_n$ từ ánh xạ đồng nhất của $C_n$ tới một ánh xạ hằng. Theo @prop:htpy-nullhomotopic-extends, ánh xạ đồng nhất của $C_n$ mở rộng thành một ánh xạ từ đĩa có biên là $C_n$ vào $C_n$. Đây là một phép co rút của một đĩa lên đường tròn biên của nó, và @cor:fgrp-no-retraction nói rằng không có phép co rút như vậy. Vậy $W$ không co rút được địa phương tại $0$ (lấy $U = W$), và theo @prop:anrs-locally-contractible nó không phải là một ANR.
:::

Bông tai liên thông đường và liên thông đường địa phương (@prop:covr-hawaiian), nên chứng minh cần tính chất tinh tế hơn là tính co rút được địa phương. Bây giờ ta xét các vòng tại $0$. Cho
$$ \gamma_n(u) = \bigl( \tfrac1n - \tfrac1n \cos 2\pi u, \; \tfrac1n \sin 2\pi u \bigr) \qquad (u \in I) , $$
tức là vòng tại $0$ chạy một lần quanh $C_n$. Chia $[0, 1)$ thành các đoạn $J_n = [1 - 2^{-(n - 1)}, 1 - 2^{-n}]$ với $n \ge 1$, nên $J_1 = [0, \tfrac12]$ và $J_2 = [\tfrac12, \tfrac34]$. Với một tập $S$ gồm các số nguyên dương, cho $\ell_S \colon I \to W$ là đường đi chạy $\gamma_n$ trên $J_n$ khi $n \in S$, theo tốc độ vừa khớp với $J_n$, đứng yên tại $0$ trên $J_n$ khi $n \notin S$, và đặt $\ell_S(1) = 0$ (@fig:anrs-earring-loop).

::: proposition prop:anrs-earring-uncountable (Một nhóm không đếm được) {lean="none: Mathlib has no Hawaiian earring; the tie waits for Math3/G27/Ch09Retracts.lean"}
Mỗi $\ell_S$ là một vòng tại $0$, và $[\ell_S] \ne [\ell_{S'}]$ trong $\pi_1(W, 0)$ với $S \ne S'$. Vậy $\pi_1(W, 0)$ không đếm được.
:::

::: proof
Trên mỗi $J_n$, ánh xạ $\ell_S$ liên tục và có giá trị $0$ tại cả hai đầu mút. Một điểm $s < 1$ có một lân cận giao nhiều nhất hai đoạn trong các đoạn này, nên $\ell_S$ liên tục trên $[0, 1)$ (@thm:tmap-pasting). Trên $J_n$ các giá trị nằm trong $C_n$, nên tại đó $|\ell_S(s)| \le 2/n$. Do đó $|\ell_S(s)| \le 2/N$ với $s \ge 1 - 2^{-(N - 1)}$, và $\ell_S$ liên tục tại $1$.

Cố định $n$. Nếu $n \in S$ thì $r_n \circ \ell_S$ là $\gamma_n \circ \varphi$, trong đó $\varphi \colon I \to I$ bằng $0$ trước $J_n$, tăng tuyến tính trên $J_n$ và bằng $1$ sau $J_n$. Theo @lem:fgrp-reparametrize, nó đồng luân với $\gamma_n$, một phần tử sinh của $\pi_1(C_n, 0) \cong \mathbb{Z}$ (@thm:fgrp-circle). Nếu $n \notin S$ thì $r_n \circ \ell_S$ là ánh xạ hằng. Vậy $(r_n)_* [\ell_S] \ne 1$ khi và chỉ khi $n \in S$, và $[\ell_S]$ xác định $S$. Theo lập luận đường chéo của Cantor, tập các tập số nguyên dương không đếm được, và do đó $\pi_1(W, 0)$ cũng không đếm được.
:::

::: figure fig:anrs-earring-loop {fig=g27-anrs-earring-loop width=0.9}
(a) Đoạn thời gian $I$ được cắt thành $J_1, J_2, J_3, \dots$, với các độ dài $\tfrac12, \tfrac14, \tfrac18, \dots$. Vòng $\ell_S$ với tập các số lẻ $S = \{ 1, 3, 5, \dots \}$ chạy quanh $C_n$ trên các đoạn màu đậm và đứng yên tại $0$ trên các đoạn màu nhạt. (b) Các đường tròn mà vòng này chạy quanh, được vẽ màu đậm.
:::

Các tầng hữu hạn $W_n = C_1 \cup \dots \cup C_n$ là các tổng nêm của $n$ đường tròn. Song ánh liên tục từ tổng nêm thương lên $W_n$ là một phép đồng phôi, vì tổng nêm compact và $W_n$ là Hausdorff (@thm:tcpt-homeomorphism). Vậy $\pi_1(W_n, 0)$ là nhóm tự do $F_n$ trên các lớp $a_k$ của $\gamma_k$ (@prop:svk-wedge). Phép co rút $\rho_n \colon W \to W_n$, là ánh xạ đồng nhất trên $W_n$ và ánh xạ các đường tròn khác về $0$, thì liên tục, theo lập luận cho $r_n$. Trên $W_{n + 1}$ nó cảm sinh ánh xạ $F_{n + 1} \to F_n$ xóa $a_{n + 1}$. Vậy các ánh xạ $(\rho_n)_*$ đưa $\pi_1(W, 0)$ vào các dãy từ trùng nhau qua các phép xóa này.

Vòng hoán tử $c$ chạy $\gamma_k$, $\gamma_{k + 1}$, $\gamma_k$ theo chiều ngược và $\gamma_{k + 1}$ theo chiều ngược trên bốn phần tư của $J_k$, với mỗi $k \ge 1$. Theo lập luận trên, nó liên tục tại $1$. Theo @lem:fgrp-reparametrize, ảnh của $[c]$ trong $F_n$ là dạng rút gọn của
$$ [a_1, a_2] [a_2, a_3] \cdots [a_{n - 1}, a_n] , \qquad [a, b] = a b a^{-1} b^{-1} , $$
vì mảnh trên $J_n$ trở thành $a_n a_n^{-1}$. Chương trình của chương khử các cặp $a_k^{-1} a_k$ tại các chỗ nối và tìm được một từ rút gọn có độ dài $2n$ với $2 \le n \le 8$, chẳng hạn $a_1 a_2 a_1^{-1} a_3 a_2^{-1} a_3^{-1}$ với $n = 3$. Nó cũng kiểm tra rằng các từ với $n$ và $n + 1$ trùng nhau qua phép xóa. @exr:anrs-earring-words yêu cầu bạn chứng minh độ dài này trong trường hợp tổng quát. Các độ dài tăng không bị chặn, nên $c$ không đồng luân với một vòng nằm trong một tầng hữu hạn $W_n$ nào.

Nhóm $\pi_1(W, 0)$ không tự do. Cannon và Conner mô tả các phần tử của nhóm này bằng các từ có độ dài vô hạn [@cannonconner2000]. Higman chứng minh rằng mỗi đồng cấu từ nhóm này vào một nhóm tự do phân tích qua một trong các ánh xạ $(\rho_n)_*$ [@higman1952a]. Corson phát biểu định lý Higman ở dạng này [@corson2016, introduction and Definition 3]. Ta không chứng minh định lý này. Nếu $\pi_1(W, 0)$ tự do thì ánh xạ đồng nhất sẽ là $g \circ (\rho_n)_*$ với một $n$ nào đó và một đồng cấu $g \colon F_n \to \pi_1(W, 0)$ nào đó. Khi đó $\pi_1(W, 0)$ sẽ là ảnh của nhóm đếm được $F_n$, trái với @prop:anrs-earring-uncountable. Bông tai cho thấy các không gian mêtric compact có thể có các nhóm cơ bản rất phức tạp, trong khi các ANR compact có kiểu đồng luân của các phức hữu hạn, theo định lý West trong @sec:anrs-domination.

::: check chk:anrs-earring
1. Ảnh của $[\ell_S]$ trong $F_n$ là gì?
2. Với $S = \{ 2 \}$, vòng $\ell_S$ chuyển động trên đoạn thời gian nào, và nó có lớp nào?
3. Không gian $W \setminus \{ 0 \}$ có phải là một ANR không?
:::
