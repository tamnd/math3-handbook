---
title: Phương pháp của Tait
source: content/F7-type-theory/02-simple-types/06-stlc-tait.md
source_hash: "aef9b378"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng mọi phép rút gọn của một hạng thức có kiểu đều dừng, dù redex nào được co ở mỗi bước. Chứng minh của @sec:stlc-weak không cho điều này, vì nó đi theo một chiến lược. Phương pháp là của Tait: định nghĩa cho mỗi kiểu một tập hạng thức, các hạng thức khả quy của kiểu đó, và chứng minh rằng chúng chuẩn hóa mạnh và rằng mọi hạng thức có kiểu đều khả quy. Mục này bắt đầu với một kế hoạch và một bảng các tính chất.

Các hạng thức trong mục này là các λ-hạng thức thuần, và phép định kiểu theo phong cách Curry. Một phép rút gọn của một hạng thức phong cách Church khi xóa kiểu cho một phép rút gọn của bản xóa kiểu của nó, từng bước một, nên các kết quả cũng đúng cho các hạng thức phong cách Church. SN là tập các hạng thức thuần chuẩn hóa mạnh, và $\nu(M)$ với $M \in \mathrm{SN}$ là độ dài của phép rút gọn dài nhất của $M$ (@def:ulc-normalizing).

## Vì sao quy nạp trên hạng thức thất bại

Một chứng minh rằng mọi hạng thức có kiểu đều thuộc SN bằng quy nạp trên hạng thức gãy ở phép áp dụng. Nếu $M$ và $N$ thuộc SN, thì $M N$ không nhất thiết thuộc SN: $\lambda x.x x$ ở dạng chuẩn tắc, và $(\lambda x.x x)(\lambda x.x x) = \Omega$ không có dạng chuẩn tắc. Phép định kiểu phải đi vào phép quy nạp, và nó phải nói về một hạng thức có kiểu hàm một điều mạnh hơn việc nó thuộc SN. Nó phải nói rằng hạng thức đó cho một hạng thức chuẩn hóa mạnh khi được áp dụng cho một đối số chuẩn hóa mạnh có kiểu đúng. Ý tưởng của Tait là biến điều này thành định nghĩa, bằng quy nạp trên kiểu.

::: definition def:stlc-reducible (Hạng thức khả quy)
Với mỗi kiểu $A$ định nghĩa một tập $\mathrm{Red}_A$ các hạng thức thuần bằng quy nạp trên $A$:

1. $\mathrm{Red}_A = \mathrm{SN}$ với một nguyên tử $A$;
2. $\mathrm{Red}_{A \to B}$ là tập các hạng thức $M$ sao cho $M N \in \mathrm{Red}_B$ với mọi $N \in \mathrm{Red}_A$.

Một hạng thức thuộc $\mathrm{Red}_A$ là một **hạng thức khả quy** kiểu $A$. Một hạng thức là trung tính nếu nó không phải là một phép trừu tượng hóa, tức là nếu nó là một biến hoặc một phép áp dụng.
:::

::: lean def:stlc-reducible
:::

Các tập $\mathrm{Red}_A$ chứa các hạng thức thuần, có kiểu hay không. Một hạng thức trung tính $M$ có tính chất là đặt nó trước một đối số không tạo ra redex nào: các redex của $M N$ là các redex của $M$ và của $N$, vì $M$ không phải là một $\lambda$.

## Kế hoạch

Chứng minh có bốn bước.

