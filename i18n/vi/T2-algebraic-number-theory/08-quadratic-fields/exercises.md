---
title: "Bài tập"
source: content/T2-algebraic-number-theory/08-quadratic-fields/exercises.md
source_hash: "8a5717ae"
translator: agent
reviewed_by: ""
---

::: exercise exr:qfld-list {level=1}
Tìm mọi biệt thức cơ bản $d$ với $\lvert d \rvert \leq 20$, và gọi tên trường của mỗi biệt thức.
:::

::: exercise exr:qfld-split-23 {level=1}
Các số nguyên tố $2$, $3$, $5$ và $7$ phân rã thế nào trong $\mathbb{Q}(\sqrt{-23})$? Với mỗi số nguyên tố phân rã, cho dạng của một iđêan nguyên tố trên nó.
:::

::: exercise exr:qfld-reduce {level=1}
Rút gọn dạng $7x^2 + 11xy + 5y^2$. Tìm các số nguyên $x, y$ mà tại đó nó có giá trị $1$.
:::

::: exercise exr:qfld-39 {level=1}
Tìm số lớp của biệt thức $-39$ và cấu trúc của nhóm.
:::

::: exercise exr:qfld-norm-nine {level=2}
Tìm mọi nghiệm nguyên của $x^2 - 10y^2 = 9$ bằng các iđêan có chuẩn $9$ trong $\mathbb{Z}[\sqrt{10}]$.
:::

::: exercise exr:qfld-six {level=2}
Cho $p$ là một số nguyên tố không chia hết $24$. Chứng tỏ rằng $p = x^2 + 6y^2$ có nghiệm khi và chỉ khi $p \equiv 1$ hoặc $7 \pmod{24}$. Những số nguyên tố nào có dạng $2x^2 + 3y^2$?
:::

::: exercise exr:qfld-sqrt-three {level=2}
Chứng minh rằng $\mathbb{Q}(\sqrt 3)$ là một trường Euclid theo chuẩn.
:::

::: exercise exr:qfld-cycles-60 {level=2}
Tìm mọi dạng rút gọn có biệt thức $60$ và các chu trình của chúng. $h^+(60)$ và $h(60)$ bằng bao nhiêu? Có bao nhiêu giống?
:::

::: exercise exr:qfld-narrow {level=2}
Chứng minh @prop:qfld-narrow.
:::

::: exercise exr:qfld-lucky {level=2}
Dùng @thm:qfld-reduced để chứng minh rằng $h(-43) = h(-67) = h(-163) = 1$. @thm:qfld-rabinowitsch nói gì với $q = 11$, $17$ và $41$?
:::

::: exercise exr:qfld-composition {level=3}
Chứng minh @prop:qfld-composition. Gợi ý: viết bốn tích của các phần tử cơ sở dưới dạng $r + s\frac{\sqrt d}{2}$ và dùng @prop:idfn-quadratic-ideals.
:::

::: exercise exr:qfld-order-two {level=3}
Cho $d < 0$ là một biệt thức cơ bản. Chứng tỏ rằng lớp của một dạng rút gọn $[a, b, c]$ có cấp nhiều nhất là $2$ khi và chỉ khi $b = 0$, $a = b$ hoặc $a = c$.
:::

::: exercise exr:qfld-negative-unit {level=3}
Cho $p \equiv 1 \pmod 4$ là một số nguyên tố. Chứng tỏ rằng phần tử khả nghịch cơ bản của $\mathbb{Q}(\sqrt p)$ có chuẩn $-1$, và rằng $h(p) = h^+(p)$ là số lẻ.
:::

::: exercise exr:qfld-principal-genus {level=3}
Chứng tỏ rằng một số nguyên tố $p$ là một giá trị của một dạng thuộc giống chính của biệt thức $-56$ khi và chỉ khi $p = 2$, $p = 7$ hoặc $p \equiv 1, 9, 15, 23, 25, 39 \pmod{56}$.
:::

::: exercise exr:qfld-5460 {level=3}
Cho $d = -5460 = -4 \cdot 3 \cdot 5 \cdot 7 \cdot 13$. Chứng tỏ rằng mọi lớp iđêan có cấp nhiều nhất là $2$, và rằng $h(d) = 16$. Suy ra mỗi giống có một lớp. Gợi ý: dùng @prop:idfn-class-bound và xét các số nguyên tố $p \leq 42$.
:::

::: exercise exr:qfld-real-euclidean {level=4 source=chatlanddavenport1950}
Các trường bậc hai thực Euclid theo chuẩn là các trường $\mathbb{Q}(\sqrt m)$ với
$$ m = 2, 3, 5, 6, 7, 11, 13, 17, 19, 21, 29, 33, 37, 41, 57, 73 . $$ {#eq:qfld-euclidean-list}
Chứng minh là công trình của nhiều tác giả. Chatland và Davenport đã xử lý một trong những phạm vi biệt thức cuối cùng [@chatlanddavenport1950]. Năm 1952, Barnes và Swinnerton-Dyer loại $m = 97$ khỏi danh sách, như Lemmermeyer kể trong bài lịch sử của ông [@lemmermeyer1995]. Ở đây ta chứng minh một phần.

1. Cho $m \equiv 3 \pmod 4$ không có nhân tử bình phương, và cho $t$ là một số nguyên lẻ với $5m < t^2 < 6m$. Chứng tỏ rằng $\mathbb{Q}(\sqrt m)$ không phải Euclid theo chuẩn. Gợi ý: lấy $\xi = \frac tm\sqrt m$ và làm việc modulo $8$.
2. Cho $m \equiv 2 \pmod 4$ không có nhân tử bình phương, và cho $t$ là một số nguyên lẻ với $2m < t^2 < 3m$. Chứng tỏ rằng $\mathbb{Q}(\sqrt m)$ không phải Euclid theo chuẩn.
3. Suy ra một trường Euclid theo chuẩn $\mathbb{Q}(\sqrt m)$ với $m > 0$ và $m \equiv 2, 3 \pmod 4$ có $m \in \{2, 3, 6, 7, 11, 14, 19, 26, 35, 47, 59\}$.
:::

::: exercise exr:qfld-table {level=2 compute=true}
Viết một chương trình tính số lớp của mọi biệt thức cơ bản với $-10000 < d < 0$. Có bao nhiêu biệt thức? Trong các số lớp $1$, $2$ và $3$, số nào xuất hiện, và bao nhiêu lần? Biệt thức $d$ nào có số lớp lớn nhất?
:::

::: exercise exr:qfld-lean {level=2 lean=true}
Chứng minh rằng các phần tử khả nghịch của $\mathbb{Z}[\sqrt{-5}]$ là $1$ và $-1$. Trong Mathlib, vành này là `ℤ√(-5)`, và `Zsqrtd.norm_eq_one_iff'` nối các phần tử khả nghịch với chuẩn.

```lean
import Mathlib.NumberTheory.Zsqrtd.Basic
import Mathlib.Tactic.Linarith

example (x : ℤ√(-5)) : IsUnit x ↔ x = 1 ∨ x = -1 := by
  sorry
```
:::
