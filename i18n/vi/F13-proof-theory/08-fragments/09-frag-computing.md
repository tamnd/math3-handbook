---
title: "Tính toán"
source: content/F13-proof-theory/08-fragments/09-frag-computing.md
source_hash: "21f4af07"
translator: agent
reviewed_by: ""
---

Hai thủ tục của chương này là các chương trình ngắn. Chương trình thứ nhất phân loại một công thức quy nạp. Chương trình thứ hai đọc các nhân chứng từ một chứng minh.

## Lớp của một công thức

Để thấy một phép quy nạp mạnh đến đâu, ta đếm các lượng từ của công thức của nó ở dạng tiền tố. Chương trình tìm số ấy mà không cần đến dạng tiền tố. Với mỗi công thức $A$, nó tính hai số: một mức $s$ sao cho $A$ là $\Sigma_s$, và một mức $p$ sao cho $A$ là $\Pi_p$.

::: algorithm alg:frag-classify (Lớp của một công thức) {lean="none: chương trình trong examples/F13/fragments kiểm tra thuật toán này bằng các phép kiểm thử"}
Đầu vào: một công thức $A$ của số học. Đầu ra: các số $s$, $p$ và $c$ sao cho $A$ là $\Sigma_s$ và $\Pi_p$ trong mỗi lý thuyết chứa $\mathsf{B}\Sigma_c$, hoặc trong $\mathsf{I}\Sigma_0$ nếu $c = 0$.

1. Một công thức nguyên tử có $s = p = c = 0$.
2. Với $\neg A$, hãy đổi chỗ $s$ và $p$. Với $A \wedge B$ và $A \vee B$, hãy lấy số lớn hơn thuộc mỗi loại. Đọc $A \rightarrow B$ là $\neg A \vee B$.
3. Với $\exists x \, A$, lấy $s' = \max(1, s)$ và $p' = s' + 1$. Với $\forall x \, A$, lấy $p' = \max(1, p)$ và $s' = p' + 1$.
4. Một lượng từ bị chặn không làm thay đổi $s$ và $p$. Với $\exists x < t$ khi $0 < p \le s$, lấy $c' = \max(c, p)$. Với $\forall x < t$ khi $0 < s \le p$, lấy $c' = \max(c, s)$. Trong mọi trường hợp khác, $c$ giữ nguyên.
:::

Mỗi bước là một trong các tính chất của @sec:frag-principles, và bước 4 là @lem:frag-bounded. Chương trình đi theo dạng của công thức, với một trường hợp cho mỗi ký hiệu. Đây là bước 4. Một `Class` có các trường `S`, `P` và `C` cho ba số.

```go file=examples/F13/fragments/classify.go region=classify
// bounded is step 4: a quantifier with a bound before a formula of class a.
func bounded(op Op, a Class) Class {
    if op == ExTo && 0 < a.P && a.P <= a.S { // a bounded E moves behind the A of a Pi formula
        a.C = max(a.C, a.P)
    }
    if op == AllTo && 0 < a.S && a.S <= a.P { // a bounded A moves behind the E of a Sigma formula
        a.C = max(a.C, a.S)
    }
    return a
}
```

Với @eq:frag-ackermann-exists, chương trình trả lời $\Pi_2$. Với $\exists y \, P \wedge \forall z \, Q$, nó trả lời $s = p = 2$: công thức này là $\Sigma_2$ và cũng là $\Pi_2$. Phép kiểm thử so sánh chương trình với một bảng gồm 20 công thức mà ta đã phân loại bằng tay.

Câu trả lời là một cận trên. Công thức $\exists y \, \forall z \; y = y$ nhận lớp $\Sigma_2$, mặc dù nó đúng và do đó tương đương với $0 = 0$. Số $c$ cũng không phải lúc nào cũng là số nhỏ nhất: $\forall x \, \forall u < t \, \exists y \, B$ là $\Pi_2$ mà không cần phép thu thập, còn chương trình cho $c = 1$. Không chương trình nào tìm được lớp tốt nhất. Lý thuyết $\mathsf{PA}$ quyết định mỗi câu bị chặn. Vậy một câu tương đương trong $\mathsf{PA}$ với một câu bị chặn khi và chỉ khi $\mathsf{PA}$ chứng minh hoặc bác bỏ câu ấy. Giả sử một chương trình kiểm tra được điều này cho các câu $\Pi_1$ “chương trình $e$ không dừng trên $e$”. Nếu câu trả lời là “không” thì $e$ không dừng, vì $\mathsf{PA}$ sẽ thấy một lần chạy kết thúc. Nếu câu trả lời là “có”, hãy tìm chứng minh. Như vậy ta sẽ quyết định được bài toán dừng.

## Các nhân chứng từ một chứng minh

Chương trình thứ hai làm việc với các phép suy dẫn mà các công thức của chúng thuộc tập $\Phi$ của @eq:frag-simple-class, và mỗi phần thân là một literal. Nó có năm quy tắc: một lá không có lượng từ, các quy tắc cho $\exists$ và $\forall$, phép cắt và phép quy nạp. Đây là phép suy dẫn của @ex:frag-witness-power cho chương trình ấy.

