---
title: Lời giải
source: content/F14-monoidal-categories/02-coherence/solutions.md
source_hash: "195ec942"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mlch-opening
1. Nó dời $b$, $c$ và $d$ bằng $\alpha_{b, c, d}$, nhân với $a$ từ bên trái và với $e$ từ bên phải.
2. Một bước dẫn tới $a(b(c(de)))$. Hai bước dẫn vào nó, từ $((ab)c)(de)$ và từ $(ab)((cd)e)$.
:::

::: answer chk:mlch-formal
1. Dãy chữ là $a, b, a$ và dạng chuẩn là $a \otimes (b \otimes a)$.
2. Các từ $a$, $I \otimes a$ và $a \otimes I$.
3. Không. Mọi phần của một biểu thức hình thức giữ nguyên dãy chữ, mà $a, b$ và $b, a$ là hai dãy khác nhau.
4. Không. Từ của nguồn là $(x \otimes x) \otimes x$ và từ của đích là $x \otimes (x \otimes x)$. Mũi tên $1_X$ không phải là giá trị của một cấu xạ hình thức giữa hai từ này.
:::

::: answer chk:mlch-cayley
1. Các ánh xạ $f(y) = wy$, viết một xâu cố định $w = f(\text{xâu rỗng})$ vào phía trước.
2. Ngũ giác cho $A$, $X$, $Y$ và $Z$.
3. Hợp thành $A \otimes (B \otimes -) = (A \otimes B) \otimes -$, với $\gamma = 1$.
:::

::: answer chk:mlch-strictification
1. Ở Bước 2, khi kiểm tra đẳng thức với $\Lambda(\rho_A)$. Hai đẳng thức của định lý Kelly mà ta dùng cũng phụ thuộc vào nó.
2. Nó là một hàm tử ngặt, vì $\varphi$ và $\varphi_0$ là các ánh xạ đồng nhất. Nói chung nó không phải là một đẳng cấu phạm trù. Lấy $\mathrm{Mat}_K$ và một ma trận khả nghịch $P_n$ cỡ $n \times n$ cho mỗi $n$. Hàm tử $F(n) = n$, $F(A) = P_n A P_m^{-1}$ với $\gamma_{m, n} = P_{mn}(P_m^{-1} \otimes 1)$ là một tự hàm tử môđun. Nếu $F$ không phải là hàm tử đồng nhất, thì nó đẳng cấu với $\Lambda(1)$ nhưng không bằng $\Lambda(k)$ nào.
3. Vị nhóm $M$ đẳng cấu với vị nhóm các ánh xạ $f \colon M \to M$ có $f(xy) = f(x)y$, qua $a \mapsto L_a$.
:::

::: answer chk:mlch-coherence
1. Tính trung thành được dùng trong bước cuối, để đi từ $\Lambda(f) = \Lambda(g)$ tới $f = g$. Tính ngặt được dùng cho $N(v)$: vật này không có dấu ngoặc, nên $N(v) = N(w)$. Nó được dùng lần nữa trong khẳng định, nơi các ánh xạ cấu trúc của $\mathcal{D}$ là các ánh xạ đồng nhất.
2. Có, cả hai là các cấu xạ hình thức $I \otimes I \to I$. Chứng minh của định lý nhất quán chỉ dùng hai đẳng thức đầu của @thm:mnct-kelly, nên ta có thể suy ra đẳng thức thứ ba từ nó. Hai đẳng thức đầu phải được chứng minh trước.
3. Với $a \otimes b$ và $c \otimes d$, các ánh xạ $n$ là đồng nhất. Vậy $n_v = j_{(a, b), (c, d)} = (1 \otimes j_{b, (c, d)}) \circ \alpha_{a, b, c \otimes d} = \alpha_{a, b, c \otimes d}$.
:::

