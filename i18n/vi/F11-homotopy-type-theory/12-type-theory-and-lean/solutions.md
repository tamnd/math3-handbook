---
title: "Lời giải"
source: content/F11-homotopy-type-theory/12-type-theory-and-lean/solutions.md
source_hash: "b1235cf2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hlea-opening

1. Không có gì mới: vòng duy nhất là `rfl`, nên phát biểu đúng. Nó nói một điều mới về các kiểu mà ở đó ta chờ đợi nhiều hơn một vòng.
2. Phần tử $(S^1, \mathrm{base}, \mathrm{loop})$. Theo @prop:hits-loop-nontrivial, vòng của nó không phải là $\mathrm{refl}$.
3. Động cơ phải là một họ trên mọi $z$ và mọi $q : a = z$. Với một đầu tự do $z$, đường $\mathrm{refl}_a$ không có kiểu $a = z$, nên $q = \mathrm{refl}_a$ không phải là một kiểu.
:::

::: answer chk:hlea-sets

1. `a = b` nằm trong `Prop`, và `Ident a b` nằm trong `Type u`.
2. Không. Chứng minh dùng hai nguyên lý quy nạp, các quy tắc tính toán của chúng và tính không phân biệt chứng minh. Đây là các quy tắc, và không có thương nào xuất hiện.
3. Phát biểu đúng và hữu ích. Với một vị từ `P`, nó nói rằng hai phần tử của `{x // P x}` bằng nhau khi và chỉ khi các giá trị của chúng bằng nhau. Các phần chứng minh không bao giờ quan trọng.
:::

::: answer chk:hlea-collapse

1. Nó có hai phần tử, theo phần 3 của @prop:hlea-suspension-collapse. Trong Chương 6, $\Sigma \mathbf{0} \simeq \mathbf{2}$ cũng có hai phần tử, vì không có kinh tuyến nào.
2. Trong phần 1, quy tắc cho đẳng thức của các thành phần thứ hai của $\Phi_C(\mathrm{id})$ và $\Phi_C(k)$. Trong phần 2, quy tắc cho $q = p$.
3. Có. Cả hai đều có đúng một phần tử, theo phần 2 của @prop:hlea-suspension-collapse.
:::

::: answer chk:hlea-transport

1. Đó là $e^{-1}(1_B)$, công thức của phần 1 cho phép toán $0$ ngôi.
2. Phép toán mới là $\neg(\neg x \ \mathrm{or}\ \neg y)$, và đây là $x \ \mathrm{and}\ y$.
3. Phát biểu $0 \ne 1$ không phải là một phương trình, và phần 2 chỉ bao quát các phương trình. Dù vậy, phát biểu này vẫn được chuyển: các hằng mới là $e^{-1}(0)$ và $e^{-1}(1)$, và chúng khác nhau vì $e^{-1}$ là đơn ánh.
:::

::: answer chk:hlea-groupoids

1. Đó là mặt $x_0$, tức là một vật $X$ tại vị trí của đỉnh $1$. Các phần lấp đầy là mọi mũi tên của $\mathcal{G}$ kết thúc tại $X$.
2. Có $3^4 = 81$ đơn hình, và $2^4 = 16$ trong số đó là không suy biến.
3. Bước trong chiều 2 với $k = 0$ và $k = 2$. Cho $f : 0 \to 1$ là mũi tên đó. Sừng $\Lambda^2_0$ với $f_{01} = f$ và $f_{02} = \mathrm{id}$ đòi một mũi tên $1 \to 0$, và không có mũi tên nào như vậy.
:::

::: answer chk:hlea-classical

1. Trong quan điểm giải tích, đó là một ánh xạ liên tục từ $[0, 1]$. Trong quan điểm tổng hợp, đó là một phần tử của một kiểu đồng nhất.
2. Các vòng ở đó là các ánh xạ liên tục, chứ không phải các chứng minh của một đẳng thức `Eq`. Chúng là dữ liệu trong một tập hợp, và một tập dữ liệu có thể có nhiều phần tử.
3. Định lý Eckmann và Hilton, @thm:pths-eckmann-hilton.
:::

