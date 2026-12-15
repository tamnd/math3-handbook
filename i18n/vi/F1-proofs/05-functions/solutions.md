---
title: Lời giải
source: content/F1-proofs/05-functions/solutions.md
source_hash: "0c40b192"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fun-rules
1. Có: các giá trị $1, 0, 1$ nằm trong $\{0, 1\}$. Không: giá trị tại 2 là $3$, không nằm trong tập đích $\{0, 1, 2\}$.
2. Chỉ có $\{(1, a), (2, a)\}$. Tập thứ hai có hai cặp bắt đầu bằng 1 và không có cặp nào bắt đầu bằng 2. Tập thứ ba không có cặp nào bắt đầu bằng 2.
3. $(-\infty, 3]$. Mỗi giá trị $3 - x^2$ đều không vượt quá 3. Ngược lại, với $y \leq 3$, số $x = \sqrt{3 - y}$ cho $h(x) = y$.
:::

::: answer chk:fun-images
1. $f(\{1, 2\}) = \{a, b\}$, $f^{-1}(\{a\}) = \{1, 3, 4\}$, $f^{-1}(\{c\}) = \varnothing$ và $f^{-1}(\{b, c\}) = \{2\}$.
2. $g([0, 1]) = [1, 3]$. Còn $0 \leq 2x + 1 \leq 1$ đúng khi và chỉ khi $-\tfrac12 \leq x \leq 0$, nên $g^{-1}([0, 1]) = [-\tfrac12, 0]$.
3. Theo định nghĩa, $f^{-1}(B) \subseteq A$. Ngược lại, với $a \in A$, giá trị $f(a)$ nằm trong $B$, nên $a \in f^{-1}(B)$.
:::

::: answer chk:fun-composition
1. $(g \circ f)(2) = g(r) = x$ và $(g \circ f)(3) = g(r) = x$. Phần tử 1 được biến thành $y$, vì $g(f(1)) = g(p) = y$.
2. $(g \circ f)(x) = 2x + 6$, $(f \circ g)(x) = 2x + 3$ và $(f \circ f)(x) = x + 6$.
3. Chẳng hạn $f(x) = x + 1$ và $g(x) = x + 2$: cả hai hàm hợp đều là $x + 3$. Một câu trả lời khác là $f(x) = 2x$ và $g(x) = 3x$.
:::

::: answer chk:fun-inj-surj
1. Cả hai. Nếu $x^3 = x'^3$, thì $x$ và $x'$ đều là căn bậc ba thực của cùng một số, nên $x = x'$. Với $y \in \mathbb{R}$, căn bậc ba $x = \sqrt[3]{y}$ cho $x^3 = y$.
2. Là đơn ánh, vì $n + 1 = n' + 1$ cho $n = n'$. Không là toàn ánh, vì $n + 1 \geq 1$, nên $0$ không phải là một giá trị.
3. Không có đơn ánh nào, vì hai trong ba phần tử phải có chung một giá trị. Một toàn ánh là $1 \mapsto a$, $2 \mapsto b$, $3 \mapsto b$.
:::

::: answer chk:fun-inverses
1. Giải $y = 5 - 2x$ ta được $f^{-1}(y) = \tfrac{5 - y}{2}$. Kiểm tra: $f^{-1}(f(x)) = \tfrac{5 - (5 - 2x)}{2} = x$ và $f(f^{-1}(y)) = 5 - (5 - y) = y$.
2. Một nghịch đảo trái $g$ phải có $g(c) = 1$ và $g(a) = 2$, còn $g(b)$ có thể là 1 hoặc 2. Điều này cho hai nghịch đảo trái. Theo @prop:left-inverse-injective, một nghịch đảo phải sẽ làm cho $f$ là toàn ánh, nhưng $b$ không phải là một giá trị của $f$.
3. $(f^{-1} \circ f)(7) = 7$. Ngoài ra $f^{-1}(f^{-1}(f(f(7)))) = f^{-1}(f(7)) = 7$.
:::

