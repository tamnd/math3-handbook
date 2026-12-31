---
title: "Bài tập"
source: content/F11-homotopy-type-theory/12-type-theory-and-lean/exercises.md
source_hash: "b3c42158"
translator: agent
reviewed_by: ""
---

::: exercise exr:hlea-two-proofs {level=1}
Cho $p$ và $q$ là hai phần tử của kiểu ở mỗi dòng. Trong những trường hợp nào Lean chấp nhận `rfl` như một chứng minh của $p = q$? Trong những trường hợp nào $p = q$ thực sự đúng?

1. `a = b`, với `a b : α`
2. `∃ n : ℕ, 0 < n`
3. `{n : ℕ // 0 < n}`
4. `Ident a b`, với `a b : α`
:::

::: exercise exr:hlea-true-in-lean {level=1}
Hãy đọc bốn phát biểu này trong Lean, như trong @sec:hlea-sets. Mỗi phát biểu là sai, đúng vì một lý do tầm thường, hay đúng và hữu ích?

1. Với $a : A$, kiểu $\sum_{x : A} (a = x)$ là co rút được.
2. Vũ trụ không phải là một tập hợp.
3. Mặt cầu $S^2$ là $1$-liên thông.
4. Mỗi ánh xạ là một toàn ánh theo sau bởi một phép nhúng.
:::

::: exercise exr:hlea-count-simplices {level=1}
Cho $\mathcal{C}$ có hai vật $0$ và $1$, các mũi tên đồng nhất của chúng và thêm một mũi tên $0 \to 1$. Cho $\mathcal{E}$ có hai vật và đúng một mũi tên từ mỗi vật tới mỗi vật. Hãy đếm mọi $n$-đơn hình của $N(\mathcal{C})$ và của $N(\mathcal{E})$, và các đơn hình không suy biến.
:::

::: exercise exr:hlea-nondegenerate {level=1}
Viết một $2$-đơn hình của $N(\mathbb{Z}/2)$ dưới dạng cặp $(f_{01}, f_{12})$. Ba trong bốn đơn hình đó là suy biến. Hãy viết mỗi đơn hình suy biến đó dưới dạng $s_0(y)$ hoặc $s_1(y)$ theo mọi cách có thể.
:::

::: exercise exr:hlea-existence-part {level=2}
Cho $C$ là một kiểu của Lean với $\mathrm{base}$ và $\mathrm{loop}$, và cho $\Phi_B$ như trong @sec:hlea-collapse. Chứng minh rằng $\Phi_B$ là toàn ánh với mọi $B$, dù $C$ là gì. Sau đó cho $B$ là một kiểu có hai phần tử khác nhau, và cho $\Phi_B$ là đơn ánh. Chứng minh rằng $x = \mathrm{base}$ với mọi $x : C$. Bạn có thể dùng luật bài trung.
:::

::: exercise exr:hlea-set-pushout {level=2}
Trong Lean cho $f : A \to B$ và $g : A \to C$. Cho $P$ là thương của tổng $B + C$ theo quan hệ cho $\mathrm{inl}(f(a))$ quan hệ với $\mathrm{inr}(g(a))$ với mỗi $a : A$. Chứng minh rằng với mọi kiểu $D$, ánh xạ $t \mapsto (t \circ [\mathrm{inl}], t \circ [\mathrm{inr}])$ là một song ánh từ $P \to D$ tới tập các cặp $(h, k)$ với $h \circ f = k \circ g$. Ở đây $[\mathrm{inl}] : B \to P$ gửi $b$ tới lớp của $\mathrm{inl}(b)$, và $[\mathrm{inr}]$ được định nghĩa tương tự cho $C$.
:::

::: exercise exr:hlea-set-join {level=2}
Phép nối của hai kiểu là đối tích thớ của các phép chiếu $X \leftarrow X \times Y \to Y$. Lấy thương $P$ của @exr:hlea-set-pushout cho các ánh xạ này. $P$ có bao nhiêu phần tử nếu $X$ và $Y$ đều có ít nhất một phần tử? $P$ là gì nếu $X$ rỗng? Hãy so sánh với @cor:hits-join-circles.
:::

::: exercise exr:hlea-three-horns {level=2}
Trong $S_3$ cho $a := (1\,2)$ và $b := (1\,2\,3)$, trong đó $hg$ có nghĩa là “trước hết $g$, rồi $h$”. Hãy lấp đầy các sừng sau trong $N(S_3)$.

1. $\Lambda^2_1$ với $f_{01} = a$ và $f_{12} = b$
2. $\Lambda^2_0$ với $f_{01} = a$ và $f_{02} = b$
3. $\Lambda^2_2$ với $f_{02} = a$ và $f_{12} = b$

Vì sao hai sừng đầu có cùng một mũi tên mới?
:::

::: exercise exr:hlea-outer-horn {level=2}
Cho $\mathcal{C}$ là một phạm trù mà các vật của nó tạo thành một tập hợp. Giả sử mọi sừng $\Lambda^2_0$ trong $N(\mathcal{C})$ đều có một phần lấp đầy. Chứng minh rằng $\mathcal{C}$ là một grupoit.
:::

