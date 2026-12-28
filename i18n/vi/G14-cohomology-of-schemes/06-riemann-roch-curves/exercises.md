---
title: "Bài tập"
source: content/G14-cohomology-of-schemes/06-riemann-roch-curves/exercises.md
source_hash: "2508f653"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $k$ là một trường đóng đại số và $C$ là một đường cong trơn liên thông có giống $g$ trên $k$, trừ khi đề bài nói khác.

::: exercise exr:rrcv-degree-two {level=1}
Cho $E$ là đường cong trơn $y^2 = x^3 - 2$ trên $\mathbb{Q}$, với điểm $O$ ở vô cực. Gọi $P$ là điểm của $E$ có $x = 0$.

1. Tìm $\deg P$ và $\deg\mathcal{O}_E(3P - 2O)$.
2. Tìm $h^0(nP)$ với mọi $n \geq 0$, và tìm một cơ sở của $L(P)$.
3. So sánh $h^0(P)$ với $h^0(O)$. Vì sao kết quả không mâu thuẫn với khẳng định rằng một hàm chỉ có một cực điểm đơn cho ta một đẳng cấu với $\mathbb{P}^1$?
:::

::: exercise exr:rrcv-forms {level=1}

1. Tìm $\chi(\Omega_C^{\otimes n})$ với mọi $n \in \mathbb{Z}$.
2. Cho $g \geq 2$. Tìm $h^0(\Omega_C^{\otimes n})$ với mọi $n \in \mathbb{Z}$.
3. Cho $C$ là một đường bậc bốn phẳng trơn, và kiểm tra phần 2 với $n = 2, 3, 4$ bằng cách đếm các dạng, tức là các đa thức thuần nhất.
:::

::: exercise exr:rrcv-genus-one-gap {level=1}
Cho $g = 1$.

1. Chỉ ra rằng $1$ là khoảng trống duy nhất tại mỗi điểm $P$.
2. Cho $P \neq Q$. Chỉ ra rằng có một hàm mà các cực điểm duy nhất là các cực điểm đơn tại $P$ và $Q$, và rằng hàm này là duy nhất, sai khác một phép biến đổi $f \mapsto af + b$ với $a \neq 0$.
:::

::: exercise exr:rrcv-delta {level=1}
Cho đặc số của $k$ khác $2$, và cho $C_n$ là đường cong afin $y^2 = x^n$ với $n \geq 2$.

1. Tìm $\delta_Q$ tại gốc tọa độ $Q$ với $n = 2, \dots, 6$, rồi với mọi $n$.
2. Giả sử một đường bậc bốn phẳng bất khả quy chỉ có một điểm kỳ dị, và $\delta$ tại điểm đó bằng $\delta$ của $C_n$. Tìm giống của chuẩn hóa, và chỉ ra rằng $n \leq 7$.
:::

::: exercise exr:rrcv-char-two {level=1}
Cho $k$ có đặc số $2$, cho $m$ là số lẻ, và cho $C$ là đường cong Artin-Schreier $y^2 - y = x^m$ với điểm $P$ ở vô cực.

1. Tìm các khoảng trống tại $P$ từ cấp cực điểm của $x$ và của $y$. Suy ra $g = (m - 1)/2$.
2. Cho $g \geq 1$. Tìm ước của $dx$, và một cơ sở của $H^0(C, \Omega_C)$.
:::

::: exercise exr:rrcv-genus-two {level=2}
Cho $g = 2$, và cho $\mathcal{L}$ là một bó khả nghịch bậc $d$.

1. Tìm $h^0(\mathcal{L})$ trong mọi trường hợp.
2. Với những $\mathcal{L}$ nào thì $\mathcal{L}$ sinh bởi các lát cắt của nó?
3. Với những $\mathcal{L}$ nào thì $\mathcal{L}$ rất dồi dào?
:::

::: exercise exr:rrcv-not-plane {level=2}
Cho $g = 2$.

1. Chỉ ra rằng $C$ không đẳng cấu với một đường cong phẳng nào.
2. Chỉ ra rằng $C$ không đẳng cấu với một giao đầy đủ nào trong bất kỳ $\mathbb{P}^N_k$ nào.
:::