::: answer chk:fun-sequences
1. $0, 0, 2, 6, 12$. Không là đơn ánh, vì $c_0 = c_1 = 0$.
2. Có $3^2 = 9$ hàm, trong đó $3 \cdot 2 = 6$ hàm là đơn ánh. Không hàm nào là toàn ánh, vì hai giá trị không thể phủ hết ba phần tử.
3. $\{2, 3\}$.
:::

::: answer chk:fun-lean
1. Kiểu là `ℕ → ℕ`, và lệnh in ra `5`.
2. `Function.Injective (fun n : ℕ => n + 1)`.
3. Mục tiêu `f a = f b`.
:::

## Bài tập

::: solution exr:fun-which-functions
1. Không. Tại $x = 0$, giá trị là $-1 \notin \mathbb{N}$.
2. Có. Mỗi số nguyên có một giá trị tuyệt đối, và nó nằm trong $\mathbb{N}$.
3. Không. Quy tắc không cho giá trị nào tại $x = 2$ và tại $x = -2$.
4. Không. Một người không có anh chị em ruột thì không nhận giá trị nào, và một người có hai anh chị em ruột thì nhận hai giá trị.
5. Có. Mỗi tập con khác rỗng của $\{1, 2, 3\}$ có đúng một phần tử nhỏ nhất.
6. Không. Phần tử 4 không là thành phần thứ nhất của cặp nào. Tập này là đồ thị của một hàm từ $\{1, 2, 3\}$ tới $\{a, b\}$.
:::

::: solution exr:fun-image-preimage-compute
1. $f(\{1, 3\}) = \{q\}$, $f(\{1, 2, 3\}) = \{q, s\}$, và tập giá trị là $\{p, q, s\}$. $f^{-1}(\{q\}) = \{1, 3\}$, $f^{-1}(\{r\}) = \varnothing$ và $f^{-1}(\{p, s\}) = \{2, 4, 5\}$.
2. Viết $g(x) = (x - 1)^2 - 1$. Trên $[0, 3]$, giá trị nhỏ nhất là $g(1) = -1$ và giá trị lớn nhất là $g(3) = 3$, nên $g([0, 3]) = [-1, 3]$. Phương trình $x^2 - 2x - 3 = (x - 3)(x + 1) = 0$ cho $g^{-1}(\{3\}) = \{-1, 3\}$. Điều kiện $-1 \leq (x - 1)^2 - 1 \leq 0$ nghĩa là $(x - 1)^2 \leq 1$, nên $g^{-1}([-1, 0]) = [0, 2]$. Cuối cùng, $g(x) \geq -1$ với mọi $x$, nên $g^{-1}((-\infty, -2)) = \varnothing$.
3. $h(\{-2, -1, 0, 1, 2\}) = \{0, 1, 4\}$. Các số chính phương trong $\{0, 1, 2, 3, 4\}$ là $0$, $1$ và $4$, nên $h^{-1}(\{0, 1, 2, 3, 4\}) = \{-2, -1, 0, 1, 2\}$.
:::

::: solution exr:fun-compose-compute
1. $(g \circ f)(x) = 3x^2 + 1$, $(f \circ g)(x) = (3x - 2)^2 + 1 = 9x^2 - 12x + 5$, $(f \circ f)(x) = (x^2 + 1)^2 + 1 = x^4 + 2x^2 + 2$ và $(g \circ g)(x) = 9x - 8$. Tại $x = 2$, các giá trị là $13$, $17$, $26$ và $10$.
2. $u \circ u$ đưa $1 \mapsto 3$, $2 \mapsto 1$, $3 \mapsto 2$. Khi đó $u \circ u \circ u$ đưa mỗi phần tử về chính nó, nên nó là $\operatorname{id}_{\{1, 2, 3\}}$.
3. Đặt $a(x) = x - 1$ trên $\mathbb{R}$, $b(y) = y^2 + 4$ từ $\mathbb{R}$ tới $(0, \infty)$ và $c(z) = \tfrac1z$ từ $(0, \infty)$ tới $\mathbb{R}$. Khi đó $F = c \circ b \circ a$.
:::

