---
title: "Phép toàn ánh, rồi phép nhúng"
source: content/F10-topos-theory/08-lawvere-tierney/07-lawt-factorization.md
source_hash: "4ac37788"
translator: agent
reviewed_by: ""
---

Một ánh xạ giữa các tập $h \colon Y \to X$ là một toàn ánh lên ảnh $h(Y)$ của nó, tiếp theo là phép bao hàm của $h(Y)$ vào $X$. Một ánh xạ liên tục giữa các không gian phân tích được theo cùng cách đó, với tôpô không gian con trên $h(Y)$. Mục này chứng minh điều tương tự cho mỗi cấu xạ hình học, với topos con của toán tử của nó làm ảnh. @fig:lawt-factorization cho thấy cả hai trường hợp.

::: figure fig:lawt-factorization {fig=f10-lawt-factorization width=0.9}
Trên: một ánh xạ $h$ từ một không gian $Y$ có hai điểm đến một không gian $X$ có ba điểm, viết thành một toàn ánh lên $h(Y)$ tiếp theo là một phép bao hàm. Dưới: điều tương tự cho các topos các bó, với topos con của toán tử của $h$ ở giữa. Chương trình tính bao đóng của mỗi tập mở của $X$ đối với toán tử của $h$. Nó kiểm tra rằng các tập mở đóng đối với toán tử này tương ứng với các tập mở của $h(Y)$ với tôpô không gian con.
:::

## Các phép toàn ánh

::: definition def:lawt-surjection (Phép toàn ánh hình học) {lean="none: chương này không có liên kết với Lean"}
Một cấu xạ hình học $f \colon \mathcal{F} \to \mathcal{E}$ là một **phép toàn ánh hình học** nếu $f^\ast$ là trung thành.
:::

::: proposition prop:lawt-surjection (Các dạng của một phép toàn ánh) {lean="none: chương này không có liên kết với Lean"}
Với một cấu xạ hình học $f \colon \mathcal{F} \to \mathcal{E}$ có đơn vị $\eta$, các điều kiện sau là tương đương.

1. $f^\ast$ là trung thành.
2. Mỗi $\eta_X$ là một đơn cấu.
3. $f^\ast$ phản ánh đẳng cấu.
4. $f^\ast \colon \operatorname{Sub}(X) \to \operatorname{Sub}(f^\ast X)$ là đơn ánh với mỗi $X$.
5. Toán tử $j_f$ là $1_\Omega$.
:::

::: proof
(1) $\Leftrightarrow$ (2). Với $x \colon T \to X$, ánh xạ $\eta_X x$ tương ứng với $f^\ast x$ qua phép liên hợp, theo đẳng thức tam giác. Vậy $\eta_X x = \eta_X y$ khi và chỉ khi $f^\ast x = f^\ast y$.

(1) $\Rightarrow$ (3). Một hàm tử trung thành phản ánh các đơn cấu: nếu $f^\ast m$ là một đơn cấu và $m x = m y$, thì $f^\ast x = f^\ast y$, nên $x = y$. Tương tự, nó phản ánh các toàn cấu. Một topos là cân bằng (@prop:etop-balanced), nên một ánh xạ mà $f^\ast$ gửi đến một đẳng cấu là một đẳng cấu.

(3) $\Rightarrow$ (4). Cho $A, B \le X$ với $f^\ast A = f^\ast B$. Vì $f^\ast$ bảo toàn các tích thớ, $f^\ast (A \wedge B) = f^\ast A$. Vậy $f^\ast$ gửi $A \wedge B \rightarrowtail A$ đến một đẳng cấu, và $A \wedge B = A$. Tương tự, $A \wedge B = B$.

(4) $\Rightarrow$ (1). Cho $f^\ast x = f^\ast y$ với $x, y \colon T \to X$, và cho $E \rightarrowtail T$ là bộ cân bằng của chúng. Khi đó $f^\ast E$ là bộ cân bằng của $f^\ast x$ và $f^\ast y$, nên $f^\ast E = f^\ast T$. Theo (4), $E = T$, và $x = y$.

(4) $\Leftrightarrow$ (5). Theo @lem:lawt-operator-of-morphism, $f^\ast \overline{A} = f^\ast A$. Vậy (4) cho $\overline{A} = A$ với mỗi $A$. Ngược lại, nếu $f^\ast A = f^\ast B$, thì $\overline{A} = \eta_X^{-1}(f_\ast f^\ast A) = \overline{B}$, và (5) cho $A = B$.
:::

