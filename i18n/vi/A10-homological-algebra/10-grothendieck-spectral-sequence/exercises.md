---
title: "Bài tập"
source: content/A10-homological-algebra/10-grothendieck-spectral-sequence/exercises.md
source_hash: "1f702bd7"
translator: agent
reviewed_by: ""
---

::: exercise exr:grss-four {level=1}
Cho $G = N \times Q$ với $N = Q = C_2$, và $A = \mathbb{Z}$.

1. Viết ra các nhóm $E_2^{p,q}$ của @eq:grss-lhs với $p + q \leq 4$.
2. Tích các cấp của chúng trên $p + q = n$ là $\lvert H^n(G, \mathbb{Z}) \rvert$ với $1 \leq n \leq 4$, nếu mọi vi phân bằng $0$. Kiểm tra bằng định lý Künneth với $n = 2$ và $n = 3$ rằng điều này đúng.
:::

::: exercise exr:grss-inflation {level=1}
Chứng minh bằng các đồng cấu chéo, không dùng dãy phổ, rằng $\operatorname{inf}\colon H^1(Q, A^N) \to H^1(G, A)$ là đơn ánh và ảnh của nó là hạt nhân của ánh xạ hạn chế đến $H^1(N, A)$.
:::

::: exercise exr:grss-hopf-cyclic {level=1}
Tính $H_2(C_n, \mathbb{Z})$ từ @thm:grss-hopf với một nhóm tự do hạng $1$. Sau đó làm như vậy cho $\mathbb{Z}$ với một nhóm tự do $F$ trên $x$ và $y$ và $R$ được sinh bởi $y$ như một nhóm con chuẩn tắc.
:::

::: exercise exr:grss-two-sets {level=1}
Cho $\mathcal{U}$ gồm hai tập mở $U$ và $V$, và cho $\mathcal{F}$ là một bó trên $X = U \cup V$. Viết ra phức Čech, trang thứ hai của @eq:grss-cech-spectral, và các dãy khớp ngắn suy ra từ đó. So sánh với @eq:drvf-mayer-vietoris.
:::

::: exercise exr:grss-twenty {level=2}
Cho $G$ là nhóm các ánh xạ $x \mapsto ax + b$ của $\mathbb{F}_5$ với $a \in \mathbb{F}_5^\times$ và $b \in \mathbb{F}_5$. Tìm $H^n(G, \mathbb{Z})$ với $1 \leq n \leq 8$. Chu kỳ là bao nhiêu?
:::

::: exercise exr:grss-coprime {level=2}
Chứng minh @prop:grss-coprime.
:::

::: exercise exr:grss-free-factor {level=2}
Cho $G = H \times \mathbb{Z}$, và cho $A$ là một $G$-môđun mà trên đó nhân tử $\mathbb{Z}$ tác động như ánh xạ đồng nhất.

1. Chỉ ra rằng $0 \to H^n(H, A) \to H^n(G, A) \to H^{n-1}(H, A) \to 0$ là một dãy khớp chẻ ra.
2. Tìm $H^n(\mathbb{Z}^r, \mathbb{Z})$ với mọi $n$ và $r$.
:::

::: exercise exr:grss-leray-cover {level=2}
1. Chứng minh @cor:grss-leray-cover.
2. Chỉ giả sử rằng $H^q(U_{i_0 \dots i_p}, \mathcal{F}) = 0$ với $0 < q < m$. Ở những bậc nào đối đồng điều Čech và đối đồng điều của bó vẫn trùng nhau?
:::

::: exercise exr:grss-rank-three {level=2}
Chỉ ra bằng @thm:grss-hopf rằng $H_2(\mathbb{Z}^3, \mathbb{Z}) \cong \mathbb{Z}^3$. Vì sao chứng minh này cho $H_2(\mathbb{Z}^r, \mathbb{Z}) \cong \mathbb{Z}^{r(r-1)/2}$?
:::

