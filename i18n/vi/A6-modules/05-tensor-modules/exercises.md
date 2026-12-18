---
title: Bài tập
source: content/A6-modules/05-tensor-modules/exercises.md
source_hash: "e1d5aac0"
translator: agent
reviewed_by: ""
---

::: exercise exr:tnsm-cyclic-pairs {level=1}
1. Tìm $\mathbb{Z}/8 \otimes \mathbb{Z}/12$, $\mathbb{Z}/9 \otimes \mathbb{Z}/10$ và $\mathbb{Z}/15 \otimes \mathbb{Z}/25$.
2. Tìm cấp của $3 \otimes 5$ trong $\mathbb{Z}/8 \otimes \mathbb{Z}/12$.
3. Trong $96$ tensor thuần $a \otimes b$ của $\mathbb{Z}/8 \otimes \mathbb{Z}/12$, có bao nhiêu tensor bằng $0$?
:::

::: exercise exr:tnsm-q-qz {level=1}
1. Chứng minh rằng $\mathbb{Q} \otimes \mathbb{Q}/\mathbb{Z} = 0$, mặc dù $\mathbb{Q}/\mathbb{Z}$ vô hạn.
2. Tìm $\mathbb{Q} \otimes (\mathbb{Z}^2 \oplus \mathbb{Z}/7)$ và $\mathbb{Q}/\mathbb{Z} \otimes \mathbb{Z}/7$.
:::

::: exercise exr:tnsm-reals {level=1}
Cho $\mathbb{R}$ tác động lên $\mathbb{R} \otimes_{\mathbb{Q}} \mathbb{R}$ qua nhân tử bên phải, $c(a \otimes b) = a \otimes cb$.

1. Chứng minh rằng $\mathbb{R} \otimes_{\mathbb{Q}} \mathbb{R}$ không có số chiều hữu hạn trên $\mathbb{R}$. Hãy dùng sự kiện $\mathbb{R}$ có số chiều vô hạn trên $\mathbb{Q}$, vì $\mathbb{Q}$ đếm được còn $\mathbb{R}$ thì không.
2. Chứng minh rằng $\sqrt 2 \otimes 1 \neq 1 \otimes \sqrt 2$, trong khi $2 \otimes 1 = 1 \otimes 2$.
:::

::: exercise exr:tnsm-pure-tensor {level=1}
Trong $\mathbb{Z}^2 \otimes \mathbb{Z}^2$, với cơ sở $e_i \otimes f_j$ của @thm:tnsm-free:

1. Viết $2\, e_1 \otimes f_1 + 3\, e_1 \otimes f_2 + 4\, e_2 \otimes f_1 + 6\, e_2 \otimes f_2$ thành một tensor thuần $x \otimes y$ với $x, y \in \mathbb{Z}^2$.
2. Chứng minh rằng $e_1 \otimes f_2 + e_2 \otimes f_1$ không phải là một tensor thuần.
3. Chứng minh rằng $2\, e_1 \otimes f_1 + 2\, e_2 \otimes f_2$ không phải là một tensor thuần trong $\mathbb{Z}^2 \otimes \mathbb{Z}^2$, nhưng ảnh của nó trong $(\mathbb{Z}/2)^2 \otimes (\mathbb{Z}/2)^2$ thì là một tensor thuần.
:::

::: exercise exr:tnsm-base-change-group {level=1}
Cho $M = \mathbb{Z}/4 \oplus \mathbb{Z}/6 \oplus \mathbb{Z}^2$. Tìm số chiều của phép đổi vành cơ sở của $M$ sang $\mathbb{Q}$, sang $\mathbb{F}_2$, sang $\mathbb{F}_3$ và sang $\mathbb{F}_5$.
:::

::: exercise exr:tnsm-poly-mod-n {level=2}
1. Chứng minh rằng $\mathbb{Z}[x] \otimes_{\mathbb{Z}} \mathbb{Z}/n \cong (\mathbb{Z}/n)[x]$ như các vành.
2. Cho $A = \mathbb{Z}[x]/(x^2 + x + 1)$. Hãy mô tả vành $A \otimes_{\mathbb{Z}} \mathbb{F}_p$ với $p = 2$, $3$ và $7$, như trong @ex:tnsm-gaussian-mod-p. Với $p = 7$, hãy cho hai phần tử lũy đẳng.
:::