::: answer chk:hlea-checker

1. Các hạng thức λ và các cặp.
2. Phép nối là quy nạp theo đường thứ hai. Ở đây đường này là $\mathrm{refl}$, nên $p \bullet \mathrm{refl}$ tính ra $p$, và hai vế là cùng một giá trị.
3. Thêm một dòng trả về `true` khi hai giá trị là các chứng minh của cùng một đẳng thức. Để làm việc này, `Same` phải biết kiểu của các giá trị, thông tin mà hiện nay nó không nhận được. Hạng thức `K` vẫn thất bại, vì động cơ của nó không phải là một kiểu. Nhưng khi đó khẳng định $p = \mathrm{refl}_a$ của nó có chứng minh `refl p`.
:::

::: answer chk:hlea-known

1. Hàm `Ident.ofEq` vẫn tồn tại trong Lean 4. Một chứng minh dùng nó làm cho mọi phần tử của `Ident a b` bằng nhau, và điều này mâu thuẫn với tính đơn trị.
2. Cột thứ nhất chứa @thm:hits-circle-suspension. Cột thứ ba chứa @prop:hits-loop-nontrivial.
3. Có, vì Lean có các quy tắc mà các chứng minh này dùng, với `Eq` ở vị trí của kiểu đồng nhất. Đường tròn và phép treo trở thành các kiểu của @sec:hlea-collapse. Với định lý Hedberg, kết luận đúng với mọi kiểu, nên định lý đúng và không nói gì mới.
:::

## Bài tập

::: solution exr:hlea-two-proofs
Trong các dòng 1 và 2, kiểu là một mệnh đề, nên `rfl` được chấp nhận. Trong dòng 3, khẳng định sai, nên `rfl` cũng bị từ chối: các phần tử có các giá trị $1$ và $2$ là khác nhau. Trong dòng 4, khẳng định đúng theo @prop:hlea-own-identity, nhưng Lean từ chối `rfl`. Kiểu `Ident a b` nằm trong `Type u`, và hai biến của kiểu này là hai dạng chuẩn tắc khác nhau. Chứng minh cần nguyên lý quy nạp.
:::

::: solution exr:hlea-true-in-lean
1. Đúng và hữu ích. Phát biểu nói rằng có đúng một $x$ thỏa mãn $a = x$.
2. Sai. `Type` là một kiểu của `Type 1`, nên nó là một tập hợp theo @prop:hlea-sets.
3. Đúng vì một lý do tầm thường. Phép $1$-chặt cụt được đọc là chính kiểu đó, nên phát biểu nói rằng $S^2$ có đúng một phần tử. Ở đây $S^2$ là `Susp (Susp Bool)`. Theo phần 2 của @prop:hlea-suspension-collapse, `Susp Bool` có một phần tử, và `Susp (Susp Bool)` cũng vậy.
4. Đúng và hữu ích. Một ánh xạ $f : A \to B$ là toàn ánh từ $A$ lên kiểu con các giá trị, theo sau bởi phép bao hàm.
:::

::: solution exr:hlea-count-simplices
Theo phần 2 của @lem:hlea-nerve-edges, một đơn hình là một chuỗi $n$ mũi tên. Trong cả hai phạm trù, giữa hai vật có nhiều nhất một mũi tên, nên một chuỗi được xác định bởi các vật $X_0, \ldots, X_n$ của nó.

Trong $\mathcal{C}$, chuỗi có thể đi từ $0$ tới $1$ và không bao giờ quay lại. Vậy chuỗi được cho bởi số các vật $0$ trong nó, là một trong các số $0, 1, \ldots, n + 1$, và có $n + 2$ đơn hình. Các đơn hình không suy biến là hai vật trong chiều 0 và mũi tên $0 \to 1$ trong chiều 1. Một chuỗi có hai mũi tên trở lên chứa một mũi tên đồng nhất.

