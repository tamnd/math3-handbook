---
title: "Thớ"
source: content/F11-homotopy-type-theory/03-equivalences-and-contractible-types/04-eqvt-fibres.md
source_hash: "0a577b63"
translator: agent
reviewed_by: ""
---

Với một ánh xạ giữa các tập hữu hạn, nghịch ảnh $f^{-1}(b)$ của một điểm $b$ là tập mọi $x$ với $f(x) = b$. Trong lý thuyết kiểu, đẳng thức $f(x) = b$ là một kiểu gồm các đường, nên nghịch ảnh trở thành một kiểu Σ giữ lại đường cùng với điểm. Mục này định nghĩa kiểu đó và chứng minh hai quy tắc về nó.

## Các thớ của một ánh xạ giữa các tập hữu hạn

::: example ex:eqvt-fin-fibres (Một ánh xạ từ Fin(4) tới Fin(3))
Cho $f : \mathrm{Fin}(4) \to \mathrm{Fin}(3)$ có các giá trị $f(0) := 0$, $f(1) := 2$, $f(2) := 0$ và $f(3) := 0$. @fig:eqvt-fibre vẽ các điểm của $\mathrm{Fin}(4)$ thành các cột phía trên ảnh của chúng. Nghịch ảnh của $0$ là $\{0, 2, 3\}$, nghịch ảnh của $1$ là rỗng, và nghịch ảnh của $2$ là $\{1\}$. Số phần tử của chúng là $3$, $0$ và $1$, và tổng của các số này là $4$, số phần tử của $\mathrm{Fin}(4)$.

Trong lý thuyết kiểu, cột phía trên $b$ là kiểu $\sum_{x : \mathrm{Fin}(4)} (f(x) = b)$, một tổng của bốn kiểu đường trong $\mathrm{Fin}(3)$. Áp dụng @thm:pths-coproduct một lần cho mỗi chữ $\mathrm{inl}$, và dạng đối xứng của nó cho $\mathrm{inr}$. Khi đó một kiểu đường $i = j$ trong $\mathrm{Fin}(n)$ tương đương với $\mathbf{0}$ khi $i$ và $j$ có tên khác nhau. Nó tương đương với $\star = \star$ khi chúng có cùng tên. Kiểu $\star = \star$ là co rút được (@sec:eqvt-contractible). Vậy cột phía trên $0$ có một phần tử sai khác các đường cho mỗi giá trị $x = 0, 2, 3$, và cột phía trên $1$ là một tổng của bốn kiểu rỗng.
:::

::: figure fig:eqvt-fibre {fig=f11-eqvt-fibre width=0.7}
Ánh xạ $f : \mathrm{Fin}(4) \to \mathrm{Fin}(3)$ với các giá trị $0, 2, 0, 0$. Hàng dưới cùng là $\mathrm{Fin}(3)$. Phía trên mỗi điểm $b$ là thớ của nó, gồm các điểm $x$ với $f(x) = b$: ba điểm phía trên $0$, không điểm nào phía trên $1$ và một điểm phía trên $2$. Các mũi tên đi từ mỗi điểm xuống ảnh của nó.
:::

## Định nghĩa

::: definition def:eqvt-fibre (Thớ đồng luân) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $f : A \to B$ và $b : B$. **Thớ đồng luân của một ánh xạ giữa các kiểu**, ở đây là thớ của $f$ trên $b$, là kiểu
$$\mathrm{fib}_f(b) := \sum_{x : A} \bigl(f(x) = b\bigr).$$
:::

Ta nói gọn là “thớ”. Một phần tử của $\mathrm{fib}_f(b)$ là một cặp $(x, p)$ gồm một điểm $x : A$ và một đường $p : f(x) = b$. Hai phần tử có thể có cùng điểm $x$ mà có các đường khác nhau. Chẳng hạn, đặt $A := \mathbf{1}$ và $f(\star) := b$. Khi đó $\mathrm{fib}_f(b)$ có một phần tử $(\star, p)$ với mỗi vòng $p : b = b$.

