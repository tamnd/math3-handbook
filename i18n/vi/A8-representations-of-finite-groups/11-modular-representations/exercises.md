---
title: "Bài tập"
source: content/A8-representations-of-finite-groups/11-modular-representations/exercises.md
source_hash: "ef807b55"
translator: agent
reviewed_by: ""
---

::: exercise exr:modr-s3-simples {level=1}
Hãy chứng tỏ rằng môđun tầm thường và $V_0$ là các $\mathbb{F}_2[S_3]$-môđun đơn duy nhất. Hãy dùng $\dim J = 1$ từ @sec:modr-indecomposable.
:::

::: exercise exr:modr-a4-regular {level=1}
Hãy chứng tỏ rằng $A_4$ có $3$ lớp phần tử $2$-chính quy và $2$ lớp phần tử $3$-chính quy. Có bao nhiêu $\overline{\mathbb{F}}_3[A_4]$-môđun đơn?
:::

::: exercise exr:modr-c3-radical {level=1}
Cho $G = \langle g \rangle \cong C_3$. Hãy chứng tỏ rằng $J(\mathbb{F}_3[G])$ có cơ sở $g - 1$, $(g - 1)^2$.
:::

::: exercise exr:modr-c7 {level=1}
Hãy tìm các đặc trưng Brauer tại $g$ của ba $\mathbb{F}_2[C_7]$-môđun đơn, với $F$ như trong @sec:modr-brauer.
:::

::: exercise exr:modr-cyclic-snf {level=2}
Hãy chứng minh phần 2 của @prop:modr-cyclic-p mà không dùng dạng Jordan. Hãy dùng @thm:snf-elementary cho môđun trên $k[x]$.
:::

::: exercise exr:modr-p-group-count {level=2}
Hãy chứng minh phần 1 của @prop:modr-p-group bằng cách đếm. Cho $G$ là một $p$-nhóm tác động trên một $\mathbb{F}_p$-không gian hữu hạn $V \ne 0$. Hãy chứng tỏ rằng số vectơ cố định chia hết cho $p$. Sau đó xét $k$ bất kỳ có đặc số $p$.
:::

::: exercise exr:modr-s3-reduction {level=2}
Cho $\rho$ là biểu diễn của $S_3$ trên dàn $L$ các vectơ có tổng $0$ trong $\mathbb{Z}^3$. Hãy tìm một dãy hợp thành của $L/3L$ trên $\mathbb{F}_3$, và từ đó kiểm tra hàng của $\chi_2$ trong $D_{S_3, 3}$. Hãy làm tương tự cho $L/2L$ trên $\mathbb{F}_2$.
:::

::: exercise exr:modr-coprime-brauer {level=2}
Cho $p \nmid |G|$. Hãy dùng @cor:modr-coprime để chứng tỏ rằng mỗi đặc trưng Brauer $\varphi_j$ là một đặc trưng bất khả quy, và rằng $\varphi_V$ xác định $k[G]$-môđun $V$ sai khác đẳng cấu.
:::

::: exercise exr:modr-cyclic-cartan {level=2}
Cho $G = C_p \times C_m$ với $p \nmid m$, và cho $k \supseteq F$ là đóng đại số. Hãy tìm $l$, các môđun đơn, $D$ và $C$.
:::

::: exercise exr:modr-klein {level=2}
Cho $k = \mathbb{F}_2$, $G = \langle a, b \rangle \cong C_2 \times C_2$, và $n \ge 1$. Trên $V = k^n \oplus k^n$, cho $a$ tác động bởi $(u, w) \mapsto (u, w + u)$ và $b$ bởi $(u, w) \mapsto (u, w + Nu)$, với $N = J_n(0)$. Hãy chứng tỏ rằng đây là một môđun, và rằng mỗi tự đồng cấu có dạng $(u, w) \mapsto (Tu, Tw + Su)$ với $T$ là một đa thức theo $N$. Hãy suy ra rằng $V$ không phân tích được.
:::

::: exercise exr:modr-abelian-count {level=3}
Hãy chứng minh trực tiếp @thm:modr-number-simples cho $G$ abel. Hãy viết $G = P \times H$ với $P$ là một $p$-nhóm và $p \nmid |H|$, và dùng @prop:modr-p-group.
:::

