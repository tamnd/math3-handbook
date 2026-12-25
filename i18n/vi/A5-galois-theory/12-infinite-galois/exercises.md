---
title: Bài tập
source: content/A5-galois-theory/12-infinite-galois/exercises.md
source_hash: "48b8f065"
translator: agent
reviewed_by: ""
---

::: exercise exr:igal-family-values {level=1}
Tìm $e_{14}$, $e_{18}$ và $e_{36}$ cho họ $e$ của @ex:igal-not-power. Kiểm tra rằng $e_{36}$ rút gọn thành $e_{18}$ modulo 18, thành $e_{12}$ modulo 12 và thành $e_9$ modulo 9.
:::

::: exercise exr:igal-three-adic {level=1}
Viết các số nguyên 3-adic $-1$ và $1/2$ dưới dạng các dãy lớp dư modulo $3, 9, 27, 81$. Giải thích vì sao 3 không có nghịch đảo trong $\mathbb{Z}_3$.
:::

::: exercise exr:igal-fixed-fields {level=1}
Trong $\operatorname{Gal}(\overline{\mathbb{F}}_p/\mathbb{F}_p) \cong \widehat{\mathbb{Z}}$, tìm trường cố định của $\operatorname{Fr}^6$ và trường cố định của nhóm con sinh bởi $\operatorname{Fr}^4$ và $\operatorname{Fr}^6$. Tìm bao đóng của hai nhóm con đó.
:::

::: exercise exr:igal-count-3 {level=1}
Tìm các số $N_1, N_2, N_3, N_4$ các đa thức monic bất khả quy bậc 1 đến 4 trên $\mathbb{F}_3$. Kiểm tra công thức $\sum_{d \mid n} d\,N_d = 3^n$ với $n = 4$.
:::

::: exercise exr:igal-sign-vector {level=1}
Gọi $\varepsilon$ là phần tử của $\operatorname{Gal}(\mathbb{Q}(\sqrt 2, \sqrt 3, \sqrt 5, \dots)/\mathbb{Q})$ đổi dấu $\sqrt 2$ và $\sqrt 5$ và cố định mọi $\sqrt p$ khác. Nó cố định những số nào trong các số $\sqrt 6$, $\sqrt{10}$, $\sqrt{15}$ và $\sqrt{30}$? Với $d$ trong bốn số này, những nhóm con $H_d$ nào của @prop:igal-square-roots chứa nó?
:::

::: exercise exr:igal-compute {level=2 compute=true}
Dùng gói `examples/A5/profinite`. Kiểm tra bằng `Compatible` rằng họ `Odd` tương thích đến tầng 1000. Chạy `Match` trên các tầng $1, \dots, n$ với $n = 1, \dots, 15$, và ghi lại những chỗ lũy thừa nhỏ nhất $k$ tăng lên. Lập bảng `CountIrreducible(2, n)` với $n \leq 12$, so sánh với `BruteIrreducible` với $n \leq 8$, và kiểm tra $\sum_{d \mid 12} d\,N_d = 2^{12}$. Tìm `FrobOrder` cho $x^4 + x + 1$ và cho $x^5 + x^4 + 1 = (x^2 + x + 1)(x^3 + x + 1)$ trên $\mathbb{F}_2$, và giải thích câu trả lời thứ hai.
:::

::: exercise exr:igal-lean {level=2 lean=true}
Hãy chứng minh trong Lean rằng một trường trung gian của một mở rộng Galois được xác định bởi nhóm của nó: hai trường trung gian có cùng nhóm con cố định thì bằng nhau. Đây là nửa đơn ánh của @thm:igal-fundamental, cho mọi mở rộng Galois. Mathlib phát biểu $L^{\operatorname{Gal}(L/F)} = F$ dưới tên `InfiniteGalois.fixedField_fixingSubgroup`.

```lean
import Mathlib.FieldTheory.Galois.Infinite

example {k K : Type*} [Field k] [Field K] [Algebra k K] [IsGalois k K]
    (L M : IntermediateField k K) (h : L.fixingSubgroup = M.fixingSubgroup) : L = M := by
  sorry
```
:::

