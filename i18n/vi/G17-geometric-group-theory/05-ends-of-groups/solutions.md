---
title: "Lời giải"
source: content/G17-geometric-group-theory/05-ends-of-groups/solutions.md
source_hash: "d74f9a19"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gend-opening
1. Hai. Một cạnh có độ dài $1$ hoặc $3$, nên không có cạnh nào nhảy qua $\{ 0, 1, 2 \}$. Các số lớn hơn $2$ được nối với nhau bằng các bước $1$, và các số nhỏ hơn $0$ cũng vậy.
2. Hai. Mỗi đỉnh nằm trên một tam giác và trên một cạnh $c$. Một thành phần liên thông chứa hai đỉnh kia của tam giác, và thành phần còn lại chứa đầu mút kia của cạnh $c$.
3. Chẳng hạn, bỏ mọi đỉnh kề với các điểm $(0, 0)$, $(10, 0)$, $(20, 0)$ và $(30, 0)$. Bốn điểm này trở thành các thành phần, và phần còn lại liên thông.
:::

::: answer chk:gend-graph
1. Tập $K$ chỉ chứa tâm để lại vô số thành phần, và tất cả đều hữu hạn. Vậy một tập vô hạn $C \setminus K$ không nhất thiết chứa một thành phần vô hạn. Bước này dùng việc chỉ có hữu hạn thành phần.
2. Ánh xạ $f(x) = 2x$. Hai đỉnh kề nhau được đưa đến hai điểm có khoảng cách $2$. Ánh xạ $f_*$ là ánh xạ đồng nhất trên hai đầu.
:::

::: answer chk:gend-number
1. Nhóm $F_2 \times \mathbb{Z}$ có một đầu theo @prop:gend-product. Nhóm $F_2 \times \mathbb{Z}/2$ chứa $F_2$ với chỉ số $2$, nên nó có vô số đầu.
2. Tập $K$ nằm trong một thành phần của $X \setminus gK$. Ta cần hai thành phần khác cho hai đầu mới $\eta_1$ và $\eta_2$. Nếu chỉ có hai thành phần vô hạn, thì còn lại một đầu mới, và nó có thể là $\varepsilon$.
3. Ba: người thắp đèn đi hai bước sang trái, rồi bật đèn tại $3$. Các vị trí $5, 4, 3$ lớn hơn $2$, nên đường đi luôn ở ngoài $K_2$. Người đó cần ít nhất hai bước, và một ngọn đèn thay đổi, nên không có đường đi nào ngắn hơn.
4. Cả hai đồ thị đều tựa đẳng cự với $F_2$ (@prop:qiso-trees). Vậy theo @thm:gend-invariant và @thm:gend-number, cả hai không gian đều là tập Cantor, và chúng đồng phôi với nhau.
:::

::: answer chk:gend-two
1. Ta có $hA = \{ (n, i) : n \geq 6 \}$, nên $\varphi(h) = |A \setminus hA| = 5 \cdot 2 = 10$.
2. Nhóm con $H$ gồm các phép tịnh tiến $x \mapsto x + n$, vì các phép phản xạ đổi chỗ hai đầu. Với các phần tử sinh $x \mapsto -x$ và $x \mapsto 1 - x$, đồ thị Cayley là một đường thẳng, và $x \mapsto x + 1$ dịch nó đi hai bước. Vậy $\varphi(x \mapsto x + n) = 2n$ với một cách chọn $\varepsilon^+$, và $-2n$ với cách chọn kia.
3. Có, chẳng hạn $\mathbb{Z} \times (\mathbb{Z}/2)^3$. Nó không thể chứa $\mathbb{Z}^2$. Nếu $\langle g \rangle$ có chỉ số hữu hạn trong $G$, thì $\langle g \rangle \cap \mathbb{Z}^2$ có chỉ số hữu hạn trong $\mathbb{Z}^2$. Nhưng một nhóm con cyclic của $\mathbb{Z}^2$ có chỉ số vô hạn.
:::

