---
title: "Bài tập"
source: content/D13-posets-lattices-matroids/09-geometric-lattices/exercises.md
source_hash: "4803b078"
translator: agent
reviewed_by: ""
---

::: exercise exr:glt-uniform {level=1}
Cho $1 \le k < n$. Dùng các phẳng của $U_{k,n}$ từ @exr:mtd-uniform-flats để tìm các số Whitney của $L(U_{k,n})$. Kiểm tra trường hợp $k = 1$ của @thm:glt-levels cho $U_{3,6}$.
:::

::: exercise exr:glt-line {level=1}
Cho $n \ge 2$. Chỉ ra rằng $\chi(U_{2,n}, t) = (t - 1)(t - n + 1)$.
:::

::: exercise exr:glt-diamond {level=1}
Cho $M$ là matroid của @sec:mtd-opening, tức là matroid chu trình của $K_4$ bỏ đi cạnh $14$, với các đường thẳng $abc$ và $cde$. Tìm $\mu(F)$ với mỗi phẳng $F$ và tìm đa thức $\chi(M, t)$. Sau đó dùng @prop:glt-chromatic để tìm đa thức sắc độ của đồ thị.
:::

::: exercise exr:glt-non-fano {level=1}
Tìm các số Whitney và đa thức đặc trưng của matroid không Fano $F_7^-$ của Chương 8. So sánh chúng với các số và đa thức tương ứng của $F_7$ trong @ex:glt-fano-char.
:::

::: exercise exr:glt-chain {level=1}
Chỉ ra rằng xích $\hat{0} < a < \hat{1}$ là một dàn nửa môđula nhưng không phải là dàn hình học. Sau đó thêm một phần tử lớn nhất mới nằm trên phần tử $\hat{1}$ của $B_2$, và chỉ ra rằng dàn có năm phần tử nhận được là nửa môđula và không phải là dàn hình học.
:::

::: exercise exr:glt-value-one {level=2}
Cho $M$ là một matroid không có phần tử khuyên trên một tập khác rỗng $E$. Chỉ ra rằng $\chi(M, 1) = 0$ theo hai cách: bằng @eq:mob-recursion và bằng @prop:glt-subsets. Suy ra rằng $t - 1$ chia hết $\chi(M, t)$.
:::

::: exercise exr:glt-nbc-pure {level=2}
Cố định một thứ tự các phần tử của một matroid $M$ có hạng $r$. Chỉ ra rằng mỗi tập con của một tập NBC là một tập NBC. Chỉ ra rằng mỗi tập NBC $A$ với $\lvert A \rvert < r$ nằm trong một tập NBC có $\lvert A \rvert + 1$ phần tử. Vậy mọi tập NBC tối đại đều có $r$ phần tử.
:::

::: exercise exr:glt-rank-one {level=2}
Tìm mọi matroid có hạng 1 trên $\{1, 2, 3\}$, sai khác một phép đẳng cấu. Chỉ ra rằng chúng có cùng một dàn các phẳng. Vì sao điều này không mâu thuẫn với @thm:glt-correspondence?
:::

::: exercise exr:glt-complete-nbc {level=2}
Sắp thứ tự các cạnh $ij$ của $K_n$, với $i < j$, trước hết theo $j$ rồi theo $i$. Chỉ ra rằng một tập cạnh $A$ là một tập NBC khi và chỉ khi với mỗi đỉnh $j$, $A$ chứa nhiều nhất một cạnh $ij$ với $i < j$. Cho $e_k(1, 2, \dots, n - 1)$ là tổng của mọi tích của $k$ số khác nhau trong các số $1, \dots, n - 1$. Suy ra rằng $\lvert w_k \rvert = e_k(1, 2, \dots, n - 1)$ cho $M(K_n)$, và $\chi(M(K_n), t) = (t - 1)(t - 2) \cdots (t - n + 1)$.
:::

::: exercise exr:glt-affine-plane {level=2}
Cho $M = A_2(3)$ là matroid của @prop:glt-examples, phần 4, trên chín điểm của $\mathbb{F}_3^2$. Chỉ ra rằng mỗi cặp điểm nằm trên đúng một đường thẳng, và mỗi đường thẳng có ba điểm. Suy ra rằng $W = (1, 9, 12, 1)$ và $\chi(M, t) = (t - 1)(t - 4)^2$.
:::

::: exercise exr:glt-atoms {level=2}
Chỉ ra rằng mỗi nguyên tử của một dàn hình học là một phần tử môđula. Vậy trong một dàn hình học có hạng 2, mọi phần tử đều là môđula.
:::

::: exercise exr:glt-chordal {level=2}
Cho $G$ là đồ thị trên $\{1, 2, 3, 4, 5\}$ với các cạnh $12, 23, 34, 14, 13, 35, 45$. Chỉ ra rằng $G$ là đồ thị dây cung, tìm một thứ tự khử hoàn hảo, và tìm $P(G, t)$ và $\chi(M(G), t)$ bằng @prop:glt-chordal. Sau đó dùng @ex:glt-four-cycle-bond để chỉ ra rằng dàn lát cắt của chu trình độ dài 4 không siêu giải được.
:::