::: exercise exr:rrcv-cusp {level=2}
Cho $C$ là một đường cong rút gọn, và cho $P$ là một điểm của $C$ mà chỉ có một điểm $P'$ nằm trên nó. Cho $t$ sinh ra iđêan tối đại của $\widetilde{\mathcal{O}}_P$.

1. Cho $P$ là một điểm lùi. Mô tả thớ $\omega^\circ_{C, P}$ như một không gian các dạng vi phân, và chỉ ra rằng $dt/t^2$ là một cơ sở của thớ này.
2. Cho $\mathcal{O}_{C, P} = k + t^3\widetilde{\mathcal{O}}_P$. Đây là vành địa phương tại gốc tọa độ của ảnh của $t \mapsto (t^3, t^4, t^5)$. Tìm $\delta_P$, và tìm số phần tử sinh của $\omega^\circ_{C, P}$.
:::

::: exercise exr:rrcv-two-lines {level=2}
Cho $C$ là một đường cong có điểm nút với hai thành phần, cả hai đều đẳng cấu với $\mathbb{P}^1_k$ và gặp nhau tại $n \geq 1$ điểm.

1. Tính $\operatorname{Pic} C$. Với $n = 2$, đáp số là $k^\times \times \mathbb{Z}^2$.
2. Cho $n = 2$, và cho $\mathcal{L}$ có bậc $0$ trên cả hai thành phần. Chỉ ra rằng $h^0(\mathcal{L}) = 1$ nếu $\mathcal{L} \cong \mathcal{O}_C$, và $h^0(\mathcal{L}) = 0$ trong trường hợp còn lại.
3. Cho $n = 2$. Chỉ ra rằng $\omega^\circ_C \cong \mathcal{O}_C$.
:::

::: exercise exr:rrcv-frobenius {level=2}
Cho $k$ là một trường hoàn chỉnh có đặc số $p > 0$, và cho $C$ là một đường cong trơn liên thông hình học trên $k$ với trường hàm $K$. Gọi $D$ là đường cong chính quy có trường hàm $K^p = \{a^p : a \in K\}$, và gọi $F : C \to D$ là cấu xạ hữu hạn ứng với $K^p \subset K$. (Đường cong $D$ là trơn, vì $k$ là hoàn chỉnh.)

1. Chỉ ra rằng $[K : K^p] = p$.
2. Chỉ ra rằng $\Omega_{C/D} \cong \Omega_C$. Vậy $\Omega_{C/D}$ không có giá hữu hạn.
3. Chỉ ra rằng $D$ có cùng giống với $C$. Với những giống nào thì điều này mâu thuẫn với @eq:rrcv-hurwitz, đối với mọi ước hữu hiệu $R$?
:::

::: exercise exr:rrcv-cone {level=2}
Cho $C \subset \mathbb{P}^3_k$ là một đường cong chính tắc có giống $4$, và giả sử mặt bậc hai $Q$ chứa $C$ là một nón trên một đường conic phẳng trơn, với đỉnh $v$.

1. Chỉ ra rằng $v \notin C$.
2. Chỉ ra rằng hai ước hữu hiệu $D, D'$ bất kỳ bậc $3$ với $h^0(D) = h^0(D') = 2$ đều thỏa mãn $D \sim D'$. Cũng chỉ ra rằng có một ước $D$ như thế, và rằng $K \sim 2D$.
3. Cho đặc số của $k$ khác $2$ và $3$. Chỉ ra rằng $x_0x_2 = x_1^2$, $x_3^3 = x_0^3 + x_2^3$ là một đường cong như thế.
:::

::: exercise exr:rrcv-degree-five {level=2}
Cho $g = 2$, và cho $C \to \mathbb{P}^3_k$ là phép nhúng đóng ứng với một bó khả nghịch bậc $5$.

1. Chỉ ra rằng có đúng một mặt bậc hai chứa $C$, và rằng mặt này là bất khả quy.
2. Chỉ ra rằng có một mặt bậc ba chứa $C$ và không chứa mặt bậc hai đó.
3. Chỉ ra rằng một đường cong trơn kiểu $(2, 3)$ trên $\mathbb{P}^1_k \times \mathbb{P}^1_k \subset \mathbb{P}^3_k$ có giống $2$ và bậc $5$.
:::

