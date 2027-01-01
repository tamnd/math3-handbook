---
title: "Bài tập"
source: content/T6-class-field-theory/01-tate-cohomology/exercises.md
source_hash: "44578fbb"
translator: agent
reviewed_by: ""
---

::: exercise exr:tcoh-trivial-module {level=1}
Cho $G$ có cấp $n$, và cho $A$ là một nhóm abel với tác động tầm thường. Chỉ ra rằng $\widehat{H}^0(G, A) = A/nA$ và $\widehat{H}^{-1}(G, A) = A[n] = \{a : na = 0\}$.
:::

::: exercise exr:tcoh-complex-norm {level=1}
Cho $G = \{1, \tau\}$ tác động lên nhóm cộng $\mathbb{C}$ bằng phép liên hợp phức. Ở đây $N_G$ là vết $z \mapsto z + \bar z$. Tìm $\widehat{H}^0(G, \mathbb{C})$ và $\widehat{H}^{-1}(G, \mathbb{C})$ trực tiếp từ @def:tcoh-tate-low, và so sánh với @cor:tcoh-additive.
:::

::: exercise exr:tcoh-rationals {level=2}
Chỉ ra rằng $\widehat{H}^q(G, \mathbb{Q}) = 0$ với mọi $q$, trong đó $\mathbb{Q}$ có tác động tầm thường. Sau đó chỉ ra rằng $\widehat{H}^q(G, \mathbb{Q}/\mathbb{Z}) \cong \widehat{H}^{q+1}(G, \mathbb{Z})$, và suy ra $H^2(G, \mathbb{Z}) \cong \operatorname{Hom}(G, \mathbb{Q}/\mathbb{Z})$.
:::

::: exercise exr:tcoh-minus-two {level=2}
Tìm $\widehat{H}^{-2}(G, \mathbb{Z})$ với $G = S_3$ và với $G = Q_8$, và so sánh với bảng của @sec:tcoh-computing.
:::

::: exercise exr:tcoh-f16 {level=2 compute=true}
Cho $\mathbb{F}_{16} = \mathbb{F}_2[a]$ với $a^4 = a + 1$. Viết một chương trình liệt kê các $\theta \in \mathbb{F}_{16}$ cho một cơ sở chuẩn tắc trên $\mathbb{F}_2$. Kiểm tra rằng có $8$ phần tử như vậy, và kiểm tra bằng tay rằng $\theta = a^3$ là một trong số đó.
:::

::: exercise exr:tcoh-permutation {level=2}
Cho $G$ là nhóm cyclic và $H$ là một nhóm con. Chỉ ra rằng $\mathbb{Z}[G/H] \cong \operatorname{Coind}_H^G \mathbb{Z}$, và suy ra $h(\mathbb{Z}[G/H]) = \lvert H \rvert$.
:::

::: exercise exr:tcoh-abelian-transfer {level=2}
Cho $G$ là nhóm abel và $H$ là một nhóm con. Chỉ ra bằng @eq:tcoh-transfer rằng $\operatorname{Ver}(g) = g^{[G : H]}$.
:::

::: exercise exr:tcoh-odd-degrees {level=3}
Cho $G$ là nhóm cyclic. Chỉ ra rằng $\widehat{H}^q(G, \mathbb{Z}) = 0$ với mọi $q$ lẻ. Chỉ ra rằng $\widehat{H}^{-3}((\mathbb{Z}/2)^2, \mathbb{Z}) \neq 0$ bằng chương trình của @sec:tcoh-computing, và suy ra rằng các nhóm $\widehat{H}^q((\mathbb{Z}/2)^2, \mathbb{Z})$ không có chu kỳ $2$.
:::

::: exercise exr:tcoh-c2-periodic {level=3}
Cho $G$ có cấp $2$. Chỉ ra rằng $I_G \otimes I_G \cong \mathbb{Z}$ với tác động tầm thường, và từ @prop:tcoh-shift suy ra $\widehat{H}^q(G, M) \cong \widehat{H}^{q+2}(G, M)$ với mọi $M$, không dùng giải thức tuần hoàn.
:::

::: exercise exr:tcoh-lattice {level=3}
Cho $G$ là nhóm cyclic có cấp nguyên tố $p$, và cho $M$ là một dàn với $M_{\mathbb{R}} \cong \mathbb{R}^a \oplus \mathbb{R}[G]^b$, trong đó $\mathbb{R}$ có tác động tầm thường. Chỉ ra rằng $h(M) = p^a$. Với $p = 2$, chỉ ra rằng mọi dàn $M$ có $h(M) = 2^{a - b}$, trong đó $a$ và $b$ là số chiều của các không gian riêng của $\sigma$ ứng với $1$ và $-1$ trên $M_{\mathbb{R}}$.
:::

