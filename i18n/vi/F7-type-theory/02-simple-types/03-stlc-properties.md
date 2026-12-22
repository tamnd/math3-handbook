---
title: Các tính chất cơ bản
source: content/F7-type-theory/02-simple-types/03-stlc-properties.md
source_hash: "b25f1eee"
translator: agent
reviewed_by: ""
---

Mục này chứng minh các sự kiện về phép định kiểu mà mọi chứng minh về sau đều dùng. Một ngữ cảnh có thể lớn thêm, một phép định kiểu có thể được tháo rời theo từng quy tắc, một hạng thức có kiểu có thể được đặt vào chỗ một biến cùng kiểu, và một bước β bảo toàn kiểu. Sự kiện cuối là **tính bảo toàn kiểu qua rút gọn**. Chiều ngược lại của nó không đúng, và mục này kết thúc với một hạng thức cho thấy điều đó.

Các phát biểu được cho theo phong cách Curry, cho các λ-hạng thức thuần. Các chứng minh dùng được theo phong cách Church mà không cần thay đổi, vì các quy tắc có cùng hình dạng trong cả hai phong cách (@sec:stlc-rules), và mỗi chứng minh đi qua các quy tắc từng cái một. Ở chỗ hai phong cách khác nhau, phát biểu nói rõ điều đó.

## Làm yếu và bổ đề sinh

Viết $\Gamma \subseteq \Delta$ khi mọi mục $x : A$ của $\Gamma$ là một mục của $\Delta$. Khi đó $\Delta$ có thể có nhiều mục hơn $\Gamma$, và theo một thứ tự khác.

::: proposition prop:stlc-weakening (Biến tự do và phép làm yếu)
Cho $\Gamma \vdash M : A$.

1. Mọi biến tự do của $M$ đều thuộc $\operatorname{dom}(\Gamma)$.
2. Nếu $\Gamma \subseteq \Delta$, thì $\Delta \vdash M : A$.
3. Nếu $\Gamma'$ là phần của $\Gamma$ gồm các biến thuộc $\operatorname{FV}(M)$, thì $\Gamma' \vdash M : A$.
:::

::: proof
Các phần 1 và 2 được chứng minh bằng quy nạp theo chiều cao của phép suy dẫn của $\Gamma \vdash M : A$, cho mọi $\Delta$ cùng một lúc. Nếu quy tắc cuối là var, thì $M = x$ với $x : A$ trong $\Gamma$, nên $x \in \operatorname{dom}(\Gamma)$, và $x : A$ có trong $\Delta$, nên var cho $\Delta \vdash x : A$. Nếu quy tắc cuối là ${\to}\mathrm{E}$, cả hai phần suy ra từ giả thiết quy nạp cho hai tiền đề, vì $\operatorname{FV}(P Q) = \operatorname{FV}(P) \cup \operatorname{FV}(Q)$.

Nếu quy tắc cuối là ${\to}\mathrm{I}$, thì $M = \lambda x.P$, $A = B \to C$ và $\Gamma, x : B \vdash P : C$. Với phần 1, giả thiết quy nạp cho $\operatorname{FV}(P) \subseteq \operatorname{dom}(\Gamma) \cup \{ x \}$, và $\operatorname{FV}(\lambda x.P) = \operatorname{FV}(P) \setminus \{ x \}$. Với phần 2, biến $x$ có thể thuộc $\operatorname{dom}(\Delta)$. Hãy đổi tên nó trước: chọn $x'$ không xuất hiện trong $\Delta$ hay ở bất kỳ đâu trong phép suy dẫn. Thay $x$ bằng $x'$ ở mọi chỗ trong phép suy dẫn của $\Gamma, x : B \vdash P : C$ cho một phép suy dẫn của $\Gamma, x' : B \vdash P[x := x'] : C$ có cùng chiều cao, vì mỗi quy tắc vẫn là một quy tắc. Phép quy nạp là theo chiều cao, nên giả thiết áp dụng được cho phép suy dẫn này, với $\Gamma, x' : B \subseteq \Delta, x' : B$, và cho $\Delta, x' : B \vdash P[x := x'] : C$. Khi đó ${\to}\mathrm{I}$ cho $\Delta \vdash \lambda x'.P[x := x'] : B \to C$, và $\lambda x'.P[x := x'] =_\alpha \lambda x.P$. Phần 3 là @exr:stlc-strengthening.
:::

::: lean prop:stlc-weakening
:::

Phần 2 với $\Delta$ là một cách sắp lại thứ tự của $\Gamma$ cho thấy thứ tự của một ngữ cảnh không quan trọng. Phần 3 cho thấy một hạng thức đóng định kiểu được có một kiểu trong ngữ cảnh rỗng.

