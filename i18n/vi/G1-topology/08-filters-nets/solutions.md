---
title: Lời giải
source: content/G1-topology/08-filters-nets/solutions.md
source_hash: "8e835b94"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fil-sequences
1. Có, tới số thứ tự vô hạn đầu tiên $\omega$. Một lân cận của $\omega$ chứa một khoảng $(\beta, \omega]$ với $\beta$ hữu hạn, và nó chứa mỗi $n > \beta$.
2. Có. Nó thỏa tiên đề đếm được thứ nhất theo @exr:sax-well-ordered-1c, nên nó là một không gian dãy theo @prop:fil-first-countable-sequential.
3. Trong $X$, mỗi dãy hội tụ tới mỗi điểm, vì $X$ là tập mở khác rỗng duy nhất. Vậy một tập đóng theo dãy chứa một điểm $a$ thì chứa mỗi giới hạn của dãy hằng $a$, tức là mỗi điểm. Các tập đóng theo dãy là $\emptyset$ và $X$, đó chính là các tập đóng, nên $X$ là một không gian dãy.
:::

::: answer chk:fil-nets
1. Có: hai khoảng mở quanh $0$ gặp nhau theo một khoảng mở quanh $0$, và khoảng này là một cận trên. Nó không được sắp thứ tự toàn phần, vì $(-1, 2)$ và $(-2, 1)$ không chứa nhau.
2. Có. Với $n_0 \ge 1$, mỗi $t \ge n_0$ có $\lfloor t \rfloor \ge n_0$. Lưới con không hội tụ, vì $y_t = \lfloor t \rfloor$ không bị chặn.
3. Điểm $x_{d_0}$ nằm trong $X$, và $X$ là một lân cận của $x$.
:::

::: answer chk:fil-filters
1. Có: $[x, x + \varepsilon) \cap [x, x + \delta) = [x, x + \min(\varepsilon, \delta))$. Các tập này tạo thành một cơ sở lân cận tại $x$ trong đường thẳng Sorgenfrey, nên chúng sinh ra bộ lọc lân cận của $x$ trong $\mathbb{R}_{\ell}$.
2. Không cho cả hai câu. Với một điểm $x$, lân cận $(x - 1, x + 1)$ không gặp phần tử $(x + 1, \infty)$ của $\mathcal{F}$. Vậy $x$ không phải là một điểm tụ, và do đó không phải là một giới hạn.
3. Các khoảng $[0, \delta)$ với $\delta > 0$. Mỗi khoảng thuộc $f(\mathcal{N}(0))$, vì $f^{-1}([0, \delta)) = (-\sqrt{\delta}, \sqrt{\delta})$. Một phần tử $B$ có $f^{-1}(B) \supseteq (-\varepsilon, \varepsilon)$ với một $\varepsilon$ nào đó, nên $B \supseteq [0, \varepsilon^2)$.
:::

::: answer chk:fil-nets-filters
1. Các phần đuôi là các tập $[\beta, \omega_1)$ với $\beta < \omega_1$, nên bộ lọc các phần đuôi là họ các tập $A \subseteq [0, \omega_1]$ chứa một tập $[\beta, \omega_1)$ nào đó. Nó hội tụ tới $\omega_1$, vì một lân cận của $\omega_1$ chứa một khoảng $(\gamma, \omega_1] \supseteq [\gamma + 1, \omega_1)$.
2. Các phần đuôi kể từ chỉ số đó là $\{ a \}$, và mỗi phần đuôi chứa $a$. Vậy bộ lọc các phần đuôi là siêu lọc chính tại $a$, họ các tập chứa $a$.
3. Chẳng hạn $(0, (-1, 1))$, vì $(-1, 1)$ là một lân cận của $0$ nằm trong $(-2, 2)$.
:::

