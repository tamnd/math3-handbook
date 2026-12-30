---
title: Hai lời hứa về hàm sinh mômen
source: content/P3-probability-theory/06-characteristic-functions/06-chf-mgf.md
source_hash: "2e86c8b6"
translator: agent
reviewed_by: ""
---

Tập P1 đã dùng hai sự kiện về hàm sinh mômen và để lại chứng minh của chúng cho chương này: hàm sinh mômen xác định phân phối (@thm:mgf-uniqueness), và sự hội tụ của các hàm sinh mômen cho hội tụ theo phân phối (@thm:mgf-continuity). Mục này chứng minh cả hai bằng hàm đặc trưng. Trước hết, một ví dụ cho thấy vì sao hàm sinh mômen phải hữu hạn gần $0$ và vì sao riêng các mômen là không đủ.

## Cặp song sinh có cùng các mômen

::: example ex:chf-lognormal-twins (Hai phân phối có cùng các mômen)
Cho $f(x) = \frac{1}{x \sqrt{2\pi}} e^{-(\log x)^2/2}$ với $x > 0$ là hàm mật độ lôga chuẩn, và cho $a = \frac12$. Theo lập luận của @ex:gf-lognormal, hàm
$$ g(x) = f(x) \big( 1 + a \sin(2\pi \log x) \big) $$
cũng là một hàm mật độ, và nó có cùng các mômen $\mathbb{E} X^k = e^{k^2/2}$ với $k = 0, 1, 2, \ldots$ Chương trình Go tính các mômen của $g$ bằng công thức trung điểm theo $y = \log x$, với $200000$ bước trên $[-30, 30]$. Với $k = 0, \ldots, 4$, nó được $1$, $1.648721$, $7.389056$, $90.017131$ và $2980.957987$, đúng bằng $e^{k^2/2}$ tới sáu chữ số thập phân. Thế nhưng $f \ne g$.
:::

@fig:chf-lognormal vẽ hai hàm mật độ này.

::: figure fig:chf-lognormal {fig=p3-chf-lognormal width=1.0 panels=2}
(a) Hàm mật độ lôga chuẩn $f$ và bản song sinh $g = f \cdot (1 + \frac12 \sin(2\pi \log x))$ của nó, có cùng các mômen. (b) Cũng hai phân phối đó cho $Y = \log X$: hàm mật độ chuẩn tắc và cũng hàm mật độ đó nhân với $1 + \frac12 \sin(2\pi y)$.
:::

Phân phối lôga chuẩn có $M(t) = \infty$ với mọi $t > 0$, vì $e^{tx}$ tăng nhanh hơn tốc độ giảm của $f(x)$. Vậy @thm:mgf-uniqueness không áp dụng được. Hàm đặc trưng cho thấy điều gì đi sai. Chuỗi Taylor của nó tại $0$ là $\sum_k (it)^k e^{k^2/2} / k!$, và với mọi $t \ne 0$, các số hạng của chuỗi đều không dần tới $0$, vì $e^{k^2/2}$ tăng nhanh hơn $k!$. Chuỗi này có bán kính hội tụ $0$, nên các mômen không thể dựng lại $\varphi$. Hai phân phối có các hàm đặc trưng khác nhau, theo @thm:chf-uniqueness, với cùng các đạo hàm tại $0$.

## Tính duy nhất

::: proposition prop:chf-mgf-uniqueness (Hàm sinh mômen xác định phân phối)
Cho $h > 0$, và cho $M_X(t) = \mathbb{E} e^{tX} < \infty$ khi $\lvert t \rvert < h$. Khi đó:

1. tại mọi $t_0$ thực, $\varphi_X$ bằng tổng chuỗi Taylor của nó, $\varphi_X(t_0 + y) = \sum_{k=0}^{\infty} \varphi_X^{(k)}(t_0) \, y^k / k!$ khi $\lvert y \rvert < h$;
2. nếu thêm $M_Y = M_X$ trên $(-h, h)$, thì $X$ và $Y$ có cùng phân phối.

Phần 2 chứng minh @thm:mgf-uniqueness.
:::

::: proof
1. Với $0 \le s < h$, $e^{s \lvert X \rvert} \le e^{sX} + e^{-sX}$, nên $\mathbb{E} e^{s \lvert X \rvert} \le M_X(s) + M_X(-s) < \infty$. Vì $\lvert x \rvert^k \le k! \, s^{-k} e^{s \lvert x \rvert}$, mọi mômen của $X$ đều hữu hạn, và @thm:chf-moments cho $\varphi_X^{(k)}(t_0) = \mathbb{E}[(iX)^k e^{it_0 X}]$. Cố định $y$ với $\lvert y \rvert < h$. Theo @eq:chf-exp-series và @lem:chf-complex-exp,
$$ e^{i(t_0 + y)X} = \sum_{k=0}^{\infty} e^{it_0 X} \frac{(iyX)^k}{k!} , $$
và mỗi tổng riêng có môđun không quá $\sum_k \lvert yX \rvert^k / k! = e^{\lvert y \rvert \lvert X \rvert}$, một biến khả tích. Theo định lý hội tụ bị trội (@thm:mct-dominated), áp dụng cho phần thực và phần ảo, ta có thể lấy kỳ vọng theo từng số hạng:
$$ \varphi_X(t_0 + y) = \sum_{k=0}^{\infty} \frac{y^k}{k!} \mathbb{E}\big[(iX)^k e^{it_0 X}\big] = \sum_{k=0}^{\infty} \frac{\varphi_X^{(k)}(t_0)}{k!} y^k . $$

