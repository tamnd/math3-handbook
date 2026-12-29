---
title: "Định lý và site"
source: content/F10-topos-theory/04-giraud/05-gira-site.md
source_hash: "d290e149"
translator: agent
reviewed_by: ""
---

Mục 4.2 đến 4.4 đã tìm ra năm tính chất của mỗi topos Grothendieck. Định lý Giraud nói rằng chúng là đủ. Mục này phát biểu định lý, dựng một site từ một tập sinh, và gửi mỗi vật đến một bó trên site này. Mục 4.6 kết thúc chứng minh.

## Phát biểu

Định lý sau là **định lý Giraud**.

::: theorem thm:gira-giraud (Định lý Giraud) {lean="none: Mathlib không có định lý này, và chương này không có liên kết với Lean"}
Một phạm trù nhỏ địa phương $\mathcal{E}$ là một topos Grothendieck khi và chỉ khi nó thỏa mãn năm điều kiện sau.

- (G1) $\mathcal{E}$ có các giới hạn hữu hạn.
- (G2) $\mathcal{E}$ có các đối tích nhỏ rời và ổn định.
- (G3) Mỗi quan hệ tương đương nội tại trong $\mathcal{E}$ là hữu hiệu.
- (G4) Mỗi toàn cấu trong $\mathcal{E}$ là một toàn cấu hữu hiệu, và kéo lùi của một toàn cấu theo một ánh xạ bất kỳ là một toàn cấu.
- (G5) $\mathcal{E}$ có một tập sinh các vật.

Khi đó với mỗi tập sinh $\mathcal{G}$, $\mathcal{E}$ tương đương với $\mathsf{Sh}(\mathcal{C}_{\mathcal{G}}, J_{\mathcal{G}})$ cho site mà @lem:gira-topology dựng từ $\mathcal{G}$.
:::

Các giả thiết không đòi hỏi đối giới hạn nào ngoài các tổng nhỏ và các thương của các quan hệ tương đương. Nói riêng, chúng không đòi hỏi một bộ đối cân bằng cho mỗi cặp ánh xạ. Mọi giới hạn nhỏ và mọi đối giới hạn nhỏ suy ra từ phép tương đương với các bó. @exr:gira-limits-direct dựng các bộ đối cân bằng mà không dùng định lý.

Các giả thiết cũng không đòi hỏi bộ phân loại vật con, và cũng không đòi hỏi các vật lũy thừa, là những thứ mà một topos Grothendieck có theo Chương 3. Chương 5 lại bắt đầu từ chúng.

SGA 4 liệt kê bốn điều kiện [@artingrothendieckverdier1972, Exposé IV, 1.1.2]. Đó là (G1), (G2), (G5), và một dạng của (G3) trong đó thương của mỗi quan hệ tương đương vẫn là một thương sau mỗi phép kéo lùi. Khi đó toàn bộ (G4) là một hệ quả của định lý, theo @thm:gira-exactness. Ta giữ (G4) làm giả thiết, vì chứng minh dùng nó ở nhiều bước.

*Chứng minh phần “chỉ khi”.* Cho $\mathcal{E}$ tương đương với $\mathsf{Sh}(\mathcal{C}, J)$ với một site nhỏ. Phạm trù các bó thỏa mãn (G1) đến (G4) theo Mục 4.3, và (G5) theo @ex:gira-generators. Một phép tương đương giữa các phạm trù giữ nguyên mỗi điều kiện trong năm điều kiện, và giữ nguyên tính nhỏ địa phương. Phần còn lại của mục này và Mục 4.6 chứng minh phần “khi”.

## Site của các vật sinh

Từ đây đến hết Mục 4.6, $\mathcal{E}$ là một phạm trù nhỏ địa phương thỏa mãn (G1) đến (G5), và $\mathcal{G}$ là một tập sinh. Một sàng $S$ trên $c$ trong một phạm trù con là toàn cấu đồng thời trong $\mathcal{E}$ nếu họ tất cả các mũi tên của $S$ là toàn cấu đồng thời trong $\mathcal{E}$, như ở Mục 4.4. Các ánh xạ thử $c \to Y$ chạy trên toàn bộ $\mathcal{E}$.

::: lemma lem:gira-topology (Tôpô của các sàng toàn cấu đồng thời) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{C}_{\mathcal{G}}$ là phạm trù con đầy của $\mathcal{E}$ có các vật là các vật của $\mathcal{G}$. Với $c$ trong $\mathcal{G}$, cho $J_{\mathcal{G}}(c)$ là tập các sàng trên $c$ trong $\mathcal{C}_{\mathcal{G}}$ là toàn cấu đồng thời trong $\mathcal{E}$. Khi đó $\mathcal{C}_{\mathcal{G}}$ là một phạm trù nhỏ, và $J_{\mathcal{G}}$ là một tôpô Grothendieck trên nó.
:::

