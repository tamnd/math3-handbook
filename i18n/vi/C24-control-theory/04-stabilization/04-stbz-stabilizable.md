---
title: Các hệ ổn định hóa được
source: content/C24-control-theory/04-stabilization/04-stbz-stabilizable.md
source_hash: "80d295f8"
translator: agent
reviewed_by: ""
---

Thường thì ta không cần mọi đa thức, chỉ cần một đa thức Hurwitz. Lấy
$$ A = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} , \qquad b = \begin{bmatrix} 1 \\ 0 \end{bmatrix} . $$
Cặp này không điều khiển được, và nghiệm $-1$ của @sec:stbz-ackermann ở yên chỗ cũ với mọi độ lợi. Nhưng nghiệm này vô hại. Độ lợi $K = (-2, 0)$ cho $A + bK = \operatorname{diag}(-1, -1)$, là một ma trận Hurwitz. Nếu dấu của phần tử thứ hai trên đường chéo là $+1$, thì nghiệm $1$ sẽ ở yên thay vào đó, và không độ lợi nào giúp được.

## Định nghĩa và bốn tiêu chuẩn

::: definition def:stbz-stabilizable (Cặp ổn định hóa được) {lean="none: chưa có kế hoạch gắn với Lean"}
Cặp $(A, B)$ với $A \in \mathbb{R}^{n \times n}$ và $B \in \mathbb{R}^{n \times m}$ là **ổn định hóa được** nếu có một $K \in \mathbb{R}^{m \times n}$ sao cho $A + BK$ là một ma trận Hurwitz.
:::

Tính chất này gọi là **tính ổn định hóa được**. Một cặp điều khiển được thì ổn định hóa được theo @thm:stbz-pole-placement: lấy $p(s) = (s + 1)^n$. Định lý tiếp theo cho ba tiêu chuẩn khác. Trong điều kiện cuối của nó, chấp nhận được có nghĩa là theo @def:fbck-admissible trên khoảng $[0, \infty)$ với $U = \mathbb{R}^m$.

::: theorem thm:stbz-stabilizable (Các tiêu chuẩn của tính ổn định hóa được) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $A \in \mathbb{R}^{n \times n}$ với $n \ge 1$ và $B \in \mathbb{R}^{n \times m}$. Các điều sau tương đương.

(a) Cặp $(A, B)$ ổn định hóa được.

(b) $\operatorname{rank}_{\mathbb{C}} [\lambda I - A, B] = n$ với mỗi $\lambda \in \mathbb{C}$ có $\operatorname{Re} \lambda \ge 0$.

(c) Trong phép phân tích @eq:ctrb-decomposition của @thm:ctrb-decomposition, khối $A_{22}$ là một ma trận Hurwitz hoặc có cỡ $0$.

(d) Với mỗi $x^0 \in \mathbb{R}^n$ có một điều khiển chấp nhận được $u$ trên $[0, \infty)$ sao cho nghiệm của $x' = Ax + Bu$, $x(0) = x^0$, thỏa $x(t) \to 0$ khi $t \to \infty$.
:::

Điều kiện (d) cho phép một điều khiển khác nhau với mỗi điểm xuất phát, và điều khiển đó không cần đến từ một luật điều khiển. Điều kiện (a) đòi hỏi một độ lợi dùng được cho mọi điểm xuất phát cùng một lúc. Vậy định lý nói rằng đòi hỏi yếu kéo theo đòi hỏi mạnh.

Hướng chứng minh là một vòng gồm bốn bước.

1. Từ (a) tới (d): luật điều khiển $u = Kx$ cho, với mỗi điểm xuất phát, một điều khiển liên tục đưa $x$ về $0$.
2. Từ (d) tới (b): một vectơ riêng trái $q$ với $qB = 0$ ứng với một trị riêng có $\operatorname{Re} \lambda \ge 0$ cho $q x(t) = e^{\lambda t} q x^0$ với mọi điều khiển.
3. Từ (b) tới (c): theo câu thứ nhất của @thm:ctrb-hautus, các trị riêng của $A_{22}$ là các $\lambda$ tại đó hạng bị giảm.
4. Từ (c) tới (a): đặt các nghiệm của phần điều khiển được theo @thm:stbz-pole-placement và không thay đổi $A_{22}$.

