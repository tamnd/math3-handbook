---
title: "Bài tập"
source: content/N9-partial-differential-equations/07-separation-eigenfunctions/exercises.md
source_hash: "d491faf1"
translator: agent
reviewed_by: ""
---

::: exercise exr:psv-rod-two {level=1}
Hãy giải phương trình truyền nhiệt trên thanh $0 < x < \pi$ với hai đầu ở nhiệt độ $0$ và giá trị ban đầu $\sin x + 3 \sin 2x$. Tại thời điểm nào thì độ lớn của sóng thứ hai bằng $1$ phần trăm độ lớn của sóng thứ nhất?
:::

::: exercise exr:psv-square-five {level=1}
Hãy tìm năm trị riêng khác nhau đầu tiên của hình vuông đơn vị và bội của mỗi trị riêng. Hãy dùng @eq:psv-box.
:::

::: exercise exr:psv-disc-data {level=1}
Hãy tìm hàm điều hòa trong hình tròn đơn vị có giá trị biên $\cos^2\theta$, dưới dạng một đa thức theo $x$ và $y$. Sau đó hãy viết nghiệm ứng với một hàm liên tục $g(\theta)$ thành một chuỗi theo $r^m \cos m\theta$ và $r^m \sin m\theta$. Tại sao chuỗi này hội tụ khi $r < 1$?
:::

::: exercise exr:psv-p2 {level=1}
Hãy viết $r^2 P_2(\cos\theta)$ và $r^3 P_3(\cos\theta)$ thành các đa thức theo $x$, $y$, $z$, trong đó $z = r\cos\theta$. Hãy kiểm tra rằng đa thức thứ nhất là điều hòa. Hàm điều hòa nào trong hình cầu đơn vị có giá trị biên $z^2$?
:::

::: exercise exr:psv-insulated {level=2}
Một thanh $0 < x < L$ có hai đầu mút cách nhiệt, $u_x = 0$. Cho $g$ liên tục trên $[0, L]$. Hãy giải phương trình truyền nhiệt bằng một chuỗi côsin, và chứng minh rằng $u$ liên tục đến tận $t = 0$. Thay cho nguyên lý cực đại, hãy dùng sự kiện $K_t * G$ bị chặn bởi $\max |G|$, trong đó $K_t$ là nhân nhiệt @eq:pht-kernel. Hãy chứng tỏ rằng $u$ dần tới trung bình của $g$, và cho biết tốc độ.
:::

::: exercise exr:psv-rectangle-ab {level=2}
Cho $a \ge b$. Hãy tìm các trị riêng của hình chữ nhật $(0, a) \times (0, b)$. Hình chữ nhật nào có diện tích $1$ có $\lambda_1$ nhỏ nhất? Với những $a$ và $b$ nào thì $\lambda_2$ là trị riêng kép? Tích nào ứng với $\lambda_3$ nếu $a > b$?
:::

::: exercise exr:psv-ball {level=2}
Hãy chứng tỏ rằng $\frac{\sin \pi r}{r}$, với giá trị $\pi$ tại $0$, là một hàm riêng của hình cầu đơn vị trong $\mathbb{R}^3$ ứng với trị riêng $\pi^2$. Tại sao $\lambda_1 = \pi^2$?
:::

::: exercise exr:psv-plucked {level=2}
Một dây có chiều dài $L$ được kéo tại điểm giữa lên độ cao $h$ rồi thả ra. Vậy $g(x) = \frac{2h}{L} \min(x, L - x)$, và vận tốc ban đầu bằng $0$. Hãy tìm chuỗi. Hãy chứng tỏ rằng chuỗi hội tụ đều và @eq:psv-dalembert đúng. Hàm $u$ không khả vi tại đâu? Hàm $u$ giải phương trình sóng theo nghĩa nào?
:::

::: exercise exr:psv-trial-square {level=2}
Hãy dùng $x(1 - x)y(1 - y)$ làm hàm thử nghiệm trên hình vuông đơn vị. Hãy so sánh chặn nhận được với $\lambda_1$. Từ đó suy ra chặn nào cho $\pi$?
:::

