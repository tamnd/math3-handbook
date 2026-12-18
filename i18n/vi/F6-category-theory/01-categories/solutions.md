---
title: Lời giải
source: content/F6-category-theory/01-categories/solutions.md
source_hash: "4e02708d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cat-opening
1. $\varphi(ab) = \varphi(a)\varphi(b) = (1\,2)(1\,2\,3)$. Nhân từ phải sang trái như trong A3, ta được $1 \mapsto 2 \mapsto 1$, $2 \mapsto 3 \mapsto 3$ và $3 \mapsto 1 \mapsto 2$, nên $\varphi(ab) = (2\,3)$.
2. $\Phi(x^3 + 2x) = 27 + 6 = 33 = 5$ trong $\mathbb{Z}/7$.
3. $2 \vee 3 = 6$, và các $c$ với $2 \le c$ và $3 \le c$ là $6$ và $12$. Cả hai đều thỏa mãn $6 \le c$.
:::

::: answer chk:cat-definition
1. Ánh xạ đồng nhất của $\mathbb{Z}/3$. Nó là một đồng cấu, vì nó biến $a + b$ thành $a + b$.
2. Khi và chỉ khi $g \circ f = 1_X$.
3. Không. Chúng có cùng các giá trị, nhưng các đích $\{0\}$ và $\{0, 1\}$ của chúng khác nhau, nên chúng là hai cấu xạ khác nhau.
:::

::: answer chk:cat-small
1. Các ước $1, 2, 4, 8$ tạo thành một xích, nên có một cấu xạ $d \to e$ cho mỗi cặp $d \le e$: $4 + 3 + 2 + 1 = 10$ cấu xạ.
2. Có một cấu xạ từ $2$ đến $0$, là ma trận rỗng cỡ $0 \times 2$. Một ma trận cỡ $3 \times 2$ đi từ $2$ đến $3$.
3. Không. Nó có hai cấu xạ đồng nhất và hai cấu xạ $x \to y$ và $y \to x$, tức là $4$ cấu xạ, còn $\mathsf{2}$ có $3$. Hai vật của nó đẳng cấu với nhau, còn hai vật của $\mathsf{2}$ thì không.
4. $1 \circ 1 = 1$, và $1 \circ 0 = 0 \circ 1 = 0 \circ 0 = 0$.
:::

::: answer chk:cat-isomorphisms
1. Các phần tử khả nghịch của $(\mathbb{Z}/6, \cdot)$: $1$ và $5$, vì $5 \cdot 5 = 25 = 1$.
2. Trong $\mathsf{Set}$, có: nó là một song ánh với nghịch đảo $x \mapsto \sqrt[3]{x}$. Trong $\mathsf{Top}$, có: hàm căn bậc ba liên tục, nên ánh xạ này là một phép đồng phôi. Trong $\mathsf{Vect}_{\mathbb{R}}$ câu hỏi không đặt ra: ánh xạ này không tuyến tính, nên nó không phải là một cấu xạ.
3. Cho $f(n) = n + 1$ và $g(n) = \max(n - 1, 0)$. Khi đó $g \circ f = 1_{\mathbb{N}}$, nhưng $(f \circ g)(0) = 1$.
:::

::: answer chk:cat-mono-epi
1. Trong một phạm trù mỏng, mọi cấu xạ đều vừa là đơn cấu vừa là toàn cấu, nên $2 \to 4$ là cả hai. Nó không chẻ ra: một phép co rút hay một lát cắt sẽ là một cấu xạ $4 \to 2$, mà $4$ không phải là ước của $2$.
2. Có. Chứng minh của @thm:cat-epi-ring vẫn dùng được: một đồng cấu vành $f$ đi từ $\mathbb{Z}[\tfrac12]$ có $f(1/2^k) = f(2)^{-k}$, nên nó được xác định bởi các giá trị của nó trên $\mathbb{Z}$.
3. Phép nhúng $\varnothing \to \{0\}$.
:::

::: answer chk:cat-constructions
1. “$f \circ g$ là một toàn cấu, nên $f$ là một toàn cấu.” Phát biểu này đúng: từ $a \circ f = b \circ f$ ta có $a \circ f \circ g = b \circ f \circ g$, nên $a = b$.
2. $3 \cdot 6 = 18$, mỗi cấu xạ ứng với một cặp gồm một cấu xạ của $\mathsf{2}$ và một cấu xạ của $\mathsf{3}$.
3. Các ước của $6$: các vật $1$, $2$, $3$ và $6$, mỗi vật có đúng một cấu xạ đến $6$.
:::

