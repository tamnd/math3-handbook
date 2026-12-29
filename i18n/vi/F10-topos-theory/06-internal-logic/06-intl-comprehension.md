---
title: "Tập hợp, hàm và các tập con một phần tử"
source: content/F10-topos-theory/06-internal-logic/06-intl-comprehension.md
source_hash: "455320a1"
translator: agent
reviewed_by: ""
---

Nhờ tính đúng đắn, ta có thể chứng minh các sự kiện về một topos như khi chứng minh các sự kiện về tập hợp, bằng các phần tử, miễn là mỗi bước là trực giác. Mục này thêm hai tiên đề của lý thuyết tập hợp đúng trong mọi topos, rồi chứng minh lại một số sự kiện của Chương 5. Viết $\exists ! y \, \phi$ thay cho $\exists y \, \phi \wedge \forall y \, \forall y' \, (\phi \wedge \phi[y'/y] \Rightarrow y = y')$.

::: proposition prop:intl-comprehension (Tiên đề tách và tính ngoại diên) {lean="none: chương này không có liên kết với Lean"}
Trong mọi topos, với mỗi công thức $\phi$ trong ngữ cảnh $\vec{x}, y \colon B$:

1. $y \in \{ y \mid \phi \} \vdash_{\vec{x}, y} \phi$ và $\phi \vdash_{\vec{x}, y} y \in \{ y \mid \phi \}$ đúng.
2. $\forall y \colon B \, (y \in u \Leftrightarrow y \in v) \vdash_{u, v \colon PB} u = v$ đúng.
3. Câu $\forall \vec{x} \; \exists ! u \colon PB \; \forall y \, (y \in u \Leftrightarrow \phi)$ là hằng đúng.
:::

::: proof
*1.* Cho $\rho \colon X \to PB$ là nghĩa của $\{ y \mid \phi \}$, với $X = [\![ \vec{x} ]\!]$. Công thức $y \in \{ y \mid \phi \}$ có nghĩa là $(\rho \pi_1, \pi_2)^{-1}(\in_B) = (\rho \times 1_B)^{-1}(\in_B)$, và vật con này là $[\![ \phi ]\!]$ theo định nghĩa của tên $\rho$.

*2.* Cho $e = (e_1, e_2) \colon E \rightarrowtail PB \times PB$ là nghĩa của giả thiết. Theo phần 8 của @thm:intl-kripke-joyal, $E \times B$ cưỡng bức $y \in u \Leftrightarrow y \in v$ tại $(e \pi_1, \pi_2)$. Vậy các vật con $(e_1 \times 1_B)^{-1}(\in_B)$ và $(e_2 \times 1_B)^{-1}(\in_B)$ của $E \times B$ bằng nhau. Đây là các quan hệ có tên $e_1$ và $e_2$, và các tên là duy nhất. Vậy $e_1 = e_2$, và $E$ nằm trong bộ cân bằng của hai phép chiếu, mà bộ cân bằng đó là nghĩa của $u = v$.

*3.* Theo phần 1 và quy tắc 6, hạng thức $\{ y \mid \phi \}$ là một nhân chứng cho $u$. Hai nhân chứng $u$ và $u'$ thỏa mãn $\forall y \, (y \in u \Leftrightarrow y \in u')$, và phần 2 cho $u = u'$.
:::

## Các quan hệ toàn phần và đơn trị

Trong các tập hợp, một quan hệ $R \subseteq A \times B$ mà trong đó mỗi $x$ có đúng một phần tử tương ứng là đồ thị của một hàm. Trong một topos, điều này đúng ở dạng nội tại, và do đó ngôn ngữ nội tại có thể định nghĩa các mũi tên bằng các công thức.

::: theorem thm:intl-unique-choice (Phép chọn duy nhất) {lean="none: chương này không có liên kết với Lean"}
Cho $R \rightarrowtail A \times B$ là một vật con với $\top \vdash_{x \colon A} \exists ! y \colon B \; \langle x, y \rangle \in R$. Khi đó có đúng một mũi tên $f \colon A \to B$ với $\top \vdash_x \langle x, f(x) \rangle \in R$, và $R$ là đồ thị $\Gamma_f$.
:::

::: proof
*Kế hoạch.* Ta chỉ ra rằng phép chiếu $m \colon R \to A$ là một toàn cấu và một đơn cấu. Khi đó nó là một đẳng cấu, và Chương 5 biến $R$ thành một đồ thị.

