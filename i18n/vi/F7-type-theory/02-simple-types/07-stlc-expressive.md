---
title: Các hạng thức có kiểu tính được gì
source: content/F7-type-theory/02-simple-types/07-stlc-expressive.md
source_hash: "4c06b93a"
translator: agent
reviewed_by: ""
---

Phép tính không định kiểu tính được mọi hàm tính được. Mục này hỏi phép tính có kiểu tính được gì, với các số được mã hóa thành các số Church của một kiểu. Câu trả lời là một lớp nhỏ: tổng, tích và một phép thử bằng không, và không có hàm số liền trước. Mục này kết thúc với lý do của khoảng cách đó, một lập luận đường chéo mà không phép tính toàn phần nào thoát được, và với bước tới Hệ T của Gödel, hệ thêm một hàm đệ quy nguyên thủy.

## Số Church tại một kiểu

Số Church của $n$ tại kiểu $A$ là hạng thức phong cách Church
$$ \overline{n}_A = \lambda f{:}A \to A.\lambda x{:}A.f^n x, $$
có kiểu $N_A = (A \to A) \to A \to A$, trong đó $f^n x$ là $f$ được áp dụng $n$ lần cho $x$, như trong mục Liên kết ở cuối Chương 1. Bản xóa kiểu của nó là số Church không định kiểu $\overline{n}$. Như trong @sec:stlc-weak, $N$ là $N_o$, và hạng thức $2_A$ của mục đó là $\overline{2}_A$. Ta viết $\overline{n}$ cho $\overline{n}_o$ khi kiểu đã rõ.

Một hàm $f : \mathbb{N}^k \to \mathbb{N}$ là định nghĩa được tại $N$ nếu một hạng thức đóng $F$ nào đó với $\vdash F : N \to \cdots \to N \to N$, với $k$ đối số kiểu $N$, thỏa mãn
$$ F\,\overline{n_1} \cdots \overline{n_k} =_\beta \overline{f(n_1, \dots, n_k)} $$
với mọi $n_1, \dots, n_k \in \mathbb{N}$. Theo @thm:stlc-strong-normalization và định lý Church-Rosser, vế trái có một dạng chuẩn tắc, và nó là một hạng thức chuẩn tắc đóng kiểu $N$. Bổ đề tiếp theo liệt kê các hạng thức đó.

::: lemma lem:stlc-closed-normal (Các hạng thức chuẩn tắc đóng kiểu N)
Các hạng thức phong cách Church chuẩn tắc đóng kiểu $N = (o \to o) \to o \to o$ là các số Church $\overline{n}$ với $n \ge 0$ và hạng thức $\lambda f{:}o \to o.f$.
:::

::: proof
Một hạng thức chuẩn tắc không phải là một phép trừu tượng hóa là một phép áp dụng $y\,M_1 \cdots M_m$ với một biến $y$ ở đầu, vì một $\lambda$ ở đầu sẽ tạo ra một redex. Một hạng thức đóng không có biến tự do, nên một hạng thức chuẩn tắc đóng là một phép trừu tượng hóa, và theo @prop:stlc-generation nó là $\lambda f{:}o \to o.P$ với $f : o \to o \vdash P : o \to o$ và $P$ chuẩn tắc. Nếu $P$ không phải là một phép trừu tượng hóa, thì $P = y\,P_1 \cdots P_m$ với $y = f$, biến duy nhất trong ngữ cảnh; vì $f$ có kiểu $o \to o$ và $P$ có cùng kiểu, $m = 0$ và $P = f$. Nếu $P = \lambda x{:}o.Q$, thì $Q$ chuẩn tắc kiểu $o$ trong ngữ cảnh $f : o \to o, x : o$, và $Q$ không phải là một phép trừu tượng hóa vì $o$ không phải là một kiểu mũi tên. Vậy $Q = y\,Q_1 \cdots Q_m$. Nếu $y = x$, thì $m = 0$, vì $x$ có kiểu $o$. Nếu $y = f$, thì $m = 1$ và $Q = f\,Q_1$, với $Q_1$ cùng loại với $Q$. Bằng quy nạp theo kích thước của $Q$, $Q = f^n x$ với một $n$ nào đó, và $\lambda f{:}o \to o.\lambda x{:}o.f^n x = \overline{n}$.
:::

::: lean lem:stlc-closed-normal
:::

Hạng thức $\lambda f{:}o \to o.f$ là dạng ngắn η của $\overline{1}$, và nó không phải là một số Church. Nó đóng một vai trò ở dưới.

## Ba hàm định nghĩa được

