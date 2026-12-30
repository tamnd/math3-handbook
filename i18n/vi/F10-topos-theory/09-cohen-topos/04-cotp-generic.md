---
title: "Vật con generic"
source: content/F10-topos-theory/09-cohen-topos/04-cotp-generic.md
source_hash: "f5d79960"
translator: agent
reviewed_by: ""
---

Trong mục này $B$ là một tập khác rỗng, và ta làm việc trong topos Cohen của $B$. Mỗi vị trí $(b, n)$ cho một giá trị chân lý, “điều kiện đặt $n$ vào tập mới thứ $b$”. Các giá trị chân lý này xác định một vật con của $\hat{B} \times \hat{\mathbb{N}}$, tức là một họ các tập con của $\hat{\mathbb{N}}$ với chỉ số $b$. Ta chứng minh rằng các tập trong họ này là mới và đôi một khác nhau.

## Một giá trị chân lý cho mỗi vị trí

Với $b \in B$ và $n \in \mathbb{N}$, đặt
$$ U_{b, n} = \{ p : p(b, n) = 1 \} , \qquad V_{b, n} = \{ p : p(b, n) = 0 \} . $$
Cả hai đều là tập dưới. Ta khẳng định rằng $U_{b, n}$ trù mật dưới $q$ khi và chỉ khi $q(b, n) = 1$. Nếu $q(b, n) = 1$, thì mỗi $r \le q$ thuộc $U_{b, n}$. Nếu $q(b, n) = 0$, thì không mở rộng nào của $q$ thuộc $U_{b, n}$. Nếu $q$ không xác định tại $(b, n)$, thì $q \cup \{ (b, n) \mapsto 0 \}$ không có mở rộng nào thuộc $U_{b, n}$. Vậy $U_{b, n}$ là một tập dưới chính quy, và theo cùng cách $V_{b, n}$ cũng vậy. Theo @thm:shfs-classifier, cả hai đều là phần tử của $\Omega(\varnothing)$.

Theo phần 3 của @prop:cotp-constant, $L \dashv \Gamma$, và $\Gamma(\Omega) = \Omega(\varnothing)$, vì $\varnothing$ là phần tử lớn nhất của tập sắp thứ tự bộ phận. Vậy hàm $(b, n) \mapsto U_{b, n}$ từ $B \times \mathbb{N}$ vào $\Gamma(\Omega)$ tương ứng với một ánh xạ $\chi \colon L(B \times \mathbb{N}) \to \Omega$. Ở đây $L(B \times \mathbb{N}) \cong \hat{B} \times \hat{\mathbb{N}}$. Gọi $G \rightarrowtail \hat{B} \times \hat{\mathbb{N}}$ là vật con mà $\chi$ phân loại. Gọi $g \colon \hat{B} \to P\hat{\mathbb{N}}$ là tên của nó (@def:etop-topos); khi đó $G = (g \times 1)^{-1}(\in)$. Vật con $G$ là **vật con generic** của topos Cohen. Với $b \in B$, phần tử $g(\hat{b})$ của $P\hat{\mathbb{N}}$ là *tập generic* với chỉ số $b$.

::: theorem thm:cotp-generic (Vật con generic) {lean="none: chương này không có liên kết với Lean"}
Trong topos Cohen của một tập khác rỗng $B$:

1. $p \Vdash \hat{n} \in g(\hat{b})$ khi và chỉ khi $p(b, n) = 1$, và $p \Vdash \neg (\hat{n} \in g(\hat{b}))$ khi và chỉ khi $p(b, n) = 0$.
2. Ánh xạ $g \colon \hat{B} \to P\hat{\mathbb{N}}$ là một đơn cấu.
3. Với mỗi $b \in B$ và mỗi $A \subseteq \mathbb{N}$, mỗi điều kiện cưỡng bức $g(\hat{b}) \neq \hat{A}$. Vậy $j \colon \widehat{\mathcal{P}(\mathbb{N})} \to P\hat{\mathbb{N}}$ không phải là một toàn cấu.
:::