Nghĩa của $\exists y \, \langle x, y \rangle \in R$ là ảnh của $m$. Ảnh này là toàn bộ $A$, nên $m$ là một toàn cấu. Với phần duy nhất, nghĩa của $\langle x, y \rangle \in R \wedge \langle x, y' \rangle \in R$ trong ngữ cảnh $x, y, y'$ là tích thớ $K = R \times_A R$, tức là cặp hạt nhân của $m$. Giả thiết đặt $K$ nằm dưới nghĩa của $y = y'$. Vậy hai phép chiếu $K \to R$ có cùng thành phần trong $B$. Chúng có cùng thành phần trong $A$ theo định nghĩa của $K$. Vì $R \rightarrowtail A \times B$ là một đơn cấu, hai phép chiếu bằng nhau.

Bây giờ cho $m u = m v$ với các mũi tên $u, v \colon T \to R$. Khi đó $(u, v)$ phân tích qua $K$, mà các phép chiếu của $K$ bằng nhau, nên $u = v$. Vậy $m$ là một đơn cấu, và là một đẳng cấu theo @prop:etop-balanced. Theo phần 3 của @lem:etop-singleton, $R = \Gamma_f$ với đúng một $f$. Khi đó $\langle x, f(x) \rangle \in R$ có nghĩa là $(1_A, f)^{-1}(\Gamma_f) = A$. Mọi $g$ có tính chất này đều có $\Gamma_g \leq \Gamma_f$, và hai đồ thị với $\Gamma_g \leq \Gamma_f$ thì bằng nhau, vì cả hai đều chiếu đẳng cấu lên $A$. Vậy $g = f$.
:::

## Đơn cấu, toàn cấu và đẳng cấu

::: proposition prop:intl-mono-epi (Đơn cấu, toàn cấu và đẳng cấu qua các công thức) {lean="none: chương này không có liên kết với Lean"}
Cho $f \colon X \to Y$ là một mũi tên của một topos.

1. $f$ là một đơn cấu khi và chỉ khi $\forall x \, \forall x' \, (f(x) = f(x') \Rightarrow x = x')$ là hằng đúng.
2. $f$ là một toàn cấu khi và chỉ khi $\forall y \, \exists x \; f(x) = y$ là hằng đúng.
3. $f$ là một đẳng cấu khi và chỉ khi $\forall y \, \exists ! x \; f(x) = y$ là hằng đúng.
:::

