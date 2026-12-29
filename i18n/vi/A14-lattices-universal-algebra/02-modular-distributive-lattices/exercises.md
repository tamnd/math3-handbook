---
title: "Bài tập"
source: content/A14-lattices-universal-algebra/02-modular-distributive-lattices/exercises.md
source_hash: "e2689471"
translator: agent
reviewed_by: ""
---

::: exercise exr:mdi-chain {level=1}
Chứng minh rằng mỗi xích là một dàn phân phối.
:::

::: exercise exr:mdi-divisors {level=1}
Cho $n \ge 1$. Chứng minh rằng các ước của $n$, với $a \vee b = \operatorname{lcm}(a, b)$ và $a \wedge b = \gcd(a, b)$, lập thành một dàn phân phối.
:::

::: exercise exr:mdi-identity {level=1}
Chứng minh rằng một dàn là môđula khi và chỉ khi mọi $x$, $y$, $z$ thỏa mãn
$$ (x \wedge z) \vee (y \wedge z) = ((x \wedge z) \vee y) \wedge z . $$
:::

::: exercise exr:mdi-chain-three {level=1}
Cho $\mathbf{3}$ là xích $0 < 1 < 2$. Theo bài tự kiểm tra ở cuối @sec:mdi-prime-ideals, các lọc nguyên tố của nó là $\{1, 2\}$ và $\{2\}$. Tính ánh xạ $\sigma$ của @thm:mdi-representation cho $\mathbf{3}$. Những tập con nào của $\operatorname{PF}(\mathbf{3})$ nằm trong ảnh của nó?
:::

::: exercise exr:mdi-closure {level=2}
Chứng minh rằng một dàn con của một dàn phân phối, một ảnh đồng cấu của một dàn phân phối và tích của hai dàn phân phối đều là phân phối. Chứng minh điều tương tự cho các dàn môđula.
:::

::: exercise exr:mdi-sub-s3 {level=2}
Vẽ dàn $\operatorname{Sub}(S_3)$ các nhóm con của nhóm đối xứng $S_3$. Chứng minh rằng nó là môđula và không phân phối.
:::

::: exercise exr:mdi-partitions {level=2}
Trong dàn các phân hoạch của $\{1, 2, 3, 4\}$ (@ex:ltc-partitions), cho $a = \{1, 2\}\{3\}\{4\}$, $b = \{1, 2\}\{3, 4\}$ và $c = \{1, 3\}\{2, 4\}$. Chứng minh rằng $a$, $b$, $c$ cùng với phân hoạch nhỏ nhất và phân hoạch lớn nhất lập thành một dàn con đẳng cấu với $N_5$. Dàn này có môđula không?
:::

::: exercise exr:mdi-prime-m3 {level=2}
Chứng minh rằng $M_3$ không có iđêan nguyên tố nào. Tổng quát hơn, cho $L$ là một dàn có phần tử nhỏ nhất $0$ và phần tử lớn nhất $1$. Giả sử $L$ có một dàn con $\{0, a, b, c, 1\}$ đẳng cấu với $M_3$. Chứng minh rằng $L$ không có iđêan nguyên tố nào.
:::

::: exercise exr:mdi-boolean {level=2}
Cho $L$ là một dàn phân phối bị chặn với $0 \ne 1$, trong đó mỗi phần tử $a$ có một phần bù $a'$. Chứng minh rằng $L$ cùng với $a \mapsto a'$ là một đại số Boole theo nghĩa của @def:bool-algebra.
:::

::: exercise exr:mdi-median {level=2}
Trong một dàn phân phối, chứng minh rằng $(x \wedge y) \vee (y \wedge z) \vee (z \wedge x) = (x \vee y) \wedge (y \vee z) \wedge (z \vee x)$. Gọi phần tử này là $m(x, y, z)$, và chứng minh rằng $m(x, x, y) = x$.
:::

::: exercise exr:mdi-count {level=2 compute=true}
Dùng `CountLattices` của gói, tính số dàn có $n$ phần tử, sai khác một đẳng cấu, với $n = 1, \dots, 8$. Đếm cả số dàn môđula và số dàn phân phối trong số đó. Vẽ năm dàn có $5$ phần tử, và cho biết dàn nào trong số đó là môđula.
:::

