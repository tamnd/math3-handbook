---
title: "Kiểm tra kiểu với kiểu phụ thuộc"
source: content/F7-type-theory/07-dependent-types/06-dept-checking.md
source_hash: "25c5b0b0"
translator: agent
reviewed_by: ""
---

Với kiểu phụ thuộc, một kiểu có thể chứa một hạng thức tính toán được, nên bộ kiểm tra không thể so sánh các kiểu theo cú pháp. Nó phải quyết định điều mà Lean gọi là đẳng thức định nghĩa (@def:typ-definitional-equality).

::: definition def:dept-conversion (Phép chuyển đổi)
Cố định một chữ ký gồm các hằng và các định nghĩa $c := d$. Phép chuyển đổi $A \equiv B$ là quan hệ tương đẳng nhỏ nhất trên các hạng thức chứa quy tắc β, các quy tắc $\mathrm{fst}\,(a, b) \to a$ và $\mathrm{snd}\,(a, b) \to b$, phép xóa $(t : A) \to t$ một chú thích kiểu (định nghĩa bên dưới), và quy tắc δ $c \to d$ cho mỗi định nghĩa. Ký hiệu $\twoheadrightarrow$ là bao đóng phản xạ và bắc cầu của các bước này. **Quy tắc chuyển đổi** là
$$ \dfrac{\Gamma \vdash t : A \quad \Gamma \vdash B : s \quad A \equiv B}{\Gamma \vdash t : B}\ \mathrm{conversion} $$
:::

::: lean def:dept-conversion
:::

Khi không có kiểu Σ và không có định nghĩa, $\equiv$ là đẳng thức β, và đây chính là quy tắc chuyển đổi của @def:dept-pts. @fig:dept-conversion cho thấy một phán đoán cần đến nó.

::: figure fig:dept-conversion {fig=f7-dept-conversion width=1.0}
Một phán đoán cần đến quy tắc chuyển đổi. Kiểu mong đợi được chuẩn hóa bằng một bước β, kiểu của hạng thức được suy ra, và hai dạng chuẩn tắc bằng nhau sai khác tên các biến bị buộc.
:::

