---
title: "Các tập hợp bên trong topos hiện thực hóa"
source: content/F10-topos-theory/11-effective-topos/08-eftp-sets-inside.md
source_hash: "4646ecec"
translator: agent
reviewed_by: ""
---

Phạm trù các tập hợp nằm bên trong $\mathsf{RT}(\mathbb{A})$ dưới dạng các bó đối với phủ định kép. Tuy vậy $\mathsf{RT}(\mathbb{A})$ không phải là một topos Grothendieck: nó không có các tổng lớn. Như trước, $\mathbb{A}$ là một đại số tổ hợp tử bộ phận không tầm thường.

Với một vật $(X, \delta)$, đặt $X^+ = \{ x : E(x) \ne \varnothing \}$, và viết $x \sim x'$ khi $\delta(x, x') \ne \varnothing$. Đây là một quan hệ tương đương trên $X^+$, và ta đặt $q(X, \delta) = X^+ / {\sim}$. Với một tập $Y$, ta cũng viết $\nabla Y$ cho vật $I(\nabla Y)$, có quan hệ bằng nhau là $\mathbb{A}$ trên đường chéo và $\varnothing$ ngoài đường chéo.

::: lemma lem:eftp-global (Các ánh xạ vào một vật hằng) {lean="none: chương này không có liên kết với Lean"}
Với mỗi vật $X$ và mỗi tập $Y$, các ánh xạ $X \to \nabla Y$ trong $\mathsf{RT}(\mathbb{A})$ tương ứng với các hàm $q X \to Y$, một cách tự nhiên theo $X$ và $Y$. Vậy $q$ là một hàm tử và là một liên hợp trái của $\nabla$. Hơn nữa $q \nabla Y = Y$, và đối đơn vị là ánh xạ đồng nhất.
:::

