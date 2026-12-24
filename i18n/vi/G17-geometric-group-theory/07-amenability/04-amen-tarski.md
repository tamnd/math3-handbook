---
title: "Định lý Tarski về hai khả năng"
source: content/G17-geometric-group-theory/07-amenability/04-amen-tarski.md
source_hash: "6db7badf"
translator: agent
reviewed_by: ""
---

Nếu một nhóm không có độ đo bất biến, thì phải có một điều gì đó ngăn cản nó. Tarski chứng minh rằng chỉ có một trở ngại, một phân tích nghịch lý. Ta đi đến phân tích này qua các đồng xu của Mục 7.1.

## Một bổ đề hôn nhân

Cho $X$ và $Y$ là các tập, và cho mỗi $x \in X$ có một tập $N(x) \subseteq Y$ các láng giềng. Với $K \subseteq X$, gọi $N(K)$ là hợp của các tập $N(x)$ với $x \in K$. Nếu mỗi $x$ muốn có hai láng giềng cho riêng mình, thì $|N(K)| \geq 2|K|$ là điều kiện cần với mỗi tập hữu hạn $K$. Bổ đề nói rằng đó cũng là điều kiện đủ, như trong @fig:amen-marriage.

::: lemma lem:amen-marriage (Hai bạn ghép cho mỗi phần tử)
Giả sử mọi tập $N(x)$ đều hữu hạn, và giả sử $|N(K)| \geq 2|K|$ với mỗi tập hữu hạn $K \subseteq X$. Khi đó có các đơn ánh $\alpha, \beta \colon X \to Y$ có ảnh rời nhau sao cho $\alpha(x), \beta(x) \in N(x)$ với mọi $x$.
:::

::: figure fig:amen-marriage {fig=g17-amen-marriage width=0.8}
Bổ đề cho một tập hữu hạn. Mỗi điểm trong bốn điểm ở trên có một tập hữu hạn các láng giềng ở dưới. Các điểm $x_1, x_2, x_3$ có tổng cộng bảy láng giềng, tức là ít nhất $6$. Các đường đậm cho mỗi điểm hai bạn ghép, và không điểm nào ở dưới được dùng hai lần.
:::

::: proof
*Một bạn ghép.* Trước hết ta chứng minh: nếu $|N(K)| \geq |K|$ với mỗi tập hữu hạn $K \subseteq X$, thì có một đơn ánh $\alpha$ với $\alpha(x) \in N(x)$. Với $X$ hữu hạn, đây là một định lý của Hall, và ta chứng minh nó bằng quy nạp theo $|X|$. Trường hợp $|X| \leq 1$ là rõ ràng.

Trước hết giả sử $|N(K)| > |K|$ với mỗi tập khác rỗng $K \neq X$. Chọn một $x \in X$ bất kỳ và $\alpha(x) \in N(x)$, rồi bỏ $\alpha(x)$ khỏi mọi tập láng giềng khác. Điều kiện vẫn đúng với $X \setminus \{ x \}$, và ta dùng giả thiết quy nạp.

Nếu không, có một tập khác rỗng $K \neq X$ với $|N(K)| = |K|$. Theo giả thiết quy nạp, $K$ có một ánh xạ $\alpha$ vào $N(K)$. Với $L \subseteq X \setminus K$ ta có
$$ |N(L) \setminus N(K)| = |N(L \cup K)| - |N(K)| \geq |L| + |K| - |K| = |L| . $$
Vậy $X \setminus K$ với các tập $N(x) \setminus N(K)$ thỏa mãn điều kiện, và theo giả thiết quy nạp, nó có một ánh xạ vào $Y \setminus N(K)$. Hai ánh xạ này hợp lại thành một đơn ánh.

*Các tập vô hạn.* Tích $\Pi$ của các không gian rời rạc hữu hạn $N(x)$ là compact (@thm:tych-tychonoff). Các điểm của nó là các ánh xạ $\alpha$ với $\alpha(x) \in N(x)$. Với $K \subseteq X$ hữu hạn, các ánh xạ đơn ánh trên $K$ tạo thành một tập đóng $\Pi_K$. Tập này khác rỗng theo trường hợp hữu hạn. Vì $\Pi_{K \cup L} \subseteq \Pi_K \cap \Pi_L$, hữu hạn tập trong số này luôn có một điểm chung. Vậy tất cả các tập này có một điểm chung, và điểm đó là một đơn ánh trên $X$.

