---
title: Đánh số Gödel
source: content/F2-logic/11-incompleteness/01-inc-numbering.md
source_hash: "01102df7"
translator: agent
reviewed_by: ""
---

Một công thức của $\mathcal{L}_A$ là một xâu hữu hạn các ký hiệu, và một phép suy dẫn là một cây hữu hạn các công thức. Để số học có thể nói về chúng, ta gán cho mỗi đối tượng một số, từ đó có thể đọc lại đối tượng. Bất kỳ cách mã hóa nào có tính chất này cũng dùng được. Ta dùng cách mã hóa bằng lũy thừa của các số nguyên tố, vì F1 đã chứng minh rằng sự phân tích thành thừa số nguyên tố là duy nhất (@thm:fundamental-theorem-arithmetic).

## Mã của các dãy

Đặt $p_1 = 2$, $p_2 = 3$, $p_3 = 5$, và tổng quát, cho $p_i$ là số nguyên tố thứ $i$.

::: definition def:inc-godel-number (Số Gödel)
1. *Mã* của một dãy hữu hạn $(a_1, \dots, a_k)$ các số tự nhiên là
$$ \langle a_1, \dots, a_k \rangle = p_1^{a_1 + 1} \, p_2^{a_2 + 1} \cdots p_k^{a_k + 1} , $$
và mã của dãy rỗng là $\langle \rangle = 1$.
2. Mỗi ký hiệu $s$ của các xâu chính thức của $\mathcal{L}_A$ nhận số $\# s$ trong bảng dưới đây. Biến $v_i$ nhận $\# v_i = 17 + i$.
3. **Số Gödel** của một xâu ký hiệu $s_1 s_2 \cdots s_k$ là $\ulcorner s_1 \cdots s_k \urcorner = \langle \# s_1, \dots, \# s_k \rangle$. Đặc biệt, mỗi hạng thức và mỗi công thức đều có một số Gödel.
:::

::: lean def:inc-godel-number
:::

| Ký hiệu | Số | Ký hiệu | Số | Ký hiệu | Số |
|---|---|---|---|---|---|
| $\bot$ | $1$ | $\forall$ | $7$ | $0$ | $12$ |
| $\neg$ | $2$ | $\exists$ | $8$ | $S$ | $13$ |
| $\wedge$ | $3$ | $=$ | $9$ | $+$ | $14$ |
| $\vee$ | $4$ | $($ | $10$ | $\cdot$ | $15$ |
| $\to$ | $5$ | $)$ | $11$ | $<$ | $16$ |
| $\leftrightarrow$ | $6$ | | | $v_i$ | $17 + i$ |

Cách gán số cho các ký hiệu, và qua đó cho các công thức, được gọi là một phép **đánh số Gödel**. Số mũ là $a_i + 1$ chứ không phải $a_i$, để một phần tử $0$ vẫn để lại số nguyên tố của nó trong mã. Khi đó có thể đọc được độ dài của dãy từ mã.

::: example ex:inc-codes (Một vài số Gödel)
1. Công thức $\bot$ có số $\langle 1 \rangle = 2^2 = 4$, và $\neg \bot$ có số $\langle 2, 1 \rangle = 2^3 \cdot 3^2 = 72$.
2. Công thức $0 = 0$ là xâu chính thức $= 0 \, 0$. Số của nó là $\langle 9, 12, 12 \rangle = 2^{10} \cdot 3^{13} \cdot 5^{13} = 1\,992\,903\,750\,000\,000\,000$.
3. Viết $x$ cho $v_0$. Công thức $\neg (S(x) = 0)$ là xâu chính thức $\neg = S v_0 \, 0$, nên số của nó là $\langle 2, 9, 13, 17, 12 \rangle = 2^3 \cdot 3^{10} \cdot 5^{14} \cdot 7^{18} \cdot 11^{13}$, một số có $45$ chữ số. @fig:inc-coding cho thấy phép tính này.
:::

::: figure fig:inc-coding {fig=f2-inc-coding width=0.95}
Số Gödel của $\neg (S(x) = 0)$. Xâu chính thức có năm ký hiệu. Mỗi ký hiệu được tra trong bảng số, số thứ $i$ là $a_i$ trở thành số mũ $a_i + 1$ của số nguyên tố thứ $i$, và tích là số Gödel.
:::

