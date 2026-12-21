---
title: Phương trình vi phân toàn phần
source: content/N4-ordinary-differential-equations/01-first-order/03-foe-exact.md
source_hash: "a2c55014"
translator: agent
reviewed_by: ""
---

Nhiều phương trình cấp một xuất hiện ở dạng
$$ M(t, y) + N(t, y) \, y' = 0 , $$ {#eq:foe-mn-form}
thường được viết là $M \, dt + N \, dy = 0$. Ở những nơi $N \ne 0$, phương trình này là $y' = -M/N$, một phương trình ở dạng chuẩn @eq:foe-normal-form. Dạng @eq:foe-mn-form có một ưu điểm: cặp $(M, N)$ là một trường vectơ trên một tập của mặt phẳng $(t, y)$, và lý thuyết về trường bảo toàn của N2 áp dụng được cho nó.

Giả sử $F(t, y)$ là một hàm thuộc lớp $C^1$, và $y$ là một hàm khả vi. Theo quy tắc dây chuyền,
$$ \frac{d}{dt} F(t, y(t)) = F_t(t, y(t)) + F_y(t, y(t)) \, y'(t) . $$ {#eq:foe-chain}
Nếu $F_t = M$ và $F_y = N$ thì vế phải là vế trái của @eq:foe-mn-form. Vậy phương trình nói rằng $F$ không đổi dọc theo nghiệm.

::: definition def:foe-exact (Phương trình vi phân toàn phần)
Cho $U$ là một tập mở của mặt phẳng, và cho $M, N \colon U \to \mathbb{R}$ liên tục. Phương trình $M + N y' = 0$ là một **phương trình vi phân toàn phần** trên $U$ nếu có một hàm $F \colon U \to \mathbb{R}$ thuộc lớp $C^1$ với
$$ F_t = M \qquad\text{và}\qquad F_y = N \qquad \text{trên } U . $$
Một hàm $F$ như vậy là một hàm thế của phương trình.
:::

::: lean def:foe-exact
:::

Theo ngôn ngữ của N2, phương trình là toàn phần nếu trường $(M, N)$ là một [[conservative-field|trường bảo toàn]], và khi đó $F$ là một [[potential-function|hàm thế]] của nó (@def:conservative-field). Các nghiệm nằm trên các đường mức của hàm thế.

::: proposition prop:foe-exact-levels (Nghiệm của một phương trình vi phân toàn phần)
Cho $M + N y' = 0$ là toàn phần trên $U$ với hàm thế $F$.

1. Một hàm khả vi $y$ trên một khoảng $J$, với đồ thị nằm trong $U$, là nghiệm của phương trình khi và chỉ khi $F(t, y(t))$ không đổi trên $J$.
2. Cho $(t_0, y_0) \in U$ với $N(t_0, y_0) \ne 0$. Có một khoảng mở $I$ chứa $t_0$ và đúng một nghiệm $y$ trên $I$ với $y(t_0) = y_0$. Đồ thị của nó là phần của tập mức $F = F(t_0, y_0)$ ở gần $(t_0, y_0)$.
:::

::: proof
Phần 1 suy ra từ @eq:foe-chain: đạo hàm của $t \mapsto F(t, y(t))$ là $M + N y'$, và một hàm trên một khoảng là hằng khi và chỉ khi đạo hàm của nó bằng không. Với phần 2, áp dụng định lý hàm ẩn (@thm:implicit-function-two-variables) cho $G = F - F(t_0, y_0)$, với $G_y(t_0, y_0) = N(t_0, y_0) \ne 0$. Định lý cho các khoảng $I \ni t_0$ và $K \ni y_0$ cùng một hàm $\varphi \colon I \to K$ thuộc lớp $C^1$ sao cho tập mức trong $I \times K$ là đồ thị của $\varphi$. Theo phần 1, $\varphi$ là một nghiệm. Nếu $y$ là một nghiệm thứ hai với $y(t_0) = y_0$ thì $y(t) \in K$ với $t$ gần $t_0$, và $F(t, y(t)) = F(t_0, y_0)$ theo phần 1. Vậy $y(t) = \varphi(t)$ gần $t_0$.
:::

::: lean prop:foe-exact-levels
:::

Chứng minh tính duy nhất không dùng điều kiện Lipschitz. Nó dùng hàm thế, một đại lượng bảo toàn. Chương 3 gọi một hàm như vậy là một tích phân đầu, và tìm các quỹ đạo của con lắc theo cách này.

## Tiêu chuẩn toàn phần

Nếu phương trình là toàn phần và $F$ thuộc lớp $C^2$ thì $M_y = F_{ty}$ và $N_t = F_{yt}$, và hai đại lượng này bằng nhau. Trên một tập hình sao, chiều ngược lại đúng.