*Hai bạn ghép.* Dùng phần thứ nhất cho $X \times \{ 1, 2 \}$ với $N(x, i) = N(x)$. Một tập hữu hạn $K'$ gồm các cặp như vậy nằm trên một tập $K \subseteq X$ với $|K'| \leq 2|K| \leq |N(K)| = |N(K')|$. Đơn ánh cho các cặp cho ta $\alpha$ và $\beta$.
:::

## Hai đồng xu cho mỗi phần tử

::: theorem thm:amen-two-to-one (Chuyển các đồng xu)
Cho $G$ là một nhóm hữu hạn sinh với mêtric từ của $S$. Khi đó $G$ không amenable khi và chỉ khi có một số $k$ và một ánh xạ $\varphi \colon G \to G$ nhận mỗi giá trị ít nhất hai lần sao cho $d(y, \varphi(y)) \leq k$ với mọi $y$.
:::

::: proof
*Nhóm không amenable thì có một ánh xạ.* Cho $h = h(G, S) > 0$. Theo @lem:amen-thick, mỗi tập hữu hạn khác rỗng $F$ có $|N_1(F)| \geq (1 + h/|S|) |F|$. Ta dùng điều này cho $F$, $N_1(F)$, $N_2(F)$ và cứ thế tiếp tục, và ta được $|N_k(F)| \geq (1 + h/|S|)^k |F|$. Chọn $k$ với $(1 + h/|S|)^k \geq 2$. Tập các điểm ở khoảng cách không quá $k$ từ $x$ là hữu hạn, và ta lấy nó làm $N(x)$. Khi đó $N(F) = N_k(F)$ có ít nhất $2|F|$ điểm với mỗi tập hữu hạn khác rỗng $F$. Cho $\alpha$ và $\beta$ là các ánh xạ của @lem:amen-marriage với $X = Y = G$. Đặt $\varphi(\alpha(x)) = \varphi(\beta(x)) = x$, và $\varphi(y) = y$ với mọi điểm $y$ không thuộc ảnh nào trong hai ảnh.

*Một ánh xạ cho một biên.* Cho $\varphi$ như trong định lý, và cho $F$ hữu hạn và khác rỗng. Tập $\varphi^{-1}(F)$ có ít nhất $2|F|$ điểm, và nó nằm trong $N_k(F)$. Vậy $|N_k(F) \setminus F| \geq |F|$, và @lem:amen-thick cho $|\partial F| \geq |F| / b(k)$. Do đó $h(G, S) \geq 1/b(k) > 0$.
:::

::: example ex:amen-two-to-one (Nhóm tự do)
Trong $F_2$, đặt $\varphi(1) = 1$, và cho $\varphi(y)$ là từ rút gọn $y$ bỏ đi chữ cái cuối. Mỗi điểm di chuyển một khoảng không quá $1$. Một từ $x \neq 1$ là giá trị tại ba từ dài hơn $xs$, và $1$ là giá trị tại năm từ. Trong @fig:amen-two-to-one, hai mũi tên vào mỗi đỉnh được đánh dấu. Vậy $F_2$ không amenable, và chứng minh cho $h \geq 1/b(1) = \frac15$. Giá trị đúng là $2$.
:::

::: figure fig:amen-two-to-one {fig=g17-amen-two-to-one width=0.8}
Ánh xạ bỏ chữ cái cuối. Một mũi tên đi từ $y$ đến $\varphi(y)$. Hai mũi tên vào mỗi đỉnh được vẽ đậm, và chừng đó là đủ cho định lý.
:::

## Các nhóm nghịch lý

::: definition def:amen-paradoxical (Nhóm nghịch lý)
Một **nhóm nghịch lý** là một nhóm $G$ có các tập con đôi một rời nhau $A_1, \dots, A_m, B_1, \dots, B_n$ và các phần tử $g_1, \dots, g_m, h_1, \dots, h_n$ sao cho
$$ G = g_1A_1 \cup \dots \cup g_mA_m = h_1B_1 \cup \dots \cup h_nB_n . $$ {#eq:amen-paradox}
Các tập $A_i$ và $B_j$ là các *mảnh*, và có $m + n$ mảnh.
:::

Đây là @def:riem-paradoxical cho tác động của $G$ lên chính nó từ bên trái. Các mảnh không nhất thiết phủ $G$, và các mảnh sau khi di chuyển có thể chồng lên nhau.

::: example ex:amen-pieces (Bốn mảnh)
Với một chữ cái $s$, gọi $W(s)$ là tập các từ rút gọn trong $F_2$ bắt đầu bằng $s$. Bốn tập $W(a)$, $W(a^{-1})$, $W(b)$ và $W(b^{-1})$ rời nhau. Một từ rút gọn $w$ không bắt đầu bằng $a$ là $a \cdot a^{-1}w$, và $a^{-1}w$ là từ rút gọn. Vậy
$$ F_2 = W(a) \cup a \, W(a^{-1}) = W(b) \cup b \, W(b^{-1}) , $$
và $F_2$ là nhóm nghịch lý với bốn mảnh (@fig:amen-pieces). Từ $1$ không thuộc mảnh nào.
:::

::: figure fig:amen-pieces {fig=g17-amen-pieces width=1.0}
Bốn mảnh của $F_2$. Bên trái, bốn tập $W(s)$ là bốn nhánh của cây. Bên phải, hai nhánh nằm ngang phủ cả nhóm sau khi $a$ di chuyển $W(a^{-1})$: nhánh đã di chuyển gồm tất cả các từ không bắt đầu bằng $a$.
:::

::: theorem thm:amen-tarski (Tarski)
Một nhóm không amenable khi và chỉ khi nó là nhóm nghịch lý.
:::

::: proof
*Một nhóm nghịch lý không amenable.* Giả sử @eq:amen-paradox đúng và $\mu$ là một độ đo bất biến. Khi đó $1 = \mu(G) \leq \sum \mu(g_iA_i) = \sum \mu(A_i)$, và tương tự $1 \leq \sum \mu(B_j)$. Các mảnh rời nhau, nên $2 \leq \sum \mu(A_i) + \sum \mu(B_j) \leq \mu(G) = 1$. Đây là một mâu thuẫn.

*Các nhóm hữu hạn sinh.* Cho $G$ hữu hạn sinh và không amenable, và cho $\varphi$ và $k$ như trong @thm:amen-two-to-one. Với mỗi $x$, chọn hai điểm khác nhau $\alpha(x)$ và $\beta(x)$ với $\varphi(\alpha(x)) = \varphi(\beta(x)) = x$. Khi đó $\alpha(x) = xw$ với $w \in B(k)$. Nhân tử $w$ đứng ở bên phải, còn các mảnh phải được di chuyển từ bên trái. Vì vậy ta lấy nghịch đảo. Với $w \in B(k)$, đặt
$$ A_w = \{ \alpha(x)^{-1} : x \in G, \ \alpha(x) = xw \} , \qquad B_w = \{ \beta(x)^{-1} : x \in G, \ \beta(x) = xw \} . $$
Ánh xạ $\varphi$ cho lại $x$ từ $\alpha(x)$ hoặc từ $\beta(x)$. Vậy $\alpha$ và $\beta$ là đơn ánh. Đẳng thức $\alpha(x) = \beta(x')$ sẽ cho $x = x'$, và điều này bị loại trừ. Do đó tất cả các tập này rời nhau. Từ $\alpha(x)^{-1} = w^{-1}x^{-1}$ ta được $wA_w = \{ x^{-1} : \alpha(x) = xw \}$. Mỗi $x$ ứng với một $w$, nên các tập $wA_w$ với $w \in B(k)$ phủ $G$. Điều tương tự đúng cho các tập $wB_w$.

*Mọi nhóm.* Cho $G$ không amenable. Theo @prop:amen-local, nó có một nhóm con hữu hạn sinh $H$ không amenable. Vậy $H$ là nhóm nghịch lý, với các mảnh $A_i, B_j \subseteq H$. Chọn một tập $R$ có đúng một phần tử trong mỗi lớp kề $Hx$. Khi đó mỗi phần tử của $G$ là $yr$ với $y \in H$ và $r \in R$ duy nhất. Vậy các tập $A_iR$ và $B_jR$ rời nhau. Các tập $g_iA_iR$ phủ $HR = G$, và các tập $h_jB_jR$ cũng vậy.
:::

Vậy với mỗi nhóm, có đúng một trong hai điều: một độ đo mà mọi phần tử bảo toàn, hoặc một tập hữu hạn các mảnh làm thành hai nhóm từ một nhóm. Trong @prop:riem-paradox-no-measure, ta đã thấy rằng hai điều này loại trừ nhau. Phần mới là không có gì nằm giữa chúng.

::: check chk:amen-tarski
1. Cho $\varphi$ là một ánh xạ trên $\mathbb{Z}$ với $|\varphi(y) - y| \leq k$. Chứng tỏ một cách trực tiếp rằng có một giá trị được nhận không quá một lần.
2. Trong bổ đề, cho $X = \{ 1, 2, 3, \dots \}$, cho $N(1) = Y$ vô hạn, và cho các tập $N(x)$ với $x \geq 2$ là các cặp rời nhau phủ $Y$. Giả thiết nào không được thỏa mãn? Kết luận có đúng không?
3. Với một ánh xạ có cận $k$, chứng minh của @thm:amen-tarski cho nhiều nhất bao nhiêu mảnh?
:::