Các số này lớn, nhưng kích thước của chúng không quan trọng. Ta không bao giờ tính tay với chúng ngoài các ví dụ nhỏ. Điều quan trọng là chúng xác định cái mà chúng mã hóa.

::: proposition prop:inc-coding-injective (Cách mã hóa là đơn ánh)
1. Nếu $\langle a_1, \dots, a_k \rangle = \langle b_1, \dots, b_m \rangle$, thì $k = m$ và $a_i = b_i$ với mỗi $i$.
2. Một số $n$ là mã của một dãy khi và chỉ khi $n \geq 1$ và mỗi số trong $p_1, \dots, p_k$ đều chia hết $n$, trong đó $p_k$ là số nguyên tố lớn nhất chia hết $n$.
3. Các xâu khác nhau có các số Gödel khác nhau. Đặc biệt, các công thức khác nhau có các số Gödel khác nhau.
:::

::: proof
1. Số nguyên tố $p_i$ chia hết $\langle a_1, \dots, a_k \rangle$ đúng $a_i + 1$ lần với $i \leq k$, và không chia hết với $i > k$. Theo tính duy nhất của sự phân tích, hai mã có cùng các số nguyên tố với cùng các số mũ. Vậy $k$, số các số nguyên tố chia hết mã, bằng $m$, và $a_i + 1 = b_i + 1$.
2. Một mã có dạng đã nêu, với $p_1, \dots, p_k$ chia hết nó. Ngược lại, nếu $n$ có dạng này, cho $e_i \geq 1$ là số lần $p_i$ chia hết $n$. Khi đó $n = \langle e_1 - 1, \dots, e_k - 1 \rangle$. Với $n = 1$, danh sách các số nguyên tố là rỗng, và $n$ mã hóa dãy rỗng.
3. Các ký hiệu khác nhau có các số khác nhau trong bảng. Hai xâu có cùng số Gödel thì có cùng dãy số ký hiệu theo phần 1, nên chúng là cùng một xâu. Công thức là xâu (@def:fol-formula).
:::

::: lean prop:inc-coding-injective
:::

Phần 2 cho một thủ tục: lần lượt chia $n$ cho $2, 3, 5, \dots$, đếm xem mỗi số nguyên tố chia hết bao nhiêu lần, và dừng khi thương bằng $1$. Số $100 = 2^2 \cdot 5^2$ không phải là một mã, vì $5$ chia hết nó còn $3$ thì không. Số $108 = 2^2 \cdot 3^3$ mã hóa dãy $(1, 2)$, tức là xâu $\bot \neg$. Xâu này không phải là một công thức, nên $108$ không phải là số Gödel của một công thức.

## Mã hóa và giải mã

Gói examples/F2/godel mã hóa các công thức của gói examples/F2/fol của Chương 5. Nó viết $x, y, z, u, w$ cho $v_0, \dots, v_4$, và v5, v6, v.v. cho các biến khác.

::: algorithm alg:inc-encode (Số Gödel của một công thức)
Đầu vào: một công thức $\varphi$ của $\mathcal{L}_A$. Đầu ra: $\ulcorner \varphi \urcorner$.

1. viết $\varphi$ thành xâu chính thức của nó: các hạng thức và các công thức nguyên tử ở dạng Ba Lan, chỉ có dấu ngoặc quanh một phép nối hai ngôi
2. thay mỗi ký hiệu $s$ bằng số $\# s$ của nó, để được $a_1, \dots, a_k$
3. trả về $p_1^{a_1 + 1} \cdots p_k^{a_k + 1}$, tính với các số có kích thước bất kỳ
:::

```go file=examples/F2/godel/godel.go region=encode

// Encode is the Gödel number of f: the code of the sequence of the codes of the symbols of its official string.
func Encode(f *fol.Formula) (*big.Int, error) {
    syms, err := Symbols(f)
    if err != nil {
        return nil, err
    }
    codes := make([]int64, len(syms))
    for i, s := range syms {
        if c, ok := Code[s]; ok {
            codes[i] = c
        } else {
            v, _ := strconv.ParseInt(s[1:], 10, 64) // s is v0, v1, ...
            codes[i] = VarBase + v
        }
    }
    return Seq(codes), nil
}
```

