---
title: "Một topos trong đó giả thuyết đúng"
source: content/F10-topos-theory/09-cohen-topos/07-cotp-collapse.md
source_hash: "d10be027"
translator: agent
reviewed_by: ""
---

Topos Cohen thêm nhiều tập con mới của $\mathbb{N}$. Một tập sắp thứ tự bộ phận khác hoàn toàn không thêm tập con mới nào của $\mathbb{N}$, nhưng thêm một ánh xạ từ $\omega_1$ lên các tập con cũ. Trong topos của nó, $\mathsf{ICH}$ đúng, bất kể kích thước của $2^{\aleph_0}$ trong $\mathsf{Set}$ là bao nhiêu. Điểm then chốt là các điều kiện là đếm được, nên một xích đếm được các điều kiện có một cận dưới.

## Tập sắp thứ tự bộ phận làm sụp

::: definition def:cotp-collapse (Topos làm sụp) {lean="none: chương này không có liên kết với Lean"}
*Tập sắp thứ tự bộ phận làm sụp* $\operatorname{Fn}(\omega_1, \mathcal{P}(\mathbb{N}), \omega_1)$ là tập các hàm bộ phận $p$ từ $\omega_1$ vào $\mathcal{P}(\mathbb{N})$ có miền xác định đếm được, với $q \le p$ khi $q \supseteq p$. Topos $\mathsf{Sh}_{\neg\neg}(\operatorname{Fn}(\omega_1, \mathcal{P}(\mathbb{N}), \omega_1))$ là **topos làm sụp** (collapse topos).
:::

Cho $q_0 \ge q_1 \ge q_2 \ge \cdots$ là một xích các điều kiện. Hợp $q = \bigcup_n q_n$ là một hàm, vì các $q_n$ trùng nhau tại nơi mà hai trong số chúng cùng xác định. Miền xác định của nó là một hợp đếm được các tập đếm được, nên nó đếm được theo @thm:crd-union-bound. Vậy $q$ là một điều kiện nằm dưới mọi $q_n$. Một tập sắp thứ tự bộ phận trong đó mỗi dãy giảm có một cận dưới được gọi là *$\sigma$-đóng*. Tập sắp thứ tự bộ phận Cohen không có tính chất này: các điều kiện $\{(b, i) \mapsto 0 : i < n\}$ không có mở rộng chung nào với miền xác định hữu hạn.

Mọi kết quả của Mục 9.3, trừ phần 4 của @prop:cotp-constant, đúng với mỗi tập sắp thứ tự bộ phận khác rỗng, nên chúng đúng ở đây.

::: lemma lem:cotp-closed (Không có tập con mới nào của các số tự nhiên) {lean="none: chương này không có liên kết với Lean"}
Trong topos làm sụp, ánh xạ $j \colon \widehat{\mathcal{P}(\mathbb{N})} \to P\hat{\mathbb{N}}$ là một đẳng cấu.
:::

::: proof
Theo phần 6 của @cor:cotp-constants, $j$ là một đơn cấu. Để chứng minh $j$ là một toàn cấu, ta dùng phần 2 của @prop:intl-mono-epi. Theo phần 4 của @prop:cotp-truth, chỉ cần $q \Vdash \exists a \; j(a) = X$ với mỗi điều kiện $q$ và mỗi $X \in P\hat{\mathbb{N}}(q)$. Theo phần 2 của @prop:cotp-truth và phần 3 của @cor:cotp-constants, ta phải tìm, dưới mỗi $q' \le q$, một điều kiện $r$ cưỡng bức $j(\hat{A}) = X$ với một $A \subseteq \mathbb{N}$ nào đó.

