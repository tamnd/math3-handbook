---
title: Lời giải
source: content/F7-type-theory/01-untyped-lambda/solutions.md
source_hash: "393eaa3b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ulc-rules
1. Hàm là $\lambda x.\, 2x + 1$. Áp dụng cho $4$, nó là $(\lambda x.\, 2x + 1)\, 4$, và bước β cho $2 \cdot 4 + 1$, tức là $9$ khi đã làm xong phép tính số học.
2. $\lambda x.\, \lambda y.\, \lambda z.\, x + y z$.
3. Một bước cho $\lambda y.\, 5 - y$, hàm lấy $5$ trừ đi đối số của nó.
:::

::: answer chk:ulc-terms
1. $(\lambda x.(\lambda y.((x y) x)))$. Cây của nó có hai nút $\lambda$, hai nút áp dụng và ba lá, nên kích thước của nó là $7$.
2. $\{ y, z \}$. Biến $y$ đầu tiên là tự do; biến $y$ trong $\lambda y.y z$ là ràng buộc; $z$ là tự do; $x$ là ràng buộc.
3. Không: các biến tự do là $\{ y \}$ và $\{ x \}$, và các hạng thức tương đương α có cùng các biến tự do (@prop:ulc-alpha). Có: trong cả hai hạng thức, $\lambda$ bên trong ràng buộc biến cuối cùng, và cả hai đều được dịch thành $\lambda.\lambda.0$.
:::

::: answer chk:ulc-substitution
1. Điều kiện 5 được áp dụng, vì $z$ tự do trong $z w$. Biến đầu tiên trong $z', z'', \dots$ khác $x$ và không thuộc $\{ x, z, w \}$ là $z'$, nên kết quả là $\lambda z'.z w z'$.
2. $y(\lambda x.x)$. Biến $x$ đầu tiên là tự do và được thay thế. Biến thứ hai là ràng buộc, và điều kiện 3 dừng lại tại $\lambda x$.
3. Điều kiện 3, vì $x \notin \operatorname{FV}(y)$. Kết quả là $\lambda y.y$.
:::

::: answer chk:ulc-de-bruijn
1. $\lambda.\lambda.0\,1$ và $\lambda.\lambda.1\,(1\,0)$.
2. $\lambda x.\lambda y.y(x y)$.
3. Dưới $\lambda$ ngưỡng là $2$, nên $0$ và $1$ giữ nguyên còn $2$ trở thành $4$: kết quả là $\lambda.0\,1\,4$.
:::

::: answer chk:ulc-beta-eta
1. $(\lambda x.\lambda y.y x)\,a\,(\lambda z.z) \to_\beta (\lambda y.y a)(\lambda z.z) \to_\beta (\lambda z.z)a \to_\beta a$.
2. Có: nó là $\lambda x.M x$ với $M = \lambda y.y$ và $x \notin \operatorname{FV}(M)$, và contractum của nó là $\lambda y.y$. Bước β bên trong nó cho cùng hạng thức đó. Không: $\lambda x.f x x$ sẽ cần $M = f x$, và $x$ tự do trong $f x$.
3. Nó chuẩn hóa yếu, vì $K I \Omega \to_\beta (\lambda y.\lambda x.x)\,\Omega \to_\beta \lambda x.x$. Nó không chuẩn hóa mạnh, vì co $\Omega$ lại cho $K I \Omega$, mãi mãi.
:::

::: answer chk:ulc-confluence
1. Hạng thức có hai redex, gốc và $(\lambda z.z)w$. Các kết quả rút gọn song song của nó là chính hạng thức đó, $(\lambda x.y)w$, và $y$; co cả hai redex cũng cho $y$, vì bước ở gốc xóa đối số. Khai triển đầy đủ là $y[x := w] = y$.
2. Không. Hạng thức $\lambda x.f x$ có một bước η, tới $f$. Lấy bước này hai lần, dưới dạng $M \to_\eta N_1$ và $M \to_\eta N_2$ với $N_1 = N_2 = f$. Hạng thức $f$ không có bước nào, nên không có $P$ nào có $f \to_\eta P$.
3. Một hạng thức có thể không có dạng chuẩn tắc, như $\Omega$ cho thấy. Mệnh đề nói rằng số dạng chuẩn tắc là $0$ hoặc $1$.
:::

::: answer chk:ulc-strategies
1. $K I \Omega \to_\beta (\lambda y.\lambda x.x)\,\Omega \to_\beta \lambda x.x$ theo thứ tự chuẩn tắc. Thứ tự áp dụng cũng đi bước đầu tiên, vì $K I$ là redex trái nhất trong cùng, rồi co $\Omega$ về chính nó mãi mãi.
2. $(\lambda z.z)w((\lambda y.y)((\lambda z.z)w))$, rồi $w((\lambda y.y)((\lambda z.z)w))$, rồi $w((\lambda z.z)w)$, rồi $w w$.
3. Có: nó là một phép λ-trừu tượng hóa, dù nó có một redex bên trong. Không: $(\lambda y.y)(\lambda x.x)$ là một redex ở đầu, không phải một phép λ-trừu tượng hóa cũng không phải một biến áp dụng cho các hạng thức.
:::

