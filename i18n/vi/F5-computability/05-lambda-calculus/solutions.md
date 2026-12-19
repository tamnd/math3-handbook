---
title: Lời giải
source: content/F5-computability/05-lambda-calculus/solutions.md
source_hash: "a73acb20"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lcalc-terms
1. $(\lambda x.\, ((x y)\, (\lambda z.\, (z x))))$, chỉ với biến tự do $y$.
2. Hai hạng thức đầu: cả hai đều là $\lambda\, \lambda\, 1\, 0$ ở dạng de Bruijn. Hạng thức thứ ba là $\lambda\, \lambda\, 0\, 1$.
3. Trước hết phải đổi tên biến ràng buộc $x$: $\lambda x'.\, x z x'$.
:::

::: answer chk:lcalc-beta
1. $(\lambda x y.\, y x) a (\lambda z.\, z) \to_\beta (\lambda y.\, y a)(\lambda z.\, z) \to_\beta (\lambda z.\, z) a \to_\beta a$, vậy là $3$ bước.
2. $\lambda x.\, x x$ và $x (\lambda y.\, y)\, z$. Hạng thức thứ ba chứa redex $(\lambda y.\, y) x$.
:::

::: answer chk:lcalc-church-rosser
1. $M^* = (x x)[z/x] = z z$. Mỗi hạng thức trong $6$ hạng thức tới $z z$ khi mọi redex của nó được rút gọn cùng lúc.
2. Lấy $a \to b$, $a \to c$ và $c \to d$, với $b$ và $d$ ở dạng chuẩn: $a$ có hai dạng chuẩn $b$ và $d$.
:::

::: answer chk:lcalc-numerals
1. $\mathsf{succ}\, c_1 \to_\beta \lambda f x.\, f (c_1 f x) \to_\beta \lambda f x.\, f ((\lambda x'.\, f x') x) \to_\beta \lambda f x.\, f (f x) = c_2$.
2. $\mathsf{iszero}\, c_2 \twoheadrightarrow_\beta (\lambda z.\, \mathsf{false})((\lambda z.\, \mathsf{false})\, \mathsf{true}) \to_\beta \mathsf{false}$, và $\mathsf{if}\, \mathsf{false}\, M N \twoheadrightarrow_\beta N$.
:::

::: answer chk:lcalc-fixed-points
1. $X = \Theta\, (\lambda x.\, x a)$, vì $\Theta F =_\beta F (\Theta F) =_\beta (\Theta F)\, a$.
2. Thứ tự chuẩn cho $\mathsf{Y}\, \mathsf{I} \to_\beta W W \to_\beta \mathsf{I} (W W) \to_\beta W W$, một chu trình, nên theo @thm:lcalc-standardization không có dạng chuẩn.
:::

::: answer chk:lcalc-equivalence
1. $\lambda x.\, \Omega$: mọi kết quả rút gọn của $(\lambda x.\, \Omega)\, c_n$ là chính nó hoặc $\Omega$, và cả hai đều không ở dạng chuẩn.
2. Với $F = \lambda x.\, x$ và $G = \lambda x y z.\, \mathsf{succ}\, z$ trong công thức của $H$, nó định nghĩa phép cộng.
:::

::: answer chk:lcalc-combinators
1. $[x]\, (y x) = \mathsf{S}\, (\mathsf{K} y)\, (\mathsf{S}\, \mathsf{K}\, \mathsf{K})$, và áp dụng cho $a$ nó cho $\mathsf{K} y a\, (\mathsf{S}\, \mathsf{K}\, \mathsf{K}\, a) \to y\, (\mathsf{S}\, \mathsf{K}\, \mathsf{K}\, a) \twoheadrightarrow y a$. Tương tự, $[x]\, (x y) = \mathsf{S}\, (\mathsf{S}\, \mathsf{K}\, \mathsf{K})\, (\mathsf{K} y)$ cho $a y$.
2. $\mathsf{K} a c\, (\mathsf{K} b c) \to a\, (\mathsf{K} b c) \to a b$.
:::

## Bài tập

::: solution exr:lcalc-free
$\{x, y, z\}$: $x$ ở cuối và $y$, $z$ trong các thân đều tự do. Một biến thể α là $(\lambda u.\, u y)(\lambda v.\, v z)\, x$.
:::

::: solution exr:lcalc-first
$(\lambda x y.\, x) a b \to_\beta (\lambda y.\, a) b \to_\beta a$, trong $2$ bước. Sau đó $(\lambda y.\, \lambda z.\, z)\, a b \to_\beta (\lambda z.\, z) b \to_\beta b$, trong $3$ bước: $\mathsf{K}\, \mathsf{I}$ chọn đối số thứ hai trong hai đối số.
:::