Đặt $r_0 = q'$. Theo phần 5 của @prop:cotp-truth, mỗi $r_n$ có một mở rộng cưỡng bức $\hat{n} \in X$ hoặc $\neg (\hat{n} \in X)$. Dùng tiên đề chọn, với mỗi $n$ ta lấy một $r_{n+1} \le r_n$ như vậy. Gọi $r$ là một cận dưới của xích, và gọi $A$ là tập các $n$ mà $r \Vdash \hat{n} \in X$. Lấy $n \notin A$. Nếu $r_{n+1}$ cưỡng bức $\hat{n} \in X$, thì $r$ cũng vậy, theo phần 1 của @prop:cotp-truth. Vậy $r_{n+1}$ cưỡng bức $\neg (\hat{n} \in X)$, và $r$ cũng vậy. Theo phần 6 của @cor:cotp-constants và phần 4 của @prop:cotp-truth, $r$ cưỡng bức $\hat{n} \in j(\hat{A})$ với $n \in A$ và cưỡng bức $\neg (\hat{n} \in j(\hat{A}))$ với $n \notin A$. Vậy $r$ cưỡng bức $\hat{n} \in j(\hat{A}) \Leftrightarrow \hat{n} \in X$ với mỗi $n$. Theo phần 2 của @cor:cotp-constants, $r$ cưỡng bức điều đó với mọi $n \colon \hat{\mathbb{N}}$, và theo tính ngoại diên (phần 2 của @prop:intl-comprehension) $r$ cưỡng bức $j(\hat{A}) = X$. Vậy $j$ là một toàn cấu, và là một đẳng cấu theo @cor:shfs-balanced.
:::

Bổ đề nói rằng topos làm sụp chỉ có các tập con cũ của $\mathbb{N}$. Chứng minh quyết định lần lượt từng mệnh đề $n \in X$, và xích các quyết định có một cận dưới. @fig:cotp-collapse cho thấy một xích như vậy.

::: figure fig:cotp-collapse {fig=f10-cotp-collapse width=0.85}
Mười hai vị trí $0, \dots, 11$ của $\omega_1$ và bốn điều kiện $q_0 \ge q_1 \ge q_2 \ge q_3$, mỗi điều kiện một hàng. Một chữ cái trong một ô chỉ tập con của $\mathbb{N}$ mà điều kiện đặt tại vị trí đó. Mỗi hàng giữ các chữ cái của hàng trên nó và thêm một vài chữ cái, và $q_{n+1}$ quyết định “$n \in X$”. Hàng cuối cùng là hợp $q$ của xích. Nó là một hàm, nó mở rộng mọi hàng, và nó không có vị trí nào mà không hàng nào có.
:::

## Ánh xạ generic từ omega một

Với $\alpha < \omega_1$ và $A \subseteq \mathbb{N}$, đặt $V_{\alpha, A} = \{ p : p(\alpha) = A \}$. Như ở Mục 9.4, $V_{\alpha, A}$ trù mật dưới $q$ khi và chỉ khi $q(\alpha) = A$, nên nó là một tập dưới chính quy. Gọi $F \rightarrowtail \hat{\omega}_1 \times \widehat{\mathcal{P}(\mathbb{N})}$ là vật con có ánh xạ phân loại tương ứng với $(\alpha, A) \mapsto V_{\alpha, A}$ qua $L \dashv \Gamma$. Như trong phần 1 của @thm:cotp-generic, $p \Vdash \langle \hat{\alpha}, \hat{A} \rangle \in F$ khi và chỉ khi $p(\alpha) = A$.

::: theorem thm:cotp-ch-holds (Giả thuyết continuum đúng trong topos làm sụp) {lean="none: chương này không có liên kết với Lean"}
Trong topos làm sụp:

1. $F$ là đồ thị của một toàn cấu $f_0 \colon \hat{\omega}_1 \to \widehat{\mathcal{P}(\mathbb{N})}$, và $f = j f_0 \colon \hat{\omega}_1 \to P\hat{\mathbb{N}}$ có một nghịch đảo phải $k$.
2. $\mathsf{ICH}$ đúng.
:::

::: proof
*1.* Ta dùng phần 2 của @cor:cotp-constants cho các biến có kiểu hằng. Với mỗi $\alpha$, các điều kiện xác định tại $\alpha$ là trù mật, và mỗi điều kiện $p$ như vậy cưỡng bức $\langle \hat{\alpha}, \widehat{p(\alpha)} \rangle \in F$. Nếu $A \neq A'$, không điều kiện nào cưỡng bức cả $\langle \hat{\alpha}, \hat{A} \rangle \in F$ lẫn $\langle \hat{\alpha}, \hat{A}' \rangle \in F$. Vậy mỗi điều kiện cưỡng bức $\exists ! y \; \langle \hat{\alpha}, y \rangle \in F$, và @thm:intl-unique-choice cho một ánh xạ $f_0$ có đồ thị $F$. Với mỗi $A$ và $q$, miền xác định của $q$ là đếm được, nên có một $\alpha < \omega_1$ nằm ngoài miền đó. Khi đó $q \cup \{ \alpha \mapsto A \}$ cưỡng bức $\langle \hat{\alpha}, \hat{A} \rangle \in F$. Vậy $\forall y \, \exists x \, \langle x, y \rangle \in F$ là hằng đúng, và $f_0$ là một toàn cấu theo @prop:intl-mono-epi. Theo @lem:cotp-closed, $f$ là một toàn cấu, và @thm:cotp-choice cho một nghịch đảo phải $k$, với $f k = 1$.

