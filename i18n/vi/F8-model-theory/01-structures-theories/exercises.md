---
title: "Bài tập"
source: content/F8-model-theory/01-structures-theories/exercises.md
source_hash: "dfa9cccf"
translator: agent
reviewed_by: ""
---

::: exercise exr:mstr-named-successor {level=1}
Mở rộng ngôn ngữ của $(\mathbb{Z}, <)$ bằng hàm $S(x) = x + 1$. Chỉ ra rằng $(\mathbb{Z}, <, S)$ có cùng các tập định nghĩa được như $(\mathbb{Z}, <)$, cả khi có tham số lẫn khi không có tham số.
:::

::: exercise exr:mstr-even-group {level=1}
Chỉ ra rằng $(2\mathbb{Z}, +)$ là một cấu trúc con của $(\mathbb{Z}, +)$ và tương đương sơ cấp với $(\mathbb{Z}, +)$, nhưng không phải là một cấu trúc con sơ cấp.
:::

::: exercise exr:mstr-additive-reduct {level=1}
Cho $V \neq 0$ là một không gian vectơ trên $K$. Thu hẹp $(V, +)$ bỏ đi phép nhân với các vô hướng.

1. Cho $K = \mathbb{Q}$. Chỉ ra rằng với mỗi $\lambda \in \mathbb{Q}$, ánh xạ $v \mapsto \lambda v$ định nghĩa được trong $(V, +)$ không cần tham số.
2. Cho $K = V = \mathbb{C}$. Chỉ ra rằng ánh xạ $v \mapsto iv$ không định nghĩa được trong $(\mathbb{C}, +)$ nếu không dùng tham số.
:::

::: exercise exr:mstr-closure-of-one {level=1}
Tính $\operatorname{dcl}(\{1\})$ và $\operatorname{acl}(\{1\})$ trong $(\mathbb{N}, S)$ với $S(n) = n + 1$, và trong $(\mathbb{Q}, <)$.
:::

::: exercise exr:mstr-uncountable-language {level=2}
Tìm một ngôn ngữ $\mathcal{L}$ và một tập $\mathcal{L}$-câu có mô hình vô hạn nhưng không có mô hình đếm được. Vì sao điều này không mâu thuẫn với @cor:mstr-each-size?
:::

::: exercise exr:mstr-union-groups {level=2}
1. Chỉ ra rằng hợp của một xích các nhóm, trong ngôn ngữ có $\cdot$, là một nhóm.
2. Tìm một xích các nhóm hữu hạn có hợp vô hạn. Một xích như vậy có bao giờ là sơ cấp không?
:::

::: exercise exr:mstr-sum-of-orders {level=2}
Cho $N$ là thứ tự gồm một bản sao của $\mathbb{Q}$ và, ở trên mọi điểm của bản sao này, một bản sao của $\mathbb{R}$. Chỉ ra rằng cả hai bản sao đều là các cấu trúc con sơ cấp của $N$. Vậy $(\mathbb{Q}, <)$ và $(\mathbb{R}, <)$ có một mở rộng sơ cấp chung lớn hơn cả hai.
:::

::: exercise exr:mstr-same-size {level=2}
Cho $\mathfrak{M}$ là một cấu trúc vô hạn trong một ngôn ngữ đếm được. Chỉ ra rằng $\mathfrak{M}$ có một mở rộng sơ cấp $\mathfrak{N} \neq \mathfrak{M}$ với $\lvert N \rvert = \lvert M \rvert$. Cũng chỉ ra rằng một cấu trúc hữu hạn không có mở rộng sơ cấp nào ngoài chính nó.
:::

::: exercise exr:mstr-one-bijection {level=2}
Cho $T$ là lý thuyết nói về một hàm một ngôi $f$ rằng $f$ là một song ánh và $f(f(\cdots f(x) \cdots)) \neq x$ với mỗi $x$ và với mỗi số $n \geq 1$ các chữ $f$. Tìm $I(T, \kappa)$ với mỗi $\kappa$ vô hạn. Lý thuyết $T$ có đầy đủ không?
:::

::: exercise exr:mstr-two-classes {level=2}
Cho $T$ là lý thuyết nói rằng $E$ là một quan hệ tương đương có đúng hai lớp và cả hai lớp đều vô hạn. Tìm $I(T, \aleph_\alpha)$ với mỗi số thứ tự $\alpha$, và chỉ ra rằng $T$ đầy đủ.
:::