::: answer chk:gend-cuts
1. Có, cả hai phía đều vô hạn. Biên có năm cạnh: từ $-1$ đến $0$, từ $-1$ đến $1$, từ $-2$ đến $-1$, từ $-2$ đến $-3$ và từ $-2$ đến $-4$. Cạnh từ $-2$ đến $0$ nằm bên trong tập này.
2. Ta có $k = 5$. Năm đường thẳng $\{ (n, i) : n \in \mathbb{Z} \}$ không có cạnh chung, và mỗi đường có một cạnh trong biên của mỗi lát cắt. Lát cắt $\{ n \geq 0 \}$ có năm cạnh biên.
3. Tập các phần tử có từ rút gọn bắt đầu bằng $a$, và phần bù của nó.
:::

::: answer chk:gend-nested
1. Tập thứ nhất $A$ có các cạnh biên là cạnh từ $-1$ đến $0$ và hai cạnh tại $-3$, và tập thứ hai $B$ có một cạnh biên, nên cả hai đều là lát cắt. Các góc là $A \cap B = \{ x \geq 0 \}$, $A \cap B^* = \{ -3 \}$, $A^* \cap B = \{ -1 \}$, và $A^* \cap B^*$ gồm số $-2$ và các số $x \leq -4$. Không có góc nào rỗng. Hai góc có một điểm là hữu hạn.
2. Góc $A \cap B^* = \emptyset$. Ở đây $A \cap B = A$ và $A \cup B = B$, nên có dấu bằng.
3. Chứng minh dùng việc $B$ và $B^*$ liên thông (@prop:gend-connected-sides). Tính hữu hạn trong @lem:gend-finitely-many cũng cần điều này.
:::

::: answer chk:gend-tree
1. Hai lát cắt: $C = \{ x \geq 0 \}$ và $D = \{ x \leq 0 \}$. Ta có $C^* = \{ x \leq -1 \} \subsetneq D$, và không có gì nằm giữa chúng. Vậy đỉnh này của cây là số $0$ với một cạnh ở mỗi bên.
2. Mọi đỉnh có bậc $2$. Các lát cắt hẹp là các phía của từng cạnh của đường thẳng, và $A$ cho các cạnh $c$. Vậy $T$ là một đường thẳng, và $T'$ cũng vậy.
3. Một nhóm hữu hạn tác động không đảo cạnh lên một cây thì cố định một đỉnh. Chương 6 chứng minh điều này. Ở đây bạn cũng có thể thấy trực tiếp. Các cạnh tạo thành một quỹ đạo, nên cây hữu hạn. Bỏ mọi lá, lặp đi lặp lại, cho đến khi còn một đỉnh hoặc một cạnh. Nhóm đưa phần còn lại này vào chính nó, và vì không đảo cạnh, nhóm cố định một đỉnh.
:::

::: answer chk:gend-computing
1. Ta có $c(5) \leq 4$. Ta không biết gì về số đầu. Các phần có thể nhập lại với nhau khi $R$ lớn hơn, và có thể có nhiều thành phần hơn ở ngoài một hình cầu lớn hơn.
2. Nó chứng minh $c(n) \leq 1$ với số $n$ này. Với một hình cầu lớn hơn, có thể có nhiều thành phần hơn. Với $\mathbb{Z}$ và các phần tử sinh $1$ và $2$, không có gì tách rời ra sau khi ta bỏ điểm $0$, nhưng có hai đầu.
3. Số $n = 2$ và mỗi số lớn hơn, vì hai đầu duy nhất được tách bởi một lát cắt hẹp.
:::

## Bài tập

::: solution exr:gend-comb
Gọi $B_n$ là tập các đỉnh $(m, j)$ với $m, j \leq n$. Ở ngoài $B_n$ có các thành phần sau: với mỗi $m \leq n$, phần còn lại $T_m = \{ (m, j) : j > n \}$ của một răng lược, và tập $R_n$ gồm mọi đỉnh với $m > n$, liên thông dọc theo hàng $j = 0$. Tất cả đều vô hạn. Mỗi tập hữu hạn nằm trong một $B_n$ nào đó, nên một đầu là một dãy giảm các thành phần như vậy. Nếu một trong số đó là phần còn lại của răng lược thứ $m$, thì các thành phần sau cũng vậy. Điều này cho một đầu $\tau_m$ với mỗi $m \geq 0$. Nếu không, dãy là $R_0 \supseteq R_1 \supseteq \cdots$, và đây là một đầu nữa $\sigma$.

