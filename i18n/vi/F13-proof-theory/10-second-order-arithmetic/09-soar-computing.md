---
title: "Tính toán"
source: content/F13-proof-theory/10-second-order-arithmetic/09-soar-computing.md
source_hash: "3877ffa5"
translator: agent
reviewed_by: ""
---

Dãy của @sec:soar-opening tính được, còn giới hạn của nó thì không. Ta thấy gì khi tính các giai đoạn đầu tiên? Các chương trình nằm trong `examples/F13/secondorder`. Mọi số đều là phân số chính xác.

## Các tổng, và giới hạn cho biết điều gì

::: algorithm alg:soar-specker (Các tổng, và một quyết định từ giới hạn) {lean="none: chương trình trong examples/F13/secondorder kiểm tra thuật toán này bằng các phép kiểm thử"}
Đầu vào: một ngôn ngữ gồm các chương trình có đánh số, một số $e$, một số hữu tỉ $q$ với $|c - q| \le 2^{-e - 3}$ đối với giới hạn $c$ của các tổng, và một giai đoạn lớn nhất. Đầu ra: chương trình $e$ có dừng trên $e$ hay không.

1. Với $s = e, e + 1, e + 2, \dots$, tính $c_s$ (@eq:soar-specker): chạy các chương trình $0, \dots, s$ trên chính số của chúng trong $s$ bước.
2. Dừng ở $s$ đầu tiên với $c_s \ge q - 2^{-e - 2}$. Nếu đạt tới giai đoạn lớn nhất trước đó, báo lỗi.
3. Trả lời “có” nếu chương trình $e$ đã dừng trong vòng $s$ bước, và “không” nếu chương trình ấy chưa dừng.
:::

Chứng minh của @prop:soar-specker cho thấy câu trả lời là đúng. Một ngôn ngữ là bất cứ thứ gì có thể chạy chương trình số $e$ trên đầu vào $e$ trong một số bước và nói chương trình ấy đã dừng hay chưa.

```go file=examples/F13/secondorder/sum.go region=sum
// Sum is c_s: the sum of 2^(-e-1) over the programs e <= s that halt on e
// within s steps.
func Sum(l Language, s int) *big.Rat {
    must(l != nil && s >= 0, "no language, or the stage %d", s)
    c := new(big.Rat)
    for e := 0; e <= s; e++ {
        if _, halted := l.Run(e, s); halted {
            c.Add(c, pow(e+1))
        }
    }
    return c
}
```

```go file=examples/F13/secondorder/sum.go region=decide
// Decide says if program e halts on e. It needs a rational number q with
// |c - q| <= 2^(-e-3), where c is the limit of the sums. The stage is the
// one at which it stops. If limit is below e, no stage is tried and the
// answer is ErrLimit.
func Decide(l Language, e int, q *big.Rat, limit int) (halts bool, stage int, err error) {
    must(l != nil && e >= 0 && q != nil, "no language, no number, or program %d", e)
    low := new(big.Rat).Sub(q, pow(e+2))
    for s := e; s <= limit; s++ {
        if Sum(l, s).Cmp(low) >= 0 {
            _, halts = l.Run(e, s)
            return halts, s, nil
        }
    }
    return false, limit, ErrLimit
}
```

Với bảng của @ex:soar-eight-programs và số $q = \frac{45}{64}$, `Decide` tìm ra ở giai đoạn 3 rằng chương trình 1 không dừng. Chương trình `Decide` không biết $q$ đến từ đâu. Đối với một ngôn ngữ thực sự, không ai có thể đưa cho nó số $q$ đúng với mỗi $e$.

## Các chương trình thanh ghi của F5

Phép đánh số của F5 (@prop:rgm-numbering) cho *mỗi* số một chương trình. Vì vậy tổng chỉ có khe hở ở những chỗ mà một chương trình không dừng, chứ không phải ở những chỗ mà một số không có nghĩa. Khe hở đầu tiên đến muộn: các chương trình từ 0 đến 21 dừng trong vòng 3 bước, và $c_{21} = 1 - 2^{-22}$. Chương trình 22 không dừng.

Làm sao ta biết điều này? Việc một chương trình chưa dừng trong vòng 1000 bước không phải là một chứng minh. Trong một bảng số, “chưa” và “không bao giờ” trông giống nhau. Trong các chương trình từ 0 đến 373, có 36 chương trình không dừng trong vòng 3 bước. Với 35 chương trình trong số đó, lần chạy trở lại một trạng thái trước đó, với cùng một dòng và cùng nội dung các thanh ghi, nên nó đi vòng mãi mãi. Chương trình còn lại là chương trình 348. Nó thêm 1 vào thanh ghi 1 rồi quay lại, hết lần này đến lần khác. Không trạng thái nào xuất hiện hai lần, nhưng ta có thể đọc chương trình và thấy rằng nó không bao giờ dừng. Vậy với mỗi chương trình trong 36 chương trình ấy, ta đều có một lý do. Theo @thm:halt-halting, không có chương trình nào tìm ra được cho mọi chương trình xem có một lý do như vậy hay không. Và chương trình 374 là một lời cảnh báo. Nó đếm ngược từ số của chính nó xuống 0, mỗi vòng hai bước, và nó chỉ dừng sau 749 bước.

## Cây đến một mức

```go file=examples/F13/secondorder/tree.go region=kleene
// Kleene is the tree of the text. A node of length n decides, for each
// program e < n, on which side e is. It must be 1 if program e halts within n
// steps with output 0, and 0 if program e halts within n steps with output 1.
func Kleene(l Language) Tree {
    must(l != nil, "no language")
    return func(node string) bool {
        digits(node)
        n := len(node)
        for e := range n {
            out, halted := l.Run(e, n)
            if halted && (out == 0 && node[e] != '1' || out == 1 && node[e] != '0') {
                return false
            }
        }
        return true
    }
}
```

Hàm `Level` liệt kê các nút của một mức. Nó từ chối một tập nếu trong tập đó có một xâu có nhiều nhất $n$ chữ số mà thiếu một trong các đoạn đầu của xâu ấy. Nó không xem các mức ở trên mức $n$. Hàm `Alive` cho ta các nút của mức $n$ có một mở rộng ở một mức $m$ cao hơn. Đối với bảng này, cả tám nút của mức 5 đều còn sống nếu ta nhìn từ mức 6. Nếu nhìn từ mức 7 thì chỉ còn 00110, 00111, 01110 và 01111. Vậy câu trả lời phụ thuộc vào $m$, và không có $m$ nào mà ở đó chương trình có thể nói rằng một nút nằm trên một đường đi.

Đối với các chương trình thanh ghi, lúc đầu cây rất thưa: các mức từ 0 đến 9 có một nút mỗi mức, và các mức 10, 11 và 12 có hai nút. Các chương trình đầu tiên đều dừng với đầu ra 0 hoặc 1, trừ chương trình 9. Đầu ra của nó là 2, và chữ số của nó là tự do.

::: check chk:soar-computing

1. Hàm `Decide` cần gì từ người gọi mà không chương trình nào tính được?
2. Một lần chạy 1000 bước vẫn chưa kết thúc. Bạn đã chứng tỏ được điều gì?
3. Một nút của mức 5 có một mở rộng ở mức 100. Nút ấy có nằm trên một đường đi không?
:::