::: theorem thm:foe-exact-test (Tiêu chuẩn toàn phần)
Cho $U$ là một tập mở của mặt phẳng có [[star-shaped|hình sao]], chẳng hạn một đĩa hay một hình chữ nhật mở, và cho $M$ và $N$ thuộc lớp $C^1$ trên $U$. Phương trình $M + N y' = 0$ là toàn phần trên $U$ khi và chỉ khi
$$ \frac{\partial M}{\partial y} = \frac{\partial N}{\partial t} \qquad \text{trên } U . $$ {#eq:foe-exact-test}
:::

::: proof
Giả sử phương trình là toàn phần với hàm thế $F$. Khi đó $F_t = M$ và $F_y = N$ thuộc lớp $C^1$, nên $F$ thuộc lớp $C^2$, và định lý Schwarz (@thm:schwarz) cho $M_y = F_{ty} = F_{yt} = N_t$. Ngược lại, giả sử @eq:foe-exact-test đúng. Khi đó $(M, N)$ là một [[closed-field|trường đóng]] trên $U$ (@def:closed-field). Theo bổ đề Poincaré (@thm:poincare-lemma), một trường đóng trên một tập hình sao là trường bảo toàn. Một hàm thế của trường là một hàm thế của phương trình.
:::

Trên một hình chữ nhật chứa điểm $(t_0, y_0)$ có một công thức đơn giản hơn cho hàm thế. Ta tích phân $M$ dọc theo đoạn nằm ngang từ $(t_0, y_0)$ tới $(t, y_0)$, rồi tích phân $N$ dọc theo đoạn thẳng đứng từ $(t, y_0)$ tới $(t, y)$:
$$ F(t, y) = \int_{t_0}^{t} M(s, y_0) \, ds + \int_{y_0}^{y} N(t, s) \, ds . $$ {#eq:foe-rectangle-potential}
@exr:foe-exact-test-proof chứng minh rằng $F_t = M$ và $F_y = N$.

::: example ex:foe-exact-cubic (Một phương trình vi phân toàn phần)
Xét $(2ty + 1) + (t^2 + 3y^2) y' = 0$ trên toàn mặt phẳng. Ở đây $M_y = 2t = N_t$, nên phương trình là toàn phần. Công thức @eq:foe-rectangle-potential với $(t_0, y_0) = (0, 0)$ cho
$$ F(t, y) = \int_0^t 1 \, ds + \int_0^y (t^2 + 3s^2) \, ds = t + t^2 y + y^3 . $$
Nghiệm với $y(0) = 1$ thỏa mãn $t^2 y + t + y^3 = 1$. Với mỗi $t$, hàm $y \mapsto t + t^2 y + y^3$ tăng ngặt, từ $-\infty$ tới $\infty$. Vậy mỗi tập mức là đồ thị của một hàm trên toàn trục $t$, như @fig:foe-exact-levels cho thấy. Mức $F = 0$ đi qua gốc tọa độ, nơi $N = 0$. Tại đó tiếp tuyến của nó thẳng đứng, và hàm không khả vi tại $t = 0$. Mọi mức khác tránh gốc tọa độ và cho một nghiệm trên toàn đường thẳng.
:::

::: figure fig:foe-exact-levels {fig=n4-foe-exact-levels width=0.8}
Các đường mức $t^2 y + t + y^3 = C$ với $C = -3, \dots, 3$ của hàm thế trong @ex:foe-exact-cubic, cùng trường các hệ số góc $-M/N$ màu xám. Mức $C = 1$ (màu nhấn) là nghiệm với $y(0) = 1$. Mức $C = 0$ có tiếp tuyến thẳng đứng tại gốc tọa độ, nơi $N = 0$.
:::

::: pitfall pit:foe-exact-local (Tiêu chuẩn mang tính địa phương)
Trên một tập không có hình sao, tiêu chuẩn có thể đúng cho một phương trình không toàn phần. Trên mặt phẳng bỏ đi gốc tọa độ, lấy
$$ M = \frac{-y}{t^2 + y^2} , \qquad N = \frac{t}{t^2 + y^2} , $$
[[angle-field|trường góc]] của N2 (@def:angle-field). Khi đó $M_y = N_t$, nhưng trường không có hàm thế trên mặt phẳng thủng, vì tích phân của nó quanh đường tròn đơn vị bằng $2\pi$. Trên mỗi nửa mặt phẳng, phương trình là toàn phần. Trên $t > 0$, hàm thế là $\arctan(y/t)$, góc cực, và các nghiệm là các tia $y = ct$. Định lý cho một hàm thế trên mỗi mảnh có hình sao. Các mảnh không nhất thiết khớp với nhau.
:::

## Thừa số tích phân

Một phương trình không toàn phần có thể trở thành toàn phần sau một phép nhân. Một hàm $\mu$ không có không điểm là một thừa số tích phân của $M + N y' = 0$ nếu $\mu M + \mu N y' = 0$ là toàn phần. Hai phương trình có cùng các nghiệm, vì $\mu \ne 0$. Với một phương trình tuyến tính, đây là [[integrating-factor|thừa số tích phân]] của N1. Nói chung, $\mu$ phải thỏa mãn $(\mu M)_y = (\mu N)_t$, một phương trình đạo hàm riêng cho $\mu$, không dễ hơn phương trình ban đầu. Có hai trường hợp dễ: $\mu$ chỉ phụ thuộc vào $t$, hoặc chỉ phụ thuộc vào $y$.

::: proposition prop:foe-integrating-factor (Thừa số tích phân theo một biến)
Cho $M$ và $N$ thuộc lớp $C^1$ trên một hình chữ nhật mở $U$.

1. Nếu $N \ne 0$ trên $U$ và $(M_y - N_t)/N = p(t)$ chỉ phụ thuộc vào $t$ thì $\mu(t) = e^{P(t)}$, với $P' = p$, là một thừa số tích phân.
2. Nếu $M \ne 0$ trên $U$ và $(N_t - M_y)/M = q(y)$ chỉ phụ thuộc vào $y$ thì $\mu(y) = e^{Q(y)}$, với $Q' = q$, là một thừa số tích phân.
:::

::: proof
Trong trường hợp 1, $\mu$ không phụ thuộc vào $y$, và $\mu' = p \mu$. Vậy
$$ (\mu M)_y = \mu M_y , \qquad (\mu N)_t = \mu' N + \mu N_t = \mu \big( (M_y - N_t) + N_t \big) = \mu M_y . $$
Hai đại lượng bằng nhau, và @thm:foe-exact-test áp dụng được trên hình chữ nhật. Trường hợp 2 là cùng phép tính với vai trò của $t$ và $y$ đổi chỗ: $(\mu M)_y = \mu' M + \mu M_y = \mu (N_t - M_y) + \mu M_y = \mu N_t = (\mu N)_t$.
:::

::: example ex:foe-linear-exact (Phương trình tuyến tính)
Phương trình tuyến tính $y' + a(t) y = b(t)$ là $M + N y' = 0$ với $M = a(t) y - b(t)$ và $N = 1$. Ở đây $(M_y - N_t)/N = a(t)$, nên $\mu = e^{A(t)}$ với $A' = a$, thừa số tích phân của N1. Sau phép nhân, hàm thế là $F = e^{A(t)} y - \int e^{A(t)} b(t) \, dt$, và $F = C$ là công thức @eq:foe-linear-solution.
:::

::: example ex:foe-mu-t (Một thừa số theo t)
Xét $(3ty + y^2) + (t^2 + ty) y' = 0$ với $t > 0$ và $y > 0$. Khi đó $M_y = 3t + 2y$ và $N_t = 2t + y$, nên phương trình không toàn phần. Nhưng
$$ \frac{M_y - N_t}{N} = \frac{t + y}{t(t + y)} = \frac{1}{t} , $$
nên $\mu = e^{\ln t} = t$. Phương trình $(3t^2 y + t y^2) + (t^3 + t^2 y) y' = 0$ là toàn phần, với hàm thế $F = t^3 y + \tfrac12 t^2 y^2$. Các nghiệm của nó thỏa mãn $t^3 y + \tfrac12 t^2 y^2 = C$. Đây là một phương trình bậc hai theo $y$, và nghiệm dương của nó là $y = -t + \sqrt{t^2 + 2C/t^2}$.
:::

Euler đã nghiên cứu kỹ các thừa số tích phân, và tìm ra chúng cho nhiều lớp phương trình (xem phần ghi chú). Một thừa số tích phân luôn tồn tại gần một điểm mà tại đó $N \ne 0$. Nếu $F$ là một hàm $C^1$ với $F_y \ne 0$ và không đổi dọc theo mỗi nghiệm thì @eq:foe-chain cho $F_t = F_y M/N$, nên $\mu = F_y/N$ là một thừa số tích phân. Nhưng để tìm $F$ thì trước hết phải giải phương trình, nên sự kiện này không cho một phương pháp.

::: check chk:foe-exact
1. Phương trình $(y \cos t + 2t) + (\sin t - 1) y' = 0$ có toàn phần không? Nếu có, hãy tìm một hàm thế.
2. Tìm một thừa số tích phân $\mu(y)$ cho $y + (2t - y e^y) y' = 0$.
3. Vì sao nghiệm của @ex:foe-exact-cubic với $y(0) = 1$ tồn tại với mọi $t$?
:::
