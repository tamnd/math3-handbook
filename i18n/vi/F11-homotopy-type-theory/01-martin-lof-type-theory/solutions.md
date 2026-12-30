---
title: "Lời giải"
source: content/F11-homotopy-type-theory/01-martin-lof-type-theory/solutions.md
source_hash: "16198577"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mltt-opening

1. Một cách ghép đưa ba phần tử tới ba phần tử khác nhau. Phần tử thứ nhất có 3 lựa chọn, phần tử thứ hai có 2 và phần tử thứ ba có 1, nên có $3 \cdot 2 \cdot 1 = 6$ cách ghép.
2. Bốn hàm là $(0_{\mathbf{2}}, 0_{\mathbf{2}})$, $(0_{\mathbf{2}}, 1_{\mathbf{2}})$, $(1_{\mathbf{2}}, 0_{\mathbf{2}})$ và $(1_{\mathbf{2}}, 1_{\mathbf{2}})$. Các cách ghép là $(0_{\mathbf{2}}, 1_{\mathbf{2}})$, tức ánh xạ đồng nhất, và $(1_{\mathbf{2}}, 0_{\mathbf{2}})$, tức phép đổi chỗ. Hai hàm còn lại đưa cả hai phần tử tới cùng một phần tử.
3. $\mathrm{exch}(\mathrm{exch}(1_{\mathbf{2}})) \equiv \mathrm{exch}(0_{\mathbf{2}})$ theo đẳng thức thứ hai của định nghĩa, và $\mathrm{exch}(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}}$ theo đẳng thức thứ nhất.
:::

::: answer chk:mltt-judgements

1. Phán đoán là $\vdash \mathrm{exch}(1_{\mathbf{2}}) \equiv 0_{\mathbf{2}} : \mathbf{2}$, trong ngữ cảnh rỗng. Nó thuộc dạng thứ tư, $\Gamma \vdash a \equiv b : A$.
2. Một ngữ cảnh là một danh sách các biến, mỗi biến có kiểu của nó. Đẳng thức $x \equiv 0_{\mathbf{2}}$ là một phán đoán, không phải một kiểu, nên không biến nào có thể nhận nó làm kiểu. Bộ kiểm tra quyết định các phán đoán bằng cách tính và không thể giả thiết một phán đoán nào. Kiểu đồng nhất $x = 0_{\mathbf{2}}$ là một kiểu, nên một biến $p$ thuộc kiểu đó có thể nằm trong một ngữ cảnh.
3. Quy tắc δ mở $\mathrm{exch}$, và đẳng thức thứ nhất của nó cho $\mathrm{exch}(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}}$. Vậy hai kiểu $\mathrm{exch}(0_{\mathbf{2}}) = 1_{\mathbf{2}}$ và $1_{\mathbf{2}} = 1_{\mathbf{2}}$ bằng nhau theo phán đoán. Quy tắc của $\mathrm{refl}$ cho $\mathrm{refl}_{1_{\mathbf{2}}} : 1_{\mathbf{2}} = 1_{\mathbf{2}}$, và quy tắc chuyển đổi đưa nó sang kiểu thứ nhất.
:::

::: answer chk:mltt-pi-sigma

1. Kiểu là $A \to A \times A$. Khi đó $\mathrm{pr}_2((\lambda x.\, (x, x))(a)) \equiv \mathrm{pr}_2((a, a))$ theo β, và $\mathrm{pr}_2((a, a)) \equiv a$ theo quy tắc của $\mathrm{pr}_2$.
2. Đó là quy tắc η của Π trong @eq:mltt-beta-eta. Nó không phải là một quy tắc trong phép chuyển đổi của F7, vốn có β nhưng không có η (@def:dept-conversion). Cuốn sách này lấy η làm một phán đoán, như cuốn sách năm 2013 [@hottbook2013, Section 1.4].
3. Đặt $\mathrm{swap} := \mathrm{ind}_{\Sigma}(\lambda w.\, B \times A,\ \lambda x\, y.\, (y, x))$. Theo @eq:mltt-sigma-rule và β, $\mathrm{swap}((a, b)) \equiv (b, a)$.
:::

::: answer chk:mltt-data

1. Số hạng số cho $1 + 3 \equiv 1 + \mathrm{succ}(2)$, và đẳng thức thứ hai của phép cộng cho $\mathrm{succ}(1 + 2)$. Cũng hai bước ấy cho $2$ và cho $1$ đưa tới $\mathrm{succ}(\mathrm{succ}(1 + 1))$ rồi $\mathrm{succ}(\mathrm{succ}(\mathrm{succ}(1 + 0)))$. Đẳng thức thứ nhất cho $\mathrm{succ}(\mathrm{succ}(\mathrm{succ}(1)))$, và đây là số hạng số $4$.
2. Trong $\mathrm{Fin}(4)$, phần tử có $j$ chữ $\mathrm{inl}$ có tên là $3 - j$. Vậy phần tử $1$ có $j = 2$: nó là $\mathrm{inl}(\mathrm{inl}(\mathrm{inr}(\star)))$.
3. $\mathrm{pred}(\mathrm{pos}(0)) \equiv \mathrm{zero}$ và $\mathrm{pred}(\mathrm{zero}) \equiv \mathrm{neg}(0)$, theo @eq:mltt-int-succ. Số nguyên $\mathrm{neg}(0)$ là $-1$.
4. Đặt $\mathrm{double}(0) := 0$ và $\mathrm{double}(\mathrm{succ}(n)) := \mathrm{succ}(\mathrm{succ}(\mathrm{double}(n)))$. Với một biến $n$, cả $\mathrm{double}(n)$ và $n + n$ đều là dạng chuẩn tắc, vì mỗi hàm khử còn chờ $n$. Chúng là hai hạng thức khác nhau, nên bộ kiểm tra từ chối $\mathrm{double}(n) \equiv n + n$. Có một đường $\mathrm{double}(n) = n + n$, nhờ quy nạp và bổ đề $\mathrm{succ}(m) + n = \mathrm{succ}(m + n)$ của @exr:mltt-add-laws.
:::