Trong $\mathcal{E}$, mọi danh sách các vật đều xuất hiện, nên có $2^{n+1}$ đơn hình. Một chuỗi không có mũi tên đồng nhất nào phải đổi vật ở mỗi bước. Vậy trong mỗi chiều có hai đơn hình không suy biến, một cho mỗi điểm xuất phát.
:::

::: solution exr:hlea-nondegenerate
Cho $g$ là đơn hình chiều 1 với mũi tên $g$. Khi đó $s_0(g)$ lặp lại đỉnh thứ nhất, nên $s_0(g) = (0, g)$. Còn $s_1(g)$ lặp lại đỉnh thứ hai, nên $s_1(g) = (g, 0)$. Do đó $(0, 1) = s_0(1)$, $(1, 0) = s_1(1)$ và $(0, 0) = s_0(0) = s_1(0)$. Đơn hình $(1, 1)$ không có dạng này.
:::

::: solution exr:hlea-existence-part
Cho $(b, p)$ là một cặp với $p : b = b$. Ánh xạ hằng có giá trị $b$ được gửi tới $(b, q)$ với một $q : b = b$ nào đó, và $q = p$ theo @prop:hlea-sets. Vậy $\Phi_B$ là toàn ánh.

Cho $b_0 \ne b_1$ trong $B$, và cho $\Phi_B$ là đơn ánh. Định nghĩa $f : C \to B$ bởi $f(y) := b_1$ nếu $y = \mathrm{base}$ và $f(y) := b_0$ trong trường hợp ngược lại. Việc này dùng luật bài trung cho $y = \mathrm{base}$. Cho $g$ là ánh xạ hằng có giá trị $b_1$. Khi đó $f(\mathrm{base}) = b_1 = g(\mathrm{base})$. Các thành phần thứ hai của $\Phi_B(f)$ và $\Phi_B(g)$ bằng nhau theo @prop:hlea-sets. Vậy $f = g$. Với mỗi $x : C$, ta được $f(x) = b_1 \ne b_0$, và do đó $x = \mathrm{base}$.
:::

::: solution exr:hlea-set-pushout
Cho $t : P \to D$. Theo `Quot.sound`, ta có $[\mathrm{inl}](f(a)) = [\mathrm{inr}](g(a))$ với mỗi $a$. Áp dụng $t$: cặp của $t$ thỏa mãn $h \circ f = k \circ g$.

Cho $(h, k)$ là một cặp với $h \circ f = k \circ g$. Ánh xạ trên $B + C$ bằng $h$ trên $B$ và bằng $k$ trên $C$ tôn trọng quan hệ, vì quan hệ chỉ cho $\mathrm{inl}(f(a))$ quan hệ với $\mathrm{inr}(g(a))$. Vậy `Quot.lift` cho $t : P \to D$ với $t \circ [\mathrm{inl}] = h$ và $t \circ [\mathrm{inr}] = k$. Điều này chứng minh rằng ánh xạ là toàn ánh.

Cho $t$ và $t'$ có cùng một cặp. Theo `Quot.ind`, mỗi phần tử của $P$ là lớp của một $\mathrm{inl}(b)$ hoặc một $\mathrm{inr}(c)$ nào đó. Trên cả hai loại, $t$ và $t'$ bằng nhau, nên $t = t'$ theo tính ngoại diên của hàm. Điều này chứng minh rằng ánh xạ là đơn ánh.
:::

::: solution exr:hlea-set-join
Cho $x_0 : X$ và $y_0 : Y$. Trong $P$, lớp của $\mathrm{inl}(x)$ bằng lớp của $\mathrm{inr}(y)$ với mọi $x$ và $y$, nhờ phần tử $(x, y)$ của tích. Vậy mỗi lớp bằng lớp của $\mathrm{inr}(y_0)$ hoặc lớp của $\mathrm{inl}(x_0)$, và hai lớp này bằng nhau. Do đó $P$ có một phần tử.

Nếu $X$ rỗng, thì $X \times Y$ rỗng và không có gì được dán. Vậy $P$ là tổng $X + Y$, tức là một bản sao của $Y$.

