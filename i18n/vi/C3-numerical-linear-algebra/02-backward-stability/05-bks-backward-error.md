---
title: Sai số ngược của một hệ tuyến tính
source: content/C3-numerical-linear-algebra/02-backward-stability/05-bks-backward-error.md
source_hash: "864a2ba9"
translator: agent
reviewed_by: ""
---

Một chương trình trả về $y$ làm nghiệm của $Ax = b$. Nghiệm đó tốt đến mức nào? Sai số $x - y$ là không biết được, vì $x$ không biết được. Nhưng phần dư $r = b - Ay$ tính được, và nó trả lời một câu hỏi khác: $y$ là nghiệm chính xác với dữ liệu gần đó nào? Mục này tìm thay đổi nhỏ nhất như vậy theo hai cách đo thay đổi. Cả hai câu trả lời đều là các công thức tường minh theo $r$.

## Sai số ngược theo chuẩn

::: definition def:bks-normwise-backward-error (Sai số ngược theo chuẩn) {lean="none: a definition for the analysis of rounding errors, as in A2"}
Cho $A$ cỡ $n \times n$, $b \in \mathbb{R}^n$ và $y \in \mathbb{R}^n$, và cho $E$ và $f$ là một ma trận và một vectơ dung sai. **Sai số ngược theo chuẩn** của $y$ là
$$ \eta_{E, f}(y) = \min \{ \varepsilon : (A + \Delta A) y = b + \Delta b , \ \lVert \Delta A \rVert \le \varepsilon \lVert E \rVert , \ \lVert \Delta b \rVert \le \varepsilon \lVert f \rVert \} . $$ {#eq:bks-eta-def}
Ta viết $\eta(y)$ cho lựa chọn thông thường $E = A$ và $f = b$.
:::

[[normwise-backward-error|Sai số ngược theo chuẩn]] đo các thay đổi của $A$ so với $\lVert A \rVert$ và các thay đổi của $b$ so với $\lVert b \rVert$. Lựa chọn $f = 0$ không cho phép thay đổi $b$, và $E = I$ đo các thay đổi tuyệt đối của $A$. J. Rigal và J. Gaches đã tìm ra công thức [@rigal1967].

::: theorem thm:bks-rigal-gaches (Rigal và Gaches) {lean="none: the theorem is proved over the reals in the text; the book ties no Lean proof to it"}
Cho chuẩn ma trận là chuẩn toán tử của một chuẩn vectơ, cho $\lVert E \rVert \, \lVert y \rVert + \lVert f \rVert > 0$, và cho $r = b - Ay$. Khi đó
$$ \eta_{E, f}(y) = \frac{\lVert r \rVert}{\lVert E \rVert \, \lVert y \rVert + \lVert f \rVert} . $$ {#eq:bks-rigal-gaches}
:::

::: proof
Phương trình $(A + \Delta A) y = b + \Delta b$ tương đương với $r = \Delta A \, y - \Delta b$. Cho $\Delta A$ và $\Delta b$ thỏa nó với các cận của @eq:bks-eta-def. Khi đó $\lVert r \rVert \le \lVert \Delta A \rVert \, \lVert y \rVert + \lVert \Delta b \rVert \le \varepsilon (\lVert E \rVert \, \lVert y \rVert + \lVert f \rVert)$. Vậy $\varepsilon$ ít nhất bằng vế phải $\eta$ của @eq:bks-rigal-gaches.

Bây giờ ta chứng minh rằng $\eta$ đạt được. Nếu $y = 0$, lấy $\Delta A = 0$ và $\Delta b = -r$. Ngược lại, cho $z$ là một vectơ đối ngẫu của $y$ (@def:cond-dual-norm), với $z^{\mathsf T} y = \lVert y \rVert$ và $\lVert z \rVert_D = 1$, và cho $\sigma = \lVert E \rVert \, \lVert y \rVert + \lVert f \rVert$. Đặt
$$ \Delta A = \frac{\lVert E \rVert}{\sigma} \, r z^{\mathsf T} , \qquad \Delta b = -\frac{\lVert f \rVert}{\sigma} \, r . $$
Khi đó $\Delta A \, y - \Delta b = (\lVert E \rVert \, \lVert y \rVert + \lVert f \rVert) r / \sigma = r$. Theo @lem:cond-rank-one, $\lVert \Delta A \rVert = \lVert E \rVert \, \lVert r \rVert \, \lVert z \rVert_D / \sigma = \eta \lVert E \rVert$, và $\lVert \Delta b \rVert = \eta \lVert f \rVert$.
:::

Chứng minh cho dữ liệu gần nhất một cách tường minh: một thay đổi hạng một ở $A$ và một bội của $r$ ở $b$. Một bộ giải ổn định ngược, theo nghĩa chuẩn, là một bộ giải luôn trả về $y$ với $\eta(y) \le c u$. Khi đó @eq:cond-perturbation của Chương 1 chặn sai số thuận:
$$ \frac{\lVert x - y \rVert}{\lVert x \rVert} \le \frac{2 \eta(y) \kappa(A)}{1 - \eta(y) \kappa(A)} \qquad (\eta(y) \kappa(A) < 1) . $$ {#eq:bks-eta-forward}

## Sai số ngược theo thành phần

Thước đo theo chuẩn cho phép một thay đổi chạm vào bất kỳ phần tử nào của $A$, kể cả một phần tử bằng không hay một phần tử rất nhỏ. Sai số làm tròn không làm vậy: chúng thay đổi mỗi phần tử một lượng tương đối nhỏ. Thước đo theo thành phần tôn trọng điều này.

::: definition def:bks-componentwise-backward-error (Sai số ngược theo thành phần) {lean="none: a definition for the analysis of rounding errors, as in A2"}
Cho $E \ge 0$ là một ma trận $n \times n$ và $f \ge 0$ là một vectơ. **Sai số ngược theo thành phần** của $y$ là
$$ \omega_{E, f}(y) = \min \{ \varepsilon : (A + \Delta A) y = b + \Delta b , \ \lvert \Delta A \rvert \le \varepsilon E , \ \lvert \Delta b \rvert \le \varepsilon f \} , $$ {#eq:bks-omega-def}
hoặc $\infty$ nếu không có $\varepsilon$ nào như vậy. Ta viết $\omega(y)$ cho lựa chọn thông thường $E = \lvert A \rvert$ và $f = \lvert b \rvert$.
:::

Với $E = \lvert A \rvert$, một phần tử bằng không của $A$ vẫn bằng không, nên một ma trận $A$ thưa hoặc có cấu trúc giữ nguyên mẫu của nó. [[componentwise-backward-error|Sai số ngược theo thành phần]] cũng có một công thức, của W. Oettli và W. Prager [@oettli1964].

::: theorem thm:bks-oettli-prager (Oettli và Prager) {lean="none: the theorem is proved over the reals in the text; the book ties no Lean proof to it"}
Cho $r = b - Ay$. Khi đó
$$ \omega_{E, f}(y) = \max_{i} \frac{\lvert r_i \rvert}{(E \lvert y \rvert + f)_i} , $$ {#eq:bks-oettli-prager}
trong đó $0/0$ được tính là 0, và một thương $\xi/0$ với $\xi \ne 0$ được tính là $\infty$.
:::

::: proof
Như trước, điều kiện là $r = \Delta A \, y - \Delta b$. Nếu $\lvert \Delta A \rvert \le \varepsilon E$ và $\lvert \Delta b \rvert \le \varepsilon f$, thì theo từng phần tử
$$ \lvert r \rvert \le \lvert \Delta A \rvert \, \lvert y \rvert + \lvert \Delta b \rvert \le \varepsilon (E \lvert y \rvert + f) . $$
Vậy $\varepsilon$ ít nhất bằng mỗi thương trong @eq:bks-oettli-prager. Nếu một thương là $\xi/0$ với $\xi \ne 0$, không có $\varepsilon$ nào tồn tại. Ngược lại, cho $\omega$ là giá trị lớn nhất, cho $D_1$ là ma trận đường chéo với các phần tử $d_i = r_i/(E \lvert y \rvert + f)_i$, hoặc $d_i = 0$ khi $r_i = 0$, và cho $D_2 = \operatorname{diag}(\operatorname{sign} y_j)$, sao cho $D_2 y = \lvert y \rvert$. Đặt
$$ \Delta A = D_1 E D_2 , \qquad \Delta b = -D_1 f . $$
Khi đó $\Delta A \, y - \Delta b = D_1 (E \lvert y \rvert + f) = r$, vì $d_i (E \lvert y \rvert + f)_i = r_i$ ở mỗi hàng. Ngoài ra $\lvert \Delta A \rvert \le \lvert D_1 \rvert E \le \omega E$ và $\lvert \Delta b \rvert \le \omega f$.
:::

Bạn đồng hành của $\omega(y)$ là số điều kiện theo thành phần của Chương 1. Theo @eq:cond-componentwise-bound với $\varepsilon = \omega(y)$,
$$ \frac{\lVert x - y \rVert_\infty}{\lVert x \rVert_\infty} \le \frac{2 \omega(y) \operatorname{cond}(A, x)}{1 - \omega(y) \operatorname{cond}(A)} \qquad (\omega(y) \operatorname{cond}(A) < 1) . $$ {#eq:bks-omega-forward}
Vì $\operatorname{cond}(A, x) \le \kappa_\infty(A)$ theo @eq:cond-order, một $\omega(y)$ nhỏ cho một bảo đảm tốt hơn một $\eta(y)$ nhỏ.

## Tính hai số này

::: algorithm alg:bks-backward-error (Các sai số ngược của một nghiệm xấp xỉ)
1. $r \leftarrow b - Ay$
2. $\eta \leftarrow \lVert r \rVert_\infty / (\lVert A \rVert_\infty \lVert y \rVert_\infty + \lVert b \rVert_\infty)$
3. $w \leftarrow \lvert A \rvert \, \lvert y \rvert + \lvert b \rvert$
4. $\omega \leftarrow \max_i \lvert r_i \rvert / w_i$, với $0/0 = 0$ và $\xi/0 = \infty$
5. trả về $\eta$ và $\omega$
:::

Các hàm `NormwiseBackwardError` và `ComponentwiseBackwardError` của gói `fpa` thực hiện các dòng 1 và 2, và các dòng 1, 3 và 4.

```go file=examples/C3/fpa/fpa.go region=eta
r := Residual(A, y, b)
return mat.NormInfVec(r) / (A.NormInf()*mat.NormInfVec(y) + mat.NormInfVec(b))
```

```go file=examples/C3/fpa/fpa.go region=omega
r := Residual(A, y, b)
ay := make([]float64, len(y))
for j, v := range y {
    ay[j] = math.Abs(v)
}
den := A.Abs().MulVec(ay)
w := 0.0
for i := range r {
    d := den[i] + math.Abs(b[i])
    switch {
    case r[i] == 0:
    case d == 0:
        return math.Inf(1)
    default:
        w = math.Max(w, math.Abs(r[i])/d)
    }
}
return w
```

Phần dư được tính bằng dấu phẩy động, nên nó có một sai số khoảng $\gamma_{n + 1} (\lvert A \rvert \, \lvert y \rvert + \lvert b \rvert)$ theo @prop:bks-dot-order, vì mỗi $r_i$ là một tích trong độ dài $n + 1$. Do đó với $n$ vừa phải, các giá trị của $\omega$ gần $u$ chỉ chính xác tới bậc độ lớn của chúng. Như vậy là đủ cho một phép kiểm tra.

Ví dụ: cho $A$ có các hàng $(1, 2)$ và $(3, 4)$, cho $b = (3, 7)$, sao cho $x = (1, 1)$, và cho $y = (1.01, 0.99)$. Khi đó $Ay = (2.99, 6.99)$ và $r = (0.01, 0.01)$. Trong chuẩn $\infty$, $\lVert A \rVert_\infty = 7$, nên $\eta(y) = 0.01/(7 \cdot 1.01 + 7) = 0.01/14.07 \approx 7.11 \cdot 10^{-4}$. Vectơ $\lvert A \rvert \, \lvert y \rvert + \lvert b \rvert$ là $(5.99, 13.99)$, nên $\omega(y) = 0.01/5.99 \approx 1.67 \cdot 10^{-3}$. Phép thử `TestBackwardErrors` tính cả hai giá trị. Sai số thuận $\lVert x - y \rVert_\infty / \lVert x \rVert_\infty = 0.01$ nằm trong cận @eq:bks-eta-forward với $\kappa_\infty(A) = 21$.

## Một hệ có tỉ lệ xấu

Phép khử Gauss với chọn trụ một phần có sai số ngược theo chuẩn nhỏ trong thực hành, nhưng sai số ngược theo thành phần của nó có thể lớn. Lấy
$$ A = \begin{bmatrix} 1 & 1 & \frac12 \\ 1 & e & e \\ \frac12 & e & 2e \end{bmatrix} , \qquad x = (e, 1, 1) , \qquad b = Ax , $$ {#eq:bks-eps-family}
với $e = 10^{-k}$. Hai hàng cuối rất nhỏ trừ ở cột thứ nhất, và phép khử trộn chúng với cột đó. @fig:bks-oettli-prager cho thấy kết quả: $\eta(y) \le 0.4 u$ với mọi $k$, trong khi $\omega(y)$ tăng như $u/e$. Một bước tinh chỉnh lặp (@def:dls-refinement), trong cùng độ chính xác, đưa $\omega$ trở lại khoảng $u$ với $k \le 8$.

::: figure fig:bks-oettli-prager {fig=c3-bks-oettli-prager width=0.95}
Các sai số ngược của nghiệm của @eq:bks-eps-family được tính bằng phép khử với chọn trụ một phần trong độ chính xác kép, theo $e = 10^{-k}$. Sai số theo chuẩn $\eta$ luôn nhỏ hơn $u$. Sai số theo thành phần $\omega$ tăng gần theo đường $u/e$ và đạt $3.8 \cdot 10^{12} u$ tại $e = 10^{-14}$. Sau một bước tinh chỉnh, $\omega$ khoảng $u$ với $e \ge 10^{-8}$ và tăng với $e$ nhỏ hơn.
:::

Phép thử `TestBackwardErrors` ghi lại các giá trị: $\omega = 149u$ với $e = 10^{-3}$, $7.54 \cdot 10^6 u$ với $e = 10^{-8}$ và $3.76 \cdot 10^{12} u$ với $e = 10^{-14}$, trong khi $\eta \le 0.394 u$. Sau một lần tinh chỉnh, $\omega \le 0.993 u$ với $e \ge 10^{-8}$. Với $e$ nhỏ hơn, một bước không còn đủ, và Chương 3 nghiên cứu khi nào phép tinh chỉnh hội tụ. Vậy một phần dư nhỏ theo chuẩn không chứng minh được một sai số ngược theo thành phần nhỏ. Phép kiểm tra cho một câu trả lời tính được nên khớp với các sai số trong dữ liệu: dùng $\eta$ khi dữ liệu được biết tới một chuẩn, dùng $\omega$ khi mỗi phần tử được biết tới một độ chính xác tương đối.

::: check chk:bks-backward-error
1. Với ví dụ $2 \times 2$, hãy tìm $\Delta A$ và $\Delta b$ của chứng minh của @thm:bks-oettli-prager, và kiểm tra rằng $(A + \Delta A) y = b + \Delta b$.
2. Chứng minh rằng $\eta_{A, 0}(y) \ge \eta_{A, b}(y)$ và $\omega(y) \ge \eta(y)$ trong chuẩn $\infty$. Khi nào $\omega(y) = \infty$?
3. Một bộ giải trả về $y$ với $\omega(y) = 2u$ cho một ma trận với $\operatorname{cond}(A, x) = 100$ và $\kappa_\infty(A) = 10^{12}$. Bạn có thể nói gì về sai số của $y$ trong độ chính xác kép?
:::