::: answer chk:mltt-universes

1. $\mathbb{N} \to \mathcal{U}_0$ nằm trong $\mathcal{U}_1$: $\mathbb{N} : \mathcal{U}_1$ nhờ tính tích lũy và $\mathcal{U}_0 : \mathcal{U}_1$. Theo các quy tắc, nó không nằm trong $\mathcal{U}_0$, vì điều đó sẽ cần $\mathcal{U}_0 : \mathcal{U}_0$. Kiểu $\mathbb{N} \to \mathbb{N}$ nằm trong $\mathcal{U}_0$.
2. $\mathrm{Fin}(2) \equiv \mathrm{Fin}(\mathrm{succ}(1))$ theo định nghĩa của số hạng số; $\equiv \mathrm{Fin}(1) + \mathbf{1}$ theo quy tắc thứ hai của hàm khử và β; $\equiv (\mathrm{Fin}(0) + \mathbf{1}) + \mathbf{1}$ theo cũng hai bước ấy; $\equiv (\mathbf{0} + \mathbf{1}) + \mathbf{1}$ theo quy tắc thứ nhất.
3. Đặt $Q := \mathrm{ind}_{\mathbb{N}}(\lambda n.\, \mathcal{U}_0,\ \mathbf{1},\ \lambda n\, X.\, \mathbf{0})$. Phép vận chuyển trong $Q$, được định nghĩa bằng J như trong chứng minh của @prop:mltt-true-false, cho $\lambda p.\, \mathrm{transport}^{Q}(p, \star) : (0 = \mathrm{succ}(n)) \to \mathbf{0}$, vì $\star : Q(0)$ và $Q(\mathrm{succ}(n)) \equiv \mathbf{0}$.
:::

::: answer chk:mltt-identity

1. Cố định $z$. Kiểu của $r : y = z$ phụ thuộc vào đầu mút $y$, nên ta đưa $r$ vào động cơ. Lấy động cơ $C(x, y, p) := ((y = z) \to (x = z))$ và trường hợp $\lambda x.\, \lambda r.\, r$, có kiểu $(x = z) \to (x = z)$, tức là $C(x, x, \mathrm{refl}_x)$. Khi đó $\mathrm{J}_C(\lambda x.\, \lambda r.\, r, x, y, p)(r) : x = z$, và trên $\mathrm{refl}_x$ nó cho $r$.
2. $C'((a, \mathrm{refl}_a)) \equiv C(\mathrm{pr}_1((a, \mathrm{refl}_a)), \mathrm{pr}_2((a, \mathrm{refl}_a))) \equiv C(a, \mathrm{refl}_a)$ theo định nghĩa của $C'$ và các quy tắc của các phép chiếu. Khi đó quy tắc chuyển đổi cho $c : C'((a, \mathrm{refl}_a))$.
3. Có: $p$ và $p$ đều là phần tử của $x = y$, nên $p =_{x = y} p$ là một kiểu. Trường hợp có kiểu $\Pi(x : A)\, (\mathrm{refl}_x = \mathrm{refl}_x)$, tức là $\Pi(x : A)\, C(x, x, \mathrm{refl}_x)$. J cho một phần tử của $p = p$ với mỗi $p$. Điều này không nói gì mới, vì $\mathrm{refl}_p$ đã là một phần tử như thế.
:::

::: answer chk:mltt-axioms

1. Một phán đoán, theo quy tắc của $\mathrm{pr}_1$. Chỉ là một đường, theo @prop:mltt-sigma-eta. Một phán đoán: $\mathrm{pred}(\mathrm{neg}(3)) \equiv \mathrm{neg}(4)$, và $\mathrm{succ}(\mathrm{neg}(4)) \equiv \mathrm{neg}(3)$, vì $4 \equiv \mathrm{succ}(3)$. Một phán đoán, theo η cho Π.
2. Tính ngoại diên của hàm phải là một giả thiết được nêu tên trong phát biểu, chẳng hạn một giả thiết cho $f = g$ từ $\Pi(x : A)\, (f(x) = g(x))$ với các hàm đang xét. Các Chương 1 đến 3 không có cách nào khác để dùng nó.
3. Tính phi mâu thuẫn nói rằng $\mathbf{0}$ không có phần tử đóng nào. Một hạng thức đóng của $\mathbf{2}$ mà không tính được thì không phải là một phần tử của $\mathbf{0}$. Nó phá vỡ tính chính tắc, không phá vỡ tính phi mâu thuẫn. Trong mô hình các phức Kan, hạng thức này có nghĩa, và Chương 4 chứng minh rằng nó bằng $1_{\mathbf{2}}$ sai khác một đường.
:::

::: answer chk:mltt-logic