## Bài tập

::: solution exr:ulc-free-variables
1. $\lambda x.((x y)(\lambda y.(y x)))$. Cả hai $x$ bị ràng buộc bởi $\lambda x$. Biến $y$ đầu tiên là tự do, và biến thứ hai bị ràng buộc bởi $\lambda y$. $\operatorname{FV} = \{ y \}$, và kích thước là $9$.
2. $((\lambda x.(x x))(\lambda y.(y z)))\,x$. Hai $x$ trong $\lambda x.x x$ là ràng buộc, $y$ là ràng buộc, còn $z$ và $x$ cuối cùng là tự do. $\operatorname{FV} = \{ x, z \}$, và kích thước là $11$.
3. $(x(\lambda x.(\lambda y.(x z))))\,y$. Biến $x$ đầu tiên là tự do, và biến thứ hai bị ràng buộc bởi $\lambda x$. $\lambda y$ không ràng buộc lần xuất hiện nào, $z$ là tự do, và $y$ cuối cùng là tự do, vì nó không nằm trong thân của $\lambda y$. $\operatorname{FV} = \{ x, y, z \}$, và kích thước là $9$.
4. $\lambda x.(\lambda y.(y(\lambda z.(z x))))$. Mọi lần xuất hiện đều là ràng buộc, nên hạng thức là đóng, và kích thước của nó là $8$.

Chỉ hạng thức thứ tư là đóng.
:::

::: solution exr:ulc-reduce-k
$(\lambda x.\lambda y.x)a b \to_\beta (\lambda y.a)b \to_\beta a$, và $(\lambda x.\lambda y.y)a b \to_\beta (\lambda y.y)b \to_\beta b$. Vậy $K$ áp dụng cho hai đối số cho đối số thứ nhất. Theo thứ tự chuẩn tắc,
$$ S K K a \to_\beta (\lambda y.\lambda z.K z(y z))K a \to_\beta (\lambda z.K z(K z))a \to_\beta K a(K a) \to_\beta (\lambda y.a)(K a) \to_\beta a, $$
trong $5$ bước. Vì $a$ là một biến bất kỳ, $S K K$ hành xử như hàm đồng nhất $I$, và quả thật $S K K \twoheadrightarrow_\beta \lambda z.z$ (hàng 5 của bảng trong @sec:ulc-strategies).
:::

