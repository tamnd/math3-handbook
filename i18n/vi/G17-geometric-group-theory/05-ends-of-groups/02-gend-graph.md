---
title: "Các đầu của một đồ thị"
source: content/G17-geometric-group-theory/05-ends-of-groups/02-gend-graph.md
source_hash: "ef507b2b"
translator: agent
reviewed_by: ""
---

Cho $X$ là một đồ thị hữu hạn địa phương và $K$ là một tập hữu hạn khác rỗng gồm các đỉnh của nó. Mỗi thành phần liên thông của $X \setminus K$ chứa một đỉnh kề với một đỉnh của $K$, vì $X$ liên thông. Chỉ có hữu hạn đỉnh kề như vậy. Vậy $X \setminus K$ chỉ có hữu hạn thành phần, và nếu $X$ vô hạn thì ít nhất một trong các thành phần là vô hạn.

::: definition def:gend-ends (Đầu của một đồ thị)
Cho $X$ là một đồ thị hữu hạn địa phương. Một *đầu* của $X$ là một ánh xạ $\varepsilon$ gán cho mỗi tập hữu hạn $K \subseteq V$ một thành phần vô hạn $\varepsilon(K)$ của $X \setminus K$, sao cho $\varepsilon(K') \subseteq \varepsilon(K)$ mỗi khi $K \subseteq K'$. **Các đầu của một đồ thị** $X$ tạo thành tập $\operatorname{Ends}(X)$. Với một tập hữu hạn $K$ và một thành phần vô hạn $C$ của $X \setminus K$, ta đặt
$$ U(K, C) = \{ \varepsilon \in \operatorname{Ends}(X) : \varepsilon(K) = C \} . $$
Một tập các đầu là *mở* nếu nó là hợp của các tập $U(K, C)$.
:::

Một tia là một đường đi vô hạn $x_0, x_1, x_2, \dots$ không có đỉnh nào lặp lại. Tia rời mỗi tập hữu hạn $K$ mãi mãi, nên từ một điểm nào đó trở đi nó ở trong một thành phần của $X \setminus K$. Vậy mỗi tia cho một đầu. Các đầu của $T_4$ là các từ rút gọn vô hạn theo các chữ cái $a^{\pm1}, b^{\pm1}$.

::: proposition prop:gend-topology (Không gian các đầu)
Cho $X$ là một đồ thị hữu hạn địa phương.

1. Với mỗi tập hữu hạn $K$ và mỗi thành phần vô hạn $C$ của $X \setminus K$, có một đầu $\varepsilon$ với $\varepsilon(K) = C$. Vậy $\operatorname{Ends}(X)$ rỗng khi và chỉ khi $X$ hữu hạn.
2. Các tập mở tạo thành một tôpô, và $\operatorname{Ends}(X)$ là compact, khả mêtric và hoàn toàn không liên thông.
:::

::: proof
Chọn một đỉnh $x_0$, gọi $B_n$ là tập các đỉnh cách $x_0$ không quá $n$, và gọi $\mathcal{C}_n$ là tập các thành phần vô hạn của $X \setminus B_n$. Tập $B_n$ hữu hạn vì $X$ hữu hạn địa phương, nên $\mathcal{C}_n$ hữu hạn.

*Xem các đầu như các dãy.* Một đầu $\varepsilon$ cho dãy $C_0 \supseteq C_1 \supseteq \cdots$ với $C_n = \varepsilon(B_n) \in \mathcal{C}_n$. Ngược lại, cho trước một dãy như vậy. Với một tập hữu hạn $K$, chọn $n$ với $K \subseteq B_n$, và gọi $\varepsilon(K)$ là thành phần của $X \setminus K$ chứa $C_n$. Một số $n$ lớn hơn cho cùng một thành phần, vì $C_{n+1} \subseteq C_n$. Vậy $\varepsilon$ được định nghĩa tốt. Nếu $K \subseteq K' \subseteq B_n$, thì $\varepsilon(K')$ và $\varepsilon(K)$ đều chứa $C_n$, nên $\varepsilon(K') \subseteq \varepsilon(K)$. Đây là đầu duy nhất có dãy này. Vậy các đầu chính là các dãy $C_0 \supseteq C_1 \supseteq \cdots$ với $C_n \in \mathcal{C}_n$.

*Phần 1.* Cho $C$ là một thành phần vô hạn của $X \setminus K$, và cho $K \subseteq B_n$. Tập vô hạn $C \setminus B_n$ là hợp của các thành phần của $X \setminus B_n$. Chỉ có hữu hạn thành phần, nên $C$ chứa một $C_n \in \mathcal{C}_n$ nào đó. Tương tự, $C_n$ chứa một $C_{n+1} \in \mathcal{C}_{n+1}$ nào đó, và cứ như vậy. Với $k < n$, gọi $C_k$ là thành phần của $X \setminus B_k$ chứa $C_n$. Dãy này là một đầu $\varepsilon$ với $\varepsilon(K) = C$. Với $X$ vô hạn, lấy $K = \emptyset$ và $C = V$. Nếu $X$ hữu hạn, thì $X \setminus \emptyset$ không có thành phần vô hạn nào, nên không có đầu nào.

*Phần 2.* Với hai đầu khác nhau $\varepsilon, \eta$, đặt $\delta(\varepsilon, \eta) = 2^{-n}$ với $n$ nhỏ nhất sao cho $\varepsilon(B_n) \neq \eta(B_n)$, và đặt $\delta(\varepsilon, \varepsilon) = 0$. Nếu $\varepsilon, \eta$ trùng nhau cho đến $n$, và $\eta, \zeta$ cũng vậy, thì $\varepsilon, \zeta$ cũng thế. Vậy $\delta(\varepsilon, \zeta) \leq \max(\delta(\varepsilon, \eta), \delta(\eta, \zeta))$, và $\delta$ là một mêtric. Các hình cầu của nó là các tập $U(B_n, C)$ với $C \in \mathcal{C}_n$ và toàn bộ không gian. Với $K \subseteq B_n$, tập $U(K, C)$ là hợp của các tập $U(B_n, C')$ với $C' \in \mathcal{C}_n$ và $C' \subseteq C$. Vậy các tập mở chính là các tập mở của mêtric $\delta$.

Cho $\varepsilon_1, \varepsilon_2, \dots$ là một dãy các đầu. Tập $\mathcal{C}_0$ hữu hạn, nên vô số $\varepsilon_j$ có cùng một giá trị $C_0$ tại $B_0$. Trong số này, vô số đầu có cùng một giá trị $C_1$ tại $B_1$, và cứ như vậy. Dãy $C_0 \supseteq C_1 \supseteq \cdots$ là một đầu, và một dãy con hội tụ đến nó. Vậy không gian là compact. Với $n$ cố định, các tập mở $U(B_n, C)$ với $C \in \mathcal{C}_n$ rời nhau và phủ không gian, nên mỗi tập đó cũng đóng. Hai đầu khác nhau nằm trong hai tập khác nhau loại này với một $n$ nào đó. Vậy không có tập liên thông nào chứa hai đầu.
:::

Tính hữu hạn địa phương là cần thiết. Một hình sao có vô số lá thì vô hạn, nhưng khi bỏ tâm thì nó chỉ còn các thành phần hữu hạn, và nó không có đầu nào.

Một $B_n$ đủ lớn tách $m$ đầu cho trước. Từ điều này và phần 1, ta thấy $X$ có ít nhất $m$ đầu khi và chỉ khi một tập hữu hạn $K$ nào đó để lại ít nhất $m$ thành phần vô hạn.

## Tựa đẳng cự

Một tựa đẳng cự không nhất thiết đưa một thành phần vào một thành phần. Nhưng nó chỉ đưa hai đầu mút của một cạnh ra cách nhau một khoảng bị chặn. Vậy chỉ cần bỏ đi một tập lớn hơn một chút.

::: theorem thm:gend-invariant (Tựa đẳng cự bảo toàn các đầu)
Cho $X$ và $Y$ là các đồ thị hữu hạn địa phương với các tập đỉnh $V$ và $W$, và cho $f \colon V \to W$ là một tựa đẳng cự. Khi đó có đúng một ánh xạ $f_* \colon \operatorname{Ends}(X) \to \operatorname{Ends}(Y)$ có tính chất sau: với mỗi đầu $\varepsilon$ của $X$ và mỗi tập hữu hạn $K \subseteq W$, có một tập hữu hạn $K' \subseteq V$ với
$$ f(\varepsilon(K')) \subseteq f_*(\varepsilon)(K) . $$ {#eq:gend-induced}
Ánh xạ $f_*$ là một phép đồng phôi.
:::

::: proof
Cho $(L, C)$ là các hằng số của $f$, và cho $M \geq L + C$. Với một tập hữu hạn $K \subseteq W$, gọi $K^+$ là tập các điểm của $W$ cách $K$ không quá $M$, và đặt $K' = f^{-1}(K^+)$. Tập $K^+$ hữu hạn. Hai điểm của $V$ có cùng ảnh thì cách nhau không quá $LC$, nên mỗi điểm chỉ có hữu hạn nghịch ảnh, và $K'$ hữu hạn.

*Một thành phần đi vào một thành phần.* Cho $x, y \in V \setminus K'$ là hai đỉnh kề nhau. Khi đó $d(f(x), f(y)) \leq L + C \leq M$, và $f(x) \notin K^+$. Vậy mỗi đỉnh của một đường đi ngắn nhất từ $f(x)$ đến $f(y)$ cách $f(x)$ không quá $M$, và nó không nằm trong $K$. Do đó $f(x)$ và $f(y)$ nằm trong cùng một thành phần của $Y \setminus K$. Đi từng bước dọc theo các đường đi, ta thấy $f$ đưa mỗi thành phần $D$ của $X \setminus K'$ vào một thành phần của $Y \setminus K$. Nếu $D$ vô hạn thì $f(D)$ vô hạn, nên thành phần này vô hạn.

*Ánh xạ.* Gọi $f_*(\varepsilon)(K)$ là thành phần của $Y \setminus K$ chứa $f(\varepsilon(K'))$. Theo @eq:gend-induced không có cách chọn nào khác: nếu $K''$ là một tập hữu hạn khác có tính chất này, thì tập $\varepsilon(K' \cup K'')$ khác rỗng, nằm trong $\varepsilon(K')$ và trong $\varepsilon(K'')$. Vậy cả hai cách chọn cho cùng một thành phần. Nếu $K_1 \subseteq K_2$, lấy một tập hữu hạn $K''$ dùng được cho cả hai. Khi đó các thành phần $f_*(\varepsilon)(K_1)$ và $f_*(\varepsilon)(K_2)$ có chung một điểm của $f(\varepsilon(K''))$, nên thành phần thứ hai nằm trong thành phần thứ nhất. Vậy $f_*(\varepsilon)$ là một đầu. Mọi đầu $\varepsilon$ có cùng giá trị $\varepsilon(K')$ thì có cùng giá trị $f_*(\varepsilon)(K)$. Vậy nghịch ảnh của $U(K, C)$ là hợp của các tập $U(K', D)$, và $f_*$ liên tục.

*Ánh xạ ngược.* Giả sử $\tilde f \colon V \to W$ là một tựa đẳng cự sao cho $d(f(x), \tilde f(x)) \leq M$ với mọi $x$. Với $x \notin K'$, một đường đi ngắn nhất từ $f(x)$ đến $\tilde f(x)$ tránh $K$. Vậy cả hai ánh xạ đưa $\varepsilon(K')$ vào cùng một thành phần, và $\tilde f_* = f_*$. Nếu $g \colon W \to Z$ là một tựa đẳng cự khác, vào tập đỉnh của một đồ thị hữu hạn địa phương, thì @eq:gend-induced cho $f$ và cho $g$ cho ta $g(f(\varepsilon(K''))) \subseteq g_*(f_*(\varepsilon))(K)$ với một $K''$ thích hợp. Vậy $(g \circ f)_* = g_* \circ f_*$. Bây giờ cho $g \colon W \to V$ là một tựa nghịch đảo của $f$ (@prop:qiso-inverse). Các ánh xạ $g \circ f$ và $f \circ g$ có khoảng cách bị chặn đến các ánh xạ đồng nhất, nên $g_* \circ f_*$ và $f_* \circ g_*$ là các ánh xạ đồng nhất.
:::

::: definition def:gend-group (Các đầu của một nhóm)
Cho $G$ là một nhóm hữu hạn sinh. **Các đầu của một nhóm** $G$ là các đầu của đồ thị Cayley của nó với một tập phần tử sinh hữu hạn $S$. Ta viết $\operatorname{Ends}(G)$ cho không gian này.
:::

Với một tập phần tử sinh hữu hạn khác, ánh xạ đồng nhất của $G$ là một tựa đẳng cự (@prop:qiso-first). Vậy nó cho một phép đồng phôi giữa hai không gian, và số đầu chỉ phụ thuộc vào $G$. Theo @thm:gend-invariant, số này là một bất biến tựa đẳng cự (@def:qiso-invariant). Đặc biệt, $G$, các nhóm con chỉ số hữu hạn của nó và các thương của nó theo các nhóm con chuẩn tắc hữu hạn có cùng số đầu.

Nhóm tác động lên các đầu của nó. Một phần tử $g$ đưa các thành phần của $X \setminus K$ đến các thành phần của $X \setminus gK$, và
$$ (g\varepsilon)(K) = g \, \varepsilon(g^{-1}K) $$ {#eq:gend-action}
xác định một đầu $g\varepsilon$. Đây là ánh xạ $f_*$ với $f(x) = gx$.

## Không gian trắc địa

Định nghĩa trên cũng dùng được cho một không gian trắc địa riêng $P$. Một đầu của $P$ gán cho mỗi tập bị chặn $K \subseteq P$ một thành phần liên thông đường không bị chặn của $P \setminus K$, với cùng điều kiện khi $K \subseteq K'$. Các tập $U(K, C)$ được định nghĩa như trước.

::: proposition prop:gend-space (Các đầu của một không gian trắc địa)
Cho $P$ là một không gian trắc địa riêng, tựa đẳng cự với một đồ thị hữu hạn địa phương $X$. Khi đó $\operatorname{Ends}(P)$ và $\operatorname{Ends}(X)$ đồng phôi với nhau. Nếu một nhóm $G$ tác động hình học lên $P$, thì $\operatorname{Ends}(G)$ và $\operatorname{Ends}(P)$ đồng phôi với nhau.
:::

::: proof
Ta lặp lại chứng minh của @thm:gend-invariant và thay “hữu hạn” bằng “bị chặn”. Trong một đồ thị hữu hạn địa phương, các tập đỉnh bị chặn chính là các tập đỉnh hữu hạn. Tập $f^{-1}(K^+)$ bị chặn, vì $d(x, y) \leq L \, d(f(x), f(y)) + LC$, và $f$ đưa các tập không bị chặn đến các tập không bị chặn. Nếu $x$ và $y$ nằm trong một thành phần liên thông đường của $P \setminus K'$, thì đường giữa chúng chứa các điểm $x = x_0, x_1, \dots, x_k = y$, trong đó mỗi điểm cách điểm tiếp theo không quá $1$. Giữa ảnh của hai điểm liên tiếp, ta lấy một đường trắc địa, hoặc một đường đi ngắn nhất của đồ thị. Nó có độ dài không quá $L + C$ và bắt đầu ở ngoài $K^+$, nên nó tránh $K$. Phần còn lại của chứng minh không thay đổi. Câu cuối cùng suy ra từ @thm:qiso-svarc-milnor.
:::

Vậy $\mathbb{Z}$ có hai đầu của đường thẳng $\mathbb{R}$. Với $n \geq 2$, phần ngoài của một hình cầu trong $\mathbb{R}^n$ là liên thông, nên $\mathbb{Z}^n$ có một đầu. Mặt phẳng hyperbolic cũng có một đầu (@exr:gend-hyperbolic-plane). Vậy theo @thm:qiso-octagon, nhóm $\pi_1(M_g)$ của một mặt đóng có giống $g \geq 2$ có một đầu.

::: check chk:gend-graph
1. Bước nào trong chứng minh của @prop:gend-topology không còn đúng với một hình sao có vô số lá?
2. Hãy nêu một ánh xạ $f$ từ đường thẳng $\mathbb{Z}$ đến chính nó, là một tựa đẳng cự và không đưa hai đỉnh kề nhau nào đến hai đỉnh kề nhau. Ánh xạ $f_*$ là gì?
:::
