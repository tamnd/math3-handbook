---
title: "Bài tập"
source: content/T5-local-fields/07-ramification-groups/exercises.md
source_hash: "8df17315"
translator: agent
reviewed_by: ""
---

::: exercise exr:lrmg-zeta-five {level=1}
Hãy tìm các nhóm phân nhánh của $\mathbb{Q}_5(\zeta_5)$ trên $\mathbb{Q}_5$ và hàm Herbrand. Hãy làm như vậy với $\mathbb{Q}_p(\zeta_p)$, trong đó $p$ là một số nguyên tố bất kỳ.
:::

::: exercise exr:lrmg-sqrt-three {level=1}
Hãy tìm điểm nhảy của $\mathbb{Q}_3(\sqrt3)$ trên $\mathbb{Q}_3$. Sau đó hãy chứng tỏ rằng $0$ là điểm nhảy của mỗi mở rộng bậc hai phân nhánh của $\mathbb{Q}_p$ với $p$ lẻ.
:::

::: exercise exr:lrmg-phi-nine {level=1}
Hãy tính $\varphi_{L/K}(u)$ với $L = \mathbb{Q}_3(\zeta_9)$, $K = \mathbb{Q}_3$ và $u = 0, 1, 2, 3$. Hãy tính $\psi_{L/K}(v)$ với $v = 1, 2$. Hãy vẽ đồ thị.
:::

::: exercise exr:lrmg-norms-unramified {level=1}
Hãy viết nhóm chuẩn của $\mathbb{Q}_2(\sqrt5)$ dưới dạng hợp của các lớp bình phương. Số $2$ có phải là một chuẩn không? Hãy nêu một phần tử có chuẩn $-1$.
:::

::: exercise exr:lrmg-subgroup-upper {level=2}
Cho $G$ là nhóm Galois của $\mathbb{Q}_3(\zeta_9)$ trên $\mathbb{Q}_3$, và $H$ là nhóm con cấp $3$ của nó. Hãy tìm $H^v$ và $H \cap G^v$ với mọi $v \geq -1$. Hai nhóm này khác nhau với những $v$ nào? Sau đó hãy tìm điểm nhảy của trường con bậc ba của $\mathbb{Q}_3(\zeta_9)$.
:::

::: exercise exr:lrmg-biquadratic {level=2}
1. Hãy tìm các điểm nhảy trên và các điểm nhảy dưới của $\mathbb{Q}_2(\sqrt2, \sqrt3)$ từ các trường con bậc hai của nó.
2. Hãy làm như vậy với $\mathbb{Q}_2(\sqrt2, \sqrt5)$.
3. Cho $L/K$ có nhóm Galois $\mathbb{Z}/2 \times \mathbb{Z}/2$. Xét các điểm nhảy của ba mở rộng bậc hai của $K$ trong $L$. Hãy chứng tỏ rằng hai điểm nhảy lớn nhất trong số đó bằng nhau.
:::

::: exercise exr:lrmg-tame {level=2}
Hãy chứng tỏ rằng $L/K$ phân nhánh hiền khi và chỉ khi $G_1 = 1$. Sau đó hãy chứng tỏ rằng $L^{G_1}$ là một mở rộng phân nhánh hiền của $K$ và chứa mọi mở rộng phân nhánh hiền của $K$ trong $L$.
:::

::: exercise exr:lrmg-artin-schreier {level=2}
Cho $K = \mathbb{F}_p((t))$ và $L = K(y)$ với $y^p - y = t^{-1}$. Theo @prop:kumm-artin-schreier, các tự đẳng cấu của $L/K$ biến $y$ thành $y + a$ với $a \in \mathbb{F}_p$. Hãy chứng tỏ rằng $L/K$ phân nhánh hoàn toàn và có bậc $p$, rằng $\frac1y$ là một phần tử đơn trị hóa, và rằng điểm nhảy là $1$. Sau đó thay $t^{-1}$ bằng $t^{-m}$ với một số $m \geq 1$ nguyên tố cùng nhau với $p$, và chứng tỏ rằng điểm nhảy là $m$.
:::

