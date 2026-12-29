---
title: "Các số thực của một topos"
source: content/F10-topos-theory/06-internal-logic/07-intl-reals.md
source_hash: "32f2cec8"
translator: agent
reviewed_by: ""
---

Trong các tập hợp, một số thực là một lát cắt Dedekind trong các số hữu tỉ, và N1 lấy phần dưới của lát cắt (@def:reals-dedekind-cut). Trong một topos ta giữ cả hai phần, vì khi không có luật bài trung, phần trên không suy ra được từ phần dưới. Mục này định nghĩa vật các số thực Dedekind và tính nó cho các tiền bó và cho các bó trên một không gian.

## Các số hữu tỉ

Cho $\mathcal{E}$ là một topos có một vật số tự nhiên $N$ (@def:etop-nno). Các phép dựng $\mathbb{Z}$ từ $\mathbb{N} \times \mathbb{N}$ và $\mathbb{Q}$ từ $\mathbb{Z} \times \mathbb{N}$ dùng các giới hạn hữu hạn và các thương theo quan hệ tương đương, và Mục 6.6 dựng được những thứ này trong mọi topos. Điều này cho một vật $Q$ với $0$, $1$, $+$, $\cdot$ và một thứ tự ngặt $<$. Trong một topos tổng quát, các luật của $Q$ có chứng minh bằng quy nạp [@johnstone2002]. Ta chỉ dùng các luật đó trong các topos Grothendieck, nơi chúng có một chứng minh ngắn.

Với một site nhỏ, hàm tử $L = \mathbf{a} \Delta$ của @prop:etop-nno-grothendieck bảo toàn các giới hạn hữu hạn và mọi đối giới hạn. Vậy $N = L \mathbb{N}$ và $Q \cong L \mathbb{Q}$, với thứ tự $L({<}) \rightarrowtail L \mathbb{Q} \times L \mathbb{Q}$. Trong các tiền bó, $Q$ là tiền bó hằng có giá trị $\mathbb{Q}$. Trong $\mathsf{Sh}(X)$, $Q(V)$ là tập các hàm hằng địa phương $V \to \mathbb{Q}$ (@prop:shv-constant), và $q < r$ đúng tại $V$ khi $q(t) < r(t)$ với mỗi $t \in V$.

Mỗi hàm $h$ giữa các tích hữu hạn của $\mathbb{N}$ và $\mathbb{Q}$ cho một mũi tên $L(h)$ giữa các tích của $N$ và $Q$. Mỗi quan hệ $S$ trên các tập này cho một quan hệ $L(S)$. Ta viết chúng bằng cùng các chữ cái. Chẳng hạn, $(m, n) \mapsto m / (n + 1)$ là một mũi tên $N \times N \to Q$.

::: lemma lem:intl-rationals (Các luật của số hữu tỉ) {lean="none: chương này không có liên kết với Lean"}
Cho $\phi$ và $\psi$ là các công thức có các biến mang kiểu $N$ và $Q$. Giả sử chúng được dựng từ các hàm và các quan hệ ở trên và các phương trình, chỉ với $\top$, $\bot$, $\wedge$, $\vee$ và $\exists$. Nếu $\phi$ kéo theo $\psi$ với mọi giá trị trong $\mathbb{N}$ và $\mathbb{Q}$, thì $\phi \vdash_{\vec{x}} \psi$ đúng trong $\mathsf{Sh}(\mathcal{C}, J)$.
:::

::: proof
Cho $\{ \phi \}$ là tập các giá trị trong $\mathbb{N}^i \times \mathbb{Q}^j$ thỏa mãn $\phi$. Ta chỉ ra rằng $[\![ \phi ]\!] = L \{ \phi \}$, bằng quy nạp theo $\phi$. Các phương trình và các quan hệ là các bộ cân bằng và các ảnh ngược, $\top$ là toàn bộ ngữ cảnh, và $\wedge$ là một tích thớ. Vì $L$ bảo toàn các giới hạn hữu hạn, các trường hợp này được suy ra. Vì $L$ là một liên hợp trái, nó bảo toàn vật đầu, các tổng và các toàn cấu. Vậy nó bảo toàn $\bot$. Nó cũng bảo toàn phân tích của một ánh xạ thành một toàn cấu và một đơn cấu, tức là các ảnh. Điều này cho trường hợp $\exists$. Một hợp $A \cup B$ là ảnh của $A + B$, và điều này cho trường hợp $\vee$. Nếu $\{ \phi \} \subseteq \{ \psi \}$, thì ảnh qua $L$ của phép bao hàm cho $[\![ \phi ]\!] \leq [\![ \psi ]\!]$.
:::