::: exercise exr:grss-finite-fibers {level=2}
Cho $X$ là một không gian Hausdorff, và cho $f\colon X \to Y$ là một ánh xạ liên tục gửi các tập đóng đến các tập đóng và có các thớ hữu hạn. Chỉ ra rằng $R^qf_\ast\mathcal{F} = 0$ với $q > 0$ và mọi bó $\mathcal{F}$ các nhóm abel, do đó $H^n(Y, f_\ast\mathcal{F}) \cong H^n(X, \mathcal{F})$. Dùng @prop:drvf-locally-zero.
:::

::: exercise exr:grss-transgression {level=3}
Chứng minh @prop:grss-transgression theo các bước sau. Cho $A \to I$ là một đơn cấu vào một $G$-môđun nội xạ. Chọn một lát cắt $u\colon Q \to G$ với $u(1) = 1$, và cho $f(x, y) = u(x)u(y)u(xy)^{-1} \in N$. Cho $\varphi \in \operatorname{Hom}_Q(N, A)$.

1. Chỉ ra rằng có $i \in I$ với $ni - i = \varphi(n)$ với mọi $n \in N$, và $u(x)i - i \in I^N$ với mọi $x \in Q$.
2. Chỉ ra rằng cấu xạ nối thứ nhất trong @prop:grss-edges gửi $\varphi$ đến lớp đối của lớp của $x \mapsto u(x)i - i$ modulo $A$ trong $H^1(Q, I^N/A)$. Dấu này đến từ việc đồng nhất $H^1(N, A)$ với một thương của $(I/A)^N$.
3. Tính cấu xạ nối thứ hai, và tìm ra $-\varphi(f(x, y))$.
:::

::: exercise exr:grss-dihedral-eight {level=3}
Cho $G = D_4$ và $N = \{1, r^2, s, sr^2\}$, trong đó $r$ có cấp $4$ và $s$ là một phép phản xạ. Dùng hệ số trong $\mathbb{F}_2$ và các tích của dãy phổ. Nhắc lại rằng $H^\ast(N, \mathbb{F}_2) = \mathbb{F}_2[a, b]$, với $a$ và $b$ có bậc $1$. Chọn chúng sao cho $a(s) = b(sr^2) = 1$ và $a(sr^2) = b(s) = 0$.

1. Chỉ ra rằng $Q = C_2$ đổi chỗ $a$ và $b$. Tìm số chiều của mọi $E_2^{p,q}$, và chỉ ra rằng chúng có tổng $n + 1$ trên $p + q = n$.
2. Cho $D_8$ là nhóm nhị diện cấp $16$. Khi đó thương của $D_8$ theo tâm của nó là $D_4$. Chỉ ra rằng lớp $e \in H^2(D_4, \mathbb{F}_2)$ của mở rộng này có hạn chế về $N$ là $ab$.
3. Chỉ ra rằng $a^ib^j + a^jb^i$ là hạn chế của một lớp trong $H^\ast(D_4, \mathbb{F}_2)$. Kết luận rằng mọi vi phân bằng $0$, và $\dim H^n(D_4, \mathbb{F}_2) = n + 1$.
:::

::: exercise exr:grss-brauer-maps {level=3}
Cho $k \subseteq L \subseteq M$, $G$, $N$ và $Q$ như trong @prop:grss-brauer. Cho $f$ là một đối chu trình chuẩn hóa của $G$ với giá trị trong $M^\times$, và cho $A_f = \bigoplus_{\sigma \in G} Mu_\sigma$ là tích chéo của nó.

1. Chỉ ra rằng tâm hóa tử $C$ của $L$ trong $A_f$ là $\bigoplus_{\sigma \in N} Mu_\sigma$. Đây là tích chéo của hạn chế của $f$ về $N$.
2. Xem chứng minh của @thm:csa-double-centralizer cho đại số con $L$, và kết luận rằng $A_f \otimes_k L \cong M_m(C)$ như các đại số trên $L$, với $m = [L : k]$. Điều này nói gì về ánh xạ hạn chế $H^2(G, M^\times) \to H^2(N, M^\times)$?
3. Cho $H^3(G, M^\times) = 0$. Mô tả $H^3(Q, L^\times)$ theo các nhóm Brauer.
:::

