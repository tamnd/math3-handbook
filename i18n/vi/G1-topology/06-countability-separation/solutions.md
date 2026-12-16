---
title: Lời giải
source: content/G1-topology/06-countability-separation/solutions.md
source_hash: "5bf3607b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sax-countability
1. Cho $A \subseteq X$ và $x \in A$, và cho $B_1, B_2, \dots$ là một cơ sở lân cận tại $x$ trong $X$. Các tập $B_n \cap A$ là các lân cận của $x$ trong $A$. Một lân cận của $x$ trong $A$ chứa một tập $W \cap A$ với $W$ là một lân cận của $x$ trong $X$, nên nó chứa một $B_n \cap A$ nào đó.
2. Đường thẳng $\mathbb{R}$ đếm được thứ hai, nên nó là một không gian Lindelöf. Đường thẳng Sorgenfrey là một không gian Lindelöf theo @prop:sax-sorgenfrey. Một không gian rời rạc không đếm được thì không.
3. Mỗi lân cận của $0$ chứa một khoảng $[0, \varepsilon)$, khoảng này chứa $1/n$ với mọi $n$ đủ lớn. Vậy $1/n \to 0$. Lân cận $[0, 1)$ không chứa số hạng $-1/n$ nào, nên $-1/n$ không hội tụ về $0$.
:::

::: answer chk:sax-t-axioms
1. Cả hai đều là không gian $T_0$ và $T_1$, vì các tập hữu hạn của chúng đóng. Không cái nào là không gian Hausdorff, vì trong cả hai, hai tập mở khác rỗng luôn giao nhau. Vậy không cái nào chính quy hay chuẩn tắc.
2. Các tập đóng là $\varnothing$, $\{ a \}$, $\{ b, c \}$ và $X$, cũng chính là các tập mở. Nếu $x \notin C$ với $C$ đóng, thì $C$ và $X \setminus C$ là các tập mở rời nhau. Vậy câu trả lời là có. Không gian này không chính quy, vì $\{ b \}$ không đóng và không gian không là không gian $T_1$.
3. Cho $y \ne x$, và lấy các tập mở rời nhau $U \ni x$ và $V \ni y$. Tập đóng $X \setminus V$ chứa $U$, nên nó là một lân cận đóng của $x$, và nó không chứa $y$.
:::

::: answer chk:sax-normal
1. Cho $F$ đóng trong một không gian Lindelöf $X$, và cho các tập mở của $X$ phủ $F$. Thêm $X \setminus F$ vào, lấy một phủ con đếm được của $X$, và bỏ $X \setminus F$ khỏi nó.
2. Lấy $F = \{ n : n \ge 2 \}$ và $G = \{ n + 1/n : n \ge 2 \}$. Cả hai đều đóng, và khoảng cách giữa chúng là $0$. Hợp của các khoảng bán kính $1/(3n)$ quanh các điểm $n$ và $n + 1/n$ là các tập mở rời nhau chứa chúng.
3. Một hợp hữu hạn của các tập đóng là đóng, nên $U_n'$ mở. Hợp của tất cả các tập $\overline{V_k}$ không nhất thiết đóng.
:::

::: answer chk:sax-products
1. Trục $L$ đóng và rời rạc, nên mỗi tập con của $L$ đóng, và $\mathbb{Z} \times \{ 0 \}$ đóng và rời rạc. Nó đếm được, nên bổ đề Jones chỉ cho $2^{\aleph_0} \le 2^{\aleph_0}$ và không loại trừ điều gì. Thật ra các đĩa tiếp xúc bán kính $1/4$ tại các điểm chẵn và tại các điểm lẻ cho các tập mở rời nhau.
2. Nó đếm được thứ nhất theo @prop:sax-products. Nó không đếm được thứ hai, vì không gian con $\mathbb{R}_{\ell} \times \{ 0 \}$ của nó là một bản sao của đường thẳng Sorgenfrey, vốn không đếm được thứ hai.
3. Không gian $L$ rời rạc và không đếm được, nên phủ bởi các điểm của nó không có phủ con đếm được.
:::

