---
title: Phương trình Hermite và phương trình Airy
source: content/N4-ordinary-differential-equations/06-series-solutions/03-frob-hermite-airy.md
source_hash: "f6ce2396"
translator: agent
reviewed_by: ""
---

Hai phương trình nữa với các hệ số đa thức cho thấy hai điều mà một nghiệm chuỗi có thể làm. Trong phương trình Hermite, chuỗi dừng với những giá trị đặc biệt của một tham số, như với phương trình Legendre. Trong phương trình Airy, chuỗi không bao giờ dừng, và các nghiệm thay đổi tính chất tại $t = 0$.

## Phương trình Hermite

Phương trình
$$ y'' - 2t y' + 2\mu y = 0 $$ {#eq:frob-hermite}
với một tham số thực $\mu$ là **phương trình Hermite**. Các hệ số của nó là đa thức, nên theo @thm:frob-analytic mọi nghiệm là tổng của chuỗi Taylor của nó trên toàn bộ $\mathbb{R}$. Các số hạng đóng góp $(k + 2)(k + 1) a_{k+2}$, $-2k a_k$ và $2\mu a_k$ tại $t^k$, nên
$$ a_{k+2} = \frac{2(k - \mu)}{(k + 2)(k + 1)} \, a_k . $$ {#eq:frob-hermite-recurrence}
Một lần nữa có một nghiệm chẵn và một nghiệm lẻ. Nếu $\mu = n$ là một số nguyên không âm thì chuỗi cùng tính chẵn lẻ với $n$ dừng ở bậc $n$. Nghiệm đa thức có hệ số cao nhất $2^n$ là đa thức Hermite $H_n$:
$$ H_0 = 1 , \quad H_1 = 2t , \quad H_2 = 4t^2 - 2 , \quad H_3 = 8t^3 - 12 t , \quad H_4 = 16 t^4 - 48 t^2 + 12 . $$
Chúng có một công thức kiểu Rodrigues, $H_n(t) = (-1)^n e^{t^2} \frac{d^n}{dt^n} e^{-t^2}$, và chúng trực giao với trọng $e^{-t^2}$ trên $\mathbb{R}$, điều mà @exr:frob-hermite-recurrence và @exr:frob-hermite-orthogonal chứng minh.

Phương trình Hermite xuất phát từ dao động tử điều hòa của cơ học lượng tử. Đặt $u = e^{-t^2/2} y$. Khi đó $u' = e^{-t^2/2} (y' - t y)$ và $u'' = e^{-t^2/2} (y'' - 2t y' + (t^2 - 1) y)$, nên @eq:frob-hermite trở thành
$$ -u'' + t^2 u = (2\mu + 1) \, u . $$ {#eq:frob-oscillator}
Trong các đơn vị của vật lý, $-u'' + t^2 u$ là năng lượng của một hạt trong thế $t^2$, và một trạng thái là một nghiệm $u$ với $\int u^2 < \infty$. Các hàm $H_n e^{-t^2/2}$ là những trạng thái như vậy, với các năng lượng $2n + 1$. @fig:frob-hermite cho thấy bốn hàm đầu tiên.

::: figure fig:frob-hermite {fig=n4-frob-hermite width=0.9}
Các hàm $H_n(t) \, e^{-t^2/2}$ với $n = 0, 1, 2, 3$, chia cho $\sqrt{2^n n!}$ để tất cả có cùng tích phân của bình phương. Hàm thứ $n$ có $n$ không điểm. Tất cả đều giảm như $e^{-t^2/2}$ khi $|t|$ lớn.
:::

Với các $\mu$ khác, không chuỗi nào dừng. Khi đó tỉ số $a_{k+2}/a_k$ trong @eq:frob-hermite-recurrence gần bằng $2/k$ khi $k$ lớn. Đây là tỉ số của các hệ số của $t^k$ trong $e^{t^2} = \sum_m t^{2m}/m!$, điều này gợi ý rằng các nghiệm tăng như $e^{t^2}$ và $u$ tăng như $e^{t^2/2}$. Có thể làm cho điều này chặt chẽ. Khi đó các đa thức là các nghiệm duy nhất cho trạng thái, và các năng lượng của dao động tử là các số lẻ.

## Phương trình Airy

**Phương trình Airy** $y'' = t y$ là phương trình đơn giản nhất có các nghiệm dao động ở một phía của một điểm và tăng hoặc giảm ở phía kia. Nó mô tả ánh sáng gần một tụ quang, chẳng hạn gần mép sáng của cầu vồng, và nó là mô hình cho mỗi phương trình $y'' = Q(t) y$ gần một không điểm đơn của $Q$. Mục 1 đã tìm hai chuỗi @eq:frob-airy-series của nó, $y_1$ với $y_1(0) = 1$, $y_1'(0) = 0$, và $y_2$ với $y_2(0) = 0$, $y_2'(0) = 1$.

Các nghiệm dùng trong thực hành là những tổ hợp khác. Đặt
$$ c_1 = \frac{3^{-2/3}}{\Gamma(\frac23)} = 0.355028\ldots , \qquad c_2 = \frac{3^{-1/3}}{\Gamma(\frac13)} = 0.258819\ldots , $$
với [[gamma-function|hàm gamma]] của N1. Các hàm Airy là
$$ \mathrm{Ai} = c_1 y_1 - c_2 y_2 , \qquad \mathrm{Bi} = \sqrt{3} \, ( c_1 y_1 + c_2 y_2 ) . $$ {#eq:frob-ai-bi}
Định thức Wronski của chúng là $W(\mathrm{Ai}, \mathrm{Bi}) = 2\sqrt{3} \, c_1 c_2 = 1/\pi$, theo công thức phản xạ $\Gamma(\frac13) \Gamma(\frac23) = 2\pi/\sqrt{3}$. Các thừa số được chọn theo dáng điệu tại $+\infty$: $\mathrm{Ai}$ là nghiệm giảm ở đó, sai khác một thừa số. $\mathrm{Bi}$ là một nghiệm tăng có cùng độ lớn với $\mathrm{Ai}$ ở phía $t < 0$.

Có thể đọc hai chế độ từ phương trình. Với $t > 0$ hệ số dương, và ở nơi một nghiệm dương thì nó lồi. Một nghiệm dương và tăng tại một $t_0 > 0$ nào đó sẽ giữ nguyên như vậy và tăng lên. Với $t < 0$ phương trình là $y'' + |t| y = 0$, một dao động tử có tần số $\sqrt{|t|}$ tăng về phía trái. Các không điểm sát lại gần nhau hơn, và biên độ giảm.

Các dạng chính xác đến từ lý thuyết khai triển tiệm cận, mà N23 phát triển. Với $\zeta = \frac23 t^{3/2}$, khi $t \to +\infty$,
$$ \mathrm{Ai}(t) \sim \frac{e^{-\zeta}}{2 \sqrt{\pi} \, t^{1/4}} , \qquad \mathrm{Bi}(t) \sim \frac{e^{\zeta}}{\sqrt{\pi} \, t^{1/4}} , $$ {#eq:frob-airy-plus}
và
$$ \mathrm{Ai}(-t) \sim \frac{\cos(\zeta - \frac{\pi}{4})}{\sqrt{\pi} \, t^{1/4}} , \qquad \mathrm{Bi}(-t) \sim -\frac{\sin(\zeta - \frac{\pi}{4})}{\sqrt{\pi} \, t^{1/4}} , $$ {#eq:frob-airy-minus}
trong đó $f \sim g$ nghĩa là $f/g \to 1$, còn với các hàm dao động thì nghĩa là hiệu nhỏ so với $t^{-1/4}$ [@olver2026, 9.7]. Số mũ $\zeta$ là $\int_0^t \sqrt{s} \, ds$: phương trình $y'' = t y$ gần mỗi điểm hành xử như $y'' = t_0 y$ với tốc độ $\sqrt{t_0}$, và các tốc độ cộng dồn dọc đường đi. @fig:frob-airy so sánh các hàm với những dạng này.

::: figure fig:frob-airy {fig=n4-frob-airy width=0.9}
$\mathrm{Ai}$ (nét liền) và $\mathrm{Bi}$ (nét đứt) với $-12 \le t \le 2.5$, cùng với đường bao $\pm 1/(\sqrt{\pi} \, |t|^{1/4})$ của @eq:frob-airy-minus khi $t < 0$ (nét mảnh). Cả hai hàm dao động bên trong đường bao và lần lượt chạm vào nó. Khi $t > 0$, các đường chấm là các dạng @eq:frob-airy-plus, có tỉ số với các hàm dần tới 1 khi $t$ tăng; tại $t = 2.5$ các dạng sai lệch không quá 4 phần trăm.
:::

::: example ex:frob-airy-ratio (Sự tăng trưởng lớn đến đâu)
Tại $t = 2$, các dạng của @eq:frob-airy-plus cho $\mathrm{Ai}(2) \approx 0.0360$ và $\mathrm{Bi}(2) \approx 3.13$, so với các giá trị thật $0.0349$ và $3.30$. Tại $t = 10$, tỉ số $\mathrm{Bi}/\mathrm{Ai}$ vào khoảng $2 e^{2\zeta} = 2 e^{42.2}$, khoảng $4 \cdot 10^{18}$. Một chương trình tích phân $y'' = t y$ từ $0$ tới $10$ với các giá trị ban đầu của $\mathrm{Ai}$ mắc một sai số cỡ $10^{-16}$ trong các giá trị ban đầu, và sai số này tăng như $\mathrm{Bi}$. Khi đó nghiệm tính được bị phần tăng lấn át. Để tính $\mathrm{Ai}$ khi $t$ lớn, ta tích phân từ phải sang trái, khi đó $\mathrm{Ai}$ là nghiệm tăng, hoặc dùng @eq:frob-airy-plus với nhiều số hạng hơn.
:::

::: check chk:frob-hermite-airy
1. Tìm $H_4$ từ @eq:frob-hermite-recurrence và kiểm tra hệ số cao nhất của nó.
2. Kiểm tra rằng $u = e^{-t^2/2}$ giải @eq:frob-oscillator, và tìm năng lượng của nó.
3. Tìm không điểm đầu tiên của $\mathrm{Ai}(-t)$ mà @eq:frob-airy-minus dự đoán, và so sánh với $2.33811$.
:::
