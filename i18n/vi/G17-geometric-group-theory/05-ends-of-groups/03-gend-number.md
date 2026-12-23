---
title: "Có bao nhiêu đầu?"
source: content/G17-geometric-group-theory/05-ends-of-groups/03-gend-number.md
source_hash: "661fc219"
translator: agent
reviewed_by: ""
---

Một nhóm hữu hạn không có đầu nào, $\mathbb{Z}^2$ có một đầu, $\mathbb{Z}$ có hai đầu và $F_2$ có vô số đầu. Danh sách này đã đầy đủ. Lý do là một nhóm có thể đưa một tập hữu hạn đến bất kỳ nơi nào của đồ thị Cayley của nó.

::: lemma lem:gend-translates (Các bản tịnh tiến ở xa)
Cho $X$ là đồ thị Cayley của một nhóm vô hạn $G$ với một tập phần tử sinh hữu hạn. Cho $A \subseteq G$ là một tập sao cho chỉ có hữu hạn cạnh nối $A$ với phần bù của nó. Cho $K$ là một tập đỉnh hữu hạn liên thông với $1 \in K$. Khi đó $gK \subseteq A$ với mọi $g \in A$, trừ hữu hạn phần tử.
:::

::: proof
Cho $g \in A$ với $gK \not\subseteq A$. Tập $gK$ liên thông, và nó chứa $g \in A$ cùng với một điểm ở ngoài $A$. Vậy nó chứa một đầu mút $x$ của một trong hữu hạn cạnh rời $A$. Khi đó $g = xk^{-1}$ với $k \in K$. Chỉ có hữu hạn tích như vậy.
:::

::: theorem thm:gend-number (Số đầu)
Một nhóm hữu hạn sinh có $0$, $1$, $2$ hoặc vô số đầu. Nếu nó có vô số đầu, thì không gian các đầu của nó đồng phôi với tập Cantor.
:::

::: proof
Cho $G$ có ít nhất ba đầu, và cho $X$ là một đồ thị Cayley của $G$. Trước hết ta chứng tỏ rằng không có đầu nào cô lập. Nghĩa là, mỗi tập $U(K_0, C_0)$ chứa một đầu $\varepsilon$ thì chứa một đầu thứ hai.

*Hai đầu gần $\varepsilon$.* Số các thành phần vô hạn của $X \setminus B(n)$ không giảm theo $n$, và nó ít nhất là $3$ với $n$ đủ lớn. Vậy ta có thể chọn $n$ sao cho $K = B(n)$ chứa $K_0$ và $X \setminus K$ có ít nhất ba thành phần vô hạn. Đặt $C = \varepsilon(K)$. Khi đó $C \subseteq C_0$. Theo @lem:gend-translates có $g \in C$ với $gK \subseteq C$ (@fig:gend-three). Tập $K$ liên thông và rời với $gK$, nên nó nằm trong một thành phần của $X \setminus gK$. Cho $D_1$ và $D_2$ là hai thành phần vô hạn khác của $X \setminus gK$. Chúng tồn tại vì $X \setminus gK$ là ảnh của $X \setminus K$ qua $g$. Tập $D_i \cup gK$ liên thông, vì $D_i$ chứa một đỉnh kề với một đỉnh của $gK$. Nó rời với $K$ và chứa $gK \subseteq C$. Vậy $D_i \subseteq C$. Theo @prop:gend-topology có một đầu $\eta_i$ với $\eta_i(gK) = D_i$. Thành phần $\eta_i(K \cup gK)$ nằm trong $D_i \subseteq C$ và trong $\eta_i(K)$, nên $\eta_i(K) = C$. Vậy $\eta_1$ và $\eta_2$ là hai đầu trong $U(K, C) \subseteq U(K_0, C_0)$.

Một không gian mêtric hữu hạn chỉ có các điểm cô lập. Vậy $\operatorname{Ends}(G)$ vô hạn.

*Tập Cantor.* Các tập $U(B(n), C)$ với $C$ là một thành phần vô hạn của $X \setminus B(n)$ tạo thành một họ đếm được. Ta viết chúng thành một danh sách $U_1, U_2, \dots$. Mỗi tập đó vừa mở vừa đóng, và với hai đầu khác nhau, có một tập chứa đúng một trong hai đầu. Với mỗi từ hữu hạn $w$ theo các chữ cái $0$ và $1$, ta xây dựng một tập $E_w \neq \emptyset$ gồm các đầu, vừa mở vừa đóng. Đặt $E_\emptyset = \operatorname{Ends}(G)$. Giả sử đã có $E_w$ cho một từ $w$ có độ dài $n - 1$. Nếu $E_w \cap U_n$ và $E_w \setminus U_n$ đều khác rỗng, ta lấy chúng làm $E_{w0}$ và $E_{w1}$. Nếu một trong hai tập này rỗng, ta dùng một $U_j$ khác theo cùng cách. Có một tập như vậy, vì tập mở $E_w$ chứa hai đầu khác nhau.

