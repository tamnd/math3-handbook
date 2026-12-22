---
title: β và η
source: content/F7-type-theory/01-untyped-lambda/05-ulc-beta-eta.md
source_hash: "d05c78f0"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa các bước tính toán. Bước β áp dụng một hàm cho đối số của nó. Bước η bỏ đi một $\lambda$ không thêm gì cả. Một hạng thức mà không bước nào áp dụng được thì ở dạng chuẩn tắc, và mục này kết thúc với các hạng thức không có dạng chuẩn tắc.

## Phép rút gọn

Một β-redex là một hạng thức $(\lambda x.M) N$, và contractum của nó là $M[x := N]$. Một bước co một redex ở bất kỳ đâu trong một hạng thức.

::: definition def:ulc-beta-eta (Phép rút gọn β và phép rút gọn η)
1. Quan hệ $\to_\beta$ là quan hệ nhỏ nhất trên các hạng thức có $(\lambda x.M) N \to_\beta M[x := N]$ với mọi $x$, $M$ và $N$, và đóng với ba quy tắc: nếu $M \to_\beta M'$, thì $M N \to_\beta M' N$, $N M \to_\beta N M'$ và $\lambda x.M \to_\beta \lambda x.M'$. Một bước $M \to_\beta M'$ là một bước β.
2. $M \twoheadrightarrow_\beta N$ khi có một dãy $M = M_0 \to_\beta M_1 \to_\beta \dots \to_\beta M_n = N$ với $n \ge 0$; đây là phép rút gọn β trong không hoặc nhiều bước. Quan hệ $=_\beta$ là [[equivalence-relation|quan hệ tương đương]] nhỏ nhất chứa $\to_\beta$.
3. **Phép rút gọn η** là quan hệ $\to_\eta$ được định nghĩa theo cùng cách từ các bước $\lambda x.M x \to_\eta M$ với $x \notin \operatorname{FV}(M)$. Ta viết $\to_{\beta\eta}$ cho một bước thuộc một trong hai loại, và $\twoheadrightarrow_\eta$ và $\twoheadrightarrow_{\beta\eta}$ cho không hoặc nhiều bước.
4. **Phép chuyển đổi βη** là quan hệ tương đương nhỏ nhất $=_{\beta\eta}$ chứa $\to_{\beta\eta}$.

Một hạng thức không có β-redex nào thì ở dạng chuẩn tắc β, hay gọi tắt là dạng chuẩn tắc; đây là [[normal-form|dạng chuẩn tắc]] của F4 cho quy tắc β. Một hạng thức $N$ ở dạng chuẩn tắc với $M \twoheadrightarrow_\beta N$ là một dạng chuẩn tắc của $M$.
:::

::: lean def:ulc-beta-eta
:::

Nếu $M \to_\beta N$, thì $N$ là một kết quả rút gọn một bước của $M$, và nếu $M \twoheadrightarrow_\beta N$, thì $N$ là một kết quả rút gọn của $M$.

Quy tắc η nói rằng một hàm được xác định bởi các giá trị của nó: $\lambda x.M x$ gửi mỗi $N$ tới $M N$, như $M$ làm. Điều kiện $x \notin \operatorname{FV}(M)$ là quan trọng: $\lambda x.x x$ không phải một η-redex, vì $M$ sẽ là $x$, và bỏ $\lambda x$ đi sẽ làm $x$ ràng buộc thành tự do. Trên chỉ số, η-redex là $\lambda.M\,0$ với chỉ số $0$ không tự do trong $M$, và contractum của nó là $\mathrm{shift}^{-1}_0(M)$. [[definitional-equality|Đẳng thức định nghĩa]] của Lean (@def:typ-definitional-equality) áp dụng một `fun` cho đối số của nó, đó là β, và nhân kiểm tra của Lean cũng xét các hạng thức sai khác η. Vậy `rfl` chứng minh cả hai đẳng thức sau.

```lean
example (f : Nat → Nat) : (fun x => f x) = f := rfl
example : (fun (x : Nat) => (fun (y : Nat) => y) x) = (fun (y : Nat) => y) := rfl
```

Lean chấp nhận cả hai dòng mà không có thông báo nào.

Gói đặt tên cho vị trí của một hạng thức con bằng đường đi của nó từ gốc: `f` cho hàm của một phép áp dụng, `a` cho đối số của nó và `b` cho thân của một $\lambda$. `Redexes` liệt kê các đường đi của các redex từ trái sang phải, theo vị trí ký hiệu đầu tiên của chúng, và `Contract` co redex tại một đường đi.