::: answer chk:fil-ultrafilters
1. Không. Xem $\mathcal{U}$ là bộ lọc các tập $B \subseteq \mathbb{R}$ với $B \cap \mathbb{N} \in \mathcal{U}$, tức là ảnh của $\mathcal{U}$ qua phép nhúng. Một điểm $x$ có một lân cận $N$ với $N \cap \mathbb{N}$ hữu hạn, và một siêu lọc không chính không chứa tập hữu hạn nào. Vậy $N \notin \mathcal{U}$. Phát biểu 3 sai, như phải thế, vì $\mathbb{R}$ không compact.
2. Các siêu lọc chính. Trong một không gian rời rạc, $\{ x \}$ là một lân cận của $x$, nên $\mathcal{U} \to x$ khi và chỉ khi $\{ x \} \in \mathcal{U}$, tức là khi $\mathcal{U}$ là siêu lọc chính tại $x$.
3. Điểm $x$ nằm trong bao đóng của hình vuông được chọn $Q$, và bao đóng có đường kính $\sqrt{2} \cdot 2^{-k}$. Vậy mỗi điểm của $Q$ cách $x$ không quá $\sqrt{2} \cdot 2^{-k} < r$.
:::

## Bài tập

::: solution exr:fil-directed-which
1. Có, như mỗi tập sắp thứ tự toàn phần.
2. Không. Các tập $\{ 1, 2 \}$ và $\{ 3 \}$ không có cận trên nào có nhiều nhất hai phần tử.
3. Không. Các tập $(0, 1)$ và $(2, 3)$ không có tập mở khác rỗng nào nằm trong cả hai.
4. Có. Quan hệ này phản xạ và bắc cầu, và trong hai số $x$ và $y$, số có giá trị tuyệt đối lớn hơn là một cận trên của cả hai. Quan hệ không phản đối xứng, vì $1 \le -1$ và $-1 \le 1$.
:::

::: solution exr:fil-tails
1. Các tập chứa $\{ 1/m : m \ge n \}$ với một $n$ nào đó. Nó hội tụ tới $0$.
2. Bộ lọc chính $\langle \{ 5 \} \rangle$ gồm các tập chứa $5$. Nó hội tụ tới $5$.
3. Mỗi phần đuôi là $\{ 0, 1 \}$, nên bộ lọc là $\langle \{ 0, 1 \} \rangle$. Nó không hội tụ: lân cận $(-\tfrac12, \tfrac12)$ của $0$ không chứa $\{ 0, 1 \}$, $(\tfrac12, \tfrac32)$ cũng vậy đối với $1$, và các điểm khác có các lân cận không chứa cả hai điểm đó. Các điểm $0$ và $1$ là các điểm tụ của nó.
:::

::: solution exr:fil-finite-nbhd
Tập mở nhỏ nhất quanh $a$ là $\{ a \}$, quanh $b$ là $\{ a, b \}$, và quanh $c$ là $X$. Vậy $\mathcal{N}(a) = \langle \{ a \} \rangle$, $\mathcal{N}(b) = \langle \{ a, b \} \rangle$ và $\mathcal{N}(c) = \langle X \rangle = \{ X \}$. Siêu lọc chính tại $a$ là $\langle \{ a \} \rangle$. Nó chứa cả ba bộ lọc, nên nó hội tụ tới $a$, tới $b$ và tới $c$. Điều này phù hợp với @thm:fil-closure-filters, vì $X$ không phải là một không gian Hausdorff.
:::

::: solution exr:fil-open-nets
Cho $U$ mở và $x_d \to x \in U$. Khi đó $U$ là một lân cận của $x$, nên lưới cuối cùng nằm trong $U$. Ngược lại, cho $U$ không mở. Khi đó có một $x \in U$ không có lân cận nào nằm trong $U$, nên mỗi $N \in \mathcal{N}(x)$ chứa một điểm $x_N \notin U$. Như trong @thm:fil-closure-nets, $x_N \to x$, và lưới không bao giờ nằm trong $U$.

Cho $f \colon X \to Y$ giữ nguyên giới hạn của lưới, và cho $V$ mở trong $Y$. Nếu $x_d \to x \in f^{-1}(V)$ thì $f(x_d) \to f(x) \in V$, nên $f(x_d)$ cuối cùng nằm trong $V$, và $x_d$ cuối cùng nằm trong $f^{-1}(V)$. Vậy $f^{-1}(V)$ mở, và $f$ liên tục.
:::

