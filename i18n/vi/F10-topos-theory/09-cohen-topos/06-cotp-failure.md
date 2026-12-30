---
title: "Giả thuyết continuum không đúng"
source: content/F10-topos-theory/09-cohen-topos/06-cotp-failure.md
source_hash: "05734a65"
translator: agent
reviewed_by: ""
---

Bây giờ ta ghép các mảnh lại với nhau. Trong topos Cohen của một tập lớn $B$, các tập con cũ của $\mathbb{N}$ tạo thành một vật con $X$ của $P\hat{\mathbb{N}}$. Vật con $X$ quá lớn để $\mathrm{C}(X)$ đúng, và các tập generic làm cho $P\hat{\mathbb{N}}$ quá lớn để $\mathrm{D}(X)$ đúng. Cả hai cận đều đến từ @thm:cotp-no-epi. Ở cuối mục ta chỉ ra rằng topos này cũng thỏa mãn tiên đề chọn. Vậy việc giả thuyết không đúng không phải do thiếu tiên đề chọn.

## Định lý

Ta dùng tính đúng đắn ở dạng sau. Cho $\phi \vdash \psi$ là một dãy suy diễn suy dẫn được trong logic của Chương 6 từ các dãy suy diễn đúng trong topos. Nếu $p \Vdash \phi(x)$, thì $p \Vdash \psi(x)$, vì nghĩa của $\phi$ nằm dưới nghĩa của $\psi$ theo @thm:intl-soundness.

::: theorem thm:cotp-ch-fails (Giả thuyết continuum không đúng trong topos Cohen) {lean="none: chương này không có liên kết với Lean"}
Cho $B$ là một tập với $\lvert B \rvert > 2^{\aleph_0}$. Trong topos Cohen của $B$, câu $\neg \mathsf{ICH}$ là hằng đúng. Vậy $\mathsf{ICH}$ không đúng.
:::

::: proof
Gọi $X$ là phần tử toàn cục của $PP\hat{\mathbb{N}}$ mà là tên của ảnh của $j$. Với mỗi điều kiện $p$ và mỗi $u \in P\hat{\mathbb{N}}(p)$, ta có $p \Vdash u \in X$ khi và chỉ khi $p \Vdash \exists a \; j(a) = u$. Đặc biệt, mỗi điều kiện cưỡng bức $j(\hat{A}) \in X$ với mọi $A \subseteq \mathbb{N}$.

Theo phần 6 của @prop:cotp-truth, chỉ cần chỉ ra rằng không điều kiện nào cưỡng bức $\mathsf{ICH}$. Giả sử rằng $p \Vdash \mathsf{ICH}$. Theo phần 4 của @prop:cotp-truth, $p$ cưỡng bức $\mathrm{C}(X) \vee \mathrm{D}(X)$. Theo phần 3, có một $r \le p$ cưỡng bức $\mathrm{C}(X)$ hoặc $\mathrm{D}(X)$.