Phép cộng, phép nhân và một phép thử bằng không là định nghĩa được tại $N$:
$$ \begin{aligned} \mathit{add} &= \lambda m{:}N.\lambda n{:}N.\lambda f{:}o \to o.\lambda x{:}o.m\,f\,(n\,f\,x), \\ \mathit{mul} &= \lambda m{:}N.\lambda n{:}N.\lambda f{:}o \to o.m\,(n\,f), \\ \mathit{zero} &= \lambda n{:}N.\lambda f{:}o \to o.\lambda x{:}o.n\,(\lambda y{:}o.x)\,(f\,x). \end{aligned} $$
Tổng áp dụng $f$ $n$ lần rồi thêm $m$ lần nữa, và tích áp dụng $n\,f$ $m$ lần. Phép thử áp dụng hàm hằng $\lambda y.x$ cho $f x$, $n$ lần: nếu $n = 0$ kết quả là $f x$, số $1$, và nếu không thì nó là $x$, số $0$. `ExampleValue` kiểm tra các kiểu và tính các giá trị trên $0, \dots, 3$, với một hàng cho mỗi đối số thứ nhất. `Value` áp dụng hạng thức đã xóa kiểu cho các số Church không định kiểu, chuẩn hóa theo thứ tự chuẩn tắc và đọc kết quả như một số Church.

```go file=examples/F7/stlc/expressive.go region=stlc-value
// Value applies the closed term m to the numerals of args, normalizes the
// result in normal order, and reads the normal form as a numeral. It gives
// false if there is no normal form within limit steps or the normal form is
// not a numeral.
func Value(m *ulc.Term, limit int, args ...int) (int, bool) {
    for _, a := range args {
        m = ulc.A(m, Church(a))
    }
    ts, ok := ulc.Reduce(ulc.NormalOrder, m, limit)
    if !ok {
        return 0, false
    }
    return ReadNumeral(ts[len(ts)-1])
}

```

```text
λm:N.λn:N.λf:o→o.λx:o.m f (n f x) true <nil>
0 1 2 3
1 2 3 4
2 3 4 5
3 4 5 6
λm:N.λn:N.λf:o→o.m (n f) true <nil>
0 0 0 0
0 1 2 3
0 2 4 6
0 3 6 9
λn:N.λf:o→o.λx:o.n (λy:o.x) (f x) true <nil>
1 0 0 0
```

Chữ `true` nói rằng `Check` cho hạng thức kiểu $N \to N \to N$ hoặc $N \to N$. @fig:stlc-numerals cho thấy ba bảng.

::: figure fig:stlc-numerals {fig=f7-stlc-numerals width=1.0}
Các giá trị của các hạng thức $\mathit{add}$, $\mathit{mul}$ và $\mathit{zero}$ trên các số Church $0$ tới $3$ tại kiểu $N = (o \to o) \to o \to o$, như gói đã tính. Trái: $m + n$; giữa: $m \cdot n$; phải: phép thử, bằng $1$ tại $0$ và $0$ ở chỗ khác. Dưới mỗi bảng là hạng thức tính ra nó, với các kiểu của các biến ràng buộc bị bỏ đi.
:::

Phép lũy thừa thì thiếu. Trong Chương 1, $\overline{n}\,\overline{m}$ rút gọn về $\overline{m^n}$, và trong @sec:stlc-weak hạng thức $2_{o \to o}\,2_o$ có kiểu $N$. Nhưng ở đó hai số Church có các kiểu khác nhau, $N_{o \to o}$ và $N_o$, và không hạng thức nào kiểu $N \to N \to N$ tính $m^n$. Định lý của Schwichtenberg nói chính xác cái gì là định nghĩa được.

## Đa thức mở rộng

Các đa thức mở rộng là các hàm $\mathbb{N}^k \to \mathbb{N}$, với mọi $k$, được dựng bằng các quy tắc sau.

1. Các hàm hằng $0$ và $1$, và các phép chiếu $(n_1, \dots, n_k) \mapsto n_i$, là các đa thức mở rộng.
2. Nếu $f$ và $g$ là các đa thức mở rộng $k$ đối số, thì $f + g$ và $f \cdot g$ cũng vậy.
3. Nếu $f$, $g$ và $h$ là các đa thức mở rộng $k$ đối số, thì hàm $\operatorname{ifzero}(f, g, h)$ cũng vậy, hàm có giá trị tại $\vec{n}$ là $g(\vec{n})$ nếu $f(\vec{n}) = 0$ và $h(\vec{n})$ trong trường hợp còn lại.

Không có quy tắc 3, đây là các đa thức với hệ số tự nhiên. Với nó, một hàm có thể lấy một đa thức khác nhau trên mỗi miền trong hữu hạn miền được cắt ra bởi các phép thử bằng không, như $\operatorname{ifzero}(n_1, n_2, n_1 \cdot n_2)$, hàm bằng $n_2$ nếu $n_1 = 0$ và $n_1 n_2$ trong trường hợp còn lại.

