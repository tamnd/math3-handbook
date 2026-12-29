---
title: "Bài tập"
source: content/D13-posets-lattices-matroids/10-matroid-duality-minors/exercises.md
source_hash: "20c4c1c7"
translator: agent
reviewed_by: ""
---

::: exercise exr:mdm-u25-dual {level=1}
Tìm mọi mạch và mọi đối mạch của $U_{2,5}$. Kiểm tra danh sách đối mạch của bạn bằng $U_{2,5}^{*} = U_{3,5}$ và bằng phần 3 của @prop:mdm-cocircuits.
:::

::: exercise exr:mdm-coloops {level=1}
Chỉ ra rằng một phần tử $e$ của một matroid $M$ là phần tử đối khuyên khi và chỉ khi không mạch nào của $M$ chứa $e$. Những cạnh nào của một đồ thị là các phần tử đối khuyên của matroid chu trình của nó?
:::

::: exercise exr:mdm-k4-cocircuits {level=1}
Dùng @prop:mdm-bonds để tìm mọi đối mạch của $M(K_4)$, và kiểm tra số lượng bằng phần 3 của @prop:mdm-cocircuits và bảy phẳng hạng 2 của $M(K_4)$.
:::

::: exercise exr:mdm-binary-dual {level=1}
Cho $M$ là matroid trên $\mathbb{F}_2$ của ma trận
$$ A = \begin{pmatrix} 1 & 0 & 1 & 1 \\ 0 & 1 & 1 & 0 \end{pmatrix} . $$
Dùng phần 2 của @prop:mdm-representable-dual để tìm một ma trận trên $\mathbb{F}_2$ cho $M^{*}$. Những cặp phần tử nào song song trong $M$, và những cặp nào song song trong $M^{*}$?
:::

::: exercise exr:mdm-loop-components {level=1}
Tìm các thành phần của matroid trên $\mathbb{Q}$ của năm cột $(1, 0)$, $(2, 0)$, $(0, 1)$, $(0, 0)$, $(1, 1)$, và kiểm tra phần 2 của @prop:mdm-components.
:::

::: exercise exr:mdm-circuit-cocircuit {level=2}
Chỉ ra rằng một mạch và một đối mạch của một matroid không bao giờ có đúng một phần tử chung. (Dùng phần 3 của @prop:mdm-cocircuits và bao đóng.)
:::

::: exercise exr:mdm-uniform-minors {level=2}
Cho $0 \le k \le n$ với $n \ge 1$, và cho $e$ là một phần tử của $U_{k,n}$. Chỉ ra rằng $U_{k,n} \setminus e \cong U_{k,n-1}$ nếu $k < n$, và $U_{k,n} / e \cong U_{k-1,n-1}$ nếu $k \ge 1$. Điều gì xảy ra khi $k = n$ và khi $k = 0$? Suy ra rằng minor của một matroid đều luôn là một matroid đều.
:::

::: exercise exr:mdm-rank-two-f3 {level=2}
Tìm mọi $x, y \in \mathbb{F}_3$ sao cho ma trận
$$ \begin{pmatrix} 1 & 0 & 1 & 1 \\ 0 & 1 & x & y \end{pmatrix} $$
trên $\mathbb{F}_3$ biểu diễn $U_{2,4}$. Chỉ ra rằng mọi biểu diễn của $U_{2,4}$ trên $\mathbb{F}_3$ có thể đưa về dạng này bằng ba cách thay đổi nêu ngay sau @def:mdm-representable và một phép đổi tên các phần tử.
:::

::: exercise exr:mdm-k4-self-dual {level=2}
Cho $\sigma$ biến mỗi cạnh của $K_4$ thành cạnh không có đầu mút chung với nó. Chỉ ra rằng $\sigma$ biến tập các mạch của $M(K_4)$ thành đúng tập các đối mạch. Suy ra rằng $M(K_4) \cong M(K_4)^{*}$.
:::

::: exercise exr:mdm-two-drawings {level=2}
Nối hai đỉnh $u$ và $v$ bằng bốn đường đi có $1, 2, 2$ và $3$ cạnh, không có đỉnh chung nào khác ngoài $u$ và $v$. Vẽ đồ thị này trên mặt phẳng với các đường đi theo thứ tự $1, 2, 2, 3$ quanh $u$, và theo thứ tự $1, 2, 3, 2$. Chỉ ra rằng hai đồ thị đối ngẫu không đẳng cấu. Vì sao các matroid chu trình của chúng đẳng cấu?
:::

::: exercise exr:mdm-binary-count {level=2 compute=true}
Viết một chương trình liệt kê các matroid trên nhiều nhất $5$ phần tử, sai khác một phép đẳng cấu, và kiểm tra xem mỗi matroid có một biểu diễn trên $\mathbb{F}_2$ hay không. Đếm số matroid nhị phân theo từng số phần tử. Mô tả các matroid trên $5$ phần tử không là nhị phân, và kiểm tra rằng mỗi matroid đó có một minor đẳng cấu với $U_{2,4}$.
:::

::: exercise exr:mdm-ingleton-graph {level=2}
Trong matroid chu trình của một chu trình gồm bốn cạnh $1, 2, 3, 4$, tính cả hai vế của @eq:mdm-ingleton với $A = \{1\}$, $B = \{2\}$, $C = \{3\}$, $D = \{4\}$. Làm tương tự trong $U_{2,4}$.
:::

