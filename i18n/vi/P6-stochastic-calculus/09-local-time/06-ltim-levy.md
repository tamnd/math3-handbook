---
title: "Định lý Lévy"
source: content/P6-stochastic-calculus/09-local-time/06-ltim-levy.md
source_hash: "8df6eba2"
translator: agent
reviewed_by: ""
---

Công thức Tanaka viết $\lvert B \rvert = W + L^0$, trong đó $W = \int \operatorname{sgn}(B) \, dB$ là một chuyển động Brown. Quá trình $\lvert B \rvert$ luôn không âm, và $L^0$ chỉ đẩy nó lên khi nó ở tại $0$. Bổ đề sau đây chứng tỏ rằng mô tả này xác định $L^0$ từ $W$.

::: lemma lem:ltim-skorokhod (Bổ đề phản xạ Skorokhod)
Cho $y : [0, \infty) \to \mathbb{R}$ liên tục và $y(0) \ge 0$. Tồn tại đúng một cặp $(z, l)$ gồm hai hàm liên tục sao cho

1. $z = y + l$ và $z \ge 0$;
2. $l$ tăng và $l(0) = 0$;
3. $\int_0^\infty \mathbf{1}\{z(s) > 0\} \, dl(s) = 0$.

Cặp này được cho bởi
$$ l(t) = \max\Big( 0, \sup_{s \le t} (-y(s)) \Big) , \qquad z(t) = y(t) + l(t) . $$ {#eq:ltim-skorokhod}
:::

::: proof
*Sự tồn tại.* Hàm $l$ của @eq:ltim-skorokhod liên tục và tăng, $l(0) = \max(0, -y(0)) = 0$, và $z(t) \ge y(t) - y(t) = 0$. Giả sử $z(t) > 0$, tức là $l(t) > -y(t)$. Nhờ tính liên tục, tồn tại $\delta > 0$ sao cho $-y(r) < l(t)$ khi $r \in [t, t + \delta)$, và khi đó $l(s) = \max(l(t), \sup_{t \le r \le s} (-y(r))) = l(t)$ khi $s \in [t, t + \delta)$. Vậy trên mỗi khoảng của tập mở $\{z > 0\}$, hàm liên tục $l$ là hằng số ở ngay bên phải của mọi điểm, do đó là hằng số. Tập mở này là hợp đếm được của các khoảng như vậy, mỗi khoảng có độ đo $0$ đối với $dl$, và đó là điều kiện 3.

*Tính duy nhất.* Gọi $(z', l')$ là một cặp thứ hai, và đặt $w = z - z' = l - l'$. Hàm $w$ liên tục, có biến phân hữu hạn và $w(0) = 0$. Công thức Itô cho $x^2$ và quá trình $w$, có móc bằng $0$, là quy tắc dây chuyền $w(t)^2 = 2 \int_0^t w \, dw$ (@thm:itof-ito). Vậy
$$ w(t)^2 = 2 \int_0^t (z - z') \, dl - 2 \int_0^t (z - z') \, dl' = -2 \int_0^t z' \, dl - 2 \int_0^t z \, dl' \le 0 , $$
vì $z = 0$ ở nơi $l$ tăng và $z' = 0$ ở nơi $l'$ tăng, theo điều kiện 3. Vậy $w = 0$.
:::

@lem:ltim-skorokhod là **bổ đề phản xạ Skorokhod**, và ánh xạ $y \mapsto (z, l)$ là ánh xạ Skorokhod. Nó là ánh xạ Lipschitz đối với chuẩn supremum trên mỗi $[0, t]$, có hằng số $1$ cho $l$ và $2$ cho $z$ (@exr:ltim-skorokhod-lipschitz), nên nó liên tục và đo được trên không gian quỹ đạo. @fig:ltim-skorokhod cho thấy nó trên một quỹ đạo Brown.

::: figure fig:ltim-skorokhod {fig=p6-ltim-skorokhod width=0.75}
Ánh xạ Skorokhod cho $y = 0.3 + W$, trong đó $W$ là một quỹ đạo Brown trên $[0, 1]$: đầu vào $y$ (nét chấm), số hạng đẩy $l$ (nét đứt) và $z = y + l \ge 0$ (nét liền). Số hạng $l$ bằng $0$ cho đến khi $y$ đạt tới $0$ lần đầu, gần $t = 0.34$, và nó chỉ tăng khi $z = 0$. Tại $t = 1$, $l = -\min y = 1.1947$.
:::

::: algorithm alg:ltim-skorokhod (Ánh xạ Skorokhod)
Hàm `Skorokhod` tính @eq:ltim-skorokhod dọc theo một dãy $y_0 \ge 0, y_1, \ldots$ bằng một cực đại tích lũy.

```go file=examples/P6/localtime/localtime.go region=skorokhod
m := 0.0
for k, v := range y {
    m = math.Max(m, -v)
    l[k] = m
    z[k] = v + m
}
```
:::

::: theorem thm:ltim-levy (Định lý Lévy)
Cho $B$ là một chuyển động Brown xuất phát từ $0$, $S_t = \max_{s \le t} B_s$, và $L^0$ là thời gian địa phương của nó tại $0$. Hai quá trình $(S_t - B_t, S_t)_{t \ge 0}$ và $(\lvert B_t \rvert, L^0_t)_{t \ge 0}$ có cùng phân phối. Nói riêng, $L^0_t$, $S_t$ và $\lvert B_t \rvert$ có cùng phân phối với mỗi $t$.
:::

::: proof
Đặt $W = \int \operatorname{sgn}(B) \, dB$, một chuyển động Brown theo @ex:bdg-sgn-bm. Theo @thm:ltim-tanaka, $\lvert B \rvert = W + L^0$, trong đó $\lvert B \rvert \ge 0$, $L^0$ liên tục và tăng từ $0$, và $L^0$ chỉ tăng khi $\lvert B \rvert = 0$. Vậy $(\lvert B \rvert, L^0)$ là cặp của @lem:ltim-skorokhod cho $y = W$, và theo tính duy nhất,
$$ L^0_t = \sup_{s \le t} (-W_s) , \qquad \lvert B_t \rvert = W_t + \sup_{s \le t} (-W_s) , $$
vì $W_0 = 0$. Đặt $\beta = -W$, một chuyển động Brown có cực đại tích lũy $\sup_{s \le t} \beta_s = L^0_t$. Khi đó $(\lvert B \rvert, L^0) = (\max \beta - \beta, \max \beta)$: đó chính là ánh xạ đo được cho $(S - B, S)$ từ $B$, nay áp dụng cho chuyển động Brown $\beta$. Vậy hai cặp có cùng phân phối. Khẳng định cuối suy ra từ @cor:ctm-maximum, phần 2.
:::

Chứng minh cho thấy nhiều hơn sự bằng nhau về phân phối: $L^0_t$ là cực đại tích lũy của chuyển động Brown $-\int_0^t \operatorname{sgn}(B_s) \, dB_s$. @fig:ltim-levy so sánh hai cặp trên một quỹ đạo.

::: figure fig:ltim-levy {fig=p6-ltim-levy width=0.95 panels=2}
(a) Cặp $(\lvert B \rvert, L^0)$ trên quỹ đạo của @ex:ltim-one-path. (b) Cặp $(S' - \beta, S')$, trong đó $\beta = -\int \operatorname{sgn}(B) \, dB$ và $S'$ là cực đại tích lũy của nó. Chứng minh của @thm:ltim-levy cho thấy hai cặp bằng nhau. Trên lưới, chúng khác nhau không quá $0.0085$.
:::

::: example ex:ltim-levy-probability (Thời gian địa phương vượt quá $1$)
Theo @thm:ltim-levy và @cor:ctm-maximum, $\mathbb{P}(L^0_1 > 1) = \mathbb{P}(S_1 > 1) = \mathbb{P}(\lvert B_1 \rvert > 1) = 2 (1 - \Phi(1)) = 0.3173$. Gói Go sinh $20000$ quỹ đạo với $1024$ bước trên $[0, 1]$. Các tổng của @alg:ltim-tanaka vượt quá $1$ ở một tỉ lệ $0.3145$ trong số các quỹ đạo, và các cực đại trên lưới vượt quá $1$ ở một tỉ lệ $0.3090$; sai số chuẩn là $0.0033$. Tỉ lệ thứ nhất cách $0.3173$ chưa đến một sai số chuẩn. Tỉ lệ thứ hai thấp hơn giá trị này $2.5$ sai số chuẩn: cực đại trên lưới bỏ sót các đỉnh nằm giữa các điểm lưới.
:::

::: definition def:ltim-reflected (Chuyển động Brown phản xạ)
Cho $x \ge 0$ và $W$ là một chuyển động Brown xuất phát từ $0$. Quá trình $Z = x + W + l$, trong đó $(Z, l)$ là cặp của @lem:ltim-skorokhod cho $y = x + W$, là **chuyển động Brown phản xạ** xuất phát từ $x$.
:::

Theo chứng minh của @thm:ltim-levy, $\lvert B \rvert$ là một chuyển động Brown phản xạ xuất phát từ $0$, và $L^0$ là số hạng đẩy của nó. Khi điểm xuất phát là $x > 0$, $\lvert x + B \rvert$ là một chuyển động Brown phản xạ xuất phát từ $x$ (@exr:ltim-reflected-start). Hàm `Reflected` của gói áp dụng @alg:ltim-skorokhod cho một quỹ đạo Brown.

::: check chk:ltim-levy
1. Tính cặp của @lem:ltim-skorokhod cho $y(t) = 1 - t$.
2. $L^0_1$ và $S_1$ có cùng phân phối. Chúng có bằng nhau hầu chắc chắn không?
:::