::: proof
Cho $F : X \to \nabla Y$ là một quan hệ hàm. Tính đơn trị nói rằng $F(x, y)$ và $F(x, y')$ cùng khác rỗng chỉ khi $y = y'$. Với $x \in X^+$, tính toàn phần cho một $y$ sao cho $F(x, y) \ne \varnothing$. Tính ngoại diên chuyển điều này dọc theo $\sim$. Vậy $F$ cho một hàm $g : q X \to Y$ sao cho $F(x, y) \ne \varnothing$ khi và chỉ khi $x \in X^+$ và $y = g[x]$.

Ngược lại, với $g : q X \to Y$, đặt $F_g(x, y) = E(x)$ nếu $x \in X^+$ và $y = g[x]$, và $F_g(x, y) = \varnothing$ trong trường hợp ngược lại. Đây là một quan hệ hàm: $\lambda^* a . \, \mathsf{p} \, a \, a$ hiện thực hóa tính ngặt, một phần tử hiện thực hóa của $\delta(x, x') \vdash E(x)$ cho tính ngoại diên, $\mathsf{k} \, \mathsf{k}$ hiện thực hóa tính đơn trị, và $\mathsf{i}$ hiện thực hóa tính toàn phần. Hàm của $F_g$ là $g$. Nếu $F$ cho $g$, thì tính ngặt hiện thực hóa $F \vdash F_g$, và tính toàn phần hiện thực hóa $F_g \vdash F$, vì $\exists y \, F(x, y)$ là $F(x, g[x])$. Vậy hai phép chuyển là ngược nhau. Các hợp thành tác động trên các ô khác rỗng như các hợp thành của các hàm, và điều này cho tính tự nhiên. Cuối cùng, $\nabla Y$ có $E(y) = \mathbb{A}$ và quan hệ bằng nhau đường chéo, nên $q \nabla Y = Y$.
:::

Theo @thm:adj-reflective, $\nabla : \mathsf{Set} \to \mathsf{RT}(\mathbb{A})$ là đầy đủ và trung thành. Hàm tử $q$ quên các phần tử hiện thực hóa và chỉ giữ lại thông tin phần tử nào tồn tại và phần tử nào bằng nhau.

::: theorem thm:eftp-double-negation (Các tập hợp là các bó đối với phủ định kép) {lean="none: chương này không có liên kết với Lean"}
Một vật của $\mathsf{RT}(\mathbb{A})$ là một bó đối với tôpô $\neg\neg$ khi và chỉ khi nó đẳng cấu với $\nabla Y$ với một tập $Y$ nào đó. Vậy $\nabla$ là một tương đương giữa $\mathsf{Set}$ và $\mathsf{Sh}_{\neg\neg}(\mathsf{RT}(\mathbb{A}))$, và hàm tử bó liên kết đẳng cấu với $\nabla q$.
:::

::: proof
*Các đơn cấu trù mật.* Cho $m_\phi$ là một vật con của $(X, \delta)$. Theo @lem:eftp-logic, bao đóng của nó là $E \wedge \neg\neg\phi$. Vậy $m_\phi$ trù mật khi và chỉ khi $E \vdash \neg\neg\phi$, tức là khi và chỉ khi $\phi(x) \ne \varnothing$ với mỗi $x \in X^+$. Khi đó $X_\phi$ có cùng các phần tử tồn tại và cùng các cặp bằng nhau như $X$, nên $q(m_\phi)$ là ánh xạ đồng nhất của $q X$.

*Mỗi $\nabla Y$ là một bó.* Giả sử $m_\phi$ trù mật trong $X$. Theo @lem:eftp-global và tính tự nhiên, phép hạn chế các ánh xạ $X \to \nabla Y$ dọc theo $m_\phi$ là phép hợp thành các hàm $q X \to Y$ với $q(m_\phi)$, mà $q(m_\phi)$ là ánh xạ đồng nhất. Vậy phép hạn chế là một song ánh, như @def:lawt-sheaf đòi hỏi.

*Mỗi bó đẳng cấu với một $\nabla Y$ nào đó.* Cho $F$ là một bó. Nó là tách, nên theo @prop:eftp-assemblies-embed, $F \cong I A$ với một assembly $A$ nào đó. Cho $\iota : I A \to \nabla |A|$ là ảnh qua $I$ của hàm đồng nhất. Theo phần 1 của @lem:eftp-subobjects, nó là một đơn cấu, vì $F_\iota(a, b) \wedge F_\iota(a', b)$ rỗng trừ khi $a = a' = b$. Nó trù mật, vì vị từ $E_A(a)$ của nó khác rỗng với mỗi $a$. Vì $I A$ là một bó, ánh xạ đồng nhất của $I A$ mở rộng dọc theo $\iota$ thành một $r$ nào đó với $r \iota = 1$. Khi đó $\iota r$ và $1$ trùng nhau trên đơn cấu trù mật $\iota$, và $\nabla |A|$ là một bó, nên $\iota r = 1$. Như vậy $\iota$ là một đẳng cấu.

Vậy $\nabla$ là đầy đủ và trung thành, và ảnh của nó, sai khác đẳng cấu, là các bó. Điều đó làm cho $\nabla$ là một tương đương lên $\mathsf{Sh}_{\neg\neg}(\mathsf{RT}(\mathbb{A}))$. Cả $q$ và hàm tử bó liên kết của @thm:lawt-associated-sheaf đều là các liên hợp trái của phép bao hàm này, sai khác tương đương đó. Theo @thm:adj-unique, chúng đẳng cấu với nhau. Không bước nào dùng tiên đề chọn.
:::

Theo @thm:lawt-double-negation, các bó tạo thành một topos Boole, và topos này trùng với $\mathsf{Set}$. Theo @prop:lawt-dense, topos con này là trù mật, vì $\neg\neg$ là tôpô trù mật lớn nhất. Vậy $\mathsf{Set}$ là topos con trù mật nhỏ nhất của $\mathsf{RT}(\mathbb{A})$. Các phần tử hiện thực hóa sống trong phần của $\mathsf{RT}(\mathbb{A})$ mà phủ định kép xóa đi.

::: proposition prop:eftp-not-grothendieck (Không phải một topos Grothendieck) {lean="none: chương này không có liên kết với Lean"}
Họ các bản sao của $1$ với tập chỉ số $\mathcal{P}(\mathbb{A})$ không có tổng trong $\mathsf{RT}(\mathbb{A})$. Vậy $\mathsf{RT}(\mathbb{A})$ không phải là một topos Grothendieck.
:::

::: proof
Đặt $J = \mathcal{P}(\mathbb{A})$, và giả sử $S$ cùng các ánh xạ $\iota_j : 1 \to S$ là một tổng của các bản sao của $1$. Theo @thm:etop-ccc, hàm tử $S \times {-}$ có một liên hợp phải, nên theo đối ngẫu của @thm:adj-preserves-limits, nó bảo toàn các tổng. Áp dụng điều này hai lần, ta được $S \times S$ là một tổng của các bản sao của $1$, với các ánh xạ $(\iota_i, \iota_j)$ cho $(i, j) \in J \times J$.

Đặt $2 = I(2)$ với assembly $2$ của @sec:eftp-assemblies. Hai điểm của nó đến từ các phần tử $0$ và $1$. Theo tính chất phổ dụng, có $D : S \times S \to 2$ sao cho $D (\iota_i, \iota_j)$ là điểm $0$ nếu $i = j$ và là điểm $1$ trong trường hợp ngược lại. Ta cũng dùng $D$ để ký hiệu một quan hệ hàm của ánh xạ đó, với $s$ hiện thực hóa tính ngặt và $t$ hiện thực hóa tính toàn phần.

Viết $S = (X, \delta)$. Theo tính toàn phần, quan hệ của $\iota_j$ khác rỗng tại một $x$ nào đó. Với mỗi $j \in J$, chọn một $x_j$ như vậy và một $e_j \in E(x_j)$ nào đó, nhờ tính ngặt; bước này dùng tiên đề chọn trong siêu lý thuyết. Khi đó $D((x_i, x_j), b) \ne \varnothing$ chỉ với điểm $b$ của $D (\iota_i, \iota_j)$, vì quan hệ của $D (\iota_i, \iota_j)$ khác rỗng tại $b$ mỗi khi $D((x_i, x_j), b)$ khác rỗng. Phần tử $t \, (\mathsf{p} \, e_i \, e_j)$ hiện thực hóa $D((x_i, x_j), b)$ với một $b$ nào đó. Vậy $s$ gửi nó đến một cặp có phần thứ hai hiện thực hóa $E_2(b)$. Như vậy $c = \lambda^* u . \, \mathsf{p}_1 (s \, (t \, u))$ thỏa mãn
$$ c \, (\mathsf{p} \, e_i \, e_j) = \mathsf{tt} \text{ nếu } i = j , \qquad c \, (\mathsf{p} \, e_i \, e_j) = \mathsf{ff} \text{ nếu } i \ne j . $$
Nếu $e_i = e_j$ với $i \ne j$, thì $\mathsf{tt} = c \, (\mathsf{p} \, e_i \, e_i) = c \, (\mathsf{p} \, e_i \, e_j) = \mathsf{ff}$, trái với @lem:eftp-nontrivial. Vậy $j \mapsto e_j$ là một đơn ánh $\mathcal{P}(\mathbb{A}) \to \mathbb{A}$, trái với định lý Cantor.

Theo @def:shfs-grothendieck-topos, một topos Grothendieck tương đương với một $\mathsf{Sh}(C, J)$ nào đó, và theo @prop:gira-sums phạm trù đó có mọi tổng nhỏ. Một tương đương bảo toàn các tổng. Vậy $\mathsf{RT}(\mathbb{A})$ không phải là một topos Grothendieck.
:::

Chứng minh chỉ dùng hai sự kiện về $J$: nó lớn hơn $\mathbb{A}$, và quan hệ bằng nhau của nó là một hàm $J \times J \to \{0, 1\}$. Vậy trở ngại nằm ở kích thước, và kết luận đúng cho mô hình đồ thị cũng như cho $\mathcal{K}_1$.

::: check chk:eftp-sets-inside
Hãy tính $q N$, $q U$, $q \nabla Y$ và $q \Omega$. Sau đó hãy giải thích vì sao $N \to \nabla \mathbb{N}$, ánh xạ của @ex:eftp-nabla-not-iso, trở thành một đẳng cấu sau khi áp dụng $q$.
:::
