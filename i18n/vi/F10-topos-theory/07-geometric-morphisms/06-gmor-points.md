---
title: "Điểm"
source: content/F10-topos-theory/07-geometric-morphisms/06-gmor-points.md
source_hash: "099b62a8"
translator: agent
reviewed_by: ""
---

Mục 7.1 đã tìm thấy thớ của một bó như ảnh ngược của một điểm. Mục này lấy chiều ngược lại làm định nghĩa, và tính các điểm của các topos tiền bó và của các không gian.

::: definition def:gmor-point (Điểm của topos) {lean="none: chương này không có liên kết với Lean"}
Một **điểm của topos** $\mathcal{E}$ là một cấu xạ hình học $p \colon \mathsf{Set} \to \mathcal{E}$. Các điểm và các phép biến đổi giữa chúng tạo thành phạm trù $\mathsf{Pt}(\mathcal{E}) = \mathsf{Geom}(\mathsf{Set}, \mathcal{E})$. Với một vật $X$, tập $X_p = p^\ast X$ là *thớ* của $X$ tại $p$.
:::

Với một topos Grothendieck $\mathsf{Sh}(\mathcal{C}, J)$, @thm:gmor-continuous làm cho $\mathsf{Pt}$ tương đương với $\mathsf{Flat}_J(\mathcal{C}, \mathsf{Set})$. Các vật của nó tạo thành một lớp, không phải một tập, nhưng mỗi hàm tử phẳng được xác định bởi các tập $A(c)$ và các ánh xạ $A(f)$.

## Điểm của các topos tiền bó

::: proposition prop:gmor-points-presheaf (Điểm của một topos tiền bó) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{C}$ là nhỏ.

