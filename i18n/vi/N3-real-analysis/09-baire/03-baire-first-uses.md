---
title: Những ứng dụng đầu tiên
source: content/N3-real-analysis/09-baire/03-baire-first-uses.md
source_hash: "523151e1"
translator: agent
reviewed_by: ""
---

Mục này rút ra ba hệ quả của định lý phạm trù Baire. Một không gian đầy đủ không có điểm cô lập thì không đếm được. Tập số hữu tỉ không phải là một tập $G_\delta$. Và không hàm nào trên $\mathbb{R}$ liên tục đúng tại các điểm hữu tỉ, dù hàm Thomae của N1 liên tục đúng tại các điểm vô tỉ.

## Không gian đầy đủ không có điểm cô lập

::: proposition prop:baire-perfect-uncountable (Không gian đầy đủ không có điểm cô lập)
Cho $X$ là một không gian mêtric đầy đủ khác rỗng, trong đó không điểm nào là điểm cô lập. Khi đó $X$ không đếm được.
:::

::: proof
Giả sử $X$ đếm được, chẳng hạn $X = \{ a_1, a_2, a_3, \dots \}$, với một danh sách hữu hạn nếu $X$ hữu hạn. Mỗi tập $\{a_n\}$ không đâu trù mật, vì $a_n$ không phải là điểm cô lập (@ex:baire-nowhere-dense, phần 6). Vậy $X$ là một hợp đếm được của các tập không đâu trù mật, nghĩa là gầy trong chính nó. Điều này mâu thuẫn với phần 2 của @cor:baire-category.
:::

::: lean prop:baire-perfect-uncountable
:::

Đây là lập luận của @sec:cmpl-nested viết bằng ngôn ngữ phạm trù. Với $X = \mathbb{R}$, nó chứng minh lại rằng $\mathbb{R}$ không đếm được. Tập Cantor đóng trong $\mathbb{R}$, nên nó đầy đủ, và nó không có điểm cô lập. Mỗi điểm $x$ của $C$ có các chữ số tam phân $0$ và $2$ (@prop:cpt-cantor-digits), và đổi chữ số thứ $n$ cho một điểm của $C$ cách $x$ một khoảng $2 \cdot 3^{-n}$. Vậy mệnh đề chứng minh lại rằng $C$ không đếm được.

Chứng minh cho nhiều hơn thế. Trong một không gian đầy đủ không có điểm cô lập, một tập đếm được là tập gầy, nên phần bù của nó là tập phần dư, và đặc biệt là trù mật. Điều này cũng đúng trong mỗi tập mở khác rỗng của không gian.

## Tập số hữu tỉ không phải là tập G-delta

::: proposition prop:baire-rationals (Tập số hữu tỉ không phải là tập G-delta)
Tập $\mathbb{Q}$ không phải là một tập $G_\delta$ của $\mathbb{R}$. Do đó tập các số vô tỉ không phải là một tập $F_\sigma$ của $\mathbb{R}$.
:::

::: proof
Giả sử $\mathbb{Q} = \bigcap_n U_n$ với mỗi $U_n$ mở trong $\mathbb{R}$. Mỗi $U_n$ chứa $\mathbb{Q}$, nên nó trù mật. Với mỗi số hữu tỉ $q$, tập $V_q = \mathbb{R} \setminus \{q\}$ là mở và trù mật. Họ gồm tất cả các $U_n$ và tất cả các $V_q$ là đếm được, và giao của nó là
$$ \bigcap_n U_n \cap \bigcap_{q \in \mathbb{Q}} V_q = \mathbb{Q} \setminus \mathbb{Q} = \varnothing . $$
Điều này mâu thuẫn với @thm:baire-category, vì $\mathbb{R}$ đầy đủ. Khẳng định thứ hai suy ra bằng cách lấy phần bù.
:::

::: lean prop:baire-rationals
:::

Cùng chứng minh đó cho thấy một tập con đếm được trù mật của một không gian đầy đủ không có điểm cô lập không bao giờ là một tập $G_\delta$. Tập số hữu tỉ là một tập $F_\sigma$ gầy, còn tập số vô tỉ là một tập $G_\delta$ phần dư. Hai lớp tập trong @sec:baire-meagre hành xử khác nhau ở hai phía.

## Các điểm liên tục

Cho $f \colon X \to Y$ là một ánh xạ giữa các không gian mêtric. Ta chỉ ra rằng tập các điểm mà $f$ liên tục tại đó là một tập $G_\delta$. Ý tưởng là đo, tại mỗi điểm, mức độ $f$ biến thiên gần điểm đó. Chương 13 đặt tên cho đại lượng này và dùng nó cho tích phân. Ở đây ta chỉ cần các tập nơi nó nhỏ hơn $1/n$.

