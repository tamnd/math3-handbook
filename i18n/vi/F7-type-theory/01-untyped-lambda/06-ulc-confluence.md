---
title: Tính hợp lưu
source: content/F7-type-theory/01-untyped-lambda/06-ulc-confluence.md
source_hash: "15e3e522"
translator: agent
reviewed_by: ""
---

Một hạng thức có thể có nhiều redex, nên nó có thể có nhiều phép rút gọn. Mục này chứng minh rằng việc chọn lựa không thay đổi kết quả cuối cùng: hai phép rút gọn của cùng một hạng thức luôn có thể được tiếp tục tới một hạng thức chung. Đây là định lý của Church và Rosser [@churchrosser1936]. Ta đưa ra chứng minh của Tait và Martin-Löf theo phiên bản của Takahashi [@takahashi1995], phiên bản dùng phép rút gọn song song và khai triển đầy đủ của một hạng thức.

## Tính chất kim cương

Cho $\to$ là một [[relation|quan hệ hai ngôi]] trên một tập, và cho $\twoheadrightarrow$ là quan hệ của không hoặc nhiều bước $\to$, như trong @def:ulc-beta-eta.

::: definition def:ulc-confluent (Tính chất kim cương và tính hợp lưu)
1. Quan hệ $\to$ có **tính chất kim cương** nếu với mọi $M$, $N_1$ và $N_2$ với $M \to N_1$ và $M \to N_2$ có một $P$ với $N_1 \to P$ và $N_2 \to P$.
2. Quan hệ $\to$ là **hợp lưu** nếu $\twoheadrightarrow$ có tính chất kim cương: nếu $M \twoheadrightarrow N_1$ và $M \twoheadrightarrow N_2$, thì $N_1 \twoheadrightarrow P$ và $N_2 \twoheadrightarrow P$ với một $P$ nào đó.
:::

::: lean def:ulc-confluent
:::

Kế hoạch đơn giản nhất là chứng minh rằng $\to_\beta$ có tính chất kim cương. Kế hoạch này thất bại vì một lý do nhỏ: $(\lambda x.x)y \to_\beta y$, và $y$ không có bước nào, nên hai bước bằng nhau từ $(\lambda x.x)y$ không thể khép lại. Kế hoạch tiếp theo là cho phép không bước nào, và chứng minh tính chất kim cương cho quan hệ “$M \to_\beta N$ hoặc $M = N$”. Kế hoạch này cũng thất bại, vì một lý do sâu hơn.

::: proposition prop:ulc-diamond-fails (Nhiều nhất một bước β không có tính chất kim cương)
Hạng thức $M = (\lambda x.x x)((\lambda y.y)z)$ có các bước $M \to_\beta (\lambda y.y)z((\lambda y.y)z)$ và $M \to_\beta (\lambda x.x x)z$, và không có hạng thức nào được đạt tới từ cả hai hạng thức này trong nhiều nhất một bước.
:::

::: proof
Bước ở gốc cho $(x x)[x := (\lambda y.y)z]$, và bước bên trong đối số cho $(\lambda x.x x)z$. Hạng thức $(\lambda x.x x)z$ có một redex, và kết quả rút gọn một bước duy nhất của nó là $z z$. Hạng thức $(\lambda y.y)z((\lambda y.y)z)$ có hai redex, và các kết quả rút gọn một bước của nó là $z((\lambda y.y)z)$ và $(\lambda y.y)z z$. Vậy hạng thức thứ nhất đạt tới chính nó, $z((\lambda y.y)z)$ và $(\lambda y.y)z z$ trong nhiều nhất một bước, và hạng thức thứ hai đạt tới chính nó và $z z$. Hai tập này không có hạng thức chung nào.
:::

::: lean prop:ulc-diamond-fails
:::

@fig:ulc-diamond cho thấy vấn đề. Bước ở gốc đã tạo ra hai bản sao của redex $(\lambda y.y)z$, nên vế trái cần hai bước để bắt kịp một bước ở vế phải. Một bước cũng có thể xóa một redex, như trong $(\lambda x.y)\,\Omega \to_\beta y$, và khi đó vế kia cần không bước nào.

::: figure fig:ulc-diamond {fig=f7-ulc-diamond width=1.0}
Trái, tính chất kim cương: hai bước đã cho từ $M$ là nét liền, và hai bước gặp nhau tại $P$ là nét đứt. Phải, hạng thức $(\lambda x.x x)((\lambda y.y)z)$ của @fig:ulc-opening. Hai kết quả rút gọn một bước của nó gặp nhau tại $z z$, nhưng kết quả bên trái cần hai bước, vì bước ở gốc đã sao chép redex $(\lambda y.y)z$.
:::