::: answer chk:mlch-limits
1. Chứng minh cần một vật có $N \times N = N$ và có nhiều hơn một ánh xạ $N \to N$. Với một tập hợp hữu hạn, điều này buộc $N$ có nhiều nhất một phần tử, và khi đó chỉ có một ánh xạ.
2. Số $5$ ứng với $(1, 1)$, vì $6 = 2 \cdot 3$. Ánh xạ gửi nó tới $(2, 2)$, tức số $4 \cdot 5 - 1 = 19$.
3. Tính ngặt cho đẳng thức của $\beta$ không có phép kết hợp. Tính chất là phạm trù khung cho $D_a \otimes D_b = D_{a + b}$, nên $\mu_{a, b}$ là một tự đẳng cấu và có một vô hướng $\beta(a, b)$.
:::

::: answer chk:mlch-functors
1. Một hợp thành là $\varphi_{X, Y}$. Hợp thành kia là $F(\rho_X \otimes 1_Y) \circ \varphi_{X \otimes I, Y} \circ (\varphi_{X, I} \otimes 1) \circ ((1 \otimes \varphi_0) \otimes 1) \circ (\rho^{-1}_{F(X)} \otimes 1)$. Chúng bằng nhau theo đẳng thức thứ ba của @def:mcc-monoidal-functor và tính tự nhiên của $\varphi$.
2. Các vật của $\mathcal{C}'$ là các dãy hữu hạn các phần tử của $M$. Có một cấu xạ giữa hai dãy nếu chúng có cùng tích trong $M$, và không có cấu xạ nào trong trường hợp ngược lại. Hàm tử $G$ áp dụng đồng cấu cho mỗi thành phần.
:::

::: answer chk:mlch-rewriting
1. Độ đo của $(ab)((cd)e)$ là $2 + 1 + 2 + 1 = 6$, và độ đo của từ cuối là $4$. Vậy có nhiều nhất hai bước. Có hai bước làm được, một bước cho $ab$ và một bước cho $(cd)e$, và cả hai đều cần. Vậy mỗi đường đi có hai bước.
2. Các kết quả là $((ab)c)(de)$, $((ab)(cd))e$ và $((a(bc))d)e$. Bước thứ nhất và bước thứ hai bắt đầu một ngũ giác, với các khối $ab$, $c$, $d$, $e$. Bước thứ hai và bước thứ ba bắt đầu một ngũ giác với các khối $a$, $b$, $c$, $d$. Bước thứ nhất và bước thứ ba bắt đầu một hình vuông, vì bước thứ ba xảy ra bên trong khối $(ab)c$ của bước thứ nhất.
3. Không. Hai vế không phải là các cấu xạ hình thức giữa cùng hai từ, và nói chung đẳng thức này sai.
:::

## Bài tập

::: solution exr:mlch-words
Các dãy chữ là $a, b, c, b$, rồi $a, a$, và dãy rỗng. Các dạng chuẩn là $a \otimes (b \otimes (c \otimes b))$, $a \otimes a$ và $I$. Các dãy chữ khác nhau, nên không có cấu xạ hình thức nào giữa hai từ khác nhau của danh sách.
:::

::: solution exr:mlch-which-formal
1. Cả hai đều là hình thức, đi từ $I \otimes (I \otimes a)$ tới $I \otimes a$. Vậy chúng bằng nhau.
2. Ánh xạ đổi chỗ không phải là hình thức, và hai ánh xạ khác nhau tại $e_1 \otimes e_2$.
3. Chúng không phải là hình thức, vì $f$ là một cấu xạ bất kỳ. Chúng bằng nhau theo tính tự nhiên của $\alpha$.
4. Cấu xạ thứ nhất là hình thức. Cấu xạ thứ hai không phải là giá trị của một hợp thành trong $\mathcal{F}(S)$: từ đích của ánh xạ làm trước là $t \otimes (t \otimes t)$, còn từ nguồn của ánh xạ làm sau là $(t \otimes t) \otimes t$. Chúng chỉ bằng nhau nếu $\alpha_{T, T, T} = 1$, vì $\alpha_{T, T, T}$ khả nghịch. Trong ví dụ đầu của @sec:mlch-limits, nó là $-1$.
:::