Vậy $\top \vdash_{q, r \colon Q} q < r \vee q = r \vee r < q$ và $q < q \vdash_{q \colon Q} \bot$ đúng, và $q < r \vdash_{q, r} \exists s \, (q < s \wedge s < r)$ đúng. Điều tương tự đúng cho $0 < \delta \vdash_{\delta \colon Q} \exists n \, (1 / (n + 1) < \delta)$. Bổ đề không nói gì về $\forall$ và $\Rightarrow$, là những phép mà nói chung $L$ không bảo toàn.

::: definition def:intl-dedekind-reals (Vật các số thực Dedekind) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một topos có một vật số tự nhiên. **Vật các số thực Dedekind** $R_D$ là vật con của $PQ \times PQ$ gồm các cặp $(\ell, u)$ thỏa mãn bốn công thức sau, trong đó $q$ và $r$ có kiểu $Q$.

1. *Có phần tử:* $\exists q \; q \in \ell$ và $\exists r \; r \in u$.
2. *Không có đầu mút:* $\forall q \, (q \in \ell \Leftrightarrow \exists r \, (q < r \wedge r \in \ell))$ và $\forall r \, (r \in u \Leftrightarrow \exists q \, (q < r \wedge q \in u))$.
3. *Rời nhau:* $\forall q \; \neg (q \in \ell \wedge q \in u)$.
4. *Định vị:* $\forall q \, \forall r \, (q < r \Rightarrow q \in \ell \vee r \in u)$.
:::

Vật con này là nghĩa của hội của bốn công thức trong ngữ cảnh $\ell, u \colon PQ$. Trong $\mathsf{Set}$, một cặp $(\ell, u)$ là một số thực $x$ với $\ell = \{ q : q < x \}$ và $u = \{ r : x < r \}$. Thật vậy, $\ell$ là một lát cắt theo nghĩa của N1. Nó khác rỗng và không phải là toàn bộ $\mathbb{Q}$, vì $u$ có phần tử và rời với $\ell$. Với $q < p$ và $p \in \ell$, điều kiện định vị cho $q \in \ell$ hoặc $p \in u$, và trường hợp thứ hai bị loại. Điều kiện không có đầu mút nói rằng $\ell$ không có phần tử lớn nhất. Khi đó $u$ được xác định bởi $\ell$: nó là tập các $r$ mà có một $s < r$ nào đó nằm ngoài $\ell$. Bước này là trực giác. Ngược lại, mỗi lát cắt $\ell$ của N1 cho một $u$ như vậy, nhưng chứng minh rằng cặp đó thỏa mãn điều kiện định vị chia thành hai trường hợp $q \in \ell$ và $q \notin \ell$. Việc chia trường hợp đó là luật bài trung, và một topos không nhất thiết có luật này.

## Tiền bó

::: example ex:intl-reals-presheaves (Số thực Dedekind trong các tiền bó)
Cho $\mathcal{C}$ là một phạm trù nhỏ. Trong $\mathsf{PSh}(\mathcal{C})$, $R_D$ là tiền bó hằng có giá trị $\mathbb{R}$.

Một phần tử của $PQ$ tại giai đoạn $c$ là một tiền bó con của $\mathsf{y}(c) \times \Delta \mathbb{Q}$. Đó là một họ các tập $\ell_f \subseteq \mathbb{Q}$, mỗi tập cho một mũi tên $f \colon d \to c$, với $\ell_f \subseteq \ell_{f g}$. Chỉ các sàng cực đại là phủ, nên “hoặc” và “có” chỉ đúng tại một giai đoạn khi một vế của phép tuyển hoặc một nhân chứng tồn tại tại chính giai đoạn đó. Khi đó bốn công thức tại $c$ nói rằng mỗi $(\ell_f, u_f)$ là một lát cắt trong $\mathsf{Set}$, tức là một số thực $x_f$. Bây giờ $\ell_{1_c} \subseteq \ell_f$ cho $x_{1_c} \leq x_f$, và $u_{1_c} \subseteq u_f$ cho $x_f \leq x_{1_c}$. Vậy mọi $x_f$ đều bằng nhau, và một phần tử của $R_D(c)$ là một số thực. Phép hạn chế giữ nguyên số thực đó.
:::

## Bó trên một không gian

Với các bó trên một không gian $X$, cố định một tập mở $V$ và các tham số tại $V$. Với một công thức $\phi$, các tập mở $W \subseteq V$ mà tại đó $\phi$ đúng thì đóng đối với việc lấy tập con (@prop:intl-local). Chúng cũng đóng đối với phép hợp, vì $[\![ \phi ]\!]$ là một bó con (@prop:shfs-subsheaves). Vậy chúng là các tập con mở của một tập mở lớn nhất $[\phi]$. Theo @cor:intl-site-forcing, $[\phi \wedge \psi] = [\phi] \cap [\psi]$ và $[\phi \vee \psi] = [\phi] \cup [\psi]$. Ngoài ra $\phi \Rightarrow \psi$ đúng tại $V$ khi và chỉ khi $[\phi] \subseteq [\psi]$, và $\neg \phi$ đúng tại $V$ khi và chỉ khi $[\phi] = \varnothing$.

