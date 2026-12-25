---
title: "Bài tập"
source: content/A10-homological-algebra/06-group-cohomology/exercises.md
source_hash: "296e7e46"
translator: agent
reviewed_by: ""
---

::: exercise exr:grco-order-five {level=1}
Tìm $H^n(C_5, \mathbb{Z})$, $H_n(C_5, \mathbb{Z})$ và $H^n(C_5, \mathbb{Q})$ với $n \leq 4$.
:::

::: exercise exr:grco-degree-one {level=1}
Cho $\mathbb{Z}$ là $G$-môđun tầm thường. Chỉ ra rằng $H^1(G, \mathbb{Z}) = 0$ với một nhóm hữu hạn $G$. Tìm một nhóm vô hạn có $H^1(G, \mathbb{Z}) = 0$.
:::

::: exercise exr:grco-permutation {level=1}
Cho $G$ tác động lên một tập $X$, và cho $\mathbb{Z}[X]$ là nhóm abel tự do trên $X$ với tác động này. Tìm $\mathbb{Z}[X]_G$ và $\mathbb{Z}[X]^G$ theo các quỹ đạo.
:::

::: exercise exr:grco-one-value {level=1}
Cho $f\colon C_n \to A$ là một đồng cấu chéo, và cho $s$ là một phần tử sinh với $f(s) = a$.

1. Biểu diễn $f(s^k)$ theo $a$ với $k \geq 1$, và chỉ ra rằng $Na = 0$.
2. Ngược lại, cho $Na = 0$. Chỉ ra rằng có một đồng cấu chéo với $f(s) = a$.
:::

::: exercise exr:grco-four-group {level=2}
Cho $V = C_2 \times C_2$, và cho $\mathbb{F}_2$ là $V$-môđun tầm thường. Với một đối chu trình chuẩn hóa $f$, đặt $q(v) = f(v, v)$.

1. Chỉ ra rằng $q$ chỉ phụ thuộc vào lớp của $f$, và $q(v)$ là bình phương của mỗi phần tử nâng của $v$ trong mở rộng của $f$.
2. Chỉ ra rằng một lớp có $q = 0$ thì bằng $0$, và $q$ có thể là mỗi hàm trên $V$ có $q(0) = 0$. Vậy $H^2(V, \mathbb{F}_2)$ có tám phần tử.
3. Gọi tên nhóm cấp $8$ cho mỗi lớp.
:::

::: exercise exr:grco-automorphisms {level=2}
Cho $E$ là một mở rộng của $A$ bởi $G$ với phép chiếu $\pi$, trong đó $A$ là một $G$-môđun.

1. Cho $f\colon G \to A$ là một đồng cấu chéo. Chỉ ra rằng $\alpha_f(x) = f(\pi(x))x$ là một tự đẳng cấu của $E$ và là ánh xạ đồng nhất trên $A$ và trên $G$, và mọi tự đẳng cấu như vậy đều có dạng này.
2. Những $\alpha_f$ nào là phép liên hợp bởi một phần tử của $A$?
3. Tìm một tự đẳng cấu của $D_4$ cố định mọi phép quay và không phải là phép liên hợp bởi một phép quay.
:::

::: exercise exr:grco-finite {level=2}
Cho $G$ hữu hạn, và cho $A$ là một $G$-môđun hữu hạn sinh như một nhóm abel. Chỉ ra rằng $H^n(G, A)$ hữu hạn với mọi $n \geq 1$.
:::

::: exercise exr:grco-inner {level=2}
Cho $g \in G$ và cho $A$ là một $G$-môđun.

1. Với một đối xích $f \in C^n(G, A)$, đặt $(f^g)(x_1, \dots, x_n) = g^{-1}f(gx_1g^{-1}, \dots, gx_ng^{-1})$. Chỉ ra rằng $f \mapsto f^g$ cảm sinh ánh xạ đồng nhất trên $H^n(G, A)$. (Gợi ý: trên $F_n$, đây là $c \mapsto cg^{-1}$, phép nhân mỗi thành phần từ bên phải.)
2. Cho $g$ nằm trong tâm của $G$, và cho $g$ tác động lên $A$ như phép nhân với một số nguyên $m$. Chỉ ra rằng $(m - 1)H^n(G, A) = 0$ với mọi $n$.
3. Chỉ ra rằng $H^n(\mathrm{GL}_2(\mathbb{F}_3), \mathbb{F}_3^2) = 0$ với mọi $n$.
:::

::: exercise exr:grco-normalized {level=2}
Cho $D_n \subseteq F_n$ sinh bởi các bộ $(g_0, \dots, g_n)$ có $g_i = g_{i+1}$ với một $i$ nào đó.

1. Chỉ ra rằng $D$ là một phức con, và $F/D \to \mathbb{Z}$ là một giải thức tự do.
2. Suy ra rằng các đối xích chuẩn hóa tính $H^n(G, A)$.
:::

::: exercise exr:grco-rational {level=2}
Cho $G$ hữu hạn, với tác động tầm thường lên $\mathbb{Q}$ và $\mathbb{Q}/\mathbb{Z}$.

1. Chỉ ra rằng $H^n(G, \mathbb{Q}) = 0$ và $H^n(G, \mathbb{Q}/\mathbb{Z}) \cong H^{n+1}(G, \mathbb{Z})$ với $n \geq 1$.
2. Chỉ ra rằng $H^2(G, \mathbb{Z})$ có cùng số phần tử với $G^{\mathrm{ab}}$. Tìm $H^2(S_3, \mathbb{Z})$.
:::

::: exercise exr:grco-coprime {level=3}
Cho $E$ là một nhóm hữu hạn có một nhóm con chuẩn tắc $N$ mà cấp và chỉ số nguyên tố cùng nhau. Dùng trường hợp abel, @thm:grco-schur-zassenhaus, và quy nạp theo $\lvert E \rvert$.