::: solution exr:mlch-four
Các từ cùng với độ đo của chúng là $((ab)c)d$ với $3 + 2 + 1 = 6$, $(a(bc))d$ với $3 + 1 + 1 = 5$, $(ab)(cd)$ với $2 + 1 + 1 = 4$, $a((bc)d)$ với $1 + 2 + 1 = 4$, và $a(b(cd))$ với $3$. Các bước là
$$ ((ab)c)d \to (a(bc))d \to a((bc)d) \to a(b(cd)) , \qquad ((ab)c)d \to (ab)(cd) \to a(b(cd)) . $$
Đó là hai đường đi, có $3$ và $2$ bước, và không còn bước nào khác. Đây là ngũ giác.
:::

::: solution exr:mlch-strict-pentagon
1. Mọi ánh xạ trong cả hai biểu đồ là đồng nhất, nên cả hai đều nói rằng $1 = 1$.
2. Tính tự nhiên đúng với mọi $a$, $l$ và $r$, vì $M$ giao hoán. Ngũ giác có hai phép kết hợp ở một phía và ba ở phía kia. Một nhân tử $1 \otimes a$ là $1 \cdot a = a$. Vậy ngũ giác nói rằng $a^2 = a^3$, và vì $a$ khả nghịch, $a = 1$. Tam giác nói rằng $l a = r$, nên $l = r$. Câu trả lời là $a = 1$ và $l = r$, với $l$ là một phần tử khả nghịch bất kỳ.
:::

::: solution exr:mlch-group-cayley
1. Một hàm tử $G \to G$ là một ánh xạ $f$ của tập hợp $G$. Đẳng cấu $\gamma$ là đồng nhất, nên $f(xy) = f(x) y$. Hai quy tắc đúng, vì mọi cấu xạ là đồng nhất. Theo @eq:mlch-equivariant và đoạn văn sau nó, các vật là các ánh xạ $L_a$. Một phép biến đổi tự nhiên có các giá trị là ánh xạ đồng nhất, nên chỉ có các cấu xạ đồng nhất.
2. Hàm tử $\Lambda$ gửi $a$ tới $L_a$. Nó là một tương đương giữa hai phạm trù chỉ có các cấu xạ đồng nhất, nên nó là một song ánh trên các vật. Nó giữ tích và vật đơn vị. Vậy $G$ đẳng cấu với vị nhóm các ánh xạ $L_a$.
3. Vì $L_a \circ L_{a^{-1}} = L_1 = 1$, mỗi $L_a$ là một hoán vị của tập hợp $G$. Đây là chỗ duy nhất ta dùng các phần tử nghịch đảo. Với một vị nhóm, các ánh xạ $L_a$ không nhất thiết là song ánh.
:::

::: solution exr:mlch-loops
1. Ánh xạ đồng nhất $1_v$ là một cấu xạ hình thức $v \to v$. Theo @thm:mlch-coherence, $f = 1_v$, nên $f(X) = 1$.
2. Theo phần 1, cấu xạ hình thức duy nhất $a \otimes a \to a \otimes a$ có giá trị là ánh xạ đồng nhất. Lấy $u \neq 0$ trong $V$. Khi đó $c (u \otimes u) \neq u \otimes u$, vì $u \otimes u \neq 0$ và $c \neq 1$.
3. Các ánh xạ $(x \otimes y) \otimes z \mapsto x \otimes (y \otimes z)$ và $(x \otimes y) \otimes z \mapsto z \otimes (y \otimes x)$. Chúng khác nhau nếu $V$ có số chiều ít nhất $2$ và $W \neq 0$. Ánh xạ thứ nhất là phép kết hợp, nên nó là hình thức. Ánh xạ thứ hai không phải là hình thức, vì chỉ có một cấu xạ hình thức $(a \otimes b) \otimes a \to a \otimes (b \otimes a)$. Hai chữ $a$ có cùng giá trị $V$, và ánh xạ thứ hai đổi chỗ chúng.
:::