::: algorithm alg:inc-decode (Công thức của một số)
Đầu vào: một số $n$. Đầu ra: công thức $\varphi$ với $\ulcorner \varphi \urcorner = n$, hoặc câu trả lời rằng không có công thức nào.

1. lần lượt chia $n$ cho $p_1, p_2, \dots$ như trong phần 2 của @prop:inc-coding-injective; nếu $n$ không phải là một mã, dừng với “không có”
2. biến các số mũ $e_1, \dots, e_k$ thành các ký hiệu có số $e_1 - 1, \dots, e_k - 1$; nếu một số không ứng với ký hiệu nào, dừng với “không có”
3. đọc một công thức từ xâu, từ trái sang phải, trong đó ký hiệu đầu tiên xác định dạng, như trong chứng minh của @prop:fol-formula-readability; nếu việc đọc thất bại hoặc còn thừa ký hiệu, dừng với “không có”
:::

Bước 3 không bao giờ cần quay lại. Một công thức bắt đầu bằng $=$ hay $<$ được theo sau bởi hai hạng thức, và $\neg$ bởi một công thức. Một lượng từ được theo sau bởi một biến và một công thức, và $($ bởi một công thức, một phép nối, một công thức và $)$. Một hạng thức bắt đầu bằng $S$ được theo sau bởi một hạng thức, và $+$ hay $\cdot$ bởi hai hạng thức. Đoạn mã sau cho bộ đọc này.

```go file=examples/F2/godel/godel.go region=decode

// term reads a term in Polish form: a variable, 0, S t, + t u or · t u.
func (r *reader) term() (*fol.Term, error) {
    s, isVar, err := r.next()
    if err != nil {
        return nil, err
    }
    n, ok := Lang.Funcs[s]
    if isVar {
        return fol.V(s), nil
    } else if !ok {
        return nil, fmt.Errorf("godel: a term cannot start with %s", s)
    }
    args := make([]*fol.Term, n)
    for i := range args {
        if args[i], err = r.term(); err != nil {
            return nil, err
        }
    }
    return fol.F(s, args...), nil
}

// formula reads a formula: ⊥, = t u, < t u, ¬φ, (φ ∘ ψ), ∀v φ or ∃v φ. The first symbol fixes the form, so the
// reader never goes back.
func (r *reader) formula() (*fol.Formula, error) {
    s, isVar, err := r.next()
    if err != nil {
        return nil, err
    }
    switch {
    case isVar:
        return nil, fmt.Errorf("godel: a formula cannot start with the variable %s", s)
    case s == "⊥":
        return fol.Falsum(), nil
    case s == "=" || s == "<":
        t, err := r.term()
        if err != nil {
            return nil, err
        }
        u, err := r.term()
        if err != nil {
            return nil, err
        }
        if s == "=" {
            return fol.Equals(t, u), nil
        }
        return fol.R("<", t, u), nil
    case s == "¬":
        a, err := r.formula()
        if err != nil {
            return nil, err
        }
        return fol.Neg(a), nil
    case s == "∀" || s == "∃":
        x, isVar, err := r.next()
        if err != nil || !isVar {
            return nil, fmt.Errorf("godel: a quantifier must be followed by a variable")
        }
        a, err := r.formula()
        if err != nil {
            return nil, err
        }
        if s == "∀" {
            return fol.Forall(x, a), nil
        }
        return fol.Exists(x, a), nil
    case s == "(":
        a, err := r.formula()
        if err != nil {
            return nil, err
        }
        c, _, err := r.next()
        k, ok := map[string]fol.Kind{"∧": fol.And, "∨": fol.Or, "→": fol.Imp, "↔": fol.Iff}[c]
        if err != nil || !ok {
            return nil, fmt.Errorf("godel: a binary connective is missing")
        }
        b, err := r.formula()
        if err != nil {
            return nil, err
        }
        if c, _, err := r.next(); err != nil || c != ")" {
            return nil, fmt.Errorf("godel: a closing parenthesis is missing")
        }
        return fol.Binary(k, a, b), nil
    }
    return nil, fmt.Errorf("godel: a formula cannot start with %s", s)
}
```

Các bài kiểm thử giải mã số của mỗi công thức số học của Chương 5 và của mỗi tiên đề của $\mathsf{Q}$, và kiểm tra rằng kết quả là công thức đó. Chúng cũng kiểm tra các số của @ex:inc-codes, và kiểm tra rằng $100$ và $108$ bị từ chối.