Tính chất kim cương của một quan hệ truyền sang các dãy bước của nó, bằng cách lát các hình kim cương.

::: lemma lem:ulc-tiling (Lát gạch)
Nếu $\to$ có tính chất kim cương, thì $\twoheadrightarrow$ có tính chất kim cương, nên $\to$ là hợp lưu.
:::

::: proof
Viết $M \to^n N$ khi $N$ được đạt tới từ $M$ trong đúng $n$ bước. Trước hết ta chứng minh, bằng [[proof-by-induction|quy nạp]] theo $n$: nếu $M \to N_1$ và $M \to^n N_2$, thì có một $P$ với $N_1 \to^n P$ và $N_2 \to P$. Với $n = 0$ lấy $P = N_1$. Với $n + 1$, cho $M \to^n N' \to N_2$. Giả thiết quy nạp cho $P'$ với $N_1 \to^n P'$ và $N' \to P'$. Tính chất kim cương, áp dụng cho $N' \to P'$ và $N' \to N_2$, cho $P$ với $P' \to P$ và $N_2 \to P$. Vậy $N_1 \to^{n+1} P$ và $N_2 \to P$.

Bây giờ cho $M \to^m N_1$ và $M \twoheadrightarrow N_2$, và quy nạp theo $m$. Với $m = 0$ lấy $P = N_2$. Với $m + 1$, cho $M \to^m N' \to N_1$. Giả thiết quy nạp cho $P'$ với $N' \twoheadrightarrow P'$ và $N_2 \twoheadrightarrow P'$. Phần thứ nhất, áp dụng cho $N' \to N_1$ và $N' \twoheadrightarrow P'$, cho $P$ với $P' \to P$ và $N_1 \twoheadrightarrow P$. Vậy $N_2 \twoheadrightarrow P' \to P$.
:::

::: lean lem:ulc-tiling
:::

Bổ đề lát gạch cũng dùng được với một quan hệ thứ hai thay cho $\to$. Nếu $\to \subseteq \Rightarrow \subseteq \twoheadrightarrow$ với một quan hệ $\Rightarrow$ nào đó, thì không hoặc nhiều bước $\Rightarrow$ cũng là không hoặc nhiều bước $\to$. Vậy nếu $\Rightarrow$ có tính chất kim cương, thì $\to$ là hợp lưu. Kế hoạch là tìm một quan hệ $\Rightarrow$ như vậy cho β.

## Phép rút gọn song song

Một bước song song co một tập redex bất kỳ của một hạng thức cùng một lúc, kể cả tập rỗng.

::: definition def:ulc-parallel (Phép rút gọn song song)
Quan hệ $M \Rightarrow N$ trên các hạng thức là quan hệ nhỏ nhất với bốn quy tắc sau.

1. $x \Rightarrow x$ với mọi biến $x$.
2. Nếu $M \Rightarrow M'$, thì $\lambda x.M \Rightarrow \lambda x.M'$.
3. Nếu $M \Rightarrow M'$ và $N \Rightarrow N'$, thì $M N \Rightarrow M' N'$.
4. Nếu $M \Rightarrow M'$ và $N \Rightarrow N'$, thì $(\lambda x.M) N \Rightarrow M'[x := N']$.
:::

::: lean def:ulc-parallel
:::

Quy tắc 3 cho $(\lambda x.M) N$ giữ lại redex, và quy tắc 4 co nó. Một hạng thức $N$ với $M \Rightarrow N$ là một kết quả rút gọn song song của $M$. Vậy hạng thức $(\lambda x.x x)((\lambda y.y)z)$ có bốn kết quả rút gọn song song: chính nó, $(\lambda y.y)z((\lambda y.y)z)$, $(\lambda x.x x)z$ và $z z$. Kết quả cuối cùng co cả hai redex trong một bước song song, và điều này lấp khoảng trống của @prop:ulc-diamond-fails.

::: lemma lem:ulc-parallel (Phép rút gọn song song)
1. $M \Rightarrow M$ với mọi hạng thức $M$.
2. Nếu $M \to_\beta N$, thì $M \Rightarrow N$. Nếu $M \Rightarrow N$, thì $M \twoheadrightarrow_\beta N$.
3. Nếu $M \Rightarrow M'$ và $N \Rightarrow N'$, thì $M[x := N] \Rightarrow M'[x := N']$.
:::