1. Chứng minh ba tính chất của mỗi tập $\mathrm{Red}_A$, bằng quy nạp trên $A$ (@prop:stlc-reducible-sn). Tính chất thứ nhất nói rằng các hạng thức khả quy chuẩn hóa mạnh; hai tính chất kia là những gì phép quy nạp cần để đi qua.
2. Chứng minh rằng một phép trừu tượng hóa là khả quy khi thân của nó khả quy sau khi một hạng thức khả quy bất kỳ được đặt vào chỗ biến của nó (@lem:stlc-abstraction).
3. Chứng minh rằng một hạng thức có kiểu, với các hạng thức khả quy đặt vào chỗ các biến tự do của nó, là khả quy (@thm:stlc-tait), bằng quy nạp trên phép suy dẫn định kiểu. Bước 2 là trường hợp của ${\to}\mathrm{I}$.
4. Đặt chính các biến vào chỗ các biến tự do (@thm:stlc-strong-normalization). Các biến là khả quy theo bước 1, nên mọi hạng thức có kiểu đều khả quy, và vì thế chuẩn hóa mạnh.

Bảng liệt kê các vị từ. Mỗi hàng được định nghĩa hoặc chứng minh bằng quy nạp trên kiểu.

| Vị từ | Với một nguyên tử $A$ | Với $A \to B$ |
| --- | --- | --- |
| $M \in \mathrm{Red}_A$ | $M \in \mathrm{SN}$ | $M N \in \mathrm{Red}_B$ với mọi $N \in \mathrm{Red}_A$ |
| CR1: $\mathrm{Red}_A \subseteq \mathrm{SN}$ | định nghĩa | từ CR1 cho $B$ và CR3 cho $A$ |
| CR2: đóng với $\to_\beta$ | một kết quả rút gọn của một hạng thức thuộc SN thì thuộc SN | từ CR2 cho $B$ |
| CR3: một hạng thức trung tính có mọi kết quả rút gọn một bước thuộc $\mathrm{Red}_A$ thì thuộc $\mathrm{Red}_A$ | một phép rút gọn vô hạn đi qua một kết quả rút gọn một bước | từ CR1 và CR2 cho $A$ và CR3 cho $B$ |

@fig:stlc-reducibility vẽ các tập này.

::: figure fig:stlc-reducibility {fig=f7-stlc-reducibility width=1.0}
Các hạng thức khả quy của ba kiểu. Với mỗi kiểu $A$, hộp ngoài là tập mọi hạng thức thuần, hộp giữa là SN, và hộp trong là $\mathrm{Red}_A$; hạng thức $\Omega$ nằm ngoài SN. Với nguyên tử $o$ hộp trong là toàn bộ SN. Với $o \to o$ nó nhỏ hơn: $\lambda x.x x$ thuộc SN nhưng không thuộc $\mathrm{Red}_{o \to o}$, vì khi áp dụng cho $\lambda x.x x$, hạng thức thuộc SN, nó cho $\Omega$. Với $(o \to o) \to o$, với $\omega = \lambda x.x x$, hạng thức $\lambda f.f\,\omega\,\omega$ thuộc SN nhưng không thuộc $\mathrm{Red}_{(o \to o) \to o}$, vì khi áp dụng cho $\lambda a.a$, hạng thức thuộc $\mathrm{Red}_{o \to o}$, nó rút gọn về $\Omega$. Nhưng $\lambda x.x x$ thuộc $\mathrm{Red}_{(o \to o) \to o}$, vì $N N \in \mathrm{SN}$ với mỗi $N \in \mathrm{Red}_{o \to o}$. Biến $y : o$, $\lambda x.x$ và $\lambda f.f y$ là các hạng thức có kiểu của ba kiểu, và chúng nằm trong các hộp trong.
:::

## Bước 1: ba tính chất

::: proposition prop:stlc-reducible-sn (Các tính chất của hạng thức khả quy)
Với mọi kiểu $A$:

1. (CR1) $\mathrm{Red}_A \subseteq \mathrm{SN}$.
2. (CR2) Nếu $M \in \mathrm{Red}_A$ và $M \to_\beta M'$, thì $M' \in \mathrm{Red}_A$.
3. (CR3) Nếu $M$ trung tính và mọi $M'$ với $M \to_\beta M'$ thuộc $\mathrm{Red}_A$, thì $M \in \mathrm{Red}_A$.

