---
title: Bài tập
source: content/A6-modules/07-injective-flat/exercises.md
source_hash: "d6349703"
translator: agent
reviewed_by: ""
---

::: exercise exr:injf-q-mod-z {level=1}
1. Chứng minh trực tiếp rằng $\mathbb{Q}/\mathbb{Z}$ chia được: với $x = a/b$ và $n \geq 1$, hãy chỉ ra $y$ sao cho $ny = x$.
2. Tìm mọi nghiệm của $10y = 1/3$ trong $\mathbb{Q}/\mathbb{Z}$.
3. Tìm mọi nghiệm của $10y = 1/3$ trong $\mathbb{Z}(3^\infty)$, và so sánh với @alg:injf-prufer.
:::

::: exercise exr:injf-z-not-divisible {level=1}
1. Cho $f: 2\mathbb{Z} \to \mathbb{Z}/2$ là ánh xạ với $f(2) = 1$. Chứng minh rằng $f$ không mở rộng được lên $\mathbb{Z}$.
2. Cho $n \geq 2$. Chứng minh rằng $\mathbb{Z}/n \oplus \mathbb{Q}$ không chia được.
3. Tìm $n \geq 1$ và $x \in \mathbb{Z}[1/2]$ sao cho $ny = x$ không có nghiệm trong $\mathbb{Z}[1/2]$.
:::

::: exercise exr:injf-zp-tensor {level=1}
1. Tìm $\mathbb{Z}_{(p)} \otimes \mathbb{Z}/p^k$, và $\mathbb{Z}_{(p)} \otimes \mathbb{Z}/q^k$ với một số nguyên tố $q \neq p$.
2. Tìm $\mathbb{Z}_{(3)} \otimes (\mathbb{Z}/12 \oplus \mathbb{Z})$.
3. Tìm hạt nhân của $\lambda: \mathbb{Z}/12 \oplus \mathbb{Z} \to (\mathbb{Z}/12 \oplus \mathbb{Z})_{(3)}$.
:::

::: exercise exr:injf-quotient-divisible {level=2}
1. Chứng minh rằng một thương của một nhóm chia được là chia được, và tổng trực tiếp và tích của các nhóm chia được là chia được.
2. Chứng minh rằng $\mathbb{R}/\mathbb{Z}$ và nhóm nhân $\mathbb{C}^\times$ chia được.
3. Tìm một nhóm chia được có một nhóm con không chia được.
:::

::: exercise exr:injf-prufer-index {level=2}
1. Chứng minh rằng $\mathbb{Z}(p^\infty)$ không có nhóm con chỉ số hữu hạn nào khác $\mathbb{Z}(p^\infty)$.
2. Chứng minh rằng $\mathbb{Z}(p^\infty)/H_k \cong \mathbb{Z}(p^\infty)$ với mỗi $k$.
3. Chứng minh rằng $\mathbb{Q}$ không có nhóm con chỉ số hữu hạn nào khác $\mathbb{Q}$, và cho một nhóm con khác không có chỉ số vô hạn.
:::

::: exercise exr:injf-z6 {level=2}
1. Tìm $(\mathbb{Z}/6)_{(2)}$, $(\mathbb{Z}/6)_{(3)}$ và $(\mathbb{Z}/6)_{(5)}$, và hạt nhân của $\lambda$ trong mỗi trường hợp.
2. Cho $S = \{1, 3, 9, 27, \dots\}$. Tìm $S^{-1}(\mathbb{Z}/6)$ và hạt nhân của $\lambda$.
3. Cho $S = \{1, 6, 36, \dots\}$. Chứng minh rằng $S^{-1}(\mathbb{Z}/6) = 0$, và tìm $S^{-1}(\mathbb{Z}/6 \oplus \mathbb{Z})$.
:::

::: exercise exr:injf-products {level=2}
Cho $R$ là một vành.

1. Chứng minh rằng một tích $\prod_i E_i$ các $R$-môđun nội xạ là nội xạ.
2. Chứng minh rằng một hạng tử trực tiếp của một $R$-môđun nội xạ là nội xạ.
3. Chứng minh rằng $(\mathbb{Q}/\mathbb{Z})^{\mathbb{N}}$ là một $\mathbb{Z}$-môđun nội xạ, còn $\mathbb{Q} \oplus \mathbb{Z}$ thì không.
:::

::: exercise exr:injf-z6-ring {level=2}
Cho $R = \mathbb{Z}/6$.