::: proposition prop:stlc-generation (Bổ đề sinh)
1. Nếu $\Gamma \vdash x : A$, thì $x : A$ có trong $\Gamma$.
2. Nếu $\Gamma \vdash M N : B$, thì có một kiểu $A$ với $\Gamma \vdash M : A \to B$ và $\Gamma \vdash N : A$.
3. Nếu $\Gamma \vdash \lambda x.M : C$ và $x \notin \operatorname{dom}(\Gamma)$, thì $C = A \to B$ với một $A$ và một $B$ nào đó sao cho $\Gamma, x : A \vdash M : B$. Theo phong cách Church, với hạng thức $\lambda x{:}A.M$, kiểu $A$ là kiểu được viết trên $\lambda$.
4. Mọi hạng thức con của một hạng thức định kiểu được đều định kiểu được.
:::

::: proof
Mỗi dạng hạng thức là kết luận của chỉ một quy tắc. Vậy quy tắc cuối của một phép suy dẫn của $\Gamma \vdash M : A$ là var nếu $M$ là một biến, ${\to}\mathrm{E}$ nếu $M$ là một phép áp dụng và ${\to}\mathrm{I}$ nếu $M$ là một phép trừu tượng hóa. Các phần 1 và 2 là các tiền đề của var và ${\to}\mathrm{E}$. Với phần 3 quy tắc cuối là ${\to}\mathrm{I}$, với tiền đề $\Gamma, x' : A \vdash M' : B$ cho một $\lambda x'.M' =_\alpha \lambda x.M$ nào đó; đổi tên $x'$ thành $x$ trong phép suy dẫn này, như trong chứng minh của @prop:stlc-weakening, cho $\Gamma, x : A \vdash M : B$. Phần 4 suy ra từ các phần 2 và 3 bằng quy nạp trên hạng thức: các phần của một phép áp dụng có kiểu trong $\Gamma$, và thân của một phép trừu tượng hóa có một kiểu trong $\Gamma, x : A$.
:::

::: lean prop:stlc-generation
:::

Bổ đề sinh được dùng trong mỗi chứng minh dưới đây, để đi từ một phán đoán về một hạng thức tới các phán đoán về các phần của nó. Nó là lý do mọi chứng minh bằng quy nạp trên các phép suy dẫn cũng có thể được đọc như một chứng minh bằng quy nạp trên các hạng thức.

::: proposition prop:stlc-unique-type (Tính duy nhất của kiểu)
Theo phong cách Church, nếu $\Gamma \vdash M : A$ và $\Gamma \vdash M : A'$, thì $A = A'$.
:::

::: proof
Bằng quy nạp trên $M$. Nếu $M = x$, thì $x : A$ và $x : A'$ đều có trong $\Gamma$ theo phần 1 của @prop:stlc-generation, và $\Gamma$ có một mục cho $x$, nên $A = A'$. Nếu $M = \lambda x{:}B.P$, thì $A = B \to C$ và $A' = B \to C'$ với $\Gamma, x : B \vdash P : C$ và $\Gamma, x : B \vdash P : C'$, theo phần 3; giả thiết quy nạp cho $C = C'$. Nếu $M = P Q$, phần 2 cho $\Gamma \vdash P : B \to A$ và $\Gamma \vdash P : B' \to A'$, và giả thiết quy nạp cho $P$ cho $B \to A = B' \to A'$, nên $A = A'$.
:::

::: lean prop:stlc-unique-type
:::

Theo phong cách Curry mệnh đề này không đúng: $\vdash \lambda x.x : o \to o$ và $\vdash \lambda x.x : (o \to o) \to o \to o$. Trường hợp phép trừu tượng hóa là chỗ chứng minh cần kiểu trên $\lambda$. Lean theo phong cách Church, và `#check` của nó in ra kiểu duy nhất của một hạng thức:

```lean
#check fun (x : Nat) => x
#check fun (f : Nat → Nat) (x : Nat) => f (f x)
```

Lean in ra `fun x => x : Nat → Nat` và `fun f x => f (f x) : (Nat → Nat) → Nat → Nat`.

::: proposition prop:stlc-no-omega (Tự áp dụng không có kiểu)
Không hạng thức định kiểu được nào có một hạng thức con dạng $x x$, với một biến $x$. Vậy các hạng thức $\lambda x.x x$, $\Omega = (\lambda x.x x)(\lambda x.x x)$ và $Y = \lambda f.(\lambda x.f(x x))(\lambda x.f(x x))$ không có kiểu, trong bất kỳ ngữ cảnh nào.
:::