::: exercise exr:rrcv-hermitian {level=2 compute=true}
Gọi $N_n$ là số điểm của đường cong $y^3 + y = x^4$ trên $\mathbb{F}_{3^n}$, kể cả điểm ở vô cực.

1. Tìm $N_1$, $N_2$ và $N_3$ bằng tay.
2. Viết một chương trình tính toán trong $\mathbb{F}_{3^n}$, và tìm $N_1, \dots, N_4$. Bạn nhận thấy điều gì với $n = 4$?
:::

::: exercise exr:rrcv-line-covers {level=3}
Cho $k$ có đặc số $p > 0$. Với một đa thức $h \in k[x]$, gọi $X_h$ là đường cong afin $y^p - y = h(x)$ cùng với cấu xạ $x : X_h \to \mathbb{A}^1_k$.

1. Chỉ ra rằng $x$ là hữu hạn và étale, có bậc $p$. Chỉ ra rằng $X_h$ là liên thông khi và chỉ khi $h$ không có dạng $u^p - u$ với $u \in k[x]$.
2. Chỉ ra rằng với mỗi $h$ có một $h_1$ với $X_h \cong X_{h_1}$ trên $\mathbb{A}^1_k$ sao cho $h_1$ bằng $0$ hoặc có bậc nguyên tố cùng nhau với $p$.
3. Cho $h$ có bậc $m$ nguyên tố cùng nhau với $p$. Tìm giống của đường cong xạ ảnh trơn chứa $X_h$. Suy ra rằng $\mathbb{A}^1_k$ có vô hạn phủ étale liên thông bậc $p$ đôi một không đẳng cấu với nhau như các lược đồ trên $k$.
:::

::: exercise exr:rrcv-wild-line {level=3}
Cho $f : \mathbb{P}^1_k \to \mathbb{P}^1_k$ là tách được, có bậc $n \geq 2$, với nhiều nhất một điểm rẽ nhánh. (Một *điểm rẽ nhánh* là ảnh của một điểm $P$ với $d_P > 0$.)

1. Chỉ ra rằng đặc số của $k$ là một số $p > 0$ nào đó và rằng $f$ có phân nhánh hoang dã.
2. Cho $p > 0$ và $f(y) = y^p - y$. Tìm các điểm rẽ nhánh và số mũ $d_P$ tại $y = \infty$, và kiểm tra @eq:rrcv-hurwitz.
3. Cho $f^{-1}(\infty) = \{\infty\}$, và cho $\infty$ là điểm rẽ nhánh duy nhất. Chỉ ra rằng $f(y) = ay + b(y^p)$ với $a \in k^\times$ và một đa thức $b$, rằng $p$ chia hết $n$, và rằng $d_\infty = 2(n - 1)$.
:::

::: exercise exr:rrcv-pencil {level=3}

1. Cho $P$ là một điểm của $C$. Chỉ ra rằng có một cấu xạ $C \to \mathbb{P}^1$ có bậc nhiều nhất là $g + 1$ sao cho $P$ là điểm duy nhất nằm trên $\infty$.
2. Cho $g \geq 2$. Chỉ ra rằng có một cấu xạ $C \to \mathbb{P}^1$ có bậc nhiều nhất là $g$. (Hãy trừ các điểm khỏi $K$.)
3. Cho $C$ là một đường bậc bốn phẳng trơn. Tìm bậc nhỏ nhất của một cấu xạ hữu hạn $C \to \mathbb{P}^1$.
:::

::: exercise exr:rrcv-weierstrass {level=3}
Cho $k$ có đặc số $0$, và cho $g \geq 2$. Với một điểm $P$, gọi $n_1 < n_2 < \dots$ là các khoảng trống, tức là các số $n \geq 1$ với $h^0(nP) = h^0((n - 1)P)$. Điểm $P$ là một *điểm Weierstrass* nếu các khoảng trống không phải là $1, 2, \dots, g$.