::: solution exr:fil-unique-limit
Cho $x_d \to x$ và $x_d \to y$ với $x \ne y$ trong một không gian Hausdorff. Lấy các tập mở rời nhau $U \ni x$ và $V \ni y$. Lưới cuối cùng nằm trong $U$ và cuối cùng nằm trong $V$, nên nó cuối cùng nằm trong $U \cap V = \emptyset$, điều này sai.

Trong $\mathbb{R}_c$, một lân cận $N$ của $0$ và một lân cận $M$ của $1$ chứa các tập mở có phần bù đếm được, nên $N \cap M$ khác rỗng. Chọn $z_{(N, M)} \in N \cap M$. Như trong chứng minh của @thm:fil-hausdorff-nets, lưới này có chỉ số trong $\mathcal{N}(0) \times \mathcal{N}(1)$ và hội tụ tới $0$ và tới $1$.
:::

::: solution exr:fil-image-ultra
Ảnh $f(\mathcal{U})$ là một bộ lọc theo @eq:fil-image-filter. Cho $B \subseteq Y$. Vì $\mathcal{U}$ là một siêu lọc, nó chứa $f^{-1}(B)$ hoặc $X \setminus f^{-1}(B) = f^{-1}(Y \setminus B)$. Vậy $f(\mathcal{U})$ chứa $B$ hoặc $Y \setminus B$. Nếu $\mathcal{U}$ là siêu lọc chính tại $a$ thì $B \in f(\mathcal{U})$ khi và chỉ khi $a \in f^{-1}(B)$, tức là khi $f(a) \in B$.
:::

::: solution exr:fil-riemann
1. Cho $m_i$ là trung điểm của $[t_{i-1}, t_i]$ và $\Delta_i = t_i - t_{i-1}$. Khi đó $\sum_i m_i \Delta_i = \sum_i \tfrac12 (t_i^2 - t_{i-1}^2) = \tfrac12$. Vậy $|S(P) - \tfrac12| \le \sum_i |s_i - m_i| \Delta_i \le \sum_i \tfrac12 \Delta_i^2 \le \tfrac12 \max_i \Delta_i \sum_i \Delta_i = \tfrac12 \max_i \Delta_i$.
2. Cho $\varepsilon > 0$, và cho $P_0$ có mọi khoảng ngắn hơn $2 \varepsilon$. Một phân hoạch $Q \ge P_0$ có mọi điểm của $P_0$, nên các khoảng của nó cũng ngắn hơn, và $|S(Q) - \tfrac12| < \varepsilon$ theo phần 1.
3. Mỗi khoảng chứa các điểm hữu tỉ và các điểm vô tỉ. Vậy sau mỗi phân hoạch $P$ có hai phân hoạch với các điểm của $P$, một phân hoạch có các điểm đánh dấu hữu tỉ và tổng bằng $1$, và một phân hoạch có các điểm đánh dấu vô tỉ và tổng bằng $0$. Nếu lưới có một giới hạn $L$ thì kể từ một $P_1$ nào đó, mọi tổng đều cách $L$ không quá $\tfrac12$, và hai phân hoạch đứng sau $P_1$ sẽ cho $|1 - 0| < 1$.
:::

::: solution exr:fil-cocountable-net
Họ $D$ khác rỗng, vì $\emptyset \in D$, và hợp của hai tập đếm được là đếm được, nên $D$ là định hướng. Điểm $x_C$ tồn tại, vì $[0, 1]$ không đếm được. Cho $y \in \mathbb{R}$ và cho $U$ là một tập mở chứa $y$. Khi đó $C_0 = \mathbb{R} \setminus U$ đếm được. Với $C \supseteq C_0$, điểm $x_C$ không thuộc $C$, nên không thuộc $C_0$, và $x_C \in U$. Vậy $x_C \to y$. Với $y = 2$, lưới là một lưới trong $[0, 1]$ hội tụ tới $2$, và do đó $2 \in \overline{[0, 1]}$ theo @thm:fil-closure-nets.
:::