::: proof
*1.* Song ánh của phép liên hợp gửi $\chi$ đến $\Gamma(\chi)$ hợp thành với đơn vị. Vậy $\chi$ gửi phần tử toàn cục $\widehat{(b, n)}$ đến $U_{b, n}$. Theo @thm:shfs-classifier, một phần tử $x$ tại $p$ nằm trong $G$ khi và chỉ khi $\chi(x)$ là sàng cực đại trên $p$. Hạn chế của $U_{b, n}$ về $p$ là $U_{b, n} \cap {\downarrow} p$, và nó là sàng cực đại khi và chỉ khi $p \in U_{b, n}$. Vậy $p \Vdash \langle \hat{b}, \hat{n} \rangle \in G$ khi và chỉ khi $p(b, n) = 1$. Vì $G = (g \times 1)^{-1}(\in)$, đây là khẳng định thứ nhất. Theo phần 4 của @prop:cotp-truth, $p$ cưỡng bức phủ định khi và chỉ khi không mở rộng nào của $p$ có giá trị 1 tại $(b, n)$. Điều này xảy ra khi và chỉ khi $p(b, n) = 0$, vì trong trường hợp ngược lại $p$ hoặc $p \cup \{ (b, n) \mapsto 1 \}$ có giá trị 1.

*2.* Ta dùng phần 5 của @cor:cotp-constants. Lấy $b \neq b'$, và giả sử rằng $q \Vdash g(\hat{b}) = g(\hat{b}')$. Điều kiện $q$ là hữu hạn, nên có một $n$ sao cho $(b, n)$ và $(b', n)$ nằm ngoài miền xác định của nó. Đặt $r = q \cup \{ (b, n) \mapsto 1, (b', n) \mapsto 0 \}$. Khi đó $r$ cưỡng bức $g(\hat{b}) = g(\hat{b}')$ theo phần 1 của @prop:cotp-truth, nên $g(\hat{b})$ và $g(\hat{b}')$ bằng nhau tại $r$. Theo phần 1, $r \Vdash \hat{n} \in g(\hat{b})$, nên $r \Vdash \hat{n} \in g(\hat{b}')$. Điều này mâu thuẫn với phần 1, vì $r(b', n) = 0$.

*3.* Giả sử rằng $q \Vdash g(\hat{b}) = \hat{A}$, và lấy $n$ sao cho $(b, n)$ nằm ngoài miền xác định của $q$. Nếu $n \in A$, đặt $r = q \cup \{ (b, n) \mapsto 0 \}$. Theo phần 6 của @cor:cotp-constants, $r \Vdash \hat{n} \in \hat{A}$, nên $r \Vdash \hat{n} \in g(\hat{b})$, trái với phần 1. Nếu $n \notin A$, đặt $r = q \cup \{ (b, n) \mapsto 1 \}$. Khi đó $r \Vdash \hat{n} \in g(\hat{b})$, nên $r \Vdash \hat{n} \in \hat{A}$, trái với phần 6 của @cor:cotp-constants. Vậy không điều kiện nào cưỡng bức $g(\hat{b}) = \hat{A}$, và theo phần 4 của @prop:cotp-truth mỗi điều kiện cưỡng bức phủ định của nó.

Nếu $j$ là một toàn cấu, thì $\forall v \; \exists a \; j(a) = v$ sẽ hằng đúng, theo phần 2 của @prop:intl-mono-epi. Tại $v = g(\hat{b})$, phần 3 của @cor:cotp-constants sẽ cho một điều kiện cưỡng bức $\hat{A} = g(\hat{b})$ với một $A$ nào đó.
:::

Mỗi điều kiện điền hữu hạn ô của một bảng có các hàng $b \in B$ và các cột $n \in \mathbb{N}$. Chứng minh của phần 2 và phần 3 dùng một ô nằm ngoài miền xác định của $q$, như @fig:cotp-generic cho thấy. Nhìn từ bên ngoài, không bao giờ có hàng nào của bảng được điền đầy đủ. Nhìn từ bên trong, mỗi hàng là một tập con của $\hat{\mathbb{N}}$.