::: proof
1. Bằng quy nạp theo kích thước của $M$, với các quy tắc 1, 2 và 3.
2. Với khẳng định thứ nhất, quy nạp theo bước $M \to_\beta N$. Một bước ở gốc là quy tắc 4 với $M \Rightarrow M$ và $N \Rightarrow N$ từ phần 1. Một bước bên trong một hạng thức là quy tắc 2 hoặc 3, với phần 1 cho phần không thay đổi. Với khẳng định thứ hai, quy nạp theo các quy tắc của $\Rightarrow$. Trong quy tắc 4, giả thiết quy nạp cho $M \twoheadrightarrow_\beta M'$ và $N \twoheadrightarrow_\beta N'$, nên $(\lambda x.M) N \twoheadrightarrow_\beta (\lambda x.M') N' \to_\beta M'[x := N']$. Các quy tắc khác tương tự.
3. Bằng quy nạp theo các quy tắc của $M \Rightarrow M'$, với bổ đề thế (@thm:ulc-substitution-lemma) trong trường hợp của quy tắc 4. @exr:ulc-triangle-proof yêu cầu các chi tiết.
:::

::: lean lem:ulc-parallel
:::

Vậy $\to_\beta \subseteq \Rightarrow \subseteq \twoheadrightarrow_\beta$, như kế hoạch cần.

## Khai triển đầy đủ

Một kết quả rút gọn song song của một hạng thức là đặc biệt: kết quả co tất cả các redex của nó.

::: definition def:ulc-development (Khai triển đầy đủ)
**Khai triển đầy đủ** $M^*$ của một hạng thức $M$ được định nghĩa bằng đệ quy theo $M$:
$$ \begin{gathered} x^* = x, \qquad (\lambda x.M)^* = \lambda x.M^*, \\ ((\lambda x.M) N)^* = M^*[x := N^*], \\ (M N)^* = M^* N^* \text{ nếu } M \text{ không phải là một phép } \lambda\text{-trừu tượng hóa}. \end{gathered} $$
:::

::: lean def:ulc-development
:::

Theo quy tắc 4 và một phép quy nạp theo $M$, $M \Rightarrow M^*$. Hàm `Develop` của gói đi theo bốn điều kiện trên các hạng thức có chỉ số, với hàm `Beta` của @alg:ulc-subst cho điều kiện thứ ba.

```go file=examples/F7/ulc/develop.go region=develop
// Develop gives the complete development M* of m: it contracts every redex
// of m at once, from the inside out. x* = x, (λx.M)* = λx.M*,
// ((λx.M)N)* = M*[x := N*], and (MN)* = M* N* when M is not a λ.
func Develop(m *Term) *Term {
    switch m.Kind {
    case Lam:
        return &Term{Kind: Lam, Name: m.Name, Body: Develop(m.Body)}
    case App:
        if m.Fun.Kind == Lam {
            return Beta(Develop(m.Fun.Body), Develop(m.Arg))
        }
        return A(Develop(m.Fun), Develop(m.Arg))
    }
    return m
}

```

@fig:ulc-development cho thấy khai triển đầy đủ của hạng thức $(\lambda x.x((\lambda y.y)x))((\lambda z.z)w)$ của @sec:ulc-beta-eta, dưới dạng ba bước từ trong ra ngoài. `ExampleDevelop` in ra $M^*$ và các kết quả rút gọn song song của $M$, mỗi kết quả với câu trả lời cho câu hỏi nó có đạt tới $M^*$ trong một bước song song hay không:

```text
(λx.x((λy.y)x))((λz.z)w) * = ww redexes 3
  => (λx.x((λy.y)x))((λz.z)w) true
  => (λx.x((λy.y)x))w true
  => (λx.xx)((λz.z)w) true
  => (λx.xx)w true
  => (λz.z)w((λy.y)((λz.z)w)) true
  => w((λy.y)w) true
  => (λz.z)w((λz.z)w) true
  => ww true
```

Hạng thức này có ba redex và do đó có nhiều nhất $2^3 = 8$ tập redex để co, và ở đây tám tập cho tám hạng thức khác nhau.

