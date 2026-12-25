---
title: Quá trình Bessel
source: content/P6-stochastic-calculus/03-ito-formula/06-itof-bessel.md
source_hash: "7793c5c0"
translator: agent
reviewed_by: ""
---

Cho $B$ là một chuyển động Brown trong $\mathbb{R}^d$, $d \ge 2$, xuất phát từ $x \ne 0$ (@def:bmc-brownian-rd). Khoảng cách $\lvert B \rvert$ từ nó tới gốc tọa độ tự nó là một quá trình đáng xét, và công thức Itô viết quá trình này dưới dạng nghiệm của một phương trình. Hàm $\lvert x \rvert$ chỉ trơn ở ngoài $0$, nên câu hỏi đầu tiên là $B$ có bao giờ chạm $0$ hay không. Các hàm điều hòa xuyên tâm trả lời câu hỏi này:
$$ \Delta \ln \lvert x \rvert = 0 \;\; (d = 2) , \qquad \Delta \lvert x \rvert^{2 - d} = 0 \;\; (d \ge 3) , $$
trên $\mathbb{R}^d \setminus \{0\}$, như một phép tính ngắn với $\partial_i \lvert x \rvert = x_i / \lvert x \rvert$ cho thấy. Đây là các hàm $h$ của @eq:ctm-radial. Đặt $S_\rho = \inf \{ t : \lvert B_t \rvert = \rho \}$.