Tập $U(B_n, T_m) = \{ \tau_m \}$ mở với $m \leq n$, nên mỗi $\tau_m$ là cô lập. Tập $U(B_n, R_n)$ gồm $\sigma$ và mọi $\tau_m$ với $m > n$. Vậy $\sigma$ không cô lập, và $\tau_m \to \sigma$ khi $m \to \infty$. Không gian các đầu đồng phôi với $\{ 0 \} \cup \{ \frac1n : n \geq 1 \}$.
:::

::: solution exr:gend-prism
Lấy các phần tử sinh $(1, 0)$ và $(0, 1)$, và đặt $K_n = \{ (x, i) : |x| \leq n \}$. Không có cạnh nào nối một điểm có $x > n$ với một điểm có $x < -n$. Các điểm có $x > n$ được nối với nhau: đổi $i$ trước rồi đổi $x$. Điều tương tự đúng với $x < -n$. Vậy $X \setminus K_n$ có hai thành phần, và cả hai đều vô hạn.

Mỗi tập hữu hạn $K$ nằm trong một $K_n$ nào đó. Mỗi thành phần vô hạn của $X \setminus K$ chứa các điểm ở ngoài $K_n$, nên nó chứa một trong hai thành phần của $X \setminus K_n$. Vậy $K$ không bao giờ để lại nhiều hơn hai thành phần vô hạn. Các dãy thành phần ở ngoài $K_0, K_1, \dots$ là hai cách chọn không đổi về phía, nên có hai đầu.
:::

::: solution exr:gend-free-parts
Đồ thị này là cây $T_{2r}$. Cho $g$ có độ dài $n + 1$, và gọi $W_g$ là tập các phần tử có từ rút gọn bắt đầu bằng từ rút gọn của $g$. Mỗi phần tử có độ dài lớn hơn $n$ nằm trong đúng một $W_g$. Tập $W_g$ liên thông, vì bạn có thể bỏ chữ cái cuối của một từ dài hơn mà vẫn ở trong $W_g$. Một cạnh rời $W_g$ kết thúc tại phần tử có từ rút gọn là từ của $g$ bỏ đi chữ cái cuối, và phần tử này có độ dài $n$. Vậy các tập $W_g$ là các thành phần. Có $2r$ cách chọn chữ cái đầu và $2r - 1$ cách chọn mỗi chữ cái trong $n$ chữ cái tiếp theo. Vậy số cần tìm là $2r(2r - 1)^n$, và mọi thành phần đều vô hạn. Với $r = 2$, số đó là $4 \cdot 3^n$. Nếu ta chỉ bỏ các đỉnh có độ dài nhỏ hơn $n$ với $n \geq 1$, thì ta bỏ hình cầu $B(n - 1)$. Vậy số cần tìm là $2r(2r - 1)^{n - 1}$.
:::

::: solution exr:gend-ladder
Chọn $n$ sao cho mọi đầu mút của các cạnh của $\partial A$ có $|x| \leq n$. Các tập $\{ x > n \}$ và $\{ x < -n \}$ liên thông, nên mỗi tập nằm trong $A$ hoặc trong $A^*$. Chúng nằm ở hai phía khác nhau, vì nếu không thì có một phía hữu hạn. Mỗi thanh trong hai thanh dọc đi từ tập này đến tập kia. Vậy mỗi thanh dọc có ít nhất một cạnh trong $\partial A$, và $|\partial A| \geq 2$. Nếu còn có một bậc thang nằm trong $\partial A$, thì $|\partial A| \geq 3$. Nhưng $\{ x \geq 0 \}$ chỉ có hai cạnh biên, nên $A$ không hẹp.

