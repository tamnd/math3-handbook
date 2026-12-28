---
title: "Bài tập"
source: content/G14-cohomology-of-schemes/07-riemann-roch-surfaces/exercises.md
source_hash: "46f76f83"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $k$ là một trường đóng đại số, và $X$ là một mặt trên $k$ với một ước chính tắc $K$. Ký hiệu $X_r$ chỉ mặt phẳng được nổ tại $r$ điểm khác nhau $P_1, \dots, P_r$, với các lớp $L, E_1, \dots, E_r$ của @sec:rrsf-blow-up. Nếu có giả thiết khác thì đề bài sẽ nói rõ.

::: exercise exr:rrsf-quadric {level=1}
Cho $C$ là một ước kiểu $(2, 3)$ và $D$ là một ước kiểu $(1, 4)$ trên mặt bậc hai.

1. Tìm $C \cdot D$, $C^2$ và $D^2$.
2. Tìm $p_a(C)$, $p_a(D)$ và $p_a(C + D)$ với $C$ và $D$ hữu hiệu. Giải thích vì sao $p_a(C + D) = p_a(C) + p_a(D) + C \cdot D - 1$ trên mọi mặt.
:::

::: exercise exr:rrsf-canonical {level=1}
Cho $\widetilde{X}$ là phép nổ của $X$ tại $r$ điểm khác nhau.

1. Tìm $K_{\widetilde{X}}^2$.
2. Mặt phẳng được nổ tại $r$ điểm đẳng cấu với mặt bậc hai được nổ tại $s$ điểm. Số $s$ bằng bao nhiêu?
3. Tìm các lớp $F, G, E$ trên $X_2$ với $F^2 = G^2 = 0$, $F \cdot G = 1$, $E^2 = -1$ và $F \cdot E = G \cdot E = 0$. Hãy biểu diễn $K$ qua các lớp này.
:::

::: exercise exr:rrsf-sextic {level=1}
Một đường cong phẳng bậc $6$ có một điểm bội $3$ và $n$ điểm bội $2$. Sau một phép nổ tại mỗi điểm này, nó trở thành trơn.

1. Tìm giống của đường cong trơn thu được và số tự giao của nó.
2. Tìm một cận trên cho $n$.
:::

::: exercise exr:rrsf-fibre {level=1}
Cho $f : X \to T$ là một cấu xạ toàn ánh đến một đường cong xạ ảnh trơn liên thông, $P \in T$ là một điểm đóng và $F = f^\ast P$.

1. Chỉ ra rằng $F^2 = 0$. Tìm $K \cdot F$ nếu $F$ là một đường cong trơn liên thông có giống $g$.
2. Giả sử $F = A + B$ với hai đường cong khác nhau $A$ và $B$ gặp nhau. Tìm $A^2$ và $B^2$ theo $A \cdot B$.
3. Giả sử $F = mA$ với một đường cong $A$ và $m \geq 1$. Chỉ ra rằng $p_a(F) - 1 = m(p_a(A) - 1)$.
:::

::: exercise exr:rrsf-generated {level=1}

1. Chỉ ra rằng $L$ và $L - E_1$ được sinh bởi các lát cắt toàn cục trên $X_r$ với $r \geq 1$.
2. Suy ra rằng $3L - E_1 - \dots - E_r$ được sinh bởi các lát cắt toàn cục với $r = 1, 2, 3$.
3. Cho $r = 3$, và giả sử ba điểm nằm trên một đường thẳng. Cấu xạ của $3L - E_1 - E_2 - E_3$ biến đường cong nào thành một điểm?
:::

::: exercise exr:rrsf-degree-genus {level=2}
Cho $C$ là một đường cong trơn liên thông có giống $g$ và bậc $d$ trên mặt bậc hai trơn $X \subset \mathbb{P}^3_k$.

1. Chỉ ra rằng $g \leq \frac{1}{4}(d - 2)^2$.
2. Công thức liên hợp còn cho phép những giống nào với $d = 6$ và với $d = 7$?
3. Chỉ ra rằng mỗi $g \geq 0$ ứng với lớp của một ước hữu hiệu nào đó có bậc $g + 3$.
:::