Các điểm cho ta các ví dụ. Cho $\mathcal{E}$ là một topos Grothendieck và $P$ là một tập các điểm của $\mathcal{E}$. Hàm tử $X \mapsto (p^\ast X)_{p \in P}$ vào $\mathsf{Set}^P$ bảo toàn các giới hạn hữu hạn, và nó có liên hợp phải $(S_p)_p \mapsto \prod_p p_\ast S_p$. Vậy nó là ảnh ngược của một cấu xạ hình học $\mathsf{Set}^P \to \mathcal{E}$. Cấu xạ này là một phép toàn ánh khi và chỉ khi $P$ tách các ánh xạ theo nghĩa của @def:gmor-enough-points.

## Phép phân tích

::: theorem thm:lawt-factorization (Phép toàn ánh, rồi phép nhúng) {lean="none: chương này không có liên kết với Lean"}
Cho $f \colon \mathcal{F} \to \mathcal{E}$ là một cấu xạ hình học với toán tử $j = j_f$. Khi đó $f \cong i g$, trong đó $i \colon \mathsf{Sh}_j(\mathcal{E}) \to \mathcal{E}$ là phép bao hàm và $g \colon \mathcal{F} \to \mathsf{Sh}_j(\mathcal{E})$ là một phép toàn ánh với $i g_\ast = f_\ast$. Nếu cũng có $f \cong e p$ với một phép toàn ánh $p \colon \mathcal{F} \to \mathcal{G}$ và một phép nhúng $e \colon \mathcal{G} \to \mathcal{E}$, thì có một phép tương đương $\varphi \colon \mathcal{G} \to \mathsf{Sh}_j(\mathcal{E})$ với $i \varphi \cong e$ và $\varphi p \cong g$.
:::

::: proof
*Sự tồn tại.* Theo @lem:lawt-operator-of-morphism, $f_\ast$ nhận giá trị trong $\mathsf{Sh}_j(\mathcal{E})$. Cho $g_\ast$ là $f_\ast$ với đích này và $g^\ast = f^\ast i$. Với một bó $S$ và một vật $G$ của $\mathcal{F}$,
$$ \mathcal{F}(f^\ast i S, G) \cong \mathcal{E}(i S, f_\ast G) = \mathsf{Sh}_j(\mathcal{E})(S, g_\ast G) , $$
nên $g^\ast \dashv g_\ast$. Hàm tử $g^\ast$ bảo toàn các giới hạn hữu hạn, vì $i$ và $f^\ast$ bảo toàn chúng. Khi đó $(i g)_\ast = f_\ast$, nên $(i g)^\ast \cong f^\ast$ theo @thm:adj-unique, và $i g \cong f$.

*Phép toàn ánh.* Cho $A, B$ là các vật con của một bó $S$ trong $\mathsf{Sh}_j(\mathcal{E})$, tức là các vật con trong $\mathcal{E}$ mà là bó, vì phép bao hàm là một liên hợp phải và bảo toàn các đơn cấu. Chúng đóng trong $S$ theo @prop:lawt-sheaf-facts. Nếu $g^\ast A = g^\ast B$, thì $f^\ast A = f^\ast B$, nên $\overline{A} = \eta_S^{-1}(f_\ast f^\ast A) = \overline{B}$, và $A = B$ vì cả hai đều đóng. Theo @prop:lawt-surjection, $g$ là một phép toàn ánh.

*Tính duy nhất.* Một đẳng cấu giữa các cấu xạ hình học mang đơn vị của cấu xạ này đến đơn vị của cấu xạ kia, nên nó không làm thay đổi toán tử. Đơn vị của $e p$ tại $X$ là $e_\ast (\eta^p_{e^\ast X}) \, \eta^e_X$ (@prop:adj-compose). Phép toàn ánh $p$ có toán tử $1_\Omega$, nên $(\eta^p_{e^\ast X})^{-1} (p_\ast p^\ast B) = B$ với mỗi $B \le e^\ast X$. Hàm tử $e_\ast$ bảo toàn các tích thớ, nên với $A \le X$
$$ \bigl( e_\ast \eta^p_{e^\ast X} \bigr)^{-1} \bigl( e_\ast p_\ast p^\ast e^\ast A \bigr) = e_\ast \bigl( (\eta^p_{e^\ast X})^{-1} (p_\ast p^\ast e^\ast A) \bigr) = e_\ast e^\ast A . $$
Vậy bao đóng của $A$ đối với $e p$ là $(\eta^e_X)^{-1} (e_\ast e^\ast A)$, bao đóng đối với $e$, và $j_e = j_f = j$. Theo @thm:lawt-embedding, $e_\ast$ là một phép tương đương $\varphi$ giữa $\mathcal{G}$ và $\mathsf{Sh}_j(\mathcal{E})$, với $i \varphi = e_\ast$. Khi đó $i \varphi p_\ast = e_\ast p_\ast \cong f_\ast = i g_\ast$, và $i$ là đầy đủ và trung thành, nên $\varphi p_\ast \cong g_\ast$.
:::

