---
title: Phương pháp Newton của Kleinman
source: content/C24-control-theory/06-linear-quadratic-regulator/06-lqrg-kleinman.md
source_hash: "12dc9719"
translator: agent
reviewed_by: ""
---

Bạn có một luật điều khiển $u = K_0 x$ làm ổn định, nhưng nó không tối ưu. Theo @lem:lqrg-lyapunov, chi phí của nó là $(x^0)^{\mathsf T} P_0 x^0$, trong đó $P_0$ là nghiệm của một phương trình tuyến tính. Nếu $P_0$ là ma trận tối ưu thì độ lợi tối ưu sẽ là $-R^{-1} B^{\mathsf T} P_0$. Vậy hãy lấy độ lợi này, tính chi phí của nó, và lặp lại. Mỗi bước giải một phương trình tuyến tính, và không có phương trình bậc hai nào xuất hiện. Năm 1968, Kleinman đã chỉ ra rằng cách làm này cho kết quả đúng, và nó chính là phương pháp Newton cho @eq:lqrg-are.

## Phép lặp

Dữ liệu như trong @sec:lqrg-infinite. Với một ma trận đối xứng $X$, đặt $K_X = -R^{-1} B^{\mathsf T} X$. Với mỗi độ lợi $K$ và mỗi ma trận đối xứng $X$,
$$ (A + BK)^{\mathsf T} X + X (A + BK) = \operatorname{Ric}(X) - Q - K^{\mathsf T} R K + (K - K_X)^{\mathsf T} R (K - K_X) . $$ {#eq:lqrg-any-gain}
Để kiểm tra đẳng thức này, khai triển số hạng cuối với $R K_X = -B^{\mathsf T} X$: nó bằng $K^{\mathsf T} R K + K^{\mathsf T} B^{\mathsf T} X + X B K + X G X$, và vế phải trở thành $A^{\mathsf T} X + X A + K^{\mathsf T} B^{\mathsf T} X + X B K$.

::: definition def:lqrg-kleinman (Phép lặp Kleinman) {lean="none: Mathlib chưa có các hệ điều khiển"}
Cho $K_0$ là một độ lợi với $A + B K_0$ là ma trận Hurwitz. **Phép lặp Kleinman** định nghĩa, với $i = 0, 1, 2, \dots$, ma trận $P_i$ là nghiệm của
$$ (A + B K_i)^{\mathsf T} P_i + P_i (A + B K_i) = -(Q + K_i^{\mathsf T} R K_i) , $$ {#eq:lqrg-kleinman}
và độ lợi tiếp theo $K_{i+1} = K_{P_i} = -R^{-1} B^{\mathsf T} P_i$.
:::

Để phép lặp có nghĩa, mỗi $A + B K_i$ phải là ma trận Hurwitz, để @lem:lqrg-lyapunov cho đúng một $P_i$. Định lý sau chỉ ra điều này.

::: theorem thm:lqrg-kleinman (Phép lặp Kleinman hội tụ) {lean="none: Mathlib chưa có các hệ điều khiển"}
Cho $Q \succeq 0$, $R \succ 0$, và cho $A + B K_0$ là ma trận Hurwitz. Cho $P$ là ma trận của @thm:lqrg-infinite.

1. Mỗi $A + B K_i$ là ma trận Hurwitz, và $P_0 \succeq P_1 \succeq P_2 \succeq \dots \succeq P$.
2. Các $P_i$ hội tụ tới một nghiệm $P_\infty \succeq P$ của @eq:lqrg-are.
3. Nếu $(Q, A)$ phát hiện được thì $P_\infty = P$, và có một hằng số $c$ phụ thuộc vào dữ liệu và vào $K_0$ sao cho $\|P_{i+1} - P\| \le c \, \|P_i - P\|^2$ với mọi $i$.
:::

Hướng chứng minh có bốn ý.

- Với @eq:lqrg-any-gain, độ lợi mới thỏa một phương trình Lyapunov với ma trận cũ $P_i$ và một vế phải nửa xác định âm, nên nó làm ổn định.
- Hiệu $P_i - P_{i+1}$ là nghiệm của một phương trình Lyapunov với vế phải nửa xác định âm, nên dãy giảm theo nghĩa $P_{i+1} \preceq P_i$; mỗi $P_i$ là một chi phí, nên nó luôn nằm trên $P$.
- Giới hạn của các phương trình định nghĩa là @eq:lqrg-are.
- Sai số $\Delta_i = P_i - P$ là nghiệm của một phương trình Lyapunov có vế phải bậc hai theo $\Delta_{i-1}$.

::: proof
Đặt $F_i = A + B K_i$ và $D_i = K_i - K_{i+1}$.

Bước 1: một đẳng thức. Cho $F_i$ là ma trận Hurwitz. Theo @lem:lqrg-lyapunov, $P_i$ tồn tại và $P_i \succeq 0$. Áp dụng @eq:lqrg-any-gain với $X = P_i$ và $K = K_i$, và so sánh với @eq:lqrg-kleinman: điều này cho $\operatorname{Ric}(P_i) = -D_i^{\mathsf T} R D_i$. Áp dụng @eq:lqrg-any-gain với $X = P_i$ và $K = K_{i+1} = K_{P_i}$:
$$ F_{i+1}^{\mathsf T} P_i + P_i F_{i+1} = -Q - K_{i+1}^{\mathsf T} R K_{i+1} - D_i^{\mathsf T} R D_i . $$ {#eq:lqrg-kleinman-identity}

Bước 2: độ lợi mới làm ổn định. Cho $F_{i+1} v = \lambda v$ với $v \ne 0$ và $\operatorname{Re} \lambda \ge 0$. Nhân @eq:lqrg-kleinman-identity với $v^*$ và $v$:
$$ 2 \operatorname{Re} \lambda \; v^* P_i v = -v^* Q v - |R^{1/2} K_{i+1} v|^2 - |R^{1/2} D_i v|^2 . $$
Vế trái lớn hơn hoặc bằng $0$ và vế phải nhỏ hơn hoặc bằng $0$, nên $D_i v = 0$. Khi đó $F_i v = F_{i+1} v + B D_i v = \lambda v$, mâu thuẫn với việc $F_i$ là ma trận Hurwitz. Vậy $F_{i+1}$ là ma trận Hurwitz, và theo quy nạp mọi $F_i$ đều là ma trận Hurwitz.

Bước 3: dãy giảm. Lấy @eq:lqrg-kleinman-identity trừ đi @eq:lqrg-kleinman viết với chỉ số $i + 1$:
$$ F_{i+1}^{\mathsf T} (P_i - P_{i+1}) + (P_i - P_{i+1}) F_{i+1} = -D_i^{\mathsf T} R D_i . $$
Theo @lem:lqrg-lyapunov, $P_i - P_{i+1} \succeq 0$.

Bước 4: cận dưới. Theo @lem:lqrg-lyapunov, $(x^0)^{\mathsf T} P_i x^0$ là chi phí của luật điều khiển $u = K_i x$. Theo @thm:lqrg-infinite, chi phí này lớn hơn hoặc bằng $(x^0)^{\mathsf T} P x^0$. Vậy $P_i \succeq P$. Điều này chứng minh phần 1.

Bước 5: giới hạn. Với mỗi $\xi$, $\xi^{\mathsf T} P_i \xi$ giảm và bị chặn dưới, nên nó hội tụ. Như trong bước 4 của chứng minh của @thm:lqrg-infinite, mỗi phần tử đều hội tụ. Cho $P_\infty$ là giới hạn. Khi đó $P_\infty \succeq P$ và $K_{i+1} \to K_\infty = K_{P_\infty}$. Cho $i \to \infty$ trong @eq:lqrg-kleinman viết với chỉ số $i + 1$. Phương trình giới hạn là @eq:lqrg-any-gain với $X = P_\infty$ và $K = K_{P_\infty}$, trong đó vế trái bằng $-Q - K^{\mathsf T} R K$. Vậy $\operatorname{Ric}(P_\infty) = 0$. Điều này chứng minh phần 2.

Bước 6: tính phát hiện được. Theo @thm:lqrg-detectable, $P$ là nghiệm nửa xác định dương duy nhất, nên $P_\infty = P$. Đặt $\Delta_i = P_i - P \succeq 0$ và $K = K_P$. Vì $\operatorname{Ric}(P) = 0$ và $K_{i+1} - K = -R^{-1} B^{\mathsf T} \Delta_i$, @eq:lqrg-any-gain với $X = P$ cho $F_{i+1}^{\mathsf T} P + P F_{i+1} = -Q - K_{i+1}^{\mathsf T} R K_{i+1} + \Delta_i G \Delta_i$. Lấy @eq:lqrg-kleinman viết với chỉ số $i + 1$ trừ đi đẳng thức này:
$$ F_{i+1}^{\mathsf T} \Delta_{i+1} + \Delta_{i+1} F_{i+1} = -\Delta_i G \Delta_i . $$ {#eq:lqrg-newton-error}

Bước 7: cận bậc hai. Cho $M_{i+1}$ là nghiệm của $F_{i+1} M + M F_{i+1}^{\mathsf T} = -I$. Theo @lem:lqrg-lyapunov áp dụng cho $F_{i+1}^{\mathsf T}$, $M_{i+1} \succeq 0$. Theo @eq:lqrg-newton-error,
$$ \operatorname{tr} \Delta_{i+1} = -\operatorname{tr} \bigl( \Delta_{i+1} (F_{i+1} M_{i+1} + M_{i+1} F_{i+1}^{\mathsf T}) \bigr) = -\operatorname{tr} \bigl( (F_{i+1}^{\mathsf T} \Delta_{i+1} + \Delta_{i+1} F_{i+1}) M_{i+1} \bigr) = \operatorname{tr} (\Delta_i G \Delta_i M_{i+1}) . $$
Với $U, W \succeq 0$ ta có $W^{1/2} U W^{1/2} \preceq \|U\| W$, nên $\operatorname{tr}(U W) \le \|U\| \operatorname{tr} W \le n \|U\| \|W\|$. Chuẩn của một ma trận nửa xác định dương là trị riêng lớn nhất của nó, và trị riêng này nhỏ hơn hoặc bằng vết của ma trận. Vậy
$$ \|\Delta_{i+1}\| \le \operatorname{tr} \Delta_{i+1} \le n \, \|G\| \, \|M_{i+1}\| \, \|\Delta_i\|^2 . $$
Còn phải chặn $\|M_{i+1}\|$. Các độ lợi hội tụ, nên $F_i \to F_\infty = A - GP$, và theo @thm:lqrg-detectable đây là ma trận Hurwitz. Với một ma trận Hurwitz $F$, theo @cor:tp-sylvester ánh xạ tuyến tính $M \mapsto F M + M F^{\mathsf T}$ khả nghịch. Ma trận của nó phụ thuộc liên tục vào $F$, và theo quy tắc Cramer ánh xạ ngược cũng vậy. Vậy $M_{i+1} \to M_\infty$, và $c = n \|G\| \sup_i \|M_{i+1}\|$ hữu hạn.
:::

Vì sao đây là phương pháp Newton? Đạo hàm của $\operatorname{Ric}$ tại $X$ theo hướng $E$ là $(A - GX)^{\mathsf T} E + E (A - GX)$. Bước Newton từ $P_{i-1}$ giải $\operatorname{Ric}(P_{i-1}) + (A - G P_{i-1})^{\mathsf T} (Y - P_{i-1}) + (Y - P_{i-1})(A - G P_{i-1}) = 0$ để tìm $Y$. Ở đây $A - G P_{i-1} = F_i$, và các số hạng không chứa $Y$ ở vế trái cộng lại thành $Q + P_{i-1} G P_{i-1} = Q + K_i^{\mathsf T} R K_i$. Vậy bước này là @eq:lqrg-kleinman, và $Y = P_i$. Phần 3 là tốc độ bậc hai mà phương pháp Newton có trong nhiều bài toán khác.

::: example ex:lqrg-kleinman-scalar (Phương pháp Newton cho một biến trạng thái)
Cho $x' = x + u$ với $q = 3$ và $r = 1$. Nghiệm duy nhất $p \ge 0$ của $2p - p^2 + 3 = 0$ là $p = 3$. Bắt đầu với $k_0 = -2$, nên $A + B k_0 = -1$. Phương trình @eq:lqrg-kleinman có dạng $2 (1 + k_i) p_i = -(3 + k_i^2)$, và $k_{i+1} = -p_i$. Vậy
$$ p_i = \frac{p_{i-1}^2 + 3}{2 (p_{i-1} - 1)} , $$
đây là phương pháp Newton cho $-p^2 + 2p + 3 = 0$. Các giá trị là $p_0 = 3.5$, $p_1 = 3.05$, $p_2 = 3.000609756$ và $p_3 = 3.0000000929$. Các sai số $0.5$, $0.05$, $6.1 \cdot 10^{-4}$ và $9.3 \cdot 10^{-8}$ giảm, như phần 1 nói. Chúng thỏa $p_i - 3 = (p_{i-1} - 3)^2 / (2 (p_{i-1} - 1))$, nên mỗi sai số nằm giữa một phần năm và một phần tư của bình phương sai số trước nó.
:::

Với cây chổi của @ex:lqrg-broom và $\rho = 1$, bắt đầu từ các độ lợi của @ex:stbz-cart-gains cho các nghiệm $-1, -1, -2, -2$. @fig:lqrg-newton cho thấy sai số. Sau bốn bước, sai số là $2 \cdot 10^{-10}$, và sau đó sai số làm tròn của chương trình giải phương trình Lyapunov làm sai số ngừng giảm.

::: figure fig:lqrg-newton {fig=c24-lqrg-newton width=0.7}
Chuẩn Frobenius của $P_i - P$ trong phép lặp Kleinman, theo thang lôgarit. Các chấm: cây chổi trên chiếc xe với $Q = \operatorname{diag}(1, 0, 1, 0)$ và $R = 1$, xuất phát từ các độ lợi của Chương 4 cho các nghiệm $-1, -1, -2, -2$. Các vòng tròn: $x' = x + u$ với $q = 3$, xuất phát từ $k_0 = -2$. Số chữ số đúng tăng gấp đôi sau mỗi bước cho tới mức sai số làm tròn.
:::

```go file=examples/C24/lqr/lqr.go region=kleinman
// Kleinman runs the iteration of thm:lqrg-kleinman from a gain K0 for which
// A + B K0 is Hurwitz. Step i solves the Lyapunov equation
// (A + B K_i)^T P_i + P_i (A + B K_i) = -(Q + K_i^T R K_i) and puts
// K_{i+1} = -R^{-1} B^T P_i. It returns P_0, ..., P_{steps-1}.
func Kleinman(a, b, q, r, k0 linsys.Matrix, steps int) []linsys.Matrix {
    k := k0
    var ps []linsys.Matrix
    for i := 0; i < steps; i++ {
        f := lin(1, a, 1, linsys.Mul(b, k))
        m := lin(1, q, 1, linsys.Mul(linsys.Mul(linsys.Transpose(k), r), k))
        p := lyapunov.LyapunovSolve(f, m)
        ps = append(ps, p)
        k = Gain(b, r, p)
    }
    return ps
}
```

## Khi thiếu một giả thiết

Độ lợi ban đầu $k_0$ phải làm ổn định. Với $x' = x + u$ và $q = 3$, lấy $k_0 = 0$, nên $A + B k_0 = 1$. Phương trình @eq:lqrg-kleinman vẫn có một nghiệm, $p_0 = -1.5$, nhưng nó không phải là một chi phí. Khi đó cùng công thức cho $p_1 = -1.05$ và $p_2 = -1.00061$, và các giá trị hội tụ tới nghiệm kia $-1$ của phương trình bậc hai. Nghiệm này âm, và $A - G(-1) = 2$.

Không có tính phát hiện được thì giới hạn không phải là $P$. Với $x' = x + u$, $q = 0$ và $k_0 = -2$, ta có $p_0 = 4 / 2 = 2$ và lại có $k_1 = -2$. Phép lặp dừng tại nghiệm ổn định hóa $2$, trong khi $P = 0$.

::: check chk:lqrg-kleinman
1. Với $x' = u$, $q = r = 1$ và $k_0 = -2$, hãy tính $p_0$ và $p_1$. Giới hạn là gì?
2. Bước 4 của chứng minh không dùng phép tính nào. Vì sao chi phí của luật điều khiển $u = K_i x$ lớn hơn hoặc bằng $(x^0)^{\mathsf T} P x^0$?
3. Trong @ex:lqrg-kleinman-scalar, hãy chỉ ra từ công thức rằng $p_i > 3$ với mọi $i$ khi $p_0 > 3$.
:::