::: solution exr:mlch-free-monoid
1. Một cấu xạ hình thức $v \to w$ chỉ tồn tại nếu $\bar v = \bar w$, và hàm tử gửi nó tới ánh xạ đồng nhất của $\bar v$. Ta có $\overline{v \otimes w} = \bar v \, \bar w$ và $\bar I = ()$, nên hàm tử là ngặt. Nó đầy đủ và trung thành theo @thm:mlch-coherence: có đúng một cấu xạ $v \to w$ nếu $\bar v = \bar w$, và không có cấu xạ nào trong trường hợp ngược lại. Nó là toàn ánh trên các vật, vì $p$ là dãy chữ của $r(p)$. Vậy nó là một tương đương.
2. Ta cần các đẳng cấu $r(p) \otimes r(q) \to r(p \, q)$, và có đúng một cách chọn hình thức, tức ánh xạ $j_{p, q}$ trong chứng minh của @thm:mlch-coherence. Với vật đơn vị, lấy $1 \colon I \to r(())$. Ba đẳng thức đúng, vì chúng là đẳng thức giữa các cấu xạ hình thức. Hàm tử không ngặt: $r(a, b) \otimes r(c) = (a \otimes b) \otimes c$ không phải là từ $r(a, b, c)$.
3. Một tương đương là đầy đủ và trung thành. Giữa $\bar v$ và $\bar w$ có một cấu xạ nếu chúng bằng nhau và không có cấu xạ nào trong trường hợp ngược lại. Vậy điều đó cũng đúng cho $v$ và $w$. Cấu xạ này là một đẳng cấu, như mọi cấu xạ hình thức.
:::

::: solution exr:mlch-invertible
1. Trong một phạm trù khung, các vật đẳng cấu thì bằng nhau. Vậy $A$ khả nghịch khi và chỉ khi có một $B$ với $A \otimes B = I = B \otimes A$. Nếu $A$ và $A'$ khả nghịch với $B$ và $B'$, thì $(A \otimes A') \otimes (B' \otimes B) = I$, và theo thứ tự kia cũng vậy. Tích có tính kết hợp và $I$ là một đơn vị, vì phạm trù là ngặt. Nghịch đảo của $A$ là $B$. Vậy ta có một nhóm.
2. Chứng minh của @prop:mlch-skeletal dùng được với các thay đổi nhỏ. Đặt $D_a = F(K_a)$ và cho $\beta(a, b)$ là vô hướng của tự đẳng cấu $F(m_{a, b}) \circ \varphi$ của $D_a \otimes D_b = D_{ab}$. Các vô hướng đi qua tích theo cùng lập luận. Đẳng thức cho $\beta$ trở thành
$$ \beta(a, bc) \, \beta(b, c) = \omega(a, b, c) \, \beta(ab, c) \, \beta(a, b) , $$
nên $\omega$ là đối bờ của $\beta$. Ta không dùng đặc số của $K$ và cũng không dùng việc $G$ giao hoán.
3. Lấy các phần tử của $G$ làm vật, với $\operatorname{End}(a) = K$ và với $0$ là cấu xạ duy nhất $a \to b$ khi $a \neq b$. Cho $a \otimes b = ab$, và cho $\otimes$ là tích của $K$ trên các cấu xạ $s \colon a \to a$, $t \colon b \to b$. Nếu một trong hai nhân tử là $0$, thì tích là $0$. Đây là một phạm trù monoidal ngặt, và các vật khác nhau thì không đẳng cấu. Hàm tử $a \mapsto K_a$, với $\varphi_{a, b} = m_{a, b}$ và $\varphi_0 = 1$, là monoidal mạnh vì $\omega = 1$. Nó đầy đủ, trung thành và toàn ánh cốt yếu.
:::