::: answer chk:cat-size
1. Có. Các tập mở của $\mathbb{R}$ là phần tử của tập lũy thừa của $\mathbb{R}$, nên chúng tạo thành một tập.
2. Có. $\mathsf{B}M$ có một vật, với mọi vị nhóm $M$.
3. Các ánh xạ tuyến tính $V \to W$ tạo thành một tập con của tập các hàm $V \to W$.
:::

## Bài tập

::: solution exr:cat-divisors-of-6
Có $9$ cấu xạ: các cấu xạ đồng nhất của $1, 2, 3, 6$, và $1 \to 2$, $1 \to 3$, $1 \to 6$, $2 \to 6$, $3 \to 6$. Các cấu xạ hợp thành không chứa cấu xạ đồng nhất là
$$ (2 \to 6) \circ (1 \to 2) = (1 \to 6), \qquad (3 \to 6) \circ (1 \to 3) = (1 \to 6) . $$
Mọi cấu xạ hợp thành khác đều chứa một cấu xạ đồng nhất và được cho bởi các luật đơn vị. Hình vuông có các đỉnh $1, 2, 3, 6$ giao hoán. Nó buộc phải giao hoán, vì phạm trù này mỏng và cả hai đường đi đều là cấu xạ $1 \to 6$.
:::

::: solution exr:cat-n-plus-isos
Một đẳng cấu của $\mathsf{B}M$ là một phần tử khả nghịch của $M$. Trong $(\mathbb{N}, +)$ chỉ có $0$ có nghịch đảo, vì $m + n = 0$ kéo theo $m = n = 0$. Trong $(\mathbb{Z}, +)$ mọi phần tử đều khả nghịch. Trong $(\mathbb{Z}, \cdot)$ chỉ có $1$ và $-1$ khả nghịch. Vậy chỉ có $\mathsf{B}(\mathbb{Z}, +)$ là grupoit.
:::

::: solution exr:cat-two-objects
Chỉ hợp thành được các cấu xạ nằm cùng trong $\mathcal{C}(a, a)$ hoặc cùng trong $\mathcal{C}(b, b)$, và mỗi tập này là một vị nhóm đối với phép hợp thành. Ngược lại, hai vị nhóm $M$ và $N$ cho một phạm trù như vậy với $\mathcal{C}(a, a) = M$ và $\mathcal{C}(b, b) = N$. Vậy các phạm trù đó chính là các cặp vị nhóm, mỗi phạm trù được vẽ như $\mathsf{B}M$ và $\mathsf{B}N$ đặt cạnh nhau. Một phạm trù như vậy là grupoit khi và chỉ khi $M$ và $N$ là nhóm. Nó có đúng hai cấu xạ khi và chỉ khi $M$ và $N$ tầm thường, và khi đó nó là phạm trù rời rạc trên $\{a, b\}$.
:::

::: solution exr:cat-opposite-poset
Phạm trù đối có cùng các vật, và một cấu xạ $x \to y$ của phạm trù đối là một cấu xạ $y \to x$ của $P$. Cấu xạ đó tồn tại khi và chỉ khi $y \le x$, tức là $x \ge y$. Cả hai phạm trù đều mỏng, nên các cấu xạ hợp thành và các cấu xạ đồng nhất trùng nhau. Phạm trù đối của $\mathsf{2}$ là phạm trù của thứ tự $1 < 0$. Nó có cùng hình dạng với $\mathsf{2}$, chỉ đổi chỗ tên của hai vật.
:::

::: solution exr:cat-one-sided-identity
Lấy $f = 1_X$. Giả thiết cho $e \circ 1_X = 1_X$. Luật đơn vị của $1_X$ cho $e \circ 1_X = e$. Vậy $e = 1_X$.
:::

::: solution exr:cat-left-right-inverse
$g = g \circ 1_Y = g \circ (f \circ h) = (g \circ f) \circ h = 1_X \circ h = h$. Vậy $g$ thỏa mãn cả $g \circ f = 1_X$ lẫn $f \circ g = 1_Y$, và nó là một nghịch đảo của $f$.
:::

