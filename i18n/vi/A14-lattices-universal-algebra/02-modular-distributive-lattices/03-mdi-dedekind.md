---
title: "Tiêu chuẩn Dedekind"
source: content/A14-lattices-universal-algebra/02-modular-distributive-lattices/03-mdi-dedekind.md
source_hash: "5b15a7a2"
translator: agent
reviewed_by: ""
---

Một dàn con của một dàn môđula là môđula, và $N_5$ không môđula. Vậy một dàn môđula không có dàn con nào đẳng cấu với $N_5$. Tiêu chuẩn Dedekind nói rằng đây là vật cản duy nhất.

::: theorem thm:mdi-dedekind (Tiêu chuẩn Dedekind) {lean="none: Mathlib at commit fc4f59e577f does not have this criterion; planned for Math3/A14/Ch02ModularDistributive.lean"}
Một dàn là môđula khi và chỉ khi nó không có dàn con nào đẳng cấu với $N_5$.
:::

::: proof
Ta đã chứng minh ở trên rằng một dàn môđula không có dàn con như vậy. Ngược lại, cho $L$ là một dàn không môđula. Lấy $x \le z$ và $y$ với $x \vee (y \wedge z) \ne (x \vee y) \wedge z$, và đặt
$$ o = y \wedge z, \quad a = x \vee (y \wedge z), \quad b = (x \vee y) \wedge z, \quad i = x \vee y . $$
Theo @eq:mdi-modular-inequality và cách chọn $x$, $y$, $z$, ta có $a < b$. Ngoài ra $o \le a$ và $b \le i$. Ta tính các hội và giao với $y$. Trước hết, $y \wedge b = y \wedge (x \vee y) \wedge z = y \wedge z = o$, vì $y \le x \vee y$. Vì $o \le a \le b$, điều này cho $o \le y \wedge a \le y \wedge b = o$, nên $y \wedge a = o$. Tiếp theo, $y \vee a = y \vee x \vee (y \wedge z) = x \vee y = i$, vì $y \wedge z \le y$. Vì $a \le b \le i$, điều này cho $i = y \vee a \le y \vee b \le y \vee i = i$, nên $y \vee b = i$.

Bây giờ $y$ không so sánh được với $a$, và cũng không so sánh được với $b$. Nếu $y \le b$, thì $y = y \wedge b = o \le a$, nên $i = y \vee a = a$, và $b \le i = a$, điều này sai. Nếu $b \le y$, thì $b = y \wedge b = o \le a$, điều này sai. Nếu $y \le a$, thì $y \le b$, trường hợp ta đã loại. Nếu $a \le y$, thì $i = y \vee a = y$, nên $b \le y$, trường hợp ta cũng đã loại. Tiếp theo, $o < a$ và $b < i$. Nếu $o = a$, thì $a = o \le y$, và nếu $b = i$, thì $y \le i = b$; cả hai đều mâu thuẫn với điều ta đã chứng minh. Vậy $o < a < b < i$, và phần tử $y$ khác cả bốn phần tử đó. Các hội và giao ở trên cho thấy $\{o, a, b, y, i\}$ đóng đối với $\vee$ và $\wedge$. Đây là một dàn con đẳng cấu với $N_5$, với $y$ ở vị trí của phần tử cạnh bên $c$ của @fig:mdi-n5-m3.
:::

Chứng minh này là chứng minh của Burris và Sankappanavar [@burrissankappanavar1981, Theorem I.3.5]. @fig:mdi-dedekind vẽ năm phần tử mà chứng minh xây dựng.

::: figure fig:mdi-dedekind {fig=a14-mdi-dedekind width=0.55}
Ngũ giác mà chứng minh của @thm:mdi-dedekind xây dựng từ $x \le z$ và $y$. Hai phần tử $x \vee (y \wedge z)$ và $(x \vee y) \wedge z$ tạo thành cạnh dài, và $y$ tạo thành cạnh ngắn.
:::

Với các nhóm con của $D_8$, lấy $x = \langle s \rangle$, $z = \langle s, r^2 \rangle$ và $y = \langle rs \rangle$. Khi đó $o = 1$, $a = \langle s \rangle$, $b = \langle s, r^2 \rangle$ và $i = D_8$: chứng minh tìm ra ngũ giác của @ex:mdi-dihedral.

## Tìm ngũ giác

Tiêu chuẩn này cho ta một phép thử đối với các dàn hữu hạn. Năm phần tử $o, a, b, c, i$ với $a < b$, $a \vee c = b \vee c = i$ và $a \wedge c = b \wedge c = o$ lập thành một ngũ giác khi có thêm $i \ne b$, $o \ne a$ và $c \notin \{o, i\}$. Khi đó $c$ không so sánh được với $a$ hay $b$: từ $c \le b$ ta sẽ có $i = b$, và từ $a \le c$ ta sẽ có $o = a$. Chương trình của gói tìm các phần tử như vậy trong các bảng của phép hội và phép giao.

```go file=examples/A14/lattices/modular.go region=find-n5
for a := range t.N {
    for b := range t.N {
        if a == b || !t.leq(a, b) {
            continue // we need a < b
        }
        for c := range t.N {
            i, o := t.Join[a][c], t.Meet[b][c]
            if t.Join[b][c] == i && t.Meet[a][c] == o && i != b && o != a && c != i && c != o {
                return []int{o, a, b, c, i}
            }
        }
    }
}
return nil
```

Phép thử của gói chạy chương trình này trên các nhóm con của $D_8$ và tìm được một ngũ giác. Trên các nhóm con chuẩn tắc của $D_8$, nó không tìm được ngũ giác nào.

::: check chk:mdi-dedekind

1. Chạy chứng minh của @thm:mdi-dedekind trên chính $N_5$ với $x = a$, $z = b$ và $y = c$. Chứng minh cho năm phần tử nào?
2. Các phân hoạch của một tập có ba điểm lập thành một dàn có năm phần tử. Tìm các phân hoạch đó bằng phương pháp của @ex:ltc-partitions (ví dụ đó xét bốn điểm). Dàn đó có môđula không? Nó có phân phối không?
:::