::: theorem thm:intl-dedekind-reals (Số thực Dedekind trên một không gian) {lean="none: chương này không có liên kết với Lean"}
Cho $X$ là một không gian tôpô. Trong $\mathsf{Sh}(X)$, vật $R_D$ đẳng cấu với bó $C(-, \mathbb{R})$ các hàm thực liên tục. Hàm $f \in C(V, \mathbb{R})$ tương ứng với cặp có $\ell_q = \{ f > q \}$ và $u_r = \{ f < r \}$.
:::

::: proof
*Kế hoạch.* Ta viết bốn công thức tại một giai đoạn $V$ thành các điều kiện trên các tập mở. Rồi ta đọc chúng tại từng điểm.

*Các phần tử của $PQ$.* Một phần tử của $PQ(V)$ là một bó con $S$ của bó $Q$ hạn chế lên $V$. Với $q \in \mathbb{Q}$, cho $\ell_q$ là hợp của các tập mở $W \subseteq V$ sao cho hằng $q$ thuộc $S(W)$. Bằng cách dán, hằng $q$ thuộc $S(\ell_q)$. Mỗi phần tử của $Q(W)$ là hằng trên các mảnh của một phủ mở của $W$, nên $S$ được xác định bởi họ $(\ell_q)_{q \in \mathbb{Q}}$. Mọi họ tập mở đều xuất hiện theo cách này: cho $S(W)$ chứa các hàm hằng địa phương $g$ có $g^{-1}(q) \subseteq \ell_q$ với mỗi $q$. Với một hằng $q$, ta có $[q \in \ell] = \ell_q$.

*Lượng từ trên $Q$.* Ta khẳng định rằng $\forall q \, \phi$ đúng tại $V$ khi và chỉ khi $\phi(q)$ đúng tại $V$ với mỗi hằng $q$. Một chiều là phần 5 của @cor:intl-site-forcing. Với chiều kia, cho $W \subseteq V$ và $g \in Q(W)$. Các tập $g^{-1}(q)$ phủ $W$, và $\phi(q)$ đúng trên mỗi tập đó. Vậy $\phi(g)$ đúng tại $W$, vì $[\![ \phi ]\!]$ là một bó con (@prop:shfs-subsheaves). Theo cùng cách đó, $[\exists q \, \phi] = \bigcup_{q} [\phi(q)]$, với hợp lấy trên các hằng. Với các hằng, $[q < r]$ là $V$ nếu $q < r$, và là tập rỗng nếu ngược lại.

*Các điều kiện.* Với các quy tắc này, bốn công thức tại $V$ trở thành các điều kiện trên các họ $(\ell_q)$ và $(u_r)$:
$$ \begin{aligned} & \textstyle \bigcup_q \ell_q = V , && \textstyle \bigcup_r u_r = V , && \textstyle \ell_q = \bigcup_{r > q} \ell_r , && \textstyle u_r = \bigcup_{q < r} u_q , \\ & \ell_q \cap u_q = \varnothing , && \ell_q \cup u_r = V \;\, (q < r) . \end{aligned} $$
Chẳng hạn, công thức nói rằng phần dưới không có đầu mút đúng tại $V$ khi và chỉ khi $[q \in \ell] = [\exists r \, (q < r \wedge r \in \ell)]$ với mỗi hằng $q$, và đó là điều kiện thứ ba.

*Các điểm.* Cho $(\ell, u)$ thỏa mãn các điều kiện, và cho $t \in V$. Đặt $L_t = \{ q : t \in \ell_q \}$ và $U_t = \{ r : t \in u_r \}$. Sáu điều kiện nói rằng $(L_t, U_t)$ là một lát cắt trong $\mathsf{Set}$, nên nó là một số thực $f(t)$. Khi đó $\{ f > q \} = \ell_q$ và $\{ f < r \} = u_r$. Các tập này là mở, và các tia mở sinh ra tôpô của $\mathbb{R}$, nên $f$ liên tục. Ngược lại, với một hàm liên tục $f$, các tập $\{ f > q \}$ và $\{ f < r \}$ thỏa mãn sáu điều kiện, theo tính trù mật của $\mathbb{Q}$. Hai ánh xạ là nghịch đảo của nhau. Phép hạn chế lên $W \subseteq V$ một bên giao mỗi tập với $W$, bên kia hạn chế $f$, nên các song ánh tạo thành một đẳng cấu của các bó.
:::

@fig:intl-cut vẽ cặp này cho một hàm. Phần dưới tại $q$ là tập mở nơi đồ thị nằm trên mức $q$.