1. Liệt kê các iđêan của $R$, và chứng minh rằng với mỗi iđêan $I$ có một iđêan $J$ sao cho $R = I \oplus J$.
2. Dùng @thm:injf-baer để chứng minh rằng mọi $R$-môđun đều nội xạ.
3. $\mathbb{Z}/2$ có phải là một $\mathbb{Z}/6$-môđun nội xạ không? Nó có phải là một $\mathbb{Z}$-môđun nội xạ không?
:::

::: exercise exr:injf-local-groups {level=2}
Cho $p$ là một số nguyên tố.

1. Chứng minh rằng $\mathbb{Q}_{(p)} = \mathbb{Q}$, theo nghĩa $\lambda: \mathbb{Q} \to \mathbb{Q}_{(p)}$ là song ánh, và $\mathbb{Z}(q^\infty)_{(p)} = 0$ với mỗi số nguyên tố $q \neq p$.
2. Chứng minh rằng $(\mathbb{Q}/\mathbb{Z})_{(p)} \cong \mathbb{Z}(p^\infty)$.
3. Dùng @prop:injf-localization-exact để chứng minh rằng $\mathbb{Q}/(\mathbb{Z}_{(p)}) \cong \mathbb{Z}(p^\infty)$. Ở đây $\mathbb{Z}_{(p)}$ là một nhóm con của $\mathbb{Q}$.
:::

::: exercise exr:injf-zp-not-projective {level=2}
1. Chứng minh rằng $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}_{(p)}, \mathbb{Z}) = 0$ và $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}[1/2], \mathbb{Z}) = 0$.
2. Chứng minh rằng $\mathbb{Z}_{(p)}$ và $\mathbb{Z}[1/2]$ là các $\mathbb{Z}$-môđun phẳng nhưng không xạ ảnh.
3. Chứng minh rằng $\mathbb{Z}_{(p)}$ không phải là một $\mathbb{Z}$-môđun nội xạ.
:::

::: exercise exr:injf-compute {level=2 compute=true}
Dùng `Divide` và `Localize` của `examples/A6/injflat`, hoặc một chương trình của riêng bạn theo @alg:injf-prufer và @alg:injf-localize.

1. Tìm các địa phương hóa của $\mathbb{Z}/360$ tại mỗi số nguyên tố, và kiểm tra rằng tích các cấp của chúng là $360$.
2. Cho $A = \mathbb{Z}/12 \oplus \mathbb{Z}/360 \oplus \mathbb{Z}/2520$. Tìm mỗi $A_{(p)}$, và kiểm tra rằng tích các cấp của chúng là cấp của $A$.
3. Giải $12y = 1/8$ trong $\mathbb{Z}(2^\infty)$ và $12y = 1/9$ trong $\mathbb{Z}(3^\infty)$.
:::

::: exercise exr:injf-lean {level=2 lean=true}
Trong Mathlib, `n • r` là tổng của $n$ bản sao của $r$, và `nsmul_eq_mul` nói rằng `n • r = n * r` trong một vành. Hãy chứng minh rằng $\mathbb{Q}$ chia được: mỗi phương trình $ny = q$ với $n \neq 0$ có một nghiệm.

```lean
example : ∀ (q : ℚ) (n : ℕ), n ≠ 0 → ∃ r : ℚ, n • r = q := by
  sorry
```
:::

::: exercise exr:injf-reduced {level=3}
Cho $A$ là một nhóm abel, và cho $dA$ là nhóm con sinh bởi mọi nhóm con chia được của $A$.

1. Chứng minh rằng $dA$ chia được. Vậy nó là nhóm con chia được lớn nhất của $A$.
2. Chứng minh rằng $A = dA \oplus C$ với một nhóm con $C$ mà nhóm con chia được duy nhất của nó là $0$.
3. Tìm $dA$ và $C$ với $A = \mathbb{Q} \oplus \mathbb{Z}/4$ và với $A = \mathbb{Z}(2^\infty) \oplus \mathbb{Z}$.
:::

::: exercise exr:injf-hom-local {level=3}
Cho $R$ là một vành giao hoán, $S$ là một tập nhân, và $M$ và $N$ là hai $R$-môđun.

1. Chứng minh rằng $f/s \mapsto (m/t \mapsto f(m)/(st))$ là một ánh xạ $\theta: S^{-1}\operatorname{Hom}_R(M, N) \to \operatorname{Hom}_{S^{-1}R}(S^{-1}M, S^{-1}N)$ xác định tốt.
2. Chứng minh rằng $\theta$ là một đẳng cấu khi $M = R^n$.
3. Với $R = \mathbb{Z}$, $S = \mathbb{Z} \setminus \{0\}$, $M = \mathbb{Q}$ và $N = \mathbb{Z}$, chứng minh rằng $\theta$ không toàn ánh.
:::