```go file=examples/F7/ulc/reduce.go region=contract
// Contract contracts the redex at the path p of m, and gives the new term.
func Contract(m *Term, p Path) *Term {
    if p == "" {
        if IsBetaRedex(m) {
            return Beta(m.Fun.Body, m.Arg)
        }
        if IsEtaRedex(m) {
            return Shift(-1, 0, m.Body.Fun)
        }
        panic("no redex at the path")
    }
    switch p[0] {
    case 'f':
        return A(Contract(m.Fun, p[1:]), m.Arg)
    case 'a':
        return A(m.Fun, Contract(m.Arg, p[1:]))
    }
    return &Term{Kind: Lam, Name: m.Name, Body: Contract(m.Body, p[1:])}
}

```

Hạng thức $M = (\lambda x.x((\lambda y.y)x))((\lambda z.z)w)$ có ba β-redex: chính $M$ ở gốc, $(\lambda y.y)x$ tại đường đi `fba`, và $(\lambda z.z)w$ tại đường đi `a`. `ExampleContract` co chúng lần lượt, trước hết là redex tại `fba`, rồi redex tại `a`, rồi redex ở gốc (đường đi rỗng), và in ra mỗi hạng thức mới cùng đường đi của nó:

```text
fba (λx.xx)((λz.z)w)
a (λx.xx)w
 ww
```

Đồ thị rút gọn của một hạng thức là tập các hạng thức mà nó đạt tới, cùng các bước giữa chúng. Đồ thị của $M$ có $10$ hạng thức, và @fig:ulc-opening là đồ thị của $(\lambda x.x x)((\lambda y.y)z)$, với $6$ hạng thức. Với η, `Reducts` tìm thấy thêm các bước. `ExampleReducts_eta` in ra các hạng thức mà mỗi hạng thức đạt tới trong một bước β hoặc một bước η:

```text
λx.(λy.fy)x -> λy.fy
λx.(λy.y)x -> λy.y
λx.λy.fxy -> λx.fx
λx.xx ->
```

Hạng thức thứ nhất có ba bước: η ở gốc, β ở bên trong, và η trên $\lambda y.f y$ bên trong. Cả ba cho cùng một hạng thức sai khác α, mà gói in ra một lần. Điều tương tự đúng với hạng thức thứ hai, ở đó cả hai bước cho $\lambda y.y$. Hạng thức thứ ba có một bước η, bên trong $\lambda$ ngoài cùng. Hạng thức cuối không có bước nào, vì $\lambda x.x x$ không phải một η-redex.

## Dạng chuẩn tắc và tính chuẩn hóa

::: definition def:ulc-normalizing (Các hạng thức chuẩn hóa)
Một hạng thức $M$ là **chuẩn hóa yếu** nếu nó có một dạng chuẩn tắc. Nó là **chuẩn hóa mạnh** nếu không có dãy vô hạn nào $M = M_0 \to_\beta M_1 \to_\beta M_2 \to_\beta \cdots$. WN và SN là các tập các hạng thức chuẩn hóa yếu và các hạng thức chuẩn hóa mạnh. Với $M \in \mathrm{SN}$, $\nu(M)$ là độ dài của phép rút gọn dài nhất của $M$.
:::

::: lean def:ulc-normalizing
:::

Một hạng thức chuẩn hóa mạnh là chuẩn hóa yếu: một phép rút gọn không thể tiếp diễn mãi mãi thì dừng lại, tại một dạng chuẩn tắc. Với $M \in \mathrm{SN}$ số $\nu(M)$ tồn tại, vì một hạng thức có hữu hạn redex, nên các phép rút gọn của $M$ tạo thành một cây phân nhánh hữu hạn không có đường đi vô hạn, và một cây như vậy là hữu hạn (@exr:ulc-nu). Một hạng thức chuẩn hóa mạnh vẫn có thể có một đồ thị lớn và các phép rút gọn dài. Hạng thức $(\lambda f.\lambda x.f(f x))(\lambda f.\lambda x.f(f x))$ tính $2^2$ trong cách mã hóa các số bằng các hạng thức mà mục Liên kết ở cuối chương này nhắc lại. Hạng thức này có $12$ hạng thức trong đồ thị rút gọn của nó và $\nu = 6$. Hàm `Longest` của gói tính $\nu$ bằng một phép tìm kiếm trên đồ thị. Trong bảng, $S = \lambda x.\lambda y.\lambda z.x z(y z)$ và $K = \lambda x.\lambda y.x$, hai trong các tổ hợp tử của Curry, các hạng thức đóng mà ông lấy làm các hàm cơ bản [@curry1958].

```text
(λx.xx)((λy.y)z)               6 terms   ν = 3
(λx.x((λy.y)x))((λz.z)w)      10 terms   ν = 4
S K K                          9 terms   ν = 5
(λx.xx)(λy.(λz.z)y)            8 terms   ν = 4
```

