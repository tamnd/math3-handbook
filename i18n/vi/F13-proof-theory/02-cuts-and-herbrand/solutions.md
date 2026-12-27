---
title: "Lời giải"
source: content/F13-proof-theory/02-cuts-and-herbrand/solutions.md
source_hash: "bf867cdb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:focl-opening

1. Hai trường hợp là $c = \sqrt 2^{\sqrt 2}$ hữu tỉ và $c$ vô tỉ. Công thức là $Q(p(s, s))$.
2. Danh sách $c, f(c)$ là đủ: nếu $P(c) \to P(f(c))$ sai thì $P(f(c))$ sai, và $P(f(c)) \to P(f(f(c)))$ đúng. Một hạng thức $t$ là không đủ, vì $P$ có thể đúng với $t$ và sai với $f(t)$.
3. Lấy một cấu trúc có hai phần tử, cho $c$ và mọi giá trị của $f$ là phần tử thứ nhất, và cho $P$ chỉ đúng với phần tử thứ hai. Mỗi hạng thức đóng có giá trị là phần tử thứ nhất.
:::

::: answer chk:focl-calculus

1. Công thức $\forall x \, \exists y \, (\neg R(x, y) \wedge P(y))$, có hạng 3.
2. Dãy thứ nhất là một tiên đề: từ $c \neq d$ ta được $c \sim d$, và khi đó $P(c)$ và $\neg P(d)$ là một cặp như trong điểm 3 của @lem:focl-axioms. Dãy thứ hai không phải là một tiên đề: lấy một cấu trúc trong đó $P$ sai với $c$ và đúng với $d$.
3. Tiền đề phải đúng với mỗi giá trị của $y$ trong khi các công thức khác không thay đổi. Nếu không có điều kiện này, tiên đề $\neg P(y), P(y)$ sẽ cho $\neg P(y), \forall x \, P(x)$, và dãy này sai nếu $P$ chỉ đúng với giá trị của $y$.
4. Dãy suy diễn $A \vee B$ nói rằng một trong hai thành phần đúng, mà không nói thành phần nào. Chẳng hạn $P \vee \neg P$ suy dẫn được, nhưng $P$ không suy dẫn được và $\neg P$ cũng không.
:::

::: answer chk:focl-elimination

1. Hạng cắt là 3, nên cận là $2_3(3)$. Đây là $2$ lũy thừa $2^{2^3} = 256$, tức là $2^{256}$.
2. Công thức cắt của nó có hạng nhỏ hơn $\rho$, và khẳng định cho phép các phép cắt như vậy.
3. Ở phía đó, một bước cho công thức cắt nêu ra một thành phần hoặc một hạng thức, và phía kia đáp ứng được bằng tiền đề tương ứng nhờ phép nghịch đảo. Ở phía kia, bước này sẽ nêu ra một thành phần hoặc một biến riêng, nhưng phía của $\exists$ không có phép nghịch đảo.
4. Phép suy dẫn này có một phép cắt. Theo @cor:focl-subformula, một phép suy dẫn không có cắt của một dãy suy diễn không có lượng từ thì cũng không có lượng từ, và $Q$ sẽ không xuất hiện trong đó.
:::

::: answer chk:focl-herbrand

1. Một tuyển Herbrand là $(P(c) \to P(c) \wedge P(d)) \vee (P(d) \to P(c) \wedge P(d))$. Nếu cả hai thành phần đều sai thì $P(c)$ và $P(d)$ sẽ đúng, và $P(c) \wedge P(d)$ cũng sẽ đúng. Nó cần hai thành phần: khi chỉ có hạng thức $c$, hãy cho $P$ đúng với $c$ và sai với $d$. Khi chỉ có $d$, hãy đổi chỗ hai hằng.
2. Khi có các phép cắt, @lem:focl-instances không còn đúng. Công thức $A(\vec t\,)$ có thể được chứng minh từ một bổ đề có lượng từ, và khi đó các công thức phụ là không đủ.
3. Chứng minh đặt một hằng vào chỗ của các biến tự do, và thêm một trường hợp riêng của $A$ nếu chưa có trường hợp riêng nào.
4. Hạng thức $f(c)$, với trường hợp riêng $R(c, f(c))$ của tiên đề.
:::

::: answer chk:focl-skolem

1. Câu $\exists y \, \exists w \, R(a, y, f(y), w)$ với một hằng mới $a$ và một ký hiệu mới $f$.
2. Bước cho $a$ sẽ đi trước, trong khi $a$ tự do trong $D(a) \to D(b)$. Điều kiện về biến riêng không được đáp ứng.
3. Tiên đề Skolem là một phép kéo theo, và khi đó vế trái của nó sai.
4. Định lý có một chứng minh như vậy cho các lý thuyết với các tiên đề dạng tiền tố và cho các câu dạng tiền tố $\psi$, cả hai đều không có $=$, trong đó các dạng Skolem của các tiên đề thay cho các tiên đề.
:::