::: exercise exr:tnsm-groups-two {level=2}
1. Dùng @alg:tnsm-groups để tìm các nhân tử bất biến của $(\mathbb{Z}/6 \oplus \mathbb{Z}/36) \otimes (\mathbb{Z}/4 \oplus \mathbb{Z}/24)$, và cấp của nó.
2. Cho $A$ và $B$ là các nhóm abel hữu hạn. Chứng minh rằng $A \otimes B = 0$ khi và chỉ khi $|A|$ và $|B|$ nguyên tố cùng nhau.
3. Chứng minh rằng $A \otimes A \cong A$ với mọi nhóm cyclic hữu hạn $A$, và tìm một nhóm abel hữu hạn $A$ với $A \otimes A \not\cong A$.
:::

::: exercise exr:tnsm-qi-qi {level=2}
1. Chứng minh rằng $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{Q}(i) \cong \mathbb{Q}(i) \times \mathbb{Q}(i)$, và tìm hai phần tử lũy đẳng theo $1 \otimes 1$ và $i \otimes i$.
2. Chứng minh rằng $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{Q}(\sqrt 2)$ là một trường bậc $4$ trên $\mathbb{Q}$.
3. Tìm $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{R}$ và $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{C}$.
:::

::: exercise exr:tnsm-compute {level=2 compute=true}
Với `FieldFactors` của `examples/A6/tensor`, hoặc với một chương trình của riêng bạn làm theo @alg:tnsm-fields, hãy viết mỗi tích tensor dưới đây thành một tích các trường, và cho độ dịch $s$ cùng các nhân tử $h_i$.

1. $K \otimes_{\mathbb{Q}} K$ với $K = \mathbb{Q}(\sqrt[4]{2}) = \mathbb{Q}[x]/(x^4 - 2)$.
2. $K \otimes_{\mathbb{Q}} K$ với $K = \mathbb{Q}[x]/(x^4 + 1)$.
3. $\mathbb{Q}(\sqrt[3]{2}) \otimes_{\mathbb{Q}} \mathbb{Q}(\sqrt{-3})$ và $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{Q}(\sqrt[4]{2})$.
4. Trong bốn trường hợp, tích tensor là một trường ở những trường hợp nào, và là tích của các bản sao của cùng một trường ở những trường hợp nào?
:::

::: exercise exr:tnsm-lean {level=2 lean=true}
Trong Mathlib, `TensorProduct.lid R M : R ⊗[R] M ≃ₗ[R] M` là đẳng cấu của @prop:tnsm-unit, và `TensorProduct.lid_tmul` nói rằng nó gửi `r ⊗ₜ m` đến `r • m`. Trong Mathlib, một nhóm abel là một $\mathbb{Z}$-môđun, nhờ thể hiện `AddCommGroup.toIntModule`. Chứng minh rằng $\mathbb{Z} \otimes_{\mathbb{Z}} M \cong M$ với mỗi nhóm abel $M$, và đẳng cấu đó gửi $3 \otimes m$ đến $3m$.

```lean
open scoped TensorProduct

example (M : Type*) [AddCommGroup M] : ℤ ⊗[ℤ] M ≃ₗ[ℤ] M :=
  sorry

example (M : Type*) [AddCommGroup M] (m : M) :
    TensorProduct.lid ℤ M ((3 : ℤ) ⊗ₜ m) = (3 : ℤ) • m :=
  sorry
```
:::

::: exercise exr:tnsm-quaternions {level=3}
Cho $\mathbb{H}$ là các quaternion, một $\mathbb{R}$-đại số với cơ sở $1, i, j, k$. Cho $\rho : \mathbb{H} \to M_2(\mathbb{C})$ là ánh xạ $\mathbb{R}$-tuyến tính với
$$ \rho(1) = I_2, \quad \rho(i) = \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}, \quad \rho(j) = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \quad \rho(k) = \rho(i)\rho(j) . $$