::: exercise exr:rrsf-pencil {level=2}
Cho $X \subset \mathbb{P}^3_k$ là một mặt trơn bậc $d \geq 2$ chứa một đường thẳng $M$, và cho $H$ là một thiết diện phẳng.

1. Tìm $M^2$, $(H - M)^2$, $(H - M) \cdot M$ và giống số học của các ước trong lớp $H - M$.
2. Giả sử $X$ có phương trình $l_1q_1 + l_2q_2 = 0$, trong đó $l_1 = l_2 = 0$ là đường thẳng $M$. Các mặt phẳng $l_1 = 0$ và $l_2 = 0$ cắt $X$ theo $M$ và lần lượt theo các ước $C_1$ và $C_2$. Chỉ ra rằng $C_1$ và $C_2$ rời nhau.
3. Suy ra rằng có một cấu xạ $X \to \mathbb{P}^1_k$ mà các thớ là các đường cong phẳng bậc $d - 1$. Bậc của nó trên $M$ bằng bao nhiêu?
:::

::: exercise exr:rrsf-rigid {level=2}
Cho $C_1, \dots, C_m$ là các đường cong khác nhau trên $X$ sao cho ma trận $(C_i \cdot C_j)$ là xác định âm, và cho $n_1, \dots, n_m \geq 0$. Chỉ ra rằng $\sum_i n_iC_i$ là ước hữu hiệu duy nhất trong lớp tương đương số của nó. Suy ra rằng $h^0(\sum_i n_iC_i) = 1$. Điều này nói gì về một đường cong có $C^2 < 0$?
:::

::: exercise exr:rrsf-roots {level=2}
Gọi $R$ là tập các lớp $D$ trên $X_6$ với $D^2 = -2$ và $D \cdot K = 0$.

1. Chỉ ra rằng $R$ có $72$ phần tử.
2. Với $D \in R$, đặt $s_D(x) = x + (x \cdot D)D$. Chỉ ra rằng $s_D$ là một tự đẳng cấu của $\operatorname{Pic} X_6$ bảo toàn phép ghép cặp và $K$. Vậy nó hoán vị $27$ lớp của @prop:rrsf-six-points.
3. Với $D = 2L - \sum_i E_i$, ánh xạ $s_D$ làm gì với $27$ lớp này?
:::

::: exercise exr:rrsf-meeting-lines {level=2}
Cho $M_1, \dots, M_m$ là các đường thẳng khác nhau trên một mặt trơn $X \subset \mathbb{P}^3_k$ bậc $d \geq 2$, và giả sử hai đường thẳng bất kỳ trong số đó gặp nhau.

1. Dùng định lý chỉ số để chỉ ra rằng $m \leq d$.
2. Chỉ ra rằng $\sum_i M_i \equiv H$ khi $m = d$, trong đó $H$ là một thiết diện phẳng.
3. Từ đó suy ra điều gì về các đường thẳng đi qua một điểm của một mặt bậc ba trơn?
:::

::: exercise exr:rrsf-trivial-canonical {level=2}
Giả sử $K \sim 0$ và $q = 0$, chẳng hạn $X$ là một mặt bậc bốn trơn trong $\mathbb{P}^3_k$. Cho $C$ là một đường cong trơn liên thông có giống $g$ trên $X$.

1. Chỉ ra rằng $\mathcal{O}_X(C)|_C \cong \omega_C$, $C^2 = 2g - 2$ và $h^0(\mathcal{O}_X(C)) = g + 1$.
2. Giả sử $g = 1$. Chỉ ra rằng có một cấu xạ $X \to \mathbb{P}^1_k$ nhận $C$ làm một thớ.
:::

::: exercise exr:rrsf-rational-point {level=2}
Ở đây mọi đường cong đều trơn, xạ ảnh và nguyên hình học trên $\mathbb{F}_q$.

1. Chỉ ra rằng một đường cong có giống $1$ trên $\mathbb{F}_q$ có một điểm có giá trị trong $\mathbb{F}_q$.
2. Với những $q$ nào thì cận Weil cho ta một điểm như vậy trên mỗi đường cong có giống $2$?
3. Chỉ ra rằng đường cong $y^2 = -(x^3 - x)^2 - 1$ trên $\mathbb{F}_3$, cùng với hai điểm ở vô cực của nó trên $k$, có giống $2$ và không có điểm nào có giá trị trong $\mathbb{F}_3$.
:::