::: exercise exr:psv-poincare {level=3}
Hãy chứng minh @prop:psv-poincare. Hãy bắt đầu với một hàm thử trên một đường thẳng cắt ngang khoảng giữa hai mặt phẳng, và dùng chuỗi sin của nó. Với khẳng định cuối, hãy cho $(u_j)$ là một dãy Cauchy theo chuẩn $D(u, u)^{1/2}$.
:::

::: exercise exr:psv-dimension {level=3}
Hãy chứng minh @prop:psv-dimension. Với các đa thức $p$ và $q$ có hệ số thực, gọi $p(\partial)$ là toán tử vi phân có được khi thay $x_i$ bằng $\partial_i$, và đặt $[p, q] = (p(\partial) q)(0)$. Hãy chứng tỏ rằng đây là một tích trong trên $\mathcal{P}_l$ và $[r^2 s, q] = [s, \Delta q]$. Với phần 3, hãy dùng đồng nhất thức Green thứ hai trong hình cầu đơn vị.
:::

::: exercise exr:psv-addition {level=3}
Cho $Y_1, \dots, Y_{2l+1}$ là một cơ sở trực chuẩn của các hàm điều hòa cầu bậc $l$. Định lý cộng nói rằng với $\omega, y \in S$
$$ \sum_{j=1}^{2l+1} Y_j(\omega) Y_j(y) = \frac{2l+1}{4\pi} P_l(\omega \cdot y) . $$
Hãy kiểm tra định lý này với $l = 1$ bằng tính toán trực tiếp. Sau đó hãy chứng minh nó với mọi $l$.
:::

::: exercise exr:psv-monotone {level=3}
Hãy chứng minh @cor:psv-monotone. Với các cạnh cách nhiệt, các trị riêng của một hình chữ nhật ứng với các tích của côsin trong @prop:psv-rectangle, và trị riêng thấp nhất bằng $0$. Hãy tìm một hình chữ nhật nằm trong hình vuông đơn vị mà trị riêng thứ hai với các cạnh cách nhiệt nhỏ hơn trị riêng tương ứng của hình vuông.
:::

::: exercise exr:psv-neumann-cube {level=3}
Hàm $N_1$ của @lem:psv-cube đếm các trị riêng của một hình lập phương có các mặt cách nhiệt.

1. Hãy chứng tỏ rằng $N_0$ và $N_1$ tuân theo cùng một luật @eq:psv-weyl.
2. Cho $n = 2$. Hãy chứng tỏ rằng $N_1 - N_0 = 2\lfloor R \rfloor + 1$, và biểu diễn số $L(R)$ các $m \in \mathbb{Z}^2$ với $|m| \le R$ qua $N_0$ và $\lfloor R \rfloor$.
3. Người ta biết rằng $L(R) = \pi R^2 + o(R)$. Hãy tìm số hạng thứ hai của $N_0$ và của $N_1$ cho một hình vuông, và so sánh dấu của chúng.
:::

::: exercise exr:psv-weyl-courant {level=4 source=weyl1912}
Weyl làm việc với các toán tử tích phân, còn Courant với công thức min-max [@courant1920]. Với một toán tử tự liên hợp compact $T$, gọi $\mu_1(T) \ge \mu_2(T) \ge \cdots$ là các trị riêng dương của nó, kể cả bội, tiếp theo là các số không nếu chỉ có hữu hạn trị riêng dương.

1. Hãy chứng minh bất đẳng thức Weyl $\mu_{i+j-1}(T_1 + T_2) \le \mu_i(T_1) + \mu_j(T_2)$ với $i, j \ge 1$.
2. Cho $k \mu_k(T_1) \to A$, $k \mu_k(T_2) \to 0$ và $k \mu_k(-T_2) \to 0$ khi $k \to \infty$. Hãy chứng tỏ rằng $k \mu_k(T_1 + T_2) \to A$. Vậy một thay đổi nhỏ của toán tử không làm thay đổi luật.
3. Cho $U \subset \mathbb{R}^2$ bị chặn và mở. Giả sử với $0 < \rho \le 1$, diện tích của tập các điểm có khoảng cách đến $\partial U$ không quá $\rho$ không vượt quá $C_0 \rho$. Hãy chứng minh một chặn sai số kiểu chặn mà Courant tìm ra,
$$ \Big| N(\lambda) - \frac{|U| \lambda}{4\pi} \Big| \le C \sqrt\lambda \log \lambda \qquad (\lambda \ge 2) . $$
Hãy dùng các hình vuông lớn ở xa $\partial U$ và các hình vuông nhỏ ở gần nó, với các cạnh $1, \frac12, \frac14, \dots$ cho đến khoảng $\frac{1}{\sqrt\lambda}$.
:::

