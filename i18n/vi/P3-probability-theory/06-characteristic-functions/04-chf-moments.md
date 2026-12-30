---
title: Mômen và đạo hàm
source: content/P3-probability-theory/06-characteristic-functions/04-chf-moments.md
source_hash: "d5fc8de2"
translator: agent
reviewed_by: ""
---

Cho $X$ có phân phối mũ với kỳ vọng $1$, nên $\varphi(t) = 1/(1 - it)$. Lấy đạo hàm như với một phân thức thực: $\varphi'(t) = i/(1 - it)^2$ và $\varphi''(t) = 2i^2/(1 - it)^3$. Tại $t = 0$, ta được $\varphi'(0) = i$ và $\varphi''(0) = -2$. So sánh chúng với các mômen $\mathbb{E} X = 1$ và $\mathbb{E} X^2 = 2$: ta có $\varphi'(0) = i \, \mathbb{E} X$ và $\varphi''(0) = i^2 \, \mathbb{E} X^2$. Một cách hình thức, hãy lấy đạo hàm $\mathbb{E}[e^{itX}]$ dưới dấu kỳ vọng: mỗi lần lấy đạo hàm lại đưa ra một thừa số $iX$. Mục này làm cho quy tắc đó trở nên chính xác, và việc này cần một cận chặt cho các đa thức Taylor của $e^{ix}$.

## Hai cận cho hàm mũ

Với $x$ thực và $n \ge 0$, đặt
$$ R_n(x) = e^{ix} - \sum_{k=0}^{n} \frac{(ix)^k}{k!} . $$
Chương trình Go tính $\lvert R_n(x) \rvert$ với $n = 1$ và $2$, và so sánh nó với số nhỏ hơn trong hai số $\lvert x \rvert^{n+1} / (n + 1)!$ và $2 \lvert x \rvert^n / n!$:

| $x$ | $0.1$ | $0.5$ | $1$ | $2$ | $4$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\lvert R_1(x) \rvert$ | $0.00500$ | $0.12413$ | $0.48626$ | $1.78749$ | $5.03604$ | $7.10361$ |
| cận với $n = 1$ | $0.00500$ | $0.125$ | $0.5$ | $2$ | $8$ | $16$ |
| $\lvert R_2(x) \rvert$ | $0.00017$ | $0.02074$ | $0.16357$ | $1.23714$ | $7.93117$ | $31.64094$ |
| cận với $n = 2$ | $0.00017$ | $0.02083$ | $0.16667$ | $1.33333$ | $10.66667$ | $64$ |

Gần $0$, cận thứ nhất gần như chính xác. Với $x$ lớn, cận thứ hai nhỏ hơn: nó tăng như $x^n$ chứ không như $x^{n+1}$, vì $e^{ix}$ luôn nằm trên đường tròn đơn vị trong khi đa thức tăng lên. @fig:chf-taylor vẽ sai số và hai cận.

::: figure fig:chf-taylor {fig=p3-chf-taylor width=1.0 panels=2}
Sai số $\lvert R_n(x) \rvert$ của đa thức Taylor của $e^{ix}$ (nét liền) với (a) $n = 1$ và (b) $n = 2$, so với các cận $x^{n+1}/(n + 1)!$ (nét đứt) và $2x^n/n!$ (nét chấm). Sai số luôn nằm dưới cận nhỏ hơn trong hai cận.
:::

::: proposition prop:chf-taylor-bound (Cận Taylor cho $e^{ix}$)
Với $x$ thực và $n \ge 0$,
$$ \lvert R_n(x) \rvert \le \min\Big( \frac{\lvert x \rvert^{n+1}}{(n + 1)!} , \frac{2 \lvert x \rvert^n}{n!} \Big) . $$
:::

