---
title: "Lời giải"
source: content/F13-proof-theory/04-gentzen/solutions.md
source_hash: "ae15ef75"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gent-opening

1. Đó là các phép cắt trên $0 + 0 = 0$ và $0 + S(0) = S(0)$. Chúng nối dòng 1 với hai trường hợp $y = 0$ và $y = S(0)$ của dòng 2, và cho ta $0 + 2 = 2$ cho số hạng số 2. Phép cắt ở dòng 5 vẫn còn, và bây giờ nó có thể đi lên.
2. Với các hạng thức đóng. Một hạng thức $t$ như vậy có một giá trị $n$, và $n$ phép cắt dẫn đến $A(\bar{n})$. Bước từ $A(\bar{n})$ đến $A(t)$ chỉ cần các đẳng thức giữa những hạng thức đóng. Nếu $t$ chứa một biến thì ta không biết phải lấy bao nhiêu phép cắt.
3. “Không”. Định lý nói rằng không công thức nào của *số học* định nghĩa được tính đúng của các câu số học. Lý thuyết tập hợp dùng một công thức trong ngôn ngữ của chính nó.
:::

::: answer chk:gent-pax

1. Công thức thứ nhất là một định lý của logic thuần túy. Công thức thứ hai không phải là một định lý, vì nó sai trong $(\mathbb{N}, \emptyset)$.
2. “Không”. Mỗi số $x$ có phần tử đứng trước là $S(x)$, nên quan hệ này không bị chặn dưới tốt. Với $M = \emptyset$, công thức $\mathrm{Prog}_\sqsubset(X)$ đúng: phần tử đứng trước $x$ không bao giờ thuộc $M$. Nhưng $\forall x \, X(x)$ sai.
3. Mọi số. Không mã nào nhỏ hơn 0, nên không số nào có phần tử đứng trước, và một tập lũy tiến chứa mỗi số không có phần tử đứng trước.
:::

::: answer chk:gent-omega-rule

1. Với mỗi $n$, literal $\bar{n} < \overline{n + 1}$ đúng, nên nó là một tiên đề. Một bước cho $\exists$ cho ta $\exists y \, (n < y)$ với chiều cao 1, và quy tắc ω cho ta câu này với chiều cao 2.
2. “Có”. Dãy $X(n), \neg X(n)$ là một tiên đề. Một bước cho $\exists$ cho ta $X(n), \exists x \, \neg X(x)$ với chiều cao 1. Quy tắc ω cho ta dãy suy diễn này với chiều cao 2.
3. Có thể cần đến literal $X(n)$ cho một tiên đề $X(n), \neg X(n)$. Dãy suy diễn không có literal ấy có thể không suy dẫn được, chẳng hạn $\neg X(n)$.
4. Số thứ tự nhỏ nhất lớn hơn mọi $n$ là $\omega$.
:::

::: answer chk:gent-embedding

1. Các tiên đề có chiều cao $\omega + 5$ và $\omega + 7$. Hai phép cắt cho ta $\omega + 9$.
2. Các tiền đề có các chiều cao hữu hạn $2r + 2n$, và chiều cao của kết luận là số thứ tự nhỏ nhất lớn hơn chúng. Đó là $\omega$. Tổng của các số thứ tự cho ta cùng số này, vì $2r + \omega = \omega$.
3. Trong quy tắc cho $\forall$. Các tiền đề ứng với các số $n$ khác nhau phải có cùng các công thức ngữ cảnh $\Gamma\sigma$. Nếu $y$ tự do trong $\Gamma$ thì các công thức ấy sẽ phụ thuộc vào $n$.
:::

::: answer chk:gent-elimination

1. Ta dùng $2_3(\omega + 1)$. Các bước là $2^{\omega + 1} = \omega \cdot 2$, rồi $2^{\omega \cdot 2} = \omega^2$, rồi $2^{\omega^2} = 2^{\omega \cdot \omega} = \omega^\omega$.
2. Phép suy dẫn bên phải có một tiền đề với chiều cao $\beta' < \beta$, nên $\beta \ne 0$. Tổng tự nhiên tăng ngặt theo mỗi đối số, nên $\alpha = \alpha \oplus 0 < \alpha \oplus \beta$.
3. Nếu công thức chính là $C$ và các vai trò đổi chỗ cho nhau thì ta cần $\alpha' + \beta < \alpha + \beta$ với $\alpha' < \alpha$. Điều này sai đối với tổng thông thường: $0 + \omega = 1 + \omega$.
4. Theo @cor:gent-below-epsilon, mỗi bước dẫn từ một số thứ tự nhỏ hơn $\varepsilon_0$ đến một số thứ tự nhỏ hơn $\varepsilon_0$, và chỉ có $\rho$ bước.
:::

::: answer chk:gent-boundedness