::: proof
*Tính nhỏ.* Các vật tạo thành tập $\mathcal{G}$, và mỗi tập hom là một tập, vì $\mathcal{E}$ là nhỏ địa phương. Một hợp các tập được đánh chỉ số bởi tập $\mathcal{G} \times \mathcal{G}$ là một tập. Vậy các mũi tên tạo thành một tập, và mỗi $J_{\mathcal{G}}(c)$ là một tập các tập con của một tập. Trong chứng minh ta viết $\mathcal{C} = \mathcal{C}_{\mathcal{G}}$ và $J = J_{\mathcal{G}}$.

*Tính cực đại.* Sàng cực đại chứa $1_c$, và từ $x 1_c = y 1_c$ suy ra $x = y$.

*Tính ổn định.* Cho $S \in J(c)$ và $h \colon d \to c$ trong $\mathcal{C}$. Vì $S$ là toàn cấu đồng thời, ánh xạ $e \colon \coprod_{f \in S} \operatorname{dom} f \to c$ là một toàn cấu. Theo (G4), kéo lùi $P \to d$ của nó theo $h$ là một toàn cấu. Theo (G2), $P$ là tổng của các tích thớ $P_f = d \times_c \operatorname{dom} f$, với các phép chiếu $p_1 \colon P_f \to d$ và $p_2 \colon P_f \to \operatorname{dom} f$. Các vật này không nhất thiết nằm trong $\mathcal{G}$, vì $\mathcal{G}$ không nhất thiết có các tích thớ. Vậy ta phủ mỗi vật ấy: ánh xạ $\varepsilon_{P_f} \colon \coprod_{(B, b)} B \to P_f$ của Mục 4.4 là một toàn cấu theo (G5). Một tổng các toàn cấu là một toàn cấu, vì hai ánh xạ đi ra từ một tổng bằng nhau khi chúng trùng nhau trên mỗi hạng tử. Vậy hợp thành
$$ \coprod_{f \in S} \coprod_{(B, b)} B \to \coprod_{f \in S} P_f \to d $$
là một toàn cấu. Trên hạng tử của $(f, B, b)$ nó là $g = p_1 b \colon B \to d$, một mũi tên của $\mathcal{C}$, với $h g = f p_2 b \in S$. Vậy $g \in h^* S$. Do đó các mũi tên của $h^* S$ chứa một họ toàn cấu đồng thời, và $h^* S$ là toàn cấu đồng thời.

*Tính bắc cầu.* Cho $S \in J(c)$, và cho $R$ là một sàng trên $c$ sao cho $f^* R \in J(\operatorname{dom} f)$ với mỗi $f \in S$. Cho $x, y \colon c \to Y$ trùng nhau trên mỗi mũi tên của $R$. Với $f \in S$ và $k \in f^* R$ ta có $f k \in R$, nên $x f k = y f k$. Vì $f^* R$ là toàn cấu đồng thời, $x f = y f$. Vì $S$ là toàn cấu đồng thời, $x = y$. Vậy $R \in J(c)$.
:::

Chứng minh tính ổn định dùng (G2), (G4) và (G5). Nếu $\mathcal{G}$ đóng với các tích thớ, thì các phép chiếu $p_1 \colon P_f \to d$ đã tạo thành một họ toàn cấu đồng thời gồm các mũi tên của $\mathcal{C}$, và chỉ cần (G2) và (G4).

## Mỗi vật cho một bó

Với một vật $X$ của $\mathcal{E}$, cho $\Phi(X)(c) = \mathcal{E}(c, X)$ với $c$ trong $\mathcal{G}$, với phép hạn chế $x \cdot f = x f$. Một ánh xạ $u \colon X \to Y$ cho $\Phi(u)(x) = u x$. Đây là phép nhúng Yoneda của $\mathcal{E}$, hạn chế về các vật của $\mathcal{C}_{\mathcal{G}}$. Phần đầu của bổ đề sau là một quy tắc dán. Nó được dùng ba lần dưới đây.