::: solution exr:lcalc-add
Các hạng thức là $(\lambda n f x.\, c_2 f (n f x))\, c_3$, rồi $\lambda f x.\, c_2 f (c_3 f x)$, $\lambda f x.\, (\lambda y.\, f (f y)) (c_3 f x)$, $\lambda f x.\, f (f (c_3 f x))$, $\lambda f x.\, f (f ((\lambda y.\, f^3 y) x))$ và $c_5$.
:::

::: solution exr:lcalc-and
$\mathsf{and} = \lambda p q.\, p q p$, $\mathsf{or} = \lambda p q.\, p p q$ và $\mathsf{not} = \lambda p.\, p\, \mathsf{false}\, \mathsf{true}$. Chẳng hạn $\mathsf{and}\, \mathsf{true}\, q \twoheadrightarrow_\beta \mathsf{true}\, q\, \mathsf{true} \twoheadrightarrow_\beta q$ và $\mathsf{and}\, \mathsf{false}\, q \twoheadrightarrow_\beta \mathsf{false}$; các hàng còn lại tương tự.
:::

::: solution exr:lcalc-strategies
Thứ tự chuẩn cho $z$ trong một bước. Thứ tự áp dụng rút gọn $D D \to_\beta D D D \to_\beta D D D D$, thêm một $D$ ở mỗi bước, và không bao giờ dừng.
:::

::: solution exr:lcalc-exp-zero
1. $\mathsf{exp}\, c_m c_0 \twoheadrightarrow_\beta c_0 c_m \twoheadrightarrow_\beta \lambda x.\, x$, một dạng chuẩn khác $c_1$, nên không β-bằng nó.
2. $c_n\, (\mathsf{mult}\, c_m)\, c_1 =_\beta (\mathsf{mult}\, c_m)^n c_1 =_\beta c_{m^n}$ theo @prop:lcalc-arithmetic, kể cả với $n = 0$.
:::

::: solution exr:lcalc-ackermann
1. $\mathsf{ack}\, c_0 =_\beta \mathsf{succ}$, và $\mathsf{ack}\, c_{m + 1} =_\beta T\, (\mathsf{ack}\, c_m)$. Với $g = \mathsf{ack}\, c_m$, $T g c_n =_\beta g^{n + 1} c_1$. Vậy $\mathsf{ack}\, c_{m + 1} c_0 =_\beta g c_1$ và $\mathsf{ack}\, c_{m + 1} c_{n + 1} =_\beta g\, (\mathsf{ack}\, c_{m + 1} c_n)$, chính là các phương trình của @def:prec-ackermann. Quy nạp theo $m$, và theo $n$ ở bên trong, cho khẳng định.
2. Đệ quy nguyên thủy lặp các hàm trên số. Ở đây $c_m$ lặp $T$, một ánh xạ trên các hàm, và đó là một kiểu đệ quy mạnh hơn.
:::

::: solution exr:lcalc-weak-cr
1. $M \Rightarrow N_1$ và $M \Rightarrow N_2$, nên cả hai tới $M^*$ theo bước 3 của chứng minh @thm:lcalc-church-rosser, và $\Rightarrow$ nằm trong $\twoheadrightarrow_\beta$.
2. Lấy $b \to a$, $b \to c$, $c \to b$ và $c \to d$. Mỗi cặp kết quả rút gọn một bước đều gặp nhau, nhưng $b$ có các dạng chuẩn $a$ và $d$. Vậy việc các bước đơn gặp nhau không cho tính hợp lưu, và chứng minh @thm:lcalc-church-rosser cần phép rút gọn song song.
:::

::: solution exr:lcalc-eater
$M = \Theta\, \mathsf{K}$. Khi đó $M =_\beta \mathsf{K} M$, nên $M N =_\beta \mathsf{K} M N =_\beta M$. Cũng có $M =_\beta \lambda y.\, M$. Nếu $M$ có dạng chuẩn $P$ thì $\lambda y.\, P$ cũng là một dạng chuẩn của $M$, và theo @thm:lcalc-unique-normal-form, $P = \lambda y.\, P$, điều không thể xảy ra vì kích thước.
:::

