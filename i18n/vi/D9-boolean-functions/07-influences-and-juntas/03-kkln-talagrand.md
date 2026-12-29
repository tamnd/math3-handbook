---
title: "Bất đẳng thức Talagrand"
source: content/D9-boolean-functions/07-influences-and-juntas/03-kkln-talagrand.md
source_hash: "93afb31a"
translator: agent
reviewed_by: ""
---

Bất đẳng thức Poincaré nói rằng $\operatorname{Var}(f) \le \sum_i \lVert D_i f \rVert_2^2$. Trong mục này, $f$ có giá trị thực. Ta cải thiện mỗi số hạng của tổng bằng một thừa số, và thừa số này lớn khi $D_i f$ bằng $0$ trên phần lớn hình lập phương. Đại lượng đo điều này là tỉ số $\lVert D_i f \rVert_2 / \lVert D_i f \rVert_1$. Tỉ số này ít nhất là $1$ theo @prop:lsp-inclusions, và nó lớn khi khối lượng của $|D_i f|$ nằm trên một tập nhỏ.

## Bất đẳng thức

::: theorem thm:kkln-talagrand (Bất đẳng thức Talagrand) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \mathbb{R}$. Cho $P$ là tập các tọa độ $i$ với $D_i f \ne 0$. Khi đó