::: lemma lem:gira-restricted-yoneda (Hàm tử Yoneda hạn chế) {lean="none: chương này không có liên kết với Lean"}
1. Cho $(a_i \colon A_i \to X)_{i \in I}$ là một họ toàn cấu đồng thời, trong đó $I$ là một tập và mỗi $A_i$ thuộc $\mathcal{G}$. Cho $y_i \colon A_i \to Y$ là các ánh xạ sao cho $y_i g = y_j h$ mỗi khi $B \in \mathcal{G}$, $g \colon B \to A_i$ và $h \colon B \to A_j$ thỏa mãn $a_i g = a_j h$. Khi đó có đúng một $u \colon X \to Y$ sao cho $u a_i = y_i$ với mỗi $i$.
2. Với mỗi $X$, $\Phi(X)$ là một bó trên $(\mathcal{C}_{\mathcal{G}}, J_{\mathcal{G}})$.
3. Hàm tử $\Phi \colon \mathcal{E} \to \mathsf{Sh}(\mathcal{C}_{\mathcal{G}}, J_{\mathcal{G}})$ là đầy đủ và trung thành.
4. Với $c$ trong $\mathcal{G}$, $\Phi(c)$ là tiền bó biểu diễn được $\mathsf{y}(c)$. Vậy tôpô $J_{\mathcal{G}}$ là dưới chính tắc.
:::

::: proof
1. Ánh xạ $a \colon \coprod_i A_i \to X$ là một toàn cấu, nên theo (G4) nó là một bộ đối cân bằng của cặp hạt nhân của nó. Theo @lem:gira-sum-pullback, cặp hạt nhân là tổng của các vật $P_{ij} = A_i \times_X A_j$, với các phép chiếu $p_{ij} \colon P_{ij} \to A_i$ và $p'_{ij} \colon P_{ij} \to A_j$. Cho $v \colon \coprod_i A_i \to Y$ bằng $y_i$ trên hạng tử $A_i$. Nó đối cân bằng cặp hạt nhân nếu $y_i p_{ij} = y_j p'_{ij}$ với mọi $i, j$. Với mỗi $b \colon B \to P_{ij}$ trong đó $B \in \mathcal{G}$, đặt $g = p_{ij} b$ và $h = p'_{ij} b$. Khi đó $a_i g = a_j h$, nên $y_i p_{ij} b = y_j p'_{ij} b$. Các ánh xạ $b$ này là toàn cấu đồng thời theo (G5), nên $y_i p_{ij} = y_j p'_{ij}$. Vậy $v = u a$ với đúng một $u$, và $u a_i = y_i$. Ánh xạ $u$ là duy nhất, vì $a$ là một toàn cấu.