::: proof
(a) kéo theo (d). Cho $A + BK$ là Hurwitz và $x^0 \in \mathbb{R}^n$. Đặt $x(t) = e^{(A + BK) t} x^0$ và $u(t) = K x(t)$. Điều khiển $u$ liên tục, nên nó đo được và bị chặn trên mỗi khoảng bị chặn, và nó chấp nhận được. Ta có $x' = (A + BK) x = Ax + Bu$ và $x(0) = x^0$, nên $x$ là nghiệm ứng với điều khiển này. Theo @cor:jor-stability, $e^{(A + BK) t} \to 0$, nên $x(t) \to 0$.

(d) kéo theo (b). Giả sử (b) sai với một $\lambda$ nào đó có $\operatorname{Re} \lambda \ge 0$. Theo @thm:ctrb-hautus có một hàng phức $q \ne 0$ với $qA = \lambda q$ và $qB = 0$. Viết $q = a + ib$ với các hàng thực $a$ và $b$. Một trong hai hàng này khác $0$, nên có một $x^0$ thực với $q x^0 \ne 0$: lấy $x^0 = a^{\mathsf T}$ nếu $a \ne 0$, và $x^0 = b^{\mathsf T}$ trong trường hợp còn lại. Cho $u$ là một điều khiển chấp nhận được bất kỳ và $x$ là nghiệm xuất phát từ $x^0$. Hàm $h(t) = q x(t)$ liên tục tuyệt đối, và với hầu hết mọi $t$
$$ h'(t) = q A x(t) + q B u(t) = \lambda h(t) . $$
Vậy $e^{-\lambda t} h(t)$ liên tục tuyệt đối với đạo hàm bằng $0$ hầu khắp nơi, và nó là hằng. Do đó $h(t) = e^{\lambda t} q x^0$ và $|q x(t)| = e^{t \operatorname{Re} \lambda} |q x^0| \ge |q x^0| > 0$ với mọi $t \ge 0$. Khi đó $x(t)$ không tiến tới $0$, với bất kỳ điều khiển nào. Điều này mâu thuẫn với (d).

(b) kéo theo (c). Nếu $r = n$, khối $A_{22}$ có cỡ $0$. Trong trường hợp còn lại, cho $\mu$ là một trị riêng của $A_{22}$. Theo câu thứ nhất của @thm:ctrb-hautus, hạng của $[\mu I - A, B]$ nhỏ hơn $n$, nên (b) cho $\operatorname{Re} \mu < 0$. Vậy $A_{22}$ là Hurwitz.

(c) kéo theo (a). Cho $S$ là ma trận cho @eq:ctrb-decomposition, với $(A_{11}, B_1)$ điều khiển được và có cỡ $r$. Nếu $r = 0$, thì $B = 0$ và $A = A_{22}$ là Hurwitz, nên $K = 0$ dùng được. Nếu $r \ge 1$, thì @thm:stbz-pole-placement cho một $K_1$ thực với $\chi_{A_{11} + B_1 K_1} = (s + 1)^r$. Đặt $K = [K_1, 0] S^{-1}$. Khi đó $KS = [K_1, 0]$, và
$$ S^{-1} (A + BK) S = \begin{bmatrix} A_{11} + B_1 K_1 & A_{12} \\ 0 & A_{22} \end{bmatrix} . $$
Các trị riêng của nó là $-1$ và các trị riêng của $A_{22}$, nếu có. Tất cả đều có phần thực âm, nên $A + BK$ là Hurwitz.
:::

Vectơ $q$ trong chứng minh là phức, nhưng điểm xuất phát $x^0$ và độ lợi $K$ là thực, đúng như phải thế.