Đặc biệt, theo CR3, mọi biến thuộc $\mathrm{Red}_A$, vì một biến là trung tính và không có kết quả rút gọn một bước nào.
:::

::: proof
Bằng quy nạp trên $A$, chứng minh ba tính chất cùng nhau.

Cho $A$ là một nguyên tử, để $\mathrm{Red}_A = \mathrm{SN}$. CR1 đúng theo định nghĩa. Với CR2, một phép rút gọn vô hạn của $M'$ sẽ cho một phép rút gọn vô hạn của $M$, với bước $M \to_\beta M'$ ở đầu. Với CR3, một phép rút gọn vô hạn của $M$ bắt đầu với một bước $M \to_\beta M'$ và tiếp tục như một phép rút gọn vô hạn của $M'$; nên nếu mọi $M'$ như vậy thuộc SN, thì $M$ cũng vậy.

Cho kiểu là $A \to B$, với ba tính chất đã biết cho $A$ và cho $B$.

Với CR1, cho $M \in \mathrm{Red}_{A \to B}$, và cho $x$ là một biến. Khi đó $x \in \mathrm{Red}_A$ theo CR3 cho $A$, nên $M x \in \mathrm{Red}_B$, và $M x \in \mathrm{SN}$ theo CR1 cho $B$. Một phép rút gọn vô hạn $M \to_\beta M_1 \to_\beta M_2 \to_\beta \cdots$ sẽ cho phép rút gọn vô hạn $M x \to_\beta M_1 x \to_\beta M_2 x \to_\beta \cdots$, nên không có phép nào như vậy, và $M \in \mathrm{SN}$.

Với CR2, cho $M \in \mathrm{Red}_{A \to B}$, $M \to_\beta M'$ và $N \in \mathrm{Red}_A$. Khi đó $M N \in \mathrm{Red}_B$ và $M N \to_\beta M' N$, nên $M' N \in \mathrm{Red}_B$ theo CR2 cho $B$. Vậy $M' \in \mathrm{Red}_{A \to B}$.

Với CR3, tính chất mang ý tưởng, cho $M$ trung tính với mọi kết quả rút gọn một bước của nó thuộc $\mathrm{Red}_{A \to B}$, và cho $N \in \mathrm{Red}_A$. Ta phải chỉ ra $M N \in \mathrm{Red}_B$. Theo CR1 cho $A$, $N \in \mathrm{SN}$, và ta chứng minh khẳng định bằng quy nạp theo $\nu(N)$. Hạng thức $M N$ là trung tính, nên theo CR3 cho $B$ chỉ cần chỉ ra rằng mỗi kết quả rút gọn một bước của $M N$ thuộc $\mathrm{Red}_B$. Vì $M$ không phải là một phép trừu tượng hóa, $M N$ không phải là một redex, và một bước của $M N$ là một bước bên trong $M$ hoặc một bước bên trong $N$. Một bước $M N \to_\beta M' N$ cho $M' \in \mathrm{Red}_{A \to B}$ theo giả thiết, nên $M' N \in \mathrm{Red}_B$. Một bước $M N \to_\beta M N'$ cho $N' \in \mathrm{Red}_A$ theo CR2 cho $A$, và $\nu(N') < \nu(N)$, nên $M N' \in \mathrm{Red}_B$ theo giả thiết quy nạp.
:::

::: lean prop:stlc-reducible-sn
:::

CR3 là chỗ cần đến các hạng thức trung tính. Nếu $M$ là một phép trừu tượng hóa $\lambda x.P$, thì $M N$ sẽ có bước $(\lambda x.P) N \to_\beta P[x := N]$ tại gốc, bước này không phải là một bước bên trong $M$ hay $N$. Giả thiết về các kết quả rút gọn của $M$ sẽ không nói gì về bước đó. Bước 2 xử lý trường hợp này.

## Bước 2: phép trừu tượng hóa

Bước này dùng một sự kiện về phép thế và phép rút gọn.

