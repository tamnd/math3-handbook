---
title: "Nhóm cơ bản của một phức CW"
source: content/G5-algebraic-topology/05-cw-complexes-surfaces/04-cw-fundamental-group.md
source_hash: "17d47b16"
translator: agent
reviewed_by: ""
---

Chương 3 đã tìm ra nhóm của một đồ thị (@thm:svk-graph-free), tác động của việc dán các đĩa (@thm:svk-attach-cell), và sự kiện rằng các ô có số chiều từ $3$ trở lên không thay đổi gì (@prop:svk-higher-cells). Với một phức CW, ba kết quả này khớp vào nhau. Nhóm chỉ phụ thuộc vào khung $2$ chiều, và các ô cho một phép trình bày: một phần tử sinh cho mỗi cạnh nằm ngoài một cây tối đại, và một quan hệ cho mỗi ô $2$ chiều.

## Các phức liên thông

::: lemma lem:cw-connected (Các phức liên thông) {lean="none: thư viện này chưa phát biểu kết quả này"}
Với một phức CW khác rỗng $X$, các điều sau là tương đương.

1. $X$ liên thông.
2. $X$ liên thông đường.
3. Khung $1$ chiều $X^1$ là một đồ thị liên thông.
:::

::: proof
Một không gian liên thông đường thì liên thông, nên 2 suy ra 1.

Giả sử có 3. Ta chứng tỏ rằng mỗi điểm $x$ của $X$ được nối với một ô $0$ chiều bởi một đường, bằng quy nạp theo số chiều $n$ của ô mở chứa $x$. Với $n = 0$ thì không có gì phải chứng minh. Với $n \ge 1$, viết $x = \Phi_\alpha(y)$. Một đoạn thẳng trong $D^n$ nối $y$ với một điểm $z$ của $S^{n-1}$, nên $\Phi_\alpha$ gửi nó tới một đường từ $x$ tới $\varphi_\alpha(z)$. Điểm $\varphi_\alpha(z)$ nằm trong một ô có số chiều thấp hơn. Vì $X^1$ liên thông, hai ô $0$ chiều bất kỳ được nối với nhau bởi một đường trong $X^1$. Vậy 3 suy ra 2.