Cho $A$ hẹp. Khi đó không có bậc thang nào nằm trong $\partial A$, và mỗi thanh dọc có đúng một cạnh trong $\partial A$. Sau khi thay $A$ bằng $A^*$, nếu cần, ta có $\{ x > n \} \subseteq A$. Khi đó $A$ gồm các điểm $(x, 0)$ với $x \geq n_0$ và $(x, 1)$ với $x \geq n_1$. Không có bậc thang nào rời $A$, nên $n_0 = n_1$. Các lát cắt hẹp là các tập $\{ x \geq n \}$ và các phần bù của chúng.
:::

::: solution exr:gend-finite-normal
Phép chiếu $G \to G/N$ là một tựa đẳng cự theo @prop:qiso-first. Vậy theo @thm:gend-invariant, nó cho một phép đồng phôi giữa các không gian các đầu.

Cho $n \in N$, và gọi $M$ là độ dài lớn nhất của một phần tử của $N$. Mêtric từ không thay đổi dưới phép nhân bên trái, nên ta có
$$ d(g, ng) = |g^{-1}ng| \leq M \quad \text{với mọi } g \in G , $$
vì $g^{-1}ng \in N$. Vậy ánh xạ $f(g) = ng$ có khoảng cách bị chặn đến ánh xạ đồng nhất. Trong chứng minh của @thm:gend-invariant, ta đã thấy rằng hai ánh xạ như vậy cho cùng một ánh xạ trên các đầu. Vậy $n\varepsilon = f_*(\varepsilon) = \varepsilon$ với mỗi đầu $\varepsilon$.
:::

::: solution exr:gend-no-group
Lấy đường thẳng $\mathbb{Z}$, và với mỗi $n \neq 0$ gắn một đường đi có $|n|$ cạnh vào đỉnh $n$. Ở ngoài tập hữu hạn gồm mọi điểm thuộc $-n, \dots, n$ và các đường đi của chúng có hai thành phần. Vậy đồ thị có hai đầu.

Đỉnh $n \neq 0$ của đường thẳng có bậc $3$. Đầu mút tự do của đường đi gắn vào nó có bậc $1$, và mọi đỉnh khác có bậc $2$. Một tự đẳng cấu bảo toàn các bậc và các khoảng cách. Vậy với một đỉnh bậc $1$, nó bảo toàn khoảng cách đến đỉnh bậc $3$ gần nhất. Với đầu mút tự do của đường đi tại $n$, khoảng cách này là $|n|$. Vậy các đầu mút tự do của các đường đi tại $1, 2, 3, \dots$ nằm trong các quỹ đạo khác nhau của mỗi nhóm tác động lên đồ thị.
:::

::: solution exr:gend-torsion
Nếu $G$ có hai đầu, thì theo @thm:gend-two nó chứa một phần tử cấp vô hạn. Vậy một nhóm vô hạn trong đó mỗi phần tử có cấp hữu hạn thì không có hai đầu.

Cho $G$ có hai đầu, và gọi $H$ là nhóm con gồm các phần tử cố định cả hai đầu. Nếu $H = G$, thì theo chứng minh của @thm:gend-two, các phần tử cấp hữu hạn tạo thành nhóm con $N$. Cho $H \neq G$. Chứng minh đó cho thấy mỗi $x \in G \setminus H$ thỏa mãn $x^2 \in N$, nên $x$ có cấp hữu hạn. Cho $g \in H$ là một phần tử cấp vô hạn và $x \in G \setminus H$. Khi đó $gx \notin H$, nên $gx$ và $x^{-1}$ có cấp hữu hạn. Nhưng tích $g$ của chúng thì không. Vậy các phần tử cấp hữu hạn không tạo thành một nhóm con.
:::

