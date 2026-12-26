---
title: "Các phủ của đồ thị"
source: content/G5-algebraic-topology/04-covering-spaces/06-covr-graphs.md
source_hash: "2afb9e12"
translator: agent
reviewed_by: ""
---

A3 đã vẽ một đồ thị Schreier cho mỗi nhóm con của một nhóm tự do và nói rằng nó là một không gian phủ của một bó đường tròn. Mục này chứng minh khẳng định đó. Sau đó sự phân loại cho định lý Nielsen-Schreier, một cách kiểm tra phần tử thuộc nhóm con, một cách đếm các nhóm con và các nhóm bện.

## Đồ thị Schreier là không gian phủ

Cho $S = \{ a_1, \dots, a_k \}$ và cho $X_k = \bigvee_S S^1$ là bó $k$ đường tròn của @def:svk-bouquet, với đỉnh $x_0$. Ta đồng nhất $\pi_1(X_k, x_0)$ với nhóm tự do $F_k = F(S)$. Chữ $a_i$ là lớp của vòng chạy một lần quanh đường tròn $a_i$, và một từ $w$ là lớp của vòng $\varphi_w$ của @sec:svk-cells. Với $k = 2$ ta viết $a$ và $b$ cho các chữ, và $X_2$ là hình số tám.

Cho $H$ là một nhóm con của $F_k$. Đồ thị Schreier $\Sigma_H$ của nó có một đỉnh cho mỗi lớp kề phải $H g$ và một mũi tên mang nhãn $a_i$ từ $H g$ tới $H g a_i$, như trong @sec:pres-nielsen-schreier. Ta xem nó là một đồ thị tôpô (@def:svk-graph), và ta cho $p \colon \Sigma_H \to X_k$ gửi mỗi đỉnh tới $x_0$ và gửi mỗi mũi tên mang nhãn $a_i$ một lần quanh đường tròn $a_i$, theo chiều của nó.