::: solution exr:ulc-indices
1. $\lambda.\lambda.1\,(\lambda.0\,1)$, rồi $\lambda.(\lambda.0\,1)\,(\lambda.1\,0)$, và $Y$ là $\lambda.(\lambda.1\,(0\,0))\,(\lambda.1\,(0\,0))$.
2. $\lambda x.\lambda y.y(\lambda z.x y z)$ và $(\lambda x.x x)(\lambda x.\lambda y.x)$, tức là $\omega K$. Các tên khác cho các đáp án tương đương α; gói in ra $\lambda x.\lambda x'.x'(\lambda x''.x x' x'')$ cho hạng thức thứ nhất.
:::

::: solution exr:ulc-alpha
1. Có. Với @def:ulc-alpha, đổi tên $x$ và $y$ ở vế trái và $y$ và $x$ ở vế phải thành các biến mới $u$ và $v$; hai thân trở thành $u v(\lambda z.z)$ và $u v(\lambda x.x)$, là tương đương α. Cả hai hạng thức đều được dịch thành $\lambda.\lambda.1\,0\,(\lambda.0)$.
2. Không. Các biến tự do là $\{ z \}$ và $\{ x \}$. Các phép dịch là $\lambda.\lambda.1\,0\,z$ và $\lambda.\lambda.1\,0\,x$.
3. Không. Sau khi đổi tên các biến ngoài thành $u$, các thân là $u(\lambda x.x)$ và $u(\lambda x.u)$, và $\lambda x.x \neq_\alpha \lambda x.u$. Các phép dịch là $\lambda.0\,(\lambda.0)$ và $\lambda.0\,(\lambda.1)$.
4. Có. Trong cả hai hạng thức, $\lambda x$ bên trong ràng buộc $x$, và $\lambda$ bên ngoài không ràng buộc gì. Cả hai đều được dịch thành $\lambda.\lambda.0$.
:::

::: solution exr:ulc-rename
1. Tại $\lambda y$: $y \neq x$, $x$ tự do trong $x y$, và $y$ tự do trong $y z$, nên điều kiện 5 được áp dụng. Ứng viên đầu tiên $y'$ khác $x$ và không thuộc $\{ x, y \} \cup \{ y, z \}$. Kết quả là $\lambda y'.(x y')[x := y z] = \lambda y'.y z y'$.
2. Tại $\lambda x$: $x \neq z$, $z$ tự do trong thân, và $x$ tự do trong $x y$, nên điều kiện 5 đổi tên $x$ thành $x'$, ứng viên đầu tiên không thuộc $\{ x, z \} \cup \{ x, y \}$. Phép đổi tên $(\lambda y.x y z)[x := x']$ dùng điều kiện 4 tại $\lambda y$, vì $y \neq x$, $x$ tự do trong $x y z$ và $y$ không tự do trong $x'$, nên thân trở thành $\lambda y.x' y z$. Rồi với $[z := x y]$ điều kiện 5 được áp dụng tại $\lambda y$, vì $y$ tự do trong $x y$, và đổi tên $y$ thành $y'$. Kết quả là $\lambda x'.\lambda y'.x' y'(x y)$.
3. Biến $x$ không tự do trong $y(\lambda x.x y)$, nên điều kiện 3 được áp dụng tại $\lambda y$ bên ngoài, và hạng thức không thay đổi: $\lambda y.y(\lambda x.x y)$.

Hàm `SubstNamed` cho cùng ba kết quả, với các phép đổi tên $\lambda y$ thành $\lambda y'$ ở phần 1, và $\lambda x$ thành $\lambda x'$ và $\lambda y$ thành $\lambda y'$ ở phần 2.
:::

::: solution exr:ulc-develop
1. Bằng quy nạp theo $M$, theo @def:ulc-development. Một biến cho $x \Rightarrow x$ theo quy tắc 1. Nếu $M = \lambda x.P$, giả thiết quy nạp $P \Rightarrow P^*$ và quy tắc 2 cho $M \Rightarrow \lambda x.P^*$. Nếu $M = (\lambda x.P) Q$, các giả thiết $P \Rightarrow P^*$ và $Q \Rightarrow Q^*$ và quy tắc 4 cho $M \Rightarrow P^*[x := Q^*]$. Ngược lại $M = P Q$, và quy tắc 3 cho $M \Rightarrow P^* Q^*$.
2. $\Omega^* = (x x)[x := \omega] = \Omega$, vì $\omega$ ở dạng chuẩn tắc. Với hạng thức thứ hai, $((\lambda y.y x)z)^* = z x$, nên $M^* = (z x)[x := w] = z w$. Với hạng thức thứ ba, với $D = \lambda x.x x x$, $M^* = (x x x)[x := D] = D D D$, hạng thức $T_1$ của @prop:ulc-omega.
3. $(\lambda y.(\lambda z.z)y)^* = \lambda y.y$, nên $M^* = (x x)[x := \lambda y.y] = (\lambda y.y)(\lambda y.y)$, là một redex. Rồi $M^{**} = y[y := \lambda y.y] = \lambda y.y$, dạng chuẩn tắc của hàng 13 của bảng trong @sec:ulc-strategies. Redex của $M^*$ được tạo ra bởi phép thế, nên khai triển của $M$ không thể co nó.
:::

::: solution exr:ulc-weak-not-strong
1. $K I \Omega$, là hạng thức đóng. Nó đạt tới $\lambda x.x$ trong hai bước (hàng 6 của bảng), và $K I \Omega \to_\beta K I \Omega$ bằng bước bên trong $\Omega$.
2. Cho $P$ là một hạng thức con của $M$, và cho $P = P_0 \to_\beta P_1 \to_\beta \cdots$ là vô hạn. Ba quy tắc đóng của @def:ulc-beta-eta cho phép mỗi bước này bên trong $M$, tại vị trí của $P$, nên $M$ cũng có một phép rút gọn vô hạn. Theo phản đảo, nếu $M$ chuẩn hóa mạnh thì $P$ cũng vậy.
3. $(\lambda x.y)\,\Omega$ chuẩn hóa yếu, và hạng thức con $\Omega$ của nó không có dạng chuẩn tắc.
4. $M = N = \omega = \lambda x.x x$. Nó ở dạng chuẩn tắc, nên nó chuẩn hóa mạnh, và $\omega\,\omega = \Omega$ không có dạng chuẩn tắc.
:::

::: solution exr:ulc-eta
Một bước η không thay đổi các biến tự do: $\operatorname{FV}(\lambda x.P x) = \operatorname{FV}(P)$, vì $x \notin \operatorname{FV}(P)$, và các quy tắc đóng giữ nguyên phần còn lại của hạng thức. Giờ ta quy nạp theo kích thước của $M$, và xét vị trí của hai bước.

Nếu cả hai bước ở cùng một vị trí, $N_1 = N_2$. Nếu $M = P Q$ và các bước nằm ở các phần khác nhau, chẳng hạn $P \to_\eta P'$ và $Q \to_\eta Q'$, thì $P' Q$ và $P Q'$ đều bước tới $P' Q'$. Nếu cả hai bước nằm trong cùng một phần của một phép áp dụng, hoặc cả hai nằm trong thân của một $\lambda$, giả thiết quy nạp cho $N_1 = N_2$ hoặc một kết quả rút gọn chung trong một bước. Các quy tắc đóng mang nó lên $M$.

Trường hợp duy nhất còn lại có một bước ở gốc: $M = \lambda x.P x \to_\eta P = N_1$, với $x \notin \operatorname{FV}(P)$, và bước kia nằm trong thân $P x$. Một biến không có bước nào và $P x$ không phải một phép λ-trừu tượng hóa, nên bước đó nằm bên trong $P$: $P \to_\eta P'$ và $N_2 = \lambda x.P' x$. Vì $\operatorname{FV}(P') = \operatorname{FV}(P)$, biến $x$ không tự do trong $P'$, nên $N_2 \to_\eta P'$. Và $N_1 = P \to_\eta P'$. Vậy $P'$ là kết quả rút gọn chung.
:::

::: solution exr:ulc-substitution-lemma-fails
Lấy $M = y$, $N = z$ và $L = x$, để $x \in \operatorname{FV}(L)$. Vế trái là $y[x := z][y := x] = y[y := x] = x$. Vế phải là $y[y := x][x := z[y := x]] = x[x := z] = z$. Hai vế này khác nhau. Chứng minh dùng điều kiện trong trường hợp $M = y$, ở đó nó cần $L[x := N[y := L]] = L$.
:::

::: solution exr:ulc-twenty
Viết $K$ cho $\lambda x.\lambda y.x$. Hàng 5, thứ tự chuẩn tắc:
$$ S K K \to_\beta (\lambda y.\lambda z.K z(y z))K \to_\beta \lambda z.K z(K z) \to_\beta \lambda z.(\lambda y.z)(K z) \to_\beta \lambda z.z. $$
Thứ tự áp dụng đi cùng bước đầu tiên. Rồi redex trái nhất trong cùng là $K z$ bên trong hàm, không phải gốc:
$$ (\lambda y.\lambda z.K z(y z))K \to_\beta (\lambda y.\lambda z.(\lambda y.z)(y z))K \to_\beta (\lambda y.\lambda z.z)K \to_\beta \lambda z.z. $$
Cả hai đều mất $4$ bước. Hàng 13, thứ tự chuẩn tắc:
$$ (\lambda x.x x)(\lambda y.(\lambda z.z)y) \to_\beta (\lambda y.(\lambda z.z)y)(\lambda y.(\lambda z.z)y) \to_\beta (\lambda z.z)(\lambda y.(\lambda z.z)y) \to_\beta \lambda y.(\lambda z.z)y \to_\beta \lambda y.y, $$
trong $4$ bước. Thứ tự áp dụng rút gọn đối số trước: $(\lambda x.x x)(\lambda y.y) \to_\beta (\lambda y.y)(\lambda y.y) \to_\beta \lambda y.y$, trong $3$ bước. Hàng 19 có một redex ở mỗi bước, nên hai chiến lược trùng nhau:
$$ \begin{aligned} (\lambda n.\lambda f.\lambda x.f(n f x))(\lambda f.\lambda x.f x) &\to_\beta \lambda f.\lambda x.f((\lambda f.\lambda x.f x)f x) \\ &\to_\beta \lambda f.\lambda x.f((\lambda x.f x)x) \to_\beta \lambda f.\lambda x.f(f x), \end{aligned} $$
trong $3$ bước. Các lệnh `go run ./F7/ulc/cmd/ulc 'S K K'` và `go run ./F7/ulc/cmd/ulc -a 'S K K'`, chạy trong `examples`, in ra các vết này, và các lệnh cho hai hàng kia cũng vậy.
:::

::: solution exr:ulc-lean-shift
Tệp dưới đây đã được kiểm tra bằng Lean 4. Chứng minh của `Tm.size_shift` là bằng quy nạp theo hạng thức, cho mọi ngưỡng cùng lúc, như trong chứng minh của @prop:ulc-shift. Với một chỉ số, cả hai nhánh của `if` cho một hạng thức có kích thước $1$.

```lean
inductive Tm where
  | var : Nat → Tm
  | lam : Tm → Tm
  | app : Tm → Tm → Tm
  deriving Repr, DecidableEq

def Tm.shift (c : Nat) : Tm → Tm
  | .var i => if i < c then .var i else .var (i + 1)
  | .lam m => .lam (m.shift (c + 1))
  | .app m n => .app (m.shift c) (n.shift c)

def Tm.size : Tm → Nat
  | .var _ => 1
  | .lam m => m.size + 1
  | .app m n => m.size + n.size + 1

example : Tm.shift 0 (.var 3) = .var 4 := rfl
example : Tm.shift 1 (.var 0) = .var 0 := rfl
example : Tm.shift 0 (.app (.var 0) (.lam (.app (.var 0) (.var 1)))) =
    .app (.var 1) (.lam (.app (.var 0) (.var 2))) := rfl

theorem Tm.size_shift (m : Tm) (c : Nat) : (m.shift c).size = m.size := by
  induction m generalizing c with
  | var i =>
    simp only [Tm.shift]
    split <;> rfl
  | lam m ih => simp [Tm.shift, Tm.size, ih]
  | app m n ihm ihn => simp [Tm.shift, Tm.size, ihm, ihn]
```
:::

::: solution exr:ulc-substitution-alpha
1. Bằng quy nạp theo kích thước của $M$. Nếu $M$ là một biến, nó không phải $x$, và điều kiện 1 cho $M$. Nếu $M = P Q$, thì $x$ không tự do trong phần nào, và điều kiện 2 cùng giả thiết quy nạp cho $P Q$. Nếu $M = \lambda y.P$, thì $y = x$ hoặc $x \notin \operatorname{FV}(P)$, và điều kiện 3 cho $\lambda y.P$.

Với các biến tự do, ta quy nạp theo kích thước của $M$, với $x \in \operatorname{FV}(M)$. Nếu $M = x$, cả hai vế là $\operatorname{FV}(N)$. Nếu $M = P Q$, các phần trong đó $x$ tự do được suy ra từ giả thiết quy nạp, và một phần trong đó $x$ không tự do không bị thay đổi, theo phần 1. Nếu $M = \lambda y.P$ với $y \neq x$ và $x \in \operatorname{FV}(P)$, điều kiện 4 cho $\operatorname{FV}(P[x := N]) \setminus \{ y \} = ((\operatorname{FV}(P) \setminus \{ x \}) \cup \operatorname{FV}(N)) \setminus \{ y \}$, tức là $(\operatorname{FV}(M) \setminus \{ x \}) \cup \operatorname{FV}(N)$ vì $y \notin \operatorname{FV}(N)$. Điều kiện 5 là cùng phép tính đó với $P[y := z]$ thay cho $P$ và $z$ thay cho $y$. Giả thiết quy nạp áp dụng được cho $P[y := z]$, có cùng kích thước với $P$, và $z$ không tự do trong cả $P$ lẫn $N$.

2. Trước hết là một bổ đề về phép đổi tên: nếu $w$ không xuất hiện trong $P$, $N$, $P[x := N]$ và $x$, và $y \neq x$ và $y \notin \operatorname{FV}(N)$, thì $(P[x := N])\{w/y\} =_\alpha P\{w/y\}[x := N]$. Bổ đề đúng bằng quy nạp theo kích thước của $P$. Ở đây $N$ không chứa $y$ tự do và không chứa $w$, và phép thay $y$ bằng $w$ ở vế trái không thể bị bắt, vì $w$ không xuất hiện ở đâu trong $P[x := N]$. Hai vế có thể khác nhau ở các tên mà điều kiện 5 chọn, nên chúng chỉ trùng nhau sai khác α. Điều kiện trên $P[x := N]$ là cần thiết: với $P = \lambda u.x y$, $N = u$ và $w = u'$, điều kiện 5 đổi tên $\lambda u$ thành $\lambda u'$, vế trái là $\lambda u'.u u'$, và vế phải là $\lambda u''.u u'$. Từ bổ đề, nếu $y \neq x$ và $x \in \operatorname{FV}(P)$, thì với mọi $w$ như vậy,
$$ (\lambda y.P)[x := N] =_\alpha \lambda w.(P\{w/y\}[x := N]), $$
vì trong điều kiện 4 vế phải đổi tên $y$ thành $w$ trong $\lambda y.P[x := N]$, và trong điều kiện 5 nó đổi tên $z$ thành $w$.

Giờ ta quy nạp theo kích thước của $M$, với $M =_\alpha M'$. Các biến và các phép áp dụng được suy ra từ các điều kiện của @def:ulc-alpha và giả thiết quy nạp. Cho $M = \lambda y.P$ và $M' = \lambda y'.P'$. Nếu $x$ không tự do trong $M$, nó cũng không tự do trong $M'$ (@prop:ulc-alpha), và phần 1 cho $M[x := N] = M =_\alpha M' = M'[x := N]$. Ngược lại, chọn $w$ không xuất hiện trong $M$, $M'$, $N$, $M[x := N]$, $M'[x := N]$ và $x$. Khi đó $P\{w/y\} =_\alpha P'\{w/y'\}$, vì việc chọn biến mới trong điều kiện 3 không ảnh hưởng. Các hạng thức này nhỏ hơn $M$, nên giả thiết quy nạp cho $P\{w/y\}[x := N] =_\alpha P'\{w/y'\}[x := N]$, và công thức trên cho $M[x := N] =_\alpha M'[x := N]$.
:::

::: solution exr:ulc-de-bruijn-proof
Trước hết là hai sự kiện. Nếu không tên nào của $\Gamma$ tự do trong $N$, thì $\ulcorner N \urcorner_\Gamma = \ulcorner N \urcorner$, bằng quy nạp theo $N$. Và $\ulcorner N \urcorner$ không có chỉ số nào trỏ ra ngoài nó, nên không phép dịch chuyển nào làm thay đổi nó. Thật vậy, ở độ sâu $e$ dưới gốc của nó, một chỉ số nhỏ hơn $e$, và phép dịch chuyển chỉ thay đổi các chỉ số lớn hơn hoặc bằng $c + e$.

Giờ cho các biến ràng buộc của $M$ khác $x$ và khác các biến tự do của $N$. Ta chứng minh bằng quy nạp theo $M$, với mọi danh sách $\Gamma$ gồm các tên của các biến ràng buộc của $M$ có độ dài $k$, rằng $\ulcorner M[x := N] \urcorner_\Gamma = \ulcorner M \urcorner_{x, \Gamma}[k := \ulcorner N \urcorner]$. Trong danh sách $x, \Gamma$, tên $x$ có chỉ số $k$, và nó không thuộc $\Gamma$.

Nếu $M = x$, vế trái là $\ulcorner N \urcorner_\Gamma = \ulcorner N \urcorner$, và vế phải là $k[k := \ulcorner N \urcorner] = \ulcorner N \urcorner$. Nếu $M$ là một biến $y \neq x$ thuộc $\Gamma$, cả hai vế là cùng một chỉ số $i < k$; nếu $y$ không thuộc $\Gamma$, cả hai vế là $y$. Các phép áp dụng được suy ra từ giả thiết quy nạp. Nếu $M = \lambda y.P$, thì $y \neq x$ và $y \notin \operatorname{FV}(N)$, nên $M[x := N] = \lambda y.P[x := N]$ theo điều kiện 4, hoặc theo điều kiện 3 và phần 1 của @exr:ulc-substitution-alpha. Vế trái là $\lambda.\ulcorner P[x := N] \urcorner_{\Gamma, y}$, mà theo giả thiết quy nạp, với danh sách $\Gamma, y$ có độ dài $k + 1$, là $\lambda.(\ulcorner P \urcorner_{x, \Gamma, y}[k + 1 := \ulcorner N \urcorner])$. Vế phải là $(\lambda.\ulcorner P \urcorner_{x, \Gamma, y})[k := \ulcorner N \urcorner] = \lambda.(\ulcorner P \urcorner_{x, \Gamma, y}[k + 1 := \mathrm{shift}^1_0(\ulcorner N \urcorner)])$, và phép dịch chuyển giữ nguyên $\ulcorner N \urcorner$.

Với $k = 0$ điều này cho $\ulcorner M[x := N] \urcorner = \ulcorner M \urcorner_x[0 := \ulcorner N \urcorner]$. Trong định lý, $\mathrm{shift}^1_0(\ulcorner N \urcorner) = \ulcorner N \urcorner$, và các chỉ số duy nhất của $\ulcorner M \urcorner_x$ trỏ ra ngoài nó là các chỉ số của $x$, mà phép thế thay thế, nên $\mathrm{shift}^{-1}_0$ giữ nguyên kết quả. Theo phần 1 của định lý, việc chọn các tên ràng buộc không thay đổi vế nào.
:::

::: solution exr:ulc-triangle-proof
Trước hết, $M \Rightarrow M'$ kéo theo $\operatorname{FV}(M') \subseteq \operatorname{FV}(M)$, bằng quy nạp theo các quy tắc. Các quy tắc 1 đến 3 là trực tiếp. Trong quy tắc 4, $\operatorname{FV}(M'[x := N']) \subseteq (\operatorname{FV}(M') \setminus \{ x \}) \cup \operatorname{FV}(N')$ theo @exr:ulc-substitution-alpha và phần 1 ở đó, và tập này nằm trong $\operatorname{FV}((\lambda x.M) N)$ theo các giả thiết quy nạp.

Giờ cố định $N \Rightarrow N'$ và quy nạp theo các quy tắc của $M \Rightarrow M'$. Theo quy ước của @sec:ulc-terms, các biến ràng buộc của $M$ khác $x$ và không tự do trong $N$, nên cũng không tự do trong $N'$.

1. $M = M'$ là một biến. Nếu nó là $x$, thì $M[x := N] = N \Rightarrow N' = M'[x := N']$. Ngược lại cả hai vế là biến đó, và quy tắc 1 được áp dụng.
2. $M = \lambda y.P \Rightarrow \lambda y.P'$. Khi đó $M[x := N] = \lambda y.P[x := N]$, và giả thiết quy nạp cùng quy tắc 2 cho $\lambda y.P[x := N] \Rightarrow \lambda y.P'[x := N'] = M'[x := N']$.
3. $M = P Q \Rightarrow P' Q'$. Giả thiết quy nạp cho cả hai phần và quy tắc 3.
4. $M = (\lambda y.P) Q \Rightarrow P'[y := Q']$, với $P \Rightarrow P'$ và $Q \Rightarrow Q'$. Khi đó $M[x := N] = (\lambda y.P[x := N])\, Q[x := N]$, và quy tắc 4 cùng các giả thiết quy nạp cho $M[x := N] \Rightarrow P'[x := N'][y := Q'[x := N']]$. Bổ đề thế (@thm:ulc-substitution-lemma), với các biến $y \neq x$ và điều kiện $y \notin \operatorname{FV}(N')$, nói rằng hạng thức này là $P'[y := Q'][x := N'] = M'[x := N']$.
:::

::: solution exr:ulc-church-rosser-proof
Quan hệ $\downarrow$ là phản xạ (lấy $P = M$) và đối xứng. Với tính bắc cầu, cho $M \twoheadrightarrow_\beta P_1$, $N \twoheadrightarrow_\beta P_1$, $N \twoheadrightarrow_\beta P_2$ và $L \twoheadrightarrow_\beta P_2$. Theo @thm:ulc-church-rosser áp dụng cho $N$, có một $Q$ với $P_1 \twoheadrightarrow_\beta Q$ và $P_2 \twoheadrightarrow_\beta Q$, và khi đó $M \twoheadrightarrow_\beta Q$ và $L \twoheadrightarrow_\beta Q$. Nếu $M \to_\beta N$, thì $N$ là một kết quả rút gọn chung, nên $\downarrow$ chứa $\to_\beta$. Vì $=_\beta$ là quan hệ tương đương nhỏ nhất chứa $\to_\beta$, nó nằm trong $\downarrow$. Ngược lại, $M \twoheadrightarrow_\beta P$ và $N \twoheadrightarrow_\beta P$ cho $M =_\beta P =_\beta N$. Đây là phần 1 của @prop:ulc-unique-normal-form.

Nếu $M =_\beta N$ với $N$ ở dạng chuẩn tắc, phần 1 cho $P$ với $M \twoheadrightarrow_\beta P$ và $N \twoheadrightarrow_\beta P$. Một hạng thức ở dạng chuẩn tắc không có bước nào, nên $P = N$, và $M \twoheadrightarrow_\beta N$.
:::

::: solution exr:ulc-nu
1. Cho cây là vô hạn. Gốc có hữu hạn con, và mọi nút khác gốc đều nằm dưới một trong các con đó, nên cây con của một con nào đó là vô hạn. Chọn một con như vậy, và lặp lại tại nó. Điều này cho một đường đi vô hạn từ gốc, điều mà cây không có.
2. Cho các nút của cây là các phép rút gọn hữu hạn $M = M_0 \to_\beta \cdots \to_\beta M_n$, và cho các con của một phép rút gọn như vậy là các mở rộng của nó thêm một bước. Một hạng thức có hữu hạn redex, nên mỗi nút có hữu hạn con, và một đường đi vô hạn sẽ là một phép rút gọn vô hạn của $M$. Theo phần 1 cây là hữu hạn, nên các phép rút gọn của nó có một độ dài lớn nhất, $\nu(M)$. Nếu $M \to_\beta N$, thì $N \in \mathrm{SN}$, và một phép rút gọn dài nhất của $N$ với bước $M \to_\beta N$ đặt ở trước cho thấy $\nu(M) \ge \nu(N) + 1$.
3. Mọi đường đi trong @fig:ulc-opening từ hạng thức trên cùng tới $z z$ đều mất $2$ hoặc $3$ bước, và $z z$ không có bước nào, nên phép rút gọn dài nhất có $3$ bước.
:::

::: solution exr:ulc-church1941
1. Trong $K = \lambda x.\lambda y.x$, biến $y$ không tự do trong thân $x$. Trong $I = \lambda x.x$ và $\omega = \lambda x.x x$ biến là tự do trong thân, và $\Omega$ là một phép áp dụng của các λI-hạng thức. Trong $\lambda x.y$ biến $x$ không tự do trong $y$.
2. Bằng quy nạp theo bước. Với một bước ở gốc, $(\lambda x.M) N \to_\beta M[x := N]$ với $x \in \operatorname{FV}(M)$, @exr:ulc-substitution-alpha cho $\operatorname{FV}(M[x := N]) = (\operatorname{FV}(M) \setminus \{ x \}) \cup \operatorname{FV}(N) = \operatorname{FV}((\lambda x.M) N)$. Mỗi $\lambda z.P$ bên trong $M[x := N]$ đến từ một hạng thức như vậy trong $M$ hoặc trong $N$, hoặc từ một phép đổi tên trong điều kiện 5, và thân của nó giữ biến tự do $z$ theo cùng công thức đó. Một bước bên trong $\lambda z.P$ giữ nguyên các biến tự do của $P$, nên nó giữ $z$ tự do trong thân.
3. Vì $x \in \operatorname{FV}(M)$, điều kiện 1 của @def:ulc-substitution đặt một bản sao của $N$ vào $M[x := N]$; các phép đổi tên của điều kiện 5 chỉ thay đổi các biến ràng buộc của $M$, và không biến tự do nào của $N$ bị bắt. Một phép rút gọn vô hạn của $N$ chạy bên trong bản sao này, theo các quy tắc đóng.
4. Trong $(\lambda x.y)\,\Omega$, bước ở gốc xóa $\Omega$, là hạng thức có một phép rút gọn vô hạn; điều này cần $\lambda x$ với $x$ không tự do trong thân. Trong $K I \Omega$, bước thứ hai $(\lambda y.I)\,\Omega \to_\beta I$ xóa $\Omega$, và $\lambda y$ đến từ $K$. Theo phần 3, không bước nào của một λI-hạng thức xóa một hạng thức con như vậy. Church và Rosser đã chứng minh nhiều hơn: trong phép tính λI một hạng thức có dạng chuẩn tắc thì chuẩn hóa mạnh [@churchrosser1936]. Barendregt đưa ra điều này dưới tên định lý bảo toàn cho λI [@barendregt1984, Section 11.3].
:::

::: solution exr:ulc-takahashi
Phép rút gọn song song $\Rightarrow$ là quan hệ nhỏ nhất với bốn quy tắc sau. Thứ nhất, $a \Rightarrow a$ với mỗi biến và với $\mathsf{K}$ và $\mathsf{S}$. Thứ hai, nếu $P \Rightarrow P'$ và $Q \Rightarrow Q'$, thì $P Q \Rightarrow P' Q'$. Thứ ba, nếu $P \Rightarrow P'$, thì $\mathsf{K} P Q \Rightarrow P'$ với mọi $Q$. Thứ tư, nếu $P \Rightarrow P'$, $Q \Rightarrow Q'$ và $R \Rightarrow R'$, thì $\mathsf{S} P Q R \Rightarrow P' R'(Q' R')$. Như trong @lem:ulc-parallel, $P \Rightarrow P$ với mọi hạng thức, một bước là một bước song song, và một bước song song là một dãy các bước. Khai triển đầy đủ là $a^* = a$ với mỗi nguyên tử, $(\mathsf{K} P Q)^* = P^*$, $(\mathsf{S} P Q R)^* = P^* R^*(Q^* R^*)$, và $(P Q)^* = P^* Q^*$ với mọi phép áp dụng khác.

Tính chất tam giác: nếu $M \Rightarrow N$, thì $N \Rightarrow M^*$. Bằng quy nạp theo kích thước của $M$. Một nguyên tử có $N = M = M^*$. Nếu $M = \mathsf{K} P Q$, có hai trường hợp. Hoặc $N = P'$ với $P \Rightarrow P'$, và giả thiết quy nạp cho $P' \Rightarrow P^* = M^*$. Hoặc quy tắc cuối cùng là quy tắc cho phép áp dụng. Khi đó, vì $\mathsf{K} P$ không có dạng của một bước, $N = \mathsf{K} P' Q'$, và quy tắc cho $\mathsf{K}$ với $P' \Rightarrow P^*$ cho $N \Rightarrow P^*$. Nếu $M = \mathsf{S} P Q R$, thì hoặc $N = P' R'(Q' R')$, và quy tắc cho phép áp dụng dùng ba lần cùng các giả thiết quy nạp cho $N \Rightarrow P^* R^*(Q^* R^*)$; hoặc $N = \mathsf{S} P' Q' R'$, và quy tắc cho $\mathsf{S}$ cho cùng kết quả. Với mọi phép áp dụng khác $M = P Q$, chỉ có quy tắc cho phép áp dụng được áp dụng, nên $N = P' Q'$, và $N \Rightarrow P^* Q^* = M^*$. Khác với phép tính λ, không cần bổ đề thế nào, vì các bước chỉ di chuyển các hạng thức con.

Vậy $\Rightarrow$ có tính chất kim cương, và @lem:ulc-tiling, cùng nhận xét sau nó, cho thấy các bước là hợp lưu.
:::