Cho $\sigma = \sigma_1\sigma_2\dots$ là một dãy vô hạn các chữ số $0$ và $1$. Các tập $E_{\sigma_1 \dots \sigma_n}$ giảm dần, đóng và khác rỗng. Theo tính compact, chúng có một đầu chung. Chỉ có một đầu chung, vì với mỗi $n$, tập $E_{\sigma_1 \dots \sigma_n}$ nằm trong $U_n$ hoặc rời với nó. Với mỗi $n$, các tập $E_w$ với $w$ có độ dài $n$ là một phân hoạch của $\operatorname{Ends}(G)$. Vậy ta được một song ánh từ $\operatorname{Ends}(G)$ đến các dãy. Hai đầu nằm trong cùng một $E_w$ có các dãy trùng nhau cho đến độ dài của $w$. Vậy theo @eq:cpt-cantor-map, ta được một song ánh liên tục từ không gian compact $\operatorname{Ends}(G)$ đến tập Cantor, và nó là một phép đồng phôi (@thm:tcpt-homeomorphism).
:::

Đồ thị gồm ba tia từ một điểm có ba đầu. Theo định lý trên, nó không tựa đẳng cự với một nhóm nào. Đồ thị lược của @exr:gend-comb có vô số đầu, nhưng hầu hết các đầu đó cô lập. Vậy nó cũng không tựa đẳng cự với một nhóm nào.

Trong một tích, đường đi vòng quanh một hình cầu đi theo từng nhân tử một.

::: proposition prop:gend-product (Tích)
Cho $G$ và $H$ là các nhóm hữu hạn sinh vô hạn. Khi đó $G \times H$ có một đầu.
:::

::: proof
Cho $S$ và $T$ là các tập phần tử sinh hữu hạn của $G$ và $H$. Khi đó $S \times \{ 1 \}$ và $\{ 1 \} \times T$ cùng nhau sinh ra $G \times H$. Một tập hữu hạn $K$ nằm trong $Q = B_G(n) \times B_H(n)$ với một $n$ nào đó. Chọn $g_1 \in G$ và $h_1 \in H$ có độ dài lớn hơn $n$. Ta nối mỗi điểm $(g, h)$ ở ngoài $Q$ với $(g_1, h_1)$ bằng một đường đi tránh $Q$.

Nếu $|g| > n$, thì ta đổi tọa độ thứ hai từ $h$ thành $h_1$ bằng các phần tử sinh của $H$. Tọa độ thứ nhất vẫn là $g$, nên đường đi tránh $Q$. Khi đó tọa độ thứ hai là $h_1$ với $|h_1| > n$, và ta đổi tọa độ thứ nhất từ $g$ thành $g_1$. Nếu $|h| > n$, thì ta bắt đầu với tọa độ thứ nhất. Vậy phần ngoài của $Q$ liên thông. Mỗi thành phần vô hạn của đồ thị khi bỏ $K$ chứa các điểm ở ngoài $Q$. Vậy chỉ có một thành phần như vậy.
:::

Trong nhóm người thắp đèn, một ngọn đèn ở xa đóng vai trò của tọa độ lớn.

::: example ex:gend-lamplighter (Nhóm người thắp đèn có một đầu)
Một phần tử của $L_2$ là một cặp $(A, p)$ gồm tập hữu hạn $A$ các đèn sáng và vị trí $p$ của người đó (@def:wmet-lamplighter). Phần tử sinh $a$ bật tắt ngọn đèn tại $p$, và $t^{\pm1}$ là một bước đến $p \pm 1$. Gọi $K_n$ là tập các cặp với $A \subseteq [-n, n]$ và $|p| \leq n$. Tập này hữu hạn, và mỗi tập hữu hạn nằm trong một $K_n$ nào đó. Đặt $q = n + 1$. Ta nối mỗi cặp $(A, p)$ ở ngoài $K_n$ với $(\{ q \}, q)$ và luôn ở ngoài $K_n$.

Trước hết giả sử có một ngọn đèn $m \in A$ với $|m| > n$ đang sáng. Chừng nào nó còn sáng, mỗi trạng thái đều ở ngoài $K_n$. Vậy người đó đi đến $q$ và bật ngọn đèn ở đó nếu nó đang tắt. Bây giờ đèn $q$ sáng, và nó bảo vệ đường đi. Người đó tắt mọi đèn khác rồi quay lại $q$. Nếu $A \subseteq [-n, n]$, thì $|p| > n$. Vậy đèn tại $p$ đang tắt, và người đó bắt đầu bằng việc bật nó lên. Do đó $L_2$ có một đầu.
:::

Nhóm Heisenberg $H(\mathbb{Z})$ cũng có một đầu. Nó có nhóm con chuẩn tắc cyclic vô hạn $\langle z \rangle$ với chỉ số vô hạn, và ta áp dụng được @exr:gend-normal. Với $BS(1, 2)$, xem @exr:gend-bs. Một tích tự do của hai nhóm hữu hạn sinh có vô số đầu, nếu các nhân tử không tầm thường và không phải cả hai đều có cấp $2$ (@exr:gend-free-product).

::: check chk:gend-number
1. Nhóm $F_2 \times \mathbb{Z}$ có bao nhiêu đầu? Nhóm $F_2 \times \mathbb{Z}/2$ có bao nhiêu đầu?
2. Chứng minh của @thm:gend-number dùng ở đâu việc có ít nhất ba thành phần vô hạn, chứ không phải hai?
3. Đi trong $L_2$ từ $(\emptyset, 5)$ đến $(\{ 3 \}, 3)$ và luôn ở ngoài $K_2$. Bạn cần bao nhiêu bước?
4. Các đồ thị $T_3$ và $T_4$ có không gian các đầu nào? Hai không gian đó có đồng phôi với nhau không?
:::