Không phải hạng thức nào cũng có dạng chuẩn tắc. Hạng thức $\omega = \lambda x.x x$ áp dụng đối số của nó cho chính đối số đó, và $\Omega = \omega\,\omega$ áp dụng nó cho chính nó.

::: proposition prop:ulc-omega (Các hạng thức không có dạng chuẩn tắc)
1. $\Omega = (\lambda x.x x)(\lambda x.x x)$ có đúng một bước β, $\Omega \to_\beta \Omega$, nên nó không chuẩn hóa yếu.
2. $(\lambda x.y)\,\Omega$ chuẩn hóa yếu và không chuẩn hóa mạnh.
3. $(\lambda x.x x x)(\lambda x.x x x)$ có đúng một phép rút gọn. Phép rút gọn đó không dừng, và kích thước của các hạng thức của nó là $13, 20, 27, \dots$, nên không hạng thức nào lặp lại.
:::

::: proof
1. Redex duy nhất của $\Omega$ là chính $\Omega$, vì hai $\lambda$-hạng thức $\lambda x.x x$ ở dạng chuẩn tắc. Contractum của nó là $(x x)[x := \lambda x.x x] = \Omega$. Vậy mọi phép rút gọn của $\Omega$ là $\Omega \to_\beta \Omega \to_\beta \cdots$, và không bao giờ đạt tới một dạng chuẩn tắc.
2. Co redex ở gốc cho $y[x := \Omega] = y$, một dạng chuẩn tắc. Co $\Omega$ ở bên trong trả lại chính hạng thức đó, nên $(\lambda x.y)\,\Omega \to_\beta (\lambda x.y)\,\Omega \to_\beta \cdots$ là một phép rút gọn vô hạn.
3. Cho $D = \lambda x.x x x$, có kích thước $6$, và cho $T_k = D D D \cdots D$ với $k + 2$ bản sao của $D$, ngoặc về bên trái, sao cho $T_0 = D D$ và $T_{k+1} = T_k D$. Hạng thức $D$ ở dạng chuẩn tắc, nên redex duy nhất của $T_k$ là $D D$ đầu tiên của nó. Co nó cho $(x x x)[x := D] = D D D$ vào chỗ $D D$, nên $T_k \to_\beta T_{k+1}$, và đây là bước duy nhất của $T_k$. Vậy phép rút gọn duy nhất của $T_0$ là $T_0 \to_\beta T_1 \to_\beta T_2 \to_\beta \cdots$. Kích thước của $T_k$ là $13 + 7k$, và không $T_k$ nào ở dạng chuẩn tắc.
:::

::: lean prop:ulc-omega
:::

@fig:ulc-omega vẽ các đồ thị của $\Omega$ và $(\lambda x.y)\,\Omega$, và đồ thị của $K I \Omega$, với $I = \lambda x.x$: hạng thức này đạt tới $\lambda x.x$ trong hai bước, và mỗi hạng thức trong hai hạng thức đầu tiên của nó có một bước tới chính nó.

::: figure fig:ulc-omega {fig=f7-ulc-omega width=1.0}
Ba đồ thị rút gọn có vòng. Trái, $\Omega$ chỉ rút gọn về chính nó, nên nó không có dạng chuẩn tắc. Giữa, $(\lambda x.y)\,\Omega$ đạt tới dạng chuẩn tắc $y$ trong một bước, nhưng nó cũng có một phép rút gọn vô hạn quanh vòng của nó. Phải, $(\lambda x.\lambda y.x)(\lambda x.x)\,\Omega$ đạt tới $\lambda x.x$ trong hai bước, và hai hạng thức đầu tiên của nó có vòng. Các ô của các dạng chuẩn tắc có màu riêng, và các vòng có một màu khác.
:::

Một chương trình rút gọn $\Omega$ thấy lại cùng một hạng thức và có thể dừng. Phép rút gọn của $(\lambda x.x x x)(\lambda x.x x x)$ không bao giờ lặp lại một hạng thức, nên phép thử này không giúp được ở đó. Không phép thử nào dùng được cho mọi hạng thức: Church đã chứng minh rằng không có thuật toán nào quyết định một hạng thức có dạng chuẩn tắc hay không [@church1936a], và F5 xét câu hỏi này như một phần của lý thuyết tính toán được.

::: check chk:ulc-beta-eta
1. Hãy rút gọn $(\lambda x.\lambda y.y x)\,a\,(\lambda z.z)$ về dạng chuẩn tắc.
2. $\lambda x.(\lambda y.y)x$ có phải một η-redex không? Còn $\lambda x.f x x$ thì sao?
3. $K I \Omega$ có chuẩn hóa yếu không? Có chuẩn hóa mạnh không?
:::