::: example ex:stbz-stabilizable-test (Áp dụng tiêu chuẩn bằng tay)
Cho
$$ A = \begin{bmatrix} 1 & 1 \\ 0 & -2 \end{bmatrix} , \qquad b = \begin{bmatrix} 1 \\ 0 \end{bmatrix} . $$
Với $\lambda = 1$, ma trận $[\lambda I - A, b]$ có các hàng $(0, -1, 1)$ và $(0, 3, 0)$, có hạng $2$. Với mọi $\lambda$ khác có $\operatorname{Re} \lambda \ge 0$, hai cột đầu đã độc lập, vì $\det(\lambda I - A) = (\lambda - 1)(\lambda + 2) \ne 0$. Vậy cặp này ổn định hóa được theo (b). Ở đây $Ab = b$, nên $\mathcal{C}(A, b)$ có hạng $1$, và cặp này không điều khiển được. Với $K = (k_1, k_2)$ ta được $\det(sI - A - bK) = (s - 1 - k_1)(s + 2)$, và $k_1 = -3$ cho nghiệm kép $-2$.
:::

## Một độ lợi từ ma trận Gram

Với một cặp điều khiển được, có một độ lợi hoàn toàn không cần đến đa thức nào. Nó dùng ma trận Gram của cặp $(-A, B)$, theo ký hiệu của @def:ctrb-gramian.