::: exercise exr:mdi-lean {level=2 lean=true}
Trong Lean, chứng minh rằng luật môđula của Mathlib cho phương trình của @def:mdi-modular, và rằng mỗi dàn phân phối là môđula.

```lean
example {α : Type*} [Lattice α] [IsModularLattice α] {x z : α} (y : α) (h : x ≤ z) :
    (x ⊔ y) ⊓ z = x ⊔ y ⊓ z := by
  sorry

example {α : Type*} [DistribLattice α] : IsModularLattice α := by
  sorry
```
:::

::: exercise exr:mdi-height-modular {level=2}
Cho $L$ là một dàn có độ dài hữu hạn, và cho $h(a)$ là độ dài của một xích dài nhất từ $0$ đến $a$. Giả sử $h$ thỏa mãn @eq:mdi-height. Chứng minh rằng $L$ là môđula.
:::

::: exercise exr:mdi-ideal-modular {level=3}
Cho $L$ là một dàn môđula. Chứng minh rằng dàn $\mathcal{I}(L)$ các iđêan của nó là môđula.
:::

::: exercise exr:mdi-prime-embedding {level=3}
Cho $L$ là một dàn phân phối. Với một iđêan $I$, cho $\varphi(I)$ là tập các lọc nguyên tố của $L$ có giao khác rỗng với $I$. Chứng minh rằng $\varphi$ là một đồng cấu đơn ánh từ $\mathcal{I}(L)$ vào dàn các tập con của $\operatorname{PF}(L)$, và suy ra rằng $\mathcal{I}(L)$ là phân phối. Nếu $L$ hữu hạn, bạn có thể tránh dùng tiên đề chọn: hãy dùng các lọc nguyên tố $\mathord{\uparrow} j$ trong chứng minh của @prop:mdi-finite-birkhoff.
:::

::: exercise exr:mdi-families {level=3}
Với $f \in A_n$, cho $M(f)$ là tập các thành viên tối tiểu của $U(f)$. Chứng minh rằng $f \mapsto M(f)$ là một song ánh từ $\operatorname{FD}(n)$ lên một tập các họ. Tập này gồm các họ khác rỗng các tập con khác rỗng của $\{1, \dots, n\}$ mà trong đó không thành viên nào chứa một thành viên khác. Kiểm tra các số đếm $4$ và $18$ với $n = 2$ và $n = 3$.
:::

::: exercise exr:mdi-two-chains {level=4 source=stanley1972}
Chứng minh rằng một dàn môđula sinh bởi hai xích là phân phối. Stanley phát biểu kết quả này, và để chứng minh, ông dẫn cuốn sách *Lattice Theory* của Birkhoff, các trang 65-66 [@stanley1972, p. 203]. Chúng tôi chưa mở cuốn sách đó.
:::

## Cùng trao đổi

- Luật môđula là một luật của các nhóm con chuẩn tắc, của các môđun con và của các không gian con. Hãy xem bốn phần của @prop:mdi-modular-examples. Chứng minh dùng tính chuẩn tắc ở chỗ nào, và điều gì thay thế nó với các môđun và các iđêan?
- @thm:mdi-birkhoff-criterion tìm ra mọi chỗ luật phân phối không đúng trong một trong hai hình nhỏ. Hãy thảo luận vì sao ta có thể thử một luật về mọi bộ ba trên các dàn con có năm phần tử.
- *Dạy lại cho người khác.* Giải thích trên bảng đen cách các ước của $60$ trở thành các tập gồm một số trong bốn số $2$, $4$, $3$, $5$. Giải thích cả vì sao $4$ phải được tính là một điểm riêng.
- Dự án: Mở rộng gói để liệt kê các hàm Boole đơn điệu của $5$ biến, và kiểm tra giá trị $d(5) = 7581$ mà Jäkel đưa ra [@jakel2023]. Ước lượng thời gian cần để thử tất cả $2^{32}$ hàm Boole, và tìm một phương pháp nhanh hơn.