Với $f = 1_{\mathcal{E}}$, toán tử là $1_\Omega$, và cả hai thành phần của phép phân tích đều là cấu xạ đồng nhất. Với cấu xạ hình học từ topos tầm thường, $f_\ast$ gửi vật duy nhất đến $1$. Vậy $f_\ast f^\ast A = 1$, mỗi vật con là trù mật, và ảnh là topos con tầm thường của $\top \, !_\Omega$.

## Ảnh của một ánh xạ giữa các không gian

Cho $h \colon Y \to X$ là một ánh xạ liên tục, với $h^\ast \dashv h_\ast$ giữa $\mathsf{Sh}(X)$ và $\mathsf{Sh}(Y)$. Các vật con của $1$ trong $\mathsf{Sh}(X)$ là các tập mở của $X$ (@ex:shfs-closed-spaces). Ảnh trực tiếp của một tập mở $W$ của $Y$ là $h_\ast W (V) = W(h^{-1} V)$, tập này có một điểm khi $h^{-1} V \subseteq W$ và rỗng trong trường hợp còn lại. Vậy $h_\ast W$ là hợp của các tập mở $V$ với $h^{-1} V \subseteq W$. Theo phép liên hợp, $h^\ast U \le W$ khi và chỉ khi $U \le h_\ast W$, tức là khi $h^{-1} U \subseteq W$. Vậy $h^\ast U = h^{-1} U$. Bao đóng của $U$ trong $1$ đối với toán tử của $h$ là
$$ \overline{U} = h_\ast h^\ast U = \bigcup \{ V \text{ mở} : h^{-1} V \subseteq h^{-1} U \} , $$
tập mở lớn nhất $V$ với $h^{-1} V = h^{-1} U$. Các tập mở $U$ đóng đối với toán tử của $h$ tương ứng với các tập mở $h^{-1} U$ của $Y$ có dạng $h^{-1} V$. Do đó chúng tương ứng với các tập mở của $h(Y)$ với tôpô không gian con.

::: example ex:lawt-rationals (Các số hữu tỉ trên đường thẳng)
Cho $h \colon \mathbb{Q} \to \mathbb{R}$ là phép bao hàm. Khi đó $h^{-1} V = V \cap \mathbb{Q}$, và $\overline{U}$ là tập mở lớn nhất $V$ với $V \cap \mathbb{Q} = U \cap \mathbb{Q}$. Đây là phần trong của $U \cup (\mathbb{R} \setminus \mathbb{Q})$. Với $U = \mathbb{R} \setminus \{ \sqrt{2} \}$ ta được $\overline{U} = \mathbb{R}$: điểm vô tỉ $\sqrt{2}$ được lấp vào, và $U$ là trù mật. Với $U = \mathbb{R} \setminus \{0\}$, mỗi tập mở chứa $0$ đều giao $\mathbb{Q}$ tại $0$, nên $\overline{U} = U$ và $U$ là đóng. Toán tử lấp vào các lỗ vô tỉ và giữ nguyên các lỗ hữu tỉ. Các tập mở đóng đối với toán tử này tương ứng với các tập mở của $\mathbb{Q}$ qua $U \mapsto U \cap \mathbb{Q}$.
:::

::: check chk:lawt-factorization
Cho $h \colon \mathbb{Z} \to \mathbb{R}$ là phép bao hàm, với tôpô rời rạc trên $\mathbb{Z}$. Hãy tính bao đóng của một tập mở $U$ đối với toán tử của $h$. Những tập mở nào là đóng, và $\mathbb{R} \setminus \{\tfrac12\}$ có trù mật không?
:::