::: proposition prop:covr-schreier (Đồ thị Schreier như các không gian phủ) {lean="none: Mathlib không có đồ thị Schreier"}
Ánh xạ $p \colon \Sigma_H \to X_k$ là một ánh xạ phủ, $\Sigma_H$ liên thông, và
$$ p_* \pi_1(\Sigma_H, H) = H . $$ {#eq:covr-schreier-subgroup}
Mỗi không gian phủ liên thông đường của $X_k$ đẳng cấu với một đồ thị Schreier $\Sigma_H$, và số lá của nó là chỉ số của $H$.
:::

::: proof
Ánh xạ $p$ liên tục, vì nó liên tục trên mỗi cạnh đóng. Cho $U$ là sao mở của $x_0$: các điểm có khoảng cách nhỏ hơn $\frac12$ tới $x_0$ dọc theo các đường tròn. Tại mỗi đỉnh của $\Sigma_H$ có đúng một mũi tên của mỗi nhãn bắt đầu và đúng một mũi tên kết thúc, như A3 đã nhận xét, vì phép nhân phải với $a_i$ là một song ánh trên các lớp kề. Vậy $p$ biến sao mở của mỗi đỉnh đồng phôi lên $U$. Nghịch ảnh $p^{-1}(U)$ là hợp rời của các sao mở này. Với một điểm bên trong đường tròn $a_i$, một cung mở của đường tròn không chứa $x_0$ được phủ đều, với một cung mở bên trong mỗi mũi tên mang nhãn $a_i$ làm một lá. Vậy $p$ là một ánh xạ phủ.

Phép nâng của vòng $\varphi_w$ từ đỉnh $H$ chạy qua các mũi tên mà các chữ của $w$ gọi tên, đi xuôi với $a_i$ và đi ngược với $a_i^{-1}$. Đây là đường đi của $w$ từ $H$ trong A3, và nó kết thúc tại đỉnh $H w$. Vậy đồ thị liên thông, và phép nâng là một vòng đúng khi $H w = H$, tức là khi $w \in H$. Theo @prop:covr-injective, điều này chứng minh @eq:covr-schreier-subgroup. Bó đường tròn liên thông đường, liên thông đường địa phương và nửa địa phương đơn liên, vì nó là một đồ thị. Vậy theo @prop:covr-isomorphic, một không gian phủ liên thông đường với nhóm con $H$ đẳng cấu với $\Sigma_H$, và theo @prop:covr-sheets số lá của nó là chỉ số của $H$.
:::

Đánh số các đỉnh của một đồ thị phủ $n$ lá là $1, \dots, n$, với $1$ là điểm gốc. Với mỗi nhãn $a_i$, các mũi tên mang nhãn $a_i$ xác định một hoán vị $\sigma_i$ gửi điểm đầu của mỗi mũi tên tới điểm cuối của nó. Ngược lại, $k$ hoán vị xác định một đồ thị phủ, theo chứng minh trên. Nó liên thông đúng khi $\sigma_1, \dots, \sigma_k$ sinh ra một nhóm bắc cầu, và một cách đánh số mới liên hợp mọi $\sigma_i$ bởi cùng một hoán vị.

::: corollary cor:covr-permutations (Các phủ hữu hạn của một bó đường tròn) {lean="none: chứng minh cần phân loại các không gian phủ, mà Mathlib không có"}
Xét các bộ $k$ phần tử $(\sigma_1, \dots, \sigma_k)$ gồm các hoán vị của $\{ 1, \dots, n \}$ sinh ra một nhóm bắc cầu. Sai khác phép liên hợp mọi $\sigma_i$ bởi cùng một hoán vị, chúng tương ứng với các không gian phủ $n$ lá liên thông của $X_k$, sai khác đẳng cấu. Các nhóm con chỉ số $n$ trong $F_k$ tương ứng với cùng các bộ $k$ phần tử đó sai khác phép liên hợp bởi các hoán vị giữ cố định $1$. Một không gian phủ là chuẩn tắc đúng khi các hoán vị giao hoán với mọi $\sigma_i$ tác động bắc cầu.
:::

Câu cuối đúng vì các phép biến đổi phủ của một đồ thị phủ là các hoán vị của các đỉnh giao hoán với mỗi $\sigma_i$, được mở rộng theo từng mũi tên.

::: example ex:covr-figure-eight-covers (Các phủ của hình số tám)
Một không gian phủ liên thông $2$ lá của hình số tám là một cặp $(\sigma, \tau)$ các hoán vị của $\{ 1, 2 \}$, không đồng thời là hoán vị đồng nhất. Có ba cặp như vậy: $\sigma = (1\ 2)$ và $\tau = 1$, hoặc $\sigma = 1$ và $\tau = (1\ 2)$, hoặc $\sigma = \tau = (1\ 2)$. Chúng cho các nhóm con $\langle a^2, b, a b a^{-1} \rangle$, $\langle a, b^2, b a b^{-1} \rangle$ và $\langle a^2, a b, b^2 \rangle$ có chỉ số $2$, là hạt nhân của các ánh xạ $F_2 \to \mathbb{Z}/2$ đếm các chữ $a$, các chữ $b$, hoặc mọi chữ, theo modulo $2$. Cả ba không gian phủ đều chuẩn tắc.

Cặp $\sigma = (1\ 2)$, $\tau = (2\ 3)$ của A3 cho không gian phủ $3$ lá của @fig:pres-schreier-graph. Nhóm con của nó là nhóm con ổn định của $1$, tự do trên $a^2$, $b$, $a b^2 a^{-1}$ và $a b a b^{-1} a^{-1}$. Chỉ có hoán vị đồng nhất giao hoán với cả $(1\ 2)$ và $(2\ 3)$, vì chúng sinh ra $S_3$, nhóm có tâm tầm thường. Vậy nhóm biến đổi phủ tầm thường, và không gian phủ này không chuẩn tắc. Sai khác đẳng cấu có bảy không gian phủ $3$ lá liên thông (@exr:covr-seven-covers). @fig:covr-figure-eight-covers vẽ sáu trong số mười không gian phủ của ví dụ này.
:::

::: figure fig:covr-figure-eight-covers {fig=g5-covr-figure-eight-covers width=1.0}
Các không gian phủ liên thông của hình số tám, với các mũi tên mang nhãn $a$ vẽ nét liền và các mũi tên mang nhãn $b$ vẽ nét đứt. Hàng trên: ba không gian phủ $2$ lá, cho các cặp $((1\ 2), 1)$, $(1, (1\ 2))$ và $((1\ 2), (1\ 2))$. Hàng dưới: ba trong bảy không gian phủ $3$ lá, cho các cặp $((1\ 2), (2\ 3))$, $((1\ 2\ 3), 1)$ và $((1\ 2\ 3), (1\ 2))$. Đỉnh $1$ được tô đặc.
:::

## Định lý Nielsen-Schreier

::: corollary cor:covr-nielsen-schreier (Các nhóm con của nhóm tự do)
Mỗi nhóm con $H$ của một nhóm tự do $F(S)$ là tự do. Nếu $S$ có $k$ phần tử và $H$ có chỉ số $n$, thì $H$ tự do với hạng $n (k - 1) + 1$.
:::

::: proof
Đặt $X = \bigvee_S S^1$, để $\pi_1(X, x_0) = F(S)$. Bó đường tròn là một đồ thị, nên nó liên thông đường, liên thông đường địa phương và nửa địa phương đơn liên. Theo @thm:covr-classification có một không gian phủ liên thông đường $p \colon (X_H, \tilde{x}_H) \to (X, x_0)$ với $p_* \pi_1(X_H, \tilde{x}_H) = H$. Chứng minh của @prop:covr-schreier đúng với mọi tập $S$, nên $X_H$ là đồ thị Schreier của $H$, một đồ thị liên thông. Theo @thm:svk-graph-free nhóm của nó là tự do, và $p_*$ biến nó đẳng cấu lên $H$ (@prop:covr-injective). Nếu $|S| = k$ và chỉ số là $n$, thì $X_H$ có $n$ đỉnh, và $n k$ cạnh, vì mỗi đỉnh là điểm đầu của một mũi tên của mỗi nhãn. Theo @cor:svk-graph-rank nhóm của nó tự do với hạng $n k - n + 1 = n (k - 1) + 1$.
:::

::: lean cor:covr-nielsen-schreier
:::

Đây là @thm:pres-nielsen-schreier của A3, giờ đúng cả cho các nhóm con có chỉ số vô hạn. Chẳng hạn, không gian phủ của nhóm con hoán tử của $F_2$ là lưới nguyên trong mặt phẳng. Vô hạn cạnh của nó nằm ngoài một cây tối đại, nên nhóm con này tự do với hạng vô hạn.

## Phép gấp

Cho $H = \langle w_1, \dots, w_m \rangle$ là một nhóm con của $F_k$ cho bởi hữu hạn từ rút gọn. Một từ $w$ có nằm trong $H$ không, và $H$ có chỉ số hữu hạn không? Stallings đã trả lời cả hai câu hỏi bằng một đồ thị hữu hạn [@stallings1983]. Một đồ thị có nhãn là một đồ thị có các mũi tên mang các chữ của $S$. Nó là đã gấp khi không có hai mũi tên cùng nhãn nào bắt đầu tại một đỉnh, và không có hai mũi tên cùng nhãn nào kết thúc tại một đỉnh. Trong một đồ thị đã gấp, một từ và một đỉnh xác định nhiều nhất một đường đi, và đường đi có thể dừng lại khi thiếu mũi tên cần thiết.

::: algorithm alg:covr-fold (Phép gấp Stallings)
Đầu vào: các từ rút gọn $w_1, \dots, w_m$ trong $S^{\pm 1}$. Đầu ra: một đồ thị có nhãn đã gấp $\Gamma_H$ với một đỉnh gốc $v_0$.

1. Bắt đầu với đồ thị cánh hoa: một đỉnh gốc $v_0$, và với mỗi $w_j$ một đường đi đóng từ $v_0$ có độ dài $|w_j|$ đọc ra $w_j$, với các đỉnh mới bên trong nó.
2. Chừng nào còn hai mũi tên cùng nhãn bắt đầu tại cùng một đỉnh, hoặc kết thúc tại cùng một đỉnh, dán chúng thành một mũi tên, và dán các đầu còn lại của chúng thành một đỉnh.
3. Trả về đồ thị và $v_0$.
:::

Mỗi bước giảm số mũi tên đi một, nên thuật toán dừng sau ít hơn $|w_1| + \dots + |w_m|$ phép gấp. Hàm `Fold` trong `examples/G5/covers/covers.go` giữ các đỉnh trong một cấu trúc hợp-tìm và cho cùng đồ thị.

::: proposition prop:covr-folding (Những gì đồ thị đã gấp quyết định) {lean="none: Mathlib không có đồ thị đã gấp"}
Cho $\Gamma_H$ là đầu ra của @alg:covr-fold, với $V$ đỉnh.

1. Một từ rút gọn $w$ nằm trong $H$ khi và chỉ khi $w$ đọc ra một đường đi đóng từ $v_0$ trong $\Gamma_H$.
2. Chỉ số của $H$ hữu hạn khi và chỉ khi mỗi đỉnh của $\Gamma_H$ là điểm đầu và điểm cuối của một mũi tên của mỗi nhãn. Khi đó $\Gamma_H$ là đồ thị Schreier của $H$, và chỉ số là $V$.
:::

::: proof
Với một đồ thị có nhãn $\Gamma$ với đỉnh gốc $v_0$, cho $L(\Gamma)$ là tập các phần tử của $F_k$ được đọc ra bởi các đường đi đóng từ $v_0$. Trong đồ thị cánh hoa, $L$ là $H$, vì một đường đi đóng từ $v_0$ chạy quanh các cánh hoa lần lượt từng cánh một, xuôi hoặc ngược. Một phép gấp không làm thay đổi $L$. Một đường đi đóng trong $\Gamma$ cho một đường đi đóng trong đồ thị đã gấp đọc ra cùng một từ. Ngược lại, giả sử phép gấp dán các mũi tên $e_1$ và $e_2$ mang nhãn $x$ bắt đầu tại cùng một đỉnh, và dán các điểm cuối $u_1$ và $u_2$ của chúng. Một đường đi đóng trong đồ thị đã gấp đến từ một đường đi trong $\Gamma$ có thể nhảy từ $u_1$ tới $u_2$ hoặc ngược lại. Thay mỗi bước nhảy như vậy bằng đường đi lùi dọc $e_1$ và tiến dọc $e_2$. Nó đọc ra $x^{-1} x$, nên đường đi đóng mới đọc ra một từ rút gọn về cùng một phần tử. Trường hợp hai mũi tên kết thúc tại cùng một đỉnh cũng vậy.

1. Vậy $L(\Gamma_H) = H$. Nếu $w$ đọc ra một đường đi đóng, thì $w \in H$. Cho $w \in H$. Khi đó có một từ $u$ rút gọn về $w$ đọc ra một đường đi đóng từ $v_0$. Nếu $u$ chứa một chữ $x$ theo sau bởi $x^{-1}$, thì đường đi chạy dọc một mũi tên rồi chạy ngược lại dọc một mũi tên cùng nhãn vào cùng một đỉnh. Vì $\Gamma_H$ đã gấp, đó là cùng một mũi tên, nên ta có thể xóa hai bước này. Điều tương tự đúng với $x^{-1} x$. Như vậy mỗi phép rút gọn tự do của $u$ làm ngắn đường đi đóng, và cuối cùng từ rút gọn $w$ đọc ra một đường đi đóng.
2. Nếu mỗi đỉnh là điểm đầu và điểm cuối của một mũi tên của mỗi nhãn, thì $\Gamma_H$ là một đồ thị phủ theo chứng minh của @prop:covr-schreier. Nhóm con của nó tại $v_0$ là tập $L(\Gamma_H) = H$, nên theo @prop:covr-schreier nó là $\Sigma_H$, với $V$ lá. Giả sử có một đỉnh $v$ thiếu một mũi tên, chẳng hạn không có mũi tên nào mang nhãn $x$ bắt đầu tại $v$. Trường hợp thiếu một mũi tên kết thúc tại $v$ cũng vậy với $x^{-1}$. Lấy một đường đi từ $v_0$ tới $v$, bỏ đi các lần quay đầu của nó, và cho $u$ là từ của nó. Nó là từ rút gọn, vì trong một đồ thị đã gấp, một chữ theo sau bởi nghịch đảo của nó buộc phải có một lần quay đầu. Viết $u = u' x^e$ với $e \ge 0$ lớn nhất có thể, và cho $v'$ là điểm cuối của đường đi của $u'$. Từ $u'$ không kết thúc bằng $x$. Nó cũng không kết thúc bằng $x^{-1}$. Với $e \ge 1$ điều này đúng vì $u$ là từ rút gọn. Với $e = 0$, một bước lùi dọc một mũi tên mang nhãn $x$ vào $v$ sẽ cần một mũi tên mang nhãn $x$ bắt đầu tại $v$. Vậy với $d \ge 1$ từ $u' x^d u'^{-1}$ là từ rút gọn. Từ $v'$, các mũi tên mang nhãn $x$ cho một đường đi $v' = y_0, y_1, \dots, y_e = v$ dừng tại $v$. Nếu $y_d = v'$ với một $d$ nào đó thỏa $1 \le d \le e$, đường đi này sẽ lặp lại với chu kỳ $d$ và không bao giờ dừng, nên $y_d \ne v'$. Bây giờ cho $d \ge 1$. Nếu $d > e$, đường đi của $u' x^d$ từ $v_0$ dừng tại $v$. Nếu $d \le e$, nó kết thúc tại $y_d$. Khi đó đường đi của $u'^{-1}$ từ $y_d$ không thể kết thúc tại $v_0$, vì đường đi của $u'$ từ $v_0$ kết thúc tại $v'$ chứ không tại $y_d$. Vậy $u' x^d u'^{-1}$ không đọc ra một đường đi đóng, và theo phần 1 nó không nằm trong $H$. Như vậy các lớp kề $H u' x^j$, $j \ge 0$, đôi một khác nhau, và chỉ số là vô hạn.
:::

::: example ex:covr-folding (Một nhóm con chỉ số hai)
Cho $H = \langle a^2, b, a b a^{-1} \rangle$ trong $F_2$. Đồ thị cánh hoa có đỉnh gốc $0$, một cánh hoa $0 \to 1 \to 0$ cho $a^2$ với cả hai mũi tên mang nhãn $a$, và một khuyên tại $0$ mang nhãn $b$. Nó còn có một cánh hoa $0 \to 2 \to 3 \to 0$ cho $a b a^{-1}$, nên có ba mũi tên mang nhãn $a$ bắt đầu tại $0$ (@fig:covr-folding). Phép gấp thứ nhất dán các mũi tên mang nhãn $a$ từ $0$ tới $1$ và từ $0$ tới $2$, nên $2 = 1$. Phép gấp thứ hai dán mũi tên mang nhãn $a$ từ $0$ tới $3$ với mũi tên từ $0$ tới $1$, nên $3 = 1$. Bây giờ mũi tên mang nhãn $b$ từ $2$ tới $3$ là một khuyên tại $1$, và không còn phép gấp nào.

Mỗi đỉnh là điểm đầu và điểm cuối của một mũi tên của mỗi nhãn, nên $H$ có chỉ số $2$. Nó là nhóm con thứ nhất của @ex:covr-figure-eight-covers: các từ có một số chẵn chữ $a$. Từ $a^2$ đọc ra đường đi đóng $0 \to 1 \to 0$, nên $a^2 \in H$. Từ $a b$ đọc ra đường đi $0 \to 1 \to 1$, đường đi này không đóng, nên $a b \notin H$. Theo @cor:covr-nielsen-schreier, $H$ tự do với hạng $2 (2 - 1) + 1 = 3$.
:::

::: figure fig:covr-folding {fig=g5-covr-folding width=1.0}
Phép gấp Stallings cho $H = \langle a^2, b, a b a^{-1} \rangle$, với các mũi tên mang nhãn $a$ nét liền và các mũi tên mang nhãn $b$ nét đứt. (a) Đồ thị cánh hoa, với đỉnh gốc $0$ được tô đặc và ba mũi tên mang nhãn $a$ bắt đầu tại $0$. (b) Sau phép gấp thứ nhất, $2 = 1$. (c) Sau phép gấp thứ hai, $3 = 1$: không gian phủ $2$ lá của hình số tám với nhóm con $H$.
:::

## Đếm các nhóm con

Cho $s_n$ là số nhóm con chỉ số $n$ trong $F_2$, và cho $t_n$ là số cặp $(\sigma, \tau)$ các hoán vị của $\{ 1, \dots, n \}$ sinh ra một nhóm bắc cầu. Năm 1949 Hall đã tính $s_n$ bằng một hệ thức truy hồi [@hall1949].

::: proposition prop:covr-hall-count (Cách đếm của Hall) {lean="none: chứng minh cần phân loại các không gian phủ, mà Mathlib không có"}
Với $n \ge 1$, $t_n = (n - 1)! \, s_n$, và
$$ s_n = n \cdot n! - \sum_{j = 1}^{n - 1} (n - j)! \, s_j . $$ {#eq:covr-hall}
Vậy $s_1, \dots, s_5$ là $1$, $3$, $13$, $71$ và $461$.
:::

::: proof
Theo @cor:covr-permutations, các nhóm con chỉ số $n$ tương ứng với các cặp bắc cầu sai khác phép liên hợp bởi các hoán vị giữ cố định $1$. Một hoán vị $\rho$ giữ cố định $1$ và giao hoán với một cặp bắc cầu là hoán vị đồng nhất. Thật vậy, mỗi điểm là $1 \cdot g$ với một từ $g$ theo $\sigma$ và $\tau$, và khi đó $\rho$ giữ cố định điểm đó. Vậy $(n - 1)!$ hoán vị giữ cố định $1$ tác động tự do lên các cặp bắc cầu, mỗi quỹ đạo có $(n - 1)!$ phần tử, và $t_n = (n - 1)! \, s_n$.

Bây giờ ta đếm mọi $(n!)^2$ cặp $(\sigma, \tau)$ theo quỹ đạo của $1$ dưới nhóm mà chúng sinh ra. Giả sử quỹ đạo có $j$ điểm. Có $\binom{n - 1}{j - 1}$ cách chọn các điểm còn lại của quỹ đạo, $t_j$ cặp bắc cầu trên quỹ đạo, và $((n - j)!)^2$ cặp trên các điểm còn lại. Vậy
$$ (n!)^2 = \sum_{j = 1}^{n} \binom{n - 1}{j - 1} t_j \, ((n - j)!)^2 . $$
Chia cho $(n - 1)!$ và thay $t_j = (j - 1)! \, s_j$. Số hạng ứng với $j$ trở thành $(n - j)! \, s_j$, và vế trái trở thành $n \cdot n!$. Số hạng ứng với $j = n$ là $s_n$, và điều này cho @eq:covr-hall. Chẳng hạn $s_3 = 18 - 2! \cdot 1 - 1! \cdot 3 = 13$.
:::

Số $c_n$ các không gian phủ $n$ lá liên thông của hình số tám, sai khác đẳng cấu, là số lớp liên hợp của các nhóm con chỉ số $n$. Với $n = 1, \dots, 5$ số đó là $1$, $3$, $7$, $26$ và $97$. Các hàm `HallCounts` và `CoverClasses` trong `examples/G5/covers/covers.go` tính $s_n$ theo @eq:covr-hall và $c_n$ bằng một phép tìm kiếm trên các cặp bắc cầu.

::: algorithm alg:covr-hall (Hệ thức truy hồi của Hall)
Đầu vào: $N \ge 1$. Đầu ra: $s_1, \dots, s_N$.

1. Với $n = 1, \dots, N$: đặt $s_n = n \cdot n! - \sum_{j = 1}^{n - 1} (n - j)! \, s_j$.
2. Trả về $s_1, \dots, s_N$.
:::

::: algorithm alg:covr-transitive (Các không gian phủ sai khác đẳng cấu)
Đầu vào: $n \ge 1$. Đầu ra: $t_n$ và $c_n$.

1. Với mỗi cặp $(\sigma, \tau)$ các hoán vị của $\{ 1, \dots, n \}$, kiểm tra xem quỹ đạo của $1$ dưới $\sigma$ và $\tau$ có $n$ điểm hay không. Đếm các cặp đạt yêu cầu, để được $t_n$.
2. Với mỗi cặp bắc cầu, tính các liên hợp $(\rho^{-1} \sigma \rho, \rho^{-1} \tau \rho)$ của nó với mọi $\rho$, và chỉ giữ cặp đó nếu nó nhỏ nhất trong các liên hợp của nó theo một thứ tự cố định. Đếm các cặp được giữ, để được $c_n$.
:::

Phép kiểm thử `TestHall` kiểm tra rằng @alg:covr-hall và bước thứ nhất của @alg:covr-transitive khớp nhau, qua $t_n = (n - 1)! \, s_n$, với $n \le 5$.

## Các nhóm bện

Cho $n \ge 2$, và cho $\mathrm{Conf}_n$ là tập các bộ $n$ phần tử $(z_1, \dots, z_n)$ gồm các số phức đôi một khác nhau, một tập con mở của $\mathbb{C}^n$. Nhóm đối xứng $S_n$ tác động lên nó bằng cách hoán vị các thành phần. Tác động này tự do, vì các thành phần đôi một khác nhau, và $\mathrm{Conf}_n$ là Hausdorff, nên nó là một tác động phủ theo @lem:covr-finite-free. Không gian quỹ đạo $\mathrm{UConf}_n = \mathrm{Conf}_n / S_n$ là không gian các tập $n$ điểm trong mặt phẳng. Nhóm bện là
$$ B_n = \pi_1(\mathrm{UConf}_n) , $$ {#eq:covr-braid-group}
và nhóm bện thuần là $P_n = \pi_1(\mathrm{Conf}_n)$. Một vòng trong $\mathrm{UConf}_n$ di chuyển $n$ điểm trong mặt phẳng và đưa tập điểm trở về chính nó. Vẽ đồ thị của chuyển động trong $\mathbb{C} \times I$: $n$ điểm vạch ra $n$ sợi không bao giờ gặp nhau, như trong các bện của A3.

::: proposition prop:covr-braids (Bện và hoán vị) {lean="none: Mathlib không có nhóm bện"}
Ánh xạ phủ $q \colon \mathrm{Conf}_n \to \mathrm{UConf}_n$ là chuẩn tắc với $n!$ lá, và có một đồng cấu toàn ánh $B_n \to S_n$ với hạt nhân $q_* P_n \cong P_n$.
:::

::: proof
Không gian $\mathrm{Conf}_n$ liên thông đường: hai điểm của nó được nối bởi một đường di chuyển từng thành phần một vòng quanh các thành phần khác. Nó liên thông đường địa phương, vì là một tập con mở của $\mathbb{C}^n$. Theo @thm:covr-orbit, $q$ là chuẩn tắc với nhóm biến đổi phủ $S_n$, và $S_n \cong B_n / q_* P_n$. Ánh xạ $q_*$ là đơn ánh theo @prop:covr-injective.
:::

Đồng cấu này gửi một bện tới hoán vị các sợi của nó. Với $n = 2$, ánh xạ $(z_1, z_2) \mapsto (z_1 + z_2, (z_1 - z_2)^2)$ cho $\mathrm{UConf}_2 \cong \mathbb{C} \times (\mathbb{C} \setminus \{ 0 \})$, nên $B_2 \cong \mathbb{Z}$ và $q_* P_2 = 2 \mathbb{Z}$. Với $n = 3$, phép trình bày của Artin @eq:pres-braid-group của A3 vẫn đúng, nhưng chứng minh của nó cần thêm công cụ [@artin1925].

::: check chk:covr-graphs
1. Hãy vẽ đồ thị phủ của hình số tám cho $\sigma = (1\ 2\ 3)$ và $\tau = (1\ 2)$, và tìm đường đi của từ $a b a$ từ đỉnh $1$. Từ $a b a$ có nằm trong nhóm con tại $1$ không?
2. Hãy gấp đồ thị cánh hoa của $H = \langle a b, b a \rangle$. $a^2$ có nằm trong $H$ không? Chỉ số của $H$ có hữu hạn không?
3. Hãy dùng @eq:covr-hall để tính $t_4$, số cặp bắc cầu các hoán vị của bốn điểm.
:::
