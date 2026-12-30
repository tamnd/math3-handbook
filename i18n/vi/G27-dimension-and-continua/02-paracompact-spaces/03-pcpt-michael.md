---
title: "Định lý Michael"
source: content/G27-dimension-and-continua/02-paracompact-spaces/03-pcpt-michael.md
source_hash: "af339b32"
translator: agent
reviewed_by: ""
---

Để chứng minh rằng một không gian chính quy là paracompact, chỉ cần tìm những phủ mịn hơn yếu hơn theo một trong ba cách. Đây là định lý Michael năm 1953.

## Bốn điều kiện

::: theorem thm:pcpt-michael (Định lý Michael) {lean="none: Mathlib has ParacompactSpace but not the weaker refinement conditions; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Cho $X$ là một không gian chính quy. Bốn điều kiện sau là tương đương.

1. Mỗi phủ mở của $X$ có một phủ mịn hơn mở hữu hạn địa phương, tức là $X$ paracompact.
2. Mỗi phủ mở của $X$ có một phủ mịn hơn gồm các tập mở và σ-hữu hạn địa phương.
3. Mỗi phủ mở của $X$ có một phủ mịn hơn hữu hạn địa phương. Các tập của phủ mịn hơn này là những tập bất kỳ.
4. Mỗi phủ mở của $X$ có một phủ mịn hơn gồm các tập đóng và hữu hạn địa phương.
:::

Thứ tự của các điều kiện khác với thứ tự của Munkres, người chứng minh cùng sự tương đương này [@munkres2000, Lemma 41.3]. Engelking trình bày nó trong Mục 5.1 [@engelking1989]. Chỉ bước từ (3) sang (4) dùng tính chính quy.

Chứng minh có bốn bước. Bước (1) ⇒ (2) là hiển nhiên. Với (2) ⇒ (3), ta bỏ khỏi mỗi tập của họ thứ $n$ hợp của các họ trước đó. Với (3) ⇒ (4), ta lấy bao đóng, và tính chính quy làm cho các bao đóng này nhỏ. Với (4) ⇒ (1), ta mở rộng các tập đóng thành các tập mở nhờ một phủ đóng hữu hạn địa phương thứ hai.

::: proof
*(1) ⇒ (2).* Một họ hữu hạn địa phương là σ-hữu hạn địa phương.

*(2) ⇒ (3).* Cho $\mathcal{U}$ là một phủ mở và $\mathcal{V} = \bigcup_{n \ge 1} \mathcal{V}_n$ là một phủ mịn hơn mở, với mỗi $\mathcal{V}_n$ hữu hạn địa phương. Đặt $W_n = \bigcup \mathcal{V}_n$. Với $V \in \mathcal{V}_n$, đặt
$$ V' = V \setminus (W_1 \cup \dots \cup W_{n-1}) , $$
và cho $\mathcal{C}$ là họ tất cả các tập $V'$ như vậy (@fig:pcpt-michael). Mỗi $V'$ nằm trong $V$, nên nằm trong một tập của $\mathcal{U}$. Họ này phủ $X$: với $x \in X$, cho $n$ là chỉ số nhỏ nhất với $x \in W_n$, và chọn $V \in \mathcal{V}_n$ với $x \in V$; khi đó $x \in V'$. Họ này hữu hạn địa phương: cho $x \in X$, và chọn $n$ và $V \in \mathcal{V}_n$ với $x \in V$. Tập mở $V$ nằm trong $W_n$, nên nó không giao tập $V'$ nào sinh ra từ $\mathcal{V}_m$ với $m > n$. Với mỗi $m \le n$, điểm $x$ có một lân cận $N_m$ chỉ giao hữu hạn tập của $\mathcal{V}_m$. Vậy $V \cap N_1 \cap \dots \cap N_n$ là một lân cận của $x$ chỉ giao hữu hạn tập của $\mathcal{C}$.

*(3) ⇒ (4).* Cho $\mathcal{U}$ là một phủ mở. Với mỗi $x \in X$, chọn $U \in \mathcal{U}$ với $x \in U$, rồi nhờ tính chính quy, chọn một tập mở $W_x$ với $x \in W_x \subseteq \overline{W_x} \subseteq U$ (@prop:sax-regular-nbhd). Theo (3), phủ mở $\{ W_x \}$ có một phủ mịn hơn hữu hạn địa phương $\mathcal{C}$. Các bao đóng $\overline{C}$ với $C \in \mathcal{C}$ phủ $X$, chúng tạo thành một họ hữu hạn địa phương theo @lem:metz-closure-union, và mỗi $\overline{C}$ nằm trong một $\overline{W_x}$ nào đó, nên nằm trong một tập của $\mathcal{U}$.

*(4) ⇒ (1).* Cho $\mathcal{U}$ là một phủ mở, và theo (4), cho $\mathcal{B}$ là một phủ mịn hơn đóng hữu hạn địa phương của nó. Mỗi điểm có một lân cận mở chỉ giao hữu hạn tập của $\mathcal{B}$. Các lân cận này tạo thành một phủ mở; lại theo (4), cho $\mathcal{C}$ là một phủ mịn hơn đóng hữu hạn địa phương của phủ này. Khi đó mỗi $C \in \mathcal{C}$ chỉ giao hữu hạn tập của $\mathcal{B}$.

Với $B \in \mathcal{B}$, đặt
$$ E(B) = X \setminus \bigcup \{ C \in \mathcal{C} : C \cap B = \emptyset \} . $$
Hợp này là hợp của một họ hữu hạn địa phương các tập đóng, nên nó đóng (@lem:metz-closure-union), và $E(B)$ mở. Một điểm của $B$ không nằm trong tập $C$ nào không giao $B$, nên $B \subseteq E(B)$. Nếu $C \in \mathcal{C}$ không giao $B$ thì $C$ cũng không giao $E(B)$.

Với mỗi $B$, chọn $U(B) \in \mathcal{U}$ với $B \subseteq U(B)$, và đặt $D(B) = E(B) \cap U(B)$. Các tập $D(B)$ mở, nằm trong các tập của $\mathcal{U}$, và phủ $X$, vì $B \subseteq D(B)$ và $\mathcal{B}$ phủ $X$. Còn phải chỉ ra rằng họ $(D(B))_{B \in \mathcal{B}}$ hữu hạn địa phương.

Cho $x \in X$. Chọn một lân cận mở $N$ của $x$ chỉ giao hữu hạn tập $C_1, \dots, C_k$ của $\mathcal{C}$. Vì $\mathcal{C}$ phủ $X$, ta có $N \subseteq C_1 \cup \dots \cup C_k$. Nếu $N$ giao $D(B)$ thì có một $C_i$ giao $E(B)$, và do đó $C_i$ giao $B$. Mỗi $C_i$ chỉ giao hữu hạn tập $B$. Vậy $N$ giao $D(B)$ chỉ với hữu hạn $B$.
:::

::: figure fig:pcpt-michael {fig=g27-pcpt-michael width=0.95}
Bước (2) ⇒ (3) trên một đường thẳng. Phía trên: các khoảng mở của $\mathcal{V}_1$, $\mathcal{V}_2$ và $\mathcal{V}_3$, trong đó $\mathcal{V}_1$ không phủ. Phía dưới: các tập $V'$, trong đó mỗi khoảng của $\mathcal{V}_n$ mất phần bị $W_1 \cup \dots \cup W_{n-1}$ phủ. Các tập đã cắt không nhất thiết mở, và chúng vẫn phủ đường thẳng.
:::

Bước (4) ⇒ (1) không dùng tính chính quy, nên nó đúng trong mọi không gian. Bước (2) ⇒ (3) tạo ra các tập không mở, và bước (3) ⇒ (4) sửa điều này bằng các bao đóng; tính chính quy được dùng ở chỗ đó.

## Một ứng dụng đầu tiên

Một không gian chính quy trong đó mỗi phủ mở có một phủ con đếm được là paracompact. Thật vậy, một phủ con đếm được $\{ U_1, U_2, \dots \}$ là một phủ mịn hơn mở, và nó σ-hữu hạn địa phương, vì mỗi họ $\{ U_n \}$, một họ chỉ gồm một tập, là hữu hạn địa phương. Điều kiện (2) được thỏa, nên không gian là paracompact. Mục 2.5 áp dụng điều này cho đường thẳng Sorgenfrey.

Định lý Michael cũng làm ngắn chứng minh của @thm:metz-stone trong G1. Phần (b) của chứng minh đó chỉ ra rằng với mỗi $n$, các tập $V_{\alpha, n}$ tạo thành một họ rời rạc, nên phủ mịn hơn là σ-rời rạc. Nhờ điều kiện (2), có thể bỏ phần (a) và điều kiện 2 của các tâm.

::: check chk:pcpt-michael
1. Trong bước (2) ⇒ (3), vì sao cần lân cận $V \cap N_1 \cap \dots \cap N_n$, mà không chỉ $N_n$?
2. Những điều kiện nào trong bốn điều kiện không được thỏa với không gian $[0, \omega_1)$ của @prop:pcpt-omega-one, một không gian chính quy?
3. Chứng minh của (3) ⇒ (4) dùng sự kiện bao đóng của các tập của một họ hữu hạn địa phương tạo thành một họ hữu hạn địa phương ở chỗ nào?
:::