::: exercise exr:mstr-finite-dcl {level=2}
Cho $\mathfrak{M}$ là một cấu trúc hữu hạn, $A \subseteq M$ và $b \in M$. Chỉ ra rằng $b \in \operatorname{dcl}(A)$ khi và chỉ khi mỗi tự đẳng cấu của $\mathfrak{M}$ giữ cố định từng phần tử của $A$ đều giữ cố định $b$. Dùng @thm:mstr-extend-map cho một chiều.
:::

::: exercise exr:mstr-order-acl {level=2}
1. Giả sử một thứ tự tuyến tính trên $M$ định nghĩa được trong $\mathfrak{M}$ không cần tham số. Chỉ ra rằng $\operatorname{acl}(A) = \operatorname{dcl}(A)$ với mỗi $A \subseteq M$.
2. Từ đó suy ra rằng trong trường $(\mathbb{C}, +, \cdot)$, không thứ tự tuyến tính nào trên $\mathbb{C}$ định nghĩa được mà không cần tham số.
:::

::: exercise exr:mstr-finite-models {level=3}
1. Tìm một tập câu $T$ trong ngôn ngữ không có ký hiệu nào sao cho $T$ có một mô hình vô hạn, là $\kappa$-phạm trù với mỗi $\kappa$ vô hạn, và không đầy đủ.
2. Cho $T$ là $\kappa$-phạm trù với một $\kappa \geq \lvert \mathcal{L} \rvert$ nào đó. Chỉ ra rằng với mỗi câu $\sigma$ có một số $n$ sao cho $\sigma$ có cùng chân trị trong mọi mô hình của $T$ có ít nhất $n$ phần tử.
:::

::: exercise exr:mstr-automorphisms-eq {level=3}
Chỉ ra rằng mỗi tự đẳng cấu của $\mathfrak{M}$ mở rộng được theo đúng một cách thành một tự đẳng cấu của $\mathfrak{M}^{\mathrm{eq}}$. Từ đó suy ra rằng nhóm các tự đẳng cấu của $\mathfrak{M}$ và nhóm các tự đẳng cấu của $\mathfrak{M}^{\mathrm{eq}}$ đẳng cấu với nhau.
:::

::: exercise exr:mstr-dense-codes {level=3}
1. Cho $\mathfrak{M}$ là một mô hình của $\operatorname{DLO}$, và cho $E$ là quan hệ trong đó hai bộ $n$ phần tử tương đương với nhau nếu chúng có cùng tập các thành phần. Chỉ ra rằng mỗi lớp của $E$ có một mã.
2. Cho $X \subseteq \mathbb{Q}$ là tập $\varphi(\mathbb{Q}, b)$ với một công thức $\varphi(x, w)$ của thứ tự, trong đó $x$ là một biến. Cho $E$ là quan hệ trong đó $w$ và $w'$ tương đương với nhau nếu $\varphi(\mathbb{Q}, w) = \varphi(\mathbb{Q}, w')$. Chỉ ra rằng $b / E$ có một mã. Dùng @prop:dfn-dlo-definable và các điểm biên của $X$.
:::

::: exercise exr:mstr-sums-of-z {level=4 source=ehrenfeucht1961}
Với một thứ tự tuyến tính không rỗng $L$, cho $L \times \mathbb{Z}$ mang thứ tự từ điển: mỗi điểm của $L$ được thay bằng một bản sao của $\mathbb{Z}$. Cho $L$ là một thứ tự con của $L'$. Ta chỉ ra rằng $L \times \mathbb{Z} \preccurlyeq L' \times \mathbb{Z}$, bằng các trò chơi. Khoảng cách của hai điểm là hiệu của hai số nguyên của chúng nếu hai điểm nằm trong cùng một bản sao, và là $\infty$ nếu không cùng nằm trong một bản sao. Cho $a$ trong $L \times \mathbb{Z}$ và $b$ trong $L' \times \mathbb{Z}$ là các bộ tăng có cùng độ dài. Ta gọi hai bộ này là *$n$-gần nhau* nếu với mọi $i < j$, khoảng cách của $a_i, a_j$ và khoảng cách của $b_i, b_j$ bằng nhau hoặc đều lớn hơn hoặc bằng $2^n$.