::: exercise exr:hlea-eq-rec {level=2}
Định nghĩa của `Ident.ofEq` nhận một chứng minh của một mệnh đề và trả về dữ liệu.

1. Quy tắc nào của F7 cho phép việc này với `Eq`, và nó cần tính chất nào của hàm tạo?
2. Lean từ chối một hàm từ `∃ n : ℕ, 0 < n` tới `ℕ` trả về nhân chứng $n$. Giả sử $w$ là một hàm như vậy, với $w(\langle n, h \rangle) = n$ với mọi $n$ và $h$. Hãy suy ra một mâu thuẫn.
3. Vì sao lập luận của phần 2 không cho mâu thuẫn nào với `Ident.ofEq`?
:::

::: exercise exr:hlea-ring {level=2}
Cho $e : \mathbb{N} \simeq \mathbb{Z}$ gửi $2k$ tới $k$ và $2k + 1$ tới $-(k + 1)$. Hãy mang vành $\mathbb{Z}$ sang $\mathbb{N}$ theo @prop:hlea-transport. Tìm phần tử không và phần tử đơn vị của vành mới, và tính $3 + 4$ và $3 \cdot 4$ trong vành đó. Sau đó chứng minh luật $x (y + z) = x y + x z$ của vành mới từ các công thức, không dùng phần 2 của mệnh đề.
:::

::: exercise exr:hlea-checker-k {level=2 compute=true}
Dùng bộ kiểm tra trong `examples/F11/checker`.

1. Hãy viết một hạng thức có kiểu `Π(A : U). Π(a : A). Π(p : Id A a a). Id (Σ(x : A). Id A a x) (a, p) (a, refl a)`, và cho bộ kiểm tra chấp nhận nó. Vì sao điều này không chứng minh $p = \mathrm{refl}_a$?
2. Viết `KType` cho kiểu của `K` trong tệp proofs.go. Hãy viết một hạng thức nhận một phần tử của `KType` và chứng minh $p = q$ với mọi $p, q : x = y$ trong mọi kiểu. Bước nào dùng quy nạp đường?
:::

::: exercise exr:hlea-lean-susp {level=2 lean=true}
Với các định nghĩa của @sec:hlea-collapse, hãy chứng minh phần 2 của @prop:hlea-suspension-collapse trong Lean. `#print axioms` hiện tiên đề nào?

```lean
theorem Susp.one {A : Type u} (a : A) (x : Susp A) : x = Susp.N := by
  sorry
```
:::

::: exercise exr:hlea-checker-circle {level=3 compute=true}
Hãy thêm một đường tròn vào một bản sao của bộ kiểm tra: một kiểu `Circle` trong `U` và các hằng `base` và `loop`. Thêm một hàm khử `rec(B, b, l, x)` cho một kiểu `B`, một phần tử `b`, một đường `l : Id B b b` và một phần tử `x` của đường tròn. Cho `rec` tính toán tại `base`. Ở mỗi chỗ, bộ kiểm tra phải đòi kiểu nào? Sau đó phát biểu quy tắc đường của @lem:hits-circle-rec cho `rec`, và thử chứng minh nó bằng `refl`. Hãy giải thích thông báo.
:::

::: exercise exr:hlea-segal {level=3}
Cho $X$ là một tập đơn hình trong đó mọi sừng $\Lambda^n_k$ với $n = 2$ hoặc $n = 3$ đều có đúng một phần lấp đầy. Chứng minh rằng $X_0$ là tập các vật và $X_1$ là tập các mũi tên của một grupoit, trong đó $f \in X_1$ đi từ $d_1(f)$ tới $d_0(f)$. Định nghĩa $g \circ f$ bằng một sừng $\Lambda^2_1$, chứng minh các luật đơn vị bằng $s_0(f)$ và $s_1(f)$, và chứng minh tính kết hợp bằng một sừng $\Lambda^3_1$.
:::

## Cùng trao đổi

- Một người bạn nói: “Lean chứng minh rằng lý thuyết kiểu đồng luân là sai.” Lean bác bỏ phát biểu nào, và về đẳng thức nào? Bạn sẽ trả lời ra sao?
- Trong Lean đẳng thức là một mệnh đề, còn trong cuốn sách này nó là một kiểu. Hãy nêu tên một chứng minh trở nên ngắn hơn trong Lean, và một định lý mà Lean mất đi.
- *Dạy lại cho người khác.* Hãy vẽ ba sừng của @fig:hlea-horn. Hãy để người nghe tìm mũi tên còn thiếu trong mỗi sừng, trước hết trong một nhóm rồi trong phạm trù có một mũi tên $0 \to 1$.
- Dự án: viết một hạng thức cho luật nghịch đảo $p \bullet p^{-1} = \mathrm{refl}$ và một hạng thức cho định lý Eckmann-Hilton, và cho bộ kiểm tra của @sec:hlea-checker chấp nhận cả hai.
