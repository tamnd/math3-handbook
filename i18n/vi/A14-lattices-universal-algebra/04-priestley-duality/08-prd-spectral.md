---
title: "Không gian phổ"
source: content/A14-lattices-universal-algebra/04-priestley-duality/08-prd-spectral.md
source_hash: "2c631ca1"
translator: agent
reviewed_by: ""
---

Đối ngẫu của chính Stone cho các dàn phân phối dùng một tôpô và không dùng thứ tự. Các không gian của nó không phải là Hausdorff. Trong mục này, *compact* có nghĩa là mỗi phủ mở đều có một phủ con hữu hạn, như trong @def:tcpt-compact, và không đòi hỏi tiên đề tách nào. Một tập đóng là *bất khả quy* khi nó khác rỗng và không phải là hợp của hai tập con đóng thực sự.

::: definition def:prd-spectral-space (Không gian phổ) {lean="none: Mathlib has SpectralSpace and PrespectralSpace at commit fc4f59e577f; the tie waits for Math3/A14/Ch04Priestley.lean"}
Một **không gian phổ** là một không gian tôpô compact $X$ có các tính chất sau.

1. Mỗi tập đóng bất khả quy là bao đóng của một điểm, và chỉ có đúng một điểm như thế.
2. Các tập mở compact lập thành một cơ sở, và giao của hai tập mở compact là compact.
:::

Đây là định nghĩa của Stacks project [@stacksproject2026, Tag 08YG]. Ta gọi một không gian có tính chất 1 là *sober*. Cho $X$ là một không gian Priestley, và cho nó tôpô gồm các tập trên mở của nó. Các tập đóng của tôpô này là các tập dưới đóng của $X$. Bao đóng của $\{y\}$ là $\mathord{\downarrow} y$, tập này đóng theo @sec:prd-ordered-spaces. Vậy $x \le y$ khi và chỉ khi $x$ nằm trong bao đóng của $\{y\}$, và tôpô mới xác định thứ tự. @fig:prd-spectral vẽ một trường hợp nhỏ.

::: figure fig:prd-spectral {fig=a14-prd-spectral width=0.85}
Bên trái: không gian Priestley $\{x, y, z\}$ với tôpô rời rạc và thứ tự $x < y$, $x < z$. Bên phải: năm tập trên của nó, đó là các tập mở của tôpô phổ của nó. Bao đóng của $\{y\}$ là $\{x, y\}$.
:::

::: theorem thm:prd-spectral (Không gian phổ) {lean="none: Mathlib has SpectralSpace and PriestleySpace at commit fc4f59e577f and no form of this theorem; the tie waits for Math3/A14/Ch04Priestley.lean"}
1. Cho $X$ là một không gian Priestley. Các tập trên mở của nó lập thành một tôpô, và với tôpô này $X$ là một không gian phổ. Các tập mở compact của nó chính là các tập trên vừa mở vừa đóng.
2. Cho $Y$ là một không gian phổ. Cho nó tôpô sinh bởi các tập mở compact của nó và các phần bù của chúng, và đặt $x \le y$ khi $x$ nằm trong bao đóng của $\{y\}$. Khi đó $Y$ là một không gian Priestley, và các tập trên mở của nó là các tập mở của không gian phổ $Y$. Hai cách dựng ở 1 và 2 là ngược của nhau.
3. Một không gian là không gian phổ khi và chỉ khi nó đồng phôi với tập các iđêan nguyên tố của một vành giao hoán với tôpô Zariski.
:::

Ta chứng minh phần 1 và phần 2, và chỉ phát biểu phần 3.

::: proof
(1) Hợp và giao hữu hạn của các tập trên mở là các tập trên mở, nên chúng lập thành một tôpô. Các tập đóng của tôpô này là các tập dưới đóng của $X$. Một tập trên vừa mở vừa đóng là đóng trong không gian Priestley compact, nên nó compact trong không gian đó, và cũng compact trong tôpô thô hơn. Nói riêng, $X$, một tập trên vừa mở vừa đóng, là compact trong tôpô mới. Cho $O$ là một tập trên mở compact trong tôpô mới. Theo @cor:prd-clopen-basis, $O$ là hợp của các tập trên vừa mở vừa đóng nằm trong nó. Hữu hạn tập trong số đó phủ $O$, nên $O$ là một tập trên vừa mở vừa đóng. Vậy các tập mở compact là các tập trên vừa mở vừa đóng. Chúng lập thành một cơ sở theo @cor:prd-clopen-basis, và chúng đóng đối với phép giao.

