---
title: "Kiểu đồng nhất"
source: content/F11-homotopy-type-theory/01-martin-lof-type-theory/06-mltt-identity.md
source_hash: "a0c6b945"
translator: agent
reviewed_by: ""
---

@sec:mltt-judgements đã nhắc lại kiểu đồng nhất cùng quy tắc hình thành của nó và $\mathrm{refl}$. Mục này đưa ra hàm khử của nó, quy nạp đường, và chứng minh những sự kiện đầu tiên bằng hàm khử đó. Mục này cũng chứng minh dạng thứ hai của quy tắc, với một đầu mút cố định, và giải thích phát biểu nào mà cả hai dạng đều không chứng minh được.

## Hình thành, tính phản xạ và J

Với $A : \mathcal{U}$ và $a, b : A$ có một kiểu $a =_A b : \mathcal{U}$, và với mỗi $a : A$ có $\mathrm{refl}_a : a =_A a$. Đây là các quy tắc của F7 (@def:idty-identity), trong đó $a =_A b$ được viết là $\mathrm{Id}_A(a, b)$ và $\mathcal{U}$ được viết là $\mathrm{Type}$. Hàm khử là J (@def:idty-j). Động cơ của nó là một họ

$$ C : \prod_{x, y : A} (x = y) \to \mathcal{U}, $$

và trường hợp của nó là $c : \Pi(x : A)\, C(x, x, \mathrm{refl}_x)$. Nó cho $\mathrm{J}_C(c, a, b, p) : C(a, b, p)$ với mọi $a, b : A$ và $p : a = b$, với quy tắc tính