::: exercise exr:grss-cech-h1 {level=3}
Chứng minh @prop:grss-cech-h1. Trước hết định nghĩa một ánh xạ $\check{H}^1(\mathcal{U}, \mathcal{F}) \to \check{H}^1(\mathcal{V}, \mathcal{F})$ cho một phủ $\mathcal{V}$ mịn hơn $\mathcal{U}$, và chỉ ra rằng nó là đơn ánh và không phụ thuộc vào các cách chọn.
:::

::: exercise exr:grss-evens {level=4 source=evens1961}
Evens chứng minh rằng $H^\ast(G, \mathbb{F}_\ell)$ là một vành hữu hạn sinh với mọi nhóm hữu hạn $G$ và mọi số nguyên tố $\ell$.

1. Cho $P$ là một nhóm con Sylow của $G$ ứng với $\ell$. Giả sử $H^\ast(P, \mathbb{F}_\ell)$ là một môđun hữu hạn sinh trên một vành phân bậc hữu hạn sinh $R \subseteq H^\ast(G, \mathbb{F}_\ell)$ gồm các phần tử bậc chẵn. Chỉ ra bằng @thm:grco-cor-res rằng $H^\ast(G, \mathbb{F}_\ell)$ là hữu hạn sinh.
2. Cho $P$ có nhóm con $N = C_\ell$ nằm trong tâm, và cho $H^\ast(P/N, \mathbb{F}_\ell)$ là hữu hạn sinh. Giả sử một lớp $\zeta \in H^{2m}(P, \mathbb{F}_\ell)$ nào đó với $m > 0$ có hạn chế về $N$ là $t^m$, trong đó $t$ sinh ra $H^2(N, \mathbb{F}_\ell)$. Chỉ ra rằng mỗi trang $E_r$ là một môđun hữu hạn sinh trên $H^\ast(P/N, \mathbb{F}_\ell)[\zeta]$, rằng $E_r = E_\infty$ với một $r$ nào đó, và rằng $H^\ast(P, \mathbb{F}_\ell)$ là hữu hạn sinh.
3. Dự án. Đọc trong bài báo của Evens cách tìm ra lớp $\zeta$, và cách áp dụng Phần 1.
:::

::: exercise exr:grss-totaro {level=4 source=totaro1996}
Cho $G$ là tích nửa trực tiếp của một nhóm con chuẩn tắc abel $N$ và một nhóm $Q$, và cho $A$ là một $Q$-môđun.

1. Chỉ ra rằng không vi phân khác không nào của @eq:grss-lhs đi đến hàng $q = 0$.
2. Cho $H^q(N, A) = 0$ với $q \geq 3$. Những vi phân nào có thể khác không?
3. Dự án. Totaro chỉ ra rằng các vi phân của các mở rộng chẻ ra với $N$ abel có thể khác không với hệ số trong $\mathbb{F}_\ell$. Đọc bài báo của ông. Giải thích vì sao đối đồng điều của một tích bện (wreath product) không có vi phân nào, và vì sao các phép toán Steenrod là một vật cản trong những trường hợp khác.
:::

::: exercise exr:grss-compute-six {level=2 compute=true}
Tính $H^n(S_3, \mathbb{Z})$ với $n \leq 3$ và $\dim H^n(S_3, \mathbb{F}_\ell)$ với $n \leq 4$ và $\ell = 2, 3$ bằng phức bar, chẳng hạn với `examples/A10/grco`. Ma trận của vi phân cuối cùng lớn bao nhiêu? So sánh với @ex:grss-opening, và tìm $H^4(S_3, \mathbb{Z})$ từ các số chiều.
:::

::: exercise exr:grss-lean-restriction {level=2 lean=true}
Mathlib có ba số hạng đầu của dãy nâng và hạn chế dưới dạng phức ngắn `H1InfRes`. Chứng minh rằng ánh xạ hạn chế về một nhóm con chuẩn tắc là đơn ánh trên $H^1$ nếu nhóm thứ nhất bằng $0$.

```lean
import Mathlib

open CategoryTheory Limits groupCohomology

universe u

example {k G : Type u} [CommRing k] [Group G] (A : Rep k G)
    (S : Subgroup G) [S.Normal]
    (h : IsZero (H1InfRes A S).X₁) : Mono (H1InfRes A S).g := by
  sorry
```
:::

::: lean exr:grss-lean-restriction
:::
