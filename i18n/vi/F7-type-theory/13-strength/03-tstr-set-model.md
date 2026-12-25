---
title: Mô hình tập hợp
source: content/F7-type-theory/13-strength/03-tstr-set-model.md
source_hash: "b0232217"
translator: agent
reviewed_by: ""
---

Phương pháp thứ hai của @sec:tstr-ways diễn giải các kiểu như các tập hợp. Mục này chứng minh một mô hình như vậy là đúng đắn, kiểm tra các tiên đề của Lean trong mô hình đó, và tính mô hình trên một tập hữu hạn.

## Kiểu như tập hợp

::: definition def:tstr-set-model (Mô hình tập hợp)
Một **mô hình tập hợp** của một lý thuyết kiểu gán cho mỗi ngữ cảnh $\Gamma$ một tập $[\![\Gamma]\!]$ các môi trường, cho mỗi kiểu $A$ trong $\Gamma$ một tập $[\![A]\!]\gamma$ với mỗi $\gamma \in [\![\Gamma]\!]$, và cho mỗi hạng thức $\Gamma \vdash t : A$ một phần tử $[\![t]\!]\gamma \in [\![A]\!]\gamma$. Các hạng thức bằng nhau theo định nghĩa phải có giá trị bằng nhau. Các kiểu Π, λ và phép áp dụng được đọc là
$$ [\![\Pi x{:}A.B]\!]\gamma = \prod_{a \in [\![A]\!]\gamma} [\![B]\!](\gamma, a) , \qquad [\![\lambda x{:}A.\,t]\!]\gamma = \bigl( a \mapsto [\![t]\!](\gamma, a) \bigr) , \qquad [\![f\,u]\!]\gamma = [\![f]\!]\gamma\,\bigl([\![u]\!]\gamma\bigr) , $$ {#eq:tstr-pi}
trong đó tích là tập mọi hàm $g$ trên $[\![A]\!]\gamma$ có $g(a) \in [\![B]\!](\gamma, a)$ với mỗi $a$.
:::

::: lean def:tstr-set-model
:::

Trong mô hình tập hợp của Lean, `Nat` là tập $\mathbb{N}$ và $\bot$ là $\emptyset$. Một mệnh đề là một tập hợp có nhiều nhất một phần tử, nên `Prop` là tập $\{\emptyset, \{\emptyset\}\}$ gồm hai giá trị chân lý, và mỗi chứng minh có giá trị $\emptyset$. Mọi chứng minh của cùng một mệnh đề có cùng một giá trị, điều này xác nhận tính không phân biệt chứng minh (@prop:univ-irrelevance). Một kiểu Π có đối miền là một mệnh đề cũng là một mệnh đề, nhưng tích của @eq:tstr-pi là một tập các hàm, không phải một giá trị chân lý. Vì vậy Carneiro đọc nó là $\{\emptyset\}$ nếu mọi $[\![B]\!](\gamma, a)$ đều khác rỗng và là $\emptyset$ trong trường hợp ngược lại, và gán cho mỗi λ đi vào một mệnh đề và mỗi phép áp dụng của một chứng minh giá trị $\emptyset$ [@carneiro2019]. `Type u` là tầng $V_{\kappa_u}$ của phân cấp tích lũy tại một bản số không đạt tới được, như trong @sec:univ-sizes. @fig:tstr-set-model minh họa cách đọc một kiểu Π.

::: figure fig:tstr-set-model {fig=f7-tstr-set-model width=1.0}
Một kiểu phụ thuộc trong mô hình tập hợp. Kiểu $A$ là một tập gồm ba phần tử, và phía trên mỗi phần tử $a$ là tập $B(a)$. Một phần tử của $\Pi x{:}A.B$ là một hàm chọn một điểm $g(a)$ trong mỗi tập $B(a)$, được vẽ thành một đường đi qua các cột. Ở đây $|\Pi x{:}A.B| = 2 \cdot 3 \cdot 2 = 12$.
:::

## Tính đúng đắn cho các kiểu đơn giản

Với phép tính có kiểu đơn giản, mô hình cần một tập $X$ cho kiểu cơ sở $o$. Khi đó $[\![o]\!] = X$, và $[\![A \to B]\!]$ là tập mọi hàm từ $[\![A]\!]$ vào $[\![B]\!]$. Một môi trường $\rho$ cho $\Gamma$ gán cho mỗi biến $x : A$ của $\Gamma$ một phần tử $\rho(x) \in [\![A]\!]$. Giá trị của một hạng thức là
$$ [\![x]\!]\rho = \rho(x) , \qquad [\![\lambda x{:}A.\,M]\!]\rho = \bigl( a \mapsto [\![M]\!]\rho[x \mapsto a] \bigr) , \qquad [\![M\,N]\!]\rho = [\![M]\!]\rho\,\bigl([\![N]\!]\rho\bigr) . $$ {#eq:tstr-stlc-value}

::: theorem thm:tstr-set-model (Tính đúng đắn của mô hình tập hợp)
Cho $X$ là một tập hợp, và cho $\rho$ là một môi trường cho $\Gamma$. Trong mảnh → của phép tính có kiểu đơn giản:

1. nếu $\Gamma \vdash M : A$, thì $[\![M]\!]\rho \in [\![A]\!]$;
2. nếu $\Gamma \vdash M : A$ và $M =_{\beta\eta} N$, thì $[\![M]\!]\rho = [\![N]\!]\rho$.
:::

::: proof
Phần 1 chứng minh bằng quy nạp theo phép suy dẫn. Một biến có giá trị $\rho(x) \in [\![A]\!]$. Với $\lambda x{:}A.M$ có kiểu $A \to B$, giả thiết quy nạp cho $[\![M]\!]\rho[x \mapsto a] \in [\![B]\!]$ với mỗi $a \in [\![A]\!]$, nên giá trị là một hàm từ $[\![A]\!]$ vào $[\![B]\!]$. Với $M\,N$, một hàm trong $[\![A \to B]\!]$ áp dụng cho một phần tử của $[\![A]\!]$ là một phần tử của $[\![B]\!]$.

Với phần 2, trước hết ta chứng minh bổ đề thế $[\![M[x := N]]\!]\rho = [\![M]\!]\rho[x \mapsto [\![N]\!]\rho]$, bằng quy nạp theo $M$. Với biến $x$, cả hai vế đều là $[\![N]\!]\rho$, và với một biến khác, cả hai vế đều là $\rho(y)$. Với một phép áp dụng, theo giả thiết quy nạp, cả hai vế đều là phép áp dụng của các giá trị của các phần. Với $\lambda y{:}B.M_1$ trong đó $y$ là biến mới, cả hai vế đều là hàm biến $b$ thành $[\![M_1]\!]\rho[x \mapsto [\![N]\!]\rho][y \mapsto b]$. Hai hàm này bằng nhau tại mỗi $b$, nên chúng là các tập bằng nhau.

Khi đó một bước β ở gốc là $[\![(\lambda x{:}A.M)\,N]\!]\rho = [\![M]\!]\rho[x \mapsto [\![N]\!]\rho] = [\![M[x := N]]\!]\rho$. Một bước η ở gốc là $[\![\lambda x{:}A.\,M\,x]\!]\rho = (a \mapsto [\![M]\!]\rho\,(a)) = [\![M]\!]\rho$, vì $x$ không tự do trong $M$. Một bước bên trong một hạng thức thay đổi một phần, và phần đó giữ giá trị của nó, bằng quy nạp theo vị trí của bước, với các trường hợp ở gốc làm bước cơ sở. Giá trị của cả hạng thức được tính từ giá trị của các phần của nó, và một bước dưới một λ thay đổi hàm tại mỗi đối số theo cùng một phương trình. Vậy mỗi bước bảo toàn giá trị, và $=_{\beta\eta}$ cũng vậy, vì nó là một chuỗi các bước theo cả hai chiều.
:::

::: lean thm:tstr-set-model
:::

Vậy với $X = \emptyset$, mảnh → với một kiểu cơ sở $o$ không có hạng thức đóng nào có kiểu $o$, vì giá trị của nó sẽ là một phần tử của $\emptyset$. Với $X$ khác rỗng, các hạng thức có giá trị khác nhau thì không bằng nhau theo βη. @exr:tstr-set-model-sums thêm tích và tổng.

## Các tiên đề trong mô hình tập hợp

::: proposition prop:tstr-axioms-sound (Các tiên đề của Lean đúng trong mô hình tập hợp) {lean="none: Lean không định nghĩa mô hình tập hợp của Lean"}
Trong mô hình tập hợp của Lean, các kiểu của `propext`, `Classical.choice` và `Quot.sound` có phần tử. Vậy Lean với ba tiên đề này là phi mâu thuẫn nếu mô hình tập hợp tồn tại.
:::

::: proof
Kiểu `a = b` có một phần tử đúng khi $[\![a]\!] = [\![b]\!]$. Kiểu của `propext : (a ↔ b) → a = b` là một kiểu Π đi vào một mệnh đề. Theo cách đọc ở trên, $[\![a \leftrightarrow b]\!]$ khác rỗng đúng khi $[\![a]\!]$ và $[\![b]\!]$ cùng rỗng hoặc cùng khác rỗng. Mỗi tập này là $\emptyset$ hoặc $\{\emptyset\}$, nên khi đó chúng bằng nhau, và $[\![a = b]\!] = \{\emptyset\}$. Vậy kiểu của `propext` có giá trị $\{\emptyset\}$, với phần tử $\emptyset$.

Với `Classical.choice : Nonempty α → α`, tập $[\![\mathrm{Nonempty}\,\alpha]\!]$ là $\{\emptyset\}$ đúng khi $[\![\alpha]\!]$ khác rỗng. Vũ trụ $V_{\kappa_u}$ là một tập hợp, nên theo tiên đề chọn của ZFC, có một hàm $F$ chọn một phần tử $F(A) \in A$ của mỗi $A \in V_{\kappa_u}$ khác rỗng. Ta đọc `Classical.choice` là hàm biến $A$ và chứng minh $\emptyset$ thành $F(A)$. Với `Quot.sound`, ta đọc `Quot r` là tập các lớp của quan hệ tương đương nhỏ nhất chứa $r$, như trong @thm:lkern-quot-sound. Nếu $r\,a\,b$ đúng, thì $a$ và $b$ có cùng một lớp, và đó chính là điều `Quot.sound` phát biểu.

Một hạng thức đóng của $\bot$ dùng ba tiên đề này sẽ có một giá trị trong $[\![\bot]\!] = \emptyset$.
:::

## Một mô hình hữu hạn

Với một tập hữu hạn $X$, mô hình của phép tính có kiểu đơn giản là hữu hạn, và một chương trình có thể tính nó. Nếu $|X| = k$, thì $|[\![o]\!]| = k$ và $|[\![A \to B]\!]| = |[\![B]\!]|^{|[\![A]\!]|}$. Trên hai phần tử, $o \to o$ có $2^2 = 4$ phần tử và $(o \to o) \to o \to o$ có $4^4 = 256$ phần tử. @fig:tstr-finite minh họa bốn hàm đó.

::: figure fig:tstr-finite {fig=f7-tstr-finite width=1.0}
Mô hình trên $X = \{0, 1\}$. Trái, bốn phần tử của $o \to o$: hai hàm hằng, hàm đồng nhất và hàm đổi chỗ, mỗi hàm được vẽ thành các mũi tên từ $X$ tới $X$. Phải, giá trị của các chữ số $0$ tới $5$ tại mỗi hàm trong bốn hàm. Các hàng của $1$, $3$ và $5$ bằng nhau và có cùng một màu tô, còn các hàng của $2$ và $4$ bằng nhau và có một màu tô khác.
:::

::: algorithm alg:tstr-finite-model (Mô hình tập hợp hữu hạn) {lean="none: thuật toán cần một bộ chuẩn hóa cho các hạng thức của mảnh mũi tên và một phép thử giá trị bằng nhau, mà Lean chưa có"}
Đầu vào: một số $k \ge 1$, một ngữ cảnh $\Gamma$ và một hạng thức $\Gamma \vdash M : A$ của mảnh →. Đầu ra: dạng chuẩn tắc của $M$, và một phép kiểm tra rằng $M$ và dạng chuẩn tắc của nó có cùng giá trị.

1. Liệt kê các phần tử của mỗi kiểu: $X = \{0, \ldots, k - 1\}$ cho $o$, và với $A \to B$, mọi bảng giá trị từ danh sách của $A$ vào danh sách của $B$.
2. Tính giá trị của $M$ theo @eq:tstr-stlc-value, với một hàm Go cho mỗi λ.
3. Chuẩn hóa $M$ bằng thủ tục của Chương 2 (@thm:stlc-weak-normalization).
4. Với mỗi môi trường $\rho$ của $\Gamma$, so sánh giá trị của $M$ và giá trị của dạng chuẩn tắc của nó. Hai hàm bằng nhau khi chúng bằng nhau tại mỗi phần tử của danh sách miền xác định của chúng.
:::

```go file=examples/F7/tstr/model.go region=tstr-eval
// Eval gives the value of a term of the → fragment. The list env holds the
// values of the bound variables, the innermost last, and rho holds the
// values of the free variables.
func (s Model) Eval(m *stlc.Tm, env []Value, rho map[string]Value) Value {
    switch m.Kind {
    case ulc.Var:
        return env[len(env)-1-m.Index]
    case ulc.Free:
        return rho[m.Name]
    case ulc.Lam:
        return Fun(func(x Value) Value {
            return s.Eval(m.Body, append(env[:len(env):len(env)], x), rho)
        })
    }
    return s.Eval(m.Fun, env, rho).(Fun)(s.Eval(m.Arg, env, rho))
}
```

Trên các hạng thức của Chương 2, `tstr -k 2 -sound` in ra kiểu, số bước của phép chuẩn hóa, và dạng chuẩn tắc. Mỗi hạng thức đều qua được phép kiểm tra ở bước 4.

```text
I         o → o               0 steps  λx.x
K         o → o → o           0 steps  λx.λy.x
S K I     o → o               5 steps  λz.z
twice f   o → o               1 step   λx.f(fx)
2         (o → o) → o → o     0 steps  λf.λx.f(fx)
add 2 1   (o → o) → o → o     6 steps  λf.λx.f(f(fx))
mult 2 2  (o → o) → o → o     6 steps  λf.λx.f(f(f(fx)))
2 2       (o → o) → o → o     5 steps  λx.λx'.x(x(x(xx')))
2 2 2     (o → o) → o → o    24 steps  λx.λx'.x(x(x(x(x(x(x(x(x(x(x(x(x(x(x(xx')))))))))))))))
```

Mô hình là đúng đắn, nhưng một mô hình hữu hạn không tách được mọi dạng chuẩn tắc. Chữ số $\overline{n}$ của Chương 2 có giá trị $f \mapsto f^n$. Lệnh `tstr -k 2 -table 5` in ra $f^n$ với mỗi $f$ của $o \to o$, viết thành danh sách $f(0)\,f(1)$:

```text
     00 10 01 11
  0  01 01 01 01
  1  00 10 01 11
  2  00 01 01 11
  3  00 10 01 11
  4  00 01 01 11
  5  00 10 01 11
```

Các hàng của $1$, $3$ và $5$ bằng nhau, và các hàng của $2$ và $4$ cũng vậy. Vậy $\overline{2}$ và $2\,2\,2$ có cùng giá trị, mặc dù các dạng chuẩn tắc $\overline{2}$ và $\overline{16}$ của chúng khác nhau.

::: proposition prop:tstr-finite-model (Các chữ số trong một mô hình hữu hạn)
Cho $|X| = k$ và $m < n$. Các chữ số $\overline{m}$ và $\overline{n}$ có cùng giá trị trong mô hình trên $X$ khi và chỉ khi $m \ge k - 1$ và mỗi số $1, \ldots, k$ đều chia hết $n - m$.
:::

::: proof
Cho $f : X \to X$ và $x \in X$. Dãy $x, f(x), f^2(x), \ldots$ đi vào một chu trình có độ dài $d \le k$ nào đó sau nhiều nhất $k - d \le k - 1$ bước. Nếu $m \ge k - 1$ và $d$ chia hết $n - m$, thì $f^m(x)$ nằm trên chu trình, và $f^n(x) = f^{n-m}(f^m(x)) = f^m(x)$. Vậy $f^m = f^n$ với mỗi $f$.

Ngược lại, cho $X = \{0, \ldots, k - 1\}$. Nếu $m < k - 1$, lấy $f(x) = \min(x + 1, k - 1)$. Khi đó $f^m(0) = m$ và $f^n(0) = \min(n, k - 1) \ne m$. Nếu có một $d \le k$ không chia hết $n - m$, lấy hàm $f$ dời $0, 1, \ldots, d - 1$ quanh một chu trình và cố định các điểm còn lại. Khi đó $f^m(0) \ne f^n(0)$.
:::

::: lean prop:tstr-finite-model
:::

Với $k = 3$, quy tắc này tách $\overline{2}$ và $\overline{4}$, nhờ chu trình $0 \mapsto 1 \mapsto 2 \mapsto 0$. Trên một tập vô hạn, mô hình tách mọi chữ số (@exr:tstr-infinite-faithful).

::: check chk:tstr-set-model
1. Vì sao $[\![\mathrm{Prop}]\!] = \{\emptyset, \{\emptyset\}\}$ làm cho mọi chứng minh của một mệnh đề bằng nhau trong mô hình?
2. Theo @prop:tstr-finite-model, số $n > 0$ nhỏ nhất sao cho $\overline{0}$ và $\overline{n}$ có cùng giá trị trên một tập một phần tử là số nào?
:::