::: exercise exr:psv-isospectral {level=4 source=gordonwebbwolpert1992}
Gordon, Webb và Wolpert đã tìm ra hai miền phẳng không tương đẳng nhưng có cùng các trị riêng. Đây là một chứng minh của Buser, Conway, Doyle và Semmler cho một cặp miền loại này [@buserconwaydoylesemmler1994].

Cho $T$ là một tam giác gần đều, có các cạnh $a$, $b$, $c$ với ba độ dài khác nhau. Một bản sao được gắn vào một tam giác dọc theo một cạnh của nó là ảnh gương của tam giác đó qua cạnh này. Miền $U$ là phần trong của hợp bảy tam giác. Hãy gắn $1$, $2$, $4$ vào tam giác $0$ dọc theo các cạnh $a$, $b$, $c$. Sau đó gắn $6$ vào $1$ dọc theo $c$, $5$ vào $2$ dọc theo $a$, và $3$ vào $4$ dọc theo $b$. Miền $U'$ được tạo theo cùng cách từ $0'$, nhưng ở bước thứ hai ta gắn $6'$ vào $1'$ dọc theo $b$, $5'$ vào $2'$ dọc theo $c$, và $3'$ vào $4'$ dọc theo $a$.

1. Hãy chứng tỏ rằng hai tập mở bị chặn có cùng các trị riêng thì có cùng thể tích, nếu biên của chúng là các tập có độ đo không.
2. Hãy gấp một hàm $f$ trên $U$ thành bảy hàm $f_0, \dots, f_6$ trên $T$. Hãy tìm một ánh xạ $f \mapsto f'$ từ $V(U)$ vào $V(U')$ bắt đầu bằng $f_0' = f_1 + f_2 + f_4$ và $f_1' = f_0 + f_5 - f_4$. Hãy chứng minh rằng ánh xạ này biến hàm riêng thành hàm riêng, và $U$ và $U'$ có cùng các trị riêng với cùng các bội.
3. Hãy chứng tỏ rằng $U$ và $U'$ không tương đẳng.
:::

::: exercise exr:psv-count-disc {level=2 compute=true}
Hãy tính $N(\lambda)$ của hình tròn đơn vị với $\lambda = 100$, $400$, $1000$, $2500$ và $10000$ từ các không điểm của các hàm Bessel. Hãy so sánh với $\frac\lambda4$, và với $\frac\lambda4 - \frac{\sqrt\lambda}{2}$. Tại sao bạn được phép dừng ở số $m$ đầu tiên không có không điểm $j_{m,k} \le \sqrt\lambda$ nào?
:::

::: exercise exr:psv-lean {level=1 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng với mọi số tự nhiên $n$, hàm $e^{-n^2 t} \sin nx$ giải $u_t = u_{xx}$ và bằng $0$ tại $x = 0$ và $x = \pi$.
:::

## Cùng trao đổi

- Bernoulli nghe thấy một dây đàn phát ra nhiều âm cùng lúc, và kết luận rằng mọi chuyển động đều là tổng của các sóng sin. Đôi tai của ông đã chứng minh được điều gì, và chưa chứng minh được điều gì?
- Hãy giải thích cho một người bạn tại sao một cái trống không có cao độ rõ ràng còn một dây đàn thì có. Bạn sẽ thay đổi gì ở một cái trống để nó có cao độ?
- Luật Weyl nghe được diện tích của một cái trống. Một danh sách các âm còn có thể chứa những thông tin nào khác?
- Dự án: hãy căng một tấm màng mỏng lên một cái bát tròn, rắc muối lên, rồi hát vào nó hoặc đặt một chiếc loa gần nó. Hãy vẽ các đường mà muối nằm yên ở các âm khác nhau, và tìm $m$ và $k$ cho mỗi hình.