Bổ đề tiếp theo cho các đường trong một thớ. Một đường từ $(x, p)$ tới $(x', p')$ cần một đường $\gamma : x = x'$ giữa các điểm và một đường so sánh $p$ với $p'$ dọc theo $\gamma$.

::: lemma lem:eqvt-fibre-paths (Đường trong một thớ) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $f : A \to B$, $b : B$ và $(x, p), (x', p') : \mathrm{fib}_f(b)$. Mỗi cặp gồm một đường $\gamma : x = x'$ và một đường $\theta : p = \mathrm{ap}_f(\gamma) \bullet p'$ cho một đường $(x, p) = (x', p')$ trong $\mathrm{fib}_f(b)$.
:::

::: proof
Ta cố định $x$ và $p$ rồi dùng quy nạp đường có gốc theo $\gamma$, với $x'$ tự do. Động cơ là
$$C(x', \gamma) := \prod_{p' : f(x') = b} \Bigl(\bigl(p = \mathrm{ap}_f(\gamma) \bullet p'\bigr) \to \bigl((x, p) = (x', p')\bigr)\Bigr).$$
Trong trường hợp $x' \equiv x$ và $\gamma \equiv \mathrm{refl}_x$, ta có $\mathrm{ap}_f(\gamma) \equiv \mathrm{refl}$, nên $\theta : p = \mathrm{refl} \bullet p'$. Luật đơn vị $\mathrm{lu}_{p'} : \mathrm{refl} \bullet p' = p'$ của @def:pths-concatenation cho $\theta \bullet \mathrm{lu}_{p'} : p = p'$. Khi đó $\mathrm{ap}$ của ánh xạ $q \mapsto (x, q)$ trên đường này là một đường $(x, p) = (x, p')$.
:::

Ánh xạ của bổ đề có một nghịch đảo kèm hai đồng luân [@hottbook2013, Lemma 4.2.5]. Đó là dạng của @thm:pths-sigma-paths cho họ $z \mapsto (f(z) = b)$: phép vận chuyển trong họ này là $u \mapsto \mathrm{ap}_f(\gamma)^{-1} \bullet u$ (@exr:pths-transport-fixed-end), và @prop:pths-cancel chuyển $\mathrm{ap}_f(\gamma)$ sang vế kia. Ta chỉ cần ánh xạ này.

## Hai quy tắc về thớ

Chương 1 đã vẽ kiểu Σ $\sum_{x : \mathrm{Fin}(4)} \mathrm{Fin}(x)$ thành các cột phía trên các điểm của $\mathrm{Fin}(4)$. Cột phía trên $3$ là $\mathrm{Fin}(3)$. Phép chiếu thứ nhất đưa mỗi cặp tới điểm nằm dưới nó, nên ta chờ đợi thớ của nó trên $3$ là cột $\mathrm{Fin}(3)$. Quy tắc thứ nhất nói điều này trong trường hợp tổng quát.

::: proposition prop:eqvt-fibre-projection (Các thớ của một phép chiếu) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $B : A \to \mathcal{U}$, cho $\mathrm{pr}_1 : \sum_{x : A} B(x) \to A$ là phép chiếu thứ nhất, và cho $a : A$. Các ánh xạ
$$\varphi(((x, u), p)) := \mathrm{transport}^B(p, u), \qquad \psi(v) := ((a, v), \mathrm{refl}_a)$$
giữa $\mathrm{fib}_{\mathrm{pr}_1}(a)$ và $B(a)$ thỏa mãn $\varphi(\psi(v)) \equiv v$, và có một đồng luân $\psi \circ \varphi \sim \mathrm{id}$. Vậy $\mathrm{fib}_{\mathrm{pr}_1}(a) \simeq B(a)$.
:::

::: proof
Một phần tử của $\mathrm{fib}_{\mathrm{pr}_1}(a)$ là một cặp gồm $(x, u)$ với $u : B(x)$ và một đường $p : x = a$. Vậy $\varphi$ có kiểu đúng. Với $v : B(a)$, ta có $\varphi(\psi(v)) \equiv \mathrm{transport}^B(\mathrm{refl}_a, v) \equiv v$ theo quy tắc tính của phép vận chuyển, nên $v \mapsto \mathrm{refl}_v$ là một đồng luân $\varphi \circ \psi \sim \mathrm{id}$.