Phép nối $S^1 * S^1 \simeq S^3$ cũng liên thông, nhưng nó không co rút được, vì $\pi_3(S^3) \cong \mathbb{Z}$ (@thm:freu-spheres). Thương chỉ giữ lại việc mọi điểm đều được nối với nhau.
:::

::: solution exr:hlea-three-horns
Chứng minh của @thm:hlea-nerve-kan cho các mũi tên còn thiếu. Ta có $a^{-1} = a$ và $b^{-1} = (1\,3\,2)$.

1. $f_{02} = b a = (1\,3)$: trước hết $a$ rồi $b$ gửi $1$ tới $2$ rồi tới $3$, gửi $2$ tới $1$ rồi tới $2$, và gửi $3$ tới $3$ rồi tới $1$.
2. $f_{12} = b a^{-1} = (1\,3)$.
3. $f_{01} = b^{-1} a = (2\,3)$: nó gửi $1$ tới $2$ rồi tới $1$, và gửi $2$ tới $1$ rồi tới $3$.

Hai sừng đầu cho cùng một mũi tên vì $a$ là nghịch đảo của chính nó.
:::

::: solution exr:hlea-outer-horn
Cho $f : X \to Y$ là một mũi tên. Các mũi tên $f_{01} := f$ và $f_{02} := \mathrm{id}_X$ bắt đầu tại cùng một vật, nên chúng tạo thành một sừng $\Lambda^2_0$. Một phần lấp đầy có một mũi tên $h := f_{12} : Y \to X$ với $h \circ f = \mathrm{id}_X$. Vậy mỗi mũi tên có một nghịch đảo trái.