::: figure fig:cotp-generic {fig=f10-cotp-generic width=0.8}
Bốn hàng $b_0, \dots, b_3$ và mười cột. Một điều kiện $p$ điền một vài ô: màu tối cho 1, màu trắng có khung cho 0. Ba ô nữa, có khung nét đứt, mở rộng $p$. Ở cột 6, hàng $b_0$ nhận 1 và hàng $b_1$ nhận 0, và điều này giữ cho hai hàng khác nhau. Ở cột 8, hàng $b_2$ nhận 0 mặc dù 8 là số chẵn, và điều này làm cho hàng $b_2$ khác tập các số chẵn. Chương trình kiểm tra rằng các ô này nằm ngoài miền xác định của $p$ và rằng chúng có các tác dụng đã nêu.
:::

## Hai phép tính

::: example ex:cotp-seven-eight (Giá trị chân lý của “7 thuộc và 8 không thuộc”)
Cố định $b$, và đặt $\gamma = g(\hat{b})$ và $\phi = (\hat{7} \in \gamma) \wedge \neg (\hat{8} \in \gamma)$. Một phép hội được đọc tại chính điều kiện đó, nên theo phần 1 của @thm:cotp-generic, $p \Vdash \phi$ khi và chỉ khi $p(b, 7) = 1$ và $p(b, 8) = 0$. Theo phần 4 của @prop:cotp-truth, $p \Vdash \neg \phi$ khi và chỉ khi không mở rộng nào của $p$ có hai giá trị này, tức là khi $p(b, 7) = 0$ hoặc $p(b, 8) = 1$. Điều kiện rỗng không cưỡng bức công thức nào trong hai công thức đó, nên cả $\phi$ lẫn $\neg\phi$ đều không hằng đúng, và giá trị chân lý của $\phi$ nằm thực sự giữa $0$ và $1$. Tuy vậy $\phi \vee \neg \phi$ hằng đúng: các điều kiện xác định tại $(b, 7)$ và $(b, 8)$ là trù mật, và mỗi điều kiện như vậy cưỡng bức $\phi$ hoặc $\neg\phi$.
:::

::: example ex:cotp-infinite (Tập generic là vô hạn và không có tập con cũ vô hạn nào)
Đặt $\gamma = g(\hat{b})$. Mỗi điều kiện cưỡng bức $\forall m \colon \hat{\mathbb{N}} \; \exists n \colon \hat{\mathbb{N}} \; (m < n \wedge n \in \gamma)$, trong đó $<$ là $L(<)$. Theo phần 2 và phần 3 của @cor:cotp-constants, với mỗi $m$, ta cần các điều kiện $r$ mà $r \Vdash \hat{m} < \hat{n} \wedge \hat{n} \in \gamma$ với một $n$ nào đó là trù mật. Cho trước $q$, lấy $n > m$ sao cho $(b, n)$ nằm ngoài miền xác định của $q$, và đặt $r = q \cup \{ (b, n) \mapsto 1 \}$.

Bây giờ cho $A \subseteq \mathbb{N}$ là một tập vô hạn. Khi đó mỗi điều kiện cưỡng bức $\neg (\hat{A} \subseteq \gamma)$, trong đó $\hat{A} \subseteq \gamma$ là $\forall n \, (n \in \hat{A} \Rightarrow n \in \gamma)$. Giả sử rằng $q \Vdash \hat{A} \subseteq \gamma$. Lấy $n \in A$ sao cho $(b, n)$ nằm ngoài miền xác định của $q$, và đặt $r = q \cup \{ (b, n) \mapsto 0 \}$. Khi đó $r$ cưỡng bức $\hat{n} \in \hat{A}$, nên nó cưỡng bức $\hat{n} \in \gamma$, trái với phần 1 của @thm:cotp-generic.
:::

Vậy $\gamma$ là vô hạn, nhưng nó không chứa tập cũ vô hạn nào. Trong $\mathsf{Set}$ mỗi tập con vô hạn của $\mathbb{N}$ chứa các tập con vô hạn đủ mọi loại. Topos không nói dối: các tập con vô hạn của $\gamma$ trong topos cũng là các tập mới, chẳng hạn chính $\gamma$.

::: check chk:cotp-generic
Lấy $b \neq b'$. Mô tả các điều kiện cưỡng bức $\hat{3} \in g(\hat{b}) \vee \hat{3} \in g(\hat{b}')$, và các điều kiện cưỡng bức phủ định của câu đó. Câu này có hằng đúng không?
:::
