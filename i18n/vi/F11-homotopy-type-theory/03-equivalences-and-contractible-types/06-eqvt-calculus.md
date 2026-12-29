---
title: "Các quy tắc cho tương đương"
source: content/F11-homotopy-type-theory/03-equivalences-and-contractible-types/06-eqvt-calculus.md
source_hash: "d638aae6"
translator: agent
reviewed_by: ""
---

Mục này chứng minh các quy tắc làm cho các tương đương dễ dùng: hợp thành, nghịch đảo, ánh xạ đồng luân với một tương đương, các phép tạo kiểu $\Sigma$, $+$ và $\Pi$, và tác động lên các đường. Ta đưa ra từng nghịch đảo và từng đồng luân, vì dữ liệu là quan trọng. Theo @sec:eqvt-adjoint, ta có thể bắt đầu từ bất kỳ loại nào trong ba loại dữ liệu và kết thúc bằng bất kỳ loại nào. Phần lớn các chứng minh dưới đây bắt đầu từ một nghịch đảo kèm hai đồng luân và kết thúc với $\mathrm{biinv}$ nhờ phần 2 của @lem:eqvt-biinv-inverse.

## Hai trong ba

Ta bắt đầu với $\mathrm{succ} \circ \mathrm{succ} : \mathbb{Z} \to \mathbb{Z}$. Với $\eta$ và $\varepsilon$ của @ex:eqvt-successor, ánh xạ $\mathrm{pred} \circ \mathrm{pred}$ là một nghịch đảo, và
$$\mathrm{ap}_{\mathrm{pred}}\bigl(\eta(\mathrm{succ}(z))\bigr) \bullet \eta(z) : \mathrm{pred}(\mathrm{pred}(\mathrm{succ}(\mathrm{succ}(z)))) = z$$
là đồng luân thứ nhất. Quy tắc tổng quát có thêm hai phần nữa.

::: proposition prop:eqvt-two-of-three (Hai trong ba) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $f : A \to B$ và $g : B \to C$. Nếu hai trong các ánh xạ $f$, $g$ và $g \circ f$ là tương đương, thì ánh xạ còn lại cũng vậy. Cho $(f', \eta_f, \varepsilon_f)$, $(g', \eta_g, \varepsilon_g)$ và $(k, \eta_k, \varepsilon_k)$ lần lượt là các nghịch đảo kèm hai đồng luân của $f$, $g$ và $g \circ f$, với những ánh xạ mà ta đã có dữ liệu. Khi đó:

1. $f' \circ g'$ là một nghịch đảo của $g \circ f$;
2. $k \circ g$ là một nghịch đảo của $f$;
3. $f \circ k$ là một nghịch đảo của $g$;

cùng với các đồng luân trong chứng minh.
:::

::: proof
Mỗi tương đương đã cho có một nghịch đảo kèm hai đồng luân, theo phần 1 của @lem:eqvt-biinv-inverse. Trong mỗi phần, ta đưa ra hai đồng luân và kiểm tra kiểu của chúng. Sau đó phần 2 của bổ đề cho $\mathrm{biinv}$.