$$ \mathrm{J}_C(c, a, a, \mathrm{refl}_a) \equiv c(a). $$ {#eq:mltt-j-rule}

Xem như một quy tắc chứng minh, J là [[path-induction|quy nạp đường]]. Để chứng minh $C(x, y, p)$ với mọi $x$, $y$ và mọi đường $p$ từ $x$ tới $y$, chỉ cần chứng minh $C(x, x, \mathrm{refl}_x)$ với mỗi $x$. @fig:mltt-j cho thấy vì sao điều này hợp lý. Cả hai đầu mút đều tự do, nên đường cùng với hai đầu của nó có thể co lại thành một điểm, và điểm đó cùng với đường hằng của nó là trường hợp $c$.

::: figure fig:mltt-j {fig=f11-mltt-j width=1.0}
Quy nạp đường với hai đầu mút tự do. Bên trái là một đường $p$ từ $x$ tới $y$. Ở giữa, cả hai đầu mút trượt trên $p$ về phía một điểm $m$ của nó, và phần đường ở giữa chúng co lại. Bên phải, hai đầu mút gặp nhau tại $m$, đường trở thành đường hằng $\mathrm{refl}_m$, và trường hợp $c(m)$ là một phần tử của $C(m, m, \mathrm{refl}_m)$.
:::

## Ba chứng minh đầu tiên

Mỗi chứng minh dưới đây nêu động cơ và trường hợp của nó, và trường hợp đó có kiểu đúng nhờ quy tắc chuyển đổi. Trong mỗi chứng minh, động cơ là một họ trên mọi bộ ba $(x, y, p)$.

*Tính đối xứng.* Lấy $C(x, y, p) := (y = x)$. Trường hợp phải có kiểu $C(x, x, \mathrm{refl}_x) \equiv (x = x)$, và $\mathrm{refl}_x$ có kiểu này. Vậy từ mỗi đường $p : x = y$, J cho một đường $y = x$, với giá trị $\mathrm{refl}_x$ trên $\mathrm{refl}_x$ theo @eq:mltt-j-rule. Đây là @prop:idty-symm. Viết thành cây, với $\Gamma := (x, y : A,\ p : x = y)$:

$$ \dfrac{\dfrac{x : A \vdash \mathrm{refl}_x : x = x}{x : A \vdash \mathrm{refl}_x : C(x, x, \mathrm{refl}_x)}\ \equiv \qquad \Gamma \vdash C(x, y, p) : \mathcal{U}}{\Gamma \vdash \mathrm{J}_C(\lambda x.\, \mathrm{refl}_x, x, y, p) : y = x}\ \mathrm{J} $$

Bước trên là quy tắc chuyển đổi với $C(x, x, \mathrm{refl}_x) \equiv (x = x)$. Bước dưới là J, và kết luận của nó có kiểu $C(x, y, p) \equiv (y = x)$.

*Hàm tác động lên các đường.* Cho $f : A \to B$, và lấy $C(x, y, p) := (f(x) = f(y))$ với trường hợp $\lambda x.\, \mathrm{refl}_{f(x)}$. Khi đó J đưa mỗi đường $p : x = y$ tới một đường $f(x) = f(y)$, ảnh của $p$ qua $f$, với giá trị $\mathrm{refl}_{f(x)}$ trên $\mathrm{refl}_x$. Đây là @prop:idty-ap. Chứng minh trong @ex:mltt-zero-plus đã dùng nó với $f := \mathrm{succ}$.

*Một đường có một đầu tự do là một điểm.* Với $x : A$, kiểu $\Sigma(z : A)\, (x = z)$ chứa các đường xuất phát từ $x$, mỗi đường đi cùng điểm cuối của nó. Ta chỉ ra rằng mỗi phần tử của kiểu này bằng $(x, \mathrm{refl}_x)$. Lấy

$$ E(x, y, p) := \big( (x, \mathrm{refl}_x) =_{\Sigma(z : A)\, (x = z)} (y, p) \big). $$

Cả hai vế đều là phần tử của $\Sigma(z : A)\, (x = z)$: vế thứ nhất vì $\mathrm{refl}_x : x = x$, vế thứ hai vì $p : x = y$. Vậy $E$ là một động cơ có kiểu đúng. Trường hợp của nó là $\lambda x.\, \mathrm{refl}_{(x, \mathrm{refl}_x)}$, vì $E(x, x, \mathrm{refl}_x)$ là kiểu $(x, \mathrm{refl}_x) = (x, \mathrm{refl}_x)$. J cho

$$ h(x, y, p) := \mathrm{J}_E(\lambda x.\, \mathrm{refl}_{(x, \mathrm{refl}_x)}, x, y, p), \qquad h(x, x, \mathrm{refl}_x) \equiv \mathrm{refl}_{(x, \mathrm{refl}_x)}. $$ {#eq:mltt-h}

Chương 3 diễn đạt điều này thành phát biểu rằng kiểu của các đường xuất phát từ $x$ là co rút được.

## Quy nạp đường có gốc

Trong nhiều chứng minh, một đầu mút là một hạng thức cố định, và động cơ chỉ có nghĩa với các đường xuất phát từ đó. Các cặp được sắp thứ tự của @sec:mltt-data là một ví dụ. Dạng thứ hai của quy tắc hợp với tình huống này.

::: theorem thm:mltt-based-induction (Quy nạp đường có gốc) {lean="none: a theorem about the eliminator J of the type theory of the volume; in Lean the based form is the primitive Eq.rec"}
Cho $A : \mathcal{U}$ và $a : A$, cho $C : \Pi(y : A)\, ((a = y) \to \mathcal{U})$, và cho $c : C(a, \mathrm{refl}_a)$. Khi đó có một hàm $f : \Pi(y : A)\, \Pi(p : a = y)\, C(y, p)$ với $f(a, \mathrm{refl}_a) \equiv c$.
:::

Quy tắc của định lý này là **quy nạp đường có gốc**. @fig:mltt-based minh họa quy tắc này. Chỉ có đầu mút $y$ di chuyển, lùi trên $p$ về $a$, và đường trở thành $\mathrm{refl}_a$.

::: figure fig:mltt-based {fig=f11-mltt-based width=1.0}
Quy nạp đường có gốc. Điểm đầu $a$ đứng yên. Bên trái là một đường $p$ từ $a$ tới một đầu mút tự do $y$, với động cơ $C(y, p)$. Ở giữa, $y$ trượt lùi trên $p$. Bên phải, $y$ đã tới $a$, đường là $\mathrm{refl}_a$, và trường hợp $c$ là một phần tử của $C(a, \mathrm{refl}_a)$.
:::

Ta không thể áp dụng J cho $C$ ngay: động cơ của J phải được định nghĩa với mọi điểm đầu $x$, còn $C$ chỉ được định nghĩa với các đường xuất phát từ $a$. Chứng minh vượt qua trở ngại này bằng hai bước. Thứ nhất, phần tử $(y, p)$ của kiểu các đường xuất phát từ $a$ bằng $(a, \mathrm{refl}_a)$, theo chứng minh thứ ba ở trên. Thứ hai, ta chuyển $c$ dọc theo đường này, trong họ mà $C$ xác định trên các cặp. Quy tắc tính suy ra từ quy tắc của J, dùng hai lần. Động cơ $E$ có giá trị trong vũ trụ của $A$, và động cơ $D$ dưới đây có giá trị trong vũ trụ của $C$. Ở đây cả hai đều là $\mathcal{U}$, nên chứng minh không cần vũ trụ nào lớn hơn. F7 đã đưa ra một chứng minh khác, cần một vũ trụ lớn hơn (@rem:idty-based).

::: proof
Viết $P_a := \Sigma(z : A)\, (a = z)$ cho kiểu của các đường xuất phát từ $a$, và định nghĩa một họ trên nó bởi

$$ C'(w) := C(\mathrm{pr}_1(w), \mathrm{pr}_2(w)), \qquad w : P_a. $$

Họ này có kiểu đúng, vì $\mathrm{pr}_2(w) : a = \mathrm{pr}_1(w)$. Trên một cặp nó tính được: $C'((y, p)) \equiv C(y, p)$ theo các quy tắc của các phép chiếu (@sec:mltt-pi-sigma). Nói riêng, $c : C'((a, \mathrm{refl}_a))$.

Phép vận chuyển trong họ $C'$ được định nghĩa bằng J như trong chứng minh của @prop:mltt-true-false. Động cơ của nó là $D(w, w', q) := (C'(w) \to C'(w'))$ với $w, w' : P_a$ và $q : w = w'$, và trường hợp của nó là $\lambda w.\, \lambda u.\, u$. Động cơ này có giá trị trong $\mathcal{U}$, vì $C'$ cũng vậy. Theo @eq:mltt-j-rule, $\mathrm{transport}^{C'}(\mathrm{refl}_w, u) \equiv u$ với mỗi $u : C'(w)$.

Với $y : A$ và $p : a = y$, @eq:mltt-h cho một đường $h(a, y, p) : (a, \mathrm{refl}_a) = (y, p)$ trong $P_a$. Định nghĩa

$$ f(y, p) := \mathrm{transport}^{C'}(h(a, y, p),\ c) : C'((y, p)) \equiv C(y, p). $$

Để có quy tắc tính, đặt $y := a$ và $p := \mathrm{refl}_a$. Khi đó $h(a, a, \mathrm{refl}_a) \equiv \mathrm{refl}_{(a, \mathrm{refl}_a)}$ theo @eq:mltt-h, tức quy tắc của J cho $E$. Vậy $f(a, \mathrm{refl}_a) \equiv \mathrm{transport}^{C'}(\mathrm{refl}_{(a, \mathrm{refl}_a)}, c) \equiv c$, theo quy tắc của J cho $D$.
:::

Chiều ngược lại thì ngắn. Cho một động cơ $C(x, y, p)$ của J và một trường hợp $c$, ta cố định $x$ và áp dụng định lý với $a := x$, động cơ $C(x, -, -)$ và trường hợp $c(x)$. Vậy hai dạng của quy nạp đường cho cùng các định lý, với cùng các quy tắc tính. @exr:mltt-j-from-based yêu cầu viết ra các chi tiết. Từ đây trở đi ta dùng dạng nào thích hợp, và gọi cả hai là quy nạp đường.

## Quy tắc η của các cặp, và trở lại các cặp được sắp thứ tự

Nhờ hàm khử của Σ, ta chứng minh được rằng mỗi phần tử của một kiểu Σ là một cặp, sai khác một đường. Đây là quy tắc η mà @sec:mltt-pi-sigma đã không lấy làm phán đoán.

::: proposition prop:mltt-sigma-eta (Mỗi phần tử của một kiểu Σ là một cặp) {lean="none: in Lean the η-rule of structures is a judgement, so the statement holds by rfl and says nothing new"}
Với mỗi $w : \Sigma(x : A)\, B(x)$ có một đường $w = (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$, và đường này là $\mathrm{refl}_{(a, b)}$ khi $w \equiv (a, b)$.
:::

::: proof
Dùng hàm khử của Σ với họ $C(w) := (w = (\mathrm{pr}_1(w), \mathrm{pr}_2(w)))$. Với một cặp, $C((x, y)) \equiv ((x, y) = (x, y))$, vì $\mathrm{pr}_1((x, y)) \equiv x$ và $\mathrm{pr}_2((x, y)) \equiv y$. Vậy trường hợp $\lambda x\, y.\, \mathrm{refl}_{(x, y)}$ có kiểu đúng, và @eq:mltt-sigma-rule cho giá trị trên một cặp.
:::

Bây giờ ta hoàn tất ví dụ về các cặp được sắp thứ tự $S$ của @sec:mltt-data. Ta cần $F(G(w)) = w$ với mỗi $w : S$. Dùng hàm khử của Σ ba lần, ta thấy chỉ cần xét $w \equiv (m, n, k, p)$ với $p : m + k = n$. Khi đó $F(G(w)) \equiv (m, m + k, k, \mathrm{refl}_{m + k})$. Cố định $m$ và $k$, và áp dụng quy nạp đường có gốc với $a := m + k$ và động cơ

$$ D(n, p) := \big( (m, m + k, k, \mathrm{refl}_{m + k}) =_S (m, n, k, p) \big). $$

Động cơ này có kiểu đúng: $(k, p) : m \le n$ vì $p : m + k = n$, nên $(m, n, k, p) : S$. Trường hợp là $D(m + k, \mathrm{refl}_{m + k})$, kiểu của các đường từ một hạng thức tới chính nó, và $\mathrm{refl}$ là một phần tử của nó. Vậy hai hợp thành của $F$ và $G$ bằng ánh xạ đồng nhất tại mỗi điểm. Chương 3 gọi một cặp ánh xạ như thế là một tương đương, ở đây là giữa $\mathbb{N} \times \mathbb{N}$ và $S$.

## Một phát biểu mà quy nạp đường không chứng minh được

Cho $x : A$ và $q : x = x$, một *vòng* tại $x$. Có phải $q = \mathrm{refl}_x$ không? Sau đây ta thử bằng J, và chỉ rõ cách này thất bại ở chính bước nào.

J cần một động cơ $C(x, y, p)$ với mọi $x, y : A$ và mọi $p : x = y$, sao cho $C(x, x, q)$ là kiểu $q = \mathrm{refl}_x$. Lựa chọn tự nhiên là $C(x, y, p) := (p = \mathrm{refl}_x)$. Để tạo ra một kiểu đồng nhất, hai vế phải là phần tử của cùng một kiểu. Ở đây $p : x = y$ và $\mathrm{refl}_x : x = x$. Với các biến $x$ và $y$, hai kiểu $x = y$ và $x = x$ không bằng nhau theo phán đoán. Vậy $p = \mathrm{refl}_x$ không phải là một kiểu, và động cơ không được viết đúng quy tắc. Thất bại nằm ở quy tắc hình thành của kiểu đồng nhất, trước khi J được dùng tới.

Các lựa chọn khác cũng không giúp được. Một động cơ phải là một kiểu với mọi $x$, $y$ và $p : x = y$. Khi $y$ là một biến, những hạng thức duy nhất có sẵn của kiểu $x = y$ là $p$ và các hạng thức dựng từ $p$. Một động cơ so sánh $p$ với chính nó, chẳng hạn $p = p$, được viết đúng quy tắc, nhưng khi đó J chỉ chứng minh phát biểu tầm thường $q = q$. Quy nạp đường có gốc cũng thất bại theo cách đó: động cơ $D(y, p) := (p = \mathrm{refl}_a)$ của nó so sánh $p : a = y$ với $\mathrm{refl}_a : a = a$.

Hình vẽ cũng nói như vậy. Trong @fig:mltt-based chỉ có đầu mút $y$ di chuyển. Một vòng có cả hai đầu cố định tại $a$, nên không có gì để trượt. Chứng minh thứ ba ở trên quả có cho $(x, \mathrm{refl}_x) = (x, q)$ trong $\Sigma(z : A)\, (x = z)$, một đường giữa hai cặp. @exr:mltt-loop-fails hỏi vì sao từ đường này không suy ra được $q = \mathrm{refl}_x$.

Quy tắc có thể chứng minh $q = \mathrm{refl}_x$ là tiên đề K của Streicher (@def:idty-uip), một hàm khử cho các động cơ trên $x = x$. F7 đã chứng minh rằng K tương đương với tính duy nhất của chứng minh đồng nhất (@thm:idty-k-uip). F7 cũng đưa ra mô hình grupoit của Hofmann và Streicher, trong đó một kiểu có những vòng khác $\mathrm{refl}$ (@thm:idty-hofmann-streicher). Vậy K không suy ra được từ các quy tắc, và cuốn sách này không giả thiết nó. Khi có tính đơn trị, K sai với vũ trụ: phép đổi chỗ của mục mở đầu là một vòng tại $\mathbf{2}$ khác $\mathrm{refl}_{\mathbf{2}}$, như Chương 4 sẽ chỉ ra.

::: check chk:mltt-identity

1. Hãy nêu động cơ và trường hợp của J để chứng minh tính bắc cầu: từ $p : x = y$ và $r : y = z$, có một đường $x = z$. Hãy cố định $r$, hoặc đưa nó vào động cơ.
2. Trong chứng minh của @thm:mltt-based-induction, phán đoán nào làm cho $c$ là một phần tử của $C'((a, \mathrm{refl}_a))$?
3. $C(x, y, p) := (p =_{x = y} p)$ có phải là một động cơ được viết đúng quy tắc không? J chứng minh điều gì với động cơ đó và trường hợp $\lambda x.\, \mathrm{refl}_{\mathrm{refl}_x}$?
:::