::: exercise exr:glt-projective-space {level=2 compute=true}
Cho $N$ là matroid vectơ của 15 vectơ khác không của $\mathbb{F}_2^4$. Tính các số Whitney của nó và các số $\lvert w_k \rvert$ bằng `Vectors`, `Nonzero`, `Of` và `CharPoly` của `examples/D13/flats`. Giải thích các số $W_k$ bằng cách đếm các không gian con, và giải thích các số $\lvert w_k \rvert$ bằng @cor:glt-supersolvable.
:::

::: exercise exr:glt-near-pencil {level=2}
Cho $n \ge 3$, và lấy $n$ điểm của mặt phẳng thực sao cho $n - 1$ điểm trong số đó nằm trên một đường thẳng $\ell$ và một điểm $p$ không nằm trên $\ell$. Chỉ ra rằng các điểm này cho đúng $n$ đường thẳng, nên đẳng thức xảy ra trong @cor:glt-lines.
:::

::: exercise exr:glt-modular-symmetric {level=3}
Cho $L$ là một dàn hình học có hạng $r$.

1. Chỉ ra rằng mỗi phần tử $x$ của $L$ là giao của các đối nguyên tử nằm trên nó. Cho $y$ là giao của các đối nguyên tử nằm trên $x$, và giả sử $y > x$. Lấy một nguyên tử $a \le y$ với $a \not\le x$, và một phần tử tối đại $c \ge x$ với $a \not\le c$.
2. Cho $L$ cũng là dàn môđula. Chỉ ra rằng dàn đối ngẫu $L^{*}$ của nó là một dàn hình học.
3. Từ @thm:glt-levels cho $L$ và $L^{*}$, suy ra rằng $W_k = W_{r-k}$ với mọi $k$.
:::

::: exercise exr:glt-greene {level=4 source=stanley2012}
Cho $L$ là một dàn hình học có hạng $r \ge 3$ với $W_1 = W_{r-1}$. Bài tập này chỉ ra rằng $L$ là dàn môđula. Với một nguyên tử $a$, cho $c(a)$ là số đối nguyên tử nằm trên $a$. Với một đối nguyên tử $h$, cho $p(h)$ là số nguyên tử nằm dưới $h$.

1. Cho $a \not\le h$. Chỉ ra rằng các đường thẳng $a \vee b$ ứng với các nguyên tử $b \le h$ là khác nhau. Dùng @thm:glt-levels trong $[a, \hat{1}]$, suy ra $c(a) \ge p(h)$.
2. Đếm các cặp $(a, h)$ có $a \not\le h$ theo các trọng số $1/(W_{r-1} - c(a))$ và $1/(W_1 - p(h))$. Suy ra rằng $c(a) = p(h)$ với mỗi cặp như vậy.
3. Suy ra rằng $\ell \wedge h$ là một nguyên tử với mỗi đối nguyên tử $h$ và mỗi đường thẳng $\ell \not\le h$.
4. Chỉ ra rằng $\rho(x \wedge h) = \rho(x) - 1$ với mỗi đối nguyên tử $h$ và mỗi $x \not\le h$. Vậy mỗi đối nguyên tử là môđula.
5. Chỉ ra rằng bước 3 đúng trong $[\hat{0}, h]$ với mỗi đối nguyên tử $h$, và kết luận bằng quy nạp theo $r$ cùng với @lem:glt-transitive.
:::

::: exercise exr:glt-lean {level=2 lean=true}
Trong Lean, chứng minh rằng các phẳng của matroid đều $U_{1,n}$ trên một tập hữu hạn $E$ là $\emptyset$ và $E$. Tệp này định nghĩa trực tiếp hàm hạng và các phẳng, như trong @def:mtd-flat.

```lean
import Mathlib

open Finset

/-- The rank function of the uniform matroid of rank 1: a finite set has rank 0 if it is empty and 1 otherwise. -/
def rk1 {α : Type*} (A : Finset α) : ℕ := min A.card 1

/-- A set `F ⊆ E` is a flat when each element of `E` whose addition keeps the rank is already in `F`. -/
def IsFlat1 {α : Type*} [DecidableEq α] (E F : Finset α) : Prop :=
  F ⊆ E ∧ ∀ e ∈ E, rk1 (insert e F) = rk1 F → e ∈ F

theorem isFlat1_iff {α : Type*} [DecidableEq α] (E F : Finset α) :
    IsFlat1 E F ↔ F = ∅ ∨ F = E := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao các phân hoạch của một tập có 4 phần tử và các phẳng của $K_4$ có cùng số lượng ở từng hạng. Dùng @fig:glt-partitions.
- *Dạy lại cho người khác.* Trình bày trên bảng cách phép đối hợp của @thm:glt-broken-circuits triệt tiêu các tập chứa một mạch khuyết, với tam giác và thứ tự $a < b < c$.
- Định lý mạch khuyết cho cùng các số với mọi thứ tự của các phần tử, nhưng các tập NBC thay đổi. Tìm hai thứ tự các cạnh của chu trình độ dài 4 có các tập NBC khác nhau.
- Dự án: Với mỗi dàn hình học đến từ một matroid có nhiều nhất sáu phần tử, liệt kê các giá trị $k$ có $W_k = W_{r-k}$. Dùng `Classes` và `Of` của `examples/D13/flats`, và so sánh danh sách đó với các dàn môđula.