::: theorem thm:baire-continuity-points (Các điểm liên tục tạo thành một tập G-delta)
Cho $f \colon X \to Y$ là một ánh xạ giữa các không gian mêtric. Với $n \ge 1$, gọi $G_n$ là tập các điểm $x \in X$ sao cho có một $r > 0$ thỏa mãn
$$ d(f(y), f(z)) < \tfrac1n \qquad \text{với mọi } y, z \in B(x, r) . $$ {#eq:baire-small-variation}
Khi đó mỗi $G_n$ là tập mở, và $f$ liên tục tại $x$ khi và chỉ khi $x \in \bigcap_n G_n$. Đặc biệt, tập các điểm liên tục của $f$ là một tập $G_\delta$ của $X$.
:::

::: proof
Cho $x \in G_n$, với $r$ như trong @eq:baire-small-variation, và cho $x' \in B(x, r)$. Hình cầu $B(x', r - d(x, x'))$ nằm trong $B(x, r)$ theo bất đẳng thức tam giác, nên @eq:baire-small-variation đúng tại $x'$ với bán kính $r - d(x, x')$. Vậy $B(x, r) \subseteq G_n$, và $G_n$ là tập mở.

Giả sử $f$ liên tục tại $x$, và cho $n \ge 1$. Có một $r > 0$ với $d(f(y), f(x)) < \tfrac{1}{2n}$ khi $y \in B(x, r)$. Với $y, z \in B(x, r)$, bất đẳng thức tam giác cho $d(f(y), f(z)) < \tfrac1n$. Vậy $x \in G_n$ với mỗi $n$.

Ngược lại, cho $x \in \bigcap_n G_n$, và cho $\varepsilon > 0$. Chọn $n$ với $\tfrac1n < \varepsilon$, và $r$ như trong @eq:baire-small-variation. Với $z = x$, ta được $d(f(y), f(x)) < \varepsilon$ khi $y \in B(x, r)$. Vậy $f$ liên tục tại $x$.
:::

::: lean thm:baire-continuity-points
:::

Chứng minh không dùng định lý Baire, và kết quả đúng trong mỗi không gian mêtric. Phần bù của nó là một khẳng định về các điểm gián đoạn: chúng tạo thành một tập $F_\sigma$, hợp của các tập đóng $X \setminus G_n$.

::: example ex:baire-continuity-sets (Các tập điểm liên tục)
1. Hàm Dirichlet $\mathbf{1}_{\mathbb{Q}}$ không liên tục tại điểm nào (@prop:cont-dirichlet). Mỗi hình cầu chứa một điểm hữu tỉ và một điểm vô tỉ, tại đó giá trị là $1$ và $0$. Vậy $G_n = \varnothing$ với mỗi $n \ge 1$, và tập các điểm liên tục là $\varnothing$.
2. Cho $\mathbf{1}_C$ là hàm bằng $1$ trên tập Cantor $C$ và bằng $0$ ở chỗ khác. Nó liên tục tại mỗi điểm của tập mở $\mathbb{R} \setminus C$, nơi nó bằng $0$ ở gần điểm đó. Tại một điểm của $C$ nó không liên tục, vì mỗi hình cầu quanh điểm đó chứa một khe của $C$ (@fig:baire-cantor-nowhere-dense). Vậy các điểm gián đoạn của nó tạo thành tập đóng $C$.
3. Hàm Thomae $T$ bằng $1/q$ tại một số hữu tỉ $p/q$ ở dạng tối giản và bằng $0$ tại các số vô tỉ. Nó liên tục đúng tại các điểm vô tỉ (@prop:cont-thomae). Vậy các điểm liên tục của nó tạo thành tập $G_\delta$ các số vô tỉ.
:::

@fig:baire-thomae cho thấy vì sao hàm Thomae liên tục tại một điểm vô tỉ $x$. Chỉ hữu hạn điểm của đồ thị trên $[0, 1]$ nằm phía trên đường $y = \tfrac18$. Vậy có một khoảng quanh $x$ không chứa tọa độ thứ nhất nào của chúng, và trên khoảng đó $0 \le T < \tfrac18$. Điều này cũng đúng khi thay $\tfrac18$ bằng mỗi $\varepsilon$.

::: figure fig:baire-thomae {fig=n3-baire-thomae width=0.6}
Hàm Thomae trên $[0, 1]$: các điểm $(p/q, 1/q)$ cho các phân số tối giản với $q \le 30$. Chỉ $19$ điểm với $q \le 7$ nằm phía trên đường nét đứt $y = \tfrac18$, nên gần mỗi điểm vô tỉ hàm nhỏ hơn $\tfrac18$.
:::

Liệu một hàm có thể làm điều ngược lại, liên tục đúng tại các điểm hữu tỉ? Định lý và @prop:baire-rationals nói rằng không.

::: corollary cor:baire-no-rational-continuity (Không hàm nào liên tục đúng tại các số hữu tỉ)
Không có ánh xạ $f \colon \mathbb{R} \to Y$, vào bất kỳ không gian mêtric $Y$ nào, liên tục tại mỗi điểm hữu tỉ và gián đoạn tại mỗi điểm vô tỉ.
:::

::: proof
Với một ánh xạ như vậy, tập các điểm liên tục sẽ là $\mathbb{Q}$. Theo @thm:baire-continuity-points nó là một tập $G_\delta$, còn theo @prop:baire-rationals thì $\mathbb{Q}$ không phải.
:::

::: lean cor:baire-no-rational-continuity
:::

N1 đã đặt câu hỏi này trong @exr:cont-thomae-volterra. Vito Volterra trả lời nó năm 1881 bằng một chứng minh khác, trước khi định lý Baire ra đời [@oconnor2013v]. Định lý cho nhiều hơn thế. Nếu $f \colon \mathbb{R} \to Y$ liên tục tại mỗi điểm của một tập trù mật $D$ thì tập $\bigcap_n G_n$ các điểm liên tục của nó là một tập $G_\delta$ trù mật, nên nó là tập phần dư và không đếm được (@exr:baire-dense-g-delta). Một hàm liên tục trên một tập trù mật thì liên tục trên một tập lớn.

::: check chk:baire-first-uses
1. Tập $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$, với khoảng cách của $\mathbb{R}$, có phải là một không gian đầy đủ không có điểm cô lập không?
2. Tìm các tập $G_1$ và $G_2$ của @thm:baire-continuity-points cho hàm $f(x) = 0$ khi $x < 0$ và $f(x) = 1$ khi $x \ge 0$.
3. Tập $\mathbb{Z}$ có phải là một tập $G_\delta$ của $\mathbb{R}$ không?
:::
