---
title: Định lý đơn tử của Beck
source: content/F6-category-theory/08-monads/05-mnd-beck.md
source_hash: "9ff59ac2"
translator: agent
reviewed_by: ""
---

Hàm tử so sánh $K \colon \mathcal{D} \to \mathcal{C}^T$ là một đẳng cấu với vị nhóm và tập có điểm gốc, và không là một tương đương với không gian. Mục này hỏi khi nào $K$ là một tương đương. **Định lý Beck** trả lời bằng một điều kiện trên các bộ đối cân bằng có một dạng đặc biệt.

## Bộ đối cân bằng chẻ

::: definition def:mnd-split-coequalizer (Bộ đối cân bằng chẻ)
Một **bộ đối cân bằng chẻ** trong một phạm trù là một biểu đồ gồm các cấu xạ $f, g \colon A \to B$, $e \colon B \to C$, $s \colon C \to B$ và $t \colon B \to A$ với
$$ e \circ f = e \circ g , \qquad e \circ s = 1_C , \qquad f \circ t = 1_B , \qquad g \circ t = s \circ e . $$
:::

::: lean def:mnd-split-coequalizer
:::

Tên gọi này có lý do: $e$ là một [[coequalizer|bộ đối cân bằng]] của $f$ và $g$. Cho $h \colon B \to Z$ thỏa $h \circ f = h \circ g$. Khi đó
$$ h = h \circ f \circ t = h \circ g \circ t = h \circ s \circ e , $$
nên $h$ phân tích qua $e$ bằng $h \circ s$. Phép phân tích là duy nhất, vì $e$ là một [[split-epimorphism|toàn cấu chẻ]] và do đó là một toàn cấu (@def:cat-split). Bốn đẳng thức là các đẳng thức giữa các hợp thành, nên mọi hàm tử đều gửi một bộ đối cân bằng chẻ tới một bộ đối cân bằng chẻ. Đây là lý do của định nghĩa: bộ đối cân bằng chẻ là những bộ đối cân bằng mà mọi hàm tử đều bảo toàn. @fig:mnd-split vẽ biểu đồ và ví dụ chính.

::: figure fig:mnd-split {fig=f6-mnd-split width=0.9}
Một bộ đối cân bằng chẻ và hai lát cắt của nó, cùng bộ đối cân bằng chẻ mà mỗi đại số của một đơn tử cho. Bên trái: hai ánh xạ $f, g \colon A \to B$, một ánh xạ $e \colon B \to C$, và các lát cắt $s \colon C \to B$ và $t \colon B \to A$. Các đẳng thức là $e \circ f = e \circ g$, $e \circ s = 1$, $f \circ t = 1$ và $g \circ t = s \circ e$, và chúng làm cho $e$ là một bộ đối cân bằng của $f$ và $g$. Bên phải: với một đại số $(X, a)$ của một đơn tử $T$, cặp $\mu_X$, $T(a)$ với bộ đối cân bằng $a$ và các lát cắt $\eta_X$ và $\eta_{T(X)}$. Chương trình kiểm tra bốn đẳng thức cho mỗi đại số trong $6$ đại số của đơn tử maybe và mỗi đại số trong $9$ đại số của đơn tử tập lũy thừa trên các tập có $1$, $2$ hoặc $3$ điểm.
:::

Sau đây là ba ví dụ.

1. *Đại số.* Cho $(X, a)$ là một đại số trên $T$. Lấy $f = \mu_X$, $g = T(a)$, $e = a$, $s = \eta_X$ và $t = \eta_{T(X)}$. Bốn đẳng thức là luật kết hợp của đại số, luật đơn vị của nó, luật đơn vị trái của đơn tử, và tính tự nhiên $T(a) \circ \eta_{T(X)} = \eta_X \circ a$.
2. *Toàn ánh.* Trong $\mathsf{Set}$, cho $e \colon B \to C$ là một toàn ánh có một lát cắt $s$. Đặt $A = \{(b, b') : e(b) = e(b')\}$ với hai phép chiếu $f$ và $g$, và đặt $t(b) = (b, s(e(b)))$. Khi đó $f \circ t = 1$ và $g \circ t = s \circ e$.
3. *Lũy đẳng chẻ.* Cho $e \circ s = 1_C$, và đặt $p = s \circ e$. Khi đó $1_B, p \colon B \to B$, $e$, $s$ và $t = 1_B$ tạo thành một bộ đối cân bằng chẻ, vì $e \circ p = e \circ s \circ e = e$.