::: answer chk:sax-table
1. Không gian rời rạc không đếm được, đường thẳng Sorgenfrey, mặt phẳng Sorgenfrey, mặt phẳng Moore, $[0, \omega_1)$ và hình vuông có thứ tự.
2. Mặt phẳng Sorgenfrey, với đường chéo phụ, và mặt phẳng Moore, với trục. Không cái nào chuẩn tắc, theo @thm:sax-jones.
3. Khối lập phương Hilbert, $[0, \omega_1]$ và hình vuông có thứ tự. Cả ba đều chuẩn tắc, theo @thm:sax-compact-normal.
:::

## Bài tập

::: solution exr:sax-finite-five
1. Cả bốn tính chất đều đúng: không gian rời rạc, nên nó chính quy và chuẩn tắc.
2. Nó không là không gian $T_0$. Các tập đóng của nó là $\varnothing$ và $X$, nên cả hai kiểu tách đều đúng, với $\varnothing$ là một trong các tập mở.
3. Nó không là không gian $T_0$, vì $b$ và $c$ nằm trong cùng các tập mở. Các tập đóng của nó là $\varnothing$, $\{ b, c \}$ và $X$. Điểm $a$ không thuộc $\{ b, c \}$, và tập mở duy nhất chứa $\{ b, c \}$ là $X$, nên các tập mở không tách $a$ khỏi $\{ b, c \}$. Trong hai tập đóng rời nhau, một tập là $\varnothing$, nên các tập mở tách được chúng.
4. Nó là một không gian $T_0$, vì $U_a = \{ a \}$, $U_b = \{ a, b \}$ và $U_c = X$ khác nhau. Nó không là không gian $T_1$. Các tập đóng của nó là $\varnothing$, $\{ c \}$, $\{ b, c \}$ và $X$. Tập mở duy nhất quanh $c$ là $X$, nên các tập mở không tách $a$ khỏi $\{ c \}$. Trong hai tập đóng rời nhau, một tập là $\varnothing$, nên các tập mở tách được chúng.
5. Nó không là không gian $T_0$. Mỗi tập mở đều đóng, nên cả hai kiểu tách đều đúng, như trong câu hỏi thứ hai của phần tự kiểm tra của @sec:sax-t-axioms.
:::

::: solution exr:sax-cofinite-meet
Cho $U$ và $V$ khác rỗng và mở. Phần bù của $U \cap V$ là $(X \setminus U) \cup (X \setminus V)$, một tập hữu hạn, và $X$ vô hạn, nên $U \cap V$ khác rỗng. Các tập hữu hạn đóng, nên $X$ là một không gian $T_1$ theo @prop:sax-t1-closed. Hai điểm khác nhau không có các tập mở rời nhau quanh chúng, nên $X$ không là không gian Hausdorff.
:::

::: solution exr:sax-sorgenfrey-sequences
Cho $x_n \to x$ trong $\mathbb{R}_{\ell}$. Mỗi khoảng mở đều mở trong $\mathbb{R}_{\ell}$, nên $x_n \to x$ trong $\mathbb{R}$. Tập $[x, x + 1)$ mở, nên $x_n \ge x$ với mọi $n$ đủ lớn. Ngược lại, một lân cận của $x$ chứa một khoảng $[x, x + \varepsilon)$, và với mọi $n$ đủ lớn ta có $|x_n - x| < \varepsilon$ và $x_n \ge x$. Dãy $1/n$ hội tụ về $0$. Các dãy $-1/n$ và $(-1)^n/n$ thì không, vì chúng có vô hạn số hạng âm.
:::

::: solution exr:sax-t1-closed-proof
Mệnh đề 1 suy ra 2: với mỗi $y \ne x$ lấy một tập mở $V_y$ chứa $y$ và không chứa $x$. Khi đó $X \setminus \{ x \}$ là hợp của các tập $V_y$, nên nó mở. Mệnh đề 2 suy ra 3, vì một hợp hữu hạn của các tập đóng là đóng. Mệnh đề 3 suy ra 1: với $x \ne y$ tập $X \setminus \{ y \}$ mở, và nó chứa $x$ nhưng không chứa $y$.
:::