::: proof
Theo phần 4 của @prop:stlc-generation, chỉ cần chỉ ra rằng $x x$ không có kiểu. Nếu $\Gamma \vdash x x : B$, thì phần 2 cho một kiểu $A$ với $\Gamma \vdash x : A \to B$ và $\Gamma \vdash x : A$, và phần 1 cho $x : A \to B$ và $x : A$ trong $\Gamma$. Vì $\Gamma$ có một mục cho $x$, $A = A \to B$. Nhưng kiểu $A \to B$, như một cây, có nhiều nút hơn phần $A$ của nó, nên hai kiểu không bằng nhau.
:::

::: lean prop:stlc-no-omega
:::

## Phép thế và tính bảo toàn kiểu qua rút gọn

::: proposition prop:stlc-substitution (Bổ đề thế cho phép định kiểu)
Nếu $\Gamma, x : A \vdash M : B$ và $\Gamma \vdash N : A$, thì $\Gamma \vdash M[x := N] : B$.
:::

::: proof
Bằng quy nạp trên $M$, cho mọi $\Gamma$ và $B$ cùng một lúc. Cho $\Gamma, x : A \vdash M : B$ và $\Gamma \vdash N : A$.

Nếu $M = x$, thì $B = A$ theo phần 1 của @prop:stlc-generation, và $M[x := N] = N$ có kiểu $A$. Nếu $M = y$ với $y \ne x$, thì $y : B$ có trong $\Gamma$, và $M[x := N] = y$ có kiểu $B$ trong $\Gamma$ theo var. Nếu $M = P Q$, thì phần 2 cho $\Gamma, x : A \vdash P : C \to B$ và $\Gamma, x : A \vdash Q : C$ với một $C$ nào đó, giả thiết quy nạp cho $\Gamma \vdash P[x := N] : C \to B$ và $\Gamma \vdash Q[x := N] : C$, và ${\to}\mathrm{E}$ cho $\Gamma \vdash (P Q)[x := N] : B$.

Nếu $M = \lambda y.P$, hãy đổi tên $y$ sao cho $y \ne x$, $y \notin \operatorname{dom}(\Gamma)$ và $y \notin \operatorname{FV}(N)$. Khi đó $M[x := N] = \lambda y.P[x := N]$ theo @def:ulc-substitution. Phần 3 cho $B = C \to D$ với $\Gamma, x : A, y : C \vdash P : D$, và theo @prop:stlc-weakening đây cũng là $\Gamma, y : C, x : A \vdash P : D$, và $\Gamma, y : C \vdash N : A$. Giả thiết quy nạp, với ngữ cảnh $\Gamma, y : C$, cho $\Gamma, y : C \vdash P[x := N] : D$, và ${\to}\mathrm{I}$ cho $\Gamma \vdash \lambda y.P[x := N] : C \to D$.
:::

::: lean prop:stlc-substitution
:::

Bổ đề này là dạng có kiểu của một quy tắc của logic: nếu $B$ suy ra từ $\Gamma$ và $A$, và $A$ suy ra từ $\Gamma$, thì $B$ suy ra từ $\Gamma$. Chứng minh của $A$ được đặt vào mỗi chỗ mà chứng minh của $B$ đã dùng giả thiết $A$. Đây là cách đọc phép thế trong Chương 3.

::: theorem thm:stlc-subject-reduction (Tính bảo toàn kiểu qua rút gọn)
Nếu $\Gamma \vdash M : A$ và $M \to_\beta N$, thì $\Gamma \vdash N : A$. Vậy nếu $\Gamma \vdash M : A$ và $M \twoheadrightarrow_\beta N$, thì $\Gamma \vdash N : A$.
:::

::: proof
Bằng quy nạp theo định nghĩa của $\to_\beta$ (@def:ulc-beta-eta), cho mọi $\Gamma$ và $A$ cùng một lúc. Trường hợp mang ý tưởng là bước tại gốc, $M = (\lambda x.P) Q \to_\beta P[x := Q] = N$, với $x \notin \operatorname{dom}(\Gamma)$ sau một phép đổi tên. Phần 2 của @prop:stlc-generation cho một kiểu $B$ với $\Gamma \vdash \lambda x.P : B \to A$ và $\Gamma \vdash Q : B$. Phần 3, áp dụng cho phán đoán thứ nhất, cho $\Gamma, x : B \vdash P : A$; kiểu $B$ của $x$ là cùng $B$ đó, vì $B \to A = B' \to A'$ buộc $B = B'$. Bây giờ @prop:stlc-substitution cho $\Gamma \vdash P[x := Q] : A$.

