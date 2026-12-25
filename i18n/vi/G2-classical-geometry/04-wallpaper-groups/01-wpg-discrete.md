---
title: Các nhóm rời rạc các phép đẳng cự
source: content/G2-classical-geometry/04-wallpaper-groups/01-wpg-discrete.md
source_hash: "50957a0d"
translator: agent
reviewed_by: ""
---

Lấy một sàn nhà lát gạch vuông cạnh $1$, tô đen và trắng như một bàn cờ. Các phép đẳng cự biến sàn nhà thành chính nó, cùng với các màu, tạo thành một nhóm. Phép tịnh tiến theo $(1, 0)$ không thuộc nhóm này, vì nó đưa mỗi viên gạch đen lên một viên gạch trắng. Phép tịnh tiến theo $(1, 1)$ thuộc nhóm này, và phép quay một phần tư vòng quanh tâm của một viên gạch cũng vậy. Nhóm này lớn, nhưng không quá lớn: một điểm của sàn nhà chỉ đi đến hữu hạn điểm trong mỗi hình tròn. Mục này gọi tên các thành phần của một nhóm như vậy.

Theo @thm:ipl-affine, ta viết mỗi phép đẳng cự dưới dạng $g(x) = Ax + b$ với $A$ thuộc $O(2)$. Ma trận $A$ là [phần tuyến tính]{.idx} của $g$. Với hai phép đẳng cự, quy tắc
$$g g'(x) = A(A'x + b') + b = AA'x + (Ab' + b)$$
cho thấy phần tuyến tính của $gg'$ là $AA'$.

::: definition def:wpg-discrete (Nhóm rời rạc các phép đẳng cự)
Một nhóm con $G$ của $E(2)$ là một **nhóm rời rạc các phép đẳng cự** nếu với mỗi điểm $P$ và mỗi hình tròn $D$, chỉ có hữu hạn điểm $g(P)$ với $g \in G$ nằm trong $D$.
:::

::: lean def:wpg-discrete
:::

Các nhóm hữu hạn của @thm:ipl-leonardo là rời rạc. Nhóm của bàn cờ là rời rạc. Gọi $X$ là một viên gạch chứa $P$. Mỗi $g$ trong nhóm biến $X$ thành một viên gạch, và chỉ có hữu hạn viên gạch cắt một hình tròn $D$. Có nhiều nhất tám phép đẳng cự biến $X$ thành một viên gạch cho trước: một phép đối xứng của hình vuông, rồi một ánh xạ giữa hai viên gạch. Vậy chỉ có hữu hạn điểm $g(P)$ nằm trong $D$. Một phản ví dụ là nhóm mọi phép quay quanh $O$. Các ảnh của $(1, 0)$ phủ kín đường tròn đơn vị. Một phản ví dụ khác là nhóm sinh bởi $\tau_{(1, 0)}$ và $\tau_{(\sqrt{2}, 0)}$: các số $m + n\sqrt{2}$ với $m, n$ thuộc $\mathbb{Z}$ đến gần $0$ tùy ý. Vậy hình tròn bán kính $1$ tâm $O$ chứa vô hạn ảnh của $O$.

::: definition def:wpg-translation-subgroup (Nhóm con tịnh tiến)
Cho $G$ là một nhóm con của $E(2)$. **Nhóm con tịnh tiến** của $G$ là tập $T$ các phép tịnh tiến thuộc $G$. Các vectơ của các phép tịnh tiến này tạo thành tập $\Lambda = \{\mathbf{v} : \tau_{\mathbf{v}} \in G\}$.
:::

::: lean def:wpg-translation-subgroup
:::

Vì $\tau_{\mathbf{v}} \tau_{\mathbf{w}} = \tau_{\mathbf{v} + \mathbf{w}}$, ánh xạ $\mathbf{v} \mapsto \tau_{\mathbf{v}}$ là một đẳng cấu từ nhóm cộng $\Lambda$ lên $T$. Với bàn cờ, $\Lambda$ là tập các $(m, n)$ thuộc $\mathbb{Z}^2$ với $m + n$ chẵn.

::: definition def:wpg-point-group (Nhóm điểm)
Cho $G$ là một nhóm con của $E(2)$. **Nhóm điểm** của $G$ là tập $G_0$ các phần tuyến tính của các phần tử của $G$.
:::

::: lean def:wpg-point-group
:::

::: proposition prop:wpg-exact-sequence (Nhóm điểm là một nhóm thương)
Cho $G$ là một nhóm con của $E(2)$. Ánh xạ $p \colon G \to O(2)$ gửi mỗi phần tử đến phần tuyến tính của nó là một đồng cấu. Ảnh của nó là $G_0$ và hạt nhân của nó là $T$. Vậy $T$ là một nhóm con chuẩn tắc của $G$, $G_0$ là một nhóm con của $O(2)$, và $G/T \cong G_0$.
:::

::: proof
Quy tắc $p(gg') = AA' = p(g)p(g')$ ở trên nói rằng $p$ là một đồng cấu. Ảnh của nó là $G_0$ theo định nghĩa. Một phép đẳng cự $x \mapsto Ax + b$ có phần tuyến tính $I$ khi và chỉ khi nó là một phép tịnh tiến, nên hạt nhân là $T$. Hạt nhân của một đồng cấu là một nhóm con chuẩn tắc, ảnh là một nhóm con, và định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism) cho $G/T \cong G_0$.
:::

::: lean prop:wpg-exact-sequence
:::

Vậy $G$ là hợp của các lớp kề $gT$, mỗi lớp ứng với một ma trận $A$ thuộc $G_0$. Mỗi lớp kề là tập mọi $x \mapsto Ax + b + \mathbf{v}$ với $\mathbf{v}$ thuộc $\Lambda$, với một $b$ cố định. Nếu $G_0$ hữu hạn thì $G$ được sinh bởi $T$ và, với mỗi ma trận của $G_0$, một phần tử có ma trận đó.

::: proposition prop:wpg-point-group-acts (Nhóm điểm giữ nguyên các phép tịnh tiến)
Cho $G$ là một nhóm con của $E(2)$. Nếu $A \in G_0$ và $\mathbf{v} \in \Lambda$ thì $A\mathbf{v} \in \Lambda$. Vậy mỗi ma trận của $G_0$ biến $\Lambda$ lên $\Lambda$.
:::

::: proof
Cho $g$ thuộc $G$ có phần tuyến tính $A$. Theo @prop:ipl-conjugation, $g \tau_{\mathbf{v}} g^{-1} = \tau_{A\mathbf{v}}$, và phần tử này thuộc $G$. Vậy $A\mathbf{v} \in \Lambda$. Khi đó $A \Lambda \subseteq \Lambda$ và $A^{-1}\Lambda \subseteq \Lambda$, vì $A^{-1}$ cũng thuộc $G_0$, nên $A\Lambda = \Lambda$.
:::

::: lean prop:wpg-point-group-acts
:::

Bây giờ ta dùng điều kiện của @def:wpg-discrete. Các ảnh của $O$ qua $T$ là các điểm của $\Lambda$, nên với một nhóm $G$ rời rạc, mỗi hình tròn chỉ chứa hữu hạn vectơ của $\Lambda$.

::: lemma lem:wpg-discrete-translations (Các nhóm vectơ rời rạc) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\Lambda$ là một nhóm con của $\mathbb{R}^2$ sao cho mỗi hình tròn chỉ chứa hữu hạn điểm của $\Lambda$. Khi đó đúng một trong các điều sau xảy ra:

1. $\Lambda = \{0\}$;
2. $\Lambda = \mathbb{Z}\mathbf{u}$ với một vectơ $\mathbf{u} \ne 0$;
3. $\Lambda = \mathbb{Z}\mathbf{u} + \mathbb{Z}\mathbf{v}$ với hai vectơ độc lập tuyến tính $\mathbf{u}$ và $\mathbf{v}$.
:::

::: proof
Giả sử $\Lambda \ne \{0\}$. Một hình tròn tâm $O$ chứa một vectơ khác không của $\Lambda$ chỉ chứa hữu hạn vectơ như vậy, nên $\Lambda$ có một vectơ khác không $\mathbf{u}$ có độ dài nhỏ nhất.

Trước hết giả sử $\Lambda$ nằm trên đường thẳng $\mathbb{R}\mathbf{u}$. Cho $\mathbf{w} = t\mathbf{u}$ thuộc $\Lambda$, và viết $t = k + r$ với $k$ thuộc $\mathbb{Z}$ và $0 \le r < 1$. Khi đó $r\mathbf{u} = \mathbf{w} - k\mathbf{u}$ thuộc $\Lambda$ và ngắn hơn $\mathbf{u}$, nên $r = 0$. Ta được trường hợp 2.

Nếu không, trong các vectơ của $\Lambda$ không nằm trên $\mathbb{R}\mathbf{u}$, lấy một vectơ $\mathbf{v}$ có độ dài nhỏ nhất. Khi đó $\lVert \mathbf{u} \rVert \le \lVert \mathbf{v} \rVert$. Cho $\mathbf{w}$ thuộc $\Lambda$ và viết $\mathbf{w} = s\mathbf{u} + t\mathbf{v}$. Gọi $m$ và $n$ là các số nguyên gần $s$ và $t$ nhất, sao cho $a = s - m$ và $b = t - n$ thỏa mãn $|a|, |b| \le 1/2$. Vectơ $\mathbf{w}' = a\mathbf{u} + b\mathbf{v} = \mathbf{w} - m\mathbf{u} - n\mathbf{v}$ thuộc $\Lambda$. Nếu $b \ne 0$ thì $\mathbf{w}'$ không nằm trên $\mathbb{R}\mathbf{u}$, và
$$\lVert \mathbf{w}' \rVert \le |a| \lVert \mathbf{u} \rVert + |b| \lVert \mathbf{v} \rVert \le \lVert \mathbf{v} \rVert.$$
Dấu bằng ở cả hai bước đòi hỏi $|a| = |b| = 1/2$ và $a\mathbf{u}$, $b\mathbf{v}$ cùng hướng, điều này sai với $\mathbf{u}$ và $\mathbf{v}$ độc lập. Vậy $\mathbf{w}'$ ngắn hơn $\mathbf{v}$, trái với cách chọn $\mathbf{v}$. Do đó $b = 0$, và khi đó $\lVert \mathbf{w}' \rVert \le \lVert \mathbf{u} \rVert / 2$ cho $a = 0$. Vậy $\mathbf{w} = m\mathbf{u} + n\mathbf{v}$, đó là trường hợp 3. Ba trường hợp loại trừ nhau, vì chúng sinh ra các không gian con có số chiều $0$, $1$ và $2$.
:::

Bổ đề chia các nhóm rời rạc thành ba loại. Các nhóm với $\Lambda = \{0\}$ bao gồm các nhóm hữu hạn của @thm:ipl-leonardo; thật ra mọi nhóm như vậy đều hữu hạn, nhưng ta không cần điều này. Các nhóm với $\Lambda = \mathbb{Z}\mathbf{u}$ là các nhóm đối xứng của các đường viền, trong @sec:wpg-frieze. Các nhóm có hai phép tịnh tiến độc lập là các nhóm đối xứng của các hình nền, từ @sec:wpg-lattices trở đi.

::: example ex:wpg-chessboard (Bàn cờ)
Ta tìm $\Lambda$ và $G_0$ cho bàn cờ, với các viên gạch $[m, m + 1] \times [n, n + 1]$, màu đen khi $m + n$ chẵn. Một phép tịnh tiến theo $(a, b)$ biến các viên gạch thành các viên gạch chỉ khi $a$ và $b$ là số nguyên, và nó giữ nguyên các màu khi và chỉ khi $a + b$ chẵn. Vậy $\Lambda = \mathbb{Z}(1, 1) + \mathbb{Z}(1, -1)$. Phép quay một phần tư vòng quanh tâm $(1/2, 1/2)$ của một viên gạch và phép phản xạ qua đường thẳng $x = 1/2$ giữ nguyên sàn nhà và các màu. Các phần tuyến tính $R_{\pi/2}$ và $S_{\pi/2}$ của chúng sinh ra nhóm nhị diện $D_4$ của hình vuông. Không có ma trận nào khác có thể xuất hiện, vì một ma trận của $G_0$ biến các vectơ ngắn nhất $(\pm 1, \pm 1)$ của $\Lambda$ thành chính chúng. Vậy $G_0 = D_4$.
:::

::: pitfall pit:wpg-point-group-not-subgroup
Nhóm điểm là một nhóm các ma trận, và nói chung nó không phải là một nhóm con của $G$. Đường viền thứ hai của @fig:wpg-friezes có một phép đối xứng trượt, nên nhóm điểm của nó chứa một ma trận phản xạ. Nhưng không có phép phản xạ nào biến hoa văn thành chính nó. Nhóm điểm ghi lại phương của các gương và các trục trượt, chứ không ghi lại vị trí của chúng.
:::

::: check chk:wpg-discrete
1. Nhóm mọi phép tịnh tiến $\tau_{(t, 0)}$ với $t$ thực có rời rạc không?
2. Một nhóm $G$ chứa $g(x) = -x + (1, 0)$ và $\tau_{(2, 0)}$. Tìm $g \tau_{(2, 0)} g^{-1}$.
3. Với bàn cờ, phép quay nửa vòng quanh góc $(0, 0)$ có thuộc $G$ không? Phép tịnh tiến $\tau_{(2, 0)}$ thì sao?
:::
