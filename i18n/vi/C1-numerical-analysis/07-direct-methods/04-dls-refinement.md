---
title: Tinh chỉnh lặp
source: content/C1-numerical-analysis/07-direct-methods/04-dls-refinement.md
source_hash: "73b1e860"
translator: agent
reviewed_by: ""
---

Nghiệm được tính $\hat{x}$ của một hệ có sai số $e = \hat{x} - x$, và sai số này là nghiệm của một hệ tuyến tính riêng: $Ae = A\hat{x} - b = -r$, trong đó $r = b - A\hat{x}$ là phần dư. Ta đã có các nhân tử của $A$, nên một lần hiệu chỉnh chỉ tốn $O(n^{2})$ flop. Giải $Ad = r$ và thay $\hat{x}$ bởi $\hat{x} + d$. Nếu mọi thứ đều chính xác, một bước sẽ cho $x$. Trong dấu phẩy động, câu hỏi là bước đó được lợi bao nhiêu, và câu trả lời phụ thuộc vào độ chính xác của phần dư.

## Phương pháp

::: definition def:dls-refinement (Tinh chỉnh lặp)
Cho $\hat{L} \hat{U} \approx PA$ là các nhân tử được tính và $x_0$ là một nghiệm được tính của $Ax = b$. Phương pháp **tinh chỉnh lặp** lặp lại, với $k = 0, 1, 2, \dots$:

1. tính phần dư $r_k = b - A x_k$;
2. giải $A d_k = r_k$ với các nhân tử $\hat{L}$ và $\hat{U}$;
3. đặt $x_{k + 1} = x_k + d_k$.
:::

::: lean def:dls-refinement
:::

Trong hàm Go `Refine`, một bước là vòng lặp dưới đây. Cờ `extra` chọn cách tính phần dư: `Residual` tính nó trong độ chính xác làm việc, còn `Residual2` tính nó bằng một phép nhân cộng hợp nhất và một phép cộng không sai số, sao cho nó chính xác đến khoảng gấp đôi độ chính xác làm việc.

```go file=examples/C1/linsys/linsys.go region=refine
for i := 0; i < n; i++ { // r = b - Ax
    if extra {
        r[i] = Residual2(A[i], x, b[i])
    } else {
        r[i] = Residual(A[i], x, b[i])
    }
}
d := f.Solve(r) // solve Ad = r with the old factors
for i := range x {
    x[i] += d[i]
}
```

Phần dư là bước nguy hiểm. Các phần tử của nó là hiệu của các số gần bằng nhau $b_i$ và $(A x_k)_i$, nên trong độ chính xác làm việc nó có sai số tuyệt đối cỡ $u (\lvert b \rvert + \lvert A \rvert \lvert x_k \rvert)$, có thể lớn bằng chính phần dư.

## Sự hội tụ

Định lý sau tách riêng hai nguồn sai số: phép giải với các nhân tử cũ, và phần dư.