::: solution exr:fil-universal-sequence
Cho $(x_n)$ phổ dụng. Nếu dãy nhận một giá trị $a$ nào đó với vô hạn chỉ số $n$ thì dãy không cuối cùng nằm trong $X \setminus \{ a \}$, nên nó cuối cùng nằm trong $\{ a \}$, và nó là hằng kể từ một chỉ số nào đó. Nếu không, nó nhận mỗi giá trị hữu hạn lần, và ta có thể chọn các chỉ số $n_1 < n_2 < \dots$ có các giá trị đôi một khác nhau. Đặt $A = \{ x_{n_1}, x_{n_3}, x_{n_5}, \dots \}$. Dãy nằm trong $A$ tại mỗi $n_{2k+1}$, nên nó không cuối cùng nằm trong $X \setminus A$. Nó nằm ngoài $A$ tại mỗi $n_{2k}$, vì các giá trị đôi một khác nhau, nên nó không cuối cùng nằm trong $A$. Điều này mâu thuẫn với tính phổ dụng.
:::

::: solution exr:fil-lean
Trong Mathlib, giới hạn của một dãy là `Tendsto u atTop (𝓝 a)`, và `f ≤ 𝓟 s` nói rằng $s \in \mathcal{U}$.

```lean
import Mathlib

open Filter Topology

example {X : Type*} [TopologicalSpace X] [T2Space X] (u : ℕ → X) (a b : X)
    (ha : Tendsto u atTop (𝓝 a)) (hb : Tendsto u atTop (𝓝 b)) : a = b :=
  tendsto_nhds_unique ha hb

example {X : Type*} [TopologicalSpace X] (s : Set X)
    (h : ∀ f : Ultrafilter X, (f : Filter X) ≤ 𝓟 s → ∃ x ∈ s, (f : Filter X) ≤ 𝓝 x) :
    IsCompact s :=
  isCompact_iff_ultrafilter_le_nhds.mpr h
```
:::

::: solution exr:fil-nets-filters-proof
1. Cho $(x_{\varphi(e)})_{e \in E}$ là một lưới con của $(x_d)_{d \in D}$, và cho $T_d$ là một phần đuôi của lưới. Có một $e_0$ với $\varphi(e) \ge d$ khi $e \ge e_0$, nên phần đuôi của lưới con tại $e_0$ nằm trong $T_d$. Vậy mỗi tập chứa một phần đuôi của lưới thì chứa một phần đuôi của lưới con.

2. Mỗi phần đuôi $T_d$ của lưới thuộc $\mathcal{G}$. Cho $(d_1, A_1)$ và $(d_2, A_2)$ thuộc $E$, và cho $d_3$ là một cận trên của $d_1$ và $d_2$. Tập $A_1 \cap A_2 \cap T_{d_3}$ thuộc $\mathcal{G}$, nên nó khác rỗng, và nó cho một $d \ge d_3$ với $x_d \in A_1 \cap A_2$. Khi đó $(d, A_1 \cap A_2)$ là một cận trên trong $E$. Với $d_0 \in D$, cặp $(d_0, X)$ thuộc $E$, và mỗi cặp đứng sau nó có thành phần thứ nhất đứng sau $d_0$. Vậy $y$ là một lưới con.