::: proposition prop:stbz-kleinman-bass (Một độ lợi làm ổn định từ ma trận Gram) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $(A, B)$ điều khiển được, cho $T > 0$, và cho
$$ V_T = \int_0^T e^{-As} B B^{\mathsf T} e^{-A^{\mathsf T} s} \, ds . $$ {#eq:stbz-vt}
Khi đó $V_T$ xác định dương, và $K = -B^{\mathsf T} V_T^{-1}$ làm $A + BK$ thành một ma trận Hurwitz.
:::

::: proof
Ma trận $V_T$ là ma trận Gram $W_T$ của cặp $(-A, B)$. Các cột của $(-A)^k B$ là các cột của $A^k B$ sai khác một dấu, nên $\mathcal{C}(-A, B)$ có cùng hạng với $\mathcal{C}(A, B)$, cụ thể là $n$. Theo @thm:ctrb-kalman, $V_T$ khả nghịch. Theo @eq:ctrb-gramian-form, $v^{\mathsf T} V_T v \ge 0$ với mỗi $v$ thực, và $v^{\mathsf T} V_T v = 0$ sẽ cho $V_T v = 0$, vì $V_T$ đối xứng và nửa xác định dương, rồi cho $v = 0$, vì $V_T$ khả nghịch. Vậy $V_T$ xác định dương.

Đặt $G(s) = e^{-As} B B^{\mathsf T} e^{-A^{\mathsf T} s}$ và $E = G(T)$. Khi đó $G'(s) = -A G(s) - G(s) A^{\mathsf T}$, và lấy tích phân trên $[0, T]$ cho $E - B B^{\mathsf T} = -A V_T - V_T A^{\mathsf T}$, tức là
$$ A V_T + V_T A^{\mathsf T} = B B^{\mathsf T} - E . $$
Vì $BK V_T = -B B^{\mathsf T}$ và $V_T K^{\mathsf T} B^{\mathsf T} = -B B^{\mathsf T}$, với $F = A + BK$ đẳng thức này trở thành
$$ F V_T + V_T F^{\mathsf T} = -B B^{\mathsf T} - E . $$ {#eq:stbz-kb}
Vế phải nửa xác định âm nhưng không nhất thiết xác định âm, nên @thm:lyap-equation không áp dụng trực tiếp được. Thay vào đó ta lập luận với một vectơ riêng. Cho $\lambda$ là một trị riêng của $F$, và cho $w \ne 0$ là một hàng phức với $wF = \lambda w$. Vì $F$ thực, $F^{\mathsf T} w^* = \bar\lambda w^*$, trong đó $w^*$ là chuyển vị liên hợp. Nhân @eq:stbz-kb với $w$ ở bên trái và với $w^*$ ở bên phải:
$$ 2 \operatorname{Re} \lambda \cdot w V_T w^* = -|wB|^2 - |w e^{-AT} B|^2 \le 0 . $$
Viết $w^* = a + ib$ với $a$ và $b$ thực. Khi đó $w V_T w^* = a^{\mathsf T} V_T a + b^{\mathsf T} V_T b > 0$, nên $\operatorname{Re} \lambda \le 0$. Nếu $\operatorname{Re} \lambda = 0$, thì $wB = 0$, nên $wA = wF - wBK = \lambda w$. Vậy $\lambda$ là một trị riêng của $A$ và $\operatorname{rank}_{\mathbb{C}} [\lambda I - A, B] < n$, trái với @thm:ctrb-hautus. Do đó $\operatorname{Re} \lambda < 0$ với mỗi trị riêng của $F$.
:::

::: example ex:stbz-kleinman-double (Lại là bộ tích phân kép)
Với $x_1' = x_2$, $x_2' = u$ ta có $e^{-As} b = (-s, 1)$, nên
$$ V_T = \begin{bmatrix} T^3/3 & -T^2/2 \\ -T^2/2 & T \end{bmatrix} , \qquad \det V_T = \frac{T^4}{12} . $$
Khi đó $K = -b^{\mathsf T} V_T^{-1} = -(6/T^2, 4/T)$, và $\det(sI - A - bK) = s^2 + (4/T) s + 6/T^2$, với các nghiệm $(-2 \pm i\sqrt{2})/T$. Với $T = 1$ luật điều khiển là $u = -6 x_1 - 4 x_2$. Một $T$ ngắn hơn cho các nghiệm nhanh hơn và các độ lợi lớn hơn. Với hệ vô hướng $x' = ax + u$ có $a \ne 0$, ta được $V_T = (1 - e^{-2aT}) / (2a)$ và $a + K = -a \coth(aT)$, là số âm với cả hai dấu của $a$.
:::

```go file=examples/C24/stabilize/stabilize.go region=kleinman
// KleinmanBass returns K = -B^T V_T^{-1} of prop:stbz-kleinman-bass, where
// V_T is the Gramian of the pair (-A, B) on [0, T].
func KleinmanBass(a, b linsys.Matrix, T float64) linsys.Matrix {
    v := linsys.GramianBlock(linsys.Scale(-1, a), b, T)
    n, m := len(a), len(b[0])
    k := linsys.New(m, n)
    for j := 0; j < m; j++ {
        col := make([]float64, n)
        for i := range col {
            col[i] = b[i][j]
        }
        w := linsys.Solve(v, col) // V_T is symmetric, so row j of K is -w^T
        for i := range w {
            k[j][i] = -w[i]
        }
    }
    return k
}
```

## Khi thiếu một giả thiết

Mệnh đề này cần tính điều khiển được, chứ không chỉ tính ổn định hóa được. Với $A = \operatorname{diag}(1, -1)$ và $b = e_1$, cặp này ổn định hóa được, nhưng $e^{-As} b = (e^{-s}, 0)$, nên $V_T$ có hàng thứ hai bằng $0$ và không có nghịch đảo. Định lý cần $\operatorname{Re} \lambda \ge 0$ trong (b) chứ không phải mọi $\lambda$: cặp ở đầu mục này không thỏa tiêu chuẩn hạng tại $\lambda = -1$ mà vẫn ổn định hóa được. Với $A = \operatorname{diag}(1, 1)$ và $b = e_1$, tiêu chuẩn không thỏa mãn tại $\lambda = 1$, và không độ lợi nào, cũng không điều khiển nào, đưa được $x_2(t) = e^t x_2(0)$ về $0$.

::: check chk:stbz-stabilizable
1. Cặp $A = \begin{bmatrix} 0 & 1 \\ 0 & 1 \end{bmatrix}$, $b = e_1$ có ổn định hóa được không? Dùng tiêu chuẩn (b).
2. Tìm độ lợi của @prop:stbz-kleinman-bass cho bộ tích phân kép với $T = 2$ và đa thức của vòng kín của nó.
3. Với $A = \operatorname{diag}(1, -1)$ và $b = e_1$, tìm một số $c$ sao cho điều khiển $u(t) = c e^{-t}$ đưa nghiệm xuất phát từ $x^0$ về $0$ khi $t \to \infty$. Luật điều khiển $u = Kx$ nào cho cùng điều khiển đó với mọi điểm xuất phát?
:::