::: solution exr:cat-mono-ring
Nếu $m \colon A \to B$ là đơn ánh và $m \circ g = m \circ h$, thì $g(w) = h(w)$ với mỗi $w$, nên $g = h$. Ngược lại, cho $m$ là một đơn cấu và $a \neq a'$ trong $A$. Theo tính chất phổ dụng của vành đa thức (A4, @prop:pring-universal), có các đồng cấu vành $g, h \colon \mathbb{Z}[t] \to A$ với $g(t) = a$ và $h(t) = a'$, và $g \neq h$. Nếu $m(a) = m(a')$, thì $m \circ g$ và $m \circ h$ là các đồng cấu vành $\mathbb{Z}[t] \to B$ biến $t$ thành cùng một phần tử. Theo tính duy nhất trong cùng tính chất đó, chúng bằng nhau, và vì $m$ là một đơn cấu nên $g = h$, vô lý. Vậy $m(a) \neq m(a')$. Chứng minh dùng việc một đồng cấu vành đi từ $\mathbb{Z}[t]$ được xác định bởi ảnh của $t$, và ảnh đó có thể là bất kỳ phần tử nào. Điều này vẫn đúng khi $A$ không giao hoán, vì các số nguyên giao hoán với mọi phần tử.
:::

::: solution exr:cat-epi-set
Nếu $e \colon X \to Y$ là toàn ánh và $g \circ e = h \circ e$, thì mỗi $y$ bằng $e(x)$ với một $x$ nào đó, nên $g(y) = g(e(x)) = h(e(x)) = h(y)$. Nếu $e$ không đạt tới $y_0$, cho $g \colon Y \to \{0, 1\}$ bằng $1$ tại $y_0$ và bằng $0$ ở mọi điểm khác, và cho $h$ là ánh xạ hằng $0$. Khi đó $g \circ e = h \circ e = 0$, nhưng $g \neq h$. Trong $\mathsf{FinSet}$, chứng minh này vẫn dùng được khi $X$ và $Y$ hữu hạn, vì vật thử $\{0, 1\}$ hữu hạn, nên $g$ và $h$ là các cấu xạ của $\mathsf{FinSet}$.
:::

::: solution exr:cat-gaussian
Một đồng cấu vành toàn ánh giản ước được bên phải, như một hàm toàn ánh. Với phép nhúng $\iota \colon \mathbb{Z} \to \mathbb{Z}[i]$, cho $g$ là ánh xạ đồng nhất của $\mathbb{Z}[i]$ và cho $h$ là phép liên hợp phức, $h(a + bi) = a - bi$. Cả hai đều là đồng cấu vành, chúng trùng nhau trên $\mathbb{Z}$, và $g(i) \neq h(i)$. Vậy $\iota$ không phải là một toàn cấu. Điểm khác với $\mathbb{Z} \to \mathbb{Q}$ là $1/n$ được xác định bởi $n$ như nghịch đảo của nó, còn $i$ chỉ được xác định bởi $\mathbb{Z}$ sai khác việc chọn một căn bậc hai của $-1$.
:::

::: solution exr:cat-split-ab
1. Cho $e \colon V \to W$ là một ánh xạ tuyến tính toàn ánh. Chọn một cơ sở $(w_j)$ của $W$ và các vectơ $v_j$ với $e(v_j) = w_j$. Ánh xạ tuyến tính $s$ với $s(w_j) = v_j$ thỏa mãn $e \circ s = 1_W$, vì hai vế trùng nhau trên một cơ sở.
2. Phép nhúng là đơn ánh, nên nó là một đơn cấu. Một phép co rút sẽ là một đồng cấu $r \colon \mathbb{Q} \to \mathbb{Z}$ với $r(1) = 1$. Nhưng $r(1) = 2^k r(1/2^k)$ chia hết cho $2^k$ với mọi $k$, nên $r(1) = 0$.
3. Ánh xạ thương $\mathbb{Z} \to \mathbb{Z}/2$. Một lát cắt sẽ là một đồng cấu $s \colon \mathbb{Z}/2 \to \mathbb{Z}$ với $s(1) \neq 0$, nhưng $2s(1) = s(0) = 0$ buộc $s(1) = 0$.
:::