::: lean exr:igal-lean
:::

::: exercise exr:igal-finite-closed {level=2}
Cho $L/K$ là Galois. Chỉ ra rằng mọi nhóm con hữu hạn $H$ của $\operatorname{Gal}(L/K)$ đều đóng trong tôpô Krull. (Với $\sigma \notin H$, mỗi $h^{-1}\sigma$ với $h \in H$ làm di chuyển một phần tử nào đó của $L$.) Suy ra $\{1\}$ đóng, và bao đóng của $\{\sigma\}$ là $\{\sigma\}$.
:::

::: exercise exr:igal-orders-two {level=2}
Tìm cấp của 2 modulo 3, 9, 27 và 81. Giải thích vì sao các lũy thừa của $\sigma_2$, với $\sigma_2(\zeta) = \zeta^2$ cho mọi căn của đơn vị $\zeta$ có cấp là lũy thừa của 3, trù mật trong $\operatorname{Gal}(\mathbb{Q}(\zeta_{3^\infty})/\mathbb{Q})$. $\langle\sigma_2\rangle$ có phải là cả nhóm không?
:::

::: exercise exr:igal-sign-subgroup {level=2}
Trong nhóm các dãy dấu của @prop:igal-square-roots, gọi $H$ là tập các $\varepsilon$ với $\varepsilon_1 = \varepsilon_2 = \varepsilon_3$, tức là các dấu của $\sqrt 2$, $\sqrt 3$ và $\sqrt 5$ bằng nhau. Chỉ ra rằng $H$ mở, tìm chỉ số của nó, và tìm trường cố định của nó.
:::

::: exercise exr:igal-three-part {level=2}
Gọi $f \in \widehat{\mathbb{Z}}$ là phần tử bằng 1 trong $\mathbb{Z}_3$ và bằng 0 trong mọi $\mathbb{Z}_\ell$ khác, qua @prop:igal-zhat-product. Cho $f_n$ với $n = 1, \dots, 9$. Tìm trường cố định của $\sigma_f$ trong $\overline{\mathbb{F}}_p$, và bao đóng của $\langle\sigma_f\rangle$.
:::

::: exercise exr:igal-factorial-limit {level=2}
Chỉ ra rằng $\operatorname{Fr}^{k!}$ trùng với ánh xạ đồng nhất trên $\mathbb{F}_{p^n}$ khi $k \geq n$. Suy ra mọi tập mở chứa ánh xạ đồng nhất đều chứa $\operatorname{Fr}^{k!}$ với mọi $k$ đủ lớn. Theo nghĩa nào các số nguyên $k!$ tiến tới 0 trong $\widehat{\mathbb{Z}}$, và các số nguyên $k! - 1$ tiến tới $-1$?
:::

::: exercise exr:igal-chain {level=3}
Cho $L/K$ là một mở rộng Galois với $L$ đếm được. Chỉ ra rằng $L$ là hợp của một xích $E_1 \subseteq E_2 \subseteq \cdots$ các mở rộng Galois hữu hạn của $K$. Suy ra $\operatorname{Gal}(L/K) \cong \varprojlim \operatorname{Gal}(E_n/K)$ trên các số nguyên với thứ tự thông thường. Viết xích đó cho $\overline{\mathbb{F}}_p$ và cho $\mathbb{Q}^{\mathrm{ab}}$.
:::

::: exercise exr:igal-finite-index {level=3}
Chỉ ra rằng hạt nhân của phép chiếu $\widehat{\mathbb{Z}} \to \mathbb{Z}/n$ là $n\widehat{\mathbb{Z}}$. (Cho $a$ với $a_n = 0$, đặt $b_m = a_{mn}/n$ modulo $m$.) Chỉ ra rằng mọi nhóm con có chỉ số hữu hạn trong $\widehat{\mathbb{Z}}$ đều chứa một $n\widehat{\mathbb{Z}}$ nào đó, và do đó mở. So sánh với $(\mathbb{Z}/2)^{\mathbb{N}}$ trong @prop:igal-index-two.
:::