## Mã của các phép suy dẫn

Một phép suy dẫn là một cây. Gốc của nó mang kết luận, các lá mang các giả thiết, và mỗi nút khác là một bước của một quy tắc. Đánh số các quy tắc của Chương 3 và Chương 6 là $1, 2, \dots, r$ theo một thứ tự cố định, và cho lá giả thiết số $0$. Mã của một phép suy dẫn $D$ được định nghĩa bằng đệ quy trên cây:

- nếu $D$ là một giả thiết $\varphi$ với nhãn $n$, thì $\ulcorner D \urcorner = \langle 0, n, \ulcorner \varphi \urcorner \rangle$;
- nếu $D$ kết thúc bằng một bước của quy tắc có số $j$, với nhãn $n$ ($n = 0$ khi quy tắc không rút bỏ gì), kết luận $\varphi$ và các tiền đề $D_1, \dots, D_m$, thì $\ulcorner D \urcorner = \langle j, n, \ulcorner \varphi \urcorner, \ulcorner D_1 \urcorner, \dots, \ulcorner D_m \urcorner \rangle$.

Vậy mã của một phép suy dẫn là một mã của các mã. Theo phần 1 của @prop:inc-coding-injective và quy nạp trên cây, mã xác định phép suy dẫn. Mỗi phần tử của một mã đều nhỏ hơn mã đó, nên các mã của các tiền đề nhỏ hơn $\ulcorner D \urcorner$.

::: proposition prop:inc-derivation-check (Kiểm tra phép suy dẫn bằng số)
Cho $T$ là một tập câu của $\mathcal{L}_A$ sao cho có một chương trình quyết định, với mỗi số, liệu nó có phải là số Gödel của một câu của $T$ hay không. Khi đó có một chương trình quyết định, với mỗi cặp số $(n, m)$, liệu $n$ có phải là mã của một phép suy dẫn có kết luận mang số Gödel $m$ và có mọi giả thiết mở đều thuộc $T$ hay không. Mỗi vòng lặp của chương trình này chạy trên các số nhỏ hơn một cận được tính từ $n$ và $m$ trước khi vòng lặp bắt đầu.
:::

::: proof
Chương trình phân tích $n$ như trong @alg:inc-decode, bằng phép chia thử với các số nguyên tố tới $n$. Nó đọc ra số của quy tắc, nhãn và số của kết luận, và giải mã kết luận. Nó xử lý các phần tử ứng với các tiền đề theo cùng cách, bằng đệ quy, và các phần tử này nhỏ hơn $n$. Nếu mỗi bước đều thành công, nó có được cây. Nó chạy chương trình kiểm tra của Chương 6 (@alg:fnd-eigenvariable) trên cây, chương trình này thăm mỗi nút một số lần bị chặn. Cuối cùng, nó kiểm tra mỗi giả thiết mở bằng chương trình cho $T$, và so sánh số của kết luận với $m$. Mỗi phép tìm kiếm trong mô tả này chạy trên các số nhỏ hơn $n$ hoặc nhỏ hơn $m$, hoặc trên các nút của cây, mà số nút ít hơn $n$.
:::

Câu cuối của mệnh đề có vai trò trong @sec:inc-representable. Một chương trình mà mọi vòng lặp đều có cận cố định từ trước thì không thể chạy mãi. Chương trình cho $T$ phải có cùng tính chất này để phát biểu đúng như đã viết. Với $T = \mathsf{Q}$, phép kiểm tra là so sánh với tám số. Với $T = \mathsf{PA}$, nó còn kiểm tra xem một câu có phải là một tiên đề quy nạp $\mathrm{I}_\varphi$ hay không, đó là một phép kiểm tra hình dạng của xâu.

::: check chk:inc-numbering
1. Tính số Gödel của các công thức $\neg \neg \bot$ và $0 < 0$, dưới dạng tích các lũy thừa của số nguyên tố.
2. $2^3 \cdot 3^2 \cdot 7^2$ có phải là mã của một dãy không? Còn $2 \cdot 3 \cdot 5$ thì sao?
3. Tại sao @prop:inc-derivation-check cần một chương trình quyết định tính thuộc vào $T$, chứ không chỉ một chương trình liệt kê $T$?
:::