::: proof
Trước hết ta chứng minh, bằng quy nạp theo $n$, rằng
$$ R_n(x) = \frac{i^{n+1}}{n!} \int_0^x (x - s)^n e^{is} \, ds . $$ {#eq:chf-taylor-remainder}
Tích phân của các hàm phức được lấy cho phần thực và phần ảo, và $\int_0^x$ có nghĩa là $-\int_x^0$ khi $x < 0$. Với $n = 0$, vế phải là $i \int_0^x e^{is} \, ds = e^{ix} - 1 = R_0(x)$, vì $e^{is}$ có đạo hàm $i e^{is}$ (@lem:chf-complex-exp). Giả sử @eq:chf-taylor-remainder đúng với $n$. Tích phân từng phần cho
$$ \int_0^x (x - s)^n e^{is} \, ds = \frac{x^{n+1}}{n + 1} + \frac{i}{n + 1} \int_0^x (x - s)^{n+1} e^{is} \, ds . $$
Nhân với $i^{n+1}/n!$. Số hạng đầu trở thành $(ix)^{n+1}/(n + 1)!$, nên
$$ R_{n+1}(x) = R_n(x) - \frac{(ix)^{n+1}}{(n + 1)!} = \frac{i^{n+2}}{(n + 1)!} \int_0^x (x - s)^{n+1} e^{is} \, ds . $$
Vì $\lvert e^{is} \rvert = 1$, @eq:chf-taylor-remainder cho $\lvert R_n(x) \rvert \le \frac{1}{n!} \big\lvert \int_0^x \lvert x - s \rvert^n \, ds \big\rvert = \frac{\lvert x \rvert^{n+1}}{(n + 1)!}$.

Với cận thứ hai, cho $n \ge 1$. Vì $\frac{i^n}{(n - 1)!} \int_0^x (x - s)^{n-1} \, ds = \frac{(ix)^n}{n!}$, đẳng thức @eq:chf-taylor-remainder với $n - 1$ cho
$$ R_n(x) = R_{n-1}(x) - \frac{(ix)^n}{n!} = \frac{i^n}{(n - 1)!} \int_0^x (x - s)^{n-1} (e^{is} - 1) \, ds . $$
Với $\lvert e^{is} - 1 \rvert \le 2$, đại lượng này không vượt quá $\frac{2}{(n - 1)!} \cdot \frac{\lvert x \rvert^n}{n} = \frac{2 \lvert x \rvert^n}{n!}$. Với $n = 0$, $\lvert R_0(x) \rvert = \lvert e^{ix} - 1 \rvert \le 2$.
:::

::: lean prop:chf-taylor-bound
:::

## Mômen cho đạo hàm

::: theorem thm:chf-moments (Mômen và các đạo hàm của hàm đặc trưng)
Cho $n \ge 1$ và $\mathbb{E} \lvert X \rvert^n < \infty$. Khi đó:

1. $\varphi$ có $n$ đạo hàm liên tục, và $\varphi^{(k)}(t) = \mathbb{E}\big[(iX)^k e^{itX}\big]$ với $k \le n$, nên $\varphi^{(k)}(0) = i^k \, \mathbb{E} X^k$;
2. khi $t \to 0$,
$$ \varphi(t) = \sum_{k=0}^{n} \frac{(it)^k}{k!} \mathbb{E} X^k + o(\lvert t \rvert^n) ; $$
3. chính xác hơn, với mọi $t$ thực,
$$ \Big\lvert \varphi(t) - \sum_{k=0}^{n} \frac{(it)^k}{k!} \mathbb{E} X^k \Big\rvert \le \lvert t \rvert^n \, \mathbb{E}\Big[ \min\Big( \frac{\lvert t \rvert \lvert X \rvert^{n+1}}{(n + 1)!} , \frac{2 \lvert X \rvert^n}{n!} \Big) \Big] . $$
:::

::: proof
Vì $\lvert x \rvert^k \le 1 + \lvert x \rvert^n$ với $k \le n$, mọi mômen $\mathbb{E} \lvert X \rvert^k$ với $k \le n$ đều hữu hạn.

Phần 1. Dùng quy nạp theo $k$. Giả sử $\varphi^{(k)}(t) = \mathbb{E}[(iX)^k e^{itX}]$ với $k < n$. Đạo hàm theo $t$ của $(ix)^k e^{itx}$ là $(ix)^{k+1} e^{itx}$, có môđun không vượt quá $\lvert x \rvert^{k+1}$. Hàm bao này không phụ thuộc $t$, và $\mathbb{E} \lvert X \rvert^{k+1} < \infty$. Vậy @thm:mct-parameter-derivative, áp dụng cho phần thực và phần ảo, cho $\varphi^{(k+1)}(t) = \mathbb{E}[(iX)^{k+1} e^{itX}]$. Cùng hàm bao đó và @thm:mct-parameter-continuity chỉ ra rằng mỗi $\varphi^{(k)}$ liên tục.

Phần 3. Đặt $x = tX$ trong @prop:chf-taylor-bound rồi lấy kỳ vọng. Theo @lem:chf-modulus, vế trái không vượt quá $\mathbb{E} \lvert R_n(tX) \rvert$, và cận của @prop:chf-taylor-bound cho vế phải.

Phần 2. Đặt $M_t = \min\big( \lvert t \rvert \lvert X \rvert^{n+1}/(n + 1)! , 2 \lvert X \rvert^n / n! \big)$. Khi đó $M_t \le 2 \lvert X \rvert^n / n!$, một biến khả tích, và $M_t \to 0$ tại mỗi điểm khi $t \to 0$. Theo định lý hội tụ bị trội (@thm:mct-dominated), $\mathbb{E} M_t \to 0$, nên cận của phần 3 là $o(\lvert t \rvert^n)$.
:::

::: lean thm:chf-moments
:::

Hai cận trong phần 3 phục vụ những mục đích khác nhau. Cận thứ nhất cần $\mathbb{E} \lvert X \rvert^{n+1} < \infty$ và cho sai số cấp $\lvert t \rvert^{n+1}$. Cận thứ hai chỉ cần mômen bậc $n$, và giá trị nhỏ hơn trong hai cận là thứ mà chứng minh định lý Lindeberg ở chương sau sử dụng.

::: corollary cor:chf-second-order (Khai triển bậc hai)
Nếu $\mathbb{E} X = 0$ và $\mathbb{E} X^2 = \sigma^2 < \infty$, thì
$$ \varphi(t) = 1 - \frac{\sigma^2 t^2}{2} + o(t^2) \qquad (t \to 0) , $$
và $\big\lvert \varphi(t) - 1 + \frac{\sigma^2 t^2}{2} \big\rvert \le t^2 \, \mathbb{E}\big[ \min\big( \lvert t \rvert \lvert X \rvert^3 / 6 , X^2 \big) \big]$ với mọi $t$.
:::

::: proof
Đây là @thm:chf-moments với $n = 2$.
:::

::: lean cor:chf-second-order
:::

Với phân phối đều trên $[-\sqrt{3}, \sqrt{3}]$, có kỳ vọng $0$ và phương sai $1$, hàm đặc trưng là $\sin(\sqrt{3} t) / (\sqrt{3} t)$. Tại $t = 0.1$, nó bằng $0.995007$, và $1 - t^2/2 = 0.995$.

## Chiều đảo sai với mômen bậc lẻ

Phân phối Cauchy chuẩn tắc có $\mathbb{E} \lvert X \rvert = \infty$, và $e^{-\lvert t \rvert}$ không có đạo hàm tại $0$: đạo hàm phải bằng $-1$ và đạo hàm trái bằng $1$. Vậy việc không có mômen bậc nhất thể hiện ra trong $\varphi$. Theo chiều ngược lại, @exr:chf-second-derivative chỉ ra rằng nếu $\varphi''(0)$ tồn tại thì $\mathbb{E} X^2 < \infty$. Điều tương tự đúng với mọi bậc chẵn. Với bậc lẻ thì điều này sai: có những phân phối với $\mathbb{E} \lvert X \rvert = \infty$ mà hàm đặc trưng khả vi tại $0$ [@durrett2019].

::: check chk:chf-moments
1. Dùng @thm:chf-moments để tìm $\mathbb{E} X$ và $\mathbb{E} X^2$ với $X$ có phân phối Poisson với kỳ vọng $\lambda$.
2. Phần nào của @prop:chf-taylor-bound nhỏ hơn tại $x = 0.1$ và $n = 1$, và phần nào tại $x = 8$?
3. $1 - t^4$ có thể là hàm đặc trưng gần $t = 0$ của một phân phối có phương sai hữu hạn không?
:::