Cho $G \colon \mathcal{D} \to \mathcal{C}$ là một hàm tử. Một cặp $f, g \colon A \to B$ trong $\mathcal{D}$ là $G$-chẻ khi $G(f)$ và $G(g)$ là một phần của một bộ đối cân bằng chẻ trong $\mathcal{C}$. Việc tạo bộ đối cân bằng của một cặp như vậy là đối ngẫu của việc tạo một giới hạn (@def:lim-preserves).

## Hàm tử đơn tử

::: definition def:mnd-monadic (Hàm tử đơn tử)
Một hàm tử $G \colon \mathcal{D} \to \mathcal{C}$ **có tính đơn tử** khi nó có một liên hợp trái $F$ và hàm tử so sánh $K \colon \mathcal{D} \to \mathcal{C}^T$ của đơn tử $T = G F$ là một [[equivalence-of-categories|tương đương phạm trù]].
:::

::: lean def:mnd-monadic
:::

Vậy các vật của $\mathcal{D}$ chính là các đại số trên $T$, sai khác một tương đương. Sau đây là ba ví dụ.

1. Hàm tử quên $\mathsf{Mon} \to \mathsf{Set}$ có tính đơn tử, và $K$ là một đẳng cấu (@thm:mnd-list-monoids).
2. Hàm tử quên từ các tập có điểm gốc đến $\mathsf{Set}$ có tính đơn tử, với đơn tử maybe.
3. Với mỗi đơn tử $T$, hàm tử $U^T \colon \mathcal{C}^T \to \mathcal{C}$ có tính đơn tử, vì hàm tử so sánh của nó là hàm tử đồng nhất của $\mathcal{C}^T$ theo tính duy nhất trong @thm:mnd-initial-terminal.

::: theorem thm:mnd-beck (Định lý đơn tử của Beck)
Cho $G \colon \mathcal{D} \to \mathcal{C}$ có một liên hợp trái $F$. Khi đó $G$ có tính đơn tử đúng khi $G$ tạo các bộ đối cân bằng của các cặp $G$-chẻ.
:::

::: proof
Ta chứng minh rằng điều kiện làm cho $G$ có tính đơn tử, còn @exr:mnd-beck chứng minh chiều ngược lại. Gọi $\eta$ và $\varepsilon$ là đơn vị và đối đơn vị, đặt $T = G F$, và gọi $K$ là hàm tử so sánh.