::: figure fig:ulc-development {fig=f7-ulc-development width=1.0}
Khai triển đầy đủ của $M = (\lambda x.x((\lambda y.y)x))((\lambda z.z)w)$, mỗi lần một redex từ trong ra ngoài. Nhãn phía trên mỗi mũi tên là redex mà bước đó co: trước hết là $(\lambda y.y)x$ bên trong hàm, rồi đối số $(\lambda z.z)w$, rồi redex ở gốc. Kết quả là $M^* = w w$.
:::

::: theorem thm:ulc-triangle (Tính chất tam giác)
Nếu $M \Rightarrow N$, thì $N \Rightarrow M^*$.
:::

::: proof
Bằng quy nạp theo kích thước của $M$.

1. Nếu $M$ là một biến, thì $N = M = M^*$.
2. Nếu $M = \lambda x.P$, thì $N = \lambda x.P'$ với $P \Rightarrow P'$, vì quy tắc 2 là quy tắc duy nhất cho một phép λ-trừu tượng hóa. Giả thiết quy nạp cho $P' \Rightarrow P^*$, và quy tắc 2 cho $N \Rightarrow \lambda x.P^* = M^*$.
3. Nếu $M = P Q$ và $P$ không phải là một phép λ-trừu tượng hóa, thì $N = P' Q'$ với $P \Rightarrow P'$ và $Q \Rightarrow Q'$, theo quy tắc 3. Giả thiết quy nạp và quy tắc 3 cho $N \Rightarrow P^* Q^* = M^*$.
4. Nếu $M = (\lambda x.P) Q$, thì $M^* = P^*[x := Q^*]$, và có hai trường hợp. Nếu quy tắc cuối là quy tắc 3, thì $N = (\lambda x.P') Q'$ với $P \Rightarrow P'$ và $Q \Rightarrow Q'$, và quy tắc 4 với giả thiết quy nạp $P' \Rightarrow P^*$ và $Q' \Rightarrow Q^*$ cho $N \Rightarrow P^*[x := Q^*]$. Nếu quy tắc cuối là quy tắc 4, thì $N = P'[x := Q']$ với $P \Rightarrow P'$ và $Q \Rightarrow Q'$, và phần 3 của @lem:ulc-parallel với cùng các giả thiết quy nạp đó cho $N \Rightarrow P^*[x := Q^*]$.
:::

::: lean thm:ulc-triangle
:::

@fig:ulc-triangle vẽ hình tam giác và cho thấy nó trên một hạng thức có bốn kết quả rút gọn song song.

::: figure fig:ulc-triangle {fig=f7-ulc-triangle width=1.0}
Trái, tính chất tam giác: từ $M \Rightarrow N$ suy ra $N \Rightarrow M^*$, nên mọi kết quả rút gọn song song của $M$ gặp $M^*$ sau thêm một bước song song. Phải, bốn kết quả rút gọn song song của $(\lambda x.x x)((\lambda y.y)z)$, tất cả đều đạt tới $M^* = z z$ trong một bước song song.
:::

Hàm `TriangleCounterexample` của gói kiểm tra tính chất tam giác trên mọi hạng thức có kích thước nhiều nhất $8$ mà các biến tự do nằm trong $\{ z \}$, kể cả các hạng thức đóng. Hàm `ExampleTriangleCounterexample` in ra, với mỗi kích thước $n$, số các hạng thức như vậy có kích thước $n$, số các cặp $M \Rightarrow N$ đã kiểm tra tới lúc đó, và việc không có cặp nào thất bại:

```text
1 1 1 true
2 2 3 true
3 4 7 true
4 12 21 true
5 38 72 true
6 127 254 true
7 464 973 true
8 1763 3949 true
```

## Định lý Church-Rosser

::: theorem thm:ulc-church-rosser (Church và Rosser)
Quan hệ $\to_\beta$ là hợp lưu: nếu $M \twoheadrightarrow_\beta N_1$ và $M \twoheadrightarrow_\beta N_2$, thì có một hạng thức $P$ với $N_1 \twoheadrightarrow_\beta P$ và $N_2 \twoheadrightarrow_\beta P$.
:::

::: proof
Nếu $M \Rightarrow N_1$ và $M \Rightarrow N_2$, thì $N_1 \Rightarrow M^*$ và $N_2 \Rightarrow M^*$ theo @thm:ulc-triangle, nên $\Rightarrow$ có tính chất kim cương. Theo @lem:ulc-parallel, $\to_\beta \subseteq \Rightarrow \subseteq \twoheadrightarrow_\beta$, nên không hoặc nhiều bước $\Rightarrow$ cũng là không hoặc nhiều bước $\to_\beta$. Theo @lem:ulc-tiling, $\twoheadrightarrow_\beta$ có tính chất kim cương.
:::