Phần đuôi của $y$ tại $(d, A)$ nằm trong $A$, vì một cặp đứng sau $(d', A')$ có $x_{d'} \in A' \subseteq A$. Nó chứa $A \cap T_d$, vì với $d' \ge d$ và $x_{d'} \in A$, cặp $(d', A)$ thuộc $E$ và đứng sau $(d, A)$. Mỗi $A \in \mathcal{G}$ gặp $T_d$ với mọi $d$, nên có một $(d, A)$ thuộc $E$, và $A$ chứa một phần đuôi của $y$. Mỗi phần đuôi của $y$ chứa một tập $A \cap T_d$ của $\mathcal{G}$. Vậy bộ lọc các phần đuôi của $y$ là $\mathcal{G}$.
:::

::: solution exr:fil-compact-proof
Cho $\mathcal{C}$ là một họ khác rỗng các tập đóng có tính chất giao hữu hạn. Các giao hữu hạn của các phần tử của nó khác rỗng, và giao của hai giao như vậy là một giao thứ ba. Vậy chúng tạo thành một cơ sở lọc. Cho $\mathcal{U}$ là một siêu lọc chứa bộ lọc của cơ sở đó (@thm:club-ultrafilter-exists). Theo phát biểu 3, $\mathcal{U} \to x$ với một $x$ nào đó, nên $x$ là một điểm tụ của $\mathcal{U}$. Mỗi $C \in \mathcal{C}$ thuộc $\mathcal{U}$, nên $x \in \overline{C} = C$. Vậy $x \in \bigcap \mathcal{C}$, và $X$ compact theo @thm:tcpt-fip. (Họ rỗng có giao là $X$, tập này khác rỗng trừ khi $X = \emptyset$, và không gian rỗng là compact.)
:::

::: solution exr:fil-universal-subnet
Cho $\mathcal{F}$ là bộ lọc các phần đuôi của một lưới. Theo @thm:club-ultrafilter-exists, có một siêu lọc $\mathcal{U}$ chứa $\mathcal{F}$. Theo phần 2 của @exr:fil-nets-filters-proof, lưới có một lưới con với bộ lọc các phần đuôi là $\mathcal{U}$, và lưới con này là phổ dụng.

Cho $X$ compact. Bộ lọc các phần đuôi của một lưới phổ dụng là một siêu lọc, nên nó hội tụ theo @thm:fil-compact-ultrafilters, và lưới cũng vậy, theo phần 1 của @thm:fil-nets-filters. Ngược lại, giả sử mỗi lưới phổ dụng hội tụ, và cho $\mathcal{U}$ là một siêu lọc. Lưới của $\mathcal{U}$ có bộ lọc các phần đuôi là $\mathcal{U}$, nên nó phổ dụng, và nó hội tụ. Theo phần 3 của @thm:fil-nets-filters, $\mathcal{U}$ hội tụ, và $X$ compact theo @thm:fil-compact-ultrafilters.
:::

::: solution exr:fil-arens
1. Các tập $\emptyset$ và $X$ thỏa cả hai điều kiện. Một hợp của các tập thỏa chúng cũng thỏa chúng, vì mỗi điều kiện chỉ nói về các điểm của một tập. Nếu $U$ và $V$ thỏa chúng và $a_n \in U \cap V$ thì mỗi tập $U$ và $V$ chứa $a_{n, m}$ với mọi $m$ đủ lớn, và $U \cap V$ cũng vậy. Điều tương tự đúng với $\infty$ và các điểm $a_n$.

2. Một tập mở quanh $\infty$ chứa một $a_n$ nào đó, nên nó chứa một $a_{n, m}$ nào đó, và $\infty \in \overline{A}$. Cho $(s_k)$ là một dãy trong $A$. Nếu vô hạn số hạng nằm trong một cột $\{ a_{n, m} : m \ge 1 \}$ thì tập $U$ gồm mọi điểm nằm ngoài cột này và khác $a_n$ là mở, chứa $\infty$, và không chứa các số hạng đó. Nếu không, mỗi cột chứa hữu hạn số hạng, và tập $U$ gồm mọi điểm không phải là số hạng là mở và chứa $\infty$. Trong cả hai trường hợp, dãy không cuối cùng nằm trong $U$.

3. Cho $F$ đóng theo dãy. Mỗi $a_{n, m}$ là một điểm cô lập. Nếu $a_n \notin F$ thì $F$ chỉ chứa hữu hạn điểm $a_{n, m}$, vì nếu không, các điểm này tạo thành một dãy hội tụ tới $a_n$. Vậy $\{ a_n \} \cup \{ a_{n, m} : m \ge k \}$ không gặp $F$ với một $k$ đủ lớn, và tập này mở. Nếu $\infty \notin F$ thì $F$ chỉ chứa hữu hạn điểm $a_n$, vì một dãy các điểm $a_n$ đôi một khác nhau hội tụ tới $\infty$. Lấy $n_0$ lớn hơn các chỉ số của chúng. Tập gồm $\infty$, các $a_n$ với $n \ge n_0$, và các $a_{n, m}$ với $n \ge n_0$ không thuộc $F$ là mở, và nó không gặp $F$. Vậy $X \setminus F$ là một lân cận của mỗi điểm của nó, và $F$ đóng.

4. Nếu $X$ thỏa tiên đề đếm được thứ nhất thì theo @thm:sax-sequence-lemma, một dãy của $A$ sẽ hội tụ tới $\infty$, trái với phần 2.
:::

::: solution exr:fil-product-convergence
1. Mỗi $p_i$ liên tục, nên $x_d \to x$ cho $p_i(x_d) \to p_i(x)$ theo @thm:fil-continuity-nets. Ngược lại, một lân cận của $x$ chứa một tập mở cơ sở $\prod_i U_i$ với $U_i = X_i$ khi $i$ nằm ngoài một tập hữu hạn $K$. Với mỗi $k \in K$ có một $d_k$ với $p_k(x_d) \in U_k$ khi $d \ge d_k$. Một cận trên chung $d_0$ của hữu hạn chỉ số $d_k$ cho $x_d \in \prod_i U_i$ khi $d \ge d_0$.
2. Một chiều là phần 2 của @thm:fil-closure-filters. Ngược lại, với tập mở cơ sở ở trên, mỗi $U_k$ thuộc $\mathcal{N}(p_k(x)) \subseteq p_k(\mathcal{F})$, nên $p_k^{-1}(U_k) \in \mathcal{F}$, và $\prod_i U_i = \bigcap_{k \in K} p_k^{-1}(U_k)$ thuộc $\mathcal{F}$. Mỗi lân cận của $x$ chứa một tập như vậy, nên $\mathcal{N}(x) \subseteq \mathcal{F}$.
:::

::: solution exr:fil-moore-smith
Moore và Smith lấy một tập chỉ số với một quan hệ bắc cầu mà ở đó hai chỉ số bất kỳ có một chỉ số đứng sau chung. Đây là @def:fil-directed-set không có tính phản xạ, tính chất mà lý thuyết giới hạn không dùng đến.

Với tiêu chuẩn Cauchy, cho $x_d \to L$. Với $\varepsilon > 0$ có một $d_0$ với $|x_d - L| < \varepsilon / 2$ khi $d \ge d_0$, và khi đó $|x_d - x_e| < \varepsilon$ với $d, e \ge d_0$. Ngược lại, chọn $d_1 \le d_2 \le \dots$ sao cho $|x_d - x_e| < 1/k$ với $d, e \ge d_k$; lấy $d_{k+1}$ là một cận trên của $d_k$ và một chỉ số dùng được cho $1/(k + 1)$. Dãy $x_{d_k}$ là một dãy Cauchy, nên nó có một giới hạn $L$, vì $\mathbb{R}$ đầy đủ. Với $d \ge d_k$ và $j \ge k$, cả $d$ và $d_j$ đều đứng sau $d_k$, nên $|x_d - x_{d_j}| < 1/k$. Cho $j \to \infty$: khi đó $|x_d - L| \le 1/k$ với $d \ge d_k$, và $x_d \to L$.
:::

::: solution exr:fil-cartan
Bộ lọc của Cartan là một họ các tập khác rỗng chứa mỗi tập chứa một phần tử của họ và chứa giao của hai phần tử. Đây là @def:club-filter. Một bộ lọc hội tụ tới $x$ khi mỗi lân cận của $x$ thuộc nó, như trong @def:fil-filter-limit.

Cho $X$ compact và $f \colon X \to Y$ liên tục, và đặt $Z = f(X)$. Cho $\mathcal{V}$ là một siêu lọc trên $Z$. Các tập $f^{-1}(B)$ với $B \in \mathcal{V}$ khác rỗng, vì $f$ là toàn ánh lên $Z$, và chúng đóng với phép giao. Vậy chúng tạo thành một cơ sở lọc trên $X$, và có một siêu lọc $\mathcal{U}$ chứa bộ lọc của nó. Theo @thm:fil-compact-ultrafilters, $\mathcal{U} \to x$ với một $x$ nào đó. Khi đó $f(\mathcal{U}) \to f(x)$ theo phần 2 của @thm:fil-closure-filters, áp dụng cho $f$ như một ánh xạ vào $Z$. Mỗi $B \in \mathcal{V}$ có $f^{-1}(B) \in \mathcal{U}$, nên $\mathcal{V} \subseteq f(\mathcal{U})$. Cả hai đều là siêu lọc (@prop:fil-image-ultrafilter), và một siêu lọc là một bộ lọc tối đại, nên $\mathcal{V} = f(\mathcal{U})$ hội tụ tới $f(x)$. Vậy mỗi siêu lọc trên $Z$ hội tụ, và $Z$ compact.
:::