::: solution exr:gend-hyperbolic-plane
Cố định một điểm $0$. Mỗi tập bị chặn $K$ nằm trong một đĩa có bán kính $r$ nào đó quanh $0$. Cho $p$ và $q$ là các điểm cách $0$ các khoảng $s \geq s' > r$. Từ $q$, đi theo đường trắc địa từ $0$ qua $q$, ra xa $0$, cho đến khoảng cách $s$. Sau đó đi theo đường tròn bán kính $s$ quanh $0$ đến $p$. Đường tròn này là một đường liên tục, vì nó là ảnh của ánh xạ liên tục gán cho mỗi góc điểm cách $0$ một khoảng $s$ theo hướng đó. Toàn bộ đường này nằm ở ngoài đĩa. Vậy phần ngoài của đĩa liên thông đường. Mỗi thành phần liên thông đường không bị chặn của $\mathbb{H}^2 \setminus K$ chứa một điểm ở ngoài đĩa, nên nó chứa toàn bộ phần ngoài. Vậy chỉ có một thành phần như vậy với mỗi $K$, và $\mathbb{H}^2$ có một đầu.
:::

::: solution exr:gend-bs
Cặp $(k, d)$ là ánh xạ $u \mapsto 2^ku + d$ với $d \in \mathbb{Z}[\frac12]$. Các cạnh tại $(k, d)$ đi đến $(k \pm 1, d)$ và đến $(k, d \pm 2^k)$. Các tập $Q_n$ hữu hạn, và mỗi tập hữu hạn nằm trong một trong số đó. Ta chứng tỏ rằng phần ngoài của $Q_n$ liên thông. Khi đó mỗi thành phần vô hạn của $X \setminus K$ với $K \subseteq Q_n$ chứa toàn bộ phần ngoài, và có một đầu.

Ta gọi $d$ là *tự do* nếu $|d| > n$ hoặc $2^nd \notin \mathbb{Z}$. Nếu $d$ tự do, thì $(k, d)$ ở ngoài $Q_n$ với mỗi $k$, và ta có thể đổi $k$ tùy ý.

*Mỗi điểm ở ngoài $Q_n$ được nối với một điểm có $k = n + 1$.* Nếu $d$ tự do hoặc $k > n$, ta đổi $k$ thành $n + 1$. Trường hợp còn lại là $k < -n$. Mọi điểm với $k$ này ở ngoài $Q_n$. Ta đổi $d$ theo các bước $2^k$ cho đến khi nó lớn hơn $n$. Bây giờ nó tự do.

*Mỗi điểm $(n + 1, d)$ được nối với $(n + 1, n + 1)$.* Mọi điểm có $k = n + 1$ ở ngoài $Q_n$. Cộng $2^{n+1}$ vào $d$ cho đến khi $d > n$, để nó tự do. Chọn $j > n$ với $2^jd \in \mathbb{Z}$, và đi đến $(-j, d)$. Mọi điểm có $k = -j$ ở ngoài $Q_n$. Hiệu của $d$ và $n + 1$ là một bội của $2^{-j}$, nên ta có thể đi đến $(-j, n + 1)$. Số $n + 1$ tự do, và ta đi lên đến $(n + 1, n + 1)$.
:::

::: solution exr:gend-free-product
Ta có thể giả sử $|G_2| \geq 3$. Chọn $a \in G_1 \setminus \{ 1 \}$ và hai phần tử khác nhau $b, b' \in G_2 \setminus \{ 1 \}$. Lấy hợp của các tập phần tử sinh hữu hạn của $G_1$ và $G_2$ làm tập phần tử sinh. Mỗi phần tử của $G_1 * G_2$ có một dạng rút gọn, là một tích các phần tử không tầm thường lấy luân phiên từ $G_1$ và $G_2$. Ta gọi chúng là các âm tiết của nó.