1. Chỉ ra rằng chỉ cần kiểm tra khoảng cách của các điểm kề nhau $a_i, a_{i+1}$ trong bộ.
2. Cho $a$ và $b$ là hai bộ $(n + 1)$-gần nhau. Cho $c$ là một điểm ở một phía. Chỉ ra rằng có một điểm $c'$ ở phía kia sao cho hai bộ dài hơn là $n$-gần nhau. Ở đây cả hai bộ được sắp theo thứ tự tăng, với $c$ và $c'$ ở cùng một chỗ.
3. Dùng phần 1 của @thm:dfn-ef để suy ra rằng $L \times \mathbb{Z} \preccurlyeq L' \times \mathbb{Z}$.
4. Cho $\mathbb{Z} + \mathbb{Z}$ là một bản sao của $\mathbb{Z}$ với một bản sao thứ hai ở trên nó. Chỉ ra rằng thứ tự này có cùng lý thuyết với $(\mathbb{Z}, <)$, và mỗi bản sao trong hai bản sao là một cấu trúc con sơ cấp.
:::

::: exercise exr:mstr-many-orders {level=3}
Tìm một lý thuyết trong một ngôn ngữ đếm được có đúng một mô hình ở cỡ $\aleph_0$ và đúng $2^{\aleph_1}$ mô hình ở cỡ $\aleph_1$. Cũng chỉ ra rằng không lý thuyết nào trong một ngôn ngữ đếm được có nhiều hơn $2^{\aleph_1}$ mô hình ở cỡ $\aleph_1$.

*Gợi ý.* Cho $W = \omega_1 \times \mathbb{Q}$ với thứ tự từ điển, và cho $W^*$ là tập ấy với thứ tự ngược lại. Với $S \subseteq \omega_1$ và $\alpha < \omega_1$, cho $D_\alpha$ gồm $W$, rồi một điểm $p_\alpha$, rồi $W^*$ nếu $\alpha \in S$ và $\mathbb{Q}$ nếu $\alpha \notin S$. Đặt mọi $D_\alpha$ nối tiếp nhau. Làm thế nào bạn tìm được các điểm $p_\alpha$ trong thứ tự này?
:::

::: exercise exr:mstr-lean-chain {level=2 lean=true}
Cho $(\mathfrak{N}_i)_{i \in I}$ là một họ không rỗng các cấu trúc con sơ cấp của $\mathfrak{M}$ trong đó với hai cấu trúc bất kỳ của họ, luôn có một cấu trúc của họ chứa cả hai. Chứng minh trong Lean rằng hợp của họ là một cấu trúc con sơ cấp. Bắt đầu từ phát biểu sau.

```lean
theorem union_isElementary {L : Language} {M : Type*} [L.Structure M]
    {ι : Type*} [Nonempty ι] (S : ι → L.ElementarySubstructure M)
    (hS : Directed (· ≤ ·) fun i => (S i).toSubstructure) :
    (⨆ i, (S i).toSubstructure).IsElementary
```

*Gợi ý.* Trước hết, trên giấy, tìm một $i$ chung sao cho $\mathfrak{N}_i$ chứa mọi tham số. Trong Mathlib, tiêu chuẩn Tarski-Vaught là `Substructure.isElementary_of_exists`, bổ đề `Substructure.mem_iSup_of_directed` nói rằng một phần tử của hợp nằm trong một cấu trúc của họ, và `Directed.finite_le` tìm một cấu trúc của họ chứa tất cả các cấu trúc trong một danh sách hữu hạn cho trước.
:::

## Cùng trao đổi

- Hai cấu trúc thỏa mãn cùng các câu. Giải thích cho một người bạn, với một ví dụ, điều gì vẫn có thể khác nhau.
- Khi nào việc đặt tên cho một phần tử làm thay đổi một cấu trúc, và khi nào nó chỉ thay đổi cách nói về cấu trúc ấy?
- *Giảng lại.* Dùng hình vẽ về các bước bị chia đôi để chỉ ra vì sao một phép hợp cần các bước sơ cấp.
- Dự án: Chọn năm cấu trúc mà bạn biết, và tìm bao đóng định nghĩa được của tập rỗng trong mỗi cấu trúc.