1. Kiểu là $\Pi(n : \mathbb{N})\, \Sigma(m : \mathbb{N})\, ((m + m = n) + (m + m + 1 = n))$. Với mỗi $n$, từ một chứng minh ta lấy được một số $m$ và thông tin cho biết bên nào đúng. Vậy nó tính được một nửa của $n$, làm tròn xuống, và tính chẵn lẻ của $n$.
2. $\lambda a.\, \lambda u.\, u(a) : A \to ((A \to \mathbf{0}) \to \mathbf{0})$. Với $a : A$ và $u : \neg A$, hạng thức $u(a)$ là một phần tử của $\mathbf{0}$.
3. Quy tắc chuyển đổi cùng với β: $f_g(x) \equiv \mathrm{pr}_1(g(x))$, nên $\mathrm{pr}_2(g(x)) : R(x, f_g(x))$. Các đường đến từ quy tắc η của các cặp: $\mathrm{ac}(\mathrm{back}(w)) = w$ và $\mathrm{back}(\mathrm{ac}(g))(x) = g(x)$ chỉ đúng nhờ một đường.
:::

## Bài tập

::: solution exr:mltt-unit-eliminator
Với một họ $C : \mathbf{1} \to \mathcal{U}$ và $c : C(\star)$, hàm khử cho $\mathrm{ind}_{\mathbf{1}}(C, c) : \Pi(x : \mathbf{1})\, C(x)$, với quy tắc $\mathrm{ind}_{\mathbf{1}}(C, c, \star) \equiv c$.

Lấy động cơ $C(x) := (x = \star)$. Khi đó $C(\star) \equiv (\star = \star)$, và $\mathrm{refl}_\star$ là một phần tử của nó. Vậy

$$ \lambda x.\, \mathrm{ind}_{\mathbf{1}}(\lambda x.\, (x = \star),\ \mathrm{refl}_\star,\ x) : \Pi(x : \mathbf{1})\, (x = \star), $$

và giá trị của nó tại $\star$ là $\mathrm{refl}_\star$, theo quy tắc trên.
:::

::: solution exr:mltt-double-pred
Đặt $\mathrm{double} := \mathrm{ind}_{\mathbb{N}}(\lambda k.\, \mathbb{N},\ 0,\ \lambda k\, r.\, \mathrm{succ}(\mathrm{succ}(r)))$, nên $\mathrm{double}(0) \equiv 0$ và $\mathrm{double}(\mathrm{succ}(n)) \equiv \mathrm{succ}(\mathrm{succ}(\mathrm{double}(n)))$. Đặt $\mathrm{pred}_{\mathbb{N}} := \mathrm{ind}_{\mathbb{N}}(\lambda k.\, \mathbb{N},\ 0,\ \lambda k\, r.\, k)$, nên $\mathrm{pred}_{\mathbb{N}}(0) \equiv 0$ và $\mathrm{pred}_{\mathbb{N}}(\mathrm{succ}(n)) \equiv n$.

Với $\mathrm{double}(3)$: số hạng số cho $3 \equiv \mathrm{succ}(2)$. Quy tắc thứ hai của @eq:mltt-nat-rules và β cho $\mathrm{double}(3) \equiv \mathrm{succ}(\mathrm{succ}(\mathrm{double}(2)))$. Cũng hai bước ấy cho $2$ và cho $1$ đưa tới $\mathrm{succ}^6(\mathrm{double}(0))$, và quy tắc thứ nhất cho $\mathrm{succ}^6(0)$, tức số hạng số $6$.

Với $\mathrm{pred}_{\mathbb{N}}(3)$: $3 \equiv \mathrm{succ}(2)$, và quy tắc thứ hai cùng với β cho $(\lambda k\, r.\, k)(2, \mathrm{pred}_{\mathbb{N}}(2)) \equiv 2$. Giá trị $\mathrm{pred}_{\mathbb{N}}(2)$ không bao giờ được tính.
:::

::: solution exr:mltt-sum-maps
Đặt $\Phi(h) := (\lambda a.\, h(\mathrm{inl}(a)),\ \lambda b.\, h(\mathrm{inr}(b)))$ và

$$ \Psi(u) := \lambda x.\, \mathrm{ind}_{+}(\lambda x.\, C,\ \mathrm{pr}_1(u),\ \mathrm{pr}_2(u),\ x). $$

Hợp thành thứ nhất. Theo các quy tắc của $+$ và β, $\Phi(\Psi(u)) \equiv (\lambda a.\, \mathrm{pr}_1(u)(a),\ \lambda b.\, \mathrm{pr}_2(u)(b))$. Theo η cho Π, đây là $(\mathrm{pr}_1(u), \mathrm{pr}_2(u))$, và cặp này bằng $u$ theo @prop:mltt-sigma-eta. Trên một cặp $u \equiv (f, g)$, các phép chiếu tính được, và $\Phi(\Psi((f, g))) \equiv (f, g)$ là một phán đoán.

Hợp thành thứ hai. Dùng hàm khử của $+$ trên $x$ với động cơ $\Psi(\Phi(h))(x) = h(x)$. Tại $\mathrm{inl}(a)$: $\Psi(\Phi(h))(\mathrm{inl}(a)) \equiv \mathrm{pr}_1(\Phi(h))(a) \equiv h(\mathrm{inl}(a))$, nên $\mathrm{refl}$ là trường hợp cần có. Trường hợp $\mathrm{inr}(b)$ cũng vậy. Hợp thành này trùng với $h$ tại mỗi điểm, và tại mỗi hàm tạo sự trùng nhau đó là một phán đoán. Với một biến $x$, đó là một đường, còn đẳng thức $\Psi(\Phi(h)) = h$ giữa hai hàm thì cần tính ngoại diên của hàm.
:::

