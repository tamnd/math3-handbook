---
title: Chỉ số de Bruijn
source: content/F7-type-theory/01-untyped-lambda/04-ulc-de-bruijn.md
source_hash: "0f19c458"
translator: agent
reviewed_by: ""
---

Tên của các biến ràng buộc gây ra toàn bộ công việc của hai mục trước: tương đương α, phép đổi tên, và quy ước che giấu cả hai. De Bruijn đã bỏ các tên đi. Một biến ràng buộc được viết là một số cho biết $\lambda$ nào ràng buộc nó. Khi đó các hạng thức tương đương α là trùng nhau, và phép thế không cần đổi tên.

## Chỉ số

Trong cây của một hạng thức, đường đi từ một lần xuất hiện ràng buộc lên tới $\lambda$ của nó đi qua một số nút $\lambda$ khác. Số lượng của chúng xác định toán tử ràng buộc: $0$ cho $\lambda$ gần nhất phía trên lần xuất hiện, $1$ cho nút kế tiếp, và cứ thế.

::: definition def:ulc-de-bruijn (Chỉ số de Bruijn)
Các hạng thức có chỉ số được định nghĩa bởi các quy tắc sau: mỗi số tự nhiên $i$ là một hạng thức, mỗi biến $x$ là một hạng thức, và nếu $M$ và $N$ là các hạng thức, thì $\lambda.M$ và $M N$ là các hạng thức. Phép dịch $\ulcorner M \urcorner_\Gamma$ của một hạng thức có tên $M$ dưới một danh sách tên $\Gamma = x_{n-1}, \dots, x_1, x_0$, với $x_0$ là tên cuối, được định nghĩa bằng đệ quy theo $M$:

1. $\ulcorner x \urcorner_\Gamma = i$ nếu $x = x_i$ và $x \neq x_k$ với mọi $k < i$, và $\ulcorner x \urcorner_\Gamma = x$ nếu $x$ không có trong $\Gamma$;
2. $\ulcorner M N \urcorner_\Gamma = \ulcorner M \urcorner_\Gamma\, \ulcorner N \urcorner_\Gamma$;
3. $\ulcorner \lambda x.M \urcorner_\Gamma = \lambda.\ulcorner M \urcorner_{\Gamma, x}$.

Phép dịch của $M$ là $\ulcorner M \urcorner = \ulcorner M \urcorner_{\varnothing}$, với danh sách rỗng. Số thay cho một lần xuất hiện ràng buộc là **chỉ số de Bruijn** của nó: số nút $\lambda$ nằm ngặt giữa lần xuất hiện đó và toán tử ràng buộc của nó.
:::

::: lean def:ulc-de-bruijn
:::

Danh sách $\Gamma$ chứa tên của các nút $\lambda$ phía trên vị trí hiện tại, nút gần nhất ở cuối. Một biến tự do giữ tên của nó. Các chỉ số bắt đầu từ $0$, như các chỉ số của Lean. Chính de Bruijn bắt đầu từ $1$ [@debruijn1972]. Ví dụ,
$$ \ulcorner \lambda x.x(\lambda y.y x)z \urcorner = \lambda.0\,(\lambda.0\,1)\,z. $$
Biến $x$ thứ nhất nằm dưới một $\lambda$, của chính nó, nên nó nhận $0$; $x$ thứ hai nằm dưới $\lambda y$ rồi tới $\lambda x$, nên nó nhận $1$. @fig:ulc-de-bruijn cho thấy hạng thức này và một hạng thức tương đương α với nó, có cùng phép dịch. Thêm các ví dụ, như gói in ra:

```text
S = λx.λy.λz.xz(yz)   λ.λ.λ.2 0 (1 0)
K = λx.λy.x           λ.λ.1
Ω = (λx.xx)(λx.xx)    (λ.0 0) (λ.0 0)
λf.λx.f(fx)           λ.λ.1 (1 0)
λx.x(λy.xy)y          λ.0 (λ.1 0) y
```