1. Phần tử đứng trước 5 là 3, và phần tử đứng trước 3 là 1. Vậy $|5| = 2$. Nói chung $|2k| = |2k + 1| = k$, và kiểu là $\omega$.
2. Công thức $\neg P$ chứa literal $\neg X(x)$ và không dương. Khi đó định lý cũng sẽ không nói được gì. Công thức $\neg P$ đúng trong $(\mathbb{N}, M_\gamma)$ mỗi khi có một số nào đó có vị trí $\gamma$.
3. Lần đầu là chính $\beta$, và sau đó là $\beta' = \beta + 2^{\alpha'}$.
4. Kiểu của thứ tự này là $\omega$, nên số thứ tự của $\mathsf{PA}$ ít nhất là $\omega$.
:::

::: answer chk:gent-jump

1. Công thức $A'(1)$: nếu $A$ đúng ở dưới một chỗ $\eta$ thì $A$ đúng ở dưới $\eta + \omega$. Công thức $\mathrm{TI}(1, A')$: nếu $A'$ lũy tiến thì $A'(0)$ đúng. Theo @lem:gent-jump, từ đó suy ra $\mathrm{TI}(\omega, A)$.
2. Mọi công thức ấy đều đúng, vì $A(\zeta)$ đúng với mọi $\zeta$.
3. Ba. Ta có $e_2 = \omega^{\omega^\omega} < \alpha < e_3$.
4. Trong trường hợp $\delta \ne 0$, cho công thức $B(k)$ nói rằng $A$ đúng ở dưới $\eta + \omega^{\xi'} \cdot k$.
:::

::: answer chk:gent-names

1. Quy tắc cuối là quy tắc ω với công thức chính $\forall x \, X(x)$. Phần số $n$ là $\mathsf{E}\mathsf{E}\,\mathsf{Ex}^n(\mathsf{Id}(X(n)))$. Hạng của công thức là 1, nên $\mathsf{Id}$ có số thứ tự 2, và tên đã cho có số thứ tự $\omega^{\omega^2}$.
2. Khi đó $\neg C$ cũng là một literal, và không quy tắc nào có công thức chính là một literal.
3. Phép cắt trên $B_j$ bỏ $\neg B_j$ khỏi dãy suy diễn cuối. Sau tất cả các phép cắt, không còn công thức nào trong số đó, và $\mathsf{E}$ không thay đổi dãy suy diễn cuối.
4. Phép lặp tại một phép cắt. Nếu cả hai phần có số thứ tự $\omega$ thì $o(h) = \omega + 1$, nhưng phần mới có $\omega \oplus \omega = \omega \cdot 2$, một số lớn hơn.
:::

::: answer chk:gent-computing

1. Đó là hai dòng `case r.Kind == AxR:` và `return h.Sub[0].Rule()`, trong đó `r` là quy tắc của tên thứ hai.
2. Mỗi dãy suy diễn trên đường đi không có công thức nào khác ngoài literal sai $\bar{0} = \bar{1}$, và đó không phải là một tiên đề. Nhưng đường đi phải kết thúc. Vậy không có tên nào như thế.
3. Lời gọi `h1.Rule()`, trong đó `h1` là `h.Sub[1]`, một phần của biểu thức.
:::

## Bài tập

::: solution exr:gent-forall-exists
Literal $\overline{n + 1} = \overline{n + 1}$ đúng. Một bước cho $\exists$ với số $n + 1$ cho ta $\exists y \, (y = \overline{n + 1})$, và đây là tiền đề số $n$ của quy tắc ω. Chiều cao là 2.

Dãy suy diễn cuối có một công thức, và công thức ấy không phải là literal. Vậy dãy này không phải là tiên đề, và quy tắc cuối là quy tắc ω. Tiền đề số $n$ là tập con của tập gồm hai công thức $\forall x \, \exists y \, (y = S(x))$ và $\exists y \, (y = \overline{n + 1})$. Tiền đề này cũng không phải là tiên đề, nên chiều cao của nó ít nhất là 1. Do đó chiều cao của kết luận ít nhất là 2.
:::

::: solution exr:gent-three-quantifiers
Hạng là 4, nên chiều cao là 4. Với $x = n$, lấy $y = n$. Với mỗi $z = k$, một trong hai literal $\neg (\bar{k} < \bar{n})$ và $\bar{k} < \bar{n}$ đúng, và literal đó là một tiên đề. Một bước cho $\vee$ cho ta chiều cao 1, quy tắc ω cho $z$ cho ta chiều cao 2, bước cho $\exists$ cho ta chiều cao 3 và quy tắc ω cho $x$ cho ta chiều cao 4. Mỗi số $y \ge n$ cũng dùng được như vậy.
:::

::: solution exr:gent-omega-two
Gọi $G(x)$ là công thức $\exists z \, (x = z + z)$. Khi đó $y \sqsubset x$ là
$$ \bigl( G(y) \wedge \neg G(x) \bigr) \vee \bigl( y < x \wedge ( G(y) \leftrightarrow G(x) ) \bigr) , $$
và $\mathrm{Prog}_\sqsubset(X)$ là $\forall x \, ( \forall y \, (y \sqsubset x \rightarrow X(y)) \rightarrow X(x) )$. Các phần tử đứng trước 6 là 0, 2 và 4, nên $|6| = 3$. Các phần tử đứng trước 7 là mọi số chẵn cùng với 1, 3, 5, nên $|7| = \omega + 3$. Kiểu là $\omega \cdot 2$. Tập $M_\omega$ gồm các số chẵn.
:::

::: solution exr:gent-power-normal-form
Ta có $2^{\omega \cdot 3 + 2} = (2^\omega)^3 \cdot 4 = \omega^3 \cdot 4$. Bước thứ hai cho ta $2^{\omega^3 \cdot 4} = (2^{\omega^3})^4$. Vì $\omega^3 = \omega \cdot \omega^2$ nên $2^{\omega^3} = \omega^{\omega^2}$. Vậy chiều cao là $\omega^{\omega^2 \cdot 4}$.
:::

::: solution exr:gent-inversion-proof

1. *Phần 2.* Ta dùng quy nạp theo $\alpha$ và chỉ ra khẳng định cho $A$. Nếu $\Gamma, A \wedge B$ là một tiên đề thì các literal làm cho nó là tiên đề thuộc $\Gamma$, nên $\Gamma, A$ là một tiên đề. Nếu công thức chính là $A \wedge B$ thì nhờ phép làm yếu, một tiền đề là $\Gamma, A \wedge B, A$ với một chiều cao $\alpha_0 < \alpha$. Giả thiết quy nạp cho ta $\Gamma, A$ với chiều cao $\alpha_0$, và phép làm yếu cho ta chiều cao $\alpha$. Trong trường hợp còn lại, ta dùng giả thiết quy nạp cho mỗi tiền đề, rồi dùng cùng quy tắc ấy. *Phần 4.* Làm như trên với $A, B$ ở chỗ của $A \vee B$. Nếu công thức chính là $A \vee B$ thì tiền đề là $\Gamma, A \vee B, A$ hoặc $\Gamma, A \vee B, B$. Trong cả hai trường hợp, giả thiết quy nạp cho ta $\Gamma, A, B$.
2. Dãy $\neg X(0), X(0)$ là một tiên đề, và một bước cho $\exists$ cho ta $\neg X(0), \exists x \, X(x)$. Tương tự, ta được $\neg X(1), \exists x \, X(x)$. Bước cho $\wedge$ cho ta $\Gamma, \exists x \, X(x)$. Bây giờ hãy xét $\Gamma, X(n)$. Với $n = 0$, lấy $M = \{1\}$, và với $n \ne 0$, lấy $M = \{0\}$. Trong $(\mathbb{N}, M)$, công thức của $\Gamma$ sai và $X(n)$ sai. Theo @prop:gent-omega-sound, dãy suy diễn này không suy dẫn được. Quy tắc cho $\exists$ thực hiện một sự lựa chọn, và ở các nhánh khác nhau, sự lựa chọn ấy có thể khác nhau.
:::

::: solution exr:gent-induction-rule
Đặt $E = \exists x \, (A(x) \wedge \neg A(S(x)))$.

1. Đặt $\Gamma = \neg A(0), E$. Dãy suy diễn $\Gamma, A(0)$ suy dẫn được theo @lem:focl-identity. Cùng bổ đề ấy cho ta $A(y), \neg A(y)$ và $\neg A(S(y)), A(S(y))$. Một bước cho $\wedge$ và một bước cho $\exists$ cho ta $E, \neg A(y), A(S(y))$. Biến $y$ không tự do trong $\Gamma$. Vậy quy tắc quy nạp cho ta $\Gamma, A(z)$ với một biến mới $z$, và sau đó là $\Gamma, \forall x \, A(x)$. Bốn bước cho $\vee$ cho ta $J$, như trong @lem:gent-induction.
2. Cho trước $\Gamma, A(0)$ và $\Gamma, \neg A(y), A(S(y))$. Từ dãy suy diễn thứ hai, ta được $\Gamma, \neg A(y) \vee A(S(y))$ bằng hai bước cho $\vee$, rồi được $\Gamma, \forall x \, (\neg A(x) \vee A(S(x)))$. Cùng với dãy suy diễn thứ nhất, một bước cho $\wedge$ cho ta $\Gamma, A(0) \wedge \forall x \, (\neg A(x) \vee A(S(x)))$. Dãy $A(t), \exists x \, \neg A(x)$ cũng suy dẫn được. Thêm một bước cho $\wedge$ cho ta $\Gamma, A(t), \neg J$, vì $\neg J$ là hội của hai công thức này. Một phép cắt với $J$ cho ta $\Gamma, A(t)$.
3. Cho $A$ là một định lý. Theo @prop:gent-calculus, một dãy suy diễn $\neg B_1, \dots, \neg B_k, A$ suy dẫn được, trong đó một số $B_i$ là các tiên đề quy nạp. Theo phần 1, các $B_i$ này suy dẫn được khi dùng quy tắc quy nạp, kể cả với các lượng từ ở phía trước chúng. Các phép cắt loại bỏ chúng. Ngược lại, theo phần 2, một phép suy dẫn có dùng quy tắc này trở thành một phép suy dẫn từ các tiên đề quy nạp. Đối với các biến tự do của $J$, ta dùng bao đóng của $J$. Vậy mỗi dãy suy diễn suy dẫn được là một hệ quả của các tiên đề của $\mathsf{PA}(X)$.
:::

::: solution exr:gent-ti-height

1. Giả sử khẳng định đúng với mọi $m \sqsubset n$. Ta chỉ ra rằng với mỗi $m$, dãy $\neg P, \neg (m \sqsubset n) \vee X(m)$ có một phép suy dẫn với chiều cao $c \cdot |n| + r + 1$. Nếu $m \sqsubset n$ thì $\neg P, X(m)$ có chiều cao $c \cdot (|m| + 1) \le c \cdot |n|$, và ta dùng một bước cho $\vee$. Nếu không có $m \sqsubset n$ thì $\neg (m \sqsubset n)$ đúng và có chiều cao $r$ theo @thm:gent-omega-complete, và ta dùng một bước cho $\vee$. Quy tắc ω cho ta $\neg P, F(n)$ với chiều cao $c \cdot |n| + r + 2$. Dãy suy diễn $\neg X(n), X(n)$ là một tiên đề. Một bước cho $\wedge$ và một bước cho $\exists$ với công thức chính $\neg P$ cho ta $\neg P, X(n)$ với chiều cao $c \cdot |n| + r + 4 = c \cdot (|n| + 1)$.
2. Với mỗi $n$, ta có $|n| + 1 \le \sigma$, nên mọi chiều cao này đều nhiều nhất là $c \cdot \sigma$. Quy tắc ω cho ta $\neg P, \forall x \, X(x)$ với chiều cao $c \cdot \sigma + 1$. Hai bước cho $\vee$ cho ta câu cần có.
3. Ta có $c \cdot \varepsilon_0 = \varepsilon_0$, và các chiều cao $c \cdot (|n| + 1)$ đều nhỏ hơn $\varepsilon_0$. Vậy quy tắc ω cho ta chiều cao $\varepsilon_0$, và câu này có chiều cao $\varepsilon_0 + 2$. Mặt khác, một phép suy dẫn với chiều cao $\alpha$ cho ta $|n| < 2^\alpha$ với mọi $n$. Vậy $\varepsilon_0 \le 2^\alpha$, và điều này sai với $\alpha < \varepsilon_0$. Các chiều cao từ $\varepsilon_0 + 2$ trở lên là có thể, còn các chiều cao nhỏ hơn $\varepsilon_0$ là không thể.

   Ta có thể nói nhiều hơn: chiều cao nhỏ nhất là $\varepsilon_0 + 1$. Câu này là một phép tuyển, nên bước cuối là một bước cho $\vee$. Bằng phép nghịch đảo, tiền đề của bước này cho ta, với mỗi $n$, một phép suy dẫn của $\neg P, X(n)$ với cùng chiều cao. Vậy tiền đề có chiều cao ít nhất là $\varepsilon_0$. Để đạt $\varepsilon_0 + 1$, hãy làm bước cho $\vee$ với phần $\neg P$ trong mỗi tiền đề của quy tắc ω, chứ không phải ở dưới quy tắc ấy.
:::

::: solution exr:gent-no-free-variable

1. Cho $A(x)$ là $x = x$, và lấy thứ tự của @exr:gent-omega-two và $n = 1$. Dãy suy diễn chứa literal đúng $\bar{1} = \bar{1}$, nên nó là một tiên đề. Nhưng $|1| = \omega$.
2. Quan hệ này bị chặn dưới tốt, nên $\mathrm{TI}_\sqsubset(A)$ là một câu đúng không có $X$. Theo @thm:gent-omega-complete, hạng của nó là đủ để làm chiều cao.
3. Trong trường hợp công thức chính là $\neg P$. Ở đó $F(s)$ đúng, và với $X = M_\gamma$, điều này nói rằng mọi phần tử đứng trước $s$ có vị trí nhỏ hơn $\gamma$. Khi $A$ ở chỗ của $X$, nó chỉ nói rằng $A$ đúng với các phần tử đứng trước $s$. Điều này không cho ta cận nào cho $|s|$. Tập các số $n$ mà $A(n)$ đúng không lớn lên theo chiều cao như $M_\gamma$.
:::

::: solution exr:gent-pairs
Giả sử có tiền đề của phép kéo theo, và ta gọi nó là tính lũy tiến. Phép quy nạp ngoài là quy nạp theo $a$ cho công thức $G(a) = \forall c < a \, \forall d \; A(c, d)$. Công thức $G(0)$ đúng. Giả sử $G(a)$ đúng. Phép quy nạp trong là quy nạp theo $b$ cho công thức $H(b) = \forall d < b \; A(a, d)$. Công thức $H(0)$ đúng. Nếu $H(b)$ đúng thì $A(c, d)$ đúng với mọi $(c, d) < (a, b)$: với $c < a$ là do $G(a)$ và với $c = a$ là do $H(b)$. Vậy $A(a, b)$ đúng, và điều này cho ta $H(b + 1)$. Phép quy nạp trong cho ta $\forall b \, H(b)$, nên có $A(a, d)$ với mọi $d$, và đó là $G(a + 1)$. Phép quy nạp ngoài cho ta $\forall a \, G(a)$, và đó là khẳng định cần chứng minh.

Với các danh sách gồm $k$ số, ta cần $k$ phép quy nạp, phép này ở bên trong phép kia. Cách này chứng minh quy nạp siêu hạn đến $\omega^k$ với mỗi $k$. Với $\omega^\omega$, số các phép quy nạp sẽ không cố định.
:::

::: solution exr:gent-jump-quantifiers

1. Công thức $A'(\xi)$ tương đương với $\forall \eta \, \bigl( \exists \zeta \, (\zeta \prec \eta \wedge \neg A(\zeta)) \vee \forall \zeta \, (\zeta \prec \eta + \omega^\xi \rightarrow A(\zeta)) \bigr)$. Phần thứ nhất trong dấu ngoặc tương đương với một công thức $\Sigma_n$, và phần thứ hai tương đương với một công thức $\Pi_n$. Cả hai tương đương với các công thức $\Pi_{n + 1}$, và tuyển của chúng cũng vậy. Lượng từ $\forall \eta$ ở phía trước nhập vào khối đầu tiên.
2. Theo phần 1, bước nhảy thứ $k$, viết là $A^{(k)}$, tương đương với một công thức $\Pi_{k + 1}$. Công thức $\mathrm{TI}(\omega, A^{(k)})$ được chứng minh bằng quy nạp thông thường cho “$A^{(k)}$ đúng ở dưới $n$”. @lem:gent-jump dùng quy nạp thông thường cho “$A^{(j)}$ đúng ở dưới $\eta + \omega^{\xi'} \cdot i$” với $j < k$, trong đó $i$ là biến quy nạp. Tất cả các công thức này đều tương đương với các công thức $\Pi_{k + 1}$. Vậy quy nạp cho các công thức $\Pi_{k + 1}$ là đủ.
:::

::: solution exr:gent-true-pi-one

1. Câu $B$ đúng và không có $X$. Theo @thm:gent-omega-complete, nó có một phép suy dẫn không có cắt với một chiều cao hữu hạn. Trong chứng minh của @thm:gent-embedding, hãy cắt trên $B$ như với các tiên đề của $\mathsf{Q}$. Chiều cao lại là $\omega + m$.
2. Phép khử cắt không nhìn vào các tiên đề, nên một định lý $A$ của $T$ có một phép suy dẫn không có cắt với một chiều cao nhỏ hơn $\varepsilon_0$. Câu $B$ đúng, nên mọi định lý của $T$ đúng trong $(\mathbb{N}, M)$ với mỗi $M$. Phần còn lại của chứng minh của @thm:gent-ordinal không thay đổi. Vậy số thứ tự nhiều nhất là $\varepsilon_0$. Nó ít nhất là $\varepsilon_0$, vì $T$ chứa $\mathsf{PA}(X)$.
3. “Không”. Thứ tự $\prec_{\varepsilon_0}$ có kiểu $\varepsilon_0$, mà phần 2 chỉ cho phép các kiểu nhỏ hơn. Nhưng $T$ chứng minh $\mathrm{Con}_{\mathsf{PA}}$, còn $\mathsf{PA}$ thì không. Vậy hai lý thuyết có cùng số thứ tự có thể có các định lý số học khác nhau. Số thứ tự đo xem một lý thuyết chứng minh được những thứ tự tốt nào đối với các tập tùy ý.
:::

::: solution exr:gent-true-any

1. Một chứng minh trong $T$ dùng hữu hạn câu đúng. Mỗi câu có một phép suy dẫn với một chiều cao hữu hạn, theo @thm:gent-omega-complete. Vậy lời giải của @exr:gent-true-pi-one lại dùng được.
2. Các mã được sắp thứ tự tốt theo @thm:onot-order-type, nên $\mathrm{TI}(\varepsilon_0, A)$ đúng. Câu này không có $X$, nên nó là một tiên đề của $T$.
3. Trong phần 2, mỗi công thức $A$ có tiên đề riêng của nó, và tiên đề ấy nói về một tập duy nhất mà $A$ định nghĩa. Công thức $\mathrm{TI}(\varepsilon_0, X)$ nói về mọi tập số, và phần lớn các tập ấy không được công thức nào định nghĩa. Theo phần 1 và @thm:gent-ordinal cho $T$, không có chứng minh nào của nó.
:::

::: solution exr:gent-next-epsilon

1. Gọi $q$ là hạng của $A$. Trong lời giải của @exr:gent-ti-height, hãy thay $X$ bằng $A$. Thay đổi duy nhất là ở tiên đề $\neg X(n), X(n)$. Ở chỗ của nó, ta có $\neg A(n), A(n)$ với chiều cao $2q$. Với $c = r + 2q + 4$, cùng cách đếm ấy cho ta $\neg \mathrm{Prog}(A), A(n)$ với chiều cao $c \cdot (|n| + 1) < \varepsilon_0$ với mỗi mã $n$. Các phần $\operatorname{Code}(x)$ của công thức tốn hữu hạn bước, và một số $c$ lớn hơn bao gồm cả các bước ấy. Quy tắc ω cho ta chiều cao $\varepsilon_0$, còn các bước cho $\vee$ và cho các lượng từ ở phía trước cộng thêm một số hữu hạn.
2. Theo phần 1 và chứng minh của @thm:gent-embedding, mỗi định lý của $T$ có một phép suy dẫn với một chiều cao $\varepsilon_0 + m$ và một hạng cắt $\rho$. Tổng tự nhiên của hai số thứ tự bất kỳ được định nghĩa bằng dạng chuẩn cơ số $\omega$ của chúng, và các luật của nó đúng một cách tổng quát. Vậy @thm:gent-cut-elimination cho ta một phép suy dẫn không có cắt với chiều cao $2_\rho(\varepsilon_0 + m)$. Nếu $\gamma < \varepsilon_1$ thì $2^\gamma \le \omega^\gamma < \varepsilon_1$, vì $\varepsilon_1$ là cận trên nhỏ nhất của một dãy mà trong đó, kể từ phần tử thứ hai, mỗi phần tử là $\omega$ lũy thừa phần tử đứng trước nó. Mọi tiên đề của $T$ đều đúng trong mỗi $(\mathbb{N}, M)$. Vậy @thm:gent-boundedness cho ta các kiểu nhỏ hơn $\varepsilon_1$, như trong @thm:gent-ordinal.
3. Các mã là $0$, ký hiệu mới $e$, và các tổng không tăng của những lũy thừa $\omega^a$ và những ký hiệu $e$. Ký hiệu $e$ được so sánh như lũy thừa $\omega^e$, còn chính biểu thức $\omega^e$ thì không được phép dùng, vì $\omega^{\varepsilon_0} = \varepsilon_0$. Các mã nhỏ hơn $e$ là các mã cũ. Trong $T$, giả sử $A$ lũy tiến. Tiên đề $\mathrm{TI}(\varepsilon_0, A)$ cho ta $A(\zeta)$ với mọi $\zeta \prec e$, và vì vậy cho ta $A(e)$. Điều này chứng minh $\mathrm{TI}(\varepsilon_0 + 1, A)$ với mỗi $A$. @lem:gent-jump chỉ dùng các luật của mã, nên nó đúng với các mã mới. Như trong @thm:gent-lower, ta được $\mathrm{TI}(\alpha, A)$ với mỗi $\alpha$ trong dãy định nghĩa $\varepsilon_1$, và sau đó với mỗi $\alpha < \varepsilon_1$. Như trong @cor:gent-ordinal-of-pa, số thứ tự là $\varepsilon_1$.
:::

::: solution exr:gent-other-bases

1. Đặt $C = \forall x \, X(x)$ và $h = \mathsf{K}_C(\mathsf{Id}(C), \mathsf{Id}(C))$. Các phần có số thứ tự 2, và $o(h) = 3$. Phần của $\mathsf{E} h$ là $\mathsf{R}_C(\mathsf{E} \, \mathsf{Id}(C), \mathsf{E} \, \mathsf{Id}(C))$. Với các lũy thừa của 2, phần này sẽ có số thứ tự $2^2 \oplus 2^2 = 8$, và $\mathsf{E} h$ sẽ có số thứ tự $2^3 = 8$. Số thứ tự sẽ không giảm.
2. Ta có $3^\omega = \sup_n 3^n = \omega$. Vậy $3^{\omega \cdot \beta + n} = (3^\omega)^\beta \cdot 3^n = \omega^\beta \cdot 3^n$ theo @prop:oar-exp-laws. Cho $\alpha \le \delta < \gamma$ và $\delta = \omega \cdot \beta + n$. Khi đó $3^\alpha \oplus 3^\delta \le 3^\delta \oplus 3^\delta = \omega^\beta \cdot (2 \cdot 3^n)$. Số này nhỏ hơn $\omega^\beta \cdot 3^{n + 1} = 3^{\delta + 1} \le 3^\gamma$.
3. Chứng minh của @thm:gent-names dùng hai điều về phép lũy thừa trong $o(\mathsf{E} h)$: nó tăng ngặt, và tổng tự nhiên của hai lũy thừa nhỏ hơn thì nhỏ hơn lũy thừa lớn hơn. Phần 2 cho ta cả hai, và $\mathsf{PRA}$ có thể chứng minh chúng từ các luật của mã. Với tên trong @eq:gent-small-name, ta có $o(h) = \omega + 1$. Vậy $\mathsf{E} h$ có số thứ tự $3^{\omega + 1} = \omega \cdot 3$, và $\mathsf{E}\mathsf{E} h$ có số thứ tự $3^{\omega \cdot 3} = \omega^3$.
:::

::: solution exr:gent-pi-one-by-descent

1. Theo @thm:gent-consistency, $\mathsf{PRA}$ cùng với nguyên lý ấy chứng minh $\mathrm{Con}_{\mathsf{PA}}$. Theo phần 3 của @exr:hilp-pi-one-reflection, ta có $\mathsf{PRA} \vdash \mathrm{Con}_{\mathsf{PA}} \rightarrow \theta(x)$, vì $\mathsf{PA} \vdash \theta^{\circ}(x)$.
2. Nếu $\mathrm{Con}_{\mathsf{PA}}$ đúng thì không có $p$ nào là một chứng minh của $0 = 1$. Vậy $d(p, i) = 0$ với mọi $p$ và $i$, theo định nghĩa của $d$. Khi đó $d(p, 1) \prec d(p, 0)$ sai, và $i = 0$ là một nhân chứng cho nguyên lý giảm.
3. Xét như những câu, hai câu này nói cùng một điều, trên nền $\mathsf{PRA}$. Định lý cho thấy nhiều hơn: một chứng minh của $0 = 1$ sẽ cho ta một dãy giảm trong một thứ tự cố định. Thứ tự của các mã được định nghĩa mà không hề nghĩ đến $\mathsf{PA}$, và ta hiểu nó từ chính nó. Trong @prop:onot-pathological, thứ tự được tạo ra từ phát biểu về tính phi mâu thuẫn, và ta không biết thêm được gì về $\mathsf{PA}$ từ đó. Nguyên lý giảm cho *mọi* hàm, hoặc lược đồ $\mathrm{TI}(\varepsilon_0, A)$, hoàn toàn không nhắc đến các chứng minh, và nó kéo theo nguyên lý cho $d$.
:::

::: solution exr:gent-finite-derivations
Gợi ý. Chứng minh đầy đủ có trong Mục 12 của cuốn sách của Takeuti [@takeuti1987], cho các dãy suy diễn có hai phía.

1. Trong phần cuối không có bước nào cho $\forall$, nên ở đó không cần biến nào làm biến riêng, trừ trong các phép quy nạp.
2. Các tiền đề là $\Gamma, A(0)$ và $\Gamma, \neg A(y), A(S(y))$. Đặt $0, 1, \dots, n - 1$ vào chỗ của $y$ trong các bản sao của phép suy dẫn thứ hai, trong đó $n$ là giá trị của $t$. Việc này không thay đổi các số thứ tự. Bước từ $A(\bar{n})$ đến $A(t)$ là một phép suy dẫn hữu hạn không có quy nạp, và số thứ tự của nó là một số tự nhiên.
3. Gọi $\alpha$ và $\beta$ là các số thứ tự của các tiền đề, và gọi $\omega^\mu$ là số hạng lớn nhất của $\alpha \oplus \beta$. Tổng tự nhiên của $\alpha$, hữu hạn bản sao của $\beta$ và một số hữu hạn thì nhỏ hơn $\omega^{\mu + 1}$. Vậy hãy gán cho phép quy nạp số thứ tự mà một phép cắt sẽ nhận, với $\omega^{\mu + 1}$ ở chỗ của $\alpha \oplus \beta$.
4. Nếu một công thức của một phép cắt trong phần cuối chỉ đến từ các tiên đề thì hãy bỏ phép cắt ấy. Để tìm đúng phép cắt, hãy đi lên từ dòng cuối. Ở mỗi phép cắt, lấy một tiền đề chứa một công thức đến từ một quy tắc logic. Đối với phép cắt mới trên $C_k$, hãy đi xuống từ phép cắt cũ đến dòng đầu tiên có mức nhỏ hơn hạng của $C$. Đặt phép cắt mới ở đó, với hai bản sao của phép suy dẫn ở phía trên nó.
5. Trong mỗi bản sao thiếu một quy tắc logic, nên số thứ tự của bản sao nhỏ hơn ở dòng mà hai bản sao gặp nhau. Ở đó mức giảm xuống, nên có một ký hiệu $\omega$ mới đứng ở phía trước, và $\omega^{\alpha'} \oplus \omega^{\alpha''} < \omega^\alpha$ với $\alpha', \alpha'' < \alpha$. Nguyên lý giảm cho dãy các số thứ tự hoàn tất chứng minh, và $\mathsf{PRA}$ chứng minh phần còn lại.
:::

::: solution exr:gent-twenty

1. Ba tên đầu tiên có các số thứ tự $\omega^{\omega^{\omega + 1}}$, $\omega^{\omega^\omega + \omega}$ và $\omega^{\omega^\omega + 1} + \omega^{\omega^\omega}$, như trong @ex:gent-names. Sau đó đến $\omega^{\omega^{16}}, \omega^{\omega^{15}}, \dots, \omega^{\omega^1}$ và $\omega^{\omega^0} = \omega$. Đó là 17 tên. Tên cuối cùng là một tiên đề, nên đường đi có đúng 20 tên.
2. Các số cần tìm là $6, 8, 10, \dots, 22$, tức là $2n + 4$. Sau ba phép lặp, đường đi đi qua răng số $n$, với các chiều cao $2n, 2n - 1, \dots, 0$. Như vậy có $3 + (2n + 1)$ tên.
3. Tiền đề thứ hai của một bước cho $\wedge$ là tiên đề $\neg X(i + 1), X(i + 1)$, với $i$ là số của bước cho $\exists$ ở ngay dưới nó. Vậy đường đi kết thúc ở tên tiếp theo, và số thứ tự của tên ấy là $\omega$.
:::

::: solution exr:gent-lean-induction
Tệp dưới đây đã được kiểm tra bằng Lean 4 và Mathlib. Nó không có `sorry` và không dùng tiên đề nào. Trong mỗi quy tắc, công thức chính là một phần tử của dãy suy diễn cuối, và nó ở lại trong các tiền đề. Định lý `tooth` là khẳng định thứ nhất của @lem:gent-induction. Phép tính này không có chiều cao.

```lean
import Mathlib.Data.Set.Insert

/-- Closed formulas. A quantifier has all its instances as an argument. -/
inductive Fm
  | pos (n : ℕ) | neg (n : ℕ)
  | and (A B : Fm) | or (A B : Fm)
  | all (A : ℕ → Fm) | ex (A : ℕ → Fm)

namespace Fm

/-- The negation: it exchanges the signs. -/
def not : Fm → Fm
  | pos n => neg n
  | neg n => pos n
  | and A B => or A.not B.not
  | or A B => and A.not B.not
  | all A => ex fun n => (A n).not
  | ex A => all fun n => (A n).not

end Fm

open Fm

/-- The infinite calculus without cuts. The main formula stays in the premises. -/
inductive Der : Set Fm → Prop
  | ax {Γ} (n : ℕ) : pos n ∈ Γ → neg n ∈ Γ → Der Γ
  | and {Γ A B} : Fm.and A B ∈ Γ → Der (insert A Γ) → Der (insert B Γ) → Der Γ
  | orl {Γ A B} : Fm.or A B ∈ Γ → Der (insert A Γ) → Der Γ
  | orr {Γ A B} : Fm.or A B ∈ Γ → Der (insert B Γ) → Der Γ
  | omega {Γ A} : all A ∈ Γ → (∀ n, Der (insert (A n) Γ)) → Der Γ
  | ex {Γ A} (n : ℕ) : ex A ∈ Γ → Der (insert (A n) Γ) → Der Γ

theorem Der.weaken {Γ : Set Fm} (h : Der Γ) : ∀ {Δ}, Γ ⊆ Δ → Der Δ := by
  induction h with
  | ax n hp hn => exact fun s => .ax n (s hp) (s hn)
  | and m _ _ iA iB =>
    exact fun s => .and (s m) (iA (Set.insert_subset_insert s)) (iB (Set.insert_subset_insert s))
  | orl m _ i => exact fun s => .orl (s m) (i (Set.insert_subset_insert s))
  | orr m _ i => exact fun s => .orr (s m) (i (Set.insert_subset_insert s))
  | omega m _ i => exact fun s => .omega (s m) fun n => i n (Set.insert_subset_insert s)
  | ex n m _ i => exact fun s => .ex n (s m) (i (Set.insert_subset_insert s))

/-- A sequent with `A` and its negation is derivable. -/
theorem Der.identity (A : Fm) : ∀ {Γ}, A ∈ Γ → A.not ∈ Γ → Der Γ := by
  induction A with
  | pos n => exact fun h g => .ax n h g
  | neg n => exact fun h g => .ax n g h
  | and A B iA iB =>
    exact fun h g => .and h (.orl (.inr g) (iA (.inr (.inl rfl)) (.inl rfl)))
      (.orr (.inr g) (iB (.inr (.inl rfl)) (.inl rfl)))
  | or A B iA iB =>
    exact fun h g => .and g (.orl (.inr h) (iA (.inl rfl) (.inr (.inl rfl))))
      (.orr (.inr h) (iB (.inl rfl) (.inr (.inl rfl))))
  | all A i => exact fun h g => .omega h fun n => .ex n (.inr g) (i n (.inr (.inl rfl)) (.inl rfl))
  | ex A i => exact fun h g => .omega g fun n => .ex n (.inr h) (i n (.inl rfl) (.inr (.inl rfl)))

/-- There is a step at which `A` gets lost. -/
def lost (A : ℕ → Fm) : Fm := ex fun n => and (A n) (A (n + 1)).not

/-- The tooth number `n` of the comb. -/
theorem tooth (A : ℕ → Fm) (n : ℕ) :
    ∀ {Γ}, (A 0).not ∈ Γ → lost A ∈ Γ → A n ∈ Γ → Der Γ := by
  induction n with
  | zero => exact fun h _ g => .identity _ g h
  | succ n i =>
    exact fun h e g => .ex n e (.and (.inl rfl) (i (.inr (.inr h)) (.inr (.inr e)) (.inl rfl))
      (.identity (A (n + 1)) (.inr (.inr g)) (.inl rfl)))

/-- The axiom of induction. -/
theorem induction_axiom (A : ℕ → Fm) : Der {or (or (A 0).not (lost A)) (all A)} :=
  .orl rfl <| .orl (.inl rfl) <| .orr (.inr (.inl rfl)) <| .orr (.inr (.inr (.inr rfl))) <|
    .omega (.inl rfl) fun n =>
      tooth A n (.inr (.inr (.inr (.inl rfl)))) (.inr (.inr (.inl rfl))) (.inl rfl)
```
:::