Một hệ kiểu thuần là có tính hàm nếu $s : s'$ và $s : s''$ cho $s' = s''$, và các quy tắc $(s_1, s_2, s_3)$ và $(s_1, s_2, s_3')$ cho $s_3 = s_3'$. Kết luận của quy tắc chuyển đổi có cùng hạng thức với tiền đề của nó, nên bộ kiểm tra phải biết dùng nó ở đâu, và phải quyết định được $A \equiv B$. Định lý dưới đây giải quyết vấn đề thứ hai, còn kiểm tra kiểu hai chiều giải quyết vấn đề thứ nhất.

::: theorem thm:dept-decidable (Quyết định phép chuyển đổi) {lean="none: chứng minh cần tính hợp lưu của phép rút gọn beta trên mọi hạng thức và tính chuẩn hóa của các hạng thức có kiểu, những việc dài"}
1. Các bước của @def:dept-conversion là hợp lưu, và $A \equiv B$ đúng khi và chỉ khi $A$ và $B$ rút gọn về một hạng thức chung.
2. Nếu $A$ và $B$ chuẩn hóa mạnh, thì $A \equiv B$ đúng khi và chỉ khi các dạng chuẩn tắc của chúng bằng nhau sai khác tên các biến bị buộc. Do đó phép chuyển đổi quyết định được trên các hạng thức chuẩn hóa mạnh.
3. Trong một hệ kiểu thuần có tính hàm mà các hạng thức có kiểu của nó chuẩn hóa mạnh, chẳng hạn mỗi đỉnh của khối lập phương λ, phán đoán $\Gamma \vdash t : A$ quyết định được.
:::

::: proof
Với phần 1, không có hai vế trái nào của các bước chồng lên nhau, và không vế trái nào dùng một biến hai lần. Nên phương pháp rút gọn song song của Chương 1 vẫn áp dụng được (@lem:ulc-parallel, @thm:ulc-church-rosser): phép rút gọn song song rút gọn cùng lúc một tập bất kỳ các redex β, các phép chiếu của cặp và các hằng, và phép khai triển đầy đủ của nó có tính chất tam giác. Vậy $\twoheadrightarrow$ hợp lưu. Nếu $A \equiv B$ qua một chuỗi các bước tiến hoặc lùi, quy nạp theo độ dài chuỗi cùng với tính hợp lưu cho một hạng thức rút gọn chung. Chiều ngược lại là hiển nhiên.

Với phần 2, các dạng chuẩn tắc $A'$ và $B'$ tồn tại, và chúng duy nhất nhờ tính hợp lưu (@prop:ulc-unique-normal-form). Nếu $A \equiv B$, phần 1 cho một hạng thức rút gọn chung $C$, và dạng chuẩn tắc của $C$ là một dạng chuẩn tắc của $A$ và của $B$, nên $A' = B'$ sai khác tên biến bị buộc. Chiều ngược lại đúng vì $A \equiv A' = B' \equiv B$. Mọi chiến lược đều đạt tới các dạng chuẩn tắc, nên phép thử dừng.

Với phần 3, chạy @alg:dept-pts với $\equiv$ thay cho đẳng thức β. Mỗi bước là một trường hợp của bổ đề sinh (@lem:dept-pts-basic), nên thuật toán trả về một kiểu của $t$ khi $t$ có kiểu. Nó chỉ chuẩn hóa kiểu của các hạng thức có kiểu, và các kiểu này đều có kiểu, nên nó dừng theo phần 2. Trong một hệ có tính hàm, mỗi hạng thức có một kiểu duy nhất sai khác $\equiv$ [@barendregt1992], nên $\Gamma \vdash t : A$ đúng khi và chỉ khi $A$ là một loại hoặc một hạng thức có kiểu và kiểu tìm được chuyển đổi được với $A$. Các đỉnh của khối lập phương λ có tính hàm và chuẩn hóa mạnh theo @thm:dept-coc-sn.
:::

Bộ kiểm tra của chương này là $\lambda C$, với các loại $\mathrm{Type} : \mathrm{Kind}$, và các kiểu Σ trên $\mathrm{Type}$. Chứng minh phần 3 của @thm:dept-decidable chỉ chuyển sang được cho nó nếu các hạng thức có kiểu của nó chuẩn hóa mạnh, và ở đây ta không chứng minh điều đó.

::: remark rem:dept-sn-hypothesis (Giả thiết chuẩn hóa mạnh)
Trong mục này ta lấy làm giả thiết rằng mọi hạng thức có kiểu của $\lambda C$ với các kiểu Σ trên $\mathrm{Type}$ đều chuẩn hóa mạnh. Khi không có các kiểu Σ, đây là @thm:dept-coc-sn [@coquand1988]. Luo chứng minh tính chuẩn hóa mạnh cho phép tính các cấu trúc mở rộng, hệ thêm các kiểu Σ vào $\lambda C$ trên một tháp các vũ trụ vị từ nằm trên loại phi vị từ [@luo1994]. Các kiểu Σ của ta nằm ngay trên loại phi vị từ $\mathrm{Type}$, một trường hợp mà định lý của ông không bao hàm. Vì vậy tính quyết định được của việc kiểm tra kiểu và tính dừng của bộ kiểm tra dưới đây dựa trên giả thiết này.
:::

## Kiểm tra và suy luận kiểu

Phần 3 của @thm:dept-decidable cần miền của mỗi λ. **Kiểm tra kiểu hai chiều** có hai phán đoán: trong chế độ suy ra, $\Gamma \vdash t \Rightarrow A$, kiểu được rút ra từ hạng thức, còn trong chế độ kiểm tra, $\Gamma \vdash t \Leftarrow A$, kiểu được cho trước. Một λ và một cặp được kiểm tra, nên chúng không cần miền. Các hạng thức kiểm tra được $c$ và các hạng thức suy ra được $e$ là
$$ c ::= \lambda x.\,c \mid (c, c) \mid e, \qquad e ::= x \mid e\,c \mid \mathrm{fst}\,e \mid \mathrm{snd}\,e \mid (c : e) \mid \mathrm{Type} \mid \Pi x{:}e.\,e \mid \Sigma x{:}e.\,e. $$
Hạng thức $(c : A)$ là một chú thích kiểu. Các quy tắc là
$$ \begin{gathered} \dfrac{x : A \in \Gamma}{\Gamma \vdash x \Rightarrow A} \qquad \dfrac{\Gamma \vdash A \Rightarrow s \quad \Gamma \vdash c \Leftarrow A}{\Gamma \vdash (c : A) \Rightarrow A} \\[8pt] \dfrac{\Gamma \vdash e \Rightarrow \Pi x{:}A.B \quad \Gamma \vdash c \Leftarrow A}{\Gamma \vdash e\,c \Rightarrow B[x := c]} \qquad \dfrac{\Gamma \vdash e \Rightarrow \Sigma x{:}A.B}{\Gamma \vdash \mathrm{snd}\,e \Rightarrow B[x := \mathrm{fst}\,e]} \end{gathered} $$ {#eq:dept-infer}
cho chế độ suy ra, với quy tắc cho $\mathrm{fst}$ tương tự quy tắc cuối, các quy tắc cho $\mathrm{Type}$ và Π như trong @def:dept-pts và cho Σ như trong @def:dept-sigma, và
$$ \dfrac{\Gamma, x : A \vdash c \Leftarrow B}{\Gamma \vdash \lambda x.\,c \Leftarrow \Pi x{:}A.B} \qquad \dfrac{\Gamma \vdash c_1 \Leftarrow A \quad \Gamma \vdash c_2 \Leftarrow B[x := c_1]}{\Gamma \vdash (c_1, c_2) \Leftarrow \Sigma x{:}A.B} \qquad \dfrac{\Gamma \vdash e \Rightarrow A' \quad A' \equiv A}{\Gamma \vdash e \Leftarrow A} $$ {#eq:dept-check}
cho chế độ kiểm tra. Các kiểu được giữ ở dạng chuẩn tắc, nên tiền đề $e \Rightarrow \Pi x{:}A.B$ có nghĩa là kiểu tìm được cho $e$ chuẩn hóa về một kiểu Π. @fig:dept-modes vẽ các quy tắc này.

::: figure fig:dept-modes {fig=f7-dept-modes width=1.0}
Các quy tắc hai chiều. Quy tắc cuối đổi chế độ: nó suy ra một kiểu, so sánh với kiểu cho trước, và là chỗ duy nhất dùng quy tắc chuyển đổi.
:::

Với $c$ được kiểm tra theo $A$, ký hiệu $c^A$ là hạng thức trong đó mỗi λ nhận miền của kiểu Π mà nó được kiểm tra theo, và mỗi chú thích kiểu $(c : A)$ trở thành $c$.

::: theorem thm:dept-bidirectional (Kiểm tra hai chiều là đúng đắn và đầy đủ) {lean="none: thư viện này chỉ có tính đúng đắn, chưa có tính đầy đủ"}
1. Tính đúng đắn: nếu $\Gamma \vdash e \Rightarrow A$, thì $\Gamma \vdash e^* : A$, và nếu $\Gamma \vdash c \Leftarrow A$ với $A$ là một kiểu, thì $\Gamma \vdash c^A : A$. Ở đây $e^*$ là $e$ với các miền được điền theo phép suy dẫn, và trong một kiểu, một hạng thức kiểm tra được $c$ đại diện cho $c^A$.
2. Tính đầy đủ: cho $t$ là một hạng thức ở dạng chuẩn tắc với $\Gamma \vdash t : A$, và cho $t^\circ$ là $t$ đã bỏ đi miền của các λ. Khi đó $\Gamma \vdash t^\circ \Leftarrow A'$ với mọi $A' \equiv A$.
:::

::: proof
Phần 1 chứng minh bằng quy nạp theo phép suy dẫn. Một biến dùng quy tắc khởi đầu và làm yếu. Với λ, giả thiết quy nạp cho $\Gamma, x : A \vdash c^B : B$, và quy tắc trừu tượng hóa cho $\Gamma \vdash \lambda x{:}A.\,c^B : \Pi x{:}A.B$. Với một phép áp dụng, phép chuyển đổi biến kiểu của $e^*$ thành $\Pi x{:}A.B$, và quy tắc áp dụng cho $\Gamma \vdash e^*\,c^A : B[x := c^A]$. Một chú thích kiểu là hiển nhiên. Phép đổi chế độ chính là quy tắc chuyển đổi. Với một cặp, các giả thiết quy nạp và $\Sigma\mathrm{I}$ cho kiểu $\Sigma x{:}A.B$. Một phép chiếu tương tự một phép áp dụng.

Với phần 2, một hạng thức chuẩn tắc là một λ, một cặp, một loại, một kiểu Π, một kiểu Σ, hoặc một hạng thức trung tính. Một hạng thức trung tính có dạng $h\,u_1 \cdots u_n$ với $h$ là một biến và mỗi $u_i$ là một đối số hoặc một phép chiếu. Bằng quy nạp theo $t$, ta chứng minh thêm rằng một $t$ trung tính với $\Gamma \vdash t : A$ suy ra được một kiểu $A'' \equiv A$. Với một biến, bổ đề sinh cho $x : B \in \Gamma$ với $B \equiv A$, và quy tắc cho biến suy ra $B$. Với một hạng thức trung tính $f\,u$, giả thiết quy nạp suy ra một kiểu $C$ cho $f$, và bổ đề sinh cho $C \equiv \Pi x{:}D.E$ với $\Gamma \vdash u : D$ và $A \equiv E[x := u]$. Một hạng thức rút gọn chung của $C$ và $\Pi x{:}D.E$ (@thm:dept-decidable) là một kiểu Π, nên $C$ chuẩn hóa về một $\Pi x{:}D'.E'$ nào đó, và tính đơn ánh cho $D' \equiv D$ và $E' \equiv E$. Giả thiết quy nạp kiểm tra được $u^\circ \Leftarrow D'$, nên quy tắc áp dụng suy ra $E'[x := u]$, chuyển đổi được với $A$. Với $t = \lambda x{:}B.b$, bổ đề sinh cho $A' \equiv A \equiv \Pi x{:}B.E$ với $\Gamma, x : B \vdash b : E$, nên như trên, dạng chuẩn tắc của $A'$ là $\Pi x{:}B'.E'$ với $B' \equiv B$ và $E' \equiv E$. Phép chuyển đổi trong ngữ cảnh cho $\Gamma, x : B' \vdash b : E$, giả thiết quy nạp cho $b^\circ \Leftarrow E'$ ở đó, và quy tắc của λ áp dụng được. Một hạng thức trung tính suy ra một kiểu $A''$ với $A'' \equiv A \equiv A'$, và phép đổi chế độ áp dụng được. Bổ đề sinh và tính đơn ánh đúng cho kiểu Σ với cùng các chứng minh, nên một cặp tương tự một λ, và một phép chiếu tương tự một phép áp dụng. Các loại, các kiểu Π và các kiểu Σ tương tự các hạng thức trung tính.
:::

Một hạng thức không chuẩn tắc cần chú thích kiểu: trong $(\lambda x.\,x)\,\mathrm{zero}$ λ ở đầu chỉ có thể được kiểm tra, nhưng $(\lambda x.\,x : \mathrm{Nat} \to \mathrm{Nat})\,\mathrm{zero}$ suy ra $\mathrm{Nat}$.

::: algorithm alg:dept-check (Kiểm tra hai chiều cho Π và Σ) {lean="none: các hạng thức trong Lean không có kiểu Sigma, không có cặp và không có chữ ký"}
Đầu vào: một chữ ký, một ngữ cảnh, và $c$ cùng một kiểu $A$, hoặc $e$. Đầu ra: thành công hoặc kiểu của $e$, kèm một nhật ký các chế độ, hoặc quy tắc đầu tiên thất bại.

1. Để kiểm tra $c \Leftarrow A$: nếu $c$ là một λ và $A$ là một kiểu Π, hoặc $c$ là một cặp và $A$ là một kiểu Σ, dùng quy tắc của @eq:dept-check. Ngược lại, suy ra $c \Rightarrow A'$ và thử $A' \equiv A$.
2. Để suy ra $e \Rightarrow {?}$: dùng quy tắc của @eq:dept-infer cho dạng ngoài cùng của $e$, và thất bại nếu $e$ là một λ hoặc một cặp.
3. Để thử $A' \equiv A$: tính cả hai dạng chuẩn tắc bằng @alg:dept-nbe và so sánh chúng sai khác tên các biến bị buộc.
:::

Chế độ kiểm tra của `check.go` giữ các kiểu dưới dạng giá trị của @alg:dept-nbe; `conv` đọc ngược hai giá trị rồi so sánh chúng bằng `Alpha`.

```go file=examples/F7/dept/check.go region=dept-check
// Check is the mode ⇐: it tests t against the type a. A λ goes under a Π
// and a pair goes into a Σ; any other term changes mode, and its inferred
// type must be convertible with a.
func (k *Checker) Check(t Term, a Value) error {
    k.Log = append(k.Log, fmt.Sprintf("%scheck %s ⇐ %s", strings.Repeat("  ", k.depth), Show(t), k.show(a)))
    k.depth++
    defer func() { k.depth-- }()
    switch t := t.(type) {
    case *Lam:
        pi, ok := a.(*VPi)
        if ok && t.A == nil {
            x, done := k.bind(t.X, pi.A)
            defer done()
            return k.Check(t.Body, pi.B(x))
        }
    case *Pair:
        if sg, ok := a.(*VSigma); ok {
            if err := k.Check(t.L, sg.A); err != nil {
                return err
            }
            return k.Check(t.R, sg.B(k.eval(t.L)))
        }
    }
    b, err := k.Infer(t)
    if err != nil {
        return err
    }
    return k.conv(b, a)
}

```

Một cặp có phần thứ hai sai độ dài sẽ thất bại ở bước đổi chế độ:

```text
check (zero, nil) ⇐ Σ(n : Nat). Vec (succ n)
  check zero ⇐ Nat
    infer zero ⇒ Nat
    conv Nat ≡ Nat
  check nil ⇐ Vec (succ zero)
    infer nil ⇒ Vec zero
    conv Vec zero ≢ Vec (succ zero)
dept: Vec zero and Vec (succ zero) are not convertible
```

## Chuẩn hóa bằng tính giá trị

**Chuẩn hóa bằng tính giá trị** gán cho một hạng thức một nghĩa trong ngôn ngữ chủ rồi đọc ngược nó thành một hạng thức chuẩn tắc. Một λ trở thành một bao đóng Go, nên ngôn ngữ chủ thực hiện mỗi bước β. Một giá trị là một bao đóng, một cặp, một loại, một kiểu Π hoặc kiểu Σ, hoặc một giá trị trung tính có một biến ở đầu.

::: algorithm alg:dept-nbe (Chuẩn hóa bằng tính giá trị) {lean="none: phép định giá thành các bao đóng cần một miền giá trị, mà Lean chưa định nghĩa"}
Đầu vào: một hạng thức $t$ và một giá trị cho mỗi biến tự do. Đầu ra: dạng chuẩn tắc của $t$.

1. Tính giá trị. Một biến nhận giá trị của nó, và một hằng được định nghĩa nhận giá trị của định nghĩa của nó. Một λ trở thành một bao đóng tính giá trị của thân với đối số của nó được thêm vào. Với $f\,a$, gọi bao đóng của $f$ trên giá trị của $a$, hoặc dựng một phép áp dụng trung tính nếu $f$ không cho bao đóng. Các phép chiếu tương tự, và một chú thích kiểu $(c : A)$ có giá trị như $c$.
2. Đọc ngược. Với một bao đóng, gọi nó trên một biến trung tính mới $y$, đọc ngược kết quả $N$, và trả về $\lambda y.\,N$; các kiểu Π và kiểu Σ tương tự. Các giá trị khác được đọc ngược từng phần.
:::

Các trường hợp chính của phép tính giá trị là

```go file=examples/F7/dept/nbe.go region=dept-eval
case *Lam:
    var a Value
    if t.A != nil {
        a = Eval(env, t.A)
    }
    return &VLam{t.X, a, func(v Value) Value { return Eval(env.Extend(t.X, v), t.Body) }}
case *App:
    return Apply(Eval(env, t.F), Eval(env, t.Arg))
```

trong đó `Apply` gọi bao đóng của một `VLam` và dựng một `NApp` trên mọi giá trị khác. Phép đọc ngược `Quote` giữ tập `used` các tên đang dùng, và các trường hợp cho bao đóng và phép áp dụng là

```go file=examples/F7/dept/nbe.go region=dept-quote
under := func(x string, f func(Value) Value) (string, Term) {
    y := Fresh(used, x)
    used[y] = true
    defer delete(used, y)
    return y, Quote(used, f(&NVar{y}))
}
switch v := v.(type) {
case *VLam:
    var a Term
    if v.A != nil {
        a = Quote(used, v.A)
    }
    y, b := under(v.X, v.F)
    return &Lam{y, a, b}
case *NApp:
    return &App{Quote(used, v.F), Quote(used, v.Arg)}
```

và `Normalize` tính giá trị rồi đọc ngược. @fig:dept-nbe theo dõi hạng thức đầu tiên trong bốn hạng thức sau; hạng thức thứ ba cho thấy một phép đổi tên tránh bắt biến:

```text
(λf x. f (f x)) (λy. succ y)  ⇝  λx. succ (succ x)
λp. (snd p, fst p)  ⇝  λp. (snd p, fst p)
(λx y. x) y  ⇝  λy'. y
fst ((λz. z), w) a  ⇝  a
```

::: figure fig:dept-nbe {fig=f7-dept-nbe width=1.0}
Chuẩn hóa bằng tính giá trị của $(\lambda f\,x.\,f\,(f\,x))\,(\lambda y.\,\mathrm{succ}\,y)$. Phép tính giá trị cho một bao đóng. Phép đọc ngược gọi nó trên một biến mới $x$, được giá trị trung tính $\mathrm{succ}\,(\mathrm{succ}\,x)$, và đọc ngược giá trị đó dưới $\lambda x$.
:::

::: proposition prop:dept-nbe (Chuẩn hóa bằng tính giá trị là đúng) {lean="none: chứng minh cần một mô hình của chuẩn hóa bằng định giá, một việc dài"}
Cho $t$ là một hạng thức chuẩn hóa mạnh. Khi đó @alg:dept-nbe trên $t$, với mỗi biến tự do được gửi tới chính nó như một giá trị trung tính, dừng và trả về dạng chuẩn tắc của $t$ sai khác tên các biến bị buộc.
:::

::: proof
Đọc mỗi giá trị $v$ như một hạng thức $\lceil v \rceil$. Một bao đóng tính giá trị của $b$ trong $\rho$ mở rộng thêm $x$ là $(\lambda x.\,b)[\rho]$, trong đó $[\rho]$ đặt hạng thức của $\rho(y)$ vào mỗi $y$ tự do, còn các giá trị khác được đọc từng phần. Thứ nhất, nếu phép tính giá trị của $u$ trong $\rho$ cho $v$, thì $u[\rho] \twoheadrightarrow \lceil v \rceil$. Chứng minh bằng quy nạp theo phép tính giá trị, và trường hợp chính là $u = f\,a$ trong đó $f$ cho một bao đóng của $\lambda x.\,b$ trong $\sigma$, $a$ cho $w$, và lời gọi cho $v$. Khi đó $u[\rho] \twoheadrightarrow ((\lambda x.\,b)[\sigma])\,\lceil w \rceil$, một bước β cho $b[\sigma, x := \lceil w \rceil]$, và giả thiết quy nạp cho $\twoheadrightarrow \lceil v \rceil$. Với $u = (c : A)$, một bước xóa cho $c[\rho]$. Thứ hai, kết quả đọc ngược $N$ của $v$ thỏa $\lceil v \rceil \twoheadrightarrow N$: với một bao đóng, đây là khẳng định thứ nhất dưới $\lambda y$, vì $(\lambda x.\,b)[\rho] = \lambda y.\,b[\rho, x := y]$ sai khác tên biến bị buộc. Và $N$ chuẩn tắc, vì một giá trị trung tính có một biến ở đầu. Vậy $t \twoheadrightarrow N$ với $N$ chuẩn tắc, và $N$ là dạng chuẩn tắc của $t$ nhờ tính hợp lưu. Về tính dừng, các lời gọi bao đóng, các phép chiếu của cặp, các chú thích kiểu bị xóa và các hằng được mở ra trong một lần chạy tạo thành một dãy rút gọn xuất phát từ $t$, và dãy này hữu hạn. Giữa hai bước như vậy, lần chạy chỉ làm một số bị chặn các bước khác.
:::

Tính chuẩn hóa mạnh là cần thiết: phép tính giá trị tính mỗi đối số trước, nên trên $(\lambda x.\,y)\,\Omega$ nó không dừng (@prop:ulc-omega). Bộ kiểm tra chỉ chuẩn hóa các hạng thức có kiểu, và chúng chuẩn hóa mạnh theo @rem:dept-sn-hypothesis, nên `conv` quyết định phép chuyển đổi theo phần 2 của @thm:dept-decidable.

::: check chk:dept-checking
1. Vì sao quy tắc chuyển đổi không theo cú pháp?
2. Trong $\lambda x.\,x$, $x\,y$ và $(\lambda x.\,x : A \to A)$, hạng thức nào suy ra được kiểu?
3. Phép đọc ngược giá trị của $\lambda x.\,x$ trả về gì, nếu tên $x$ đang được dùng?
:::