::: exercise exr:injf-flat-local {level=3}
Cho $N$ là một nhóm abel.

1. Chứng minh rằng $N$ không xoắn khi và chỉ khi $N_{(p)}$ không xoắn với mọi số nguyên tố $p$.
2. Suy ra rằng $N$ là một $\mathbb{Z}$-môđun phẳng khi và chỉ khi mỗi $N_{(p)}$ là một $\mathbb{Z}$-môđun phẳng.
3. Chứng minh rằng với mỗi số nguyên tố $p$, nhóm $(\mathbb{Q}/\mathbb{Z})_{(p)}$ không phẳng. Tìm một nhóm $N$ không phẳng mà địa phương hóa $N_{(p)}$ của nó phẳng với mọi $p$ trừ đúng một số nguyên tố.
:::

::: exercise exr:injf-eckmannschopf1953 {level=4 source=eckmannschopf1953}
Một môđun con $M$ của $E$ là cốt yếu khi mỗi môđun con khác không của $E$ giao với $M$ tại một phần tử khác không. Một môđun nội xạ $E$ chứa $M$ như một môđun con cốt yếu là một bao nội xạ của $M$. Eckmann và Schopf chứng minh rằng mỗi môđun đều có một bao như vậy [@eckmannschopf1953].

1. Chứng minh rằng $\mathbb{Q}$ là một bao nội xạ của $\mathbb{Z}$, và $\mathbb{Z}(p^\infty)$ là một bao nội xạ của $\mathbb{Z}/p^n$, với $1 \mapsto 1/p^n$.
2. Tìm một bao nội xạ của $\mathbb{Z}/6$, và chứng minh rằng $\mathbb{Q}/\mathbb{Z}$, với $1 \mapsto 1/6$, không phải là một bao nội xạ.
3. Cho $M \subseteq E$ với $E$ nội xạ. Dùng bổ đề Zorn để chứng minh rằng $E$ chứa một bao nội xạ của $M$. Gợi ý: lấy $K \supseteq M$ trong $E$ tối đại sao cho $M$ cốt yếu trong $K$, và chứng minh rằng $K$ là một hạng tử trực tiếp của $E$.
:::

::: exercise exr:injf-baer1940 {level=4 source=baer1940}
Baer chứng minh rằng các nhóm abel là hạng tử trực tiếp của mỗi nhóm chứa chúng chính là các nhóm chia được [@baer1940]. Bài tập này tìm cấu trúc của các nhóm đó. Cho $D$ chia được, và cho $T$ là nhóm con xoắn của nó.

1. Chứng minh rằng $T$ chia được, và $D = T \oplus V$ với $V$ là một $\mathbb{Q}$-không gian vectơ.
2. Chứng minh rằng $T = \bigoplus_p T_p$, trong đó $T_p$ là nhóm con gồm các phần tử có cấp là một lũy thừa của $p$, và mỗi $T_p$ chia được.
3. Cho $T_p[p] = \{x \in T_p : px = 0\}$, một không gian vectơ trên $\mathbb{Z}/p$ với một cơ sở $B$. Chứng minh rằng $T_p \cong \bigoplus_{B} \mathbb{Z}(p^\infty)$.
4. Suy ra rằng $D$ là tổng của các bản sao của $\mathbb{Q}$ và của các nhóm Prüfer, và số bản sao của mỗi loại được xác định bởi $D$.
:::

::: exercise exr:injf-lambek1964 {level=4 source=lambek1964}
1. Cho $R$ giao hoán và $N$ là một $R$-môđun. Chứng minh rằng $N$ phẳng khi và chỉ khi $\operatorname{Hom}_R(N, E)$ nội xạ với mọi $R$-môđun nội xạ $E$.
2. Cho $R$ là một vành bất kỳ và $N$ là một $R$-môđun trái. Chứng minh rằng $N$ phẳng khi và chỉ khi $N^+$ là một $R$-môđun phải nội xạ. Đây là định lý Lambek [@lambek1964].
3. Trên $R = \mathbb{Z}/4$, chứng minh rằng $(\mathbb{Z}/2)^+ \cong \mathbb{Z}/2$ không nội xạ, và so sánh với @chk:injf-flat.
:::