Phần 1. Với $x : A$, đường $\eta_g(f(x))$ đi từ $g'(g(f(x)))$ tới $f(x)$. Vậy
$$\mathrm{ap}_{f'}\bigl(\eta_g(f(x))\bigr) \bullet \eta_f(x) : f'(g'(g(f(x)))) = x.$$
Với $c : C$, đường $\varepsilon_f(g'(c))$ đi từ $f(f'(g'(c)))$ tới $g'(c)$. Vậy
$$\mathrm{ap}_{g}\bigl(\varepsilon_f(g'(c))\bigr) \bullet \varepsilon_g(c) : g(f(f'(g'(c)))) = c.$$

Ta bỏ dấu ngoặc trong hợp thành của ba đường và đọc nó từ bên trái. Theo $\mathrm{assoc}$, cách đặt ngoặc kia cho một đường bằng đường này.

Phần 2. Ở đây $g$ và $g \circ f$ là các tương đương, và $h := k \circ g : B \to A$. Thứ nhất, $h(f(x)) \equiv k(g(f(x)))$, và $\eta_k(x)$ là một đường từ đó tới $x$. Thứ hai, với $b : B$ ta cần $f(h(b)) = b$. Ta đi lên $C$ và trở về nhờ $g'$:
$$\eta_g(f(h(b)))^{-1} \bullet \mathrm{ap}_{g'}\bigl(\varepsilon_k(g(b))\bigr) \bullet \eta_g(b).$$
Đường thứ nhất đi từ $f(h(b))$ tới $g'(g(f(h(b))))$, và $g(f(h(b))) \equiv (g \circ f)(k(g(b)))$. Đường thứ hai đi từ đó tới $g'(g(b))$, vì $\varepsilon_k(g(b)) : (g \circ f)(k(g(b))) = g(b)$. Đường thứ ba đi từ $g'(g(b))$ tới $b$.

Phần 3. Ở đây $f$ và $g \circ f$ là các tương đương, và $h := f \circ k : C \to B$. Thứ nhất, $g(h(c)) \equiv (g \circ f)(k(c))$, và $\varepsilon_k(c)$ là một đường từ đó tới $c$. Thứ hai, với $b : B$ ta cần $h(g(b)) = b$. Ta thay $b$ bằng $f(f'(b))$ và dùng $\eta_k$:
$$\mathrm{ap}_{h \circ g}\bigl(\varepsilon_f(b)\bigr)^{-1} \bullet \mathrm{ap}_f\bigl(\eta_k(f'(b))\bigr) \bullet \varepsilon_f(b).$$
Đường thứ nhất đi từ $h(g(b))$ tới $h(g(f(f'(b)))) \equiv f(k((g \circ f)(f'(b))))$. Đường thứ hai đi từ đó tới $f(f'(b))$, vì $\eta_k(f'(b)) : k((g \circ f)(f'(b))) = f'(b)$. Đường thứ ba đi từ $f(f'(b))$ tới $b$.
:::

Quan hệ $\simeq$ có các tính chất mà ta chờ đợi ở một đẳng thức giữa các kiểu, với dữ liệu tường minh.

- Phản xạ: $\mathrm{id}_A$ với nghịch đảo $\mathrm{id}_A$ và đồng luân $x \mapsto \mathrm{refl}_x$ dùng hai lần.
- Đối xứng: nếu $(g, \eta, \varepsilon)$ là một nghịch đảo kèm hai đồng luân của $f$, thì $(f, \varepsilon, \eta)$ là một nghịch đảo kèm hai đồng luân của $g$.
- Bắc cầu: phần 1 của @prop:eqvt-two-of-three.

Một ánh xạ trùng với một tương đương sai khác một đồng luân cũng là một tương đương.

::: lemma lem:eqvt-homotopic-equivalence (Các ánh xạ đồng luân với nhau) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $(g, \eta, \varepsilon)$ là một nghịch đảo kèm hai đồng luân của $f : A \to B$, và cho $H : f \sim f'$. Khi đó $g$ là một nghịch đảo của $f'$ với các đồng luân
$$\eta'(x) := \mathrm{ap}_g(H(x))^{-1} \bullet \eta(x), \qquad \varepsilon'(b) := H(g(b))^{-1} \bullet \varepsilon(b).$$
:::

::: proof
Đường $\mathrm{ap}_g(H(x))^{-1}$ đi từ $g(f'(x))$ tới $g(f(x))$, và $\eta(x)$ đi tiếp tới $x$. Đường $H(g(b))^{-1}$ đi từ $f'(g(b))$ tới $f(g(b))$, và $\varepsilon(b)$ đi tiếp tới $b$.
:::

## Các phép tạo kiểu

Các tương đương tác động lên các phép tạo kiểu. Với $\Sigma$ khi đổi kiểu đáy và với $\Pi$, chứng minh dùng luật tam giác, nên ta bắt đầu từ dữ liệu nửa liên hợp.

::: proposition prop:eqvt-type-formers (Tương đương và các phép tạo kiểu) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $e : A \to A'$ với $(g, \eta, \varepsilon, \tau) : \mathrm{isHAE}(e)$, và cho $B : A' \to \mathcal{U}$.

1. Ánh xạ $(x, u) \mapsto (e(x), u)$ từ $\sum_{x : A} B(e(x))$ tới $\sum_{y : A'} B(y)$ là một tương đương, với nghịch đảo $(y, v) \mapsto (g(y), \mathrm{transport}^B(\varepsilon(y)^{-1}, v))$.
2. Cho $e' : D \to D'$ có một nghịch đảo kèm hai đồng luân $(g', \eta', \varepsilon')$. Ánh xạ $e + e' : A + D \to A' + D'$, với $\mathrm{inl}(x) \mapsto \mathrm{inl}(e(x))$ và $\mathrm{inr}(z) \mapsto \mathrm{inr}(e'(z))$, là một tương đương với nghịch đảo $g + g'$.
3. Đặt $\Phi(s) := s \circ e$ với $s : \prod_{y : A'} B(y)$, và $\Psi(t) := \lambda y.\, \mathrm{transport}^B(\varepsilon(y), t(g(y)))$ với $t : \prod_{x : A} B(e(x))$. Với mỗi $s$ và $y$ có một đường $\Psi(\Phi(s))(y) = s(y)$, và với mỗi $t$ và $x$ có một đường $\Phi(\Psi(t))(x) = t(x)$.
:::

::: proof
Ta viết $u_*$ cho phép vận chuyển trong họ mà các kiểu cho biết.

Phần 1. Gọi hai ánh xạ là $\sigma$ và $\rho$. Với $(y, v)$, ta có $\sigma(\rho(y, v)) \equiv (e(g(y)), \varepsilon(y)^{-1}_*(v))$. Theo @thm:pths-sigma-paths, một đường tới $(y, v)$ là một cặp gồm $\varepsilon(y) : e(g(y)) = y$ và một đường $\varepsilon(y)_*(\varepsilon(y)^{-1}_*(v)) = v$. Phần 2 của @prop:pths-transport-laws cho đường thứ hai. Với $(x, u)$, ta có $\rho(\sigma(x, u)) \equiv (g(e(x)), \varepsilon(e(x))^{-1}_*(u))$. Một đường tới $(x, u)$ là một cặp gồm $\eta(x)$ và một đường $\mathrm{transport}^{B \circ e}(\eta(x), \varepsilon(e(x))^{-1}_*(u)) = u$. Phần 3 của @prop:pths-transport-laws biến vế trái thành phép vận chuyển trong $B$ dọc theo $\mathrm{ap}_e(\eta(x))$. Theo $\tau(x)$, đường này bằng $\varepsilon(e(x))$, và $\mathrm{ap}$ của $q \mapsto q_*(w)$ trên $\tau(x)$ thực hiện việc thay thế. Sau đó phần 2 của @prop:pths-transport-laws kết thúc chứng minh. Vậy $\rho$ là một nghịch đảo kèm hai đồng luân của $\sigma$.

Phần 2. Định nghĩa các đồng luân bằng cách xét các trường hợp: tại $\mathrm{inl}(x)$ lấy $\mathrm{ap}_{\mathrm{inl}}(\eta(x))$, và tại $\mathrm{inr}(z)$ lấy $\mathrm{ap}_{\mathrm{inr}}(\eta'(z))$. Đồng luân kia cũng như thế, với $\varepsilon$ và $\varepsilon'$. Các kiểu khớp nhau, vì $(g + g')((e + e')(\mathrm{inl}(x))) \equiv \mathrm{inl}(g(e(x)))$, và với $\mathrm{inr}$ cũng vậy.

Phần 3. Thứ nhất, $\Psi(\Phi(s))(y) \equiv \varepsilon(y)_*(s(e(g(y))))$, và $\mathrm{apd}_s(\varepsilon(y))$ của @def:pths-apd là một đường từ đó tới $s(y)$. Thứ hai, $\Phi(\Psi(t))(x) \equiv \varepsilon(e(x))_*(t(g(e(x))))$. Theo $\tau(x)$, ta có thể vận chuyển dọc theo $\mathrm{ap}_e(\eta(x))$ thay cho đường đó. Phần 3 của @prop:pths-transport-laws biến phép vận chuyển này thành phép vận chuyển trong $B \circ e$ dọc theo $\eta(x)$, và $\mathrm{apd}_t(\eta(x))$ là một đường từ kết quả tới $t(x)$.
:::

Phần 3 không nói rằng $\Phi$ là một tương đương. Với mỗi $s$, nó cho một đồng luân $\Psi(\Phi(s)) \sim s$, và với mỗi $t$, một đồng luân $\Phi(\Psi(t)) \sim t$. Một nghịch đảo kèm hai đồng luân của $\Phi$ cần các đường $\Psi(\Phi(s)) = s$ trong kiểu hàm. Với tính ngoại diên của hàm là một giả thiết được nêu tên, mỗi đồng luân này cho một đường như thế, và khi đó $\Phi$ là một tương đương. Chương 4 chứng minh tính ngoại diên của hàm từ tính đơn trị.

## Tương đương tác động lên các đường

Với phép đổi chỗ $s$ của $\mathbf{2}$, ánh xạ $\mathrm{ap}_s$ đưa các đường $0_{\mathbf{2}} = 1_{\mathbf{2}}$ tới các đường $1_{\mathbf{2}} = 0_{\mathbf{2}}$. Theo @prop:mltt-true-false, cả hai kiểu đều rỗng, nên ở đây $\mathrm{ap}_s$ là một tương đương vì một lý do tầm thường. Tổng quát, một tương đương bảo toàn kiểu của các đường giữa hai điểm bất kỳ.

::: theorem thm:eqvt-ap-equivalence (Tương đương tác động lên các đường) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $e : A \to B$ là một tương đương và $x, y : A$. Khi đó $\mathrm{ap}_e : (x = y) \to (e(x) = e(y))$ là một tương đương.
:::

::: proof
Theo @sec:eqvt-adjoint, ta có $(g, \eta, \varepsilon, \tau) : \mathrm{isHAE}(e)$. Với mọi $x, y$ và $q : e(x) = e(y)$, đặt
$$\psi_{x,y}(q) := \bigl(\eta(x)^{-1} \bullet \mathrm{ap}_g(q)\bigr) \bullet \eta(y).$$
Đường này đi từ $x$ tới $g(e(x))$, rồi tới $g(e(y))$, rồi tới $y$. Ta đưa ra hai đồng luân.

Thứ nhất, $\psi_{x,y}(\mathrm{ap}_e(p)) = p$ với mỗi $p : x = y$. Ta dùng quy nạp đường theo $p$, với động cơ cho mọi $x$ và $y$. Trong trường hợp $p \equiv \mathrm{refl}_x$, vế trái được tính thành $(\eta(x)^{-1} \bullet \mathrm{refl}) \bullet \eta(x) \equiv \eta(x)^{-1} \bullet \eta(x)$, và luật nghịch đảo cho $\mathrm{refl}$.

Thứ hai, $\mathrm{ap}_e(\psi_{x,y}(q)) = q$ với mỗi $q : e(x) = e(y)$. Ta không thể quy nạp theo $q$, vì các đầu mút của nó không tự do. Thay vào đó ta tính, sai khác tính kết hợp:
$$\begin{aligned} \mathrm{ap}_e(\psi_{x,y}(q)) &= \mathrm{ap}_e(\eta(x))^{-1} \bullet \mathrm{ap}_{e \circ g}(q) \bullet \mathrm{ap}_e(\eta(y)) \\ &= \varepsilon(e(x))^{-1} \bullet \mathrm{ap}_{e \circ g}(q) \bullet \varepsilon(e(y)) \\ &= \varepsilon(e(x))^{-1} \bullet \varepsilon(e(x)) \bullet q = q. \end{aligned}$$
Dòng thứ nhất dùng các phần 1, 2 và 3 của @prop:pths-ap-laws. Dòng thứ hai dùng $\tau(x)$ và $\tau(y)$. Dòng thứ ba dùng @prop:pths-naturality cho $\varepsilon : e \circ g \sim \mathrm{id}_B$ tại $q$, cùng với phần 4 của @prop:pths-ap-laws, rồi dùng luật nghịch đảo và $\mathrm{lu}_q$. Vậy $\psi_{x,y}$ là một nghịch đảo kèm hai đồng luân của $\mathrm{ap}_e$.
:::

Với $e := \mathrm{succ}$ trên $\mathbb{Z}$, định lý cho $(z = w) \simeq (\mathrm{succ}(z) = \mathrm{succ}(w))$ với mọi $z, w$. Dòng thứ hai của chứng minh là chỗ cần tới luật tam giác. Với một nghịch đảo kèm hai đồng luân tùy ý, hai đường $\mathrm{ap}_e(\eta(x))$ và $\varepsilon(e(x))$ không nhất thiết trùng nhau.

::: check chk:eqvt-calculus

1. Hãy cho một nghịch đảo của $\mathrm{succ} \circ \mathrm{pred}$ cùng với cả hai đồng luân, theo phần 1 của @prop:eqvt-two-of-three.
2. Trong phần 3 của @prop:eqvt-type-formers, vì sao hai đường không cho một nghịch đảo kèm hai đồng luân của $\Phi$?
3. Cho $e$ là một tương đương. Vì sao từ một đường $e(x) = e(y)$ ta được một đường $x = y$?
:::