*2.* Với mỗi $\beta < \omega_1$, tập $\{ \delta : \delta \le \beta \}$ đếm được và không rỗng. Dùng tiên đề chọn, lấy $e \colon \omega_1 \times \mathbb{N} \to \omega_1$ sao cho với mỗi $\beta$, $n \mapsto e(\beta, n)$ là một ánh xạ lên tập đó. Ta chọn $e$ bên ngoài topos và dùng nó bên trong dưới dạng ánh xạ $L(e)$. Trong $\mathsf{Set}$ các câu sau là đúng, với $\le$ là thứ tự của $\omega_1$:
$$ \begin{aligned} &\forall \beta \; \forall \delta \; \bigl( \delta \le \beta \Rightarrow \exists n \; e(\beta, n) = \delta \bigr) , \\ &\forall \beta \; \forall \delta \; ( \delta \le \beta \vee \beta \le \delta ) . \end{aligned} $$
Theo phần 4 của @cor:cotp-constants, chúng hằng đúng trong topos với $L(e)$ và $L(\le)$. Topos là Boole, nên luật bài trung đúng theo @prop:intl-excluded-middle. Ta suy dẫn $\mathsf{ICH}$ từ các sự kiện này và $f k = 1$, và tính đúng đắn (@thm:intl-soundness) hoàn tất chứng minh.

Cố định $X \colon PP\hat{\mathbb{N}}$. Theo luật bài trung, $\exists \beta \; \forall u \in X \; k(u) \le \beta$ hoặc phủ định của nó đúng.

*Trường hợp bị chặn.* Lấy một $\beta$ như vậy, và đặt $R = \{ \langle n, u \rangle : u \in X \wedge k(u) = e(\beta, n) \}$ theo tiên đề tách (@prop:intl-comprehension). Nếu $\langle n, u \rangle, \langle n, u' \rangle \in R$, thì $k(u) = k(u')$, nên $u = f k(u) = f k(u') = u'$. Nếu $u \in X$, thì $k(u) \le \beta$, nên $k(u) = e(\beta, n)$ với một $n$ nào đó, và $\langle n, u \rangle \in R$. Vậy $R$ là nhân chứng cho $\mathrm{C}(X)$.

*Trường hợp không bị chặn.* Theo luật bài trung và câu thứ hai, mỗi $\beta$ có một $u \in X$ nào đó với $\beta \le k(u)$. Đặt $S = \{ \langle \langle u, n \rangle, v \rangle : u \in X \wedge v = f(e(k(u), n)) \}$. Nó đơn trị và xác định trên toàn bộ $X \times \hat{\mathbb{N}}$. Lấy $v \colon P\hat{\mathbb{N}}$, và lấy $u \in X$ với $k(v) \le k(u)$. Câu thứ nhất cho $n$ với $e(k(u), n) = k(v)$, nên $f(e(k(u), n)) = f k(v) = v$. Vậy $S$ là nhân chứng cho $\mathrm{D}(X)$.
:::

Tên gọi *làm sụp* đến từ lý thuyết tập hợp. Ở đó cùng tập sắp thứ tự bộ phận này làm cho $2^{\aleph_0}$ bằng $\aleph_1$, vì nó thêm một ánh xạ từ $\omega_1$ lên các số thực cũ và không thêm số thực mới nào. Ở đây phần 1 nói điều này bên trong topos, và phần 2 hoàn toàn không cần số học bản số. Tiên đề chọn, qua nghịch đảo phải $k$, thay thế thứ tự tốt của các số thực mà một chứng minh trong $\mathsf{Set}$ sẽ dùng.

::: check chk:cotp-collapse
Vì sao chứng minh của @lem:cotp-closed không còn đúng với tập sắp thứ tự bộ phận Cohen? Chỉ ra bước dùng cận dưới của xích.
:::