::: lemma lem:stlc-subst-step (Phép thế giữ các bước)
Nếu $P \to_\beta P'$, thì $P[x := N] \to_\beta P'[x := N]$ với mọi hạng thức $N$ và mọi biến $x$.
:::

::: proof
Bằng quy nạp theo định nghĩa của $\to_\beta$. Với một bước tại gốc, $P = (\lambda y.Q) R$ và $P' = Q[y := R]$, với $y$ được đổi tên để $y \ne x$ và $y \notin \operatorname{FV}(N)$. Khi đó $P[x := N] = (\lambda y.Q[x := N])(R[x := N])$, hạng thức bước tới $Q[x := N][y := R[x := N]]$, và đây là $Q[y := R][x := N] = P'[x := N]$ theo bổ đề thế (@thm:ulc-substitution-lemma). Một bước bên trong một phần của $P$ trở thành một bước bên trong cùng phần đó của $P[x := N]$, theo giả thiết quy nạp.
:::

::: lean lem:stlc-subst-step
:::

::: lemma lem:stlc-abstraction (Phép trừu tượng hóa khả quy)
Nếu $P[x := N] \in \mathrm{Red}_B$ với mọi $N \in \mathrm{Red}_A$, thì $\lambda x.P \in \mathrm{Red}_{A \to B}$.
:::

::: proof
Cho $N \in \mathrm{Red}_A$; ta phải chỉ ra $(\lambda x.P) N \in \mathrm{Red}_B$. Biến $x$ thuộc $\mathrm{Red}_A$, nên $P = P[x := x] \in \mathrm{Red}_B$, và $P \in \mathrm{SN}$ theo CR1; cũng vậy $N \in \mathrm{SN}$. Ta chứng minh khẳng định bằng quy nạp theo $\nu(P) + \nu(N)$, cho mọi $P$ có tính chất của bổ đề và mọi $N \in \mathrm{Red}_A$.

Hạng thức $(\lambda x.P) N$ là trung tính, nên theo CR3 cho $B$ chỉ cần chỉ ra rằng mỗi kết quả rút gọn một bước của nó thuộc $\mathrm{Red}_B$. Có ba loại.

1. Bước tại gốc cho $P[x := N]$, thuộc $\mathrm{Red}_B$ theo tính chất của $P$.
2. Một bước bên trong $P$ cho $(\lambda x.P') N$ với $P \to_\beta P'$. Với mọi $N'' \in \mathrm{Red}_A$, $P[x := N''] \to_\beta P'[x := N'']$ theo @lem:stlc-subst-step, nên $P'[x := N''] \in \mathrm{Red}_B$ theo CR2. Vậy $P'$ có tính chất của bổ đề, và $\nu(P') < \nu(P)$; giả thiết quy nạp cho $(\lambda x.P') N \in \mathrm{Red}_B$.
3. Một bước bên trong $N$ cho $(\lambda x.P) N'$ với $N \to_\beta N'$. Khi đó $N' \in \mathrm{Red}_A$ theo CR2 và $\nu(N') < \nu(N)$, nên giả thiết quy nạp cho $(\lambda x.P) N' \in \mathrm{Red}_B$.
:::

::: lean lem:stlc-abstraction
:::

## Bước 3: mọi hạng thức có kiểu đều khả quy