::: solution exr:fun-decide-injective
1. Song ánh. Nếu $5 - 4x = 5 - 4x'$, thì $x = x'$. Với $y \in \mathbb{R}$, số $x = \tfrac{5 - y}{4}$ cho $f(x) = y$.
2. Song ánh. Nếu $n + 7 = n' + 7$, thì $n = n'$, và $g(m - 7) = m$ với mỗi $m \in \mathbb{Z}$.
3. Là đơn ánh, vì $3n = 3n'$ cho $n = n'$. Không là toàn ánh: $3n = 1$ không có nghiệm trong $\mathbb{N}$.
4. Không là đơn ánh, cũng không là toàn ánh. $k(0) = k(-4) = 0$. Vì $k(x) = (x + 2)^2 - 4 \geq -4$, số $-5$ không phải là một giá trị.
5. Là toàn ánh, vì $m(y) = y$ với $y \in [0, 1)$. Không là đơn ánh, vì $m(0) = m(1) = 0$.
6. Là toàn ánh, vì $s(n, 0) = n$. Không là đơn ánh, vì $s(0, 1) = s(1, 0) = 1$.
:::

::: solution exr:fun-count-maps
1. Tám danh sách $aaa$, $aab$, $aba$, $abb$, $baa$, $bab$, $bba$ và $bbb$, đúng như @prop:fun-count-functions dự đoán: $2^3 = 8$.
2. Tất cả trừ $aaa$ và $bbb$, nên có sáu toàn ánh. Không hàm nào là đơn ánh, vì ba phần tử không thể có ba giá trị khác nhau trong một tập hai phần tử.
3. Có $3^2 = 9$ hàm, và $3 \cdot 2 = 6$ hàm trong số đó là đơn ánh.
4. $4 \cdot 3 \cdot 2 \cdot 1 = 24$. Mỗi đơn ánh từ một tập bốn phần tử vào chính nó là một song ánh.
:::

