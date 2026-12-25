---
title: "Hàm Lagrange tăng cường"
source: content/C4-optimization/09-interior-point/02-ipm-augmented.md
source_hash: "43d18135"
translator: agent
reviewed_by: ""
---

Phương pháp phạt đưa sai số ràng buộc $h(x_\rho) \approx \nu^* / \rho$ về không bằng cách làm cho $\rho$ lớn. Nếu biết $\nu^*$, thay vào đó ta có thể dịch chuyển hàm phạt, và một $\rho$ cố định là đủ.

::: definition def:ipm-augmented-lagrangian (Hàm Lagrange tăng cường)
Với bài toán cực tiểu hóa $f(x)$ với ràng buộc $h(x) = 0$, **hàm Lagrange tăng cường** với tham số phạt $\rho > 0$ là
$$ L_\rho(x, \nu) = f(x) + \langle \nu, h(x) \rangle + \frac{\rho}{2} \lVert h(x) \rVert^2 . $$ {#eq:ipm-augmented}
:::

::: lean def:ipm-augmented-lagrangian
:::

Nó là hàm Lagrange @eq:kkt-lagrange-function cộng với hàm phạt bậc hai. Gradient của nó theo $x$ là $\nabla f(x) + J(x)^{\mathsf T} (\nu + \rho h(x))$. Vậy nếu $x_+$ cực tiểu hóa $L_\rho(\cdot, \nu)$ thì $x_+$ thỏa mãn điều kiện Lagrange với nhân tử $\nu + \rho h(x_+)$, và chỉ có ràng buộc $h(x_+) = 0$ là có thể không thỏa. Điều này gợi ý phép cập nhật các nhân tử.

::: algorithm alg:ipm-multipliers (Phương pháp nhân tử) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ và $h$ cùng các đạo hàm của chúng, một điểm xuất phát $x_0$, một nhân tử đầu tiên $\nu_0$, một tham số phạt $\rho > 0$ và một số vòng $N$.
1. đặt $x = x_0$ và $\nu = \nu_0$
2. với $k = 0, 1, \dots, N - 1$:
3. | cực tiểu hóa $L_\rho(\cdot, \nu)$ bằng Newton tắt dần từ $x$, và đặt $x$ bằng điểm cực tiểu
4. | đặt $\nu = \nu + \rho \, h(x)$
5. trả về $x$ và $\nu$
:::

Hàm `Multipliers` trong `examples/C4/interior/` có thân vòng lặp

```go file=examples/C4/interior/penalty.go region=multipliers
tr := minimize(Augmented(f, h, nu, rho), x) // minimize L_ρ(·, ν)
x = tr.X
next := make([]float64, len(h))
for i := range h {
    next[i] = nu[i] + rho*h[i].F(x) // the multiplier update
}
nu = next
```

Trong ví dụ của @sec:ipm-penalty, điểm cực tiểu của $L_\rho(\cdot, \nu)$ là $x = y = (\rho - \nu)/(2 + 2\rho)$, nên $h = -(\nu + 1)/(1 + \rho)$ và phép cập nhật cho
$$ \nu_{k+1} + 1 = \frac{\nu_k + 1}{1 + \rho} . $$
Sai số của nhân tử giảm theo hệ số cố định $1 + \rho$ sau mỗi vòng. Với $\rho = 1$ và $\nu_0 = 0$ ta được $\nu_k = -1 + 2^{-k}$, và với $\rho = 10$ sai số là $11^{-k}$ (`TestMultipliers`). @fig:ipm-multipliers cho thấy cả hai trường hợp. Phương pháp phạt với $\rho = 10$ dừng ở sai số ràng buộc $h = -1/11$, trong khi phương pháp nhân tử với cùng $\rho$ đó đạt tới $10^{-8}$ sau tám vòng.

::: figure fig:ipm-multipliers {fig=c4-ipm-multipliers width=0.8}
Sai số $\nu_k + 1$ của phương pháp nhân tử cho $x^2 + y^2$ với ràng buộc $x + y = 1$, từ $\nu_0 = 0$, trên thang lôgarit. Với $\rho = 1$ sai số giảm một nửa sau mỗi vòng, và với $\rho = 10$ nó giảm theo hệ số $11$.
:::

## Leo đối ngẫu

Phép cập nhật có một ý nghĩa theo ngôn ngữ của Chương 4. Cho
$$ d_\rho(\nu) = \inf_x L_\rho(x, \nu) $$
là hàm đối ngẫu của bài toán "cực tiểu hóa $f(x) + \frac\rho2 \lVert h(x) \rVert^2$ với ràng buộc $h(x) = 0$", bài toán này có cùng tập nghiệm với bài toán ban đầu. Theo đối ngẫu yếu (@thm:ldual-weak), $d_\rho(\nu) \le p^*$ với mọi $\nu$.

::: proposition prop:ipm-multipliers-dual-ascent (Phép cập nhật là một bước leo đối ngẫu)
Nếu $x_\nu$ cực tiểu hóa $L_\rho(\cdot, \nu)$ thì với mọi $\nu'$
$$ d_\rho(\nu') \le d_\rho(\nu) + \langle h(x_\nu), \nu' - \nu \rangle . $$
Vậy $h(x_\nu)$ là một trên gradient của hàm lõm $d_\rho$ tại $\nu$, và phép cập nhật $\nu_+ = \nu + \rho \, h(x_\nu)$ là một bước có độ dài $\rho$ theo hướng đó.
:::

::: proof
Vì $L_\rho$ afin theo $\nu$, ta có $d_\rho(\nu') \le L_\rho(x_\nu, \nu') = L_\rho(x_\nu, \nu) + \langle h(x_\nu), \nu' - \nu \rangle = d_\rho(\nu) + \langle h(x_\nu), \nu' - \nu \rangle$.
:::

::: lean prop:ipm-multipliers-dual-ascent
:::

Trong ví dụ, $d_\rho$ là một hàm bậc hai lõm với đạo hàm $h(x_\nu) = -(\nu + 1)/(1 + \rho)$, nên đạo hàm cấp hai của nó là $-1/(1 + \rho)$. Bước $\rho$ theo gradient để lại hệ số $1 - \rho/(1 + \rho) = 1/(1 + \rho)$ của sai số. Một $\rho$ lớn hơn làm $d_\rho$ phẳng hơn và phép leo nhanh hơn, trong khi các bài toán con có điều kiện xấu hơn theo @prop:ipm-penalty-conditioning. Một $\rho$ vừa phải cho hội tụ nhanh với các bài toán con có điều kiện tốt. Đây là lý do phương pháp thành công trong thực hành.

Với các bất đẳng thức $g_i(x) \le 0$, các nhân tử $\lambda_i$ phải luôn không âm, và phép cập nhật trở thành $\lambda_i \leftarrow \max(0, \lambda_i + \rho \, g_i(x))$ [@nocedal2006, Section 17.4]. Phương pháp nhân tử cũng dẫn tới phương pháp nhân tử hướng luân phiên (ADMM) của @sec:prox-admm, phương pháp này cực tiểu hóa $L_\rho$ theo từng khối biến.

::: check chk:ipm-augmented
Với bài toán "cực tiểu hóa $x^2$ với ràng buộc $x = 1$", tìm điểm cực tiểu của $L_\rho(\cdot, \nu)$, và chứng tỏ rằng phương pháp nhân tử cho $\nu_{k+1} + 2 = (\nu_k + 2)/(1 + \rho/2)$. Với $\rho = 2$, từ $\nu_0 = 0$ cần bao nhiêu vòng để đưa sai số xuống dưới $10^{-6}$?
:::