::: exercise exr:mdm-sum-flats {level=2}
Cho $M_1$ và $M_2$ là các matroid trên hai tập rời nhau $E_1$ và $E_2$. Chỉ ra rằng các phẳng của $M_1 \oplus M_2$ là các tập $F_1 \cup F_2$ trong đó $F_i$ là một phẳng của $M_i$. Suy ra rằng $L(M_1 \oplus M_2)$ đẳng cấu với tích $L(M_1) \times L(M_2)$, được sắp thứ tự theo từng tọa độ.
:::

::: exercise exr:mdm-mod-p {level=3}
Cho $A$ là một ma trận có các phần tử nguyên, và cho $A_p$ là cùng ma trận đó đọc trên $\mathbb{F}_p$, trong đó $p$ là một số nguyên tố. Chỉ ra rằng mọi tập độc lập của $M[A_p]$ đều độc lập trong $M[A]$ trên $\mathbb{Q}$. Chỉ ra rằng $M[A_p] = M[A]$ với mọi số nguyên tố $p$, trừ hữu hạn số nguyên tố. Điều gì xảy ra với ma trận của @def:mtd-fano?
:::

::: exercise exr:mdm-wheel {level=3}
Với $n \ge 3$, bánh xe $W_n$ có một chu trình $v_1 v_2 \cdots v_n$, gọi là vành, và một đỉnh tâm $h$ nối với mỗi $v_i$. Chỉ ra rằng một cách vẽ $W_n$ cho một đồ thị đối ngẫu đẳng cấu với $W_n$, do đó $M(W_n) \cong M(W_n)^{*}$. Chỉ ra rằng $M(W_n)$ liên thông, và mỗi cạnh nằm trong một mạch có ba phần tử và trong một đối mạch có ba phần tử.
:::

::: exercise exr:mdm-whitney {level=4}
Bài tập này chỉ ra rằng một đồ thị 3-liên thông được xác định bởi matroid chu trình của nó. Ở đây một đồ thị không có khuyên và không có cạnh song song, và 3-liên thông nghĩa là @def:kcon-k-connected với $k = 3$. Chứng minh khẳng định này qua bốn bước.

1. Cho $G$ là 3-liên thông và cho $v$ là một đỉnh. Chỉ ra rằng tập $\delta(v)$ các cạnh tại $v$ là một lát cắt tối tiểu, và $M(G) \setminus \delta(v)$ liên thông. Dùng @prop:mdm-graph-connected.
2. Cho $D$ là một lát cắt tối tiểu không có dạng $\delta(v)$ của một đồ thị liên thông $G$. Chỉ ra rằng $M(G) \setminus D$ không liên thông.
3. Suy ra rằng trong một đồ thị 3-liên thông, các tập $\delta(v)$ chính là các đối mạch $D$ của $M(G)$ sao cho $M(G) \setminus D$ liên thông. Chỉ ra rằng các đỉnh khác nhau cho các tập khác nhau.
4. Cho $G$ và $H$ là 3-liên thông và cho $\varphi$ là một phép đẳng cấu từ $M(G)$ đến $M(H)$. Xây dựng một phép đẳng cấu đồ thị từ $G$ đến $H$ biến mỗi cạnh $e$ thành $\varphi(e)$.

Vì sao khẳng định này sai với đường đi và hình sao có ba cạnh của @sec:mdm-planar?
:::

::: exercise exr:mdm-lean-dual-dual {level=2 lean=true}
Trong Lean, chứng minh rằng đối ngẫu của đối ngẫu của một matroid là chính matroid đó, như trong phần 3 của @thm:mdm-dual.

```lean
import Mathlib

example {α : Type*} (M : Matroid α) : M.dual.dual = M := by
  sorry
```
:::

## Cùng trao đổi

- Kể cho một người bạn nghe các cây khung của một bản đồ và các cây khung của đồ thị đối ngẫu của nó tương ứng với nhau như thế nào, với đồ thị của @sec:mdm-opening. Rồi hỏi: với một đồ thị không vẽ được trên mặt phẳng, cái gì đóng vai trò của đồ thị đối ngẫu?
- Phép xóa và phép co làm mỗi matroid nhỏ đi theo hai cách. Những tính chất nào của một matroid còn giữ được qua cả hai phép toán? Thảo luận về các matroid đồ thị, đối đồ thị, nhị phân, chính quy và liên thông.
- Matroid Fano tách các trường có $1 + 1 = 0$ khỏi các trường khác. Những matroid nhỏ nào khác có thể tách các trường? Hãy nghĩ đến $U_{2,k}$ và @prop:mdm-line.
- *Dạy lại cho người khác.* Giải thích vì sao $V_8$ không đến từ họ vectơ nào, dùng các không gian con của @lem:mdm-ingleton và các số 16 và 15. Hỏi người nghe bước nào dùng đại số tuyến tính chứ không chỉ dùng các luật của matroid.
- Dự án: Với các đồ thị có nhiều nhất 6 đỉnh, tìm mọi cặp đồ thị không đẳng cấu nhưng có các matroid chu trình đẳng cấu. Kiểm tra rằng không cặp nào như vậy gồm hai đồ thị 3-liên thông.
