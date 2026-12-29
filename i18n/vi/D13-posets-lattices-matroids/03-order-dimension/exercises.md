---
title: "Bài tập"
source: content/D13-posets-lattices-matroids/03-order-dimension/exercises.md
source_hash: "59f6b48f"
translator: agent
reviewed_by: ""
---

::: exercise exr:odm-two-plus-two {level=1}
Cho $2 + 2$ có các phần tử $a < b$ và $c < d$, và không có quan hệ nào khác. Tìm một bộ hiện thực gồm hai mở rộng tuyến tính, và chỉ ra rằng $\dim (2 + 2) = 2$.
:::

::: exercise exr:odm-thirty {level=1}
Chỉ ra rằng các ước của $30$, với quan hệ chia hết, lập thành một tập sắp thứ tự đẳng cấu với $B_3$. Từ @cor:odm-cube, hãy suy ra số chiều của nó.
:::

::: exercise exr:odm-dual {level=1}
Nhắc lại từ @exr:lnx-dual rằng tập sắp thứ tự đối ngẫu $P^*$ của một tập sắp thứ tự $P$ có cùng các phần tử, với $x \le y$ trong $P^*$ khi và chỉ khi $y \le x$ trong $P$. Chỉ ra rằng $\dim P^* = \dim P$.
:::

::: exercise exr:odm-one-to-six {level=1}
Cho $P$ là tập các số $1, \dots, 6$ với quan hệ chia hết. Chỉ ra rằng hai danh sách $1 \, 5 \, 3 \, 2 \, 6 \, 4$ và $1 \, 2 \, 4 \, 3 \, 6 \, 5$ lập thành một bộ hiện thực, và tìm $\dim P$.
:::

::: exercise exr:odm-s3-remove {level=1}
Cho $x$ là một phần tử của ví dụ chuẩn $S_3$. Dùng @thm:odm-hiraguchi để tìm $\dim (S_3 - x)$, không dùng bộ hiện thực.
:::

::: exercise exr:odm-disjoint-union {level=2}
Cho $P$ và $Q$ là hai tập sắp thứ tự hữu hạn khác rỗng, và cho $P + Q$ là hợp rời của chúng, như trong @def:lnx-ordinal-sum. Chỉ ra rằng $\dim (P + Q) = \max(2, \dim P, \dim Q)$.
:::

::: exercise exr:odm-ordinal-sum {level=2}
Cho $P$ và $Q$ là hai tập sắp thứ tự hữu hạn khác rỗng, và cho $P \oplus Q$ là tổng thứ tự của chúng, như trong @def:lnx-ordinal-sum. Chỉ ra rằng $\dim (P \oplus Q) = \max(\dim P, \dim Q)$.
:::

::: exercise exr:odm-forest {level=2}
Nhắc lại từ @sec:lnx-forests rằng một rừng là một tập sắp thứ tự hữu hạn trong đó mỗi phần tử bị nhiều nhất một phần tử phủ. Chỉ ra rằng một rừng có số chiều nhiều nhất là $2$. Với một phần tử $x$, gọi tập các phần tử $y \le x$ là *nhánh* của $x$. Dùng hai danh sách, trong đó mỗi phần tử đứng ngay sau các phần tử khác của nhánh của nó. Đặt các nhánh không có phần tử chung theo một thứ tự trong danh sách thứ nhất và theo thứ tự ngược lại trong danh sách thứ hai.
:::

::: exercise exr:odm-semiorder {level=2}
Một *nửa thứ tự* là một thứ tự khoảng có một biểu diễn trong đó mỗi đoạn có độ dài $1$, tức là $r(x) = \ell(x) + 1$. Cho $3 + 1$ là một xích $a < b < c$ và thêm một phần tử $d$ không so sánh được với $a$, $b$ và $c$. Chỉ ra rằng một nửa thứ tự không có tập sắp thứ tự con nào đẳng cấu với $3 + 1$.
:::

::: exercise exr:odm-six-compute {level=2}
Viết một chương trình liệt kê các tập sắp thứ tự có $6$ phần tử, sai khác một phép đẳng cấu, và tính số chiều của mỗi tập. Dùng @thm:odm-two, hoặc một phép tìm kiếm trên các cặp mở rộng tuyến tính, để kiểm tra $\dim P \le 2$. Chỉ ra rằng có đúng ba tập sắp thứ tự trong số này có số chiều $3$, và mô tả chúng bằng các quan hệ phủ của chúng.
:::

::: exercise exr:odm-graph-two-plus-two {level=2}
Vẽ đồ thị so sánh $G(2 + 2)$ và đồ thị bù của nó. Tìm một tập sắp thứ tự $Q$ trên cùng bốn phần tử sao cho $G(Q)$ bằng đồ thị bù đó. Sau đó làm theo chứng minh của @thm:odm-two để được một bộ hiện thực của $2 + 2$ từ $Q$.
:::

::: exercise exr:odm-sequences {level=2}
Cho $L_1, L_2$ là một bộ hiện thực của $P$. (a) Chỉ ra rằng các xích của $P$ là các tập mà cả hai danh sách đặt theo cùng một thứ tự. (b) Chỉ ra rằng các phản xích của $P$ là các tập mà $L_2$ đặt theo thứ tự đảo ngược của $L_1$. (c) Với các ước của $12$ và bộ hiện thực của @ex:odm-permutation, hãy đọc chiều cao và độ rộng từ hai danh sách, hoặc từ dãy $\pi$.
:::