1. Chỉ ra rằng $n$ là một khoảng trống khi và chỉ khi có một dạng $\omega \in H^0(C, \Omega_C)$ có không điểm cấp đúng bằng $n - 1$ tại $P$. Suy ra rằng có $g$ khoảng trống.
2. Cho $t$ là một hàm hữu tỉ với $dt \neq 0$, và viết $f' = df/dt$. Cho $\omega_1, \dots, \omega_g$ là một cơ sở của $H^0(C, \Omega_C)$ và $\omega_i = f_i\,dt$. Gọi $W = \det(f_i^{(j-1)})_{1 \leq i, j \leq g}$ là định thức Wronski. Chỉ ra rằng $W \cdot (dt)^{g(g+1)/2}$ không phụ thuộc vào $t$, và rằng nó là một lát cắt của $\Omega_C^{\otimes g(g+1)/2}$.
3. Chỉ ra rằng cấp của lát cắt này tại $P$ là *trọng số* $w(P) = \sum_{i=1}^g (n_i - i)$. Suy ra rằng $\sum_P w(P) = g^3 - g$. Vậy số điểm Weierstrass là hữu hạn và khác $0$.
4. Tìm các điểm Weierstrass của một đường cong siêu eliptic và các trọng số của chúng.
:::

::: exercise exr:rrcv-atiyah {level=4}
Cho $E$ là một đường cong trơn liên thông có giống $1$ trên $k$. Ta tìm mọi bó tự do địa phương $\mathcal{E}$ có hạng $2$ và bậc $0$ trên $E$.

1. Giả sử $\mathcal{E}$ có một bó con khả nghịch có bậc dương. Chỉ ra rằng $\mathcal{E} \cong \mathcal{L} \oplus \mathcal{M}$ với $\mathcal{L}$ và $\mathcal{M}$ khả nghịch.
2. Cho $P$ là một điểm. Chỉ ra rằng $h^0(\mathcal{E}(P)) \geq 2$. Suy ra rằng có một điểm $Q$ và một lát cắt khác không của $\mathcal{E}(P)$ bằng $0$ tại $Q$. Vậy $\mathcal{E}$ có một bó con khả nghịch có bậc ít nhất là $0$.
3. Giả sử $\mathcal{E}$ không là tổng của hai bó khả nghịch. Chỉ ra rằng $\mathcal{E} \cong \mathcal{F}_2 \otimes \mathcal{L}$ với một bó khả nghịch $\mathcal{L}$ bậc $0$, và rằng $\mathcal{L}$ là duy nhất sai khác đẳng cấu.
4. Chỉ ra rằng các hạng tử của $\mathcal{L} \oplus \mathcal{M}$ là duy nhất sai khác đẳng cấu và thứ tự. Viết ra danh sách đầy đủ.
:::

::: exercise exr:rrcv-lean {level=2 lean=true}
Chứng minh trong Lean rằng ước chính của một đa thức trên đường thẳng xạ ảnh có bậc $0$. Tại một điểm $a$ của đường thẳng afin, cấp của $f$ là bội của nghiệm $a$. Tại vô cực, cấp là $-\deg f$.

```lean
import Mathlib.FieldTheory.IsAlgClosed.Basic

open Polynomial

theorem degree_principal_divisor {k : Type*} [Field k] [IsAlgClosed k] [DecidableEq k]
    (f : k[X]) :
    ∑ a ∈ f.roots.toFinset, (f.rootMultiplicity a : ℤ) - f.natDegree = 0 := by
  sorry
```

Hãy tìm các bổ đề về `Multiset.toFinset` và `Multiset.count`, và về số nghiệm trên một trường đóng đại số.
:::

## Cùng trao đổi

1. Định nghĩa $\deg\mathcal{L} = \chi(\mathcal{L}) - \chi(\mathcal{O}_C)$ biến một nửa của định lý Riemann-Roch thành một định nghĩa. Phần việc phải làm đã chuyển đi đâu?
2. Một điểm nút làm nhóm Picard có thêm $k^\times$, và một điểm lùi làm nhóm đó có thêm $k$. Từ hình vẽ của một đường bậc ba, làm sao thấy được nhóm nào trong hai nhóm này xuất hiện?
3. Trong đặc số $0$, các chỉ số phân nhánh xác định giống của một phủ. Bạn cần thêm điều gì trong đặc số $p$?

Dự án: dùng một chương trình đếm các điểm của $y^q + y = x^{q+1}$ trên $\mathbb{F}_{q^2}$ với $q = 2, 3, 4, 5$, và tính giống.
