---
title: Cực điểm và hàm phân hình
source: content/N5-complex-analysis/05-laurent/04-laur-poles.md
source_hash: "2130d61e"
translator: agent
reviewed_by: ""
---

Tại một cực điểm, phần chính là một đa thức theo $1/(z - a)$. Bậc của nó đo tốc độ tăng của hàm gần điểm đó.

## Cấp của một cực điểm

::: definition def:laur-order (Cấp của cực điểm)
Cho $f$ có một cực điểm tại $a$. **Cấp của cực điểm** của $f$ tại $a$ là số $m \ge 1$ lớn nhất với $c_{-m} \ne 0$ trong @eq:laur-punctured. Một cực điểm cấp $1$ là một **cực điểm đơn**, và một cực điểm cấp $2$ là một cực điểm kép.
:::

::: lean def:laur-order
:::

::: theorem thm:laur-pole-order (Cực điểm và cấp của chúng)
Cho $a$ là một điểm bất thường cô lập của $f$, chỉnh hình trên $D'(a, r)$, và cho $m \ge 1$.

1. Điểm $a$ là một cực điểm cấp $m$ khi và chỉ khi $f(z) = g(z)/(z - a)^m$ trên $D'(a, r)$ với một hàm $g$ chỉnh hình trên $D(a, r)$ có $g(a) \ne 0$.
2. Điểm $a$ là một cực điểm khi và chỉ khi $|f(z)| \to \infty$ khi $z \to a$.
:::

::: proof
1. Nếu $a$ là một cực điểm cấp $m$, thì $f(z) = \sum_{n \ge -m} c_n (z - a)^n$. Đặt $g(z) = \sum_{n \ge -m} c_n (z - a)^{n + m}$, một chuỗi lũy thừa hội tụ trên $D(a, r)$ với $g(a) = c_{-m} \ne 0$. Ngược lại, chuỗi Taylor $g(z) = \sum_{k \ge 0} b_k (z - a)^k$ với $b_0 = g(a) \neq 0$ cho chuỗi Laurent $\sum_k b_k (z - a)^{k - m}$ của $f$. Lũy thừa thấp nhất của nó là $(z - a)^{-m}$.

2. Nếu $a$ là một cực điểm cấp $m$, phần 1 cho một $s > 0$ với $|g(z)| \ge |g(a)|/2$ trên $D(a, s)$, nhờ tính liên tục. Khi đó $|f(z)| \ge \frac{|g(a)|}{2 |z - a|^m} \to \infty$. Ngược lại, cho $|f(z)| \to \infty$. Khi đó $|f| \ge 1$ trên một $D'(a, s)$ nào đó, nên $h = 1/f$ chỉnh hình ở đó với $|h| \le 1$. Theo @thm:laur-riemann-removable nó mở rộng được lên $D(a, s)$, với $h(a) = 0$ vì $h(z) \to 0$. Hàm $h$ không có không điểm nào khác, nên nó không đồng nhất bằng $0$. Theo @prop:cif-factor, $h(z) = (z - a)^m k(z)$ với $m \ge 1$, $k$ chỉnh hình trên $D(a, s)$ và $k(a) \ne 0$. Vì $h$ không có không điểm trên $D'(a, s)$, $k$ cũng vậy, nên $1/k$ chỉnh hình trên $D(a, s)$. Khi đó $f = (1/k)/(z - a)^m$, và phần 1 chứng tỏ rằng $a$ là một cực điểm cấp $m$.
:::

::: lean thm:laur-pole-order
:::

Chứng minh của phần 2 cũng cho thấy các cực điểm của $f$ và các không điểm của $1/f$ tương ứng với nhau thế nào.

::: proposition prop:laur-reciprocal (Cực điểm và không điểm của nghịch đảo)
Cho $m \ge 1$. Nếu $f$ có một cực điểm cấp $m$ tại $a$, thì $1/f$ có một điểm bất thường bỏ được tại $a$, và hàm mở rộng của nó có một không điểm cấp $m$ ở đó. Nếu $h$ chỉnh hình gần $a$ và có một không điểm cấp $m$ tại $a$, thì $1/h$ có một cực điểm cấp $m$ tại $a$.
:::

::: proof
Nếu $f = g/(z - a)^m$ như trong @thm:laur-pole-order, thì $1/f = (z - a)^m/g$ gần $a$, nơi $g \ne 0$. Các đạo hàm của $(z - a)^m/g$ tại $a$ có cấp dưới $m$ đều triệt tiêu, và đạo hàm cấp $m$ là $m!/g(a) \ne 0$. Với khẳng định thứ hai, viết $h = (z - a)^m k$ theo @prop:cif-factor, và áp dụng phần 1 của @thm:laur-pole-order với $g = 1/k$.
:::

::: lean prop:laur-reciprocal
:::

@fig:laur-pole cho thấy sự tăng trưởng với hai cấp. Dọc một tia đi vào một cực điểm cấp $m$, $|f(z)|$ hành xử như $|c_{-m}|/|z - a|^m$, nên trên thang lôgarit đồ thị của nó gần một đường thẳng có hệ số góc $-m$.