::: exercise exr:rrsf-count {level=2 compute=true}
Viết một chương trình tìm số điểm $N(a, b)$ của $y^2 = x^3 + ax + b$ trên $\mathbb{F}_7$ với mỗi cặp $(a, b)$ mà $4a^3 + 27b^2 \neq 0$.

1. Có bao nhiêu cặp như vậy, và mỗi giá trị xuất hiện bao nhiêu lần? Hãy so sánh với cận Weil.
2. Giải thích số các cặp và tính đối xứng trong bảng.
:::

::: exercise exr:rrsf-lean {level=2 lean=true}
Chứng minh bất đẳng thức của @cor:rrsf-hodge-inequality trong Lean. Giả thiết `index` là khẳng định thứ nhất của định lý chỉ số.

```lean
import Mathlib.Algebra.Module.Hom
import Mathlib.Tactic.Linarith

theorem index_inequality {V : Type*} [AddCommGroup V] (B : V →+ V →+ ℤ)
    (symm : ∀ x y, B x y = B y x) (h : V) (pos : 0 < B h h)
    (index : ∀ y, B y h = 0 → B y y ≤ 0) (x : V) :
    B x x * B h h ≤ B x h ^ 2 := by
  sorry
```

Hãy áp dụng `index` cho `B h h • x - B x h • h`, và tìm `map_sub` và `map_zsmul`.
:::

::: exercise exr:rrsf-del-pezzo {level=3}
Cho $r \leq 6$ và $D = 3L - E_1 - \dots - E_r$ trên $X_r$. Chỉ ra rằng $D$ là dồi dào khi và chỉ khi không có ba điểm nào trong số các điểm nằm trên một đường thẳng và, với $r = 6$, cả sáu điểm không cùng nằm trên một đường conic.
:::

::: exercise exr:rrsf-genus-bound {level=3}

1. Cho $C$ là một đường cong bậc $d$ trên một mặt trơn $X \subset \mathbb{P}^3_k$ bậc $s$. Chỉ ra rằng $2p_a(C) - 2 \leq \frac{d^2}{s} + (s - 4)d$.
2. Cho $s = 3$. Chỉ ra rằng đẳng thức xảy ra khi và chỉ khi $C \sim mH$ với một thiết diện phẳng $H$ và một $m \geq 1$ nào đó.
3. Tìm giá trị lớn nhất mà phần 1 cho phép với $s = 3$ và $d = 5$, và tìm một lớp trên $X_6$ có bậc này và giống số học này.
:::

::: exercise exr:rrsf-two-maps {level=3}
Cho $Y$, $C$, $C'$ là các đường cong xạ ảnh trơn liên thông trên $k$ có các giống lần lượt là $g$, $c$, $c'$. Cho $f : Y \to C$ và $f' : Y \to C'$ là các cấu xạ hữu hạn có các bậc $n$ và $n'$, và giả sử $(f, f')$ là song hữu tỉ lên ảnh của nó trong $C \times C'$.