::: solution exr:mlch-left-module
1. Đặt $y = 1$. Khi đó $f(x) = x f(1)$, nên $f = R_a$ với $R_a(x) = xa$. Ta có $R_a(R_b(x)) = xba$, nên $R_a \circ R_b = R_{ba}$.
2. Phép kết hợp phải đi từ $(A \otimes^{\mathrm{rev}} B) \otimes^{\mathrm{rev}} C = C \otimes (B \otimes A)$ tới $(C \otimes B) \otimes A$. Lấy $\alpha_{C, B, A}^{-1}$. Phép đơn vị trái của phạm trù mới là $\rho$, và phép đơn vị phải là $\lambda$. Ngũ giác và tam giác là ngũ giác và tam giác của $\mathcal{C}$ với các mũi tên nghịch đảo.
3. Một tự hàm tử môđun trái của $\mathcal{C}$ cũng là một tự hàm tử môđun của $\mathcal{C}^{\mathrm{rev}}$, với $\gamma$ cho $(X, Y)$ ở chỗ của $\gamma$ cho $(Y, X)$. Vậy các quy tắc của @def:mlch-module-endofunctor trở thành
$$ F(\alpha_{X, Y, Z}^{-1}) \circ \gamma_{X, Y \otimes Z} \circ (1_X \otimes \gamma_{Y, Z}) = \gamma_{X \otimes Y, Z} \circ \alpha_{X, Y, F(Z)}^{-1} , \qquad F(\lambda_X) \circ \gamma_{I, X} = \lambda_{F(X)} . $$
Với $F = - \otimes A$, lấy $\gamma_{X, Y} = \alpha_{X, Y, A}^{-1} \colon X \otimes (Y \otimes A) \to (X \otimes Y) \otimes A$. Đây là Bước 1 của @thm:mlch-strictification cho $\mathcal{C}^{\mathrm{rev}}$.
4. Theo @thm:mlch-strictification cho $\mathcal{C}^{\mathrm{rev}}$, nó tương đương với $\mathcal{C}^{\mathrm{rev}}$, qua $A \mapsto - \otimes A$. Phần 1 cho thấy cùng sự đổi thứ tự đó.
:::

::: solution exr:mlch-degree
1. Một cách đặt dấu ngoặc cho $n$ chữ có $n - 1$ tích. Gọi dãy các chữ của một tích là khối của nó. Một tích khác tích ngoài cùng là nhân tử trái hoặc nhân tử phải của một tích khác. Nếu $x \otimes y$ là nhân tử trái trong $(x \otimes y) \otimes z$, thì có một bước bắt đầu ở từ đã cho, bỏ khối của $x \otimes y$ và thêm khối của $y \otimes z$. Nếu $y \otimes z$ là nhân tử phải trong $x \otimes (y \otimes z)$, thì có một bước kết thúc ở từ đã cho, và từ ở đầu bước đó không có khối của $y \otimes z$. Vậy mỗi tích trong số $n - 2$ tích bên trong cho một cạnh, và mỗi cạnh tại từ này đến từ một tích như thế. Từ ở đầu kia có mọi khối của từ đã cho trừ một khối. Vậy các tích khác nhau dẫn tới các đỉnh khác nhau, và có $n - 2$ cạnh.
2. Mỗi cạnh có hai đầu. Vậy $V$ đỉnh có $V(n - 2)/2$ cạnh. Với $n = 5$, đó là $14 \cdot 3/2 = 21$, với $n = 6$ là $42 \cdot 4/2 = 84$, và với $n = 7$ là $132 \cdot 5/2 = 330$.
:::

::: solution exr:mlch-count
Các kết quả có trong bảng. Chương trình đếm các đường đi xuất phát ở một từ bằng tổng lấy trên các từ tiếp theo của nó, và lưu lại mỗi kết quả.