::: exercise exr:tcoh-divisible {level=2}
Cho $M$ là một $G$-môđun, trên đó phép nhân với $\lvert G \rvert$ là song ánh. Chỉ ra rằng $M$ là tầm thường về đối đồng điều.
:::

::: exercise exr:tcoh-inf-res-fails {level=3}
Cho $G = \mathbb{Z}/4$, $H = 2\mathbb{Z}/4$ và $M = \mathbb{Z}/2$ với tác động tầm thường. Chỉ ra rằng $H^1(H, M) \neq 0$, và rằng $\operatorname{inf}\colon H^2(G/H, M) \to H^2(G, M)$ bằng $0$ trong khi $H^2(G/H, M) \neq 0$. Vậy @eq:tcoh-inf-res không khớp với $q = 2$.
:::

::: exercise exr:tcoh-klein {level=3}
Cho $G = (\mathbb{Z}/2)^2$. Chỉ ra rằng $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/4$, $\widehat{H}^{-1}(G, \mathbb{Z}) = 0$, và với $k \geq 1$
$$ \widehat{H}^{2k}(G, \mathbb{Z}) \cong \widehat{H}^{-2k}(G, \mathbb{Z}) \cong (\mathbb{Z}/2)^{k+1} , \qquad \widehat{H}^{2k+1}(G, \mathbb{Z}) \cong \widehat{H}^{-2k-1}(G, \mathbb{Z}) \cong (\mathbb{Z}/2)^{k} . $$
Gợi ý: lấy tích tensor của các giải thức tuần hoàn của hai nhân tử.
:::

::: exercise exr:tcoh-period-four {level=3}
Cho $G$ là một nhóm hữu hạn có một dãy khớp $0 \to \mathbb{Z} \to F_3 \to F_2 \to F_1 \to F_0 \to \mathbb{Z} \to 0$ các $G$-môđun tự do hữu hạn sinh. Chỉ ra rằng $\widehat{H}^q(G, M) \cong \widehat{H}^{q+4}(G, M)$ với mọi $q$ và mọi $M$. Suy ra rằng $\widehat{H}^q(G, \mathbb{Z})$ là $\mathbb{Z}/\lvert G \rvert$, $0$, $G^{\mathrm{ab}}$, $0$ với $q \equiv 0, 1, 2, 3$ theo môđun $4$, và so sánh với hàng của $Q_8$ trong @sec:tcoh-computing.
:::

::: exercise exr:tcoh-real-quadratic-units {level=2 compute=true}
Cho $d > 1$ là số không có ước chính phương, $E$ là nhóm các phần tử khả nghịch của vành các số nguyên của $\mathbb{Q}(\sqrt d)$, và $\varepsilon$ là phần tử khả nghịch cơ bản của nó. Chỉ ra rằng $h(E) = 1/2$, rằng $\widehat{H}^0(G, E) = 0$ khi $N(\varepsilon) = -1$, và rằng $\widehat{H}^0(G, E) \cong \mathbb{Z}/2$ khi $N(\varepsilon) = 1$. Viết một chương trình tìm $\varepsilon$ với $d < 50$ và liệt kê $\lvert \widehat{H}^0 \rvert$ và $\lvert \widehat{H}^1 \rvert$.
:::

::: exercise exr:tcoh-lean {level=2 lean=true}
Trong Mathlib, `Representation.norm ρ` là tổng của các ánh xạ `ρ g` trên một nhóm hữu hạn. Chứng minh rằng chuẩn của biểu diễn tầm thường trên `ℤ` là phép nhân với `|G|`.

```lean
import Mathlib.RepresentationTheory.Basic

example (G : Type) [Group G] [Fintype G] (m : ℤ) :
    (Representation.trivial ℤ G ℤ).norm m = Fintype.card G * m := by
  sorry
```
:::

## Cùng trao đổi

- Phép dịch chuyển số chiều chứng minh một mệnh đề ở mọi bậc từ bậc $0$. Những kết quả nào của chương này dùng nó?
- *Dạy lại.* Giải thích cho một người bạn, với @fig:tcoh-complete, vì sao chuẩn nằm giữa đồng điều và đối đồng điều.
- Dự án: mở rộng chương trình của @sec:tcoh-computing đến các bậc $\pm 4$ cho các nhóm có cấp không quá $6$, và kiểm tra tính tuần hoàn của $S_3$ ở các bậc mà bạn đạt tới.