Cho $Z$ là một tập đóng bất khả quy, tức là một tập dưới đóng khác rỗng. Cho $U$ và $V$ là hai tập trên vừa mở vừa đóng có giao khác rỗng với $Z$. Nếu $Z \cap U \cap V = \varnothing$, thì $Z = (Z \setminus U) \cup (Z \setminus V)$. Cả hai phần đều là tập dưới đóng. Chúng là các tập con thực sự của $Z$, vì $U$ và $V$ có giao khác rỗng với $Z$. Điều này mâu thuẫn với tính bất khả quy. Vậy $Z \cap U \cap V \ne \varnothing$. Cho $U_1, \dots, U_n$ là các tập trên vừa mở vừa đóng có giao khác rỗng với $Z$, với $n \ge 2$. Bằng quy nạp theo $n$, tập trên vừa mở vừa đóng $U_1 \cap \dots \cap U_{n-1}$ có giao khác rỗng với $Z$. Khi đó trường hợp hai tập cho $Z \cap U_1 \cap \dots \cap U_n \ne \varnothing$. Vậy các tập đóng $Z \cap U$, với $U$ chạy qua các tập trên vừa mở vừa đóng có giao khác rỗng với $Z$, có tính chất giao hữu hạn. Theo @thm:tcpt-fip, có một điểm $y$ nằm trong mọi tập đó, và $y \in Z$ khi lấy $U = X$.

Cho $c \in Z$. Nếu $c \not\le y$, có một tập trên vừa mở vừa đóng $U$ chứa $c$ và không chứa $y$. Tập này có giao khác rỗng với $Z$, nên $y \in U$, điều này sai. Vậy $Z \subseteq \mathord{\downarrow} y \subseteq Z$, và $Z$ là bao đóng của $\{y\}$. Nếu cũng có $Z = \mathord{\downarrow} z$, thì $y \le z \le y$, và $y = z$.

(2) Gọi $\mathcal{K}$ là tập các tập mở compact của $Y$. Các tập $\varnothing$ và $Y$ compact, và hợp của hai tập compact là compact. Cùng với tính chất 2, $\mathcal{K}$ là một dàn con bị chặn của tập lũy thừa của $Y$, nên nó phân phối. Với $y \in Y$, gọi $\varphi(y)$ là tập các $K \in \mathcal{K}$ chứa $y$. Nó chứa $Y$ và không chứa $\varnothing$, và $y \in K \cup K'$ cho $y \in K$ hoặc $y \in K'$. Vậy $\varphi(y)$ là một lọc nguyên tố của $\mathcal{K}$.

Một điểm $x$ nằm trong bao đóng của $\{y\}$ khi và chỉ khi mỗi tập mở chứa $x$ đều chứa $y$. Vì $\mathcal{K}$ là một cơ sở, điều này đúng khi và chỉ khi $\varphi(x) \subseteq \varphi(y)$. Vậy $x \le y$ khi và chỉ khi $\varphi(x) \subseteq \varphi(y)$.

Bao đóng của một điểm $y$ là bất khả quy. Thật vậy, nếu nó là hợp của hai tập đóng, thì một trong hai tập đó chứa $y$, nên chứa cả bao đóng. Nếu $\varphi(x) = \varphi(y)$, thì $x$ và $y$ có cùng bao đóng, và $x = y$ theo tính chất 1. Vậy $\varphi$ là đơn ánh, và $\le$ là một thứ tự bộ phận.