::: solution exr:sax-subspace-regular
Tập $\{ x \} \cap A$ đóng trong $A$ với mỗi $x \in A$, nên $A$ là một không gian $T_1$. Cho $G$ đóng trong $A$ và $x \in A \setminus G$. Khi đó $G = F \cap A$ với $F$ đóng trong $X$, và $x \notin F$. Lấy các tập mở rời nhau $U \supseteq F$ và $V \ni x$ của $X$. Khi đó $U \cap A$ và $V \cap A$ là các tập mở rời nhau của $A$, với $G \subseteq U \cap A$ và $x \in V \cap A$.
:::

::: solution exr:sax-second-countable-proof
Cho $\mathcal{B}$ là một cơ sở đếm được. Các tập của $\mathcal{B}$ chứa $x$ tạo thành một cơ sở lân cận đếm được tại $x$, theo @def:tsp-basis. Chọn một điểm trong mỗi tập khác rỗng của $\mathcal{B}$. Các điểm này tạo thành một tập đếm được $D$, và mỗi tập mở khác rỗng chứa một tập khác rỗng của $\mathcal{B}$, nên nó giao $D$. Với tính chất Lindelöf, cho $\mathcal{U}$ là một phủ mở, và chọn các tập như trong gợi ý. Có đếm được tập được chọn. Nếu $x \in U \in \mathcal{U}$, thì có $B \in \mathcal{B}$ với $x \in B \subseteq U$, và tập được chọn cho $B$ chứa $x$. Vậy các tập được chọn phủ $X$.
:::

::: solution exr:sax-rr-not-first
Giả sử $B_1, B_2, \dots$ là một cơ sở lân cận tại hàm không. Mỗi $B_n$ chứa một tập cơ sở chỉ hạn chế các giá trị tại các điểm của một tập hữu hạn $J_n \subseteq \mathbb{R}$ và không hạn chế ở điểm nào khác. Hợp của các tập $J_n$ đếm được, nên có một $t \in \mathbb{R}$ nằm ngoài tất cả chúng. Lân cận $\{ f : |f(t)| < 1 \}$ không chứa $B_n$ nào: hàm bằng $5$ tại $t$ và bằng $0$ ở mọi nơi khác nằm trong mỗi $B_n$ nhưng không nằm trong lân cận này. Một không gian mêtric thì đếm được thứ nhất, nên $\mathbb{R}^{\mathbb{R}}$ không khả mêtric.
:::

::: solution exr:sax-closed-subspace-normal
Cho $A$ đóng trong một không gian chuẩn tắc $X$. Nó là một không gian $T_1$. Một tập đóng của $A$ thì đóng trong $X$, vì $A$ đóng. Vậy hai tập đóng rời nhau của $A$ nằm trong các tập mở rời nhau $U$ và $V$ của $X$, và do đó nằm trong các tập mở rời nhau $U \cap A$ và $V \cap A$ của $A$. Trong mặt phẳng Moore, một tập cơ sở tại một điểm có $y > 0$ là một đĩa mở, và một tập cơ sở tại một điểm của trục giao nửa mặt phẳng $y > 0$ theo một đĩa mở. Vậy không gian con $y > 0$ có tôpô thông thường của nửa mặt phẳng mở. Nó là một không gian mêtric, nên nó chuẩn tắc theo @thm:sax-metric-normal.
:::

::: solution exr:sax-k-line-row
Không gian này là $T_0$, $T_1$ và Hausdorff, nhưng không chính quy hay chuẩn tắc (@ex:sax-k-line). Các khoảng mở có đầu mút hữu tỉ, có hoặc không có các điểm của $K$, tạo thành một cơ sở đếm được. Vậy nó đếm được thứ hai, và theo @thm:sax-second-countable nó đếm được thứ nhất, khả li và Lindelöf. Nó không compact, vì các khoảng $(-n, n)$ phủ nó và không có hữu hạn khoảng nào trong số đó phủ nó. Hàng này phù hợp với @thm:sax-lindelof-normal: một không gian Lindelöf không chuẩn tắc thì không thể chính quy.
:::