::: lean thm:ulc-church-rosser
:::

Định lý có các hệ quả mà phần còn lại của tập sách dùng liên tục.

::: proposition prop:ulc-unique-normal-form (Các hệ quả của tính hợp lưu)
1. $M =_\beta N$ khi và chỉ khi $M$ và $N$ có một kết quả rút gọn chung: $M \twoheadrightarrow_\beta P$ và $N \twoheadrightarrow_\beta P$ với một $P$ nào đó.
2. Một hạng thức có nhiều nhất một dạng chuẩn tắc.
3. Hai dạng chuẩn tắc khác nhau không bằng nhau theo β. Đặc biệt $\lambda x.\lambda y.x \neq_\beta \lambda x.\lambda y.y$, nên không phải mọi hạng thức đều bằng nhau theo β.
:::

::: proof
1. Một kết quả rút gọn chung cho $M =_\beta P =_\beta N$. Với chiều ngược lại, @exr:ulc-church-rosser-proof chỉ ra rằng quan hệ “có một kết quả rút gọn chung” là một [[equivalence-relation|quan hệ tương đương]], với @thm:ulc-church-rosser cho tính bắc cầu. Nó chứa $\to_\beta$, nên nó chứa $=_\beta$.
2. Nếu $N_1$ và $N_2$ là các dạng chuẩn tắc của $M$, thì chúng có một kết quả rút gọn chung $P$ theo @thm:ulc-church-rosser. Một hạng thức ở dạng chuẩn tắc không có bước nào, nên $N_1 = P = N_2$.
3. Nếu $N_1 =_\beta N_2$ ở dạng chuẩn tắc, phần 1 cho một kết quả rút gọn chung, và như ở phần 2, $N_1 = N_2$. Các hạng thức $\lambda x.\lambda y.x$ và $\lambda x.\lambda y.y$ ở dạng chuẩn tắc, và chúng không tương đương α.
:::

::: lean prop:ulc-unique-normal-form
:::

Phần 3 là tính phi mâu thuẫn của phép tính: các đẳng thức $M =_\beta N$ không chứng minh mọi đẳng thức. Church và Rosser đã chứng minh định lý của họ vì lý do này [@churchrosser1936].

## Tính hợp lưu với η

Cùng các câu hỏi đó nảy sinh cho η và cho βη. Với η chứng minh ngắn, vì một bước η không bao giờ sao chép hay xóa một redex.

::: proposition prop:ulc-eta-confluent (η là hợp lưu)
Nếu $M \to_\eta N_1$ và $M \to_\eta N_2$, thì $N_1 = N_2$ hoặc có một $P$ với $N_1 \to_\eta P$ và $N_2 \to_\eta P$. Vậy $\to_\eta$ là hợp lưu.
:::

::: proof
Khẳng định thứ nhất là @exr:ulc-eta. Nó nói rằng quan hệ “$M \to_\eta N$ hoặc $M = N$” có tính chất kim cương. Không hoặc nhiều bước của quan hệ này cũng là không hoặc nhiều bước $\to_\eta$, nên @lem:ulc-tiling cho khẳng định thứ hai.
:::

::: lean prop:ulc-eta-confluent
:::

Quan hệ $\to_{\beta\eta}$ cũng hợp lưu. Chứng minh chỉ ra rằng $\twoheadrightarrow_\beta$ và $\twoheadrightarrow_\eta$ giao hoán, rồi ghép hai quan hệ hợp lưu đó lại; xem Barendregt [@barendregt1984, Chapter 3]. Vậy một hạng thức có nhiều nhất một dạng chuẩn tắc βη, và $M =_{\beta\eta} N$ khi và chỉ khi $M \twoheadrightarrow_{\beta\eta} P$ và $N \twoheadrightarrow_{\beta\eta} P$ với một $P$ nào đó.

::: check chk:ulc-confluence
1. Hãy liệt kê các kết quả rút gọn song song của $(\lambda x.y)((\lambda z.z)w)$, và tìm khai triển đầy đủ của nó.
2. Bản thân $\to_\eta$ có tính chất kim cương không? Hãy xét $\lambda x.f x$.
3. Vì sao phần 2 của @prop:ulc-unique-normal-form không nói rằng một hạng thức có đúng một dạng chuẩn tắc?
:::