::: solution exr:cat-fields-initial
Một đồng cấu vành $\mathbb{Z} \to R$ phải biến $1$ thành $1$, nên nó biến $n$ thành $n \cdot 1$, và ánh xạ này là một đồng cấu vành. Vậy có đúng một đồng cấu như vậy, và $\mathbb{Z}$ là vật đầu trong $\mathsf{Ring}$. Giả sử một trường $F$ là vật đầu trong phạm trù các trường. Khi đó có các đồng cấu $F \to \mathbb{Q}$ và $F \to \mathbb{F}_2$. Một đồng cấu trường là đơn ánh, và $p \cdot 1 = 0$ đúng trong trường nguồn khi và chỉ khi nó đúng trong trường đích. Vậy $F$ vừa có đặc số $0$ vừa có đặc số $2$, điều này không thể xảy ra. Trong phạm trù các trường có đặc số $p$, trường nguyên tố $\mathbb{F}_p$ là vật đầu: mỗi trường như vậy chứa đúng một bản sao của nó, và một đồng cấu đi từ $\mathbb{F}_p$ được xác định bởi $1 \mapsto 1$.
:::

::: solution exr:cat-monoids-three
Ký hiệu $G$ là nhóm các phần tử khả nghịch.

1. $G$ có $3$ phần tử: nhóm $\mathbb{Z}/3$.
2. $G = \{1, a\}$ với $a^2 = 1$, và $b$ không khả nghịch. Khi đó $ab$ và $ba$ không khả nghịch, nên chúng bằng $b$, và $b^2 = b$. Đây là $\mathbb{Z}/2$ được thêm $b$ làm phần tử không.
3. $G = \{1\}$, và $\{a, b\}$ đóng với phép nhân. Khi đó $\{a, b\}$ là một nửa nhóm cấp $2$. Sai khác đẳng cấu, có năm nửa nhóm như vậy, và mỗi nửa nhóm cho một vị nhóm khi ta thêm $1$ vào. Đó là nhóm $\mathbb{Z}/2$ (với đơn vị riêng của nó, không phải $1$); xích với $a^2 = a$, $b^2 = b$ và $ab = ba = b$; phép nhân $xy = x$; phép nhân $xy = y$; và nửa nhóm không với $a^2 = ab = ba = b^2 = b$.

Các trường hợp 2 và 3 không thể có $ab = 1$, vì khi đó $a$ sẽ khả nghịch: trong một vị nhóm hữu hạn, một phần tử có nghịch đảo một phía thì khả nghịch. Trong trường hợp 2 với $G = \{1, a\}$, tích $b^2$ không thể bằng $1$ hay $a$. Ta được $1 + 1 + 5 = 7$ vị nhóm, đúng bằng số mà `Monoids(3)` tìm được. Các nửa nhóm $xy = x$ và $xy = y$ không đẳng cấu với nhau, dù mỗi nửa nhóm là đối của nửa nhóm kia. `Monoids(4)` tìm được $35$ vị nhóm cấp $4$.
:::

::: solution exr:cat-lean-iso-mono
Hợp thành hai vế của `w` với `inv f` ở bên phải, rồi rút gọn bằng `IsIso.hom_inv_id` và luật kết hợp:

```lean
import Mathlib.CategoryTheory.Iso
open CategoryTheory

example {C : Type*} [Category C] {X Y Z : C} (f : X ⟶ Y) [IsIso f] (g h : Z ⟶ X)
    (w : g ≫ f = h ≫ f) : g = h := by
  simpa using congrArg (· ≫ inv f) w
```

Số hạng `congrArg (· ≫ inv f) w` có kiểu `(g ≫ f) ≫ inv f = (h ≫ f) ≫ inv f`, và `simp` viết lại hai vế thành `g` và `h`. Theo ký hiệu của cuốn sách, `w` nói rằng $f \circ g = f \circ h$. Vậy phát biểu này là luật thứ nhất của @def:cat-mono-epi: một đẳng cấu là một đơn cấu.
:::

