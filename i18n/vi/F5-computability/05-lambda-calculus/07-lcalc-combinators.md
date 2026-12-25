---
title: "Tổ hợp tử"
source: content/F5-computability/05-lambda-calculus/07-lcalc-combinators.md
source_hash: "0727cf4a"
translator: agent
reviewed_by: ""
---

Năm 1924 Schönfinkel chỉ ra rằng có thể loại bỏ các biến ràng buộc: hai hạng thức cố định và phép áp dụng là đủ.

Một **tổ hợp tử** là một λ-hạng thức đóng. Ba tổ hợp tử có tên riêng:
$$ \mathsf{I} = \lambda x.\, x, \qquad \mathsf{K} = \lambda x y.\, x, \qquad \mathsf{S} = \lambda x y z.\, x z (y z). $$ {#eq:lcalc-ski}
$\mathsf{K}$ tạo ra các hàm hằng, còn $\mathsf{S}$ áp dụng hai hàm cho cùng một đối số rồi áp dụng kết quả thứ nhất cho kết quả thứ hai.

*Logic tổ hợp* là phép tính mà các hạng thức được dựng từ $\mathsf{S}$, $\mathsf{K}$ và các biến bằng phép áp dụng, không có $\lambda$, và các bước duy nhất là
$$ \mathsf{K}\, a\, b \to a, \qquad \mathsf{S}\, a\, b\, c \to a c (b c), $$ {#eq:lcalc-weak}
áp dụng ở bất cứ đâu trong một hạng thức. Đây là phép rút gọn yếu. Nó không cần phép thế và không cần đổi tên. Khi đọc như λ-hạng thức theo @eq:lcalc-ski, mỗi bước yếu là hai hoặc ba bước β.

::: theorem thm:lcalc-bracket (Trừu tượng hóa ngoặc)
Với một hạng thức $c$ của logic tổ hợp và một biến $x$, định nghĩa $[x]\, c$ bởi
$$ [x]\, x = \mathsf{S}\, \mathsf{K}\, \mathsf{K}, \qquad [x]\, c = \mathsf{K}\, c \ \text{ if } x \text{ does not occur in } c, \qquad [x]\, (c\, d) = \mathsf{S}\, ([x]\, c)\, ([x]\, d) \ \text{ otherwise}. $$
Khi đó $x$ không xuất hiện trong $[x]\, c$, và $([x]\, c)\, a$ rút gọn bằng các bước yếu về $c[a/x]$ với mọi hạng thức $a$.
:::

::: proof
Bằng quy nạp theo $c$: $\mathsf{S}\, \mathsf{K}\, \mathsf{K}\, a \to \mathsf{K}\, a\, (\mathsf{K}\, a) \to a$, và $\mathsf{K}\, c\, a \to c = c[a/x]$ khi $x$ không có trong $c$. Với $c\, d$ chứa $x$: $\mathsf{S}\, ([x]\, c)\, ([x]\, d)\, a \to ([x]\, c)\, a\, (([x]\, d)\, a)$, và hạng thức này rút gọn về $c[a/x]\, d[a/x] = (c\, d)[a/x]$ theo giả thiết quy nạp.
:::

::: lean thm:lcalc-bracket
:::

Vậy $[x]$ làm công việc của $\lambda x$, và một λ-hạng thức được dịch từ trong ra ngoài bằng @alg:lcalc-ski. Khi đọc như một λ-hạng thức, bản dịch β-bằng hạng thức ban đầu (@exr:lcalc-bracket-beta). Vậy mọi hàm λ-định nghĩa được đều được định nghĩa bởi một hạng thức dựng từ $\mathsf{S}$ và $\mathsf{K}$ bằng phép áp dụng.

::: algorithm alg:lcalc-ski (Dịch sang tổ hợp tử)
Đầu vào: một λ-hạng thức $M$. Đầu ra: một hạng thức của logic tổ hợp có cùng các biến tự do.

1. nếu $M$ là một biến thì trả về nó
2. nếu $M = P N$ thì trả về bản dịch của $P$ áp dụng cho bản dịch của $N$
3. nếu $M = \lambda x.\, N$ thì dịch $N$ thành $c$, và trả về $[x]\, c$ theo ba quy tắc của @thm:lcalc-bracket, thử theo thứ tự
:::

```go file=examples/F5/lambda/ski.go region=ski
// Bracket returns [x] c, a term with no x such that ([x] c) a reduces to
// c with a for x (thm:lcalc-bracket): [x] x = S K K, [x] c = K c when x
// does not occur in c, and [x] (c d) = S ([x] c) ([x] d).
func Bracket(x string, c *CL) *CL {
    switch {
    case c.Op == 'v' && c.Name == x:
        return CApp(CS, CK, CK)
    case !c.occurs(x):
        return CApp(CK, c)
    }
    return CApp(CS, Bracket(x, c.F), Bracket(x, c.A))
}
```

Bản dịch thì viết ngắn mà chạy lâu. $\mathsf{K}$ trở thành $\mathsf{S}\, (\mathsf{K}\, \mathsf{K})\, (\mathsf{S}\, \mathsf{K}\, \mathsf{K})$, với $6$ chữ cái, $c_2$ có $24$, $\mathsf{S}$ có $39$ và $\mathsf{succ}$ có $45$ (@fig:lcalc-ski). Một quy tắc thứ tư, $[x]\, (c\, x) = c$ khi $x$ không có trong $c$, làm kết quả ngắn hơn, nhưng khi đó kết quả chỉ bằng $M$ sai khác quy tắc η $\lambda x.\, c x = c$.

::: figure fig:lcalc-ski {fig=f5-lcalc-ski width=1.0}
Trái: $\mathsf{S}\, \mathsf{K}\, \mathsf{K}\, x$ tới $x$ trong $2$ bước yếu. Phải: cây của bản dịch $c_2 = \lambda f x.\, f (f x)$ sang $\mathsf{S}$ và $\mathsf{K}$, với $24$ lá. Áp dụng cho $f$ và $x$, nó tới $f (f x)$ trong $21$ bước yếu trái nhất ngoài nhất.
:::

Phép rút gọn yếu không phải là phép β-rút gọn: $\mathsf{S}\, \mathsf{K}$ ở dạng chuẩn yếu, nhưng như một λ-hạng thức nó rút gọn về $\lambda y z.\, z$. Một số ngôn ngữ hàm biên dịch chương trình sang $\mathsf{S}$ và $\mathsf{K}$ và rút gọn các đồ thị của chúng.

::: check chk:lcalc-combinators
1. Hãy tính $[x]\, (y\, x)$ và $[x]\, (x\, y)$, và kiểm tra mỗi kết quả trên một đối số $a$.
2. Hãy rút gọn $\mathsf{S}\, (\mathsf{K}\, a)\, (\mathsf{K}\, b)\, c$ bằng các bước yếu.
:::