1. $\mathsf{Pt}(\mathsf{PSh}(\mathcal{C}))$ tương đương với phạm trù các hàm tử $A \colon \mathcal{C} \to \mathsf{Set}$ có $\operatorname{el}(A)$ đối lọc và các phép biến đổi tự nhiên giữa chúng.
2. Điểm $\operatorname{ev}_c$ có ảnh ngược $P \mapsto P(c)$ tương ứng với $\mathcal{C}(c, -)$. Các phép biến đổi $\operatorname{ev}_c \Rightarrow \operatorname{ev}_{c'}$ tương ứng với các mũi tên $g \colon c' \to c$, qua $P(c) \to P(c')$, $x \mapsto x \cdot g$. Vậy $c \mapsto \operatorname{ev}_c$ là một hàm tử đầy đủ và trung thành $\mathcal{C}^{\mathrm{op}} \to \mathsf{Pt}(\mathsf{PSh}(\mathcal{C}))$.
:::

::: proof
Phần 1 là @thm:gmor-diaconescu cùng với @thm:gmor-filtering. Với phần 2, Mục 7.3 đã tìm được $P \otimes \mathcal{C}(c, -) \cong P(c)$. Theo bổ đề Yoneda, các phép biến đổi tự nhiên $\mathcal{C}(c, -) \Rightarrow \mathcal{C}(c', -)$ tương ứng với các phần tử của $\mathcal{C}(c', c)$, và $g$ tác động lên $P$ bằng phép hạn chế.
:::

::: example ex:gmor-points-examples (Điểm của bốn topos tiền bó)
1. *Đồ thị.* Cho $A \colon \mathbb{G} \to \mathsf{Set}$ là phẳng. Mũi tên duy nhất đi vào $V$ là $1_V$, nên (F2) cho hai phần tử của $A(V)$ làm chúng bằng nhau: $A(V)$ có nhiều nhất một phần tử. Với $a \in A(V)$, (F3) cho cặp $s, t$ không thỏa mãn nếu $A(s) a = A(t) a$, vì $s h \neq t h$ với mũi tên duy nhất $h$ đi vào $V$. Nếu $A(V) = \varnothing$, thì (F1) và (F2) làm cho $A(E)$ có đúng một điểm, và $A \cong \mathbb{G}(E, -)$. Nếu $A(V) = \{v\}$, thì (F2) làm cho mỗi cạnh bằng $A(s) v$ hoặc $A(t) v$, và hai cạnh này khác nhau, nên $A \cong \mathbb{G}(V, -)$. Vậy $\mathsf{Pt}(\mathsf{PSh}(\mathbb{G})) \simeq \mathbb{G}^{\mathrm{op}}$: điểm đỉnh, điểm cạnh, và các phép biến đổi nguồn và đích của Mục 7.1. Phép thử `TestGraphPoints` kiểm tra điều này cho các giá trị có nhiều nhất ba phần tử.
2. *Tập sắp thứ tự bộ phận.* Cho $P$ là một tập sắp thứ tự bộ phận, với một mũi tên $d \to c$ khi $d \leq c$. Các mũi tên song song thì bằng nhau, nên (F3) luôn đúng, và (F2) cho $a, a' \in A(c)$ cho $a = a'$. Vậy một hàm tử phẳng $A$ là tập $F$ các $c$ có $A(c) \neq \varnothing$. Tập này là một *bộ lọc*: nó khác rỗng, nó đóng lên trên, và hai phần tử bất kỳ của nó có một cận dưới trong $F$. Có một phép biến đổi $F \Rightarrow F'$, và khi đó có đúng một, khi và chỉ khi $F \subseteq F'$. Điểm $\operatorname{ev}_c$ là bộ lọc ${\uparrow} c$.
3. *Xích $\cdots < 2 < 1 < 0$.* Lấy $\mathbb{N}$ với một mũi tên $m \to n$ khi $m \geq n$, như trong các bài tập của Chương 6. Một tiền bó là một dãy $P(0) \to P(1) \to P(2) \to \cdots$. Các bộ lọc của phần 2 là các tập $\{0, \ldots, n\}$, cho $\operatorname{ev}_n$, và toàn bộ $\mathbb{N}$. Bộ lọc cuối cùng cho một điểm $p_\infty$ không phải là một giai đoạn. Theo @eq:gmor-tensor-elements, thớ của nó là $\operatorname{colim}_n P(n)$. Có một phép biến đổi $\operatorname{ev}_n \Rightarrow \operatorname{ev}_m$ khi và chỉ khi $n \leq m$, và có một phép biến đổi $\operatorname{ev}_n \Rightarrow p_\infty$ với mỗi $n$, ánh xạ vào đối giới hạn. Không có phép biến đổi nào đi ra từ $p_\infty$. Vậy trong $\mathsf{Pt}$, các điểm tạo thành xích $\operatorname{ev}_0 \to \operatorname{ev}_1 \to \operatorname{ev}_2 \to \cdots \to p_\infty$, với $p_\infty$ ở cuối. Theo thứ tự $\cdots < 2 < 1 < 0$ của các giai đoạn, $p_\infty$ là bộ lọc của một giai đoạn nằm dưới mọi giai đoạn, ở đầu trái mở. Không có giai đoạn nào ở đó, nên $p_\infty$ là điểm mới. @fig:gmor-chain-point vẽ điểm này.
4. *Nhóm.* Cho $G$ là một nhóm, để $\mathsf{PSh}(G)$ là topos các $G$-tập phải. Một hàm tử $A \colon G \to \mathsf{Set}$ là một tập $T$ với một tác động trái. (F1) nói rằng $T \neq \varnothing$, (F2) nói rằng tác động là bắc cầu, và (F3) nói rằng từ $g t = g' t$ suy ra $g = g'$. Vậy $T$ là một $G$-tập trái tự do và bắc cầu, đẳng cấu với $G$. Sai khác đẳng cấu, chỉ có một điểm, $\operatorname{ev}$, và ảnh ngược của nó quên tác động. Theo phần 2 của mệnh đề, các tự đồng cấu của nó là các ánh xạ $\tau^g(x) = x \cdot g$, với $\tau^g \tau^h = \tau^{h g}$. Vậy các phép biến đổi của điểm này tạo thành nhóm $G^{\mathrm{op}}$, và nhóm này đẳng cấu với $G$ qua $g \mapsto g^{-1}$. Với các $G$-tập trái, các ánh xạ $x \mapsto g \cdot x$ hợp thành như trong $G$.
:::

::: figure fig:gmor-chain-point {fig=f10-gmor-chain-point width=0.9}
Xích $\cdots \to 3 \to 2 \to 1 \to 0$ và các điểm của nó. Mỗi giai đoạn $n$ cho bộ lọc $\{0, \ldots, n\}$, vẽ thành một thanh. Toàn bộ xích là một bộ lọc nữa, điểm $p_\infty$. Bên dưới là tiền bó $P(n) = \{0, \ldots, n\}$ với các phép bao hàm: các thớ của nó tại các giai đoạn là hữu hạn, và thớ của nó tại $p_\infty$ là $\mathbb{N}$. Chương trình kiểm tra trên một xích độ dài $12$ rằng mỗi bộ lọc là một đoạn đầu, và rằng các thớ lớn thêm một điểm ở mỗi bước.
:::

## Điểm của các không gian

Một tập đóng $C$ của một không gian $X$ là *bất khả quy* nếu nó khác rỗng và giao của hai tập mở bất kỳ cùng gặp $C$ thì cũng gặp $C$.

::: definition def:gmor-sober (Không gian sober) {lean="none: chương này không có liên kết với Lean"}
Một không gian $X$ là một **không gian sober** nếu mỗi tập đóng bất khả quy là bao đóng của đúng một điểm.
:::

::: theorem thm:gmor-points-space (Điểm của một không gian) {lean="none: chương này không có liên kết với Lean"}
Cho $X$ là một không gian.

1. Một điểm $p$ của $\mathsf{Sh}(X)$ cho một ánh xạ khung $\varphi_p \colon \mathsf{Open}(X) \to \{0, 1\}$ với $p^\ast \mathsf{y}(U) \cong \mathsf{y}(\varphi_p(U))$. Điều này cho một tương đương giữa $\mathsf{Pt}(\mathsf{Sh}(X))$ và tập sắp thứ tự các ánh xạ khung này. Vậy $\varphi_p$ xác định $p$ sai khác một đẳng cấu duy nhất, và mỗi điểm chỉ có phép đồng nhất là tự đẳng cấu.
2. Các ánh xạ khung $\mathsf{Open}(X) \to \{0, 1\}$ tương ứng với các tập đóng bất khả quy $C$, qua quy tắc: $\varphi(U) = 1$ khi và chỉ khi $U$ gặp $C$.
3. Thớ tại $x \in X$ là điểm có $C = \overline{\{x\}}$. Ánh xạ từ $X$ vào các lớp đẳng cấu của các điểm là một song ánh khi và chỉ khi $X$ là sober.
4. Có một phép biến đổi $p \Rightarrow q$ khi và chỉ khi $C_p \subseteq C_q$. Với các thớ tại $x$ và $y$, điều này có nghĩa là $x \in \overline{\{y\}}$, và phép biến đổi là ánh xạ giữa các thớ $F_x \to F_y$.
:::

::: proof
*Phần 1.* $\{0, 1\}$ là khung của không gian một điểm, nên $\mathsf{Set} \simeq \mathsf{Sh}(\{0, 1\})$. Phép hợp thành với tương đương này cho $\mathsf{Pt}(\mathsf{Sh}(X)) \simeq \mathsf{Geom}(\mathsf{Sh}(\{0, 1\}), \mathsf{Sh}(\mathsf{Open}(X)))$. Bây giờ áp dụng @prop:gmor-frames.

*Phần 2.* Cho $\varphi$ là một ánh xạ khung và $W$ là hợp của các tập mở $U$ có $\varphi(U) = 0$. Khi đó $\varphi(W) = 0$, vì $\varphi$ bảo toàn các hợp. Vậy $\varphi(U) = 0$ khi và chỉ khi $U \subseteq W$, tức là khi $U$ không gặp $C = X \setminus W$. $C$ khác rỗng, vì $\varphi(X) = 1$. Nếu $U$ và $V$ gặp $C$, thì $\varphi(U \cap V) = \varphi(U) \wedge \varphi(V) = 1$, nên $U \cap V$ gặp $C$. Ngược lại, với một tập đóng bất khả quy $C$, quy tắc $\varphi_C(U) = 1$ khi $U$ gặp $C$ bảo toàn các hợp, bảo toàn phần tử lớn nhất vì $C \neq \varnothing$, và bảo toàn các giao hai phần tử nhờ tính bất khả quy. Hợp của các tập mở không gặp $C$ là $X \setminus C$, nên $C$ được khôi phục từ $\varphi_C$. Tập đóng rỗng bị loại ra: nó sẽ gửi $X$ đến $0$.

*Phần 3.* Hàm tử thớ của Mục 7.1 gửi $\mathsf{y}(U)$ đến thớ $\mathsf{y}(U)_x$; thớ này là $1$ khi $x \in U$ và là rỗng trong các trường hợp khác. Một tập mở gặp $\overline{\{x\}}$ khi và chỉ khi nó chứa $x$. Vậy điểm thớ có $C = \overline{\{x\}}$, và theo phần 1 và phần 2, ánh xạ $x \mapsto [\text{thớ tại } x]$ là ánh xạ $x \mapsto \overline{\{x\}}$ vào các tập đóng bất khả quy. Nó là một song ánh khi và chỉ khi $X$ là sober.

*Phần 4.* Theo phần 1, một phép biến đổi tồn tại khi và chỉ khi $\varphi_p \leq \varphi_q$, tức là khi mỗi tập mở gặp $C_p$ cũng gặp $C_q$. Điều này đúng khi $C_p \subseteq C_q$. Ngược lại, nếu $z \in C_p \setminus C_q$, thì tập mở $X \setminus C_q$ chứa $z$, nên nó gặp $C_p$ và không gặp $C_q$. Với các thớ, $\overline{\{x\}} \subseteq \overline{\{y\}}$ nghĩa là $x \in \overline{\{y\}}$. Khi đó mỗi tập mở chứa $x$ đều chứa $y$, và các mầm tại $x$ được ánh xạ thành các mầm tại $y$.
:::

::: example ex:gmor-sober-examples (Sober và không sober)
1. *Không gian Sierpiński* $S = \{0, 1\}$, với các tập mở $\varnothing$, $\{1\}$ và $S$. Các tập đóng của nó là $S$, $\{0\}$ và $\varnothing$. Cả hai tập đóng khác rỗng đều bất khả quy, $S = \overline{\{1\}}$ và $\{0\} = \overline{\{0\}}$, nên $S$ là sober. Tập mở nhỏ nhất chứa $0$ là $S$, nên $F_0 = F(S)$, và $F_1 = F(\{1\})$. Vì $0 \in \overline{\{1\}}$, có một phép biến đổi từ thớ tại $0$ đến thớ tại $1$, đó là phép hạn chế $F(S) \to F(\{1\})$. Không có phép biến đổi nào theo chiều ngược lại. Điều này khớp với mô tả $\mathsf{Sh}(S)$ như các ánh xạ giữa các tập trong @ex:gira-localic.
2. *Không gian Hausdorff.* Trong một không gian Hausdorff, một tập đóng bất khả quy chỉ có một điểm, vì hai điểm có các lân cận rời nhau. Vậy $\mathbb{R}$ và $\mathbb{Q}$ là sober, và các điểm của $\mathsf{Sh}(\mathbb{R})$ là các số thực. Trong $\mathbb{Q}$, đặt $\varphi(U) = 1$ khi $U$ chứa mọi số hữu tỉ của một khoảng nào đó quanh $\sqrt{2}$. Quy tắc này không cho một điểm. Các tập $U_n = \{ q : |q - \sqrt{2}| > 1/n \}$ phủ $\mathbb{Q}$, nên $\varphi$ bằng $1$ trên hợp của chúng, nhưng $\varphi(U_n) = 0$ với mỗi $n$.
3. *Tôpô đối hữu hạn.* Cho $Z$ là một tập vô hạn có các tập đóng là $Z$ và các tập hữu hạn. Mỗi điểm là đóng. Một tập hữu hạn có ít nhất hai điểm là hợp của hai tập đóng nhỏ hơn, nên nó không bất khả quy. Tập $Z$ là bất khả quy, vì hai tập mở khác rỗng đều là đối hữu hạn và gặp nhau. Nhưng $Z$ không là bao đóng của điểm nào. Vậy $Z$ không sober, và $\mathsf{Sh}(Z)$ có thêm một điểm, *điểm tổng quát* $\omega$, với $\varphi_\omega(U) = 1$ với mỗi $U$ khác rỗng. Thớ của nó là đối giới hạn của $F(U)$ trên các tập mở khác rỗng. Mỗi $x$ có một phép biến đổi $x \Rightarrow \omega$.
:::

@fig:gmor-sober vẽ ví dụ thứ nhất và ví dụ thứ ba.

::: figure fig:gmor-sober {fig=f10-gmor-sober width=0.9}
Bên trái: không gian Sierpiński, hai tập đóng bất khả quy của nó, và phép biến đổi từ thớ tại $0$ đến thớ tại $1$. Bên phải: một phần hữu hạn của tôpô đối hữu hạn trên một tập vô hạn, với các điểm đóng, và toàn bộ tập là một tập đóng bất khả quy nữa, điểm tổng quát. Chương trình liệt kê các tập đóng của không gian Sierpiński và của tôpô đối hữu hạn trên sáu điểm, và thử xem tập nào là bất khả quy. Trên sáu điểm, chỉ các tập một phần tử là bất khả quy. Toàn bộ tập vô hạn được thêm vào bằng tay.
:::

Với không gian rỗng, $\mathsf{Open}(\varnothing)$ có một phần tử, nên $0 = 1$ trong nó, và không có ánh xạ khung nào đi vào $\{0, 1\}$. Topos $\mathsf{Sh}(\varnothing)$ tương đương với $1$ và không có điểm nào.

::: check chk:gmor-points
Cho $X = \{a, b\}$ với các tập mở $\varnothing$, $\{a\}$ và $X$, và cho $F$ là bó với $F(X) = \{1, 2\}$, $F(\{a\}) = \{1\}$. Liệt kê các điểm của $\mathsf{Sh}(X)$, các thớ của $F$, và các phép biến đổi giữa các điểm.
:::