::: exercise exr:lrmg-a5-s4 {level=2}
1. Hãy chứng tỏ rằng $A_5$ không phải là nhóm Galois của một đa thức nào trên một trường địa phương.
2. Cho $S_4$ là nhóm Galois của một mở rộng của $\mathbb{Q}_p$. Hãy chứng tỏ rằng $p = 2$, và tìm $G_0$ và $G_1$.
3. Hãy chứng tỏ rằng $x^4 + 2x + 2$ có nhóm $S_4$ trên $\mathbb{Q}_2$. Hãy dùng các số $y = x_1x_2 + x_3x_4$ với các nghiệm $x_1, \dots, x_4$. Chúng là các nghiệm của $y^3 - 8y - 4$, và biệt thức của cả hai đa thức là $1616 = 16 \cdot 101$.
:::

::: exercise exr:lrmg-psi-whole {level=2}
Hãy chứng tỏ rằng $\psi_{L/K}(v)$ là số nguyên nếu $v \geq -1$ là số nguyên. Hãy nêu một ví dụ trong đó $u$ là số nguyên mà $\varphi_{L/K}(u)$ không phải là số nguyên. Hãy chứng tỏ rằng $\psi_{L/K}$ là hàm lồi.
:::

::: exercise exr:lrmg-norm-squares {level=2}
Hãy chứng tỏ rằng nhóm chuẩn của một mở rộng bậc hai $L/K$ chứa $K^{\times2}$, và nó chứa $-d$ khi $L = K(\sqrt d)$, nếu đặc số của $K$ khác $2$. Hãy tìm nhóm chuẩn của $\mathbb{Q}_2(i)$. Những số nguyên lẻ nào là tổng của hai bình phương trong $\mathbb{Q}_2$?
:::

::: exercise exr:lrmg-commutator {level=3}
Cho $\sigma \in G_i$ và $\tau \in G_j$ với $i, j \geq 1$. Hãy chứng tỏ rằng $\sigma\tau\sigma^{-1}\tau^{-1} \in G_{i + j}$. Hãy chứng tỏ khẳng định chính xác hơn sau đây, với một phần tử đơn trị hóa cố định:
$$ \theta_{i + j}(\sigma\tau\sigma^{-1}\tau^{-1}) = (j - i)\,\theta_i(\sigma)\theta_j(\tau) . $$
Gợi ý: viết $\sigma(\Pi) = \Pi(1 + a)$ và $\tau(\Pi) = \Pi(1 + b)$, rồi so sánh $\sigma\tau(\Pi)$ với $\tau\sigma(\Pi)$.
:::

::: exercise exr:lrmg-breaks-congruent {level=3}
Cho $k$ có đặc số $p > 0$. Hãy chứng tỏ rằng hai điểm nhảy dưới $i, j \geq 1$ bất kỳ đồng dư với nhau modulo $p$. Hãy kiểm tra điều này với $\mathbb{Q}_p(\zeta_{p^n})$. Gợi ý: lấy $j$ là điểm nhảy lớn nhất, và dùng @exr:lrmg-commutator.
:::

::: exercise exr:lrmg-quaternion {level=3}
Cho $L/K$ là một mở rộng Galois phân nhánh hoàn toàn có nhóm Galois là nhóm quaternion $\{\pm1, \pm i, \pm j, \pm k\}$. Giả sử $G_1 = G$, $G_2 = G_3 = \{\pm1\}$ và $G_4 = 1$.

1. Hãy tính các điểm nhảy trên. Vì sao điều này không mâu thuẫn với @thm:lrmg-hasse-arf?
2. Hãy tìm các điểm nhảy của những trường nằm giữa $K$ và $L$ và là mở rộng Galois của $K$.
3. Hãy chứng tỏ rằng trường thặng dư của $K$ có ít nhất $4$ phần tử.
:::

::: exercise exr:lrmg-norm-tame {level=3}
Cho $L/K$ là một mở rộng cyclic của các trường địa phương, phân nhánh hoàn toàn và phân nhánh hiền, có bậc $e$, và gọi $q$ là số phần tử của $k$. Hãy mô tả chuẩn $U_L \to U_K$ trên từng mức, như trong @lem:lrmg-norm-filtration. Từ đó hãy suy ra rằng $[K^\times : N_{L/K}(L^\times)] = e$.
:::