::: figure fig:intl-cut {fig=f10-intl-cut width=0.9}
Một hàm liên tục $f$ trên một khoảng, một mức $q$ và một mức $r > q$. Phần đậm của trục dưới là $\ell_q = \{ f > q \}$, và phần đậm của trục trên là $u_r = \{ f < r \}$. Hai phần này cùng nhau phủ khoảng, và đó là điều kiện định vị. Chương trình lấy mẫu $f$ và kiểm tra rằng hai tập phủ khoảng và rằng $\ell_q$ không giao $\{ f < q \}$.
:::

::: example ex:intl-sum-of-cuts (Tổng của hai lát cắt tại một giai đoạn)
Với $x = (\ell, u)$ và $y = (\ell', u')$, tổng $x + y$ là hạng thức có phần dưới $\{ q \mid \exists r \, \exists s \, (r \in \ell \wedge s \in \ell' \wedge q < r + s) \}$, và phần trên được định nghĩa theo cùng cách đó. Theo các quy tắc của chứng minh, tại giai đoạn $V$, phần dưới của nó tại $q$ là tập mở $\bigcup_{r + s > q} \{ f > r \} \cap \{ g > s \}$. Tập này là $\{ f + g > q \}$, vì $\mathbb{Q}$ trù mật. Vậy tổng của các lát cắt là tổng theo từng điểm của các hàm.

Để làm ví dụ, cho $V = \mathbb{R}$, $f(t) = t$ và $g(t) = 1 - t$. Khi đó $\{ f > r \} \cap \{ g > s \}$ là khoảng $(r, 1 - s)$, khác rỗng khi $r + s < 1$. Với $q < 1$ và một điểm $t$, chọn các số hữu tỉ $r < t$ và $s < 1 - t$ với $r + s > q$. Khi đó $t$ nằm trong khoảng $(r, 1 - s)$. Vậy phần dưới tại $q$ là $\mathbb{R}$ với $q < 1$, và là tập rỗng với $q \geq 1$. Tổng là hằng $1$.
:::

## Các số thực khác

Các *số thực Cauchy* $R_C$ là các lớp dãy Cauchy trong $Q$ có một môđun hội tụ. Trong $\mathsf{Sh}(\mathbb{R})$, một phần tử của $Q^N$ tại $V$ là một dãy các hàm hằng địa phương, và mỗi hàm đó là hằng trên mỗi khoảng trong $V$. Vậy giới hạn của một dãy như thế là hằng trên mỗi khoảng. Hàm $t$ là một số thực Dedekind tại $\mathbb{R}$, nhưng trên mỗi tập mở khác rỗng, nó không phải là một số thực Cauchy. Thật vậy, một phần tử của $R_C$ tại $V$ được cho bởi một dãy như thế trên mỗi tập của một phủ mở của $V$, và lập luận áp dụng được cho mỗi tập của phủ.

Trong $\mathsf{Set}$, hai khái niệm trùng nhau: với mỗi $n$, lấy số hữu tỉ đầu tiên trong một phép liệt kê cố định của $\mathbb{Q}$ nằm cách số thực đó một khoảng nhỏ hơn $1 / (n + 1)$. Trong một topos, điều kiện “$q$ nằm cách $x$ một khoảng nhỏ hơn $1 / (n + 1)$” không nhất thiết thỏa mãn luật bài trung, và khi đó không nhất thiết có một $q$ đầu tiên như vậy. Với tiên đề chọn đếm được (Mục 6.9), ta có thể chọn một dãy thay cho điều đó.

::: pitfall
Đừng lấy các lát cắt một phía làm các số thực của một topos. Trong $\mathsf{Sh}(\mathbb{R})$, các phần dưới không có phần trên cho các hàm $f$ có mỗi $\{ f > q \}$ là mở, tức là các hàm nửa liên tục dưới bị chặn trên địa phương. Hàm chỉ thị của $(0, \infty)$ là một trong số đó, và nó không có phần trên. Điều kiện định vị với $q = 0$ và $r = 1/2$ đặt $0$ vào tập mở $u_{1/2}$, còn điều kiện rời nhau giữ $u_{1/2}$ tách khỏi $\ell_{1/2} = (0, \infty)$.
:::

::: check chk:intl-reals
1. Với $f(t) = \lvert t \rvert$ trên $\mathbb{R}$, tìm $\ell_q$ và $u_r$ với mọi $q$ và $r$.
2. Vì sao trong một topos ta cần cả hai phần của một lát cắt? Hãy nêu bước của phép tính trong $\mathsf{Set}$ không còn đúng.
3. Trong $\mathsf{PSh}(\mathcal{C})$, $R_D$ có phải là cùng một vật với $Q$ không? Nó có phải là tiền bó hằng của một tập hợp không?
:::
