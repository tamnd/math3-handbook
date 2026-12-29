---
title: "Một luật của các nhóm con chuẩn tắc"
source: content/A14-lattices-universal-algebra/02-modular-distributive-lattices/01-mdi-opening.md
source_hash: "095c7d37"
translator: agent
reviewed_by: ""
---

Cho $G$ là một nhóm. Với các nhóm con $N$ và $M$ của $G$, đặt $NM = \{nm : n \in N, m \in M\}$. Khi $N$ và $M$ chuẩn tắc, $NM$ là một nhóm con chuẩn tắc, và nó là nhóm con nhỏ nhất chứa $N$ và $M$. Vậy trong dàn các nhóm con chuẩn tắc, hội là $NM$ và giao là $N \cap M$. Mục này chứng minh một luật của các phép toán này. Sau đó mục chỉ ra rằng cùng luật đó của dàn không đúng cho các nhóm con của $D_8$.

## Luật

Cho $N$, $K$ và $M$ là các nhóm con của $G$ với $N \subseteq K$. Khi đó
$$ NM \cap K = N(M \cap K) . $$ {#eq:mdi-normal-law}
Đây là chứng minh. Tập $N(M \cap K)$ nằm trong $NM$. Tập này nằm trong $K$, vì $N \subseteq K$ và $M \cap K \subseteq K$, và $K$ đóng đối với phép nhân. Ngược lại, cho $x = nm \in K$ với $n \in N$ và $m \in M$. Khi đó $m = n^{-1}x$ là tích của hai phần tử của $K$, nên $m \in M \cap K$, và $x \in N(M \cap K)$.

Đẳng thức này đúng với mọi nhóm con $N \subseteq K$ và $M$, kể cả khi $NM$ không là một nhóm con. Nó là một luật của dàn các nhóm con chỉ khi $NM$ là hội $N \vee M$. Điều này xảy ra khi $N$ hoặc $M$ chuẩn tắc. Khi đó $NM = MN$ là một nhóm con, và mỗi nhóm con chứa $N$ và $M$ thì chứa $NM$. Với các nhóm con chuẩn tắc $N \subseteq K$ và $M$, @eq:mdi-normal-law nói rằng $(N \vee M) \wedge K = N \vee (M \wedge K)$. Một luật có dạng này, với điều kiện $N \le K$, là luật môđula của @sec:mdi-modular-law.

## Luật của dàn không đúng trong dàn mọi nhóm con

::: example ex:mdi-dihedral (Một ngũ giác gồm các nhóm con)
Cho $r$ là phép quay hình vuông một phần tư vòng, và cho $s$ là một phép đối xứng trục, nên $s^2 = 1$ và $srs = r^{-1}$. Nhóm $D_8$ có mười nhóm con. Đó là nhóm tầm thường $1$, năm nhóm con cấp $2$, ba nhóm con cấp $4$, và $D_8$. Các nhóm con cấp $2$ là các nhóm con sinh bởi $r^2$, $s$, $sr^2$, $rs$ và $r^3s$. Các nhóm con cấp $4$ là $\langle r \rangle$, $\langle s, r^2 \rangle = \{1, r^2, s, sr^2\}$ và $\langle rs, r^2 \rangle$. @fig:mdi-opening vẽ chúng.

Đặt $N = \langle s \rangle$, $K = \langle s, r^2 \rangle$ và $M = \langle rs \rangle$. Khi đó $N \subseteq K$. Phần tử $rs = sr^{-1} = sr^3$ không thuộc $K$, nên $M \cap K = 1$ và $N \vee (M \wedge K) = N$. Hội $N \vee M$ chứa $s \cdot rs = srs = r^{-1}$ và $s$, nên nó là $D_8$, và $(N \vee M) \wedge K = K$. Vì $N \ne K$, luật môđula không đúng. Năm nhóm con $1$, $N$, $K$, $M$ và $D_8$ lập thành một ngũ giác: $N \subset K$, còn $M$ giao mỗi nhóm con đó tại $1$ và có hội với mỗi nhóm con đó là $D_8$.
:::

Bản thân đẳng thức @eq:mdi-normal-law vẫn đúng ở đây. Tập $NM = \{1, s, rs, r^3\}$ giao với $K$ bằng $N$, và $N(M \cap K) = N$. Điều không đúng là $NM$ bằng hội. Nó không là một nhóm con, vì $r^3 r^3 = r^2$ không thuộc nó, và hội $N \vee M$ là toàn bộ $D_8$. Gói `examples/A14/lattices` kiểm tra tất cả những điều này. Nó tìm được $10$ nhóm con của $D_8$, trong đó $6$ nhóm con chuẩn tắc, và một ngũ giác trong số các nhóm con. Các nhóm con chuẩn tắc thỏa mãn luật.

::: check chk:mdi-opening

1. Liệt kê các phần tử của $\langle rs, r^2 \rangle$, và giải thích vì sao nhóm con này chuẩn tắc trong $D_8$.
2. Trong nhóm cộng $\mathbb{Z}$, kiểm tra @eq:mdi-normal-law với $N = 12\mathbb{Z}$, $K = 4\mathbb{Z}$ và $M = 18\mathbb{Z}$.
:::