::: exercise exr:lrmg-hasse-arf {level=4 source=hasse1930}
Cho $L/K$ là một mở rộng Galois có nhóm Galois $G$ là nhóm abel, $p > 0$ là đặc số của $k$, và $m = \lvert G_0/G_1 \rvert$.

1. Cho $t \geq 1$ là một điểm nhảy theo cách đánh số dưới. Hãy chứng tỏ rằng $m$ là ước của $t$. Gợi ý: tính $\theta_t(\sigma\tau\sigma^{-1})$ với $\sigma \in G_0$ và $\tau \in G_t$.
2. Hãy chứng tỏ rằng mọi điểm nhảy trên đều là số nguyên nếu cấp của $G_1$ là một ước của $p^2$.
3. Lập luận này dừng lại ở đâu nếu $G_1$ là nhóm cyclic cấp $p^3$?
:::

::: exercise exr:lrmg-small-degrees {level=2 compute=true}
Hãy tính các điểm nhảy của mọi mở rộng Galois bậc hai và bậc ba của $\mathbb{Q}_2$ và của $\mathbb{Q}_3$. Đối với các mở rộng bậc ba phân nhánh của $\mathbb{Q}_3$, hãy duyệt các đa thức Eisenstein $x^3 + ax^2 + bx + c$ có hệ số từ $0$ đến $26$, và giữ lại những đa thức có biệt thức là một bình phương. Sau đó hãy chứng minh điều bạn quan sát được từ @eq:lrmg-polygon-points.
:::

::: exercise exr:lrmg-lean-inertia {level=1 lean=true}
Trong Mathlib, `A.decompositionSubgroup K` là nhóm các tự đẳng cấu của `L` trên `K` biến vành định giá `A` thành chính nó, và `A.inertiaSubgroup K` là nhóm quán tính trong nhóm đó. Hãy chứng minh rằng nhóm quán tính là một nhóm con chuẩn tắc.

```lean
import Mathlib.RingTheory.Valuation.RamificationGroup

example (K : Type*) {L : Type*} [Field K] [Field L] [Algebra K L]
    (A : ValuationSubring L) : (A.inertiaSubgroup K).Normal := by
  sorry
```

Đối với các nhóm bậc cao hơn, hãy chứng minh bước chính: nếu $g$ tầm thường modulo một iđêan $I$ mà nhóm biến thành chính nó, thì mỗi phần tử liên hợp của $g$ cũng vậy.

```lean
import Mathlib.RingTheory.Valuation.RamificationGroup

example {G R : Type*} [Group G] [CommRing R] [MulSemiringAction G R] (I : Ideal R)
    (hI : ∀ g : G, ∀ x ∈ I, g • x ∈ I) (g h : G) (hg : ∀ x : R, g • x - x ∈ I) (x : R) :
    (h * g * h⁻¹) • x - x ∈ I := by
  sorry
```
:::

::: lean exr:lrmg-lean-inertia
:::

## Thảo luận

- Hai mở rộng có thể có cùng nhóm Galois, cùng $e$ và cùng $f$ mà các điểm nhảy vẫn khác nhau. Một điểm nhảy cho bạn biết điều gì về số học của một trường mà nhóm Galois không cho biết?
- Cách đánh số dưới phù hợp với nhóm con, cách đánh số trên phù hợp với nhóm thương. Có cách đánh số nào phù hợp với cả hai không? Hãy thử tìm một lý do với $\mathbb{Q}_2(\zeta_8)$.
- Dạy lại: dùng bốn nghiệm của $x^4 + 1$ trong @fig:lrmg-opening, hãy giải thích cho một người bạn hiểu thế nào là một tự đẳng cấu gần phép đồng nhất hơn một tự đẳng cấu khác.
- Dự án: hãy chọn năm đa thức Eisenstein bậc $4$ trên $\mathbb{Q}_2$. Hãy vẽ các đa giác phân nhánh của chúng bằng một chương trình. Những đa thức nào trong số đó có thể ứng với một mở rộng Galois?