Gọi $W$ là tập các phần tử có dạng rút gọn bắt đầu bằng một âm tiết từ $G_1$. Phép nhân từ bên phải với một phần tử sinh chỉ thay đổi, bỏ đi hoặc thêm âm tiết cuối. Vậy một cạnh rời $W$ kết thúc tại $1$. Từ đó suy ra mỗi cạnh rời $bW$ kết thúc tại $b$, và mỗi cạnh rời $b'W$ kết thúc tại $b'$. Các phần tử của $bW$ có âm tiết đầu là $b$ và có ít nhất hai âm tiết, và tương tự với $b'$. Vậy $W$, $bW$ và $b'W$ rời nhau, và chúng không chứa $1, b, b'$. Chúng vô hạn, vì $W$ chứa $a, aba, ababa, \dots$.

Đặt $K = \{ 1, b, b' \}$. Không có cạnh nào của $X \setminus K$ rời một trong ba tập này, nên mỗi tập là hợp của các thành phần của $X \setminus K$. Chỉ có hữu hạn thành phần, nên mỗi tập trong ba tập chứa một thành phần vô hạn. Vậy có ít nhất ba đầu, và theo @thm:gend-number có vô số đầu.
:::

::: solution exr:gend-normal
Chọn một tập phần tử sinh hữu hạn của $G$ chứa một tập phần tử sinh hữu hạn của $N$. Số đầu không phụ thuộc vào cách chọn này. Một lớp kề $gN$ liên thông, vì bạn có thể đi từ $gn$ đến mỗi $gn'$ bằng các phần tử sinh của $N$. Vì $N$ chuẩn tắc, ta có $gN = Ng$.

Cho $K$ là một tập đỉnh hữu hạn. Ta gọi một lớp kề là *tự do* nếu nó không gặp $K$. Có vô số lớp kề, và chỉ có hữu hạn lớp kề không tự do.

Cho $g, h \in G$, và cho $\pi$ là một đường đi từ $g$ đến $h$. Với $n \in N$, đường đi $n\pi$ đi từ $ng \in gN$ đến $nh \in hN$. Nhóm tác động tự do trên các đỉnh, nên mỗi cặp gồm một đỉnh của $\pi$ và một điểm của $K$ loại trừ không quá một $n$. Vậy $n\pi$ tránh $K$ với mọi $n \in N$, trừ hữu hạn phần tử. Ta dùng điều này hai lần.

- Cho $gN$ và $hN$ tự do. Nhóm $N$ vô hạn, nên có một $n$ sao cho $n\pi$ tránh $K$. Vậy hai lớp kề nằm trong cùng một thành phần của $X \setminus K$. Do đó mọi lớp kề tự do nằm trong một thành phần $D$.
- Cho $gN$ là một lớp kề không tự do, và cho $hN$ tự do. Khi đó mọi điểm $ng$ của $gN$, trừ hữu hạn điểm, được nối với $hN$ ở ngoài $K$. Vậy chúng nằm trong $D$.

Một thành phần của $X \setminus K$ khác $D$ không chứa điểm nào của một lớp kề tự do, và chỉ chứa hữu hạn điểm của mỗi lớp kề trong hữu hạn lớp kề còn lại. Vậy nó hữu hạn, và $D$ là thành phần vô hạn duy nhất. Điều này đúng với mỗi $K$, nên $G$ có một đầu.
:::

::: solution exr:gend-dunwoody
Trong lời giải này, ta gọi $A$ là một *lát cắt dày* nếu $\partial A$ hữu hạn và cả $A$ lẫn $A^*$ đều chứa một tia. Gọi $k$ là số cạnh nhỏ nhất trong biên của một lát cắt dày, và gọi các lát cắt dày có $k$ cạnh biên là các lát cắt *hẹp*. Ta đi qua các Mục 5.5 đến 5.7 và thay “vô hạn” bằng “chứa một tia”. Nhận xét cơ bản là như sau. Nếu $B$ có biên hữu hạn và một tập $P$ chứa một tia, thì $P \cap B$ hoặc $P \cap B^*$ chứa một tia. Thật vậy, tia này dùng mỗi cạnh của $\partial B$ không quá một lần, nên từ một điểm nào đó trở đi nó ở một phía của $B$.

*Các phía liên thông.* Cho $A$ hẹp. Khi bỏ các cạnh của $\partial A$, tập $A$ tách thành các thành phần, và mỗi thành phần có một cạnh của $\partial A$ trong biên của nó. Một tia trong $A$ nằm trong một thành phần $D$. Phần bù của $D$ chứa $A^*$, nên nó chứa một tia, và $D$ là một lát cắt dày. Nếu có một thành phần thứ hai, thì $|\partial D| < |\partial A| = k$, và điều này sai. Vậy $A$ liên thông, và $A^*$ cũng vậy.

*Hữu hạn lát cắt.* Chứng minh của @lem:gend-finitely-many chỉ dùng việc đồ thị liên thông. Vậy mỗi cạnh nằm trong biên của chỉ hữu hạn lát cắt hẹp.

*Các góc.* Phần 1 của @lem:gend-corners đúng với mọi tập có biên hữu hạn. Cho $A$ và $B$ hẹp. Ta dùng nhận xét cơ bản với $P = A$ và $P = A^*$, rồi đổi vai trò của $A$ và $B$. Khi đó một góc không chứa tia nào có hai góc kề với nó chứa một tia. Hai góc này đối nhau. Vậy luôn có một cặp góc đối nhau đều chứa một tia. Cho $C$ và $D$ là một cặp như vậy. Khi đó $C^* \supseteq D$ và $D^* \supseteq C$, nên cả hai là lát cắt dày. Theo phần 1, biên của chúng có tổng cộng không quá $2k$ cạnh, nên cả hai đều hẹp.

*Các lần cắt nhau.* Gọi $m(A)$ là số các lát cắt hẹp cắt nhau với $A$. Có một tập hữu hạn liên thông $K$ chứa các đầu mút của các cạnh của $\partial A$. Như trong @thm:gend-nested, mỗi lát cắt hẹp cắt nhau với $A$ có một cạnh biên giữa hai đỉnh của $K$. Có hữu hạn cạnh như vậy, nên $m(A)$ hữu hạn. Phép so sánh số lần cắt nhau trong phần 2 chỉ dùng việc mọi lát cắt, cùng với $C$ và $D$, khác rỗng. Vậy @eq:gend-crossings đúng, và hai lát cắt hẹp bất kỳ có $m(A)$ nhỏ nhất thì lồng nhau. Nếu $A$ là một trong số đó và $g$ là một tự đẳng cấu, thì $gA$ cũng vậy. Do đó $A$ lồng nhau với mỗi $gA$.

*Cây.* Gọi $\mathcal{E}$ là tập mọi $gA$ và $gA^*$ với các tự đẳng cấu $g$ của $X$. Các lát cắt này đôi một lồng nhau. Nếu $C \subseteq E \subseteq D$ trong $\mathcal{E}$, thì một đường đi từ $C$ đến $D^*$ chứa một cạnh của $\partial E$. Vậy chỉ có hữu hạn $E$ như vậy với $C$ và $D$ cho trước. Do đó $\mathcal{E}$ có ba tính chất của Mục 5.7. Chứng minh của @prop:gend-structure-tree chỉ dùng các tính chất này và việc các phần tử của $\mathcal{E}$ cùng các phần bù của chúng khác rỗng. Vậy $T(\mathcal{E})$ là một cây. Các tự đẳng cấu tác động lên nó bởi $g[C] = [gC]$, và các cạnh tạo thành một quỹ đạo.
:::

::: solution exr:gend-extra-generator
Chương trình `Cuts` của Mục 5.8 không tìm thấy tập nào có một hoặc hai cạnh biên qua các cạnh tại $1$. Với ba cạnh, ta không phân biệt một tập với phần bù của nó. Khi đó chương trình tìm thấy một tập qua các cạnh từ $1$ đến $c$ và đến $cu$, và một tập qua cạnh từ $1$ đến $u^{-1}c$. Nó không tìm thấy tập nào qua các cạnh từ $1$ đến $u$ và đến $u^{-1}$. Tập thứ nhất có các cạnh biên $\{ 1, c \}$, $\{ 1, cu \}$ và $\{ u, c \}$.

Bây giờ là chứng minh cho đồ thị vô hạn $X$. *Tam giác* tại $g$ là $\{ g, gu, gu^{-1} \}$. Mỗi đỉnh $g$ cho hai tam giác kề nhau, là tam giác tại $g$ và tam giác tại $gc$. Có ba cạnh nối chúng: từ $g$ đến $gc$, từ $g$ đến $gcu$, và từ $gu$ đến $gc$. Cạnh cuối cùng thuộc về phần tử sinh $cu$, vì $gc \cdot cu = gu$. Với $gc$ thay cho $g$, đây là cùng ba cạnh đó. Không có cạnh nào khác giữa các tam giác khác nhau. Các tam giác cùng với các cặp tam giác kề nhau này tạo thành cây $T_3$, như với các phần tử sinh $c$ và $u$.

Cho $A$ là một lát cắt của $X$.

- *Không có tam giác nào có điểm ở cả hai phía.* Khi đó $A$ là hợp của các tam giác, và có hai tam giác kề nhau nằm ở hai phía khác nhau. Cả ba cạnh giữa chúng nằm trong $\partial A$. Vậy $|\partial A| \geq 3$. Nếu có dấu bằng, thì chỉ có một cặp tam giác kề nhau nằm ở hai phía khác nhau. Vậy $A$ là một trong hai phía của chỗ này trên cây.
- *Có một tam giác có điểm ở cả hai phía.* Khi đó hai cạnh của nó nằm trong $\partial A$. Một trong các điểm của nó, gọi là $v$, ở một phía, còn hai điểm kia ở phía kia. Đường đi từ $v$ qua $vc$ đến $vu$ và đường đi từ $vu^{-1}$ qua $vu^{-1}c$ đến $v$ nối $v$ với hai điểm kia. Chúng không có cạnh chung và không dùng cạnh nào của tam giác, nên mỗi đường đi chứa một cạnh của $\partial A$. Vậy $|\partial A| \geq 4$.

Vậy $k = 3$, và các lát cắt hẹp là các phía của các chỗ giữa hai tam giác kề nhau. Đây chính là các tập đã là lát cắt hẹp với các phần tử sinh $c$ và $u$, mặc dù bây giờ $k$ là $3$ chứ không phải $1$. Chúng lồng nhau, và cây cấu trúc không thay đổi.
:::

::: solution exr:gend-lean-corners
Mathlib có tập các cặp đỉnh kề nhau $(x, y)$ với $x \in A$ và $y \in B$ dưới tên `G.interedges A B`. Vậy $|\partial A|$ là số phần tử của `G.interedges A Aᶜ`. Định lý thứ nhất viết nó thành một tổng trên mọi cặp đỉnh với các số hạng $0$ và $1$. Khi đó chỉ cần so sánh các số hạng với từng cặp, và đây là một danh sách gồm $32$ trường hợp.

```lean
open Finset

theorem card_boundary {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (A : Finset V) :
    #(G.interedges A Aᶜ) = ∑ p : V × V,
      if p.1 ∈ A ∧ p.2 ∉ A ∧ G.Adj p.1 p.2 then 1 else 0 := by
  rw [← card_filter]
  congr 1
  ext p
  simp [SimpleGraph.mem_interedges_iff]

theorem card_boundary_corners {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (A B : Finset V) :
    #(G.interedges (A ∩ B) (A ∩ B)ᶜ) + #(G.interedges (A ∪ B) (A ∪ B)ᶜ)
      ≤ #(G.interedges A Aᶜ) + #(G.interedges B Bᶜ) := by
  simp only [card_boundary, ← sum_add_distrib]
  refine sum_le_sum fun p _ => ?_
  by_cases h₁ : p.1 ∈ A <;> by_cases h₂ : p.1 ∈ B <;>
    by_cases h₃ : p.2 ∈ A <;> by_cases h₄ : p.2 ∈ B <;>
    by_cases h₅ : G.Adj p.1 p.2 <;> simp [h₁, h₂, h₃, h₄, h₅]
```
:::