::: theorem thm:stlc-schwichtenberg (Schwichtenberg) {lean="none: chứng minh cần dạng chuẩn của mọi hạng thức đóng từ số tự nhiên đến số tự nhiên và các đa thức mở rộng, một việc dài"}
Một hàm $\mathbb{N}^k \to \mathbb{N}$ là định nghĩa được tại $N$ trong phép tính λ có kiểu đơn giản đúng khi nó là một đa thức mở rộng.
:::

Ta phát biểu định lý mà không chứng minh [@schwichtenberg1975]. Một chiều là @exr:stlc-extended: ba hạng thức ở trên, cùng với các hằng và các phép chiếu, cho mọi đa thức mở rộng. Chiều kia lấy một hạng thức chuẩn tắc đóng kiểu $N \to \cdots \to N \to N$ và đọc ra hàm từ dạng của nó, bằng một phân tích các hạng thức chuẩn tắc thuộc loại trong @lem:stlc-closed-normal. Một hệ quả chỉ cần phát biểu.

::: proposition prop:stlc-no-predecessor (Không có hàm số liền trước) {lean="none: chứng minh cần định lý Schwichtenberg, mà Lean chưa có"}
Hàm số liền trước, với $\operatorname{pred}(0) = 0$ và $\operatorname{pred}(n + 1) = n$, không định nghĩa được tại $N$. Hàm $n \mapsto 2^n$ cũng vậy.
:::

::: proof
Trước hết, mọi đa thức mở rộng $f$ một đối số trùng, tại mọi $n \ge 1$, với một đa thức $p$ có hệ số tự nhiên. Điều này được chứng minh bằng quy nạp theo các quy tắc. Các hằng và hàm đồng nhất là các đa thức, và tổng và tích của các đa thức là các đa thức. Với $\operatorname{ifzero}(f, g, h)$, cho $f$, $g$ và $h$ trùng tại $n \ge 1$ với các đa thức $p$, $q$ và $r$. Nếu $p$ là đa thức không, thì $f(n) = 0$ với mọi $n \ge 1$ và $\operatorname{ifzero}(f, g, h)$ trùng với $q$ ở đó. Nếu không, $p$ có một hệ số $c \ge 1$ tại một lũy thừa $n^i$ nào đó, và mọi hệ số của nó là số tự nhiên, nên $p(n) \ge c\,n^i \ge 1$ với $n \ge 1$; khi đó $\operatorname{ifzero}(f, g, h)$ trùng với $r$ ở đó.

Nếu hàm số liền trước định nghĩa được, thì theo @thm:stlc-schwichtenberg sẽ có một đa thức $p$ với hệ số tự nhiên và $p(n) = n - 1$ với mọi $n \ge 1$. Đa thức $p(n) - n + 1$ sẽ có vô hạn nghiệm, nên nó sẽ bằng không, và $p(n) = n - 1$ sẽ có hệ số tự do $-1$, không phải là một số tự nhiên. Với $2^n$, một đa thức $p$ bậc $e$ với $p(n) = 2^n$ với mọi $n \ge 1$ là không thể, vì $2^n / n^e$ không bị chặn.
:::

Kleene, học trò của Church, đã tìm ra hàm số liền trước trong phép tính không định kiểu vào đầu những năm 1930, với các cặp số Church. Phép tính có kiểu chỉ có thể làm cùng mẹo đó bằng cách thay đổi kiểu của số Church, để đầu vào có kiểu lớn hơn đầu ra; tại một kiểu nó thất bại.

## Không có bộ thông dịch

Một phép tính toàn phần không thể chứa một bộ thông dịch cho chính nó. Chứng minh là [[diagonal-argument|lập luận đường chéo]] của Cantor, áp dụng cho các hạng thức đóng kiểu $N \to N$.

::: proposition prop:stlc-no-interpreter (Không có bộ thông dịch)
Cho $M \mapsto \ulcorner M \urcorner$ là một ánh xạ một đối một bất kỳ từ các hạng thức phong cách Church đóng kiểu $N \to N$ vào $\mathbb{N}$. Không có hạng thức đóng $E$ nào kiểu $N \to N \to N$ với
$$ E\,\overline{\ulcorner M \urcorner}\,\overline{n} =_\beta M\,\overline{n} $$
với mọi hạng thức đóng $M$ kiểu $N \to N$ và mọi $n \in \mathbb{N}$.
:::