::: exercise exr:modr-defect-column {level=3}
Trong @thm:modr-defect-zero, cho $S = \bar\chi$. Hãy chứng tỏ rằng cột của $S$ trong $D$ có đúng một phần tử khác không, là một số $1$ ở hàng của $\chi$, và rằng $P_S = S$. Hãy kiểm tra rằng điều này phù hợp với @thm:modr-cdc. Sau đó hãy kiểm tra rằng $\chi_2$ của $S_3$ triệt tiêu trên các phần tử có cấp chẵn.
:::

::: exercise exr:modr-a4-cartan {level=3}
Hãy tìm $D$ và $C$ cho $A_4$ tại $p = 2$, trên $k \supseteq \mathbb{F}_4$. Hãy tìm các môđun không phân tích được chính.
:::

::: exercise exr:modr-cauchy-binet {level=3}
Hãy dùng công thức Cauchy-Binet để viết $\det D^{\mathsf T}D$ thành một tổng các bình phương của các định thức con của $D$. Hãy tìm $\det C = 8$ cho $S_4$ tại $p = 2$ và $\det C = 3$ cho $S_3$ tại $p = 3$ theo cách này.
:::

::: exercise exr:modr-reciprocity {level=4 source=serre1977}
Hãy chứng minh @thm:modr-cdc theo ba bước.

1. Hãy chứng tỏ rằng $\dim_k \operatorname{Hom}_{k[G]}(P_j, M)$ là số lần $S_j$ là một nhân tử hợp thành của $M$.
2. Hãy thừa nhận [@serre1977, Part III] rằng $P_j$ nâng lên được thành một biểu diễn có đặc trưng $\Phi_j$ sao cho $\langle \Phi_j, \chi \rangle = \dim_k \operatorname{Hom}_{k[G]}(P_j, \bar\chi)$ với mỗi $\chi$. Hãy chứng tỏ rằng $\Phi_j = \sum_\chi d_{\chi j}\chi$.
3. Hãy so sánh các đặc trưng Brauer trên các lớp $p$-chính quy.
:::

::: exercise exr:modr-brauer-nesbitt {level=4 source=brauernesbitt1941}
Hãy chứng minh @thm:modr-brauer-nesbitt theo ba bước.

1. Hãy chứng tỏ rằng $\operatorname{tr}_S(g) = \operatorname{tr}_S(g_{p'})$ với mỗi $g$ và mỗi môđun $S$.
2. Cho $c_j \in R$ với $\sum_j c_j\varphi_j = 0$. Hãy chứng tỏ rằng $\theta(c_j) = 0$ với mọi $j$.
3. Hãy dùng sự kiện mọi phần tử khác không của $R$ có dạng $u\pi^e$ với $u$ khả nghịch và một $\pi$ cố định, vì $R$ là một vành định giá rời rạc [@serre1977, Part III], để kết thúc chứng minh.
:::

::: exercise exr:modr-specht {level=3 compute=true}
Với gói `examples/A8/modular`, hãy rút gọn các môđun Specht của $S_4$ và $S_5$ modulo $2$ và $3$. Gói dựng sẵn các môđun này; Chương 9 của tập này dựng chúng bằng tay. Hãy tìm các nhân tử hợp thành, $D$, $C$ và $\det C$.
:::

::: exercise exr:modr-frobenius-lean {level=2 lean=true}
Mathlib chứng minh $(x + y)^p = x^p + y^p$ trong đặc số $p$ dưới tên `add_pow_char`, và $p = 0$ trong $\mathbb{Z}/p$ dưới tên `ZMod.natCast_self`. Hãy điền các chứng minh.

```lean
import Mathlib.Algebra.CharP.Lemmas
import Mathlib.Data.ZMod.Basic

example {R : Type*} [CommRing R] (p : ℕ) [Fact p.Prime] [CharP R p] (x y : R) :
    (x + y) ^ p = x ^ p + y ^ p := by
  sorry

example (p : ℕ) [Fact p.Prime] (x y : ZMod p) : (x + y) ^ p = x ^ p + y ^ p := by
  sorry

example (p : ℕ) : (p : ZMod p) = 0 := by
  sorry
```
:::

::: lean exr:modr-frobenius-lean
:::