::: solution exr:cat-mono-divisible
1. Trong $\mathsf{Grp}$: nếu $m$ là đơn ánh thì nó giản ước được, như trong $\mathsf{Set}$. Nếu $m(x) = m(x')$, cho $g, h \colon \mathbb{Z} \to X$ là $g(n) = x^n$ và $h(n) = x'^n$; đây là các đồng cấu. Khi đó $m \circ g$ và $m \circ h$ đều biến $n$ thành $m(x)^n$, nên chúng bằng nhau, do đó $g = h$, và $x = g(1) = h(1) = x'$. Trong $\mathsf{Top}$: dùng không gian một điểm $T$ và các ánh xạ hằng $g$, $h$ với giá trị $x$ và $x'$, là các ánh xạ liên tục; $m \circ g = m \circ h$ cho $g = h$ và $x = x'$.
2. Với $q \in \mathbb{Q}$ và $n \ge 1$, $x = q/n$ thỏa mãn $nx = q$. Lớp của $q/n$ làm điều tương tự trong $\mathbb{Q}/\mathbb{Z}$. Nếu $\varphi \colon D \to E$ và $d = \varphi(y)$, chọn $x$ với $nx = y$; khi đó $n\varphi(x) = d$.
3. Cho $D$ chia được và $g, h \colon D \to \mathbb{Q}$ với $\pi \circ g = \pi \circ h$. Khi đó $g - h$ là một đồng cấu $D \to \mathbb{Q}$ nhận giá trị trong $\mathbb{Z}$. Ảnh của nó là một nhóm con chia được của $\mathbb{Z}$. Một số khác không $k \in \mathbb{Z}$ không có dạng $2|k| \cdot x$ với bất kỳ số nguyên $x$ nào, nên nhóm con chia được duy nhất của $\mathbb{Z}$ là $0$. Do đó $g = h$. Ánh xạ $\pi$ không phải là đơn ánh, vì $\pi(1) = \pi(0)$. Phần 1 không còn đúng vì vật thử $\mathbb{Z}$ không chia được, nên nó không nằm trong phạm trù này.
:::

::: solution exr:cat-epi-dense
Gọi $C$ là bao đóng của $e(X)$. Cho $Z$ là thương của hai bản sao $Y_1 \sqcup Y_2$ của $Y$, trong đó hai bản sao của mỗi điểm của $C$ được đồng nhất với nhau, và cho $i_1, i_2 \colon Y \to Z$ là hai phép nhúng; chúng liên tục.

$Z$ là Hausdorff. Hai điểm của $Z$ đến từ hai điểm khác nhau $y \neq y'$ của $Y$ có các lân cận mở rời nhau $U \ni y$ và $V \ni y'$ trong $Y$. Ảnh của $U_1 \sqcup U_2$ và ảnh của $V_1 \sqcup V_2$ mở trong $Z$, vì nghịch ảnh của chúng mở, và chúng rời nhau. Hai bản sao $y_1$ và $y_2$ của một điểm $y \notin C$ nằm trong ảnh của $(Y \setminus C)_1$ và ảnh của $(Y \setminus C)_2$. Các ảnh này mở, vì $C$ đóng, và chúng rời nhau.

Bây giờ $i_1 \circ e = i_2 \circ e$, vì $e(X) \subseteq C$. Vì $e$ là một toàn cấu của $\mathsf{Haus}$ nên $i_1 = i_2$. Nhưng $i_1(y) \neq i_2(y)$ với $y \notin C$. Vậy $C = Y$, và $e(X)$ trù mật.
:::

::: solution exr:cat-localization
Ánh xạ này là đơn ánh, vì trong trường các thương $a/1 = 0$ chỉ khi $a = 0$. Vậy nó là một đơn cấu theo phương pháp của @exr:cat-mono-ring, phương pháp này dùng được trong $\mathsf{CRing}$ với vành thử $\mathbb{Z}[t]$. Cho $f, g \colon S^{-1}R \to T$ trùng nhau trên ảnh của $R$. Với $s \in S$, $f(s/1) f(1/s) = 1$, nên $f(s/1)$ khả nghịch với nghịch đảo $f(1/s)$, và với $g$ cũng vậy. Vì $f(s/1) = g(s/1)$ và nghịch đảo là duy nhất, $f(1/s) = g(1/s)$. Khi đó $f(a/s) = f(a/1) f(1/s) = g(a/1) g(1/s) = g(a/s)$. Vậy ánh xạ này là một toàn cấu. Nó là một đẳng cấu khi và chỉ khi nó là toàn ánh, tức là khi mỗi $1/s$ nằm trong $R$, nghĩa là khi mọi phần tử của $S$ đều khả nghịch trong $R$.
:::

::: solution exr:cat-slice-iso
1. Nếu $f$ có một nghịch đảo $g$ trong $\mathsf{Set}/X$, thì $g$ là một hàm ngược, nên $f$ là một song ánh. Ngược lại, cho $f$ là một song ánh với $q \circ f = p$, và cho $g = f^{-1}$. Khi đó $p \circ g = q \circ f \circ g = q$, nên $g$ là một cấu xạ của $\mathsf{Set}/X$ từ $q$ đến $p$, và nó là nghịch đảo của $f$.
2. Một cấu xạ từ $p$ đến $q$ biến $p^{-1}(x)$ vào $q^{-1}(x)$ với mỗi $x$. Do đó một song ánh với $q \circ f = p$ thu hẹp thành một song ánh trên mỗi thớ. Ngược lại, các song ánh $p^{-1}(x) \to q^{-1}(x)$, mỗi $x$ một song ánh, ghép lại thành một song ánh $f \colon A \to B$ với $q \circ f = p$.
3. Theo phần 2, một lớp được xác định bởi kích thước $(n_0, n_1)$ của hai thớ, với $n_0 + n_1 \le 3$. Có $1 + 2 + 3 + 4 = 10$ cặp như vậy.
:::

::: solution exr:cat-linderholm
1. $K = A_3$ có hai lớp kề $K$ và $(1\,2)K$, nên $X = \{K, (1\,2)K, \infty\}$. Với $h = (1\,2)$, $g_1(h)$ đổi chỗ $K$ và $(1\,2)K$ và giữ cố định $\infty$. Gọi $\sigma$ là phép đổi chỗ $K$ và $\infty$; khi đó $g_2(h) = \sigma g_1(h) \sigma^{-1}$ đổi chỗ $\infty$ và $(1\,2)K$ và giữ cố định $K$. Với $k \in A_3$, $g_1(k)$ giữ cố định cả ba điểm, vì $A_3$ chuẩn tắc, và $g_2(k)$ cũng vậy.
2. Trong $\mathsf{Ab}$ mọi nhóm con $K$ đều chuẩn tắc, nên $H/K$ là một nhóm, và ánh xạ thương $q$ cùng ánh xạ không $0 \colon H \to H/K$ đều triệt tiêu trên $K = f(G)$. Vậy $q \circ f = 0 \circ f$. Nếu $f$ là một toàn cấu thì $q = 0$, nên $H/K = 0$ và $K = H$. Trong $\mathsf{Grp}$ ảnh của $f$ không nhất thiết chuẩn tắc, và khi đó $H/K$ không phải là một nhóm. Nhóm hoán vị của $X$ thay cho nó.
3. Nếu $H$ hữu hạn thì $X$ hữu hạn, nên $\operatorname{Sym}(X)$ là một nhóm hữu hạn. Do đó hai cấu xạ $g_1$ và $g_2$ nằm trong phạm trù con các nhóm hữu hạn, và chứng minh vẫn đúng trong phạm trù con đó.
:::

::: solution exr:cat-freyd-outline
1. Gửi mỗi tập có cấu trúc đến tập nền của nó và mỗi cấu xạ đến ánh xạ nền của nó. Các cấu xạ khác nhau có cùng hai đầu là các ánh xạ khác nhau.
2. Cho $\mathcal{C}$ là một phạm trù nhỏ. Gửi $X$ đến tập $U(X)$ gồm mọi cấu xạ có đích $X$, và gửi $f \colon X \to Y$ đến hàm $U(X) \to U(Y)$, $a \mapsto f \circ a$. Theo các tiên đề, phép gán này tôn trọng phép hợp thành và các cấu xạ đồng nhất. Nếu $f \neq f'$ thì $f \circ 1_X \neq f' \circ 1_X$, nên hai hàm khác nhau tại $1_X$.
3. Với một cấu xạ $f \colon X \to Y$, ta gọi lớp các cặp $a, b \colon W \to X$ với $f \circ a = f \circ b$ là *hạt nhân suy rộng* của $f$. Trong một phạm trù cụ thể, lớp này được xác định bởi quan hệ tương đương “có cùng ảnh qua $f$” trên tập mà $X$ được gửi đến. Vậy các hạt nhân suy rộng của các cấu xạ đi ra từ $X$ tạo thành một tập. Freyd dựng một vật $X$ của $\mathsf{hTop}_*$ sao cho các cấu xạ đi ra từ $X$ có một lớp thực sự các hạt nhân suy rộng khác nhau. Vậy không tồn tại hàm tử trung thành nào đến $\mathsf{Set}$. Phần 2 cho thấy vì sao kích thước là điểm mấu chốt: lập luận phải dùng việc $\mathsf{hTop}_*$ là phạm trù lớn.
:::