::: figure fig:ulc-de-bruijn {fig=f7-ulc-de-bruijn width=1.0}
Trái và phải, các cây của $\lambda x.x(\lambda y.y x)z$ và $\lambda u.u(\lambda v.v u)z$, với các liên kết ràng buộc của chúng. Giữa, cây chung của cả hai với chỉ số de Bruijn: mỗi lần xuất hiện ràng buộc chứa số nút $\lambda$ giữa nó và toán tử ràng buộc của nó, và $z$ tự do giữ tên của nó. Cả hai hạng thức đều dịch thành $\lambda.0\,(\lambda.0\,1)\,z$.
:::

## Phép dịch chuyển và phép thế trên chỉ số

Một chỉ số đếm các nút $\lambda$, nên nó thay đổi khi một hạng thức đi vào dưới một $\lambda$. Nếu $N$ được đặt dưới thêm một $\lambda$, mỗi chỉ số của $N$ trỏ ra ngoài $N$ phải tăng thêm $1$, và các chỉ số trỏ tới một $\lambda$ bên trong $N$ phải giữ nguyên. Phép dịch chuyển làm việc này.

::: definition def:ulc-shift (Phép dịch chuyển và phép thế trên chỉ số)
Với các số nguyên $d$ và $c \ge 0$, phép dịch chuyển $\mathrm{shift}^d_c(M)$ cộng $d$ vào mỗi chỉ số của $M$ lớn hơn hoặc bằng ngưỡng $c$:
$$ \mathrm{shift}^d_c(i) = \begin{cases} i + d & \text{nếu } i \ge c, \\ i & \text{nếu } i < c, \end{cases} \qquad \mathrm{shift}^d_c(x) = x, $$
$$ \mathrm{shift}^d_c(\lambda.M) = \lambda.\mathrm{shift}^d_{c+1}(M), \qquad \mathrm{shift}^d_c(M N) = \mathrm{shift}^d_c(M)\, \mathrm{shift}^d_c(N). $$
Phép thế $M[j := N]$ của $N$ cho chỉ số $j$ là
$$ i[j := N] = \begin{cases} N & \text{nếu } i = j, \\ i & \text{nếu } i \neq j, \end{cases} \qquad x[j := N] = x, $$
$$ (\lambda.M)[j := N] = \lambda.(M[j + 1 := \mathrm{shift}^1_0(N)]), \qquad (M P)[j := N] = M[j := N]\; P[j := N]. $$
Bước β trên chỉ số là
$$ (\lambda.M)\, N \;\to\; \mathrm{shift}^{-1}_0\big(M[0 := \mathrm{shift}^1_0(N)]\big). $$ {#eq:ulc-beta-indices}
:::

::: lean def:ulc-shift
:::

Dưới $\lambda$ ngưỡng tăng thêm $1$, vì các chỉ số nhỏ hơn nó giờ trỏ tới các toán tử ràng buộc bên trong hạng thức. Trong phép thế, chỉ số của biến bị thay tăng thêm $1$ dưới mỗi $\lambda$, và $N$ được dịch chuyển $1$ để các chỉ số tự do của nó vẫn trỏ ra ngoài. Trong @eq:ulc-beta-indices, $\lambda$ biến mất, nên các chỉ số của thân trỏ vượt qua nó giảm đi $1$; đối số được dịch chuyển lên trước để việc giảm này giữ nó như cũ. Thuật toán sau đây là ba định nghĩa này; @alg:ulc-parse đưa ra phép dịch.

::: algorithm alg:ulc-subst (Dịch chuyển và thế trên chỉ số)
1. đầu vào: một hạng thức $M$ có chỉ số, và $d, c$ cho một phép dịch chuyển, hoặc $j, N$ cho một phép thế
2. dịch chuyển: duyệt cây của $M$; tại một chỉ số $i \ge c$ viết $i + d$; dưới một $\lambda$ đi tiếp với $c + 1$
3. thế: duyệt cây của $M$; tại chỉ số $j$ viết $N$; dưới một $\lambda$ đi tiếp với $j + 1$ và $\mathrm{shift}^1_0(N)$
4. β: với $(\lambda.M) N$, trả về $\mathrm{shift}^{-1}_0(M[0 := \mathrm{shift}^1_0(N)])$
:::

::: lean alg:ulc-subst
:::

```go file=examples/F7/ulc/subst.go region=shift
// Shift adds d to each index of m that is at least the cutoff c. Indices
// below c are bound inside m and stay as they are.
func Shift(d, c int, m *Term) *Term {
    switch m.Kind {
    case Var:
        if m.Index >= c {
            return &Term{Kind: Var, Index: m.Index + d, Name: m.Name}
        }
        return m
    case Lam:
        return &Term{Kind: Lam, Name: m.Name, Body: Shift(d, c+1, m.Body)}
    case App:
        return A(Shift(d, c, m.Fun), Shift(d, c, m.Arg))
    }
    return m
}

```

```go file=examples/F7/ulc/subst.go region=subst
// Subst replaces the index j in m by n. Under a λ the index of the same
// variable is j+1, and the free indices of n go up by 1.
func Subst(j int, n, m *Term) *Term {
    switch m.Kind {
    case Var:
        if m.Index == j {
            return n
        }
        return m
    case Lam:
        return &Term{Kind: Lam, Name: m.Name, Body: Subst(j+1, Shift(1, 0, n), m.Body)}
    case App:
        return A(Subst(j, n, m.Fun), Subst(j, n, m.Arg))
    }
    return m
}

// Beta gives the result of applying λ.m to n: it puts n for the index 0 in
// the body m, and lowers the other free indices of the body by 1, since the λ
// is gone.
func Beta(m, n *Term) *Term {
    return Shift(-1, 0, Subst(0, Shift(1, 0, n), m))
}

```

Các phép thử của gói in ra ba trường hợp. Bước $(\lambda.\lambda.1\,0)\,y \to \lambda.y\,0$ là bước của @fig:ulc-capture, $(\lambda x.\lambda y.x y)\,y \to \lambda y'.y y'$, không có đổi tên nào: $y$ tự do không thể bị bắt, vì một biến ràng buộc không có tên nào để trùng. Và với $M = 0\,(\lambda.0\,1)\,z$, hạng thức có chỉ số $0$ trỏ ra ngoài nó,
$$ \mathrm{shift}^1_0(M) = 1\,(\lambda.0\,2)\,z, \qquad M[0 := w] = w\,(\lambda.0\,w)\,z. $$

::: proposition prop:ulc-shift (Hợp các phép dịch chuyển)
Với mỗi hạng thức $M$ có chỉ số và mỗi $c \ge 0$:

1. $\mathrm{shift}^0_c(M) = M$;
2. $\mathrm{shift}^d_c(\mathrm{shift}^e_c(M)) = \mathrm{shift}^{d+e}_c(M)$ với $d, e \ge 0$;
3. $\mathrm{shift}^{-1}_c(\mathrm{shift}^1_c(M)) = M$.
:::

::: proof
Bằng quy nạp theo $M$, cho mọi $c$ cùng lúc, vì ngưỡng thay đổi dưới $\lambda$. Với một chỉ số $i$: ở phần 1, $i + 0 = i$. Ở phần 2, nếu $i \ge c$ thì $i + e \ge c$, nên cả hai vế là $i + e + d$; nếu $i < c$, cả hai vế là $i$. Ở phần 3, nếu $i \ge c$ thì $i + 1 \ge c$, và kết quả là $i + 1 - 1 = i$; nếu $i < c$, không phép dịch chuyển nào thay đổi $i$. Một biến không bị phép dịch chuyển nào thay đổi. Với $\lambda.M$ và $M N$, giả thiết quy nạp, với ngưỡng $c + 1$ dưới $\lambda$, cho kết quả.
:::

::: lean prop:ulc-shift
:::

## Trở lại với tên

Để in ra một hạng thức có chỉ số, mỗi $\lambda$ lại cần một tên. Gói giữ tên mà mỗi $\lambda$ từng có, như một gợi ý. Phép dịch đi và dịch về là một thuật toán.

::: algorithm alg:ulc-parse (Phân tích, dịch và in ra) {lean="none: thuật toán đọc và in các chuỗi, và Lean chưa có bộ phân tích cú pháp hay bộ in cho các hạng thức"}
1. đầu vào: một hạng thức có tên $M$ dưới dạng một xâu
2. phân tích $M$ thành cây của nó, với các quy ước về dấu ngoặc của @sec:ulc-terms
3. dịch cây sang chỉ số theo @def:ulc-de-bruijn, giữ danh sách $\Gamma$ các tên của các nút $\lambda$ phía trên vị trí hiện tại
4. để in ra một hạng thức có chỉ số, duyệt cây của nó với một danh sách các tên đã gán cho các nút $\lambda$ phía trên
5. tại một $\lambda$ lấy gợi ý của nó, và thêm một dấu phẩy trên trong khi gợi ý là tên của một biến xuất hiện trong thân và bị ràng buộc bên ngoài $\lambda$ này hoặc tự do
6. tại một chỉ số $i$ in ra tên thứ $i$ tính từ cuối danh sách
:::

```go file=examples/F7/ulc/term.go region=toindex
// ToIndex translates a named term to indices. A variable bound by the k-th
// enclosing λ, counted from 0 at the nearest, gets the index k; a free
// variable keeps its name.
func ToIndex(m *Named) *Term { return toIndex(m, nil) }

func toIndex(m *Named, env []string) *Term {
    switch m.Kind {
    case Var:
        for k := len(env) - 1; k >= 0; k-- {
            if env[k] == m.Name {
                return &Term{Kind: Var, Index: len(env) - 1 - k, Name: m.Name}
            }
        }
        return F(m.Name)
    case Lam:
        return LN(m.Name, toIndex(m.Body, append(env[:len(env):len(env)], m.Name)))
    }
    return A(toIndex(m.Fun, env), toIndex(m.Arg, env))
}

```

```go file=examples/F7/ulc/term.go region=tonamed
// ToNamed translates a term with indices back to names. Each λ takes its hint
// (or x when it has none), with primes added until the name differs from
// every name that the body uses for another variable, free or bound
// outside. So no variable is captured, and ToIndex(ToNamed(m)) equals m.
func ToNamed(m *Term) *Named { return toNamed(m, nil) }

func toNamed(m *Term, env []string) *Named {
    switch m.Kind {
    case Var:
        if m.Index >= len(env) {
            panic(fmt.Sprintf("loose index %d", m.Index))
        }
        return NVar(env[len(env)-1-m.Index])
    case Free:
        return NVar(m.Name)
    case Lam:
        x := m.Name
        if x == "" {
            x = "x"
        }
        used := outside(m.Body, 0, env)
        for used[x] {
            x += "'"
        }
        return NLam(x, toNamed(m.Body, append(env[:len(env):len(env)], x)))
    }
    return NApp(toNamed(m.Fun, env), toNamed(m.Arg, env))
}

// outside gives the names that the body of a λ at depth d prints for the
// variables it does not bind itself.
func outside(m *Term, d int, env []string) map[string]bool {
    out := map[string]bool{}
    var walk func(m *Term, d int)
    walk = func(m *Term, d int) {
        switch m.Kind {
        case Var:
            if k := m.Index - d - 1; k >= 0 && k < len(env) {
                out[env[len(env)-1-k]] = true
            }
        case Free:
            out[m.Name] = true
        case Lam:
            walk(m.Body, d+1)
        case App:
            walk(m.Fun, d)
            walk(m.Arg, d)
        }
    }
    walk(m, d)
    return out
}

```

Phép thử `TestRoundTrip` kiểm tra, trên hai mươi hạng thức của @sec:ulc-strategies, rằng một hạng thức đã in ra được đọc lại thành chính nó và rằng phép dịch sang tên rồi dịch về cho cùng hạng thức có chỉ số.

::: theorem thm:ulc-de-bruijn (Tên và chỉ số) {lean="none: chỉ phần 1 là trong tầm tay; phần 2, rằng phép thế giao hoán với phép dịch de Bruijn, cần một chứng minh dài trên hai cú pháp"}
1. Với các hạng thức có tên $M$ và $N$, $M =_\alpha N$ khi và chỉ khi $\ulcorner M \urcorner = \ulcorner N \urcorner$.
2. Phép thế giao hoán với phép dịch: với các hạng thức có tên $M$, $N$ và một biến $x$,
$$ \ulcorner M[x := N] \urcorner = \mathrm{shift}^{-1}_0\big(\ulcorner M \urcorner_{x}[0 := \mathrm{shift}^1_0(\ulcorner N \urcorner)]\big). $$
:::

Phần 2 nói rằng bước $(\lambda x.M) N \to M[x := N]$ trên tên và bước @eq:ulc-beta-indices trên chỉ số cho cùng một hạng thức. Vậy lý thuyết của các mục tiếp theo có thể làm theo dạng nào cũng được.

::: proof
Ta chứng minh phần 1 và để phần 2 cho @exr:ulc-de-bruijn-proof. Ta chứng minh, bằng quy nạp theo kích thước của $M$, rằng $M =_\alpha N$ khi và chỉ khi $\ulcorner M \urcorner_\Gamma = \ulcorner N \urcorner_\Gamma$, cho mọi danh sách $\Gamma$ cùng lúc. Các biến và các phép áp dụng suy ra từ các điều kiện 1 và 2 của @def:ulc-alpha và @def:ulc-de-bruijn. Với $\lambda x.P$ và $\lambda y.Q$, cho $z$ là một biến không xuất hiện trong cả hai hạng thức lẫn trong $\Gamma$. Đổi tên một biến ràng buộc và các lần xuất hiện của nó thành một biến không xuất hiện ở đâu cả không làm thay đổi các chỉ số, nên
$$ \ulcorner \lambda x.P \urcorner_\Gamma = \lambda.\ulcorner P \urcorner_{\Gamma, x} = \lambda.\ulcorner P\{z/x\} \urcorner_{\Gamma, z}, $$
và tương tự cho $\lambda y.Q$. Vậy các phép dịch bằng nhau khi và chỉ khi $\ulcorner P\{z/x\} \urcorner_{\Gamma, z} = \ulcorner Q\{z/y\} \urcorner_{\Gamma, z}$, điều mà theo giả thiết quy nạp đúng khi và chỉ khi $P\{z/x\} =_\alpha Q\{z/y\}$, tức là, theo điều kiện 3 của @def:ulc-alpha, khi và chỉ khi $\lambda x.P =_\alpha \lambda y.Q$.
:::

Phép thử `TestSubstNamedAgrees` kiểm tra phần 2 của @thm:ulc-de-bruijn với mọi hạng thức $M$ có kích thước tới $5$ với các biến tự do trong số $x$ và $y$, với bốn cách chọn $N$. De Bruijn đã viết ra các chỉ số cho Automath, một trong những bộ kiểm tra chứng minh đầu tiên [@debruijn1972], cũng là de Bruijn của [[de-bruijn-criterion|tiêu chuẩn de Bruijn]] trong F4. Nhân kiểm tra của Lean (@def:tac-proof-kernel) lưu một biến ràng buộc là `bvar i`, với chỉ số $i$ của mục này, và một biến tự do là `fvar` với một tên duy nhất. Cách trộn chỉ số cho các biến ràng buộc với tên cho các biến tự do này được gọi là locally nameless.

```lean
import Lean
open Lean Elab Term Meta in
#eval show TermElabM Unit from do
  let e ← instantiateMVars (← elabTerm (← `(fun (f : Nat → Nat) (x : Nat) => f x)) none)
  IO.println (repr e.bindingBody!.bindingBody!)
```

```text
Lean.Expr.app (Lean.Expr.bvar 1) (Lean.Expr.bvar 0)
```

Các tên `f` và `x` chỉ được giữ như gợi ý để in ra, như trong gói; thân `f x` là `app (bvar 1) (bvar 0)`.

::: check chk:ulc-de-bruijn
1. Hãy dịch $\lambda x.\lambda y.y x$ và $\lambda f.\lambda x.f(f x)$ sang chỉ số.
2. Hãy dịch $\lambda.\lambda.0\,(1\,0)$ trở lại thành tên.
3. Hãy tính $\mathrm{shift}^2_1(\lambda.0\,1\,2)$.
:::