1. Chỉ ra rằng $g \leq nc + n'c' + (n - 1)(n' - 1)$.
2. Giả sử $g \geq 2$. Chỉ ra rằng hai cấu xạ $f, f' : Y \to \mathbb{P}^1_k$ bậc $2$ chỉ khác nhau một tự đẳng cấu của $\mathbb{P}^1_k$.
:::

::: exercise exr:rrsf-zeta {level=3}
Cho $C$ là một đường cong xạ ảnh trơn, nguyên hình học, có giống $2$ trên $\mathbb{F}_q$. Gọi $N_n$ là số điểm của nó trên $\mathbb{F}_{q^n}$, gọi $A_n$ là số các ước hữu hiệu bậc $n$ trên $C$, và đặt $Z(T) = \sum_{n \geq 0} A_nT^n$.

1. Chỉ ra rằng $Z(T) = \exp\bigl(\sum_{n \geq 1} N_n\frac{T^n}{n}\bigr)$, nên $A_1 = N_1$ và $A_2 = \frac{1}{2}(N_1^2 + N_2)$.
2. Dùng cận Weil để chỉ ra rằng $C$ có một ước bậc $1$. Gọi $h$ là số các lớp bậc $0$. Chỉ ra rằng $A_2 = h + q$, và $A_n = h\frac{q^{n-1} - 1}{q - 1}$ với $n \geq 3$.
3. Chỉ ra rằng $(1 - T)(1 - qT)Z(T) = 1 + aT + bT^2 + qaT^3 + q^2T^4$ với $a = N_1 - q - 1$ và $b = 2q - (q + 1)N_1 + h$. Vậy $N_1$ và $N_2$ xác định mọi $N_n$.
4. Tìm $N_3$ và $N_4$ cho $y^2 = x^5 + 1$ trên $\mathbb{F}_3$, đường cong có $N_1 = 4$ và $N_2 = 10$.
:::

::: exercise exr:rrsf-exceptional {level=3}
Một *đường cong ngoại lệ* trên $X$ là một đường cong $E \cong \mathbb{P}^1_k$ với $E^2 = -1$.

1. Chỉ ra rằng một đường cong $E$ là ngoại lệ khi và chỉ khi $E^2 < 0$ và $K \cdot E < 0$.
2. Giả sử $h^0(nK) > 0$ với một $n \geq 1$ nào đó. Chỉ ra rằng chỉ có hữu hạn đường cong ngoại lệ trên $X$ và hai đường cong ngoại lệ bất kỳ thì rời nhau.
3. Chỉ ra rằng giả thiết trong phần 2 là cần thiết.
:::

::: exercise exr:rrsf-contraction {level=4 source=stacksproject2026}
Cho $E$ là một đường cong ngoại lệ trên $X$. Chứng minh định lý co của Castelnuovo [@stacksproject2026, Tag 0C2I]: có một mặt $Y$ với một điểm đóng $y$ sao cho $X$ là phép nổ của $Y$ tại $y$, và $E$ là đường cong nằm phía trên $y$.

1. Cho $H$ là một ước rất dồi dào với $H^1(X, \mathcal{O}_X(H)) = 0$, đặt $m = H \cdot E$ và $M = H + mE$. Chỉ ra rằng $H^1(X, \mathcal{O}_X(H + iE)) = 0$ với $0 \leq i \leq m$ và $M$ được sinh bởi các lát cắt toàn cục.
2. Gọi $\varphi : X \to \mathbb{P}^N_k$ là cấu xạ cho bởi mọi lát cắt của $M$ và $p = \varphi(E)$. Chỉ ra rằng $\varphi$ là một phép nhúng đóng $X \setminus E \to \mathbb{P}^N_k \setminus \{p\}$.
3. Gọi $Y$ là lược đồ hữu hạn trên $\mathbb{P}^N_k$ với bó đại số $\varphi_\ast\mathcal{O}_X$, gọi $y$ là ảnh của $E$ trong $Y$, và đặt $A = \mathcal{O}_{Y, y}$. Trên $X_A = X \times_Y \operatorname{Spec} A$, chỉ ra rằng $H^1(X_A, \mathcal{O}(-nE)) = 0$ với mọi $n \geq 0$. Suy ra rằng iđêan tối đại của $A$ có hai phần tử sinh.
4. Hoàn thành chứng minh.
:::

## Cùng trao đổi

1. Số $C^2$ được tính mà không di chuyển $C$. Với những đường cong nào trên một mặt mà bạn biết, bạn có thể di chuyển $C$, và khi đó bạn đếm cái gì?
2. Định lý chỉ số đúng trong mọi đặc số, và chứng minh của nó không dùng tôpô. Cái gì thay thế cho tôpô?
3. Chứng minh của cận Weil nói về mặt $C \times C$. Thông tin nào về $C$ nằm trên mặt này mà khó thấy trên đường cong?

Dự án: dùng một chương trình để tìm mọi lớp với $D^2 = -1$ và $K \cdot D = -1$ trên $X_7$ và $X_8$, và vẽ đồ thị của các tích giữa chúng. Gói `examples/G14/surfaces` có các số $56$ và $240$ trong một phép kiểm thử.