::: proof
Cho $E$ là một hạng thức như vậy. Cho $\mathit{succ} = \lambda n{:}N.\lambda f{:}o \to o.\lambda x{:}o.f(n\,f\,x)$, hàm kế tiếp, và cho $D = \lambda n{:}N.\mathit{succ}\,(E\,n\,n)$. Khi đó $D$ đóng và $\vdash D : N \to N$. Cho $d = \ulcorner D \urcorner$. Giả thiết cho
$$ E\,\overline{d}\,\overline{d} =_\beta D\,\overline{d} =_\beta \mathit{succ}\,(E\,\overline{d}\,\overline{d}). $$
Hạng thức $E\,\overline{d}\,\overline{d}$ có kiểu $N$, nên theo @thm:stlc-strong-normalization và @thm:stlc-subject-reduction nó có một dạng chuẩn tắc $P$, đóng và có kiểu $N$. Theo @lem:stlc-closed-normal, $P$ là $\overline{k}$ với một $k$ nào đó hoặc $\lambda f{:}o \to o.f$. Trong trường hợp thứ nhất $\mathit{succ}\,\overline{k}$ rút gọn về $\overline{k + 1}$, và trong trường hợp thứ hai $\mathit{succ}\,(\lambda f{:}o \to o.f)$ rút gọn về $\lambda f{:}o \to o.\lambda x{:}o.f(f x) = \overline{2}$. Trong cả hai trường hợp, $P$ chuyển đổi β được thành một hạng thức chuẩn tắc khác, $\overline{k + 1}$ hoặc $\overline{2}$. Điều này mâu thuẫn với tính duy nhất của dạng chuẩn tắc, hệ quả của định lý Church-Rosser (@prop:ulc-unique-normal-form).
:::

::: lean prop:stlc-no-interpreter
:::

Trong phép tính không định kiểu một hạng thức $E$ như vậy tồn tại với một cách mã hóa tính được, vì phép tính đó tính được mọi hàm tính được. Ở đó lập luận sụp đổ. Hạng thức $E\,\overline{d}\,\overline{d}$ không nhất thiết có dạng chuẩn tắc, và phương trình $X =_\beta \mathit{succ}\,X$ có nghiệm $X = Y\,\mathit{succ}$, hạng thức không có dạng chuẩn tắc. Vậy một phép tính trong đó mọi hạng thức đều chuẩn hóa không thể thông dịch chính nó, và một phép tính thông dịch được chính nó có những hạng thức không chuẩn hóa. Lean là toàn phần theo nghĩa này, vì các định nghĩa đã kiểm tra của nó, trừ các định nghĩa `partial` và `unsafe`, phải dừng, và nhân kiểm tra của nó được viết bên ngoài Lean.

## Bước tới Hệ T

Khoảng cách giữa các đa thức mở rộng và các hàm tính được được lấp một phần bằng cách thêm các số tự nhiên làm một kiểu cơ sở với một hàm đệ quy nguyên thủy, như trong F4 ([[recursor|hàm đệ quy nguyên thủy]]). Hệ T của Gödel có một kiểu cơ sở $\mathbb{N}$ với các hằng $0 : \mathbb{N}$ và $S : \mathbb{N} \to \mathbb{N}$, và với mỗi kiểu $A$ một hằng $R_A : A \to (\mathbb{N} \to A \to A) \to \mathbb{N} \to A$ với hai bước
$$ R_A\,a\,g\,0 \to a, \qquad R_A\,a\,g\,(S\,n) \to g\,n\,(R_A\,a\,g\,n). $$
Hàm số liền trước là $R_{\mathbb{N}}\,0\,(\lambda n.\lambda r.n)$. Mọi hàm đệ quy nguyên thủy đều định nghĩa được, và với $R_{\mathbb{N} \to \mathbb{N}}$ hàm Ackermann cũng vậy, hàm tăng nhanh hơn mọi hàm đệ quy nguyên thủy. Phương pháp của Tait vẫn chứng minh được tính chuẩn hóa mạnh (@exr:stlc-tait1967), và theo lập luận đường chéo ở trên, Hệ T vẫn không định nghĩa được mọi hàm tính được. `Nat.rec` của Lean là hàm đệ quy nguyên thủy $R_A$ với một kiểu phụ thuộc, và Chương 8 suy nó ra từ khai báo của kiểu quy nạp.

::: check chk:stlc-expressive
1. Hãy rút gọn $\mathit{zero}\,\overline{0}$ và $\mathit{zero}\,\overline{2}$ về dạng chuẩn tắc.
2. Hàm nào được định nghĩa bởi $\lambda n{:}N.\lambda f{:}o \to o.\lambda x{:}o.n\,(\lambda y{:}o.f x)\,x$? Nó có phải là một đa thức mở rộng không?
3. Vì sao hạng thức $\lambda f{:}o \to o.f$ không phải là một số Church, và nó bằng η với số Church nào?
:::