::: solution exr:sax-classify-compute
1. Từ thư mục `examples`, lệnh `FINITETOP_CSV=1 go test -run TestClassifyTable -v ./G1/finitetop` in ra các số đếm với $n \le 5$. Hàng với $n = 4$ là $355$ tôpô, $219$ tôpô kiểu $T_0$, $1$ tôpô kiểu $T_1$, $15$ tôpô tách các điểm khỏi các tập đóng và $255$ tôpô tách các tập đóng.
2. Giả sử không gian tách các điểm khỏi các tập đóng. Cho $y \in U_x$, và giả sử $x \notin U_y$. Bao đóng của $\{ x \}$ là tập các điểm $z$ có $x \in U_z$, nên $y$ không thuộc nó. Khi đó $U_y$ không giao hợp của các tập $U_z$ với $z$ thuộc bao đóng, mà hợp này chứa $U_x \ni y$, điều này không thể xảy ra. Vậy $y \in U_x$ suy ra $x \in U_y$. Quan hệ này phản xạ và bắc cầu, và giờ còn đối xứng, nên các lớp $U_x$ của nó tạo thành một phân hoạch. Ngược lại, nếu các tập $U_x$ tạo thành một phân hoạch, thì mỗi tập mở là một hợp của các khối, phần bù của nó cũng vậy, và do đó mỗi tập đóng $C$ đều mở. Khi đó $C$ và $X \setminus C$ tách $C$ khỏi mỗi điểm nằm ngoài nó. Các số Bell đếm các phân hoạch của $n$ điểm: $1, 2, 5, 15, 52$.
:::

::: solution exr:sax-lean
```lean
example {X : Type*} [TopologicalSpace X] [T1Space X] (s : Set X) (hs : s.Finite) :
    IsClosed s :=
  hs.isClosed

example {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] [NormalSpace Y]
    (f : X → Y) (hf : Topology.IsClosedEmbedding f) : NormalSpace X :=
  hf.normalSpace
```
:::

::: solution exr:sax-well-ordered-1c
Cho $\alpha < \omega_1$. Nếu $\alpha = 0$ hoặc $\alpha$ là một số kế tiếp $\beta + 1$, thì $\{ \alpha \}$ mở, và riêng nó đã là một cơ sở lân cận. Cho $\alpha$ là một số thứ tự giới hạn. Nó đếm được, nên các phần tử của nó tạo thành một dãy $\beta_1, \beta_2, \dots$. Đặt $\alpha_n$ là số lớn nhất trong $\beta_1, \dots, \beta_n$. Một lân cận của $\alpha$ chứa một khoảng $(\beta, \alpha]$ với $\beta < \alpha$, và $\beta = \beta_k \le \alpha_k$ với một $k$ nào đó. Vậy các tập mở $(\alpha_n, \alpha]$ tạo thành một cơ sở lân cận đếm được tại $\alpha$. Tại $\omega_1$, giả sử $W_1, W_2, \dots$ là một cơ sở lân cận. Mỗi $W_n$ chứa một khoảng $(\gamma_n, \omega_1]$ với $\gamma_n < \omega_1$, và cận trên đúng $\gamma$ của các số thứ tự đếm được $\gamma_n$ là đếm được. Lân cận $(\gamma + 1, \omega_1]$ không chứa $W_n$ nào, vì $\gamma + 1 \in W_n$.
:::