::: solution exr:mltt-swap-product
Đặt $\mathrm{swap}(w) := (\mathrm{pr}_2(w), \mathrm{pr}_1(w))$. Khi đó $\mathrm{swap}((a, b)) \equiv (b, a)$ theo các quy tắc của các phép chiếu, và $\mathrm{swap}(\mathrm{swap}((a, b))) \equiv \mathrm{swap}((b, a)) \equiv (a, b)$.

Với một biến $w$, $\mathrm{swap}(\mathrm{swap}(w)) \equiv (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$, theo các quy tắc của các phép chiếu áp dụng cho cặp $\mathrm{swap}(w)$. Hạng thức này không bằng $w$ theo phán đoán, vì η cho các cặp không phải là một phán đoán. @prop:mltt-sigma-eta cho một đường $w = (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$, và nghịch đảo của nó là đường ta cần.
:::

::: solution exr:mltt-smallest-universe
Theo tháp vũ trụ, $\mathcal{U}_0 : \mathcal{U}_1$. Với $A : \mathcal{U}_0$, quy tắc 2 của @sec:mltt-universes cho $A \to A : \mathcal{U}_0$, và tính tích lũy cho $A \to A : \mathcal{U}_1$. Vậy $\lambda A.\, (A \to A) : \mathcal{U}_0 \to \mathcal{U}_1$, và quy tắc 2 với $i = 1$ cho $\Pi(A : \mathcal{U}_0)\, (A \to A) : \mathcal{U}_1$.

Quy tắc 2 là quy tắc duy nhất đặt một kiểu Π vào $\mathcal{U}_0$, và nó cần miền xác định $\mathcal{U}_0$ là một phần tử của $\mathcal{U}_0$. Các quy tắc chỉ cho $\mathcal{U}_0 : \mathcal{U}_i$ với $i \ge 1$, và nghịch lý Girard cho thấy vì sao: với $\mathcal{U}_0 : \mathcal{U}_0$, mọi kiểu đều sẽ có phần tử (@thm:univ-girard). Tính tích lũy chỉ đưa một kiểu lên trên. Vậy các quy tắc không làm cho kiểu này là một phần tử của $\mathcal{U}_0$.

Một phần tử là $\lambda A.\, \lambda a.\, a$, ánh xạ đồng nhất tại mỗi kiểu.
:::

::: solution exr:mltt-sum-assoc
Định nghĩa $f : (A + B) + C \to A + (B + C)$ bằng hàm khử của $+$, dùng hai lần ở bên trái:

$$ f(\mathrm{inl}(\mathrm{inl}(a))) := \mathrm{inl}(a), \quad f(\mathrm{inl}(\mathrm{inr}(b))) := \mathrm{inr}(\mathrm{inl}(b)), \quad f(\mathrm{inr}(c)) := \mathrm{inr}(\mathrm{inr}(c)). $$

Định nghĩa $g$ theo chiều ngược lại bằng các trường hợp đối xứng: $g(\mathrm{inl}(a)) := \mathrm{inl}(\mathrm{inl}(a))$, $g(\mathrm{inr}(\mathrm{inl}(b))) := \mathrm{inl}(\mathrm{inr}(b))$ và $g(\mathrm{inr}(\mathrm{inr}(c))) := \mathrm{inr}(c)$.

Để chứng minh $g(f(x)) = x$, dùng hàm khử của $+$ trên $x$, rồi dùng lại nó trên trường hợp bên trái. Trong cả ba trường hợp, cả hai vế được tính thành cùng một hạng thức viết bằng hàm tạo, theo các quy tắc của $+$. Chẳng hạn $g(f(\mathrm{inl}(\mathrm{inr}(b)))) \equiv g(\mathrm{inr}(\mathrm{inl}(b))) \equiv \mathrm{inl}(\mathrm{inr}(b))$. Vậy lần nào $\mathrm{refl}$ cũng là trường hợp cần có. Chứng minh của $f(g(y)) = y$ cũng như vậy, với hàm khử trên $y$ và trên trường hợp bên phải của nó.
:::

::: solution exr:mltt-two-sum
Đặt $f(0_{\mathbf{2}}) := \mathrm{inl}(\star)$ và $f(1_{\mathbf{2}}) := \mathrm{inr}(\star)$, bằng hàm khử của $\mathbf{2}$. Đặt $g(\mathrm{inl}(u)) := 0_{\mathbf{2}}$ và $g(\mathrm{inr}(u)) := 1_{\mathbf{2}}$ với $u : \mathbf{1}$, bằng hàm khử của $+$.

Hợp thành $g(f(x)) = x$ được chứng minh bằng hàm khử của $\mathbf{2}$: $g(f(0_{\mathbf{2}})) \equiv g(\mathrm{inl}(\star)) \equiv 0_{\mathbf{2}}$, và với $1_{\mathbf{2}}$ cũng vậy. Các trường hợp là $\mathrm{refl}$.

Hợp thành $f(g(y)) = y$ cần đến hàm khử của $\mathbf{1}$. Khi dùng hàm khử của $+$, trường hợp $y \equiv \mathrm{inl}(u)$ đòi hỏi $f(g(\mathrm{inl}(u))) = \mathrm{inl}(u)$, và vế trái được tính thành $\mathrm{inl}(\star)$. Với một biến $u$, hai hạng thức $\mathrm{inl}(\star)$ và $\mathrm{inl}(u)$ là hai dạng chuẩn tắc khác nhau. Vì vậy ta dùng hàm khử của $\mathbf{1}$ trên $u$, với động cơ $f(g(\mathrm{inl}(u))) = \mathrm{inl}(u)$. Trường hợp của nó tại $\star$ là $\mathrm{refl}_{\mathrm{inl}(\star)}$. Trường hợp $\mathrm{inr}(u)$ cũng vậy. Hàm $f$ quên $u$, và hàm khử của $\mathbf{1}$ đặt nó trở lại.
:::

::: solution exr:mltt-sigma-swap
Định nghĩa $f$ bằng hàm khử của Σ dùng hai lần: $f((x, (y, r))) := (y, (x, r))$. Cặp này có kiểu đúng, vì $r : R(x, y)$, nên $(x, r) : \Sigma(x : A)\, R(x, y)$. Định nghĩa $g((y, (x, r))) := (x, (y, r))$ theo cùng cách.

Để chứng minh $g(f(w)) = w$, dùng hàm khử của Σ trên $w$ rồi trên thành phần thứ hai của nó, với động cơ $g(f(w)) = w$. Với $w \equiv (x, (y, r))$, quy tắc @eq:mltt-sigma-rule cho $g(f(w)) \equiv g((y, (x, r))) \equiv (x, (y, r))$, nên trường hợp là $\mathrm{refl}$. Hợp thành kia cũng như vậy.
:::

::: solution exr:mltt-add-laws
Mỗi chứng minh là một phép quy nạp theo biến cuối cùng, bằng hàm khử của $\mathbb{N}$. Từ một đường $p : s = t$ ta được một đường $\mathrm{succ}(s) = \mathrm{succ}(t)$, vì các hàm tác động lên các đường (@prop:idty-ap).

*Tính kết hợp.* Cố định $l$ và $m$, và dùng quy nạp theo $n$ với động cơ $(l + m) + n = l + (m + n)$. Với $n \equiv 0$, cả hai vế được tính thành $l + m$, theo đẳng thức thứ nhất của phép cộng, nên trường hợp là $\mathrm{refl}_{l + m}$. Với bước quy nạp, cho $p$ là đường ứng với $n$. Theo đẳng thức thứ hai, $(l + m) + \mathrm{succ}(n) \equiv \mathrm{succ}((l + m) + n)$ và $l + (m + \mathrm{succ}(n)) \equiv l + \mathrm{succ}(m + n) \equiv \mathrm{succ}(l + (m + n))$. Ảnh của $p$ qua $\mathrm{succ}$ là đường ứng với $\mathrm{succ}(n)$.

*Bổ đề.* Cố định $m$, và dùng quy nạp theo $n$ với động cơ $\mathrm{succ}(m) + n = \mathrm{succ}(m + n)$. Với $n \equiv 0$, cả hai vế được tính thành $\mathrm{succ}(m)$. Với bước quy nạp, $\mathrm{succ}(m) + \mathrm{succ}(n) \equiv \mathrm{succ}(\mathrm{succ}(m) + n)$ và $\mathrm{succ}(m + \mathrm{succ}(n)) \equiv \mathrm{succ}(\mathrm{succ}(m + n))$. Ảnh qua $\mathrm{succ}$ của đường ứng với $n$ là đường ứng với $\mathrm{succ}(n)$.

*Tính giao hoán.* Cố định $m$, và dùng quy nạp theo $n$ với động cơ $m + n = n + m$. Với $n \equiv 0$, vế trái là $m + 0 \equiv m$, và @ex:mltt-zero-plus cho một đường $0 + m = m$. Nghịch đảo của nó, có được nhờ tính đối xứng (@prop:idty-symm), là một đường $m = 0 + m$. Với bước quy nạp, cho $p : m + n = n + m$. Khi đó $m + \mathrm{succ}(n) \equiv \mathrm{succ}(m + n)$. Ảnh của $p$ qua $\mathrm{succ}$ là một đường $\mathrm{succ}(m + n) = \mathrm{succ}(n + m)$. Bổ đề cho một đường $\mathrm{succ}(n) + m = \mathrm{succ}(n + m)$, và nghịch đảo của nó là một đường $\mathrm{succ}(n + m) = \mathrm{succ}(n) + m$. Tính bắc cầu (@prop:idty-trans) nối hai đường này thành một đường $m + \mathrm{succ}(n) = \mathrm{succ}(n) + m$.
:::

::: solution exr:mltt-int-add
Định nghĩa $z + w$ bằng hàm khử của $\mathbb{Z}$ trên $w$, với một phép đệ quy theo $n$ ở bên trong:

$$ \begin{aligned} z + \mathrm{zero} &:= z, \\ z + \mathrm{pos}(0) &:= \mathrm{succ}(z), & z + \mathrm{pos}(\mathrm{succ}(n)) &:= \mathrm{succ}(z + \mathrm{pos}(n)), \\ z + \mathrm{neg}(0) &:= \mathrm{pred}(z), & z + \mathrm{neg}(\mathrm{succ}(n)) &:= \mathrm{pred}(z + \mathrm{neg}(n)). \end{aligned} $$

Vậy $z + \mathrm{pos}(n)$ áp dụng $\mathrm{succ}$ $n + 1$ lần, và $z + \mathrm{neg}(n)$ áp dụng $\mathrm{pred}$ $n + 1$ lần.

*Đẳng thức thứ nhất.* $z + 1 \equiv z + \mathrm{pos}(0) \equiv \mathrm{succ}(z)$ theo dòng thứ hai của định nghĩa, với một biến $z$. Vậy $\mathrm{refl}_{\mathrm{succ}(z)} : z + 1 = \mathrm{succ}(z)$.

*Đẳng thức thứ hai.* Dùng hàm khử của $\mathbb{Z}$ trên $z$, với động cơ $1 + z = \mathrm{succ}(z)$. Bên trong trường hợp $\mathrm{pos}(n)$, dùng quy nạp theo $n$ với động cơ $1 + \mathrm{pos}(n) = \mathrm{succ}(\mathrm{pos}(n))$, và làm như vậy bên trong trường hợp $\mathrm{neg}(n)$. Mọi bước đều dùng @eq:mltt-int-succ.

- $z \equiv \mathrm{zero}$: $1 + \mathrm{zero} \equiv \mathrm{pos}(0) \equiv \mathrm{succ}(\mathrm{zero})$. Trường hợp là $\mathrm{refl}$.
- $z \equiv \mathrm{pos}(0)$: $1 + \mathrm{pos}(0) \equiv \mathrm{succ}(\mathrm{pos}(0))$. Trường hợp là $\mathrm{refl}$.
- $z \equiv \mathrm{pos}(\mathrm{succ}(n))$: $1 + \mathrm{pos}(\mathrm{succ}(n)) \equiv \mathrm{succ}(1 + \mathrm{pos}(n))$. Ảnh qua $\mathrm{succ}$ của đường ứng với $\mathrm{pos}(n)$ là một đường tới $\mathrm{succ}(\mathrm{succ}(\mathrm{pos}(n)))$. Vì $\mathrm{succ}(\mathrm{pos}(n)) \equiv \mathrm{pos}(\mathrm{succ}(n))$, hạng thức này là $\mathrm{succ}(\mathrm{pos}(\mathrm{succ}(n)))$.
- $z \equiv \mathrm{neg}(0)$: $1 + \mathrm{neg}(0) \equiv \mathrm{pred}(\mathrm{pos}(0)) \equiv \mathrm{zero} \equiv \mathrm{succ}(\mathrm{neg}(0))$. Trường hợp là $\mathrm{refl}$.
- $z \equiv \mathrm{neg}(\mathrm{succ}(n))$: $1 + \mathrm{neg}(\mathrm{succ}(n)) \equiv \mathrm{pred}(1 + \mathrm{neg}(n))$. Ảnh qua $\mathrm{pred}$ của đường ứng với $\mathrm{neg}(n)$ là một đường tới $\mathrm{pred}(\mathrm{succ}(\mathrm{neg}(n)))$. Theo @prop:mltt-int-successor, hạng thức này bằng $\mathrm{neg}(n)$, và $\mathrm{neg}(n) \equiv \mathrm{succ}(\mathrm{neg}(\mathrm{succ}(n)))$. Tính bắc cầu nối hai đường.
:::

::: solution exr:mltt-count-forms
Bằng tay. Một bảng trường hợp của $\Pi(x : \mathrm{Fin}(3))\, \mathrm{Fin}(2)$ có ba ô, mỗi ô ứng với một phần tử của $\mathrm{Fin}(3)$, và mỗi ô là một trong hai phần tử của $\mathrm{Fin}(2)$. Vậy có $2^3 = 8$ bảng. Một dạng chuẩn tắc đóng của $\Sigma(x : \mathrm{Fin}(4))\, \mathrm{Fin}(x)$ là một cặp $(k, j)$ với $k$ có tên từ $0$ đến $3$ và $j$ thuộc $\mathrm{Fin}(k)$. Có $0 + 1 + 2 + 3 = 6$ cặp như vậy: $(1, 0)$, $(2, 0)$, $(2, 1)$, $(3, 0)$, $(3, 1)$ và $(3, 2)$, trong đó các phần tử được viết bằng tên của chúng.

Bằng chương trình. Gói `examples/F11/terms` liệt kê các dạng chuẩn tắc của một kiểu hữu hạn. `Fin(n)` dựng $\mathrm{Fin}(n)$ bằng phép đệ quy của @def:mltt-finite-types, `NormalForms` liệt kê các dạng, và `Count` đếm chúng theo quy tắc cộng và quy tắc nhân. Họ $\mathrm{Fin}(x)$ trên $\mathrm{Fin}(4)$ đọc $x$ qua tên của nó. Phép thử kiểm tra cả hai số:

```go file=examples/F11/terms/terms_test.go region=counts
// finFamily reads an element x of Fin(4) by its name and returns Fin(name).
func finFamily(x Term) Type { return Fin(Name(4, x)) }

func TestCountsOfTheExercise(t *testing.T) {
    pi := Pi{Fin(3), func(Term) Type { return Fin(2) }}
    sigma := Sigma{Fin(4), finFamily}
    if n := len(NormalForms(pi)); n != 8 || Count(pi) != 8 {
        t.Fatalf("Π(x : Fin 3) Fin 2: %d forms, count %d, want 8", n, Count(pi))
    }
    if n := len(NormalForms(sigma)); n != 6 || Count(sigma) != 6 {
        t.Fatalf("Σ(x : Fin 4) Fin x: %d forms, count %d, want 6", n, Count(sigma))
    }
}
```

Phép thử `TestApplyTable` kiểm tra rằng 8 bảng cho 8 hàm khác nhau.
:::

::: solution exr:mltt-j-from-based
Cố định $x : A$. Họ $C_x(y, p) := C(x, y, p)$, với $y : A$ và $p : x = y$, là một động cơ của quy nạp đường có gốc tại điểm $a := x$, với giá trị trong $\mathcal{U}$. Trường hợp của nó là $c(x) : C(x, x, \mathrm{refl}_x) \equiv C_x(x, \mathrm{refl}_x)$. @thm:mltt-based-induction cho một hàm $f_x : \Pi(y : A)\, \Pi(p : x = y)\, C(x, y, p)$ với $f_x(x, \mathrm{refl}_x) \equiv c(x)$.

Đặt $g(x, y, p) := f_x(y, p)$. Khi đó $g : \Pi(x, y : A)\, \Pi(p : x = y)\, C(x, y, p)$, và $g(x, x, \mathrm{refl}_x) \equiv f_x(x, \mathrm{refl}_x) \equiv c(x)$. Đây là J cùng với quy tắc tính của nó. Ta chỉ dùng định lý, một lần với mỗi $x$, bên trong một λ.
:::

::: solution exr:mltt-fin-sum
Cố định $m$. Hai phán đoán làm cho phép đệ quy chạy được: $\mathrm{Fin}(\mathrm{succ}(k)) \equiv \mathrm{Fin}(k) + \mathbf{1}$ theo @sec:mltt-universes, và $m + \mathrm{succ}(n) \equiv \mathrm{succ}(m + n)$. Vậy $\mathrm{Fin}(m + \mathrm{succ}(n)) \equiv \mathrm{Fin}(m + n) + \mathbf{1}$ và $\mathrm{Fin}(\mathrm{succ}(n)) \equiv \mathrm{Fin}(n) + \mathbf{1}$.

*Các ánh xạ.* Định nghĩa $\varphi_n : \mathrm{Fin}(m) + \mathrm{Fin}(n) \to \mathrm{Fin}(m + n)$ và $\psi_n$ theo chiều ngược lại bằng đệ quy theo $n$. Với $n \equiv 0$: $\varphi_0(\mathrm{inl}(k)) := k$, $\varphi_0(\mathrm{inr}(e)) := \mathrm{ind}_{\mathbf{0}}(e)$, và $\psi_0(k) := \mathrm{inl}(k)$. Với bước đệ quy, cho $\sigma : \mathrm{Fin}(m) + \mathrm{Fin}(n) \to \mathrm{Fin}(m) + \mathrm{Fin}(\mathrm{succ}(n))$ đưa $\mathrm{inl}(k)$ tới $\mathrm{inl}(k)$ và $\mathrm{inr}(j)$ tới $\mathrm{inr}(\mathrm{inl}(j))$. Đặt

$$ \begin{aligned} \varphi_{n+1}(\mathrm{inl}(k)) &:= \mathrm{inl}(\varphi_n(\mathrm{inl}(k))), & \varphi_{n+1}(\mathrm{inr}(\mathrm{inl}(j))) &:= \mathrm{inl}(\varphi_n(\mathrm{inr}(j))), \\ \varphi_{n+1}(\mathrm{inr}(\mathrm{inr}(\star))) &:= \mathrm{inr}(\star), & \psi_{n+1}(\mathrm{inl}(t)) &:= \sigma(\psi_n(t)), \\ \psi_{n+1}(\mathrm{inr}(\star)) &:= \mathrm{inr}(\mathrm{inr}(\star)). \end{aligned} $$

Các trường hợp có $\star$ dùng hàm khử của $\mathbf{1}$.

*Các tên.* Một phần tử của $\mathrm{Fin}(k)$ có dạng $\mathrm{inl}(s)$ mang tên của $s$, và $\mathrm{inr}(\star)$ có tên là $k - 1$. Bằng quy nạp theo $n$, $\varphi_n$ đưa phần tử $i$ của $\mathrm{Fin}(m)$ tới phần tử $i$, vì $\mathrm{inl}$ giữ nguyên tên. Nó đưa phần tử $j$ của $\mathrm{Fin}(n)$ tới $m + j$. Với $j < n$, điều này đúng nhờ quy nạp. Phần tử cuối $n$ của $\mathrm{Fin}(n + 1)$ được đưa tới $\mathrm{inr}(\star)$, phần tử cuối $m + n$ của $\mathrm{Fin}(m + n + 1)$.

*Các hợp thành.* Ta chứng minh $\psi_n(\varphi_n(u)) = u$ và $\varphi_n(\psi_n(t)) = t$ với mọi $u$ và $t$, cả hai cùng lúc, bằng quy nạp theo $n$. Với $n \equiv 0$: $\psi_0(\varphi_0(\mathrm{inl}(k))) \equiv \mathrm{inl}(k)$; trường hợp $\mathrm{inr}(e)$ suy ra từ $\mathrm{ind}_{\mathbf{0}}(e)$, vì $e : \mathbf{0}$; và $\varphi_0(\psi_0(k)) \equiv k$.

Với bước quy nạp, $u$ có ba trường hợp. Với $u \equiv \mathrm{inl}(k)$: $\psi_{n+1}(\varphi_{n+1}(u)) \equiv \sigma(\psi_n(\varphi_n(\mathrm{inl}(k))))$. Ảnh qua $\sigma$ của đường có từ giả thiết quy nạp là một đường tới $\sigma(\mathrm{inl}(k)) \equiv \mathrm{inl}(k)$. Với $u \equiv \mathrm{inr}(\mathrm{inl}(j))$, cùng lập luận kết thúc tại $\sigma(\mathrm{inr}(j)) \equiv \mathrm{inr}(\mathrm{inl}(j))$. Với $u \equiv \mathrm{inr}(\mathrm{inr}(\star))$, cả hai vế được tính thành $u$.

Còn $t$ có hai trường hợp. Với $t \equiv \mathrm{inr}(\star)$, cả hai vế được tính thành $\mathrm{inr}(\star)$. Với $t \equiv \mathrm{inl}(s)$, $\varphi_{n+1}(\psi_{n+1}(t)) \equiv \varphi_{n+1}(\sigma(\psi_n(s)))$. Thứ nhất, $\varphi_{n+1}(\sigma(v)) = \mathrm{inl}(\varphi_n(v))$ với mỗi $v$, nhờ hàm khử của $+$ trên $v$: cả hai vế được tính thành cùng một hạng thức tại $\mathrm{inl}(k)$ và tại $\mathrm{inr}(j)$. Thứ hai, ảnh qua $\mathrm{inl}$ của đường $\varphi_n(\psi_n(s)) = s$ có từ giả thiết quy nạp là một đường $\mathrm{inl}(\varphi_n(\psi_n(s))) = \mathrm{inl}(s)$. Tính bắc cầu nối đường thứ nhất tại $v := \psi_n(s)$ với đường thứ hai.
:::

::: solution exr:mltt-loop-fails
*Bước thất bại.* Chứng minh cần một động cơ $C(x, y, p)$ với mọi $x, y : A$ và $p : x = y$, sao cho $C(x, x, q)$ là kiểu $q = \mathrm{refl}_x$. Ứng viên $C(x, y, p) := (p = \mathrm{refl}_x)$ không phải là một kiểu: quy tắc hình thành của kiểu đồng nhất đòi hỏi hai phần tử của cùng một kiểu, mà $p : x = y$ còn $\mathrm{refl}_x : x = x$. Với các biến $x$ và $y$, hai kiểu này không bằng nhau theo phán đoán. Vậy chứng minh thất bại ngay ở bước lập động cơ, trước khi J được áp dụng. Đây là lập luận của @sec:mltt-identity.

*Thành phần thứ nhất của $r$.* Với một đường $s : w = w'$ trong $\Sigma(z : A)\, (x = z)$, viết $s_1 : \mathrm{pr}_1(w) = \mathrm{pr}_1(w')$ cho ảnh của nó qua $\mathrm{pr}_1$ (@prop:idty-ap). Ta chứng minh rằng ảnh của $h(x, y, p)$ qua $\mathrm{pr}_1$ bằng $p$, với mọi $x$, $y$ và $p$, bằng J với động cơ

$$ D(x, y, p) := \big( h(x, y, p)_1 =_{x = y} p \big). $$

Nó có kiểu đúng: $h(x, y, p)$ đi từ $(x, \mathrm{refl}_x)$ tới $(y, p)$, nên ảnh của nó qua $\mathrm{pr}_1$ là một đường $x = y$, giống như $p$. Tại $\mathrm{refl}_x$, @eq:mltt-h cho $h(x, x, \mathrm{refl}_x) \equiv \mathrm{refl}_{(x, \mathrm{refl}_x)}$, và ảnh của đường này là $\mathrm{refl}_x$ theo quy tắc của tác động lên các đường. Vậy $D(x, x, \mathrm{refl}_x) \equiv (\mathrm{refl}_x = \mathrm{refl}_x)$, với trường hợp $\mathrm{refl}_{\mathrm{refl}_x}$. Với $y := x$ và $p := q$ ta được $r_1 = q$.

*Vì sao từ $r$ không suy ra $q = \mathrm{refl}_x$.* Đường $r$ di chuyển thành phần thứ nhất dọc theo chính $q$, không phải dọc theo $\mathrm{refl}_x$. Với một đường giữa hai cặp, chỉ sau một phép vận chuyển dọc theo đường giữa các thành phần thứ nhất ta mới liên hệ được các thành phần thứ hai. Chương 2 phát biểu chính xác điều này. Ở đây phép vận chuyển đi dọc theo $q$, và nó đưa $\mathrm{refl}_x$ tới chính $q$, như Chương 2 tính ra. Vậy $r$ chỉ liên hệ $q$ với $q$. Để có $q = \mathrm{refl}_x$, ta cần một đường từ $(x, \mathrm{refl}_x)$ tới $(x, q)$ có thành phần thứ nhất là $\mathrm{refl}_x$, và đó chính là phát biểu cần chứng minh. Cũng không thể có chứng minh nào khác: trong mô hình grupoit, một số kiểu có một vòng không bằng $\mathrm{refl}$ (@thm:idty-hofmann-streicher).
:::

::: solution exr:mltt-lean-based
Động cơ của `Eq.rec` là một họ trên đầu mút và chứng minh, đúng như trong quy nạp đường có gốc:

```lean
universe u v

def basedInd {α : Sort u} {a : α} (C : (x : α) → a = x → Sort v)
    (c : C a rfl) {x : α} (p : a = x) : C x p :=
  Eq.rec (motive := C) c p

example {α : Sort u} {a : α} (C : (x : α) → a = x → Sort v) (c : C a rfl) :
    basedInd C c rfl = c := rfl
```

Quy tắc tính đúng nhờ `rfl`, vì quy tắc ι của `Eq.rec` trên `rfl` là một phán đoán của Lean. Trong Lean, dạng có gốc là quy tắc nguyên thủy, và F7 đã suy ra từ nó dạng có hai đầu mút tự do (@rem:idty-based). Lời giải này đã được kiểm tra bằng Lean 4.36.0.
:::