Với đồng luân kia, ta cần $((a, \mathrm{transport}^B(p, u)), \mathrm{refl}_a) = ((x, u), p)$ với mọi $x$, $u$ và $p : x = a$. Ở đây đầu mút $a$ là cố định, nên ta cho nó di chuyển và chứng minh nhiều hơn. Với $y : A$, thớ của $\mathrm{pr}_1$ trên $y$ có nghĩa, và ta dùng quy nạp đường theo $p$ với động cơ
$$D(x, y, p) := \prod_{u : B(x)} \Bigl(\bigl((y, \mathrm{transport}^B(p, u)), \mathrm{refl}_y\bigr) = \bigl((x, u), p\bigr)\Bigr).$$
Trong trường hợp $y \equiv x$ và $p \equiv \mathrm{refl}_x$, cả hai vế là $((x, u), \mathrm{refl}_x)$, và $\mathrm{refl}$ chứng minh mục tiêu. Tại $y := a$ ta được đồng luân $\psi \circ \varphi \sim \mathrm{id}$. Vậy $\psi$ cùng với hai đồng luân đó là một nghịch đảo kèm hai đồng luân của $\varphi$, và phần 2 của @lem:eqvt-biinv-inverse cho một phần tử của $\mathrm{biinv}(\varphi)$.
:::

Với ánh xạ $f$ của @ex:eqvt-fin-fibres, các thớ có $3$, $0$ và $1$ phần tử, và tổng là số phần tử của miền xác định. Quy tắc thứ hai nói rằng các thớ của mỗi ánh xạ lấp đầy miền xác định của nó.

::: proposition prop:eqvt-total-fibres (Các thớ lấp đầy miền xác định) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $f : A \to B$. Các ánh xạ
$$\alpha((b, (x, p))) := x, \qquad \beta(x) := \bigl(f(x), (x, \mathrm{refl}_{f(x)})\bigr)$$
giữa $\sum_{b : B} \mathrm{fib}_f(b)$ và $A$ thỏa mãn $\alpha(\beta(x)) \equiv x$, và có một đồng luân $\beta \circ \alpha \sim \mathrm{id}$. Vậy $\sum_{b : B} \mathrm{fib}_f(b) \simeq A$.
:::

::: proof
Đẳng thức thứ nhất đúng theo quy tắc tính của phép chiếu. Với phát biểu thứ hai, ta cần $(f(x), (x, \mathrm{refl}_{f(x)})) = (b, (x, p))$ với mọi $b : B$, $x : A$ và $p : f(x) = b$. Ta cố định $x$ và dùng quy nạp đường có gốc theo $p$, đường xuất phát từ $f(x)$, với $b$ tự do. Động cơ là $C(b, p) := ((f(x), (x, \mathrm{refl}_{f(x)})) = (b, (x, p)))$. Trong trường hợp $b \equiv f(x)$ và $p \equiv \mathrm{refl}_{f(x)}$, hai vế trùng nhau, và $\mathrm{refl}$ chứng minh mục tiêu. Vậy $\beta$ cùng với hai đồng luân đó là một nghịch đảo kèm hai đồng luân của $\alpha$, và phần 2 của @lem:eqvt-biinv-inverse cho một phần tử của $\mathrm{biinv}(\alpha)$.
:::

Cả hai chứng minh dùng cùng một phương pháp. Một đường có một đầu mút cố định là một phần của một cặp có một đầu mút tự do, và quy nạp đường có gốc di chuyển đầu mút tự do đó.

::: check chk:eqvt-fibres

1. Hãy liệt kê các thớ của $f : \mathrm{Fin}(3) \to \mathrm{Fin}(2)$ với các giá trị $1, 1, 0$.
2. Cho $f : \mathbf{1} \to B$ với $f(\star) := b$. Vì sao $\mathrm{fib}_f(b)$ tương đương với kiểu các vòng $b = b$?
3. Trong chứng minh của @prop:eqvt-total-fibres, vì sao ta quy nạp theo $p$ mà không theo điểm $x$?
:::