::: proposition prop:itof-polar (Các điểm là tập cực)
Cho $d \ge 2$, $0 < a < \lvert x \rvert < b$, và cho $h$ như trên, viết như một hàm của $\lvert y \rvert$. Khi đó
$$ \mathbb{P}_x (S_a < S_b) = \frac{h(b) - h(\lvert x \rvert)}{h(b) - h(a)} , $$ {#eq:itof-annulus}
và hầu chắc chắn $B_t \ne 0$ với mọi $t \ge 0$.
:::

::: proof
Áp dụng @prop:itof-harmonic với $U = \mathbb{R}^d \setminus \{0\}$ và hình vành khăn $D = \{ a < \lvert y \rvert < b \}$, có thời điểm thoát là $\sigma = S_a \wedge S_b$. Mệnh đề đó cho $\sigma < \infty$ hầu chắc chắn và $h(\lvert x \rvert) = \mathbb{E}_x h(\lvert B_\sigma \rvert) = q \, h(a) + (1 - q) \, h(b)$ với $q = \mathbb{P}_x(S_a < S_b)$; từ đó giải ra $q$. Bây giờ cho $a \to 0$ với $b$ cố định. Với $d = 2$, $q = \ln(b/\lvert x \rvert) / \ln(b/a) \to 0$; với $d \ge 3$, $q = (\lvert x \rvert^{2-d} - b^{2-d}) / (a^{2-d} - b^{2-d}) \to 0$. Để chạm $0$ trước $S_b$, quỹ đạo phải chạm mọi mặt cầu bán kính $a$ trước đó, nên $\mathbb{P}_x(B \text{ chạm } 0 \text{ trước } S_b) \le q$ với mọi $a$, và xác suất này bằng $0$. Một quỹ đạo liên tục bị chặn trên $[0, t]$, nên $S_b \to \infty$ khi $b \to \infty$, và $B$ không bao giờ chạm $0$.
:::

Đây là phần 3 của @prop:ctm-recurrence, và @eq:itof-annulus là phần 1 của mệnh đề đó; P4 chứng minh cả hai bằng công thức Dynkin và một hàm cắt, và lập luận ở đây cũng là lập luận đó, viết bằng ngôn ngữ của các martingale địa phương. Điều mà công thức Itô bổ sung là như sau. Vì $B$ ở trong $U = \mathbb{R}^d \setminus \{0\}$, nơi $\lvert x \rvert$ thuộc $C^2$ với $\nabla \lvert x \rvert = x/\lvert x \rvert$ và $\Delta \lvert x \rvert = (d - 1)/\lvert x \rvert$, @thm:itof-ito áp dụng được cho $R = \lvert B \rvert$:
$$ R_t = \lvert x \rvert + W_t + \int_0^t \frac{d - 1}{2 R_s} \, ds , \qquad W_t = \sum_{i=1}^d \int_0^t \frac{B^i_s}{R_s} \, dB^i_s . $$ {#eq:itof-bessel}
$W$ là một martingale địa phương liên tục với $W_0 = 0$, và theo @prop:itoi-stopping (2) cùng $\langle B^i, B^j \rangle_t = \delta_{ij} t$,
$$ \langle W \rangle_t = \sum_{i, j} \int_0^t \frac{B^i_s B^j_s}{R_s^2} \, d\langle B^i, B^j \rangle_s = \int_0^t \sum_i \frac{(B^i_s)^2}{R_s^2} \, ds = t . $$
Mục 4.2 chứng minh rằng một martingale địa phương liên tục với $\langle W \rangle_t = t$ là một chuyển động Brown. Chương này chỉ dùng móc này.

::: definition def:itof-bessel (Quá trình Bessel)
Cho $d \ge 2$ và cho $B$ là một chuyển động Brown trong $\mathbb{R}^d$ xuất phát từ $x \ne 0$. Quá trình $R_t = \lvert B_t \rvert$ là **quá trình Bessel** $d$ chiều xuất phát từ $\lvert x \rvert$. Nó thỏa mãn @eq:itof-bessel, viết là $dR_t = dW_t + \frac{d - 1}{2 R_t} \, dt$. Bình phương $R^2$ của nó là **quá trình Bessel bình phương** $d$ chiều, và theo phần 2 của @ex:itof-powers,
$$ d(R_t^2) = 2 R_t \, dW_t + d \, dt = 2 \sqrt{R_t^2} \, dW_t + d \, dt . $$ {#eq:itof-squared-bessel}
:::

Phương trình $d(\lvert B_t \rvert^2) = 2 \sum_i B^i_t \, dB^i_t + d \, dt$ cũng đúng với $x = 0$ và với $d = 1$, vì $\lvert x \rvert^2$ trơn ở mọi nơi. Độ trôi $(d - 1)/(2R)$ đẩy $R$ ra xa $0$, và lực đẩy này mạnh hơn khi số chiều cao hơn. @fig:itof-bessel vẽ các quỹ đạo với $d = 2$, $3$ và $5$ chạy theo cùng một nhiễu.

::: figure fig:itof-bessel {fig=p6-itof-bessel width=0.95}
Các quá trình Bessel với số chiều $d = 2$, $3$ và $5$ xuất phát từ $R_0 = 1$ trên $[0, 2]$, dựng từ một chuyển động Brown trong $\mathbb{R}^5$: khoảng cách từ $d$ tọa độ đầu của nó tới $0$. Số chiều càng cao thì độ trôi $(d - 1)/(2R)$ ra xa $0$ càng lớn, và không quỹ đạo nào tới $0$. Các đường nét đứt là $\sqrt{1 + d t}$, căn bậc hai của trung bình của $R_t^2$.
:::

::: example ex:itof-annulus (Rời một hình vành khăn trong không gian ba chiều)
Cho $d = 3$, $\lvert x \rvert = 1$, $a = \frac12$ và $b = 4$, với $h(\rho) = 1/\rho$. Theo @eq:itof-annulus,
$$ \mathbb{P}_x(S_{1/2} < S_4) = \frac{h(4) - h(1)}{h(4) - h(\frac12)} = \frac{\frac14 - 1}{\frac14 - 2} = \frac37 = 0.4286 . $$
Đáp số không phụ thuộc vào hướng của $x$. @fig:itof-annulus phác họa tình huống này trong một mặt phẳng đi qua $0$. Gói Go mô phỏng các lần thoát bằng bước đi trên các mặt cầu của @alg:itof-annulus: từ $100000$ quỹ đạo, nó tìm được $0.4290$, với sai số chuẩn $0.0016$. Trong $2$ chiều, cùng hình vành khăn đó cho $\ln 4 / \ln 8 = \frac23$, và trong $5$ chiều nó cho $63/511 = 0.1233$; mặt cầu trong khó đạt tới hơn khi số chiều cao.
:::

::: figure fig:itof-annulus {fig=p6-itof-annulus width=0.55}
Hình phác họa trong mặt phẳng cho @ex:itof-annulus: điểm xuất phát ở khoảng cách $1$ tới $0$, mặt cầu trong bán kính $\frac12$ và mặt cầu ngoài bán kính $4$, cùng một quỹ đạo đạt tới mặt cầu trong trước. Xác suất của biến cố này là $\frac37$ trong $3$ chiều.
:::

::: algorithm alg:itof-annulus (Rời một hình vành khăn bằng bước đi trên các mặt cầu)
Từ một điểm ở khoảng cách $\rho$ tới $0$, hình cầu lớn nhất có tâm tại điểm đó và nằm trong hình vành khăn có bán kính $\min(\rho - a, b - \rho)$. Nhờ tính bất biến quay, quỹ đạo rời hình cầu này tại một điểm phân phối đều trên mặt cầu của nó. Hàm `Annulus` nhảy từ điểm này sang điểm khác theo cách đó, và dừng khi cách một trong hai mặt cầu không quá $10^{-6}$.

```go file=examples/P6/itoformula/itoformula.go region=annulus
for {
    rho := 0.0
    for _, v := range x {
        rho += v * v
    }
    rho = math.Sqrt(rho)
    step := math.Min(rho-a, b-rho) // the radius of the largest ball
    if step < eps {
        if rho-a < b-rho {
            inner++
        }
        break
    }
    var q float64 // a uniform direction from d normals
    for j := 0; j < d; j += 2 {
        u[j], u[j+1] = s.Normals()
    }
    for j := 0; j < d; j++ {
        q += u[j] * u[j]
    }
    q = math.Sqrt(q)
    for j := range x {
        x[j] += step * u[j] / q
    }
}
```
:::

Nghịch đảo của khoảng cách trong ba chiều là @ex:qvs-inverse-norm của Chương 1, và tính chất martingale địa phương của nó được để lại cho mục này.

::: proposition prop:itof-inverse-strict (Nghịch đảo của khoảng cách là một martingale địa phương ngặt)
Cho $d = 3$ và $\lvert x \rvert = 1$. Khi đó $N_t = 1/\lvert B_t \rvert$ là một martingale địa phương liên tục với $N_t = 1 - \sum_i \int_0^t B^i_s \lvert B_s \rvert^{-3} \, dB^i_s$, và cũng là một siêu martingale. Trung bình của nó là $2\Phi(1/\sqrt t) - 1$, nên nó là một martingale địa phương ngặt.
:::

::: proof
Hàm $1/\lvert y \rvert$ thuộc $C^2$ trên $U = \mathbb{R}^3 \setminus \{0\}$ với $\partial_i (1/\lvert y \rvert) = -y_i/\lvert y \rvert^3$, và nó điều hòa ở đó, là trường hợp $d = 3$ của $\lvert y \rvert^{2-d}$. Theo @prop:itof-polar, hầu chắc chắn mọi quỹ đạo ở trong $U$; trên tập có độ đo không mà ở đó điều này không đúng, đặt lại $B$ là hằng. @thm:itof-ito cho công thức của $N$, một tích phân ngẫu nhiên của một quá trình thích nghi liên tục, do đó là một martingale địa phương liên tục; các thời điểm $T_n = \inf \{ t : \lvert B_t \rvert \le 1/n \}$ địa phương hóa nó, với $N^{T_n} \le n$. Vì $N \ge 0$, nó là một siêu martingale theo @prop:qvs-supermartingale. Trung bình của nó là @eq:qvs-inverse-norm-mean, bằng $0.6827$ tại $t = 1$ và $0.3829$ tại $t = 4$. Một martingale có trung bình không đổi, nên $N$ không phải là martingale.
:::

Các quá trình được dừng $N^{T_n}$ là các martingale bị chặn, vậy mà $N$ không phải là martingale. @exr:itof-inverse-l2 cho thấy nhiều hơn: $N$ bị chặn trong $L^2$, do đó khả tích đều, nên ngay cả tính khả tích đều cũng không làm cho một martingale địa phương trở thành martingale. Theo nhận xét ở cuối @sec:itof-exponential, $N = \mathcal{E}(L)$ với $L = -\sum_i \int B^i \lvert B \rvert^{-2} \, dB^i$: một hàm mũ ngẫu nhiên là martingale địa phương ngặt.

::: check chk:itof-bessel
1. Tính $\Delta \lvert x \rvert$ trong $\mathbb{R}^d$ ở ngoài $0$, và kiểm tra độ trôi $(d - 1)/(2R)$ của @eq:itof-bessel.
2. Với $d = 3$, $\lvert x \rvert = 2$, $a = 1$ và $b = 4$, tính $\mathbb{P}_x(S_1 < S_4)$.
:::