1. Chứng minh rằng $\rho$ là một đồng cấu $\mathbb{R}$-đại số.
2. Chứng minh rằng có một đồng cấu $\mathbb{R}$-đại số $h : \mathbb{C} \otimes_{\mathbb{R}} \mathbb{H} \to M_2(\mathbb{C})$ với $h(z \otimes q) = z\rho(q)$. Phần 3 của @thm:tnsm-algebra không áp dụng được, vì $M_2(\mathbb{C})$ không giao hoán, nên hãy kiểm tra trực tiếp tính chất với phép nhân.
3. Chứng minh rằng $h$ là một đẳng cấu, nên $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{H} \cong M_2(\mathbb{C})$.
:::

::: exercise exr:tnsm-number-fields-reals {level=3}
Cho $f \in \mathbb{Q}[x]$ monic và bất khả quy bậc $n$, có $r$ nghiệm thực và $2c$ nghiệm không thực, và cho $K = \mathbb{Q}[x]/(f)$.

1. Chứng minh rằng $K \otimes_{\mathbb{Q}} \mathbb{R} \cong \mathbb{R}^r \times \mathbb{C}^c$ như các vành.
2. Tìm $r$ và $c$ cho $x^3 - 2$, $x^4 - 2$ và $x^4 + 1$.
:::

::: exercise exr:tnsm-whitney1938 {level=4 source=whitney1938}
Whitney định nghĩa tích tensor của hai nhóm abel bằng phần tử sinh và quan hệ, như trong @def:tnsm-tensor-product. Một nhóm abel là không xoắn khi phần tử cấp hữu hạn duy nhất của nó là $0$.

1. Cho $A$ và $B$ là các nhóm abel hữu hạn sinh có hạng $r$ và $s$ và có phần xoắn $A_t$ và $B_t$. Chứng minh rằng $A \otimes B \cong \mathbb{Z}^{rs} \oplus B_t^r \oplus A_t^s \oplus (A_t \otimes B_t)$.
2. Cho $A$ và $B$ là các nhóm abel bất kỳ và $x \in A \otimes B$. Chứng minh rằng $x$ là ảnh của một $x' \in A' \otimes B'$ nào đó, với $A' \subseteq A$ và $B' \subseteq B$ hữu hạn sinh. Chứng minh thêm rằng nếu $x'$ đi tới $0$ trong $A \otimes B$ thì nó đi tới $0$ trong $A'' \otimes B''$ với một cặp $A'' \supseteq A'$ và $B'' \supseteq B'$ hữu hạn sinh nào đó trong $A$ và $B$.
3. Dùng phần 2 để chứng minh rằng $A \otimes B$ không xoắn khi $A$ và $B$ không xoắn.
:::

::: exercise exr:tnsm-lam1999 {level=4 source=lam1999}
Ví dụ của @sec:tnsm-right-exact cho thấy $\mathbb{Z}/2$ không phẳng: nhân tensor với nó không giữ các ánh xạ đơn ánh là đơn ánh. Bài tập này chứng minh rằng $\mathbb{Q}$ phẳng trên $\mathbb{Z}$.

1. Chứng minh rằng mỗi phần tử của $\mathbb{Q} \otimes N$ có dạng $\frac1n \otimes y$ với một $n \geq 1$ và một $y \in N$ nào đó.
2. Chứng minh rằng $\frac1n \otimes y = 0$ trong $\mathbb{Q} \otimes N$ khi và chỉ khi $ky = 0$ với một $k \geq 1$ nào đó. Với một chiều, hãy dùng @prop:tnsm-q-torsion; với chiều kia, hãy dựng nhóm $N_{\mathbb{Q}}$ các phân số $y/n$, giống như cách dựng $\mathbb{Q}$ từ $\mathbb{Z}$, và một ánh xạ cân bằng $\mathbb{Q} \times N \to N_{\mathbb{Q}}$.
3. Cho $f : M \to N$ là một đồng cấu đơn ánh giữa các nhóm abel. Chứng minh rằng $1 \otimes f : \mathbb{Q} \otimes M \to \mathbb{Q} \otimes N$ là đơn ánh.
:::