::: answer chk:focl-midsequent

1. Dãy suy diễn giữa là $D(c) \to D(a), \ D(a) \to D(b)$.
2. Công thức $F_i$ trở thành công thức phụ của một bước sau, nên nó phải có mặt trước bước đó. Điều kiện cho biến riêng của $S_i$ cần việc không bước nào sau đó đứng ở trên $S_i$.
3. “Có”, đó là mỗi công thức của $\Gamma$ không có lượng từ.
:::

::: answer chk:focl-interpolation

1. Dãy suy diễn $\neg A, B$ là $\exists x \, \neg P(x), \ \exists x \, P(x) \vee R$. Từ cuối đi lên, các bước là: tồn tại ở bên trái với $a$, hoặc, tồn tại ở bên phải với $a$, tiên đề $\neg P(a) \mid P(a)$. Từ tiên đề đi xuống, $C$ là $P(a)$, rồi là $\exists x \, P(x)$, vì $a$ mất đi ở bên phải. Công thức nội suy là $\exists x \, P(x)$. Với thứ tự kia của hai bước cho $\exists$, công thức nội suy là $\forall x \, P(x)$.
2. Chỉ có các công thức không có ký hiệu quan hệ, được dựng từ $\top$ và $\bot$. Một công thức như vậy tương đương với $\top$ hoặc với $\bot$. Trong trường hợp thứ nhất $B$ suy dẫn được, và trong trường hợp thứ hai $\neg A$ suy dẫn được.
3. Trường hợp của $\exists$. Hạng thức $f(z')$ có thể xuất hiện trong $C_0$, dù $f$ không có trong $\Delta$. Một lượng từ cho $z'$ không làm mất $f$.
:::

::: answer chk:focl-lower-bound

1. Ta có $z_2 = 2^0 = 1$, $z_1 = 2^1 = 2$ và $z_0 = 2^2 = 4$.
2. Khi đó mọi trường hợp riêng của $C_k$ với các số đúng sẽ đúng, dù $T$ là gì, và ta sẽ không biết thêm điều gì về $T$. Với điều kiện này, muốn $C_k$ đúng thì cần mọi điểm ở dưới $2_k$.
3. Hạng là 14, nên hạng cắt là 15, và cận là $2_{15}(33)$. Chương trình tìm được chiều cao 104.
:::

::: answer chk:focl-computing

1. Chẳng hạn trong `Weaken(e.Prem[0], s.Plus(b, nc))`. Tiền đề có thể chứa công thức chính `nc` hoặc không, và `b` có thể đã có trong `s`. Với một tập, `Plus` cho dãy suy diễn đúng trong mọi trường hợp này.
2. Trong bước 2 luôn có các hạng thức mới $f(f(\dots c))$. Phương pháp chỉ tìm một danh sách cùng nhau hằng đúng, và không bao giờ tìm một lý do vì sao không có danh sách nào.
3. Đó là @lem:focl-reduction. Chứng minh của bổ đề là một phép quy nạp, nên `Reduce` kết thúc, và hạng lớn nhất giảm sau mỗi lần gọi `Lower`.
:::

## Bài tập

::: solution exr:focl-normal-forms

1. Dạng chuẩn phủ định là $\neg P(x) \vee (Q(x) \wedge \neg P(y))$, có hạng 2.
2. Dạng chuẩn phủ định là $\exists x \, \forall y \, (R(x, y) \wedge \neg P(x))$, có hạng 3.
3. Dạng chuẩn phủ định là $\forall x \, \neg P(x) \vee \forall y \, P(y)$, có hạng 2.
:::

::: solution exr:focl-excluded-middle
Ở đây $\neg A = \exists x \, (\neg P(x) \vee \neg Q(x))$. Từ cuối đi lên:

| Dãy suy diễn | Quy tắc suy ra dãy này | Chiều cao |
| --- | --- | --- |
| $A \vee \neg A$ | hoặc | 6 |
| $A \vee \neg A, \ A$ | hoặc, thành phần thứ hai | 5 |
| $A, \ \neg A$ | với mọi, với $y$ | 4 |
| $P(y) \wedge Q(y), \ \neg A$ | tồn tại, với $y$ | 3 |
| $P(y) \wedge Q(y), \ \neg P(y) \vee \neg Q(y)$ | và | 2 |
| $P(y), \ \neg P(y) \vee \neg Q(y)$ và $Q(y), \ \neg P(y) \vee \neg Q(y)$ | hoặc | 1 |
| $P(y), \neg P(y)$ và $Q(y), \neg Q(y)$ | tiên đề | 0 |

Công thức $A$ có hạng 2, nên @lem:focl-identity cho $A, \neg A$ với chiều cao 4, như ở đây. Thêm hai bước nữa nối các thành phần lại.
:::

::: solution exr:focl-read-height
Tiền đề bên trái cần một tiên đề, một bước cho $\exists$ và một bước cho $\forall$: chiều cao là 2, và có 3 dãy suy diễn. Tiền đề bên phải có hai tiên đề, hai bước cho $\exists$ và một bước cho $\wedge$: chiều cao là 2, và có 5 dãy suy diễn. Cùng với phép cắt, chiều cao là 3, và có $3 + 5 + 1 = 9$ dãy suy diễn. Công thức cắt có hạng 1, nên hạng cắt là 2. Phép cắt không cần thiết: tiền đề bên phải là tập $\exists x \, \neg P(x), P(c) \wedge P(d)$, và đó đã là dãy suy diễn cuối.
:::

::: solution exr:focl-herbrand-form
Dạng thứ nhất là $\exists x \, R(x, f(x))$, và dạng thứ hai là $\exists x \, R(x, a)$ với một hằng mới $a$. Mọi trường hợp riêng đóng đều là các nguyên tử không có phủ định. Một tập nguyên tử như vậy không có cặp $L, \neg L$ nào, nên nó không hằng đúng logic. Theo @thm:focl-herbrand-general, các câu này không suy dẫn được, và theo @cor:focl-complete, chúng không hằng đúng logic.
:::

::: solution exr:focl-invert-forall
Bằng quy nạp theo $a$, đồng thời cho mọi $\Gamma$, ta chỉ ra rằng: nếu $\vdash^{a}_{\rho} \Gamma, \forall x \, A$ thì $\vdash^{a}_{\rho} \Gamma, A[t/x]$. Nếu $\forall x \, A$ thuộc $\Gamma$ thì phép làm yếu là đủ. Vậy giả sử nó không thuộc $\Gamma$.

Nếu dãy suy diễn là một tiên đề thì các literal của nó thuộc $\Gamma$, và $\Gamma, A[t/x]$ là một tiên đề.

Xét trường hợp $\forall x \, A$ là công thức chính, với biến riêng $y$. Tiền đề là tập con của $\Gamma, \forall x \, A, A[y/x]$, nên $\vdash^{a-1}_{\rho} \Gamma, \forall x \, A, A[y/x]$. Ta thế $t$ cho $y$. Biến $y$ không tự do trong $\Gamma, \forall x \, A$, nên các công thức này không thay đổi, và đây là chỗ cần điều kiện. Ta được $\vdash^{a-1}_{\rho} \Gamma, A[t/x], \forall x \, A$. Giả thiết quy nạp với ngữ cảnh $\Gamma, A[t/x]$ dẫn tới $\vdash^{a-1}_{\rho} \Gamma, A[t/x]$. Chiều cao không tăng, vì bước cho $\forall$ được bỏ đi, và một phép thế không thay đổi chiều cao.

Xét trường hợp quy tắc cuối là một quy tắc khác, với một tiền đề là tập con của $\Gamma, \forall x \, A, M$. Nếu đó là một bước cho $\forall$, ta chọn biến riêng của nó không tự do trong $\Gamma, A[t/x]$, bằng một phép thế trong tiền đề. Theo giả thiết quy nạp cho ngữ cảnh $\Gamma, M$, ta có $\vdash^{a-1}_{\rho} \Gamma, M, A[t/x]$. Cùng quy tắc ấy suy ra $\Gamma, A[t/x]$ với chiều cao nhiều nhất là $a$.
:::

::: solution exr:focl-drinker
Gọi $S$ là câu đã cho. Từ cuối đi lên:

| Dãy suy diễn | Quy tắc suy ra dãy này | Chiều cao |
| --- | --- | --- |
| $S$ | tồn tại, với $c$ | 6 |
| $S, \ \forall y \, (\neg D(c) \vee D(y))$ | với mọi, với $a$ | 5 |
| $S, \ \neg D(c) \vee D(a)$ | hoặc, thành phần thứ hai | 4 |
| $S, \ D(a)$ | tồn tại, với $a$ | 3 |
| $D(a), \ \forall y \, (\neg D(a) \vee D(y))$ | với mọi, với $b$ | 2 |
| $D(a), \ \neg D(a) \vee D(b)$ | hoặc, thành phần thứ nhất | 1 |
| $D(a), \ \neg D(a)$ | tiên đề | 0 |

Các hạng thức là $c$ và biến $a$, và chiều cao là 6. Nói bằng lời: lấy một người $c$ bất kỳ. Nếu $c$ không phải là người cần tìm thì có một người $a$ không uống rượu, và $a$ là người cần tìm.
:::

::: solution exr:focl-two-needed
Giả sử mọi bước cho $\exists$ dùng cùng một hạng thức $t$. Công thức chính của chúng là $S$. Mỗi bước cho $\forall$ có công thức chính $\forall y \, (\neg D(t) \vee D(y))$. Gọi $y_1, \dots, y_n$ là các biến riêng. Các công thức phụ không có lượng từ là $\neg D(t) \vee D(y_i)$, và theo @lem:focl-instances, chúng cùng nhau hằng đúng. Vậy các literal $\neg D(t), D(y_1), \dots, D(y_n)$ cùng nhau hằng đúng, và $y_i = t$ với một $i$ nào đó theo hệ quả (c) của @lem:focl-axioms. Nhưng $y_i$ không tự do trong công thức chính của bước của nó, và công thức đó chứa $t$. Đây là một mâu thuẫn.
:::

::: solution exr:focl-no-herbrand
Cho các hạng thức đóng $t_1, \dots, t_m$. Lấy một cấu trúc có hai phần tử, trong đó mọi hằng và mọi giá trị của các hàm là phần tử thứ nhất. Cho $D$ chỉ đúng với phần tử thứ nhất. Mỗi $t_i$ có giá trị là phần tử thứ nhất, nên $D(t_i)$ đúng, và $\forall y \, (D(t_i) \to D(y))$ sai. Vậy phép tuyển sai. Trong @thm:focl-herbrand-general, các trường hợp riêng là của dạng chuẩn Herbrand $\exists x \, (D(x) \to D(f(x)))$, chẳng hạn $D(c) \to D(f(c))$. Một trường hợp riêng như vậy nói về một câu trả lời $f(c)$ của đối thủ. Công thức $\forall y \, (D(c) \to D(y))$ nói về mọi câu trả lời cùng một lúc, và nó nói nhiều hơn.
:::

::: solution exr:focl-dense-orders

1. Tiên đề mới là $\forall x \, \forall y \, (x < y \to x < b(x, y) \wedge b(x, y) < y)$. Đây là dạng Skolem của tiên đề cũ. Mỗi mô hình của $T$ trở thành một mô hình của lý thuyết mới nếu ta chọn một giá trị $b(x, y)$ ở giữa $x$ và $y$ mỗi khi $x < y$, và chọn một giá trị bất kỳ trong trường hợp còn lại. Như trong chứng minh của @thm:focl-skolem-conservative, từ đó suy ra rằng lý thuyết mới không chứng minh câu mới nào không có $b$.
2. Lấy $t_2 = b(c, d)$ và $t_1 = b(c, t_2)$. Trường hợp riêng của tiên đề mới ứng với $c, d$, cùng với tiên đề $c < d$, dẫn tới $c < t_2$ và $t_2 < d$. Trường hợp riêng ứng với $c, t_2$ dẫn tới $c < t_1$ và $t_1 < t_2$. Không cần đến hai tiên đề đầu.
:::

::: solution exr:focl-interpolant
Ta có $\neg A = \exists x \, (\neg P(x) \vee \neg Q(x))$. Sau đây là các dãy suy diễn từ cuối đi lên, với $C$ cho mỗi dãy:

| Dãy suy diễn, phần bên trái và phần bên phải | Quy tắc suy ra dãy này | $C$ |
| --- | --- | --- |
| $\neg A \ \mid\ B$ | với mọi, với $b$ | $\forall z \, P(z)$ |
| $\neg A \ \mid\ P(b) \vee U(b)$ | tồn tại, với $b$ | $\forall z \, P(z)$ |
| $\neg P(b) \vee \neg Q(b) \ \mid\ P(b) \vee U(b)$ | hoặc, ở bên trái | $P(b)$ |
| $\neg P(b) \ \mid\ P(b) \vee U(b)$ | hoặc, ở bên phải | $P(b)$ |
| $\neg P(b) \ \mid\ P(b)$ | tiên đề | $P(b)$ |

Ở bước cho $\exists$, biến $b$ tự do trong $P(b)$ và mất đi ở bên trái, nên $C$ nhận $\forall z$. Công thức nội suy là $\forall z \, P(z)$.
:::

::: solution exr:focl-interpolation-equality

1. Lấy một cấu trúc trong đó $=$ được đọc là một quan hệ $E$ nào đó, và giả sử $E_A$, $A$ và $E_B$ đúng. Khi đó $E$ là một quan hệ tương đương, và nó tương thích với mọi ký hiệu quan hệ của $A$ và của $B$. Trong cấu trúc có các phần tử là các lớp của $E$, với cùng các quan hệ xét trên các lớp, $=$ là đẳng thức thật sự. Một phép quy nạp theo công thức chỉ ra rằng mỗi công thức với các ký hiệu này có cùng chân trị trong cả hai cấu trúc. Vậy $A$ đúng trong cấu trúc thứ hai, $B$ đúng ở đó vì $A \to B$ hằng đúng logic khi có đẳng thức, và $B$ đúng trong cấu trúc thứ nhất.
2. Theo @thm:focl-interpolation cho ngôn ngữ có $=$ là một ký hiệu quan hệ, có một $C$ sao cho $E_A \wedge A \to C$ và $C \to (E_B \to B)$ suy dẫn được, và các ký hiệu quan hệ khác $=$ của nó là chung của $A$ và $B$. Trong các cấu trúc với đẳng thức thật sự, $E_A$ và $E_B$ đúng. Vậy $A \to C$ và $C \to B$ hằng đúng logic khi có đẳng thức. Dấu $=$ có thể xuất hiện trong $C$ ngay cả khi chỉ một trong hai công thức $A$ và $B$ chứa nó.
:::

::: solution exr:focl-short-three
Giả sử có $A_3(0)$, $A_2(0)$, $A_1(0)$ và $A_0(0)$. Từ $A_3(0)$ tại điểm $0$ và $A_2(0)$, ta được $z_3$ với $A_2(z_3)$ và $R(0, 0, z_3)$. Từ $A_2(z_3)$ tại $0$ và $A_1(0)$, ta được $z_2$ với $A_1(z_2)$ và $R(0, z_3, z_2)$. Từ $A_1(z_2)$ tại $0$ và $A_0(0)$, ta được $z_1$ với $A_0(z_1)$ và $R(0, z_2, z_1)$. Từ $A_0(z_1)$ tại $0$, ta được $z_0$ với $R(0, z_1, z_0)$. Đây là $C_3$.

Các chiều cao là $p_0 = 12$, $p_1 = 21$, $p_2 = 27$. Vậy $e_0 = 3$, $e_1 = 17$, $e_2 = 26$, $e_3 = 32$. Tiếp theo, $d_0 = 2 \cdot 3 + 3 = 9$, $d_1 = \max(3, 12) + 2 = 14$, $d_2 = \max(17, 17) + 2 = 19$ và $d_3 = \max(26, 22) + 2 = 28$. Phép cắt cho $\max(32, 28) + 1 = 33$.
:::

::: solution exr:focl-fewest
Các số cần tìm là 1, 2, 3, 4 và 1.

1. Trường hợp riêng cho $a$ là $P(a) \to P(a)$.
2. Các hạng thức $a$ và $f(a)$ là đủ: nếu $P(f(a)) \to P(a)$ sai thì $P(f(a))$ đúng, và $P(f(f(a))) \to P(f(a))$ đúng. Một hạng thức $t$ là không đủ, vì $P$ có thể đúng với $f(t)$ và sai với $t$.
3. Cả ba hạng thức $a$, $b$ và $d$ đều cần thiết. Nếu thiếu trường hợp riêng cho $a$, hãy cho $P$ đúng với mọi phần tử trừ $a$. Khi đó các trường hợp riêng khác đều sai.
4. Nếu mọi trường hợp riêng cho $a, f(a), f(f(a)), f(f(f(a)))$ đều sai thì $P(a)$ đúng, và $P$ truyền từ mỗi hạng thức trong số này sang hạng thức kế tiếp, nên $P(f(f(f(f(a)))))$ đúng, một mâu thuẫn. Nếu thiếu một trong bốn trường hợp riêng, hãy cho $P$ đúng tới hết hạng thức của trường hợp riêng đó và sai ở sau nó.
5. Trường hợp riêng cho $a$ hằng đúng logic. Nếu $f^3(a) = a$ và $f^5(a) = a$ thì $a = f^6(a) = f(f^5(a)) = f(a)$. Ở đây $f^n$ có nghĩa là $f$ được áp dụng $n$ lần. Chương trình tìm ra điều này nhờ @lem:focl-axioms.
:::

::: solution exr:focl-lean-reduction
Tệp dưới đây đã được kiểm tra bằng Lean 4 và Mathlib, và không có `sorry` nào. Vị từ `D` có chiều cao là một số không nhất thiết chính xác. Vì vậy `D.higher` thay cho các từ “nhiều nhất”. Định lý `reduceConj` là trường hợp $\rho > 0$ trong chứng minh của chúng tôi. Với một literal, chứng minh ngắn hơn trong bài, vì khi không có đẳng thức, một tiên đề là một cặp $L, \neg L$. Khi đó một trong hai phép suy dẫn đã chứa sẵn dãy suy diễn cuối.

```lean
import Mathlib.Data.Set.Insert

/-- Formulas: a literal is an atom with a sign, and negation is an operation. -/
inductive Form where
  | lit : Bool → Nat → Form
  | conj : Form → Form → Form
  | disj : Form → Form → Form

namespace Form

def neg : Form → Form
  | lit b n => lit (!b) n
  | conj a b => disj a.neg b.neg
  | disj a b => conj a.neg b.neg

def rk : Form → Nat
  | lit _ _ => 0
  | conj a b => max a.rk b.rk + 1
  | disj a b => max a.rk b.rk + 1

theorem neg_neg (a : Form) : a.neg.neg = a := by
  induction a <;> simp_all [neg]

theorem rk_neg (a : Form) : a.neg.rk = a.rk := by
  induction a <;> simp_all [neg, rk]

/-- `D r h G`: the set `G` has a derivation of height at most `h` whose cut formulas have a rank below `r`. -/
inductive D (r : Nat) : Nat → Set Form → Prop
  | ax {h G n} : lit true n ∈ G → lit false n ∈ G → D r h G
  | conj {h G a b} : conj a b ∈ G → D r h (insert a G) → D r h (insert b G) → D r (h + 1) G
  | inl {h G a b} : disj a b ∈ G → D r h (insert a G) → D r (h + 1) G
  | inr {h G a b} : disj a b ∈ G → D r h (insert b G) → D r (h + 1) G
  | cut {h G c} : c.rk < r → D r h (insert c G) → D r h (insert c.neg G) → D r (h + 1) G

variable {r h p q : Nat} {G H : Set Form} {a b c f x : Form}

theorem D.higher (d : D r h G) (g : h ≤ q) : D r q G := by
  induction d generalizing q with
  | ax m n => exact .ax m n
  | conj m _ _ i j => cases q with
    | zero => omega
    | succ q => exact .conj m (i (by omega)) (j (by omega))
  | inl m _ i => cases q with
    | zero => omega
    | succ q => exact .inl m (i (by omega))
  | inr m _ i => cases q with
    | zero => omega
    | succ q => exact .inr m (i (by omega))
  | cut l _ _ i j => cases q with
    | zero => omega
    | succ q => exact .cut l (i (by omega)) (j (by omega))

theorem D.weaken (d : D r h G) (s : G ⊆ H) : D r h H := by
  induction d generalizing H with
  | ax m n => exact .ax (s m) (s n)
  | conj m _ _ i j => exact .conj (s m) (i (Set.insert_subset_insert s)) (j (Set.insert_subset_insert s))
  | inl m _ i => exact .inl (s m) (i (Set.insert_subset_insert s))
  | inr m _ i => exact .inr (s m) (i (Set.insert_subset_insert s))
  | cut l _ _ i j => exact .cut l (i (Set.insert_subset_insert s)) (j (Set.insert_subset_insert s))

theorem up (s : G ⊆ insert f H) : insert x G ⊆ insert f (insert x H) := by
  rw [Set.insert_comm]
  exact Set.insert_subset_insert s

/-- Inversion: `conj a b` can go if one of its parts is in the set. -/
theorem D.invert (d : D r h G) (s : G ⊆ insert (.conj a b) H) (m : a ∈ H ∨ b ∈ H) : D r h H := by
  induction d generalizing H with
  | ax n k => exact .ax ((s n).resolve_left nofun) ((s k).resolve_left nofun)
  | conj n _ _ i j =>
    rcases s n with e | n
    · cases e
      rcases m with m | m
      · exact (i (Set.insert_subset (.inr m) s) (.inl m)).higher (by omega)
      · exact (j (Set.insert_subset (.inr m) s) (.inr m)).higher (by omega)
    · exact .conj n (i (up s) (m.imp .inr .inr)) (j (up s) (m.imp .inr .inr))
  | inl n _ i => exact .inl ((s n).resolve_left nofun) (i (up s) (m.imp .inr .inr))
  | inr n _ i => exact .inr ((s n).resolve_left nofun) (i (up s) (m.imp .inr .inr))
  | cut l _ _ i j => exact .cut l (i (up s) (m.imp .inr .inr)) (j (up s) (m.imp .inr .inr))

/-- The case of a literal. We go up in the first derivation. -/
theorem reduceLit {t : Bool} {n : Nat} (d : D r p G) (s : G ⊆ insert (lit t n) H)
    (e : D r q (insert (lit (!t) n) H)) : D r (p + q) H := by
  induction d generalizing H with
  | @ax h G k m m' =>
    rcases s m with u | u
    · cases u
      have v := (s m').resolve_left nofun
      exact (e.weaken (Set.insert_subset v subset_rfl)).higher (by omega)
    · rcases s m' with v | v
      · cases v
        exact (e.weaken (Set.insert_subset u subset_rfl)).higher (by omega)
      · exact .ax u v
  | conj m _ _ i j =>
    have w := fun x => e.weaken (Set.insert_subset_insert (Set.subset_insert x H))
    exact (D.conj ((s m).resolve_left nofun) (i (up s) (w _)) (j (up s) (w _))).higher (by omega)
  | inl m _ i =>
    have w := fun x => e.weaken (Set.insert_subset_insert (Set.subset_insert x H))
    exact (D.inl ((s m).resolve_left nofun) (i (up s) (w _))).higher (by omega)
  | inr m _ i =>
    have w := fun x => e.weaken (Set.insert_subset_insert (Set.subset_insert x H))
    exact (D.inr ((s m).resolve_left nofun) (i (up s) (w _))).higher (by omega)
  | cut l _ _ i j =>
    have w := fun x => e.weaken (Set.insert_subset_insert (Set.subset_insert x H))
    exact (D.cut l (i (up s) (w _)) (j (up s) (w _))).higher (by omega)

/-- The case of a conjunction. We go up in the derivation with the disjunction. -/
theorem reduceConj (l : (conj a b).rk ≤ r) (d : D r q G) (s : G ⊆ insert (disj a.neg b.neg) H)
    (e : D r p (insert (conj a b) H)) : D r (p + q) H := by
  have w {H : Set Form} (e : D r p (insert (conj a b) H)) (x : Form) :=
    e.weaken (Set.insert_subset_insert (Set.subset_insert x H))
  simp only [rk] at l
  induction d generalizing H with
  | ax m n => exact .ax ((s m).resolve_left nofun) ((s n).resolve_left nofun)
  | conj m _ _ i j => exact .conj ((s m).resolve_left nofun) (i (up s) (w e _)) (j (up s) (w e _))
  | inl m _ i =>
    rcases s m with u | u
    · cases u
      have k := (w e a).invert subset_rfl (.inl (.inl rfl))
      exact .cut (c := a) (by omega) (k.higher (Nat.le_add_right ..)) (i (up s) (w e _))
    · exact .inl u (i (up s) (w e _))
  | inr m _ i =>
    rcases s m with u | u
    · cases u
      have k := (w e b).invert subset_rfl (.inr (.inl rfl))
      exact .cut (c := b) (by omega) (k.higher (Nat.le_add_right ..)) (i (up s) (w e _))
    · exact .inr u (i (up s) (w e _))
  | cut l' _ _ i j => exact .cut l' (i (up s) (w e _)) (j (up s) (w e _))

/-- The reduction lemma. -/
theorem reduction (l : c.rk = r) (d : D r p (insert c G)) (e : D r q (insert c.neg G)) : D r (p + q) G := by
  cases c with
  | lit t n => exact reduceLit d subset_rfl e
  | conj a b => exact reduceConj l.le e subset_rfl d
  | disj a b =>
    rw [Nat.add_comm]
    refine reduceConj (a := a.neg) (b := b.neg) ?_ d ?_ e
    · simpa [rk, rk_neg] using l.le
    · rw [neg_neg, neg_neg]

end Form
```
:::

::: solution exr:focl-beth
Công thức
$$ (A(P) \wedge P(\vec x)) \to (A(P') \to P'(\vec x)) $$
hằng đúng logic, trong đó $\vec x$ là các biến tự do. Vế trái không chứa $P'$, và vế phải không chứa $P$. Theo @cor:focl-complete, phép kéo theo này suy dẫn được. @thm:focl-interpolation cho một công thức $C$ không có $P$ và không có $P'$, với các biến tự do nằm trong số $\vec x$, sao cho $A(P) \wedge P(\vec x) \to C$ và $C \to (A(P') \to P'(\vec x))$ suy dẫn được. Trong công thức thứ hai, ta viết $P$ thay cho $P'$. Khi đó $A(P) \wedge C \to P(\vec x)$ suy dẫn được. Kết hợp lại, $A(P) \to (P(\vec x) \leftrightarrow C)$ hằng đúng logic, và vì $\vec x$ không tự do trong $A(P)$, ta có thể đặt $\forall \vec x$ ở trước vế phải.
:::

::: solution exr:focl-complete

1. Liệt kê mọi hạng thức $t_0, t_1, \dots$ trên các ký hiệu hàm của $\Gamma$ và vô hạn biến. Phép tìm kiếm làm việc theo từng vòng. Trong vòng $n$, lấy mỗi lá không phải là một tiên đề, và lần lượt xử lý các công thức của dãy suy diễn ở lá đó. Với $A \vee B$, thêm $A$ và $B$ bằng hai bước. Với $A \wedge B$, lập hai nhánh, một nhánh có $A$ và một nhánh có $B$. Với $\forall x \, A$, thêm $A[y/x]$ với một biến không tự do trong dãy suy diễn. Với $\exists x \, A$, thêm $A[t_0/x], \dots, A[t_n/x]$. Mọi công thức đều được giữ lại. Nếu sau một vòng nào đó mọi lá đều là tiên đề thì cây là một phép suy dẫn không có cắt.
2. Giả sử điều này không bao giờ xảy ra. Nếu $\Gamma$ chỉ có các literal thì không bước nào áp dụng được. Khi đó $\Gamma$ không phải là một tiên đề, nên theo định nghĩa của tiên đề, nó không hằng đúng logic. Trong trường hợp còn lại, $\Gamma$ có một công thức không phải là literal. Mọi công thức đều được giữ lại, nên mỗi vòng đặt thêm các bước mới ở trên mỗi lá không phải là tiên đề, và cây là vô hạn. Mỗi dãy suy diễn có nhiều nhất hai dãy suy diễn ở ngay trên nó. Đặt tên cho mỗi dãy suy diễn bằng một xâu chữ số, mỗi chữ số cho một bước ở dưới nó: 0 hoặc 1 cho hai tiền đề của một bước cho $\wedge$, và 0 cho tiền đề của mỗi bước khác. Đây là một cây vô hạn gồm các xâu nhị phân, và theo @thm:psc-konig, nó có một nhánh vô hạn.
3. Gọi $B$ là tập mọi công thức trên nhánh. Không dãy suy diễn nào của nhánh là một tiên đề, và vì các dãy suy diễn lớn dần, $B$ không chứa $\top$ và không chứa cặp $L, \neg L$ nào. Lấy các hạng thức làm miền, cho mỗi ký hiệu hàm tác động lên các hạng thức đúng như cách viết, và cho $P(\vec t\,)$ đúng khi và chỉ khi $\neg P(\vec t\,)$ thuộc $B$. Mỗi biến có giá trị là chính nó. Bằng quy nạp theo hạng, ta chỉ ra rằng mỗi công thức thuộc $B$ đều sai. Với các literal, đây là cách chọn $P$. Nếu $A \vee C$ thuộc $B$ thì $A$ và $C$ thuộc $B$, và cả hai đều sai. Nếu $A \wedge C$ thuộc $B$ thì một trong hai công thức $A$ và $C$ thuộc $B$. Nếu $\forall x \, A$ thuộc $B$ thì $A[y/x]$ thuộc $B$ với một $y$ nào đó, và công thức này sai. Nếu $\exists x \, A$ thuộc $B$ thì nó được xử lý trong mỗi vòng sau đó, nên $A[t/x]$ thuộc $B$ với mọi hạng thức $t$, và tất cả đều sai. Vì $\Gamma \subseteq B$, mọi công thức của $\Gamma$ đều sai trong cấu trúc này và dưới phép gán này, và $\Gamma$ không hằng đúng logic.
:::

::: solution exr:focl-permute

1. Từ trên xuống, ba dãy suy diễn là $\Gamma, A[t/x], B[u/y]$, rồi $\Gamma, \exists x \, A, B[u/y]$, và $\Gamma, \exists x \, A, \exists y \, B$. Từ dãy thứ nhất, ta suy ra $\Gamma, A[t/x], \exists y \, B$ với hạng thức $u$, rồi suy ra $\Gamma, \exists x \, A, \exists y \, B$ với hạng thức $t$. Quy tắc cho $\exists$ không có điều kiện nào. Nếu một công thức chính đã được giữ lại thì nó ở lại trong ngữ cảnh.
2. Lấy $\forall x \, P(x), \ \exists x \, \neg P(x)$. Từ tiên đề $P(a), \neg P(a)$, bước cho $\exists$ dẫn tới $P(a), \exists x \, \neg P(x)$, và bước cho $\forall$ dẫn tới dãy suy diễn cuối. Theo thứ tự kia, bước cho $\forall$ sẽ suy ra $\forall x \, P(x), \neg P(a)$ từ tiên đề, nhưng $a$ tự do trong $\neg P(a)$.
3. Không thể thực hiện các bước theo một thứ tự tùy ý. Chứng minh giữ thứ tự của phép suy dẫn đã cho: mỗi bước đứng trước mọi bước ở dưới nó.
:::

::: solution exr:focl-monadic

1. Ta dùng quy nạp theo công thức. Chỉ các lượng từ mới cần xử lý, và vì $\forall$ là $\neg \exists \neg$, ta xét $\exists x \, N$. Theo giả thiết quy nạp, $N$ được dựng bằng $\wedge$ và $\vee$ từ các công thức không có lượng từ và các câu thuộc hai loại đã nêu. Viết $N$ dưới dạng một phép tuyển của các phép hội gồm các literal và các câu như vậy. Khi đó $\exists x \, N$ là phép tuyển của các công thức $\exists x \, K$ ứng với các phép hội $K$ này. Các thành phần của $K$ không có biến $x$ đi ra khỏi phạm vi của $\exists x$. Phần còn lại là một phép hội $M$ của các literal $P(x)$ và $\neg P(x)$, và $\exists x \, M$ là một câu như yêu cầu. Nếu không còn lại gì thì có thể bỏ lượng từ.
2. Một câu đơn ngôi tương đương với một tổ hợp của các câu $\forall x \, M$ và $\exists x \, M$ bằng $\wedge$ và $\vee$; các thành phần không có lượng từ thì không có biến, nên chúng là $\top$ hoặc $\bot$. Cho mỗi lượng từ một biến của riêng nó. Không lượng từ nào đứng trong phạm vi của một lượng từ khác. Vì vậy các lượng từ có thể đi ra phía trước theo thứ tự tùy ý, và ta lấy mọi $\forall$ trước.
3. Các biến $y_j$ không có lượng từ $\exists$ nào đứng trước, nên các hàm Herbrand là các hằng $a_1, \dots, a_m$. Dạng chuẩn Herbrand là $\exists \vec x \, M(a_1, \dots, a_m, \vec x)$. Nếu $m = 0$, thêm một hằng. Có $\max(m, 1)$ hạng thức đóng và không có thêm hạng thức nào, vì không có ký hiệu hàm nào có đối số.
4. Tính dạng chuẩn Herbrand. Lấy mọi trường hợp riêng của $M$ cho hữu hạn bộ gồm các hạng thức đóng, và dùng @lem:focl-quantifier-free để kiểm tra xem chúng có cùng nhau hằng đúng hay không. Theo @thm:focl-herbrand-general, câu đã cho hằng đúng logic khi và chỉ khi chúng cùng nhau hằng đúng.
:::