```go file=examples/F13/fragments/proofs.go region=power
// Power is the derivation of "there is a w with P(x, w)" in the text. The
// end of start is the sequent of line 6, and that of chain the one of line 4.
func Power(x *Term) *Proof {
    y, v := V("y"), V("v")
    some := func(x *Term) Line { return exists("w", atom("P", x, V("w"))) }
    step := Fact(atom("P", y, v).Not(), atom("P", Fn("S", y), Fn("+", v, v)))
    step = Exists(step, some(Fn("S", y)), Fn("+", v, v))
    step = Forall(step, some(y).Not(), "v")
    chain := Induct(step, some(y), "y", x)
    start := Exists(Fact(atom("P", N(0), N(1))), some(N(0)), N(1))
    return CutOn(start, chain, some(N(0)))
}
```

Hàm `find` là chứng minh của @lem:frag-witnessing, với một trường hợp cho mỗi quy tắc.

```go file=examples/F13/fragments/witness.go region=find
// find follows the cases in the proof of the witnessing lemma.
func (p *Proof) find(e Env, in Values, steps *int) Values {
    *steps--
    must(*steps >= 0, "too many steps")
    key, not := p.F.String(), p.F.Not().String()
    switch p.Rule {
    case ExR:
        out := p.P[0].find(e, in, steps)
        if n, twice := out[key]; !twice || !p.F.TrueAt(e, n) {
            out = set(out, key, p.T.val(e))
        }
        return out
    case AllR:
        return p.P[0].find(set(e, p.X, in[key]), in, steps)
    case Cut:
        out := p.P[0].find(e, in, steps)
        if found(p.End, e, out) {
            return out
        }
        return p.P[1].find(e, set(in, not, out[key]), steps)
    case Ind:
        v := in[p.F.Put(p.X, N(0)).Not().String()] // h(0, v) = v
        next := p.F.Put(p.X, Fn("S", V(p.X))).String()
        for y := range p.T.val(e) {
            out := p.P[0].find(set(e, p.X, y), set(in, not, v), steps)
            if found(p.End, e, out) {
                return out
            }
            v = out[next] // h(S(y), v) = g(y, h(y, v))
        }
        return Values{p.F.Put(p.X, p.T).String(): v}
    }
    return Values{} // a leaf has no quantifiers
}
```

Trong trường hợp `Cut`, trước hết chương trình xét các công thức ngữ cảnh của tiền đề thứ nhất. Chỉ khi không công thức nào trong số đó có nhân chứng, nó mới đưa số cho công thức cắt sang tiền đề thứ hai. Trong trường hợp `Ind`, vòng lặp tính $h(0, v), h(1, v), \dots$ và dừng sớm nếu một công thức ngữ cảnh nhận được nhân chứng. Các giá trị của $2^x$ là đúng với mọi $x \le 60$. Với $x = 5$, vòng lặp đi qua các số của @ex:frag-witness-power.

Chương trình kiểm tra điều gì, và nó tin điều gì? Các hàm xây dựng một phép suy dẫn kiểm tra dạng của mỗi quy tắc: trường hợp riêng trong tiền đề, hai phía của một phép cắt, lớp của một công thức quy nạp. Chúng kiểm tra rằng biến của $\forall$ và của một phép quy nạp không tự do trong các công thức khác, và rằng một hạng thức không bị một lượng từ bắt lấy. Các công thức được so sánh theo văn bản của chúng, nên một biến phải có một tên không thể đọc thành một số hạng số hay một hạng thức. Với mỗi điều kiện này, một phép kiểm thử có một phép suy dẫn sai, và chương trình từ chối nó. Nhưng một lá chỉ được kiểm thử, với mọi giá trị của các biến của nó cho đến 7. Việc $\mathsf{PRA}$ chứng minh được lá ấy là điều mà người dùng phải chỉ ra. Một lần chạy dừng lại với một lỗi sau một số bước cho trước, hoặc nếu một tổng, một tích hay một số kế tiếp lớn hơn $2^{60}$.

Thời gian chạy nói lên chứng minh đã được tạo ra như thế nào. Một vòng lặp chạy $x$ lần, và một vòng lặp trong một vòng lặp đến từ một phép quy nạp ở trên một phép quy nạp khác. Theo @prop:ptot-primitive-recursive, mỗi chương trình như vậy ở dưới một $F_k$ nào đó. Không phép suy dẫn nào ở định dạng này cho ta hàm Ackermann, và ta biết điều đó mà không cần nhìn vào phép suy dẫn.

::: check chk:frag-computing

1. @alg:frag-classify cho những số $s$, $p$, $c$ nào đối với $\forall x < t \; \exists y \, \forall z \, B$ với $B$ nguyên tử?
2. Lá $\neg P(y, v), P(S(y), v + v)$ qua được phép kiểm thử cho đến 7. Vì sao đó chưa phải là một chứng minh?
3. Điều gì sẽ sai nếu `Induct` không kiểm tra rằng biến $y$ không tự do trong các công thức ngữ cảnh?
:::
