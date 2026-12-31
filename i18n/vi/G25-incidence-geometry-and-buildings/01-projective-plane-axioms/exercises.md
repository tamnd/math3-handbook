---
title: "Bài tập"
source: content/G25-incidence-geometry-and-buildings/01-projective-plane-axioms/exercises.md
source_hash: "2aa87dbd"
translator: agent
reviewed_by: ""
---

::: exercise exr:plax-thirteen {level=1}
Chỉ ra rằng mười ba lá bài $\{ i, i + 1, i + 3, i + 9 \}$ modulo $13$ là một bộ bài đầy đủ với bốn hình trên mỗi lá. Theo ngôn ngữ của @prop:plax-deck, đây là mặt phẳng nào, và cấp của nó là bao nhiêu?
:::

::: exercise exr:plax-pencil-five {level=1}
Viết ra các đường thẳng của gần chùm với các điểm $1, 2, 3, 4, 5$, trong đó $5$ là điểm ngoài đường thẳng dài. Kiểm tra rằng $r_p = k_L$ với mỗi điểm $p$ và mỗi đường thẳng $L$ mà $p$ không nằm trên $L$.
:::

::: exercise exr:plax-ngon {level=1}
Với $n \ge 3$, đa giác thường $n$ cạnh là hình học với các điểm $0, 1, \dots, n - 1$ và các đường thẳng $\{i, i + 1\}$ modulo $n$. Tìm đường kính và chu vi vòng của đồ thị liên thuộc của nó. Với những $n$ nào thì chúng là $3$ và $6$? Vì sao @prop:plax-graph không nói rằng hình học này là một mặt phẳng xạ ảnh?
:::

::: exercise exr:plax-fano-elations {level=1}
Lấy mặt phẳng Fano với các đường thẳng $L_i = \{i, i + 1, i + 3\}$ modulo $7$. Tìm mọi phép elation với trục $L_0 = \{0, 1, 3\}$, và viết mỗi phép thành một hoán vị của các điểm $2, 4, 5, 6$.
:::

::: exercise exr:plax-moulton-join {level=1}
Tìm đường thẳng của mặt phẳng Moulton qua $(0, 3)$ và $(4, -1)$, và đường thẳng qua $(0, 1)$ và $(2, -1)$. Rồi tìm điểm chung của hai đường thẳng.
:::

::: exercise exr:plax-six-seven {level=2}
Tìm một không gian tuyến tính với sáu điểm và bảy đường thẳng, và chỉ ra rằng hai không gian bất kỳ như vậy đẳng cấu với nhau.
:::

::: exercise exr:plax-moulton-factor {level=2}
Với $c > 0$, cho $M_c$ là hình học trên $\mathbb{R}^2$ với ba loại đường thẳng. Đó là các đường thẳng đứng, các đường thẳng thông thường có hệ số góc $m \ge 0$, và các đường gãy. Một đường gãy là $y = m(x - a)$ với $y \ge 0$, $y = cm(x - a)$ với $y \le 0$, trong đó $m < 0$ và $a$ bất kỳ. Vậy $M_{1/2}$ là mặt phẳng Moulton và $M_1$ là mặt phẳng thông thường.

1. Chỉ ra rằng $M_c$ là một mặt phẳng afin.
2. Chỉ ra rằng $M_c$ và $M_{1/c}$ đẳng cấu.
:::

::: exercise exr:plax-moulton-desargues {level=2}
Cho $O = (-3, 0)$, $A = (0, 1)$, $B = (0, 2)$, $C = (-\frac53, 2)$, $A' = (3, 2)$, $B' = (9, 8)$, $C' = (-1, 3)$.

1. Kiểm tra rằng trong mặt phẳng thông thường, hai tam giác phối cảnh từ $O$. Tìm các điểm $BC \cap B'C'$, $CA \cap C'A'$ và $AB \cap A'B'$ và đường thẳng qua chúng.
2. Chỉ ra rằng trong mặt phẳng Moulton, hai tam giác cũng phối cảnh từ $O$, rằng ba điểm vẫn như cũ, nhưng chúng không cùng nằm trên một đường thẳng.
:::

::: exercise exr:plax-free-diagonal {level=2}
Cho $F$ là bổ sung tự do của bốn điểm không có đường thẳng nào, và cho $A, B, C, D$ là một tứ đỉnh bất kỳ của $F$. Chỉ ra rằng các điểm chéo $AB \cap CD$, $AC \cap BD$ và $AD \cap BC$ của nó không cùng nằm trên một đường thẳng.
:::

::: exercise exr:plax-stages {level=2 compute=true}
Cho $X$ là bốn điểm không có đường thẳng nào. Dùng `FreeStage` của examples/G25/planes để tính số điểm và số đường thẳng của các giai đoạn từ $0$ đến $6$ của bổ sung tự do. Cho $f$ là số cặp gồm một điểm và một đường thẳng chứa nó. Tính $2(v + b) - f$ cho mỗi giai đoạn, trong đó $v$ và $b$ là số điểm và số đường thẳng. Chứng minh điều bạn thấy. Với mặt phẳng Fano, số này là bao nhiêu?
:::

::: exercise exr:plax-ninety-one {level=2 compute=true}
Lấy các điểm $0, 1, \dots, 90$ modulo $91$ và các đường thẳng $\{0, 1, 3, 9, 27, 49, 56, 61, 77, 81\} + i$. Dùng `Cyclic` và `IsPlane` để kiểm tra rằng đây là một mặt phẳng xạ ảnh. Cấp của nó là bao nhiêu? Chỉ ra rằng tập điểm của nó là hợp rời của bảy mặt phẳng con Baer.
:::