2. Cho $S \in J_{\mathcal{G}}(c)$, và cho $(x_f)_{f \in S}$ là một họ tương thích cho $\Phi(X)$. Vậy $x_f \colon \operatorname{dom} f \to X$ và $x_f g = x_{f g}$. Áp dụng phần 1 cho họ các mũi tên $f \in S$, là họ toàn cấu đồng thời và được đánh chỉ số bởi một tập, với $y_f = x_f$. Nếu $f g = f' h$, thì $x_f g = x_{f g} = x_{f' h} = x_{f'} h$. Vậy có đúng một $u \colon c \to X$ sao cho $u f = x_f$ với mỗi $f \in S$. Ánh xạ $u$ này là phần tử dán duy nhất.

3. *Trung thành.* Nếu $u \neq u' \colon X \to Y$, thì theo (G5) có $a \colon A \to X$ với $A \in \mathcal{G}$ sao cho $u a \neq u' a$. Vậy $\Phi(u)$ và $\Phi(u')$ khác nhau tại phần tử $a$ của $\Phi(X)(A)$.

   *Đầy.* Cho $\tau \colon \Phi(X) \to \Phi(Y)$ là một ánh xạ giữa các bó. Áp dụng phần 1 cho họ tất cả các ánh xạ $a \colon A \to X$ với $A \in \mathcal{G}$, là họ toàn cấu đồng thời theo (G5) và được đánh chỉ số bởi một tập, với $y_a = \tau(a)$. Nếu $a g = a' h$, thì $\tau(a) g = \tau(a g) = \tau(a' h) = \tau(a') h$, vì $\tau$ là tự nhiên. Vậy $u a = \tau(a)$ với một $u \colon X \to Y$, và điều này nói rằng $\Phi(u) = \tau$.

4. Vì $\mathcal{C}_{\mathcal{G}}$ là một phạm trù con đầy, $\Phi(c)(d) = \mathcal{E}(d, c) = \mathcal{C}_{\mathcal{G}}(d, c)$. Theo phần 2 nó là một bó.
:::

@fig:gira-functors cho thấy hàm tử $\Phi$, và hàm tử $L$ theo chiều ngược lại mà Mục 4.6 dựng.

::: figure fig:gira-functors {fig=f10-gira-functors width=0.95}
(a) Phạm trù $\mathcal{E}$ với phạm trù con đầy nhỏ $\mathcal{C}_{\mathcal{G}}$ trên các vật sinh, và hai hàm tử $\Phi$ và $L$ giữa $\mathcal{E}$ và $\mathsf{Sh}(\mathcal{C}_{\mathcal{G}}, J_{\mathcal{G}})$. (b) Site của @ex:gira-two-site cho các vật sinh $1$ và $\mathbb{Z}/2$: mũi tên $\pi$ từ $\mathbb{Z}/2$ đến $1$, và hai ánh xạ từ $\mathbb{Z}/2$ đến chính nó. Chương trình tìm mọi ánh xạ giữa các $\mathbb{Z}/2$-tập đi giữa $1$ và $\mathbb{Z}/2$. Nó kiểm tra rằng có hai ánh xạ $\mathbb{Z}/2 \to \mathbb{Z}/2$, một ánh xạ $\mathbb{Z}/2 \to 1$, và không có ánh xạ $1 \to \mathbb{Z}/2$ nào.
:::

## Site cho các tập có một tác động của hai phần tử

::: example ex:gira-two-site (Các tập có một tác động của nhóm cấp hai)
Cho $\mathcal{E}$ là phạm trù các tập có một tác động của nhóm $\mathbb{Z}/2 = \{1, \sigma\}$. Nó là $\mathsf{PSh}(\mathsf{B} \mathbb{Z}/2)$, nên nó thỏa mãn (G1) đến (G5).

*Một vật sinh.* Cho $\mathcal{G} = \{\mathbb{Z}/2\}$, nhóm tác động trên chính nó. Một ánh xạ $\mathbb{Z}/2 \to X$ được xác định bởi ảnh của $1$, và ảnh này có thể là một phần tử bất kỳ. Vậy $\mathcal{G}$ sinh. Các ánh xạ $\mathbb{Z}/2 \to \mathbb{Z}/2$ là ánh xạ đồng nhất và ánh xạ $\sigma$ của tác động, nên $\mathcal{C}_{\mathcal{G}}$ lại là $\mathsf{B} \mathbb{Z}/2$. Một sàng khác rỗng trong một nhóm chứa một mũi tên khả nghịch, nên nó là cực đại. Sàng rỗng không là toàn cấu đồng thời, vì có hai ánh xạ $\mathbb{Z}/2 \to \mathbb{Z}/2$. Vậy $J_{\mathcal{G}}$ là tôpô tầm thường, và chứng minh trả lại $\mathcal{E} = \mathsf{PSh}(\mathsf{B} \mathbb{Z}/2)$.

*Hai vật sinh.* Cho $\mathcal{G} = \{1, \mathbb{Z}/2\}$, với tập một điểm $1$. Có một ánh xạ $\pi \colon \mathbb{Z}/2 \to 1$, và $\pi \sigma = \pi$. Không có ánh xạ $1 \to \mathbb{Z}/2$ nào, vì $\sigma$ không giữ cố định điểm nào của $\mathbb{Z}/2$. Các sàng trên $1$ là sàng rỗng, sàng $\{\pi\}$ và sàng cực đại. Sàng $\{\pi\}$ phủ, vì $\pi$ là toàn ánh, nên là một toàn cấu. Sàng rỗng không phủ $1$. Vậy một sàng phủ khi và chỉ khi nó khác rỗng. Đây là tôpô nguyên tử trên site $\mathcal{O}_G$ các quỹ đạo của nhóm rời rạc $G = \mathbb{Z}/2$, như trong @thm:shfs-continuous-g-sets.

Một bó $P$ trên site này có $P(1) \cong P(\mathbb{Z}/2)^{\sigma}$, tập các điểm bất động của $\sigma$. Một họ tương thích trên $\{\pi\}$ là một phần tử $x = x_\pi$ của $P(\mathbb{Z}/2)$ sao cho $x \cdot \sigma = x_{\pi \sigma} = x$, và nó có đúng một phần tử dán trong $P(1)$.
:::

::: check chk:gira-site
1. Trong bước tính ổn định của @lem:gira-topology, vì sao tích thớ $d \times_c \operatorname{dom} f$ được phủ bằng các vật sinh chứ không được dùng trực tiếp?
2. Vì sao $\mathcal{G}$ phải là một tập? Điều gì hỏng nếu $\mathcal{G}$ là lớp tất cả các vật của $\mathsf{Set}$?
3. Trong @ex:gira-two-site với hai vật sinh, tìm $\Phi(X)(1)$ và $\Phi(X)(\mathbb{Z}/2)$ cho $X = \mathbb{Z}/2 \sqcup 1$.
:::