::: solution exr:fun-image-intersection
1. Với $b \in B$: $b \in f(S \cup S')$ nghĩa là $b = f(s)$ với một $s$ nào đó nằm trong $S$ hoặc trong $S'$. Điều này nghĩa là $b = f(s)$ với một $s \in S$ nào đó, hoặc $b = f(s)$ với một $s \in S'$ nào đó, tức là $b \in f(S) \cup f(S')$.
2. Lấy $b \in f(S \cap S')$, vậy $b = f(s)$ với $s \in S$ và $s \in S'$. Khi đó $b \in f(S)$ và $b \in f(S')$.
3. Cho $f$ là đơn ánh, và lấy $b \in f(S) \cap f(S')$. Khi đó $b = f(s) = f(s')$ với $s \in S$ và $s' \in S'$. Tính đơn ánh cho $s = s'$, nên $s \in S \cap S'$ và $b \in f(S \cap S')$. Cùng với phần 2, hai tập bằng nhau. Ngược lại, giả sử đẳng thức đúng với mọi tập con, và cho $f(a) = f(a')$. Lấy $S = \{a\}$ và $S' = \{a'\}$. Khi đó $f(S) \cap f(S') = \{f(a)\}$ khác rỗng, nên $f(S \cap S')$ khác rỗng, nên $S \cap S' \neq \varnothing$. Do đó $a = a'$.
:::

::: solution exr:fun-preimage-operations
Với $a \in A$: $a \in f^{-1}(\bigcup_{i} T_i)$ nghĩa là $f(a) \in T_i$ với một $i$ nào đó, tức là $a \in f^{-1}(T_i)$ với một $i$ nào đó, tức là $a \in \bigcup_{i} f^{-1}(T_i)$. Với phép giao, lập luận y như vậy, với “với mọi $i$” thay cho “với một $i$ nào đó”. Với hiệu, $a \in f^{-1}(T \setminus U)$ nghĩa là $f(a) \in T$ và $f(a) \notin U$, tức là $a \in f^{-1}(T)$ và $a \notin f^{-1}(U)$. Về ví dụ, cho $f(x) = x^2$ trên $\mathbb{R}$, $S = \{-1, 1\}$ và $S' = \{1\}$. Khi đó $f(S \setminus S') = f(\{-1\}) = \{1\}$, nhưng $f(S) \setminus f(S') = \{1\} \setminus \{1\} = \varnothing$.
:::

::: solution exr:fun-prove-bijective
1. Nếu $\tfrac{x + 1}{x - 1} = 1$, thì $x + 1 = x - 1$, nên $1 = -1$, điều này sai. Vậy $f(x) \in A$ với mỗi $x \in A$.
2. Nhân cả tử và mẫu với $x - 1$:
$$ f(f(x)) = \frac{\frac{x + 1}{x - 1} + 1}{\frac{x + 1}{x - 1} - 1} = \frac{(x + 1) + (x - 1)}{(x + 1) - (x - 1)} = \frac{2x}{2} = x . $$
3. Phần 2 nói rằng $f \circ f = \operatorname{id}_A$. Vậy $f$ là một hàm ngược của chính nó, và theo @thm:bijective-iff-inverse, $f$ là một song ánh, với $f^{-1} = f$.
:::

::: solution exr:fun-image-preimage-equal
1. Cho $f$ là toàn ánh và $T \subseteq B$. Theo @prop:fun-image-preimage, $f(f^{-1}(T)) \subseteq T$. Ngược lại, lấy $b \in T$. Khi đó $b = f(a)$ với một $a \in A$ nào đó, và $f(a) \in T$ cho $a \in f^{-1}(T)$, nên $b \in f(f^{-1}(T))$. Nếu đẳng thức đúng với mọi $T$, lấy $T = B$: khi đó $B = f(f^{-1}(B)) = f(A)$, nên $f$ là toàn ánh.
2. Cho $f$ là đơn ánh và $S \subseteq A$. Theo @prop:fun-image-preimage, $S \subseteq f^{-1}(f(S))$. Ngược lại, lấy $a \in f^{-1}(f(S))$. Khi đó $f(a) \in f(S)$, nên $f(a) = f(s)$ với một $s \in S$ nào đó, và tính đơn ánh cho $a = s \in S$. Nếu đẳng thức đúng với mọi $S$, cho $f(a) = f(a')$ và lấy $S = \{a\}$. Khi đó $a' \in f^{-1}(f(\{a\})) = \{a\}$, nên $a' = a$.
:::

::: solution exr:fun-lean-surjective-comp
```lean
example {α β γ : Type} (f : α → β) (g : β → γ)
    (hf : Function.Surjective f) (hg : Function.Surjective g) :
    Function.Surjective (g ∘ f) := by
  intro c
  obtain ⟨b, hb⟩ := hg c
  obtain ⟨a, ha⟩ := hf b
  exact ⟨a, by rw [Function.comp_apply, ha, hb]⟩
```

Lệnh `obtain` thứ hai cho $a$ với $f(a) = b$. Dòng cuối đưa ra $a$ và chứng minh $(g \circ f)(a) = c$: nó viết lại $(g \circ f)(a)$ thành $g(f(a))$, rồi $f(a)$ thành $b$, rồi $g(b)$ thành $c$. Đó là các bước của chứng minh @prop:comp-surjective. Phiên bản của Mathlib là `hg.comp hf`, với bổ đề `Function.Surjective.comp`.
:::

::: hint exr:fun-right-inverse-choice
1. Mỗi tập $f^{-1}(\{b\})$ khác rỗng vì $f$ là toàn ánh. Một hàm chọn chọn ra $h(b) \in f^{-1}(\{b\})$, nghĩa là $f(h(b)) = b$.
2. Nếu $h$ là một nghịch đảo phải của $f$, thì $f$ là một nghịch đảo trái của $h$. Hãy dùng @prop:left-inverse-injective.
3. $h(a)$ là 1 hoặc 2, và $h(b)$ là 3 hoặc 4: có bốn nghịch đảo phải.
4. Lấy $h(y) = \sqrt{y}$. Một công thức thực hiện mọi lần chọn cùng một lúc.
:::

::: hint exr:fun-comp-injective-converse
1. Nếu $f(a) = f(a')$, hãy áp dụng $g$ cho cả hai vế.
2. Mỗi $c \in C$ bằng $g(f(a))$ với một $a$ nào đó, nên nó là một giá trị của $g$.
3. Lấy $A = C = \{1\}$, $B = \{1, 2\}$, $f(1) = 1$, và $g(1) = g(2) = 1$.
4. Cho $g(b) = g(b')$, và viết $b = f(a)$ và $b' = f(a')$, vì $f$ là toàn ánh. Khi đó $(g \circ f)(a) = (g \circ f)(a')$.
:::

::: hint exr:fun-cancel
1. Một chiều dùng @prop:fun-equal-functions: so sánh $u(x)$ và $v(x)$ với mỗi $x$. Với chiều kia, lấy một tập một phần tử $X = \{0\}$, và đặt $u(0) = a$, $v(0) = a'$ cho hai phần tử với $f(a) = f(a')$.
2. Với chiều khó, lấy $Y = \{0, 1\}$. Đặt $u(b) = 1$ khi $b$ nằm trong tập giá trị $f(A)$ và $u(b) = 0$ trong trường hợp còn lại, và đặt $v(b) = 1$ với mọi $b$. Khi đó $u \circ f = v \circ f$.
:::

::: hint exr:fun-finite-inj-surj
1. Nếu $f$ là đơn ánh, thì $f(A)$ là một tập con của $A$ có số phần tử bằng số phần tử của $A$. Nếu $f$ không là đơn ánh, thì có hai phần tử chung một giá trị, và $f(A)$ có ít phần tử hơn $A$.
2. Hãy thử $n \mapsto n + 1$ và $n \mapsto \lfloor n/2 \rfloor$.
3. Theo phần 1, hàm $f$ là một song ánh, và các hàm hợp của nó cũng vậy. Chỉ có hữu hạn song ánh của $A$, nên có hai hàm hợp $f^{i}$ và $f^{j}$ với $i < j$ bằng nhau. Hợp cả hai vế $i$ lần với $f^{-1}$.
:::

::: hint exr:fun-lean-left-inverse
Sau `intro a b hab`, dòng `rw [← h a, ← h b, hab]` biến mục tiêu $a = b$ thành $g(f(a)) = g(f(b))$ rồi thành $g(f(b)) = g(f(b))$, và Lean tự khép lại mục tiêu này. Chứng minh một dòng là `h.injective`, với bổ đề `Function.LeftInverse.injective`.
:::

::: hint exr:fun-imo-1987
1. $f(f(f(n)))$ vừa bằng $f(n + 1987)$ vừa bằng $f(n) + 1987$.
2. Theo phần 1, $f(n + 1987k) = f(n) + 1987k$ với mỗi $k \in \mathbb{N}$.
3. $r(r(k))$ là số dư của $f(f(k)) = k + 1987$, tức là $k$. Các phần tử $k$ với $r(k) \neq k$ đi theo từng cặp $\{k, r(k)\}$, nên số các phần tử đó là chẵn. Vì 1987 lẻ, có ít nhất một $k$ với $r(k) = k$.
4. Khi đó $f(k) = k + 1987t$ với một $t \in \mathbb{N}$ nào đó, vì $f(k) \geq 0$ và $k < 1987$. Tính $f(f(k))$ bằng phần 2 rồi so sánh với $k + 1987$: bạn được $2t = 1$.
5. Đúng các số $m$ chẵn. Với $m = 2j$, lấy $f(n) = n + j$. Với $m$ lẻ, chứng minh trên vẫn dùng được.
:::