Ánh xạ $\varphi$ là toàn ánh lên $X(\mathcal{K})$. Cho $H$ là một lọc nguyên tố của $\mathcal{K}$. Gọi $Z$ là phần bù của hợp các tập $K \in \mathcal{K} \setminus H$; đây là một tập đóng. Mỗi $K \in H$ có giao khác rỗng với $Z$. Nếu không, tập compact $K$ nằm trong $K_1 \cup \dots \cup K_n$ với các $K_i \notin H$ nào đó. Khi đó $K = (K \cap K_1) \cup \dots \cup (K \cap K_n)$ nằm trong $H$. Vì $H$ là nguyên tố và thực sự, có ít nhất một $K \cap K_i$ nằm trong $H$, và do đó $K_i$ cũng vậy, điều này sai. Nói riêng $Z \ne \varnothing$, vì $Y \in H$.

Tập $Z$ là bất khả quy. Cho $Z \subseteq A \cup B$ với $A$ và $B$ đóng, và giả sử $a \in Z \setminus A$ và $b \in Z \setminus B$. Có một $K_a \in \mathcal{K}$ chứa $a$ và rời nhau với $A$, và có một $K_b \in \mathcal{K}$ chứa $b$ và rời nhau với $B$. Mỗi tập của $\mathcal{K} \setminus H$ rời nhau với $Z$, nên $K_a$ và $K_b$ nằm trong $H$. Khi đó $K_a \cap K_b \in H$ có giao khác rỗng với $Z$ tại một điểm nằm ngoài $A \cup B$, điều này sai. Vậy $Z \subseteq A$ hoặc $Z \subseteq B$.

Theo tính chất 1, $Z$ là bao đóng của một điểm $y$. Cho $K \in \mathcal{K}$. Nếu $K \in H$, thì tập mở $K$ có giao khác rỗng với $Z$, nên $y \in K$. Nếu $K \notin H$, thì $K$ rời nhau với $Z$, nên $y \notin K$. Vậy $\varphi(y) = H$.

Vậy $\varphi$ là một song ánh từ $Y$ lên $X(\mathcal{K})$ và là một đẳng cấu thứ tự. Nó biến mỗi $K \in \mathcal{K}$ thành $\widehat{K}$, và biến $Y \setminus K$ thành phần bù của $\widehat{K}$. Các tập này lập thành các tiền cơ sở của tôpô mới của $Y$ và của tôpô của $X(\mathcal{K})$. Vậy $\varphi$ là một phép đồng phôi, và $Y$ là một không gian Priestley theo @thm:prd-dual-space.

Theo @thm:prd-recover (1), chuyển qua $\varphi$, các tập trên vừa mở vừa đóng của $Y$ là các tập trong $\mathcal{K}$. Theo @cor:prd-clopen-basis, các tập trên mở là các hợp của các tập trên vừa mở vừa đóng. Các hợp này chính là các tập mở của không gian phổ $Y$.

Vậy áp dụng phần 1 sau phần 2 cho lại không gian phổ. Bây giờ cho $X$ là một không gian Priestley với tôpô $\tau$, và áp dụng phần 1 rồi đến phần 2. Thứ tự được khôi phục theo nhận xét trước @fig:prd-spectral. Các tập trên vừa mở vừa đóng và các phần bù của chúng sinh ra tôpô mới $\tau'$. Vậy $\tau' \subseteq \tau$, và $\tau'$ là Hausdorff theo chứng minh của @prop:prd-hausdorff. Theo @thm:tcpt-homeomorphism, ánh xạ đồng nhất từ $(X, \tau)$ lên $(X, \tau')$ là một phép đồng phôi, và $\tau' = \tau$.
:::

Theo @cor:prd-clopen-basis, với $X = X(L)$, các tập $\widehat{a}$ lập thành một cơ sở của tôpô ở phần 1.

::: corollary cor:prd-compact-open (Tập mở compact) {lean="none: Mathlib has SpectralSpace at commit fc4f59e577f and no form of this result; the tie waits for Math3/A14/Ch04Priestley.lean"}
Cho $L$ là một dàn phân phối bị chặn. Ánh xạ $a \mapsto \widehat{a}$ là một đẳng cấu từ $L$ lên dàn các tập mở compact của $X(L)$ với tôpô gồm các tập trên mở của nó.
:::

::: proof
Theo @thm:prd-spectral (1), các tập mở compact là các tập trên vừa mở vừa đóng. Bây giờ áp dụng @thm:prd-recover (1).
:::