::: exercise exr:plax-dual-elations {level=2}
Cho $C$ là một điểm của một mặt phẳng xạ ảnh.

1. Chỉ ra rằng các phép elation với tâm $C$, cùng với $1$, tạo thành một nhóm.
2. Chỉ ra rằng các phép vị tự xạ ảnh của $\mathbf{P}^2(\mathbb{R})$ với tâm $C$, cùng với $1$, không tạo thành một nhóm.
:::

::: exercise exr:plax-normal {level=2}
Cho $l$ là một đường thẳng của một mặt phẳng xạ ảnh, và cho $G$ là nhóm mọi phép cộng tuyến $\beta$ với $\beta(l) = l$. Cho $E$ là nhóm các phép elation với trục $l$, cùng với $1$.

1. Chỉ ra rằng $E$ là một nhóm con chuẩn tắc của $G$, và rằng $\beta E_C \beta^{-1} = E_{\beta(C)}$ với mỗi $\beta \in G$ và mỗi điểm $C$ trên $l$.
2. Cho mặt phẳng là $\mathbf{P}^2(F)$ và $l$ là đường thẳng $z = 0$. Tìm $E$, và tìm nhóm $E_C$ với $C = [1 : 0 : 0]$.
:::

::: exercise exr:plax-chain {level=2}
Cho $\Pi_0 \subset \Pi_1 \subset \dots \subset \Pi_k = \Pi$ là các mặt phẳng con của một mặt phẳng xạ ảnh có cấp hữu hạn $n$, mỗi mặt phẳng là thực sự trong mặt phẳng kế tiếp. Chỉ ra rằng $n \ge 2^{2^k}$, và với mỗi $k$ cho một mặt phẳng đạt dấu bằng.
:::

::: exercise exr:plax-fisher {level=3}
Cho một không gian tuyến tính hữu hạn có $v$ điểm và $b \ge 2$ đường thẳng. Cho $N$ là ma trận với một hàng cho mỗi điểm và một cột cho mỗi đường thẳng, với phần tử $1$ nếu điểm nằm trên đường thẳng và $0$ nếu không. Tính $x^T N N^T x$ với $x \in \mathbb{R}^v$, và chỉ ra rằng nó dương với $x \ne 0$. Suy ra $b \ge v$.
:::

::: exercise exr:plax-two-baer {level=3}
Cho $\Pi_1$ và $\Pi_2$ là các mặt phẳng con Baer của một mặt phẳng cấp $m^2$. Chỉ ra rằng số điểm nằm trong cả hai bằng số đường thẳng nằm trong cả hai.
:::

::: exercise exr:plax-homology-order {level=3}
Cho $\Pi$ là một mặt phẳng có cấp hữu hạn $n$, cho $l$ là một đường thẳng và $C$ là một điểm.

1. Cho $C$ không nằm trên $l$. Chỉ ra rằng các phép vị tự xạ ảnh với trục $l$ và tâm $C$, cùng với $1$, tạo thành một nhóm, và cấp của nhóm này là ước của $n - 1$.
2. Cho $C$ nằm trên $l$. Chỉ ra rằng cấp của $E_C$ là ước của $n$.
3. Chỉ ra rằng cấp của $E$ là ước của $n^2$. Trong các ví dụ của chương này, với những mặt phẳng và đường thẳng nào thì nó bằng $n^2$?
:::

::: exercise exr:plax-lean-seven {level=2 lean=true}
Mathlib viết một mặt phẳng xạ ảnh thành hai kiểu `P` và `L` với một quan hệ `p ∈ l` và lớp `Configuration.ProjectivePlane`. Cấp là `Configuration.ProjectivePlane.order P L`. Chứng minh trong Lean rằng một mặt phẳng cấp $2$ có bảy điểm, và mỗi đường thẳng của nó có ba điểm.

```lean
import Mathlib

open Configuration

theorem seven_points {P L : Type*} [Membership P L] [ProjectivePlane P L]
    [Fintype P] [Finite L] (h : ProjectivePlane.order P L = 2) :
    Fintype.card P = 7 ∧ ∀ l : L, pointCount P l = 3 := by
  sorry
```

Các bổ đề `ProjectivePlane.card_points` và `ProjectivePlane.pointCount_eq` là hai phép đếm của @thm:rpp-counts.
:::

## Cùng trao đổi

- Một người bạn nói rằng một mặt phẳng xạ ảnh là một hình vẽ với một đường thẳng ở vô cực. Những ví dụ nào của chương này cho thấy cách hiểu đó quá hẹp, và đồ thị của @prop:plax-graph bổ sung điều gì?
- Định lý de Bruijn-Erdős có một chứng minh bằng phân số, và @exr:plax-fisher có một chứng minh bằng ma trận. Mỗi chứng minh cho bạn biết gì về trường hợp $b = v$?
- Trong mặt phẳng Moulton, một số hình Desargues khép kín, còn trong bổ sung tự do của bốn điểm thì không hình nào khép kín. Mặt phẳng nào trong hai mặt phẳng này là lời cảnh báo mạnh hơn cho một người muốn chứng minh một định lý từ P1, P2 và P3?
- *Dạy lại cho người khác.* Mang theo một bộ bài bảy lá với ba hình trên mỗi lá. Hãy để người nghe tìm ra quy tắc cho số lá bài, rồi cho họ xem mặt phẳng.
- Dự án: Viết một chương trình tạo bộ bài $57$ lá với tám hình trên mỗi lá từ mặt phẳng trên $\mathbb{F}_7$, và in nó với các hình của riêng bạn. Rồi bỏ đi hai lá, và tìm hiểu xem một người chơi có thể biết những hình nào có trên hai lá đó không.