::: proof
*1.* Nghĩa của $f(x) = f(x')$ là cặp hạt nhân $K$ của $f$, và $x = x'$ có nghĩa là đường chéo. Công thức là hằng đúng khi và chỉ khi $K$ nằm dưới đường chéo, tức là khi hai phép chiếu của $K$ bằng nhau. Như trong chứng minh của @thm:intl-unique-choice, điều này xảy ra khi và chỉ khi $f$ là một đơn cấu.

*2.* Nghĩa của $f(x) = y$ là đồ thị $\{ (x, y) : f(x) = y \} \rightarrowtail X \times Y$, đẳng cấu với $X$ qua $(1_X, f)$. Ảnh của nó qua phép chiếu lên $Y$ là ảnh của $f$. Vậy công thức là hằng đúng khi và chỉ khi ảnh của $f$ là $Y$. Theo @thm:etop-image và @prop:etop-balanced, điều này xảy ra khi và chỉ khi $f$ là một toàn cấu.

*3.* Nếu $f$ có một nghịch đảo, thì phần 1 và phần 2 cho công thức. Ngược lại, áp dụng @thm:intl-unique-choice cho quan hệ $\{ (y, x) : f(x) = y \}$. Nó cho $g \colon Y \to X$ với $f(g(y)) = y$ là hằng đúng, nên $f g = 1_Y$. Với mỗi $x$, cặp $(f(x), x)$ nằm trong quan hệ, mà quan hệ đó là đồ thị của $g$, nên $x = g(f(x))$, và $g f = 1_X$.
:::

@fig:intl-mono-epi đặt hai công thức bên cạnh các hình vẽ của chúng trong các tập hợp. Trong một topos, công thức thứ hai đòi hỏi một tạo ảnh sau một toàn cấu, tức là sau một phủ, chứ không đòi hỏi tại mỗi giai đoạn.

::: figure fig:intl-mono-epi {fig=f10-intl-mono-epi width=0.9}
Bên trái: một đơn cấu, với công thức “$f(x) = f(x')$ kéo theo $x = x'$”. Hai điểm của $X$ không bao giờ gặp nhau trong $Y$. Bên phải: một toàn cấu, với công thức “với mọi $y$ có $x$ với $f(x) = y$”. Mỗi điểm của $Y$ đều được chạm tới. Chương trình vẽ hai ánh xạ hữu hạn và kiểm tra rằng ánh xạ bên trái là đơn ánh và ánh xạ bên phải là toàn ánh.
:::

::: example ex:intl-mono-epi-iso (Một đơn cấu đồng thời là toàn cấu, theo hai cách)
*Trong ngôn ngữ.* Cho $f$ thỏa mãn các công thức của phần 1 và phần 2. Công thức $\exists ! x \, f(x) = y$ còn đòi hỏi $f(x) = y \wedge f(x') = y \vdash_{y, x, x'} x = x'$. Các quy tắc về đẳng thức cho $f(x) = f(x')$ từ hai giả thiết, và phần 1 cho $x = x'$. Vậy phần 3 áp dụng được, và $f$ là một đẳng cấu. Đây là dạng nội tại của @prop:etop-balanced, mệnh đề mà chứng minh của phần 3 dùng đến.

*Theo các phủ.* Trong $\mathsf{Sh}(\mathcal{C}, J)$, cùng các bước đó được đọc như sau. Cho $y \in Y(c)$. Vì $f$ là một toàn cấu, có một sàng phủ $S$ và các phần tử $x_g \in X(d)$ với $f(x_g) = y \cdot g$ cho $g \colon d \to c$ trong $S$. Vì $f$ là đơn ánh tại mỗi giai đoạn (@thm:shfs-epi), các $x_g$ tạo thành một họ tương thích. Chúng dán lại thành $x \in X(c)$. Khi đó $f(x)$ và $y$ trùng nhau trên phủ, nên $f(x) = y$, vì $Y$ là tách. Vậy $f$ là song ánh tại mỗi giai đoạn. Việc dán là bước mà ngôn ngữ giấu đi trong quy tắc 6.
:::

## Thương

Cho $R \rightarrowtail X \times X$ là một quan hệ tương đương, tức là các dãy suy diễn của tính phản xạ, tính đối xứng và tính bắc cầu đúng cho $R(x, x')$, viết tắt của $\langle x, x' \rangle \in R$. Cho $[x]$ là hạng thức $\{ x' \mid R(x, x') \} \colon PX$, và cho $Q$ là ảnh của mũi tên $q \colon X \to PX$ mà hạng thức đó định nghĩa. Ta chứng minh trong ngôn ngữ rằng $[x] = [x'] \Leftrightarrow R(x, x')$. Nếu $R(x, x')$, thì tính đối xứng và tính bắc cầu cho $R(x, z) \Leftrightarrow R(x', z)$ với mọi $z$, và tính ngoại diên cho $[x] = [x']$. Nếu $[x] = [x']$, thì $x' \in [x']$ theo tính phản xạ, nên $x' \in [x]$, tức là $R(x, x')$. Vậy $R$ là cặp hạt nhân của toàn cấu $X \twoheadrightarrow Q$. Các toàn cấu là hữu hiệu (@prop:etop-exactness), nên $Q$ là thương $X / R$, và $X / R$ là một vật con của $PX$.

::: pitfall
@thm:intl-unique-choice cần “đúng một”. Nếu mỗi $x$ có một phần tử tương ứng nhưng phần tử tương ứng không duy nhất, thì không nhất thiết có một mũi tên chọn ra một phần tử tương ứng, ngay cả sau một phủ. Mục 6.9 chỉ ra điều này.
:::

::: check chk:intl-comprehension
1. Trong $\mathsf{Set}$, tính hạng thức $\{ y \colon \mathbb{N} \mid y < x \}$ như một hàm $\mathbb{N} \to P \mathbb{N}$.
2. Chứng minh trong ngôn ngữ rằng hợp thành của hai đơn cấu là một đơn cấu.
3. Trong @ex:intl-square-roots, ánh xạ $y \mapsto y y$ từ $G$ đến $G$ có phải là một toàn cấu không? Nó có phải là một đẳng cấu không?
:::