Phép quy nạp của bước 3 đặt các hạng thức vào chỗ mọi biến tự do cùng một lúc. Với các biến khác nhau $x_1, \dots, x_n$ và các hạng thức $N_1, \dots, N_n$, phép thế đồng thời $M[x_1 := N_1, \dots, x_n := N_n]$ được định nghĩa bằng các điều kiện của @def:ulc-substitution với mọi biến cùng một lúc. Một biến $x_i$ trở thành $N_i$, một biến khác không đổi, và một phép áp dụng được thực hiện theo từng phần. Với một phép trừu tượng hóa, $(\lambda y.P)[x_1 := N_1, \dots, x_n := N_n] = \lambda y.P[x_1 := N_1, \dots, x_n := N_n]$ sau khi $y$ được đổi tên để khác mỗi $x_i$ và khác các biến tự do của mỗi $N_i$. Viết $\vec{x} := \vec{N}$ cho danh sách. Với $y$ được đổi tên theo cách này,
$$ P[\vec{x} := \vec{N}][y := N] = P[\vec{x} := \vec{N}, y := N] $$ {#eq:stlc-simultaneous}
với mọi hạng thức $N$, bằng quy nạp trên $P$. Cả hai vế đặt $N_i$ vào chỗ $x_i$ và $N$ vào chỗ $y$, và vì $y$ không tự do trong $N_i$ nào, phép thế thứ hai không thay đổi gì bên trong các bản sao của các $N_i$.

::: theorem thm:stlc-tait (Các hạng thức có kiểu là khả quy)
Cho $x_1 : A_1, \dots, x_n : A_n \vdash M : B$, và cho $N_i \in \mathrm{Red}_{A_i}$ với $i = 1, \dots, n$. Khi đó $M[x_1 := N_1, \dots, x_n := N_n] \in \mathrm{Red}_B$.
:::

::: proof
Bằng quy nạp trên phép suy dẫn của $\Gamma \vdash M : B$, với $\Gamma = x_1 : A_1, \dots, x_n : A_n$, cho mọi danh sách $\vec{N}$ cùng một lúc.

Nếu quy tắc cuối là var, thì $M = x_i$ và $B = A_i$ với một $i$ nào đó, và $M[\vec{x} := \vec{N}] = N_i \in \mathrm{Red}_{A_i}$.

Nếu quy tắc cuối là ${\to}\mathrm{E}$, thì $M = P Q$ với $\Gamma \vdash P : C \to B$ và $\Gamma \vdash Q : C$. Theo giả thiết quy nạp, $P[\vec{x} := \vec{N}] \in \mathrm{Red}_{C \to B}$ và $Q[\vec{x} := \vec{N}] \in \mathrm{Red}_C$, nên theo định nghĩa của $\mathrm{Red}_{C \to B}$ phép áp dụng của chúng, chính là $M[\vec{x} := \vec{N}]$, thuộc $\mathrm{Red}_B$.

Nếu quy tắc cuối là ${\to}\mathrm{I}$, trường hợp mang ý tưởng, thì $M = \lambda y.P$ và $B = C \to D$ với $\Gamma, y : C \vdash P : D$. Đổi tên $y$ trong hạng thức và trong phép suy dẫn, như trong chứng minh của @prop:stlc-weakening, để $y$ khác mỗi $x_i$ và không tự do trong $N_i$ nào. Khi đó $M[\vec{x} := \vec{N}] = \lambda y.P[\vec{x} := \vec{N}]$. Cho $N \in \mathrm{Red}_C$. Theo @eq:stlc-simultaneous, $P[\vec{x} := \vec{N}][y := N] = P[\vec{x} := \vec{N}, y := N]$, và giả thiết quy nạp cho phép suy dẫn của $\Gamma, y : C \vdash P : D$, với danh sách $\vec{N}, N$, nói rằng hạng thức này thuộc $\mathrm{Red}_D$. Vậy @lem:stlc-abstraction cho $\lambda y.P[\vec{x} := \vec{N}] \in \mathrm{Red}_{C \to D}$.
:::

::: lean thm:stlc-tait
:::

Phép quy nạp là trên phép suy dẫn, và phát biểu đúng cho mọi phép thế cùng một lúc. Đây là lý do của phép thế: với phát biểu đơn giản “nếu $\Gamma \vdash M : B$ thì $M \in \mathrm{Red}_B$”, trường hợp của ${\to}\mathrm{I}$ cần $P[y := N] \in \mathrm{Red}_D$, điều không nói về chính $P$, và giả thiết quy nạp sẽ không áp dụng được.

## Bước 4: chuẩn hóa mạnh

::: theorem thm:stlc-strong-normalization (Chuẩn hóa mạnh)
Mọi hạng thức định kiểu được của phép tính λ có kiểu đơn giản, theo phong cách Church hay phong cách Curry, đều chuẩn hóa mạnh.
:::

::: proof
Cho $x_1 : A_1, \dots, x_n : A_n \vdash M : B$. Mỗi biến $x_i$ thuộc $\mathrm{Red}_{A_i}$ theo @prop:stlc-reducible-sn. Vậy @thm:stlc-tait, với $N_i = x_i$, cho $M = M[x_1 := x_1, \dots, x_n := x_n] \in \mathrm{Red}_B$, và $M \in \mathrm{SN}$ theo CR1. Một hạng thức phong cách Church có bản xóa kiểu chuẩn hóa mạnh, và mỗi phép rút gọn của nó khi xóa kiểu cho một phép rút gọn có cùng độ dài, nên nó cũng chuẩn hóa mạnh.
:::

::: lean thm:stlc-strong-normalization
:::

Tính chuẩn hóa yếu (@thm:stlc-weak-normalization) lại suy ra, và còn hơn thế: mọi chiến lược đều đạt tới dạng chuẩn tắc, và theo định lý Church-Rosser của Chương 1 đó là cùng một dạng chuẩn tắc. Vậy hai hạng thức có kiểu chuyển đổi β được cho nhau đúng khi chúng có cùng dạng chuẩn tắc, và điều này có thể được quyết định bằng cách chuẩn hóa cả hai. Lean kiểm tra đẳng thức định nghĩa của nó bằng phép rút gọn theo một cách tương tự, với nhiều quy tắc hơn, dù phép kiểm tra của nó nói chung không phải là một thủ tục quyết định, và Chương 12 quay lại vấn đề này.

`ExampleLongest_typed` kiểm tra định lý trên $6376$ hạng thức đóng định kiểu được có kích thước tối đa $10$. Với mỗi hạng thức, `Longest` của Chương 1 tìm kiếm toàn bộ đồ thị rút gọn và thấy rằng nó hữu hạn; $\nu$ lớn nhất là $3$, cho hạng thức $\lambda x.(\lambda y.y(y x))(\lambda y.y)$ kiểu $\alpha \to \alpha$. Phép kiểm tra xác nhận định lý trên các hạng thức này, và chứng minh bao quát mọi hạng thức khác.

Phương pháp này là phương pháp của các chứng minh chuẩn hóa về sau. Tait đưa ra nó năm 1967 cho Hệ T của Gödel, hệ thêm các số tự nhiên với một hàm đệ quy nguyên thủy vào phép tính có kiểu đơn giản [@tait1967]; @sec:stlc-expressive cho thấy vì sao cần hàm đệ quy nguyên thủy, và @exr:stlc-tait1967 đi theo chứng minh của Tait. Girard mở rộng nó cho Hệ F, nơi một kiểu có thể là một kiểu lượng hóa $\forall \alpha.A$ và phép quy nạp trên kiểu không còn dùng được như vốn có. Các ứng viên khả quy của ông thay các tập $\mathrm{Red}_A$ bằng mọi tập thỏa mãn CR1 tới CR3 [@girard1989]; Chương 6 cho chứng minh. Ba tính chất CR1, CR2 và CR3 lấy tên từ trình bày của Girard.

::: check chk:stlc-tait
1. Hãy chỉ ra rằng $\lambda x.x$ thuộc $\mathrm{Red}_{o \to o}$ từ định nghĩa, không dùng @thm:stlc-tait.
2. $\lambda x.x x$ có thuộc $\mathrm{Red}_o$ không? Nó có thuộc $\mathrm{Red}_{o \to o}$ không?
3. Trong chứng minh của CR3 cho $A \to B$, tính chất nào của $A$ làm cho phép quy nạp theo $\nu(N)$ khả thi, và tính chất nào của $A$ cho $N' \in \mathrm{Red}_A$?
:::