$$ \operatorname{Var}(f) \le \sum_{i \in P} \frac{2 \, \lVert D_i f \rVert_2^2}{1 + \ln\big( \lVert D_i f \rVert_2 / \lVert D_i f \rVert_1 \big)} . $$ {#eq:kkln-talagrand}

Chính xác hơn, với mỗi $i \in P$, $\sum_{S \ni i} \hat{f}(S)^2 / |S| \le 2 \lVert D_i f \rVert_2^2 / (1 + \ln(\lVert D_i f \rVert_2 / \lVert D_i f \rVert_1))$.
:::

Đây là **bất đẳng thức Talagrand về độ ảnh hưởng**, hay bất đẳng thức Talagrand. Định lý 1.5 trong bài báo năm 1994 của Talagrand là bất đẳng thức này cho các hàm có trung bình $0$ trên các bit lệch $p$ [@talagrand1994]. Ở đó có một hằng số không được nêu rõ giá trị nhân với $\ln(2/(p(1 - p)))$ thay cho số $2$ của ta. Với $p = \frac{1}{2}$, các hiệu của ông có cùng giá trị tuyệt đối với $D_i f$, và $1 + \ln(a/b) = \ln(e a/b)$, nên hai dạng trùng nhau, sai khác một hằng số. Theo Falik và Samorodnitsky [@faliksamorodnitsky2007], một trường hợp riêng của nó nói rằng $\sum_i \operatorname{Inf}_i / \ln(e / \operatorname{Inf}_i) \ge c \, \mu (1 - \mu)$ với một hàm có các giá trị $0$ và $1$ và trung bình $\mu$.

Với $i \in P$, chuẩn $\lVert D_i f \rVert_1$ dương, nên lôgarit xác định, và nó ít nhất là $0$. Một tọa độ với $D_i f = 0$ có $\hat{f}(S) = 0$ với mọi $S \ni i$, theo @prop:infl-fourier, nên nó không góp gì vào phương sai.

Kế hoạch chứng minh có bốn bước.

1. Viết phương sai thành một tổng theo $i$ của $\sum_{S \ni i} \hat{f}(S)^2 / |S|$, và viết $1/|S|$ thành một tích phân theo $\rho$.
2. Hàm dưới dấu tích phân là $2 \rho \lVert T_\rho D_i f \rVert_2^2$.
3. Tính siêu co chặn trên hàm này bằng một chuẩn bậc $(1 + \rho^2)$, và bất đẳng thức Hölder chặn trên chuẩn đó bằng chuẩn bậc $1$ và chuẩn bậc $2$.
4. Tích phân của cận không vượt quá $2 \lVert D_i f \rVert_2^2 / (1 + \ln(\lVert D_i f \rVert_2 / \lVert D_i f \rVert_1))$.

::: proof
Bước 1. Theo @prop:wcub-mean-variance, $\operatorname{Var}(f) = \sum_{S \ne \emptyset} \hat{f}(S)^2$. Một tập khác rỗng $S$ có $|S|$ phần tử, nên $\hat{f}(S)^2 = \sum_{i \in S} \hat{f}(S)^2 / |S|$, và

$$ \operatorname{Var}(f) = \sum_{i=1}^n \, \sum_{S \ni i} \frac{\hat{f}(S)^2}{|S|} . $$

Các số hạng của $i \notin P$ bằng $0$. Với một số nguyên $m \ge 1$, $\int_0^1 2 \rho \cdot \rho^{2m - 2} \, d\rho = \int_0^1 2 \rho^{2m - 1} \, d\rho = 1/m$. Cố định $i \in P$ và đặt $g = D_i f$. Tổng theo $S \ni i$ là hữu hạn, nên có thể đổi chỗ tổng và tích phân:

$$ \sum_{S \ni i} \frac{\hat{f}(S)^2}{|S|} = \int_0^1 2 \rho \, \sum_{S \ni i} \rho^{2|S| - 2} \hat{f}(S)^2 \, d\rho . $$

Bước 2. Như trong chứng minh của @lem:kkln-derivative, @eq:infl-derivative, @eq:nstb-noise-operator và đẳng thức Parseval cho $\lVert T_\rho g \rVert_2^2 = \sum_{S \ni i} \rho^{2|S| - 2} \hat{f}(S)^2$, với $0^0 = 1$ tại $\rho = 0$. Vậy hàm dưới dấu tích phân là $2 \rho \lVert T_\rho g \rVert_2^2$.

Bước 3. Cho $0 < \rho < 1$ và $p = 1 + \rho^2$, nên $1 < p < 2$. Phần 1 của @thm:hypc-main với $q = 2$ áp dụng được, vì $\sqrt{(p - 1)/(q - 1)} = \rho$. Nó cho $\lVert T_\rho g \rVert_2 \le \lVert g \rVert_p$. Tiếp theo, đặt $\theta = (2 - p)/p$, nên $0 < \theta < 1$ và $1/p = \theta + (1 - \theta)/2$. Viết $|g|^p = |g|^{\theta p} \, |g|^{(1 - \theta) p}$. Áp dụng bất đẳng thức Hölder (@thm:lsp-holder) với các số mũ liên hợp $1/(\theta p)$ và $2/((1 - \theta) p)$; tổng các nghịch đảo của chúng là $p (\theta + (1 - \theta)/2) = 1$. Ta được

$$ \mathbb{E}|g|^p \le \big(\mathbb{E}|g|\big)^{\theta p} \, \big(\mathbb{E}[g^2]\big)^{(1 - \theta) p / 2} , \qquad \lVert g \rVert_p \le \lVert g \rVert_1^{\theta} \, \lVert g \rVert_2^{1 - \theta} . $$

Đặt $a = \lVert g \rVert_2$, $r = \lVert g \rVert_1 / a$ và $u = \rho^2$. Khi đó $0 < r \le 1$, $\theta = (1 - u)/(1 + u)$, và

$$ \lVert T_\rho g \rVert_2^2 \le a^2 \, r^{2 \theta} = a^2 \, r^{2(1 - u)/(1 + u)} \le a^2 \, r^{1 - u} . $$

Bước cuối đúng vì $2/(1 + u) \ge 1$ và $r \le 1$.

Bước 4. Đặt $L = \ln(1/r) = \ln(a / \lVert g \rVert_1) \ge 0$. Cận của Bước 3 đúng với $0 < \rho < 1$, tức là trên cả $[0, 1]$ trừ hai điểm. Với $u = \rho^2$ và $du = 2 \rho \, d\rho$,

$$ \int_0^1 2 \rho \lVert T_\rho g \rVert_2^2 \, d\rho \le a^2 \int_0^1 r^{1 - u} \, du = a^2 \, \frac{1 - e^{-L}}{L} , $$

trong đó phân số được hiểu là $1$ khi $L = 0$. Vì $1 - e^{-L} \le L$ và $1 - e^{-L} \le 1$, phân số không vượt quá $\min(1, 1/L)$. Nếu $L \le 1$, thì $1 \le 2/(1 + L)$. Nếu $L \ge 1$, thì $1/L \le 2/(1 + L)$. Vậy tích phân không vượt quá $2 a^2 / (1 + L)$. Cùng với Bước 1, đây là cận cho mỗi $i \in P$, và lấy tổng theo $i$ ta được @eq:kkln-talagrand.
:::

Hằng số $2$ đến từ hai bước cuối, và chứng minh cho một hằng số tốt hơn. Tỉ số $(1 + L)(1 - e^{-L})/L$ có giá trị lớn nhất là $1.29843$ (làm tròn đến năm chữ số thập phân), đạt tại $L \approx 1.79$. Vậy có thể thay hằng số $2$ bằng $1.2985$. Nếu ta giữ $r^{2(1 - u)/(1 + u)}$ ở Bước 3, một chương trình tìm được rằng $(1 + L) \int_0^1 r^{2(1 - u)/(1 + u)} \, du$ không vượt quá $1.0634$ với mọi $L \ge 0$. @fig:kkln-integral cho thấy ba hàm dưới dấu tích phân cho một tọa độ của hàm bộ lạc.

::: figure fig:kkln-integral {fig=d9-kkln-integral width=0.85}
Các hàm dưới dấu tích phân trong chứng minh của @thm:kkln-talagrand với $f = \mathrm{Tribes}_{3, 5}$ và $i = 1$, xem như các hàm của $u = \rho^2$ và chia cho $a^2 = \operatorname{Inf}_1[f]$. Ở đây $r = 49/128$. Đường cong nét liền là $\lVert T_\rho D_1 f \rVert_2^2 / a^2$, với diện tích $0.4546$ bên dưới nó. Đường cong nét đứt là $r^{2(1 - u)/(1 + u)}$, với diện tích $0.5421$, và đường cong nét chấm là $r^{1 - u}$, với diện tích $0.6428$. Cận cuối cùng $2/(1 + L)$ bằng $1.0203$.
:::

## Các hàm Boole

Với một hàm Boole $f$, $D_i f$ có các giá trị $-1$, $0$ và $1$. Vậy $\lVert D_i f \rVert_2^2 = \lVert D_i f \rVert_1 = \operatorname{Inf}_i[f]$, và $\lVert D_i f \rVert_2 / \lVert D_i f \rVert_1 = \operatorname{Inf}_i[f]^{-1/2}$. Khi đó $1 + \frac{1}{2} \ln(1/\operatorname{Inf}_i[f]) = \frac{1}{2} \ln(e^2 / \operatorname{Inf}_i[f])$, và @eq:kkln-talagrand trở thành

$$ \operatorname{Var}(f) \le \sum_{i \in P} \frac{4 \operatorname{Inf}_i[f]}{\ln(e^2 / \operatorname{Inf}_i[f])} , $$ {#eq:kkln-talagrand-boolean}

trong đó $P$ là tập các $i$ với $\operatorname{Inf}_i[f] > 0$. Vì $\ln(e^2/t) \ge \ln(e/t) \ge 1$ với $0 < t \le 1$, bất đẳng thức này cũng cho $\operatorname{Var}(f) \le 4 \sum_{i \in P} \operatorname{Inf}_i[f] / \ln(e / \operatorname{Inf}_i[f])$.

Bất đẳng thức Poincaré có $\operatorname{Inf}_i[f]$ ở vị trí của mỗi số hạng. Với các hàm bộ lạc, đây là một khác biệt lớn. Theo phần 4 của @prop:infl-tribes, các hàm bộ lạc với $s = s_w$ có $\mathbf{I}[f] = (\ln n)(1 + o(1))$, nên cận Poincaré xấp xỉ $\ln n$ lần phương sai. Trong @eq:kkln-talagrand-boolean, mỗi số hạng có $\ln(e^2 / \operatorname{Inf}_i[f]) = (\ln n)(1 + o(1))$, nên vế phải là $4 + o(1)$, và hai vế có cùng cỡ. Một chương trình cho các số sau.

| $w$ | $n$ | $\operatorname{Var}(f)$ | $\mathbf{I}[f]$ | vế phải của @eq:kkln-talagrand-boolean |
| --- | --- | --- | --- | --- |
| $3$ | $15$ | $0.9993$ | $2.1982$ | $2.2428$ |
| $10$ | $7090$ | $1.0000$ | $6.9335$ | $3.1057$ |

Với $w = 3$, vế phải lớn hơn $\mathbf{I}[f]$, vì $4 / \ln(e^2 / \operatorname{Inf}_i[f]) > 1$ khi $\operatorname{Inf}_i[f] > e^{-2} \approx 0.135$. Ta chỉ được lợi khi các độ ảnh hưởng nhỏ. Với $w = 10$, vế phải nhỏ hơn một nửa $\mathbf{I}[f]$.

## Trở lại định lý Kahn-Kalai-Linial

Bất đẳng thức Talagrand lại cho @thm:kkln-kkl, với một hằng số khác. Cho $f$ là hàm Boole và $M = \operatorname{MaxInf}[f]$. Hàm $t \mapsto \ln(e^2/t)$ giảm, nên mỗi số hạng của @eq:kkln-talagrand-boolean không vượt quá $4 \operatorname{Inf}_i[f] / \ln(e^2/M)$. Do đó $\operatorname{Var}(f) \le 4 n M / \ln(e^2/M)$. Nếu $M \le 1/\sqrt{n}$, thì $\ln(e^2/M) \ge 2 + \frac{1}{2} \ln n$, và $M \ge \operatorname{Var}(f) \ln n / (8 n)$. Nếu $M > 1/\sqrt{n}$, cùng cận đó đúng, vì $\ln n \le \sqrt{n}$ với mọi $n \ge 1$. Vậy $\operatorname{MaxInf}[f] \ge \frac{1}{8} \operatorname{Var}(f) \ln n / n$. Hằng số $\frac{1}{8}$ nhỏ hơn $1/\ln 81 \approx 0.2276$, và @exr:kkln-from-talagrand yêu cầu viết đầy đủ các bước.

::: check chk:kkln-talagrand

1. Tính hai vế của @eq:kkln-talagrand với $f = x_1 + x_2$.
2. Tại sao cận của Bước 3 không được dùng tại $\rho = 0$ và $\rho = 1$, và tại sao điều này không ảnh hưởng đến kết quả?
3. Với một hàm Boole $f$ có mọi độ ảnh hưởng bằng $\delta$, @eq:kkln-talagrand-boolean nói gì về $\mathbf{I}[f]$?
:::