Áp dụng điều này cho cả $h$. Có $h' : X \to Y$ với $h' \circ h = \mathrm{id}_Y$, một nghịch đảo trái của nghịch đảo trái. Khi đó
$$ h' = h' \circ (h \circ f) = (h' \circ h) \circ f = f . $$
Vậy $f \circ h = h' \circ h = \mathrm{id}_Y$, và $h$ là một nghịch đảo hai phía của $f$.
:::

::: solution exr:hlea-eq-rec
1. Quy tắc đó là phép khử đơn tử. `Eq` có một hàm tạo, `Eq.refl`, và hàm tạo này không nhận đối số nào ngoài các tham số. Vậy điều kiện của @def:univ-subsingleton-elim đúng: mỗi đối số là một chứng minh hoặc một chỉ số. Vậy một chứng minh của `a = b` không che giấu gì, và nguyên lý quy nạp có thể có động cơ trong bất kỳ vũ trụ nào.
2. Cho $h_1$ chứng minh $0 < 1$ và cho $h_2$ chứng minh $0 < 2$. Cả $\langle 1, h_1 \rangle$ và $\langle 2, h_2 \rangle$ đều là chứng minh của `∃ n : ℕ, 0 < n`, nên chúng bằng nhau theo tính không phân biệt chứng minh. Áp dụng $w$: $1 = w(\langle 1, h_1 \rangle) = w(\langle 2, h_2 \rangle) = 2$, một mâu thuẫn. Nhân chứng $n$ là một đối số của hàm tạo không phải là chứng minh cũng không phải là chỉ số, nên quy tắc không áp dụng cho `∃`.
3. Hai chứng minh của `a = b` bằng nhau, nên `Ident.ofEq` phải gửi chúng tới các phần tử bằng nhau của `Ident a b`. Nó làm đúng như vậy: hai chứng minh $p$ và $q$ bằng nhau theo định nghĩa, nên `Ident.ofEq p` và `Ident.ofEq q` cũng bằng nhau theo định nghĩa. Không có thông tin nào về chứng minh thoát ra ngoài.
:::

::: solution exr:hlea-ring
Các giá trị đầu tiên là $e(0) = 0$, $e(1) = -1$, $e(2) = 1$, $e(3) = -2$ và $e(4) = 2$. Vậy phần tử không là $0$ và phần tử đơn vị là $e^{-1}(1) = 2$. Ta được $3 + 4 = e^{-1}(-2 + 2) = 0$ và $3 \cdot 4 = e^{-1}(-4) = 7$, vì $e(7) = -(3 + 1)$.

Với luật phân phối, ta có $e(x + y) = e(x) + e(y)$ và $e(x y) = e(x) e(y)$ theo các công thức. Do đó
$$ e(x (y + z)) = e(x) \bigl(e(y) + e(z)\bigr) = e(x) e(y) + e(x) e(z) = e(x y + x z) . $$
Bước thứ hai là luật đó trong $\mathbb{Z}$. Áp dụng $e^{-1}$.
:::

::: solution exr:hlea-checker-k
1. Hạng thức này được chấp nhận:

```text
λA a p. J(z q. Id (Σ(x : A). Id A a x) (z, q) (a, refl a),
          refl (a, refl a), p)
```

Động cơ là một kiểu với một $z$ tự do, vì $(z, q)$ là một phần tử của kiểu Σ. Khẳng định nói rằng các cặp bằng nhau. Một đường như vậy giữa các cặp có phần thứ nhất $r : a = a$, và phần thứ hai của nó là một đường nằm trên $r$ (@thm:pths-sigma-paths). Với $r$, có thể ta phải lấy chính vòng đó. Vậy ta không được một đường từ $p$ tới $\mathrm{refl}_a$ nằm trên $\mathrm{refl}_a$.

2. Hạng thức này được chấp nhận với kiểu `KType → Π(A : U). Π(x y : A). Π(p q : Id A x y). Id (Id A x y) p q`, trong đó kiểu của `K` được viết đầy đủ thay cho `KType`:

```text
λk A x y p q. J(z r. Π(s : Id A x z). Id (Id A x z) s r,
                λs. k A x s, q) p
```

Nó dùng quy nạp đường theo $q$. Động cơ nói rằng mỗi $s : x = z$ bằng $r$. Trong trường hợp $r = \mathrm{refl}_x$, đường $s$ là một vòng tại $x$, và `k` cho $s = \mathrm{refl}_x$.
:::

::: solution exr:hlea-lean-susp
```lean
theorem Susp.one {A : Type u} (a : A) (x : Susp A) : x = Susp.N := by
  induction x using Quot.ind with
  | _ b =>
    cases b with
    | false => rfl
    | true => exact (Quot.sound (.merid a)).symm
```

Lệnh hiện tiên đề `Quot.sound`. Chứng minh cần nó, vì nó dán hai cực với nhau. Đã kiểm tra với Lean 4.36.0 và Mathlib trên máy thử nghiệm của chúng tôi.
:::

::: solution exr:hlea-checker-circle
Có bốn dạng mới, và mỗi dạng cần một hoặc hai dòng. `Circle` có kiểu `U`, `base` có kiểu `Circle`, và `loop` có kiểu `Id Circle base base`. Với `rec(B, b, l, x)`, bộ kiểm tra đòi `B` là một kiểu, `b` có kiểu `B`, `l` có kiểu `Id B b b`, và `x` có kiểu `Circle`. Kết quả có kiểu `B`. Đối số chính là `x`, và `reduce` có thêm một trường hợp mới: tại `base`, giá trị là `b`.

Ta đã thực hiện thay đổi này trong một bản sao của gói. Ở đó `rec(Bool, true, refl true, base)` có dạng chuẩn tắc `true`. Quy tắc đường là kiểu sau, đặt sau `Π(B : U). Π(b : B). Π(l : Id B b b).`:

```text
Id (Id B b b) (ap Circle B (λx. rec(B, b, l, x)) base base loop) l
```

Hạng thức `refl l` bị từ chối. Thông báo cho thấy vế trái là

```text
J(z q. Id B b rec(B, b, l, z), refl b, loop)
```

Hàm `ap` là quy nạp đường theo đường của nó. Đường này là `loop`, không phải $\mathrm{refl}$, nên $\mathrm{J}$ bị kẹt. Bộ kiểm tra không có quy tắc nào cho $\mathrm{J}$ tại `loop`. Lý thuyết kiểu của cuốn sách này có quy tắc đường dưới dạng thêm một hằng, một đường chứ không phải một phán đoán. Để đi theo Chương 6, ta phải thêm một hằng như vậy, và cũng phải thêm một hàm khử cho các họ trên đường tròn. Hạng thức `refl loop` bị từ chối như một chứng minh của $\mathrm{loop} = \mathrm{refl}$, đúng như nó phải vậy. Điều này không chứng minh rằng hai đường đó khác nhau. Để chứng minh điều đó, ta cần tính đơn trị, mà bộ kiểm tra này không có.
:::

::: solution exr:hlea-segal
Một $2$-đơn hình $x$ có các cạnh $f_{01} = d_2(x)$, $f_{12} = d_0(x)$ và $f_{02} = d_1(x)$. Ta viết $x$ như tam giác của ba cạnh này. Một cạnh $f$ đi từ $d_1(f)$ tới $d_0(f)$.

*Hợp thành.* Cho $f : A \to B$ và $g : B \to C$. Điều kiện để cặp $x_2 := f$, $x_0 := g$ là một sừng $\Lambda^2_1$ là $d_0(f) = d_1(g)$, và cả hai vế đều là $B$. Cho $x$ là phần lấp đầy duy nhất của sừng đó, và đặt $g \circ f := d_1(x) : A \to C$. Vậy một tam giác với các cạnh $f_{01} = f$, $f_{12} = g$, $f_{02} = u$ tồn tại khi và chỉ khi $u = g \circ f$.

*Đơn vị.* Đặt $\mathrm{id}_A := s_0(A)$. Với $f : A \to B$, đơn hình $s_0(f)$ lặp lại đỉnh thứ nhất. Vậy nó là một tam giác với $f_{01} = \mathrm{id}_A$, $f_{12} = f$ và $f_{02} = f$, và do đó $f \circ \mathrm{id}_A = f$. Đơn hình $s_1(f)$ lặp lại đỉnh thứ hai. Nó có $f_{01} = f$, $f_{12} = \mathrm{id}_B$ và $f_{02} = f$, và do đó $\mathrm{id}_B \circ f = f$.

*Tính kết hợp.* Cho $f : A \to B$, $g : B \to C$ và $h : C \to D$. Lấy ba tam giác:

- $x_3$ trên các đỉnh $0, 1, 2$, với các cạnh $f$, $g$ và $g \circ f$;
- $x_0$ trên các đỉnh $1, 2, 3$, với các cạnh $g$, $h$ và $h \circ g$;
- $x_2$ trên các đỉnh $0, 1, 3$, với các cạnh $f$, $h \circ g$ và $(h \circ g) \circ f$.

Chúng trùng nhau trên các cạnh chung: $x_3$ và $x_0$ trên $g$, $x_3$ và $x_2$ trên $f$, và $x_0$ và $x_2$ trên $h \circ g$. Vậy chúng tạo thành một sừng $\Lambda^3_1$. Mặt $d_1(x)$ của một phần lấp đầy $x$ là một tam giác trên các đỉnh $0, 2, 3$. Các cạnh của nó là $g \circ f$ từ $x_3$, $h$ từ $x_0$ và $(h \circ g) \circ f$ từ $x_2$. Vậy $(h \circ g) \circ f = h \circ (g \circ f)$.

*Nghịch đảo.* Ta có một phạm trù, và một tam giác trong $X$ cũng chính là một phương trình $f_{02} = f_{12} \circ f_{01}$. Cho $f : A \to B$. Các mũi tên $f_{01} := f$ và $f_{02} := \mathrm{id}_A$ tạo thành một sừng $\Lambda^2_0$. Phần lấp đầy của nó cho $h : B \to A$ với $h \circ f = \mathrm{id}_A$. Vậy mỗi mũi tên có một nghịch đảo trái, và phần cuối lời giải của @exr:hlea-outer-horn cho thấy $h$ là một nghịch đảo hai phía. Trong các sừng chiều 3, ta chỉ dùng việc $\Lambda^3_1$ có một phần lấp đầy.
:::