*Trường hợp $\mathrm{C}(X)$.* Theo phần 3 của @prop:cotp-truth, có $r' \le r$ và $R \in P(\hat{\mathbb{N}} \times P\hat{\mathbb{N}})(r')$ sao cho $r'$ cưỡng bức $\mathrm{Sv}(R)$ và $\forall u \, (u \in X \Leftrightarrow \exists n \; \langle n, u \rangle \in R)$. Áp dụng @thm:cotp-no-epi tại $r'$ với $S = \mathbb{N}$, $Y = P\hat{\mathbb{N}}$, họ $y_A = j(\hat{A})$ với $A \in T = \mathcal{P}(\mathbb{N})$, và $\psi(x, y) = (\langle x, y \rangle \in R)$. Họ này thỏa mãn giả thiết theo phần 1 của danh sách sau @thm:cotp-no-epi, và $r'$ cưỡng bức rằng $\psi$ là đơn trị, vì nó cưỡng bức $\mathrm{Sv}(R)$. Với mỗi $A$, $r'$ cưỡng bức $j(\hat{A}) \in X$, nên cưỡng bức $\exists n \; \langle n, j(\hat{A}) \rangle \in R$. Vậy $T_{r'} = \mathcal{P}(\mathbb{N})$, và $2^{\aleph_0} \le \aleph_0 \cdot \aleph_0 = \aleph_0$. Điều này sai theo định lý Cantor.

*Trường hợp $\mathrm{D}(X)$.* Theo cùng cách, có $r' \le r$ và $S$ tại giai đoạn $r'$ sao cho $r'$ cưỡng bức $\mathrm{Sv}(S)$ và
$$ \forall v \; \exists u \; \exists n \; \bigl( u \in X \wedge \langle \langle u, n \rangle, v \rangle \in S \bigr) . $$
Đặt $W = \mathcal{P}(\mathbb{N}) \times \mathbb{N}$; khi đó $\lvert W \rvert = 2^{\aleph_0}$ và $\hat{W} \cong \widehat{\mathcal{P}(\mathbb{N})} \times \hat{\mathbb{N}}$ theo phần 3 của @prop:cotp-constant. Đặt
$$ \psi(w, v) = \exists a \; \exists n \; \bigl( w = \langle a, n \rangle \wedge \langle \langle j(a), n \rangle, v \rangle \in S \bigr) , $$
với $w \colon \hat{W}$ và $v \colon P\hat{\mathbb{N}}$. Từ $\mathrm{Sv}(S)$ ta suy dẫn được rằng $\psi$ là đơn trị, vì $\langle a, n \rangle = \langle a', n' \rangle$ cho $a = a'$ và $n = n'$. Từ công thức hiển thị ở trên và nghĩa của $X$, ta suy dẫn được $\forall v \; \exists w \; \psi(w, v)$. Theo tính đúng đắn, $r'$ cưỡng bức cả hai. Áp dụng @thm:cotp-no-epi tại $r'$ với $S = W$, họ $y_b = g(\hat{b})$ với $b \in T = B$, và $\psi$ này. Họ này thỏa mãn giả thiết theo phần 2 của danh sách sau @thm:cotp-no-epi, và $T_{r'} = B$. Vậy $\lvert B \rvert \le 2^{\aleph_0} \cdot \aleph_0 = 2^{\aleph_0}$, trái với cách chọn $B$.

Cả hai trường hợp đều không thể xảy ra, nên không điều kiện nào cưỡng bức $\mathsf{ICH}$.
:::

Chứng minh không bao giờ dựng một ánh xạ trong topos. Nó chỉ đếm, từ bên ngoài, các giá trị mà một điều kiện có thể cưỡng bức. @fig:cotp-between cho thấy các vật của chứng minh và hai toàn cấu cùng loại không tồn tại.

Chứng minh cũng cho một nhân chứng. Hai trường hợp chỉ ra rằng không điều kiện nào cưỡng bức $\mathrm{C}(X)$ và không điều kiện nào cưỡng bức $\mathrm{D}(X)$. Vậy $\neg \mathrm{C}(X) \wedge \neg \mathrm{D}(X)$ là hằng đúng với phần tử toàn cục $X$ của các tập cũ. Bên trong topos, $X$ không đếm được, và $P\hat{\mathbb{N}}$ không phải là một ảnh của $X \times \hat{\mathbb{N}}$. Theo nghĩa này, các tập cũ nằm thực sự giữa $\hat{\mathbb{N}}$ và $P\hat{\mathbb{N}}$.

::: figure fig:cotp-between {fig=f10-cotp-between width=0.9}
Xích các đơn cấu $\hat{\mathbb{N}} \rightarrowtail \widehat{\mathcal{P}(\mathbb{N})} \rightarrowtail \hat{B} \rightarrowtail P\hat{\mathbb{N}}$ trong topos Cohen của $B = \mathcal{P}(\mathcal{P}(\mathbb{N}))$, trong đó mũi tên cuối cùng là $g$. Phía trên mỗi vật trong ba vật đầu tiên là kích thước của tập mà vật đó đến từ: $\beth_0$, $\beth_1$ và $\beth_2$. Hai mũi tên bị gạch chéo đánh dấu các toàn cấu không tồn tại. Không có toàn cấu nào từ $\hat{\mathbb{N}}$ lên $\widehat{\mathcal{P}(\mathbb{N})}$, và không có toàn cấu nào từ $\widehat{\mathcal{P}(\mathbb{N})}$ lên $\hat{B}$. Cả hai điều này suy ra từ @thm:cotp-no-epi, như trong @exr:cotp-no-epi-reals. Chứng minh của @thm:cotp-ch-fails thực hiện cùng hai phép đếm đó cho ảnh $X$ của $j$ và cho $X \times \hat{\mathbb{N}}$.
:::

## Các số được dán từ các số cũ

Topos này có nhiều số tự nhiên hơn $\mathsf{Set}$, theo nghĩa các phần tử toàn cục. Theo phần 2 của @prop:cotp-constant, mỗi số như vậy, xét địa phương, là một số cũ.

::: example ex:cotp-glued (Một số bằng 3 hoặc 5)
Cố định $b$, và đặt $\gamma = g(\hat{b})$. Gọi $D$ là tập các điều kiện xác định tại $(b, 7)$, một sàng trù mật trên $\varnothing$. Đặt $f(q) = 3$ nếu $q(b, 7) = 1$, và $f(q) = 5$ nếu $q(b, 7) = 0$. Khi đó $f(r) = f(q)$ khi $r \le q$ trong $D$, nên $x = [D, f]$ là một phần tử toàn cục của $\hat{\mathbb{N}}$ theo phần 1 của @prop:cotp-constant. Nó không bằng $\hat{n}$ nào. Dưới mỗi điều kiện không xác định tại $(b, 7)$, cả hai giá trị $3$ và $5$ đều xuất hiện, nên $f$ không là hằng trên sàng trù mật nào trên $\varnothing$. Tuy vậy mỗi điều kiện cưỡng bức
$$ (x = \hat{3} \wedge \hat{7} \in \gamma) \vee (x = \hat{5} \wedge \neg (\hat{7} \in \gamma)) . $$
Topos không biết $x$ là số cũ nào, nhưng nó biết rằng $x$ là một trong hai số.
:::

## Tiên đề chọn đúng

Một topos các bó không nhất thiết thỏa mãn tiên đề chọn. @ex:intl-group-choice cho một topos Boole trong đó một toàn cấu không có nghịch đảo phải. Topos các bó trên một tập sắp thứ tự bộ phận đối với tôpô trù mật hoạt động tốt hơn.

::: theorem thm:cotp-choice (Tiên đề chọn trong các bó trên một tập sắp thứ tự bộ phận) {lean="none: chương này không có liên kết với Lean"}
Cho $P$ là một tập sắp thứ tự bộ phận mà các phần tử của nó tạo thành một tập. Mỗi toàn cấu của $\mathsf{Sh}_{\neg\neg}(P)$ có một nghịch đảo phải. Vậy $\mathsf{Sh}_{\neg\neg}(P)$ thỏa mãn tiên đề chọn ngoại tại và tiên đề chọn nội tại (@def:intl-choice).
:::

::: proof
*Bước 1: các ánh xạ mở rộng tới bao đóng.* Giả sử $F$ và $Z$ là các bó, $A \subseteq F$ là một tiền bó con, và $\varphi \colon A \to Z$ là một ánh xạ. Ta khẳng định rằng $\varphi$ có đúng một mở rộng $\bar{\varphi} \colon \overline{A} \to Z$. Lấy $y \in \overline{A}(p)$. Tập $D_y$ các $q \le p$ mà $y|_q \in A(q)$ là một sàng trù mật trên $p$. Các phần tử $\varphi(y|_q)$ với $q \in D_y$ tạo thành một họ tương thích, vì $\varphi$ là tự nhiên. Gọi $\bar{\varphi}(y)$ là phần tử dán của họ này trong $Z$. Với $p' \le p$, cả $\bar{\varphi}(y)|_{p'}$ và $\bar{\varphi}(y|_{p'})$ đều là phần tử dán của cùng một họ trên sàng trù mật $D_{y|_{p'}}$. Vậy chúng bằng nhau, và $\bar{\varphi}$ là tự nhiên. Mỗi mở rộng trùng với $\varphi$ trên $D_y$, nên nó bằng $\bar{\varphi}$ vì $Z$ là tiền bó tách.

*Bước 2: bổ đề Zorn.* Giả sử $e \colon X \to Y$ là một toàn cấu. Xét các cặp $(U, s)$ gồm một bó con $U \subseteq Y$ và một ánh xạ $s \colon U \to X$ sao cho $e s(y) = y$ với mọi $y$. Sắp thứ tự các cặp này theo quan hệ mở rộng. Với một xích các cặp, hợp $V$ của các bó con là một tiền bó con, và các ánh xạ $s$ dán lại thành một ánh xạ trên $V$. Theo bước 1, ánh xạ này mở rộng tới $\overline{V}$, là một bó con theo @prop:shfs-subsheaves. Mở rộng đó vẫn thỏa mãn $e s(y) = y$: cả $e \bar{s}$ và phép bao hàm của $\overline{V}$ đều mở rộng phép bao hàm của $V$ vào $Y$. Vậy mỗi xích có một cận trên, và với xích rỗng ta lấy $V = \varnothing$. Theo bổ đề Zorn, có một cặp cực đại $(U, s)$.

*Bước 3: cặp cực đại xác định trên toàn bộ $Y$.* Giả sử rằng $U \neq Y$. Topos là Boole, nên $U$ có một phần bù $\neg U$ với $U \vee \neg U = Y$. Nếu $\neg U$ không có phần tử tại giai đoạn nào, thì $\neg U \le U$ và $U = Y$. Vậy có $y \in (\neg U)(p)$ với một $p$ nào đó. Theo phần 2 của @thm:shfs-epi, $e$ là toàn ánh địa phương, nên có $q \le p$ và $x \in X(q)$ với $e(x) = y|_q$. Tiền bó rỗng là một bó, vì sàng rỗng trên một điều kiện không trù mật. Vậy $U \wedge \neg U$ là rỗng, và $y|_r \notin U(r)$ với mọi $r \le q$.

Gọi $W$ là hợp của $U$ và tiền bó con có phần tử $y|_r$ tại mỗi $r \le q$ và không có phần tử nào ở chỗ khác. Định nghĩa $s'$ trên $W$ bằng $s$ trên $U$, và bằng $s'(y|_r) = x|_r$ với $r \le q$. Vậy $s'$ được định nghĩa tốt, vì hai phần của $W$ rời nhau. Ở đây ta dùng việc $P$ là một tập sắp thứ tự bộ phận: có nhiều nhất một mũi tên $r \to q$, nên $y|_r$ chỉ có một tạo ảnh $x|_r$. Khi đó $s'$ là tự nhiên, và $e s'(y|_r) = e(x)|_r = y|_r$. Theo bước 1, $s'$ mở rộng tới $\overline{W}$, như ở bước 2. Cặp $(\overline{W}, \bar{s}')$ nằm thực sự trên $(U, s)$, vì $y|_q \in \overline{W}(q)$ và $y|_q \notin U(q)$. Điều này mâu thuẫn với tính cực đại. Vậy $U = Y$, và $s$ là một nghịch đảo phải của $e$.

Một nghịch đảo phải $s$ của $e$ cho nghịch đảo phải $s^A$ của $e^A$, nên tiên đề chọn nội tại cũng đúng, như trong @sec:intl-choice.
:::

::: example ex:cotp-two-pieces (Một nghịch đảo phải dán từ hai mảnh)
Lấy $\gamma$ và $x$ từ @ex:cotp-glued, và gọi $Z$ là vật con của $\hat{\mathbb{N}}$ với
$$ Z = \{ z : (z = \hat{3} \wedge \hat{7} \in \gamma) \vee (z = \hat{5} \wedge \neg (\hat{7} \in \gamma)) \} . $$
Một điều kiện $p$ với $p(b, 7) = 1$ chỉ có phần tử $\hat{3}$ trong $Z(p)$, và một điều kiện $p$ với $p(b, 7) = 0$ chỉ có $\hat{5}$. Các điều kiện này là trù mật, nên $Z \to 1$ là một toàn cấu. Trên giá trị chân lý $U_{b, 7}$ của Mục 9.4, toàn cấu này có nghịch đảo phải với giá trị hằng $\hat{3}$. Đây là một cặp $(U, s)$ của bước 2, và phần bù $\neg U$ của nó là $V_{b, 7}$. Bước 3 lấy điều kiện $q = \{ (b, 7) \mapsto 0 \}$ và phần tử $\hat{5}$ của $Z(q)$. Tập dưới của $q$ là toàn bộ $V_{b, 7}$, nên $W = U_{b, 7} \cup V_{b, 7}$. Bây giờ $W$ chứa đúng các điều kiện xác định tại $(b, 7)$. Nó không chứa $\varnothing$, nhưng nó trù mật, nên $\overline{W} = 1$. Bước 1 mở rộng nghịch đảo phải tới toàn bộ $1$, và kết quả là phần tử toàn cục $x$.
:::

Với một nhóm $G$, topos các $G$-tập cũng là một topos các bó, trên một phạm trù có một vật. Bước 3 không còn đúng ở đó. Vật duy nhất có nhiều mũi tên đến chính nó, và $y \cdot g = y \cdot g'$ không cho $x \cdot g = x \cdot g'$. Trong topos Cohen, tiên đề chọn và việc $\mathsf{ICH}$ không đúng xảy ra cùng nhau. Nhưng topos này không phải là một mô hình của ETCS, vì nó không có đủ phần tử toàn cục. Mục 9.8 sửa điều này, và Mục 9.9 cho tính độc lập.

::: check chk:cotp-failure
Trong chứng minh của @thm:cotp-ch-fails, trường hợp $\mathrm{D}(X)$ dùng $\lvert B \rvert > 2^{\aleph_0}$ ở đâu? Bước nào không đúng nếu $B$ đếm được?
:::