::: exercise exr:igal-units-2 {level=3}
Chỉ ra rằng 5 có cấp $2^{k-2}$ modulo $2^k$ với $k \geq 3$, và $-1$ không phải là một lũy thừa của 5 modulo 8. Suy ra $(\mathbb{Z}/2^k)^\times = \{\pm 1\} \times \langle 5\rangle$, và $a \mapsto 5^a$ mở rộng được thành một đẳng cấu $\mathbb{Z}_2 \to 1 + 4\mathbb{Z}_2$. Kết luận rằng $\mathbb{Z}_2^\times \cong \{\pm 1\} \times \mathbb{Z}_2$.
:::

::: exercise exr:igal-units-3 {level=3}
Chỉ ra rằng 4 có cấp $3^{k-1}$ modulo $3^k$, và $a \mapsto 4^a$ mở rộng được thành một đẳng cấu nhóm $\mathbb{Z}_3 \to 1 + 3\mathbb{Z}_3$. Trang bị cho $\mathbb{Z}_3$ tôpô có các tập mở cơ bản là các lớp kề $a + 3^k\mathbb{Z}_3$. Sau đó chỉ ra rằng các nhóm con đóng của $\mathbb{Z}_3$ là $\{0\}$ và các $3^k\mathbb{Z}_3$ với $k \geq 0$. (Với $H \neq \{0\}$, lấy $x \in H$ chia hết cho lũy thừa nhỏ nhất của 3, và dùng việc $\mathbb{Z}$ trù mật trong $\mathbb{Z}_3$.)
:::

::: exercise exr:igal-two-power-field {level=3}
Gọi $F = \mathbb{F}_{p^{2^\infty}}$ là hợp của các trường $\mathbb{F}_{p^{2^j}}$. Chỉ ra rằng mọi trường con của $F$ khác $F$ là một trong các trường hữu hạn $\mathbb{F}_{p^{2^j}}$. Chỉ ra rằng không có phần tử nào của $F$ có bậc 3 trên $\mathbb{F}_p$, để khi $p \equiv 1 \pmod 3$, $x^3 - a$ không có nghiệm trong $F$ với một $a \in \mathbb{F}_p$ nào đó.
:::

::: exercise exr:igal-krull1928 {level=4 source=krull1928}
Đọc bài báo của Krull [@krull1928]. Krull định nghĩa tôpô trên nhóm Galois qua các lân cận của phần tử đơn vị, là các nhóm con cố định một mở rộng hữu hạn. Đối chiếu các định nghĩa của ông với @def:igal-krull, và tìm phát biểu của ông về tương ứng giữa các nhóm con đóng và các trường trung gian. Sau đó so sánh chứng minh của ông với chứng minh của @thm:igal-fundamental. Chứng minh của ta giả thiết $L$ đếm được. Bước nào cần nhiều hơn khi $L$ không đếm được, và nó cần gì?
:::

::: exercise exr:igal-steinitz {level=4 source=steinitz1910}
Steinitz [@steinitz1910] mô tả các mở rộng đại số của $\mathbb{F}_p$ bằng các tích hình thức $\prod_\ell \ell^{k_\ell}$ với $0 \leq k_\ell \leq \infty$, ngày nay gọi là các số Steinitz. Chỉ ra rằng các trường con của $\overline{\mathbb{F}}_p$ tương ứng một đối một với các số Steinitz, với $F \subseteq F'$ khi và chỉ khi mỗi số mũ của $F$ không vượt quá số mũ tương ứng của $F'$. Tìm nhóm con đóng của $\widehat{\mathbb{Z}} = \prod_\ell \mathbb{Z}_\ell$ ứng với số Steinitz $2^\infty \cdot 3$. Suy ra $\overline{\mathbb{F}}_p$ có không đếm được trường con.
:::