::: solution exr:sax-moore-regular
Tôpô của $\Gamma$ mịn hơn tôpô thông thường của nửa mặt phẳng đóng: nửa đĩa bán kính $r$ quanh $(x, 0)$ chứa tập cơ sở bán kính $r/2$ tại $(x, 0)$. Vậy $\Gamma$ là một không gian Hausdorff, và bao đóng của một tập trong $\Gamma$ nằm trong bao đóng thông thường của nó. Ta dùng @prop:sax-regular-nbhd. Tại một điểm $p$ có $y > 0$, cho đĩa $B(p, s)$ nằm trong $y > 0$. Bao đóng của $B(p, s/2)$ nằm trong đĩa đóng bán kính $s/2$, đĩa này nằm trong $B(p, s)$. Tại $(x, 0)$, cho $N_r$ là tập cơ sở bán kính $r$. Bao đóng của $N_{r/2}$ nằm trong đĩa đóng $E$ bán kính $r/2$ quanh $(x, r/2)$. Với $p \in E$ ta có $|p - (x, r)| \le |p - (x, r/2)| + r/2 \le r$, dấu bằng chỉ xảy ra tại $p = (x, 0)$. Vậy $E \subseteq N_r$.
:::

::: solution exr:sax-lindelof-compact-product
Cho $\mathcal{U}$ là một phủ mở của $X \times K$. Với mỗi $x \in X$ tập $\{ x \} \times K$ compact, nên hữu hạn tập của $\mathcal{U}$ phủ nó. Hợp của chúng mở, và theo bổ đề ống nó chứa một tập $W_x \times K$ với $W_x$ mở và $x \in W_x$. Các tập $W_x$ phủ $X$, nên đếm được tập trong số đó, $W_{x_1}, W_{x_2}, \dots$, phủ $X$. Với mỗi $k$ lấy hữu hạn tập của $\mathcal{U}$ đã chọn cho $x_k$. Đếm được tập này phủ $X \times K$. Đường thẳng Sorgenfrey không compact, nên kết quả này không nói gì về mặt phẳng Sorgenfrey.
:::

::: solution exr:sax-jones
Trong bài báo của ông, bổ đề dùng để chứng minh rằng, dưới giả thiết này, một không gian chuẩn tắc khả li có một họ đếm được các phủ mở co lại về các điểm là khả mêtric. Cho $D$ là một tập con đóng rời rạc không đếm được của một không gian chuẩn tắc khả li. Lấy $D' \subseteq D$ với $|D'| = \aleph_1$. Mỗi tập con của $D$ đều đóng, vì $D$ đóng và rời rạc, nên $D'$ đóng và rời rạc. @thm:sax-jones cho $2^{\aleph_1} \le 2^{\aleph_0}$, trái với giả thiết. Chứng minh dùng việc $D$ đóng ở chỗ nói rằng $A$ và $D \setminus A$ đóng trong $X$.
:::

::: solution exr:sax-sorgenfrey
Các tập $A$ và $B$ đóng, vì $L$ đóng và rời rạc. Mỗi số thực thuộc $\mathbb{Q}$ hoặc thuộc một $K_n$ nào đó. Giả sử không bao đóng $\overline{K_n}$ nào chứa một khoảng mở. Khi đó các tập $\mathbb{R} \setminus \overline{K_n}$ và $\mathbb{R} \setminus \{ q \}$ với $q \in \mathbb{Q}$ là đếm được tập mở trù mật, và theo @thm:baire-category giao của chúng khác rỗng. Một điểm của giao này không thuộc $K_n$ nào và không thuộc $\mathbb{Q}$, điều này không thể xảy ra. Vậy một $K_n$ nào đó trù mật trong một khoảng mở $I$. Lấy một số hữu tỉ $q \in I$. Khi đó $(q, -q) \in U$, nên $U$ chứa một hình vuông $[q, q + \varepsilon) \times [-q, -q + \varepsilon)$ với $\varepsilon \le 1/n$. Lấy $x \in K_n$ với $q - \varepsilon < x < q$. Khi đó điểm $(q, -x)$ nằm trong hình vuông này và trong hình vuông $[x, x + 1/n) \times [-x, -x + 1/n) \subseteq V$. Vậy $U$ và $V$ giao nhau, điều này không thể xảy ra.
:::