| Nhân tử | Đỉnh | Cạnh | Đường đi | Ngắn nhất | Dài nhất |
| --- | --- | --- | --- | --- | --- |
| 3 | 2 | 1 | 1 | 1 | 1 |
| 4 | 5 | 5 | 2 | 2 | 3 |
| 5 | 14 | 21 | 9 | 3 | 6 |
| 6 | 42 | 84 | 98 | 4 | 10 |
| 7 | 132 | 330 | 2981 | 5 | 15 |

Hai cột cuối là $n - 2$ và $(n - 1)(n - 2)/2$, và số cạnh phù hợp với @exr:mlch-degree. Bài kiểm tra `TestGraph` kiểm tra mọi số này.
:::

::: solution exr:mlch-lean
Chứng minh bằng tay là chứng minh của @ex:mlch-one-line. Bổ đề `leftUnitor_tensor_hom` là đẳng thức thứ nhất của @thm:mnct-kelly ở dạng $\lambda_{B \otimes C} = (\lambda_B \otimes 1_C) \circ \alpha_{I, B, C}^{-1}$. Khi đó hai phép kết hợp $\alpha_{I, B, C}$ giản ước nhau. Tính tự nhiên của $\alpha$ đưa $\lambda_B$ ra phía trước, và tam giác kết thúc chứng minh.

```lean
import Mathlib.Tactic.CategoryTheory.Monoidal.Basic
open CategoryTheory MonoidalCategory

example {V : Type*} [Category V] [MonoidalCategory V] (A B C : V) :
    (ρ_ A).hom ▷ B ▷ C ≫ (α_ A B C).hom =
      (α_ A (𝟙_ V) B).hom ▷ C ≫ (α_ A (𝟙_ V ⊗ B) C).hom ≫
        A ◁ (α_ (𝟙_ V) B C).hom ≫ A ◁ (λ_ (B ⊗ C)).hom := by
  monoidal

example {V : Type*} [Category V] [MonoidalCategory V] (A B C : V) :
    (ρ_ A).hom ▷ B ▷ C ≫ (α_ A B C).hom =
      (α_ A (𝟙_ V) B).hom ▷ C ≫ (α_ A (𝟙_ V ⊗ B) C).hom ≫
        A ◁ (α_ (𝟙_ V) B C).hom ≫ A ◁ (λ_ (B ⊗ C)).hom := by
  rw [← whiskerLeft_comp, leftUnitor_tensor_hom, Iso.hom_inv_id_assoc,
    ← associator_naturality_middle, ← comp_whiskerRight_assoc,
    MonoidalCategory.triangle]
```

Chứng minh thứ nhất không cho bạn biết nó dùng những tiên đề nào. Chứng minh thứ hai cho thấy chúng theo thứ tự của bài.
:::

::: solution exr:mlch-termination
1. Cho $m(w)$ là tổng sau: với mỗi tích $u \otimes v$ trong $w$, ta cộng số chữ của $u$, trong đó mỗi $I$ cũng được tính là một chữ. Một bước dùng phép kết hợp làm $m$ giảm đi số chữ của $x$, như trong @prop:mlch-routes. Bước $I \otimes x \to x$ bỏ một tích có nhân tử trái gồm một chữ. Bước $x \otimes I \to x$ bỏ một tích có nhân tử trái $x$. Cả hai bớt đi một chữ, nên các nhân tử trái của các tích bao quanh phần này không lớn lên. Vậy $m$ giảm ít nhất $1$ trong mỗi trường hợp.
2. Ta dùng quy nạp theo số chữ. Một từ có một chữ là $s = r(s)$ hoặc $I = r(())$. Cho $w = u \otimes v$ là một từ mà không có bước nào bắt đầu ở đó. Khi đó $u$ không phải là một tích, vì loại bước thứ nhất, và $u \neq I$, vì loại bước thứ hai. Vậy $u = s$ là một chữ của $S$. Không có bước nào bắt đầu ở $v$, nên $v = r(p)$ với một $p$ nào đó. Nếu $p = ()$, thì $v = I$, và loại bước thứ ba làm được. Vậy $p \neq ()$ và $w = s \otimes r(p) = r(s \, p)$.
3. Vì $m \ge 0$, có nhiều nhất $m(v)$ bước, và dãy bước kết thúc ở một từ $w$ mà không có bước nào bắt đầu ở đó. Theo phần 2, $w = r(p)$ với một $p$ nào đó. Các bước không thay đổi dãy chữ, nên $p = \bar w = \bar v$.
:::