1. *Các phép trình bày tự do là $G$-chẻ.* Cho $(X, a)$ là một đại số. Cặp $F(a), \varepsilon_{F(X)} \colon F T(X) \to F(X)$ trong $\mathcal{D}$ đi qua $G$ thành $T(a)$ và $\mu_X$. Theo ví dụ thứ nhất ở trên, $a$ cùng với $s = \eta_X$ và $t = \eta_{T(X)}$ là một bộ đối cân bằng chẻ của cặp này.
2. *$K$ là [[essentially-surjective-functor|toàn ánh cốt yếu]].* Theo giả thiết, bước 1 cho một bộ đối cân bằng $q \colon F(X) \to Y$ của cặp đó, và một đẳng cấu $\varphi \colon G(Y) \to X$ với $\varphi \circ G(q) = a$. Ta chứng minh $\varphi$ là một cấu xạ đại số $K(Y) \to (X, a)$, tức là $\varphi \circ G(\varepsilon_Y) = a \circ T(\varphi)$. Ánh xạ $G(q) = \varphi^{-1} \circ a$ là một toàn cấu chẻ, và $T(G(q))$ cũng vậy. Do đó chỉ cần so sánh hai vế sau khi hợp thành với $T(G(q))$. Tính tự nhiên của $\varepsilon$ tại $q$ cho $\varphi \circ G(\varepsilon_Y) \circ T(G(q)) = \varphi \circ G(q) \circ \mu_X = a \circ \mu_X$. Vế kia là $a \circ T(\varphi \circ G(q)) = a \circ T(a)$. Hai vế bằng nhau theo luật kết hợp của $(X, a)$. Nếu một cấu xạ đại số là một đẳng cấu trong $\mathcal{C}$ thì nghịch đảo của nó cũng là một cấu xạ đại số. Vậy $K(Y) \cong (X, a)$.
3. *Mỗi $\varepsilon_Y$ là một bộ đối cân bằng.* Cặp $F G(\varepsilon_Y), \varepsilon_{F G(Y)} \colon F G F G(Y) \to F G(Y)$ đi qua $G$ thành $T(G(\varepsilon_Y))$ và $\mu_{G(Y)}$. Cặp này có bộ đối cân bằng chẻ $G(\varepsilon_Y)$, đến từ đại số $K(Y)$. Tính tự nhiên của $\varepsilon$ tại $\varepsilon_Y$ cho thấy $\varepsilon_Y$ đối cân bằng cặp đó. Vì $G$ phản ánh bộ đối cân bằng, $\varepsilon_Y$ là một bộ đối cân bằng, và do đó là một toàn cấu. Vậy $G$ trung thành: từ $G(h) = G(h')$ ta được $h \circ \varepsilon_Y = \varepsilon_{Y'} \circ F G(h) = h' \circ \varepsilon_Y$. Khi đó $K$ trung thành, vì $K(h) = G(h)$.
4. *$K$ đầy.* Cho $u \colon K(Y) \to K(Y')$ là một cấu xạ đại số, nên $u \circ G(\varepsilon_Y) = G(\varepsilon_{Y'}) \circ T(u)$. Đặt $k = \varepsilon_{Y'} \circ F(u) \colon F G(Y) \to Y'$. Tính tự nhiên của $\varepsilon$ tại $F(u)$ và tại $\varepsilon_{Y'}$ cho
$$ k \circ \varepsilon_{F G(Y)} = \varepsilon_{Y'} \circ F G(\varepsilon_{Y'}) \circ F T(u) = \varepsilon_{Y'} \circ F(u \circ G(\varepsilon_Y)) = k \circ F G(\varepsilon_Y) . $$
Theo bước 3, $k = h \circ \varepsilon_Y$ với một $h \colon Y \to Y'$ nào đó. Khi đó $G(h) = G(h) \circ G(\varepsilon_Y) \circ \eta_{G(Y)} = G(k) \circ \eta_{G(Y)} = G(\varepsilon_{Y'}) \circ \eta_{G(Y')} \circ u = u$, theo đẳng thức tam giác và tính tự nhiên của $\eta$.
5. *Kết luận.* $K$ đầy đủ và trung thành và [[essentially-surjective-functor|toàn ánh cốt yếu]], nên nó là một tương đương (@thm:eqv-criterion).
:::

::: lean thm:mnd-beck
:::

## Các phạm trù đại số có tính đơn tử

::: proposition prop:mnd-grp-monadic (Nhóm, vành và môđun có tính đơn tử) {lean="none: Mathlib có định lý Beck nhưng không có các giả thiết của nó cho nhóm, vành và môđun, và mỗi trường hợp cần việc tạo các bộ đối cân bằng chẻ, một việc dài"}
Các hàm tử quên từ $\mathsf{Grp}$, $\mathsf{CRing}$ và $\mathsf{Mod}_R$ đến $\mathsf{Set}$ có tính đơn tử.
:::

::: proof
Ta chứng minh cho $\mathsf{Grp}$. Nhóm tự do là một liên hợp trái (@prop:adj-free-group). Cho $f, g \colon A \to B$ là các đồng cấu, và cho $e \colon B \to C$, $s$ và $t$ là một bộ đối cân bằng chẻ của các ánh xạ nền. Trên $C$ đặt $c \cdot c' = e(s(c) s(c'))$. Với $b, b' \in B$ ta có $s(e(b)) = g(t(b))$ và $b = f(t(b))$, nên
$$ e(b) \cdot e(b') = e(g(t(b) \, t(b'))) = e(f(t(b) \, t(b'))) = e(b b') . $$
Vậy $e$ bảo toàn tích, và theo cùng cách đó nó bảo toàn phần tử đơn vị và phần tử nghịch đảo. Vì $e$ là toàn ánh, các luật nhóm của $B$ chuyển sang $C$, và đây là cấu trúc nhóm duy nhất trên $C$ làm cho $e$ là một đồng cấu. Nếu $h \colon B \to H$ là một đồng cấu với $h \circ f = h \circ g$ thì $h = (h \circ s) \circ e$, và $h \circ s$ là một đồng cấu vì $h(s(e(b)) s(e(b'))) = h(b b')$ theo cùng phép tính đó. Vậy $e$ là một bộ đối cân bằng trong $\mathsf{Grp}$. Nếu một đồng cấu $q \colon B \to Y$ có $U(q)$ là một bộ đối cân bằng thì song ánh $\varphi$ với $\varphi \circ q = e$ là một đồng cấu, nên $q$ cũng là một bộ đối cân bằng. Vậy $U$ tạo các bộ đối cân bằng này, và @thm:mnd-beck áp dụng được.

Cùng phép tính đó đúng với mỗi phép toán: phép cộng và phép nhân với vành, phép cộng và từng phép nhân vô hướng với môđun. Các liên hợp trái là các vành đa thức và các môđun tự do (@ex:adj-free-three).
:::

Cùng lập luận đó áp dụng được cho $\mathsf{Ring}$, với liên hợp trái (theo @thm:aft-general, hoặc dựng tường minh) là vành đa thức theo các biến không giao hoán với nhau. Trong mỗi trường hợp, $\mathsf{Set}^T$ là phạm trù các cấu trúc có các phép toán và các luật đã cho, sai khác một tương đương.

## Không gian không có tính đơn tử

::: proposition prop:mnd-top-not-monadic (Không gian không có tính đơn tử) {lean="none: thư viện này chỉ có phụ hợp trái, chưa có khẳng định rằng hàm tử này không monadic"}
Hàm tử quên $U \colon \mathsf{Top} \to \mathsf{Set}$ có một liên hợp trái, và nó không có tính đơn tử.
:::

::: proof
Liên hợp trái là hàm tử không gian rời rạc $D$ (@prop:adj-discrete-indiscrete). Song ánh của phép liên hợp gửi một ánh xạ tới chính nó, nên đơn vị và đối đơn vị là các ánh xạ đồng nhất. Vậy đơn tử $U D$ là đơn tử đồng nhất. Theo ví dụ thứ ba sau @thm:mnd-initial-terminal, $K = U$, và hàm tử này không đầy. Vậy $K$ không là một tương đương.

Theo ngôn ngữ của @thm:mnd-beck, $U$ không phản ánh các bộ đối cân bằng của các cặp $U$-chẻ. Gọi $Y$ là không gian rời rạc trên $\{0, 1\}$ và $Y'$ là không gian thô. Ánh xạ đồng nhất $q \colon Y \to Y'$ đối cân bằng cặp $1_Y, 1_Y$, và $U(q)$ là một bộ đối cân bằng chẻ của $1, 1$ trong $\mathsf{Set}$. Nhưng $1_Y$ không phân tích qua $q$, vì ánh xạ đồng nhất $Y' \to Y$ không liên tục.
:::

Vậy các đại số trên đơn tử của một hàm tử quên chỉ thấy các phép toán và các đẳng thức. Một tôpô không có dạng này. @sec:mnd-ultrafilter cho thấy các không gian Hausdorff compact có dạng này, với siêu lọc thay cho danh sách.

::: check chk:mnd-beck
1. Trong bộ đối cân bằng chẻ của một đại số trên đơn tử maybe ứng với một tập có điểm gốc $(X, x_0)$, $T(a)$ bằng gì trên hai điểm mới của $T(T(X))$?
2. Vì sao mọi hàm tử đều bảo toàn bộ đối cân bằng chẻ, trong khi không phải hàm tử nào cũng bảo toàn bộ đối cân bằng?
3. Hàm tử quên $\mathsf{Haus} \to \mathsf{Set}$ có tính đơn tử không? Hãy dùng sự kiện các không gian rời rạc là Hausdorff.
:::