2. Theo @thm:mgf-moments, $\mathbb{E} X^k = M_X^{(k)}(0) = M_Y^{(k)}(0) = \mathbb{E} Y^k$ với mọi $k$. Vậy $\varphi_X^{(k)}(0) = i^k \mathbb{E} X^k = \varphi_Y^{(k)}(0)$, và phần 1 tại $t_0 = 0$ cho $\varphi_X = \varphi_Y$ trên $(-h, h)$. Bây giờ giả sử $\varphi_X = \varphi_Y$ trên một khoảng mở $J$. Tại mỗi $t_0 \in J$ mọi đạo hàm đều trùng nhau, nên phần 1 tại $t_0$ cho $\varphi_X = \varphi_Y$ trên $(t_0 - h, t_0 + h)$. Lấy $t_0$ nằm bên trong $J$, cách mỗi đầu mút một khoảng $h/2$, sẽ làm khoảng dài thêm $h/2$ ở mỗi đầu. Lặp lại điều này, ta được $\varphi_X = \varphi_Y$ trên toàn bộ $\mathbb{R}$. Theo @thm:chf-uniqueness, $X$ và $Y$ có cùng phân phối.
:::

::: lean prop:chf-mgf-uniqueness
:::

Bước của chứng minh là một dạng thác triển giải tích: các giá trị trên một khoảng nhỏ xác định mọi đạo hàm, và chuỗi mang chúng đi xa hơn. Với phân phối lôga chuẩn, phần 1 không đúng tại $t_0 = 0$, như ví dụ đã cho thấy.

## Tính liên tục

::: proposition prop:chf-mgf-continuity (Định lý liên tục cho hàm sinh mômen)
Cho $t_0 > 0$, và cho $Z, Z_1, Z_2, \ldots$ có các hàm sinh mômen hữu hạn trên $(-t_0, t_0)$, với $M_{Z_n}(t) \to M_Z(t)$ với mỗi $t \in (-t_0, t_0)$. Khi đó $Z_n \Rightarrow Z$. Điều này chứng minh @thm:mgf-continuity.
:::

::: proof
Cố định $s$ với $0 < s < t_0$. Các dãy $M_{Z_n}(s)$ và $M_{Z_n}(-s)$ hội tụ, nên chúng bị chặn bởi một số $C$ nào đó.

Bước 1: tính chặt. Theo bất đẳng thức Markov (@thm:markov-inequality) áp dụng cho $e^{sZ_n}$ và cho $e^{-sZ_n}$,
$$ \mathbb{P}(\lvert Z_n \rvert > a) \le \mathbb{P}(e^{sZ_n} > e^{sa}) + \mathbb{P}(e^{-sZ_n} > e^{sa}) \le 2C e^{-sa} , $$
và vế phải dần tới $0$ khi $a \to \infty$, đều theo $n$.

Bước 2: giới hạn. Cho $Z_{n_k} \Rightarrow W$ theo một dãy con. Cố định $t$ với $0 < \lvert t \rvert < s$, và đặt $p = s / \lvert t \rvert > 1$. Khi đó $\mathbb{E}\big[(e^{tZ_n})^p\big] = M_{Z_n}(\pm s) \le C$, với dấu của $t$. Theo @prop:pexp-bounded-lp-ui, các biến $e^{tZ_n}$ khả tích đều. Theo định lý ánh xạ liên tục (@thm:wconv-mapping), $e^{tZ_{n_k}} \Rightarrow e^{tW}$, và theo @prop:wconv-ui-means,
$$ M_W(t) = \lim_k \mathbb{E} e^{tZ_{n_k}} = \lim_k M_{Z_{n_k}}(t) = M_Z(t) . $$
Vậy $M_W = M_Z$ trên $(-s, s)$, và theo @prop:chf-mgf-uniqueness, $W$ có phân phối của $Z$. Mọi dãy con hội tụ yếu đều có cùng giới hạn, nên @prop:wconv-tight-real cho $Z_n \Rightarrow Z$.
:::

::: lean prop:chf-mgf-continuity
:::

Vậy các chứng minh định lý giới hạn trung tâm bằng hàm sinh mômen trong P1 đã đầy đủ. Chúng cần $M$ hữu hạn gần $0$. Hàm đặc trưng không cần điều kiện nào như vậy, và mục tiếp theo chứng minh định lý giới hạn trung tâm chỉ với phương sai hữu hạn.

::: check chk:chf-mgf
1. Vì sao $e^{k^2/2}/k!$ không dần tới $0$?
2. Trong chứng minh của @prop:chf-mgf-continuity, vì sao $\lvert t \rvert$ phải nhỏ hơn $s$?
3. Phân phối mũ có $M(t) = 1/(1 - t)$ khi $t < 1$. Tìm $h$ cho @prop:chf-mgf-uniqueness, và bán kính của chuỗi Taylor của $\varphi(t) = 1/(1 - it)$ tại $t_0 = 0$.
:::