::: exercise exr:odm-chain-remove {level=3}
Cho $C$ là một xích của một tập sắp thứ tự hữu hạn $P$ sao cho $P \setminus C$ khác rỗng. Chỉ ra rằng $\dim P \le 2 + \dim (P \setminus C)$, trong đó $P \setminus C$ có thứ tự của $P$. Dùng @lem:odm-chain-up, cùng bổ đề đó cho tập sắp thứ tự đối ngẫu, và một mở rộng tuyến tính của $P$ cho mỗi danh sách của một bộ hiện thực của $P \setminus C$.
:::

::: exercise exr:odm-interval-four {level=3}
Cho $I_n$ là thứ tự khoảng của các đoạn $[i, j]$ với các số nguyên $1 \le i < j \le n$, trong đó $[i, j] < [k, l]$ khi $j < k$. Giả sử $L_1, L_2, L_3$ là một bộ hiện thực của $I_n$. Hãy làm theo các bước sau.

1. Với $i < j < k$, hai phần tử $[i, j]$ và $[j, k]$ không so sánh được. Gọi $c(i, j, k)$ là chỉ số $c$ nhỏ nhất sao cho $L_c$ đặt $[j, k]$ trước $[i, j]$. Chỉ ra rằng $c(i, j, k) \ne c(j, k, l)$ với $i < j < k < l$.
2. Với $i < j$, gọi $S(i, j)$ là tập các giá trị $c(i, j, k)$ với $j < k \le n$. Chỉ ra rằng $S(i, j) \ne S(j, k)$ với $i < j < k$.
3. Với $i \le n - 2$, gọi $T(i)$ là họ các tập $S(i, j)$ với $i < j < n$. Chỉ ra rằng $T$ là đơn ánh trên $1, \dots, n - 2$.
4. Suy ra rằng $n \le 129$, và $\dim I_{130} \ge 4$.
:::

::: exercise exr:odm-planar-lattice {level=4 source=kellyrival1975}
Một dàn hữu hạn là một tập sắp thứ tự hữu hạn trong đó mỗi cặp $x, y$ có một cận trên nhỏ nhất, ký hiệu là $x \vee y$, và một cận dưới lớn nhất. Cho $L$ là một dàn hữu hạn có một bộ hiện thực $L_1, L_2$, và cho $r_i(x)$ là vị trí của $x$ trong $L_i$. Đặt mỗi $x$ tại điểm $p(x) = (r_1(x), r_2(x))$, và vẽ một đoạn thẳng từ $p(x)$ đến $p(y)$ cho mỗi cặp phủ $x \lessdot y$. Kelly và Rival [@kellyrival1975, Proposition 5.2] phát biểu kết quả mà bốn bước sau dẫn tới; các bước được viết riêng cho cuốn sách này.

1. Chỉ ra rằng mỗi đoạn thẳng đi lên và sang phải.
2. Chỉ ra rằng không có điểm $p(z)$ nào với $z \ne x, y$ nằm bên trong một đoạn thẳng từ $p(x)$ đến $p(y)$.
3. Cho $x \lessdot y$ và $u \lessdot v$ là hai cặp phủ gồm bốn phần tử khác nhau. Chỉ ra rằng các đoạn thẳng của chúng không cắt nhau. Giả sử chúng gặp nhau, và chỉ ra rằng $x < v$ và $u < y$. Sau đó xét $x \vee u$.
4. Tập sắp thứ tự nơ con bướm chỉ có các quan hệ $a < c$, $a < d$, $b < c$ và $b < d$. Chỉ ra rằng nó có bộ hiện thực $a \, b \, c \, d$ và $b \, a \, d \, c$, và có hai đoạn thẳng của nó cắt nhau. Bước nào không đúng?
:::

::: exercise exr:odm-lean-intersection {level=2 lean=true}
Trong Lean, hãy chỉ ra rằng giao của hai thứ tự tuyến tính trên một kiểu là một thứ tự bộ phận. Quan hệ `fun a b => r a b ∧ s a b` đúng khi cả hai thứ tự đều đặt $a$ ở dưới $b$ hoặc tại $b$. Tên `IsLinearOrder α r` nghĩa là $r$ là một thứ tự toàn phần, và `IsPartialOrder α q` nghĩa là $q$ có tính phản xạ, bắc cầu và phản đối xứng.

```lean
import Mathlib

example {α : Type*} (r s : α → α → Prop) [IsLinearOrder α r] [IsLinearOrder α s] :
    IsPartialOrder α (fun a b => r a b ∧ s a b) := by
  sorry
```
:::

## Cùng trao đổi

- Trong @sec:odm-opening, hai cách xếp hạng mô tả mười căn hộ. Hãy nhờ một người bạn nêu một tập sắp thứ tự trong đời sống hằng ngày, và đếm xem nó cần bao nhiêu cách xếp hạng.
- Ví dụ chuẩn có $2n$ phần tử và số chiều $n$, nhưng chiều cao của nó chỉ là $2$. Thảo luận vì sao chiều cao thấp không kéo theo số chiều thấp.
- @thm:odm-two biến một câu hỏi về danh sách thành một câu hỏi về đồ thị. Câu hỏi nào dễ kiểm tra bằng tay hơn, và vì sao?
- *Dạy lại cho người khác.* Giải thích hai danh sách trong chứng minh của @lem:odm-antichain bằng @ex:odm-two-outside. Hỏi người nghe vì sao một danh sách của phản xích phải là danh sách đảo ngược của danh sách kia.
- Dự án: Tính số chiều của mỗi tập sắp thứ tự có $7$ phần tử, sai khác một phép đẳng cấu. Tìm các tập sắp thứ tự có số chiều $3$ không chứa tập sắp thứ tự nào có $6$ phần tử và số chiều $3$.