Các trường hợp khác là các bước bên trong một hạng thức. Nếu $M = P Q \to_\beta P' Q = N$ với $P \to_\beta P'$, thì phần 2 cho $\Gamma \vdash P : B \to A$ và $\Gamma \vdash Q : B$; giả thiết quy nạp cho $\Gamma \vdash P' : B \to A$, và ${\to}\mathrm{E}$ cho $\Gamma \vdash P' Q : A$. Một bước trong đối số là tương tự. Nếu $M = \lambda x.P \to_\beta \lambda x.P' = N$, thì phần 3 cho $A = B \to C$ và $\Gamma, x : B \vdash P : C$, giả thiết quy nạp cho $\Gamma, x : B \vdash P' : C$, và ${\to}\mathrm{I}$ cho $\Gamma \vdash \lambda x.P' : A$. Câu thứ hai suy ra bằng quy nạp theo số bước.
:::

::: lean thm:stlc-subject-reduction
:::

Vậy các bước β giữ nguyên kiểu. Đây là tính chất của một ngôn ngữ có kiểu mà theo đó các chương trình của nó không đi sai khi chạy: giá trị mà một chương trình kiểu $A$ tính ra lại có kiểu $A$. Theo phong cách Curry một bước có thể làm tập các kiểu lớn hơn: $N$ giữ mọi kiểu của $M$ và có thể có thêm. `ExampleTypable` kiểm tra định lý trên mọi hạng thức đóng có kích thước tối đa $10$, trong đó kích thước là số nút của cây, như trong Chương 1. Với mỗi hạng thức định kiểu được $M$ và mỗi kết quả rút gọn một bước $N$, nó tính các kiểu chính, mà @sec:stlc-inference định nghĩa, và kiểm tra rằng $N$ định kiểu được và mỗi kiểu của $M$ là một kiểu của $N$. Đầu ra của nó bắt đầu với dòng `10180 6376 5417 301`.

Có $10180$ hạng thức đóng có kích thước tối đa $10$, và $6376$ trong số đó định kiểu được. Chúng có tổng cộng $5417$ kết quả rút gọn một bước, và phép kiểm tra không tìm thấy lỗi nào. Trong $301$ cặp, kết quả rút gọn có thực sự nhiều kiểu hơn hạng thức. Cặp đầu tiên trong số đó, theo thứ tự tìm kiếm, là
$$ \lambda x.\lambda y.(\lambda z.y)(y x) \;:\; \alpha \to (\alpha \to \beta) \to \alpha \to \beta, \qquad \lambda x.\lambda y.y \;:\; \alpha \to \beta \to \beta. $$
Hạng thức bên trái áp dụng $y$ cho $x$, nên kiểu của $y$ phải nhận kiểu của $x$ làm đối số. Bước rút gọn xóa $y x$, và kết quả rút gọn không còn ràng buộc hai kiểu với nhau.

Chiều ngược lại của định lý, tính bảo toàn kiểu qua khai triển, không đúng: một hạng thức có một kết quả rút gọn định kiểu được không nhất thiết định kiểu được. `ExampleTypable_expansion` tìm kiếm các hạng thức đóng theo kích thước, và hạng thức đầu tiên không có kiểu mà có một kết quả rút gọn định kiểu được là
$$ \lambda x.(\lambda y.x)(x x) \to_\beta \lambda x.x \;:\; \alpha \to \alpha. $$
Vế trái có hạng thức con $x x$, nên nó không có kiểu theo @prop:stlc-no-omega, nhưng bước rút gọn xóa $x x$. Hàm $\lambda y.x$ bỏ qua đối số của nó, và đối số là phần không có kiểu. Vậy tập các hạng thức định kiểu được đóng với phép rút gọn nhưng không đóng với phép khai triển. Phép tính có kiểu cũng có ít đẳng thức hơn phép tính không định kiểu: $(\lambda y.x)(x x) =_\beta x$ đúng giữa các hạng thức không định kiểu, nhưng chỉ một vế là hạng thức có kiểu.

::: check chk:stlc-properties
1. Hãy dùng @prop:stlc-generation để chỉ ra rằng $\lambda x.\lambda y.x y(y x)$ không có kiểu trong ngữ cảnh rỗng.
2. Trong bước $(\lambda x.x)(\lambda y.y) \to_\beta \lambda y.y$, kết quả rút gọn có kiểu chính $\alpha \to \alpha$. Kiểu chính của hạng thức bên trái là gì, và bước này có làm tập các kiểu lớn hơn không?
3. Chứng minh của @prop:stlc-substitution dùng điều kiện $y \notin \operatorname{FV}(N)$ ở đâu?
:::