1. Giả sử một nhóm con Sylow $P$ của $N$ không chuẩn tắc trong $E$. Dùng $E = N \cdot N_E(P)$ (@prop:syl-frattini) để tìm một phần bù của $N$.
2. Giả sử mọi nhóm con Sylow của $N$ đều chuẩn tắc trong $E$. Dùng tâm của một trong số chúng để tìm một phần bù.
3. Cho $N$ giải được. Chỉ ra rằng mọi phần bù của $N$ đều liên hợp với nhau.
:::

::: exercise exr:grco-periodic {level=3}
Một nhóm hữu hạn $G$ có *đối đồng điều tuần hoàn* nếu có $d > 0$ sao cho $H^n(G, A) \cong H^{n+d}(G, A)$ với mọi $n \geq 1$ và mọi $A$.

1. Chỉ ra rằng mọi nhóm con của một nhóm như vậy có đối đồng điều tuần hoàn.
2. Chỉ ra rằng $\dim H^n(C_p \times C_p, \mathbb{F}_p) = n + 1$. (Gợi ý: lấy tích tensor của hai bản sao của @eq:grco-periodic.)
3. Suy ra rằng một nhóm có đối đồng điều tuần hoàn không có nhóm con $C_p \times C_p$. Những nhóm cấp $8$ nào còn lại?
:::

::: exercise exr:grco-gaussian {level=3}
Cho $G$ là nhóm Galois của $\mathbb{Q}(i)/\mathbb{Q}$.

1. Chỉ ra rằng $H^2(G, \mathbb{Q}(i)^\times)$ là một không gian vectơ trên $\mathbb{F}_2$ với một cơ sở gồm lớp của $-1$ và lớp của các số nguyên tố $p \equiv 3 \pmod 4$.
2. Tìm một đại số chia tâm có số chiều $4$ trên $\mathbb{Q}$ chứa $\mathbb{Q}(i)$ và không đẳng cấu với đại số quaternion có $i^2 = j^2 = -1$ và $ij = -ji$.
:::

::: exercise exr:grco-koszul {level=3}
Cho $G = \mathbb{Z}^2$ với các phần tử sinh $s$ và $t$.

1. Chỉ ra rằng $0 \to \mathbb{Z}[G] \to \mathbb{Z}[G]^2 \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ là một giải thức tự do, trong đó các ánh xạ là $z \mapsto (-(t-1)z, (s-1)z)$ và $(x, y) \mapsto (s-1)x + (t-1)y$.
2. Tìm $H^n(G, \mathbb{Z})$ với mọi $n$.
3. Chỉ ra rằng $f((a, b), (a', b')) = ab'$ là một đối chu trình có lớp sinh ra $H^2(G, \mathbb{Z})$. Mô tả nhóm $E_{mf}$ với $m \in \mathbb{Z}$.
:::

::: exercise exr:grco-dimension-one {level=4 source=stallings1968}
Một nhóm $G$ có *chiều đối đồng điều không quá $1$* nếu $H^n(G, A) = 0$ với mọi $n \geq 2$ và mọi $A$.

1. Chỉ ra rằng điều này đúng đúng khi $I_G$ là một môđun xạ ảnh.
2. Chỉ ra rằng mọi nhóm con của một nhóm như vậy có cùng tính chất, và nhóm này không có phần tử cấp hữu hạn nào ngoài $1$.
3. Dự án. Stallings chứng minh rằng một nhóm hữu hạn sinh thuộc loại này là tự do, và Swan bỏ được điều kiện về các phần tử sinh [@swan1969]. Đọc chứng minh của Stallings. Chứng minh đó dùng việc nhóm có nhiều hơn một đầu (tiếng Anh: end) ở đâu?
:::

::: exercise exr:grco-quillen {level=4 source=quillen1971}
1. Chỉ ra rằng $H^\ast(C_2, \mathbb{F}_2) = \mathbb{F}_2[x]$ với $x$ có bậc $1$.
2. Cho $E = C_2^r$. Chỉ ra rằng $\dim H^n(E, \mathbb{F}_2) = \binom{n + r - 1}{r - 1}$.
3. Dự án. Quillen chứng minh rằng chiều Krull của vành $H^\ast(G, \mathbb{F}_p)$ của một nhóm hữu hạn là số $r$ lớn nhất sao cho $G$ có một nhóm con $C_p^r$ (với $p$ lẻ, lấy các phần tử có bậc chẵn). Đọc cách Quillen so sánh vành của $G$ với các vành của những nhóm con này. So sánh kết quả với độ tăng của $\dim H^n(G, \mathbb{F}_2)$ với $G = Q_8$ và $G = D_4$.
:::

::: exercise exr:grco-compute-eight {level=2 compute=true}
Dùng @alg:grco-cochains để tìm số chiều của $H^n(G, \mathbb{F}_2)$ cho năm nhóm cấp $8$ và $n \leq 3$. Kiểm tra bằng tay các giá trị với $n = 1$.
:::

::: exercise exr:grco-lean-hilbert {level=2 lean=true}
Chứng minh Định lý 90 của Hilbert ở dạng của Noether bằng bổ đề của Mathlib. Tên của bổ đề bắt đầu bằng `groupCohomology.isMulCoboundary₁`.

```lean
import Mathlib

example {K L : Type*} [Field K] [Field L] [Algebra K L]
    [FiniteDimensional K L] (f : Gal(L/K) → Lˣ)
    (hf : ∀ g h, f (g * h) = g • f h * f g) :
    ∃ b : Lˣ, ∀ g, g • b / b = f g := by
  sorry
```
:::

::: lean exr:grco-lean-hilbert
:::