::: figure fig:laur-pole {fig=n5-laur-pole width=0.6}
Các giá trị $\log_{10} |f(t e^{i\pi/4})|$ theo $\log_{10} t$ với $10^{-3} \le t \le 1$. Hàm $1/\sin z$ có một cực điểm đơn tại $0$ và cho một đường thẳng có hệ số góc $-1$. Hàm $1/(1 - \cos z)$ có một cực điểm kép tại $0$ và cho một đường thẳng có hệ số góc $-2$, dịch lên trên một đoạn $\log_{10} 2 = 0.301$.
:::

## Không điểm và cực điểm của thương

Hầu hết các cực điểm nảy sinh từ các không điểm của một mẫu số. Cho $g$ và $h$ chỉnh hình gần $a$, không đồng nhất bằng $0$, có các không điểm cấp $j \ge 0$ và $k \ge 0$ tại $a$ (cấp $0$ nghĩa là không có không điểm). Theo @prop:cif-factor, $g = (z - a)^j g_1$ và $h = (z - a)^k h_1$ với $g_1(a) \ne 0$ và $h_1(a) \ne 0$. Vậy gần $a$
$$ \frac{g(z)}{h(z)} = (z - a)^{j - k} \, \frac{g_1(z)}{h_1(z)} , $$ {#eq:laur-quotient}
và $g_1/h_1$ chỉnh hình gần $a$ và khác không tại $a$. Nếu $j \ge k$, thương có một điểm bất thường bỏ được, với một không điểm cấp $j - k$. Nếu $j < k$, nó có một cực điểm cấp $k - j$.

::: example ex:laur-quotients (Cấp từ công thức)
1. Hàm $\sin z$ có các không điểm đơn tại $k\pi$, vì đạo hàm $\cos k\pi = \pm 1$ của nó khác $0$. Vậy $1/\sin z$ có các cực điểm đơn tại các điểm $k\pi$, và không có điểm bất thường nào khác.
2. Tại $0$, hàm $1 - \cos z = z^2/2 - z^4/24 + \cdots$ có một không điểm cấp $2$, nên $(1 - \cos z)/z^5$ có một cực điểm cấp $3$. Chuỗi cho phần chính $\frac{1}{2z^3} - \frac{1}{24 z}$ của nó.
3. Hàm $\sin z / z^3$ có một cực điểm cấp $2$ tại $0$, không phải cấp $3$, vì tử số có một không điểm đơn ở đó.
:::

Nếu $f$ có một cực điểm đơn tại $a$ và $f = g/h$ với $g(a) \ne 0$ và $h$ có một không điểm đơn tại $a$, thì
$$ c_{-1} = \lim_{z \to a} (z - a) f(z) = \frac{g(a)}{h'(a)} . $$ {#eq:laur-simple-pole}
Chương 6 dùng công thức này nhiều lần.

## Hàm phân hình

::: definition def:laur-meromorphic (Hàm phân hình)
Cho $U$ mở. Một hàm $f$ là **phân hình** trên $U$ khi có một tập $P \subseteq U$ không có điểm giới hạn trong $U$ sao cho $f$ chỉnh hình trên $U \setminus P$ và có một cực điểm tại mỗi điểm của $P$.
:::

::: lean def:laur-meromorphic
:::

Tập $U \setminus P$ mở, vì $P$ không có điểm giới hạn trong $U$. Mỗi hàm chỉnh hình là phân hình, với $P$ rỗng. Theo @eq:laur-quotient, nếu $g$ và $h$ chỉnh hình trên một miền $U$ và $h$ không đồng nhất bằng $0$, thì $g/h$ phân hình trên $U$, sau khi ta bỏ đi các điểm bất thường bỏ được của nó. Các cực điểm của nó nằm trong số các không điểm của $h$, mà theo @prop:cif-zeros-isolated không có điểm giới hạn trong $U$. Các hàm hữu tỉ, $\tan z = \sin z/\cos z$ và $\cot z$ phân hình trên $\mathbb{C}$. Tổng, tích và đạo hàm của các hàm phân hình là phân hình, sau khi ta bỏ đi các điểm bất thường bỏ được.

::: pitfall pit:laur-meromorphic-limit (Cực điểm không được tụ lại)
Hàm $1/\sin(1/z)$ có các cực điểm tại các điểm $1/(k\pi)$, dần tới $0$. Nó phân hình trên $\mathbb{C} \setminus \{0\}$, nhưng không phân hình trên $\mathbb{C}$. Điểm $0$ hoàn toàn không phải là một điểm bất thường cô lập, nên không loại nào trong ba loại áp dụng cho nó.
:::

::: check chk:laur-poles
1. Tìm cấp của cực điểm tại $0$ của $\frac{1}{z^2 \sin z}$ và của $\frac{e^z - 1}{z^4}$.
2. Tìm $c_{-1}$ của $\frac{z}{z^4 - 1}$ tại $z = i$ bằng @eq:laur-simple-pole.
3. Các cực điểm của $\frac{1}{e^z - 1}$ nằm ở đâu, và cấp của chúng là bao nhiêu?
:::