::: solution exr:lcalc-bracket-beta
Trước hết chứng minh $[x]\, c =_\beta \lambda x.\, c$ bằng quy nạp theo $c$. $\mathsf{S}\, \mathsf{K}\, \mathsf{K} \twoheadrightarrow_\beta \lambda z.\, \mathsf{K} z (\mathsf{K} z) \twoheadrightarrow_\beta \lambda z.\, z$. $\mathsf{K} c \to_\beta \lambda y.\, c$, và đây là $\lambda x.\, c$ khi $x$ không có trong $c$. Và $\mathsf{S}\, (\lambda x.\, c)(\lambda x.\, d) \twoheadrightarrow_\beta \lambda z.\, c[z/x]\, d[z/x] = \lambda x.\, c d$. Sau đó quy nạp theo $M$, vì $=_\beta$ được bảo toàn qua phép áp dụng và qua $\lambda$.
:::

::: solution exr:lcalc-undecidable
Các chứng minh của @prop:lcalc-recursive-definable và @thm:murec-normal-form là đều theo chương trình. Vậy một chương trình biến mỗi chương trình thanh ghi $e$ thành một hạng thức đóng $F_e$ λ-định nghĩa hàm của $e$. Khi đó $F_e c_x$ có dạng chuẩn đúng khi $e$ dừng trên $x$. Một chương trình quyết định được dạng chuẩn sẽ quyết định được bài toán dừng.
:::

::: solution exr:lcalc-church1941
1. Một bước thay $(\lambda x.\, P) Q$ bằng $P[Q/x]$. Vì $x$ tự do trong $P$, $\operatorname{FV}(P[Q/x]) = (\operatorname{FV}(P) \setminus \{x\}) \cup \operatorname{FV}(Q)$, chính là các biến tự do của redex. Mỗi $\lambda$ giữ biến của nó, nên $N$ là một λI-hạng thức.
2. $c_1$, $\mathsf{succ}$, $\mathsf{add}$ và $\mathsf{mult}$ là các λI-hạng thức. $c_0 = \lambda f x.\, x$ và $\mathsf{K}$ thì không, vì chúng bỏ đi một đối số, nên các số nguyên dương của Church bắt đầu từ $1$.
:::

::: solution exr:lcalc-schonfinkel1924
$\mathsf{B} = \mathsf{S}\, (\mathsf{K}\, \mathsf{S})\, \mathsf{K}$: $\mathsf{B} f g x \to \mathsf{K}\, \mathsf{S} f (\mathsf{K} f)\, g x \to \mathsf{S}\, (\mathsf{K} f)\, g x \twoheadrightarrow f (g x)$. Và $\mathsf{C} = \mathsf{S}\, (\mathsf{B}\, \mathsf{B}\, \mathsf{S})\, (\mathsf{K}\, \mathsf{K})$: $\mathsf{C} f x \twoheadrightarrow \mathsf{S} f (\mathsf{K} x)$, và $\mathsf{S} f (\mathsf{K} x)\, y \to f y (\mathsf{K} x y) \to f y x$.
:::

::: solution exr:lcalc-compute
1. Số bước là $12$, $45$, $248$, $1\,525$, $10\,384$ và $78\,831$.
2. Với $m = 0, 1, 2, 3$ và $n = 0, \dots, 3$, số bước là $6, 6, 6, 6$; $10, 13, 16, 19$; $17, 33, 55, 83$; và $37, 191, 881, 3\,795$, trong đó $\mathsf{ack}\, c_3 c_3$ tới $c_{61}$.
3. $21$ bước yếu, so với $2$ bước β cho $c_2 f x$.
:::

::: solution exr:lcalc-lean
```lean
def Church.mul (m n : Church α) : Church α := fun f => m (n f)

example : Church.mul (two : Church α) three = fun f x => f (f (f (f (f (f x))))) := rfl

def Church.ofNat : ℕ → Church α
  | 0 => fun _ x => x
  | n + 1 => fun f x => f (Church.ofNat n f x)

theorem Church.ofNat_apply (n : ℕ) (f : α → α) (x : α) :
    Church.ofNat n f x = f^[n] x := by
  induction n with
  | zero => rfl
  | succ n ih =>
    show f (Church.ofNat n f x) = f^[n + 1] x
    rw [ih, Function.iterate_succ_apply']

theorem Church.ofNat_add (m n : ℕ) :
    Church.add (Church.ofNat m) (Church.ofNat n) = (Church.ofNat (m + n) : Church α) := by
  funext f x
  show Church.ofNat m f (Church.ofNat n f x) = Church.ofNat (m + n) f x
  simp only [Church.ofNat_apply, Function.iterate_add_apply]
```
:::