Stone đã nghiên cứu không gian này cho một dàn có $0$ nhưng không nhất thiết có $1$. Ông dùng các iđêan nguyên tố của $L$ thay cho các lọc nguyên tố. Ông chứng minh rằng các tập đại diện cho các phần tử của $L$ chính là các tập mở compact. Ông cũng đặc trưng các không gian xuất hiện theo cách này [@stone1938, Theorems 15 and 16].

Cornish đã chứng minh phần 1 và phần 2, và ông chứng minh rằng hai cách dựng là các đẳng cấu phạm trù ngược của nhau. Ông dùng điều này để suy ra đối ngẫu của Priestley từ đối ngẫu của Stone [@cornish1975, Lemmas 2.1 and 2.2 and Theorem 2.3]. Gehrke và van Gool chứng minh cùng đẳng cấu này [@gehrkevangool2024, Theorem 6.4]. Các [[prime-ideal|iđêan nguyên tố]] của phần 3 là các iđêan nguyên tố của A4 (@def:rquo-prime-ideal). Stacks project nói rằng Hochster chứng minh phần 3 trong luận án của ông, và mục đó của Stacks project cũng dựa vào bài báo của ông [@hochster1969] [@stacksproject2026, Tag 08YF].

::: example ex:prd-two-point-spectrum (Một vành có hai iđêan nguyên tố)
Cố định một số nguyên tố $p$. Cho $R$ là vành các số hữu tỉ $m/n$ với $p \nmid n$. Mỗi $x \in R$ khác không có dạng $p^k u$ với ít nhất một $k \ge 0$ và ít nhất một phần tử khả nghịch $u$ của $R$. Thật vậy, viết $x = p^k m'/n$ với $p \nmid m'$ và $p \nmid n$, khi đó $n/m' \in R$. Cho $I$ là một iđêan khác không. Một phần tử $x = p^k u$ khác không trong $I$ cho $p^k = x u^{-1} \in I$. Lấy $k$ nhỏ nhất như thế. Mỗi phần tử $y = p^j v$ khác không trong $I$ cho $p^j \in I$, nên $j \ge k$ và $y \in p^k R$. Vậy $I = p^k R$.

Vành $R$ là một miền nguyên, nên $0$ là một iđêan nguyên tố. Iđêan $R = p^0 R$ không phải là iđêan thực sự. Cho $xy \in pR$. Nếu $x$ hoặc $y$ bằng $0$, thì phần tử đó nằm trong $pR$. Nếu không, viết $x = p^i u$ và $y = p^j v$. Khi đó $i + j \ge 1$, vì $pR$ không chứa phần tử khả nghịch nào. Vậy $x \in pR$ hoặc $y \in pR$, và $pR$ là nguyên tố. Với $k \ge 2$, iđêan $p^k R$ chứa $p \cdot p^{k-1}$ nhưng không chứa $p$ và cũng không chứa $p^{k-1}$, nên nó không nguyên tố. Vậy $R$ chỉ có đúng hai iđêan nguyên tố $0 \subseteq pR$.

Trong tôpô Zariski, các tập đóng là các tập $V(I)$ gồm các iđêan nguyên tố chứa một iđêan $I$. Vậy bao đóng của một iđêan nguyên tố $P$ là tập các iđêan nguyên tố chứa $P$. Thứ tự của @thm:prd-spectral (2) là quan hệ bao hàm ngược. Ở đây các tập đóng là $\varnothing$, $\{pR\}$ và tập gồm cả hai điểm. Vậy các tập mở là $\varnothing$, $\{0\}$ và tập gồm cả hai điểm. Đây là tôpô phổ của $X(\mathbf{3})$, xích $\mathord{\uparrow} 1 \subseteq \mathord{\uparrow} a$. Iđêan $0$ đóng vai trò của $\mathord{\uparrow} a$, và bao đóng của nó là toàn bộ không gian.
:::

::: check chk:prd-spectral

1. Trong tôpô phổ của @fig:prd-spectral, tập nào trong năm tập mở là compact?
2. Có không gian phổ nào có ít nhất hai điểm mà vừa Hausdorff vừa liên thông không?
:::