::: solution exr:mlch-composite-functor
Cho $\varphi$, $\varphi'$ và $\varphi''$ là các cấu trúc của $F$, $F'$ và $F'' = F' \circ F$. Khi đó $\varphi''_{A, B} = F'(\varphi_{A, B}) \circ \varphi'_{F(A), F(B)}$ và $\varphi''_0 = F'(\varphi_0) \circ \varphi'_0$. Ta khẳng định rằng các ánh xạ tiêu chuẩn của @eq:mlch-standard-map thỏa mãn
$$ \varphi''_v = F'(\varphi_v) \circ \varphi'_v $$
với mỗi từ $v$, trong đó $\varphi'_v$ là ánh xạ tiêu chuẩn của $F'$ cho các vật $F(X_s)$. Với một chữ, cả ba ánh xạ là đồng nhất, và với $I$ đó là công thức của $\varphi''_0$. Với một tích, tính tự nhiên của $\varphi'$ cho
$$ \begin{aligned} \varphi''_{v \otimes w} &= F'(\varphi_{v(X), w(X)}) \circ \varphi'_{F(v(X)), F(w(X))} \circ \bigl( F'(\varphi_v) \otimes F'(\varphi_w) \bigr) \circ (\varphi'_v \otimes \varphi'_w) \\ &= F'(\varphi_{v(X), w(X)}) \circ F'(\varphi_v \otimes \varphi_w) \circ \varphi'_{v(FX), w(FX)} \circ (\varphi'_v \otimes \varphi'_w) = F'(\varphi_{v \otimes w}) \circ \varphi'_{v \otimes w} . \end{aligned} $$
Trên các vật, cả hai hàm tử áp dụng $F' \circ F$ cho mỗi thành phần. Với một cấu xạ $f \colon \mathbf{X} \to \mathbf{Y}$, ta được
$$ G_{F'}(G_F(f)) = \varphi_{F\mathbf{Y}}'^{-1} \circ F' \bigl( \varphi_{\mathbf{Y}}^{-1} \circ F(f) \circ \varphi_{\mathbf{X}} \bigr) \circ \varphi'_{F\mathbf{X}} = \varphi_{\mathbf{Y}}''^{-1} \circ F''(f) \circ \varphi''_{\mathbf{X}} = G_{F''}(f) . $$
:::

::: hint exr:mlch-direct
Theo @exr:mlch-termination, mỗi từ có các đường đi tới dạng chuẩn của nó. Chứng minh bằng quy nạp theo $m$ rằng mọi đường đi đó cho cùng một cấu xạ hình thức. Hai bước bắt đầu ở cùng một từ và chồng lên nhau thuộc các loại sau:

- hai phép kết hợp, khép lại bằng ngũ giác;
- $(I \otimes y) \otimes z$, $(x \otimes I) \otimes z$ và $(x \otimes y) \otimes I$, mỗi từ với một phép kết hợp và với việc bỏ vật đơn vị, khép lại bằng đẳng thức thứ nhất của @thm:mnct-kelly, bằng tam giác và bằng đẳng thức thứ hai của @thm:mnct-kelly;
- $I \otimes I$ với hai cách bỏ một vật đơn vị, khép lại bằng $\lambda_I = \rho_I$.

Mọi cặp khác cho các hình vuông, theo tính tự nhiên của $\alpha$, $\lambda$ và $\rho$ và vì $\otimes$ là một hàm tử.
:::