Giả sử có 1. Đồ thị $X^1$ là hợp rời của các thành phần của nó, là các đồ thị con vừa mở vừa đóng (@sec:svk-graphs). Với mỗi thành phần $c$, ta dựng các tập vừa mở vừa đóng $X^n_c \subseteq X^n$, rời nhau với các $c$ khác nhau, có hợp là $X^n$ và có $X^n_c \cap X^{n-1} = X^{n-1}_c$. Đặt $X^1_c = c$. Với $n \ge 2$, mặt cầu $S^{n-1}$ liên thông, nên ảnh của mỗi ánh xạ dán $\varphi_\alpha$ nằm trong một trong các tập vừa mở vừa đóng $X^{n-1}_c$. Đặt $X^n_c$ là $X^{n-1}_c$ cùng với các ô mở $n$ chiều được dán vào nó. Nghịch ảnh của nó trong $X^{n-1}$ là $X^{n-1}_c$, và nghịch ảnh của nó trong mỗi quả cầu $D^n_\alpha$ là cả quả cầu hoặc là rỗng. Vậy theo phần 3 của @lem:cw-attach, $X^n_c$ là đóng, và phần bù của nó, tức hợp của các tập $X^n_{c'}$ khác, cũng vậy. Đặt $X_c$ là hợp của các tập $X^n_c$. Theo điều kiện 3 của @def:cw-complex, $X_c$ và phần bù của nó đóng trong $X$. Vì $X$ liên thông nên chỉ có một thành phần $c$, đó chính là 3.
:::

## Khung 2 chiều

::: theorem thm:cw-two-skeleton (Nhóm nằm trên khung 2 chiều) {lean="none: chứng minh cần định lý Seifert và van Kampen, mà Mathlib không có"}
Cho $X$ là một phức CW liên thông, và cho $x_0$ là một ô $0$ chiều. Phép nhúng $X^2 \to X$ cảm sinh một đẳng cấu $\pi_1(X^2, x_0) \to \pi_1(X, x_0)$.
:::

::: proof
Với $n \ge 2$, khung $X^n$ là một phức CW có cùng khung $1$ chiều với $X$, nên nó liên thông đường theo @lem:cw-connected. Với $n \ge 3$, không gian $X^n$ thu được từ $X^{n-1}$ bằng cách dán các ô $n$ chiều. Theo @prop:svk-higher-cells cho một họ các ô, phép nhúng cảm sinh một đẳng cấu $\pi_1(X^{n-1}, x_0) \to \pi_1(X^n, x_0)$. Bằng quy nạp, phép nhúng $X^2 \to X^n$ cảm sinh một đẳng cấu với mỗi $n \ge 2$.

Mỗi $X^n$ là một không gian con của $X$ theo phần 1 của @lem:cw-topology. Vậy một ánh xạ vào $X$ có ảnh nằm trong $X^n$ là một ánh xạ liên tục vào $X^n$. Cho $\gamma$ là một vòng trong $X$ tại $x_0$. Ảnh của nó compact, nên nó nằm trong một $X^n$ nào đó theo @thm:cw-compact-finite. Lớp của nó trong $\pi_1(X^n)$ đến từ $\pi_1(X^2)$, nên ánh xạ của định lý là toàn ánh. Cho $\gamma$ là một vòng trong $X^2$, và cho $H \colon I \times I \to X$ là một phép đồng luân giữ cố định hai đầu từ $\gamma$ tới vòng hằng. Ảnh của $H$ compact, nên nó nằm trong một $X^n$ nào đó. Khi đó $[\gamma] = 1$ trong $\pi_1(X^n)$, và do đó $[\gamma] = 1$ trong $\pi_1(X^2)$. Vậy ánh xạ là đơn ánh.
:::

Tính compact của các vòng và các phép đồng luân là điểm mấu chốt. Với một phức có số chiều hữu hạn $N$, phép quy nạp dừng ở $X^N = X$, và không cần đến lập luận với các tập compact.

## Một phép trình bày từ các ô

Cho $X$ là một phức CW liên thông, và cho $T$ là một cây tối đại của đồ thị $X^1$ (@lem:svk-maximal-tree). Cố định một ô $0$ chiều $x_0$. Với một đỉnh $v$, cho $p_v$ là một đường trong $T$ từ $x_0$ tới $v$. Với một cạnh $e$ từ $v$ tới $w$, vòng $\gamma_e = p_v \cdot e \cdot \bar{p}_w$ là vòng của @thm:svk-graph-free. Với một ô $2$ chiều $\beta$, chọn một đường $h_\beta$ trong $X^1$ từ $x_0$ tới $\varphi_\beta(1)$. Lớp của $h_\beta \cdot \varphi_\beta \cdot \bar{h}_\beta$ trong $\pi_1(X^1, x_0)$ là một từ $r_\beta$ theo các lớp $[\gamma_e]$, với các cạnh $e$ nằm ngoài $T$.

::: proposition prop:cw-presentation (Một phép trình bày từ các ô) {lean="none: chứng minh cần định lý Seifert và van Kampen, mà Mathlib không có"}
Với các ký hiệu này, $\pi_1(X, x_0)$ có phép trình bày với một phần tử sinh cho mỗi cạnh $e$ nằm ngoài $T$ và một quan hệ $r_\beta$ cho mỗi ô $2$ chiều $\beta$.
:::

::: proof
Theo @thm:cw-two-skeleton, ta có thể thay $X$ bởi $X^2$. Nhóm $\pi_1(X^1, x_0)$ là nhóm tự do trên các lớp $[\gamma_e]$ (@thm:svk-graph-free). Không gian $X^2$ thu được từ $X^1$ bằng cách dán các ô $2$ chiều. Theo @thm:svk-attach-cell cho nhiều đĩa, $\pi_1(X^2, x_0)$ là thương của nhóm tự do này theo bao đóng chuẩn tắc của các từ $r_\beta$.
:::

Có thể đọc ra các từ $r_\beta$ khi ánh xạ dán chạy dọc theo các cạnh. Giả sử $\varphi_\beta$ chạy một lần dọc theo các cạnh $e_1^{\epsilon_1}, \ldots, e_k^{\epsilon_k}$ theo thứ tự này, trong đó $\epsilon_i = \pm 1$ cho biết hướng. Cho $v_0, v_1, \ldots, v_k = v_0$ là các đỉnh mà nó đi qua, với $v_0 = \varphi_\beta(1)$, và chọn $h_\beta = p_{v_0}$. Khi đó vòng này đồng luân với tích của các vòng $p_{v_{i-1}} \cdot e_i^{\epsilon_i} \cdot \bar{p}_{v_i}$, vì mỗi $\bar{p}_{v_i} \cdot p_{v_i}$ ở giữa triệt tiêu nhau. Với một cạnh $e_i$ trong $T$, thừa số là một vòng trong cây, mà cây thì co rút được, nên thừa số đó là $1$. Với một cạnh nằm ngoài $T$, thừa số là $[\gamma_{e_i}]^{\epsilon_i}$. Vậy quan hệ $r_\beta$ là từ của các cạnh dọc theo biên của $\beta$, với các cạnh của $T$ bị xóa đi.

::: example ex:cw-presentations (Các không gian xạ ảnh)
Với $n \ge 2$, không gian $\mathbb{R}P^n$ có một ô ở mỗi số chiều (@prop:cw-projective). Khung $1$ chiều của nó là một đường tròn, với một đỉnh và một cạnh $a$, và cây là đỉnh đó. Ô $2$ chiều được dán dọc theo $a a$. Vậy $\pi_1(\mathbb{R}P^n) \cong \langle a \mid a^2 \rangle \cong \mathbb{Z}/2$, như trong @ex:svk-cyclic. Điều tương tự đúng cho $\mathbb{R}P^\infty$. Khung $1$ chiều của $\mathbb{C}P^n$ là một điểm, nên $\mathbb{C}P^n$ đơn liên. Một phức CW hữu hạn liên thông có một phép trình bày hữu hạn của nhóm của nó. Theo @thm:svk-every-group, mỗi nhóm là nhóm của một phức CW có số chiều không quá $2$.
:::

Phép trình bày phụ thuộc vào cấu trúc, nhưng nhóm thì không. Mặt xuyến cho thấy điều này với cấu trúc mịn hơn của @fig:cw-skeleta.

::: example ex:cw-torus-presentation (Mặt xuyến từ bốn hình vuông)
Đánh chỉ số các đỉnh của @fig:cw-skeleta bởi $v_{ij}$ với $i, j \in \{ 0, 1 \}$, đọc theo modulo $2$. Cho $h_{ij}$ là cạnh từ $v_{ij}$ tới $v_{i+1, j}$, và cho $u_{ij}$ là cạnh từ $v_{ij}$ tới $v_{i, j+1}$. Hình vuông $s_{ij}$ có góc $v_{ij}$ được dán dọc theo $h_{ij} u_{i+1, j} h_{i, j+1}^{-1} u_{ij}^{-1}$. Lấy cây $T$ có các cạnh $h_{00}$, $u_{00}$ và $u_{10}$. Năm phần tử sinh là $h_{10}$, $h_{01}$, $h_{11}$, $u_{01}$ và $u_{11}$. Xóa các cạnh của $T$ khỏi bốn từ:
$$ s_{00} \colon h_{01}^{-1} , \qquad s_{10} \colon h_{10} h_{11}^{-1} , \qquad s_{01} \colon h_{01} u_{11} u_{01}^{-1} , \qquad s_{11} \colon h_{11} u_{01} h_{10}^{-1} u_{11}^{-1} . $$
Ba quan hệ đầu cho $h_{01} = 1$, $h_{11} = h_{10}$ và $u_{11} = u_{01}$. Với $a = h_{10}$ và $b = u_{01}$, quan hệ cuối trở thành $a b a^{-1} b^{-1}$. Vậy nhóm là $\langle a, b \mid a b a^{-1} b^{-1} \rangle \cong \mathbb{Z}^2$, như trong @prop:svk-surfaces.
:::

## Đồ thị như bó đường tròn

Một phức CW có số chiều không quá $1$ là một đồ thị. Tính chất mở rộng đồng luân của @thm:cw-hep giờ đây bao gồm cả các đồ thị vô hạn. Mệnh đề tiếp theo cũng dùng @exr:svk-tree-contractible đã được giải của Chương 3: mỗi cây đều co rút được.

::: proposition prop:cw-graph-bouquet (Sai khác đồng luân, một đồ thị là một bó đường tròn) {lean="none: Mathlib không có bó đường tròn"}
Cho $X$ là một phức CW liên thông có số chiều không quá $1$, và cho $T$ là một cây tối đại. Khi đó $X$ có kiểu đồng luân của bó đường tròn được đánh chỉ số bởi các cạnh nằm ngoài $T$ (@def:svk-bouquet).
:::

::: proof
Cây $T$ là một đồ thị con, nên nó là một phức con. Nó co rút được theo @exr:svk-tree-contractible, và theo @lem:htpy-tree khi nó hữu hạn. Theo @prop:cw-quotient-contractible, ánh xạ thương $X \to X/T$ là một tương đương đồng luân. Cây chứa mọi đỉnh, nên $X/T$ có một đỉnh, và mỗi cạnh nằm ngoài $T$ trở thành một đường tròn đi qua đỉnh đó (@prop:spq-circle).
:::

Đây là nhận xét sau @def:svk-bouquet, giờ có kèm một chứng minh của tính chất mở rộng đồng luân cho mọi cạnh cùng lúc. Với một đồ thị hữu hạn có $V$ đỉnh và $E$ cạnh, bó đường tròn có $E - V + 1$ đường tròn, như trong @cor:svk-graph-rank. Đồ thị Cayley của $F_2$ là một cây, nên nó co rút được, và bó đường tròn là một điểm.

::: check chk:cw-fundamental-group
1. Một phức CW $X$ có một ô $0$ chiều, ba ô $1$ chiều $a$, $b$, $c$ và hai ô $2$ chiều được dán dọc theo $a b c$ và $a c b$. Hãy viết một phép trình bày của $\pi_1(X)$. Nhóm này có giao hoán không?
2. Vì sao $S^n$ đơn liên với $n \ge 2$, theo @thm:cw-two-skeleton và cấu trúc của @ex:cw-sphere-one-cell?
3. Trong @ex:cw-torus-presentation, thay vào đó hãy lấy cây có các cạnh $h_{00}$, $h_{01}$ và $u_{00}$. Bây giờ các cạnh nào là các phần tử sinh?
:::