::: theorem thm:dls-refinement (Sự hội tụ của tinh chỉnh lặp)
Giả sử lượng hiệu chỉnh được tính thỏa mãn $(A + E_k) d_k = r_k + f_k$, trong đó $r_k = b - A x_k$ là phần dư chính xác, và phép cập nhật $x_{k + 1} = x_k + d_k$ là chính xác. Cho $\lVert \cdot \rVert$ là một chuẩn toán tử, và giả sử $\lVert A^{-1} E_k \rVert \le \eta < \frac{1}{2}$ và $\lVert A^{-1} f_k \rVert \le \varphi$ với mọi $k$. Khi đó các sai số $e_k = x_k - x$ thỏa mãn
$$ \lVert e_{k + 1} \rVert \le \frac{\eta}{1 - \eta} \lVert e_k \rVert + \frac{\varphi}{1 - \eta} , \qquad \limsup_{k \to \infty} \lVert e_k \rVert \le \frac{\varphi}{1 - 2\eta} . $$ {#eq:dls-refinement}
:::

::: proof
Đặt $F = A^{-1} E_k$. Vì $\lVert F \rVert < 1$, ma trận $I + F$ khả nghịch với $\lVert (I + F)^{-1} \rVert \le 1/(1 - \eta)$ theo chuỗi Neumann, và $A + E_k = A(I + F)$. Vì $r_k = -A e_k$,
$$ e_{k + 1} = e_k + d_k = (A + E_k)^{-1} \bigl( (A + E_k) e_k - A e_k + f_k \bigr) = (I + F)^{-1} A^{-1} (E_k e_k + f_k) . $$
Lấy chuẩn: $\lVert e_{k + 1} \rVert \le (\eta \lVert e_k \rVert + \varphi)/(1 - \eta)$. Thừa số $c = \eta/(1 - \eta)$ nhỏ hơn 1 vì $\eta < \frac{1}{2}$. Bằng quy nạp, $\lVert e_k \rVert \le c^{k} \lVert e_0 \rVert + \frac{\varphi}{1 - \eta}(1 + c + \dots + c^{k - 1})$, và tổng này dần tới $\frac{\varphi}{1 - \eta} \cdot \frac{1}{1 - c} = \frac{\varphi}{1 - 2\eta}$.
:::

::: lean thm:dls-refinement
:::

Bây giờ hãy thế các độ lớn vào. Theo @thm:dls-wilkinson, $E_k$ là sai số ngược của một phép giải, nên $\eta \approx \kappa(A) \gamma_{3n} n^{2} \rho_n$, và điều kiện $\eta < \frac{1}{2}$ đòi hỏi $A$ không có điều kiện quá xấu so với độ chính xác. Số hạng $f_k$ là sai số của phần dư.

- Với phần dư trong độ chính xác làm việc, $\lVert A^{-1} f_k \rVert \lesssim u \lVert \lvert A^{-1} \rvert (\lvert b \rvert + \lvert A \rvert \lvert x_k \rvert) \rVert$, đại lượng này có cỡ $\kappa(A) u \lVert x \rVert$. Giới hạn không tốt hơn nghiệm đầu tiên: sai số thuận vẫn ở mức $\kappa u$.
- Với phần dư trong độ chính xác gấp đôi, $f_k$ là phép làm tròn $r_k$ về độ chính xác làm việc cộng với một sai số cỡ $\kappa u^{2}$. Phép làm tròn đó bằng $u \lvert r_k \rvert = u \lvert A e_k \rvert$, thuộc về số hạng $\eta$. Vậy $\varphi$ có cỡ $\kappa(A) u^{2} \lVert x \rVert$, và cùng với phép làm tròn của bước cập nhật, giới hạn có cỡ $u \lVert x \rVert$: nghiệm đúng đến độ chính xác làm việc [@moler1967].

Ví dụ: @fig:dls-refinement chạy cả hai kiểu tinh chỉnh trên $H_8$ của @sec:dls-backward. Phần dư trong độ chính xác làm việc chỉ làm sai số dao động quanh mức $10^{-8}$; phần dư gấp đôi độ chính xác cho nghiệm chính xác đã làm tròn sau hai bước. Mỗi bước tốn $2n^{2}$ flop cho phần dư và $2n^{2}$ cho phép giải, nhỏ so với $\frac{2}{3} n^{3}$ của phép phân tích.

::: figure fig:dls-refinement {fig=c1-dls-refinement width=0.85}
Sai số tương đối của phép tinh chỉnh trên ma trận Hilbert cấp 8, với $b$ là vectơ toàn số một và $\kappa_2 \approx 1.5 \cdot 10^{10}$, theo bước $k$, trên thang lũy thừa của mười. Cả hai lần chạy đều bắt đầu ở sai số $1.0 \cdot 10^{-8}$ của LU với chọn trụ một phần. Với phần dư trong độ chính xác làm việc (màu đen), sai số nằm giữa $10^{-8}$ và $10^{-7}$. Với phần dư trong độ chính xác gấp đôi (màu nhấn), sai số bằng $1.3 \cdot 10^{-16}$ sau một bước và bằng 0 sau hai bước: mọi phần tử đều là nghiệm được làm tròn đúng.
:::

Tinh chỉnh trong độ chính xác làm việc vẫn có ích. Nó không cải thiện sai số thuận, nhưng nó có thể biến một nghiệm có sai số ngược theo từng thành phần kém thành một nghiệm có sai số ngược cỡ $u$; thường một bước là đủ [@higham2002, Chapter 12]. Điều này quan trọng với các bộ giải không ổn định ngược theo từng phần tử, chẳng hạn phép khử với cách chọn trụ kém.

Định lý cũng dùng được theo chiều ngược lại. Ta có thể phân tích $A$ trong một độ chính xác thấp, vốn rẻ trên phần cứng có độ chính xác đơn hoặc nửa nhanh, và tinh chỉnh với các phần dư trong độ chính xác kép. Khi đó $\eta$ có cỡ $\kappa(A) u_{\text{low}}$, và phương pháp hội tụ đến một nghiệm có độ chính xác kép miễn là $\kappa(A) u_{\text{low}}$ nhỏ hơn hẳn $\frac{1}{2}$ [@higham2002, Chapter 12].

Phản ví dụ: với ma trận Hilbert cấp 12, $\kappa_2 \approx 1.7 \cdot 10^{16}$ và $\kappa u > 1$. Khi đó $\eta$ không nhỏ, các lượng hiệu chỉnh được tính có thể không có chữ số đúng nào, và phép tinh chỉnh có thể hoàn toàn không hội tụ.

::: pitfall pit:dls-refinement
Tinh chỉnh với một phần dư được tính trong cùng độ chính xác với các nhân tử không cho thêm chữ số đúng nào, dù ta thực hiện bao nhiêu bước. Để có thêm chữ số, phần dư phải được tính chính xác hơn các nhân tử.
:::

::: check chk:dls-refinement
1. Vì sao một bước tinh chỉnh chỉ tốn $O(n^{2})$ flop?
2. Trong @thm:dls-refinement, giới hạn của sai số là bao nhiêu nếu $\eta = \frac{1}{4}$ và $\varphi = 10^{-16}$?
3. Vì sao phép tinh chỉnh không thể giúp ích khi $\kappa(A) u \ge 1$?
:::
