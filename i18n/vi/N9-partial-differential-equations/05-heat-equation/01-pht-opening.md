---
title: "Một giọt mực"
source: content/N9-partial-differential-equations/05-heat-equation/01-pht-opening.md
source_hash: "7a40007e"
translator: agent
reviewed_by: ""
---

## Phép co giãn

Gọi $u(x, t)$ là mật độ của mực, hoặc nhiệt độ của một vật, sao cho
$$ u_t = \Delta u . $$ {#eq:pht-heat}
Cho $u$ là một nghiệm, cho $\lambda > 0$, và đặt $v(x, t) = u(\lambda x, \lambda^2 t)$. Khi đó $v_t = \lambda^2 u_t$ và $\Delta v = \lambda^2 \Delta u$, với các đạo hàm ở vế phải lấy tại điểm $(\lambda x, \lambda^2 t)$, nên $v$ cũng là một nghiệm. Số $\frac{|x|^2}{t}$ không thay đổi, và ta chờ đợi rằng câu trả lời phụ thuộc vào số này.

Tổng lượng mực không đổi, chẳng hạn $\int u(x, t) \, dx = 1$. Hàm $u(\lambda x, \lambda^2 t)$ có tích phân bằng $\lambda^{-n}$, nên $\lambda^n u(\lambda x, \lambda^2 t)$ lại là một nghiệm có tổng lượng $1$ và xuất phát từ một giọt tại $0$. Nếu giọt mực chỉ có một tương lai thì
$$ \lambda^n u(\lambda x, \lambda^2 t) = u(x, t) \qquad \text{với mọi } \lambda > 0 . $$ {#eq:pht-scaling}
Lấy $\lambda = t^{-1/2}$. Khi đó $u(x, t) = t^{-n/2} \, u\big( t^{-1/2} x, 1 \big)$.

::: definition def:pht-similarity (Nghiệm tự đồng dạng)
Một **nghiệm tự đồng dạng** của phương trình truyền nhiệt là một nghiệm có dạng
$$ u(x, t) = t^{-\alpha} \, v\Big( \frac{x}{\sqrt t} \Big) , \qquad t > 0 , $$ {#eq:pht-similarity}
với một số $\alpha$ và một hàm $v$ trên $\mathbb{R}^n$, gọi là biên dạng.
:::

::: lean def:pht-similarity
:::

Ở mọi thời điểm, đồ thị của nó là cùng một đường cong, sai khác một phép kéo giãn theo hai trục. Cho $\alpha = \frac n2$, và tìm một biên dạng chỉ phụ thuộc vào khoảng cách, $v(y) = w(|y|)$. Với $r = \frac{|x|}{\sqrt t}$ ta được
$$ u_t = -t^{-n/2 - 1} \Big( \frac n2 w + \frac r2 w' \Big) , \qquad \Delta u = t^{-n/2 - 1} \Big( w'' + \frac{n-1}{r} w' \Big) , $$
trong đó công thức thứ hai suy ra từ quy tắc dây chuyền, dùng hai lần cho $r = |x| t^{-1/2}$ (cùng phép tính đó cho @eq:plp-radial-laplacian). Vậy $u$ giải @eq:pht-heat với $x \ne 0$ khi và chỉ khi $w'' + \frac{n-1}{r} w' + \frac r2 w' + \frac n2 w = 0$. Nhân với $r^{n-1}$, vế trái trở thành một đạo hàm:
$$ \Big( r^{n-1} w' + \tfrac12 r^n w \Big)' = 0 . $$ {#eq:pht-profile}
Hàm trong ngoặc là hằng. Nếu $w$ và $w'$ bị chặn khi $r \to 0$ và $n \ge 2$ thì hằng số đó bằng $0$. Với $n = 1$, hằng số bằng $w'(0)$, và số này bằng $0$ với một biên dạng chẵn và trơn. Vậy $w' = -\frac r2 w$, và $w(r) = b \, e^{-r^2/4}$. Tổng lượng $1$ xác định số $b$, vì $\int_{\mathbb{R}^n} e^{-|y|^2/4} \, dy = (4\pi)^{n/2}$ theo @prop:cvar-gaussian và phép đổi biến $y = 2z$.

## Nhân nhiệt

[[heat-kernel|Nhân nhiệt]] trên $\mathbb{R}^n$ là hàm
$$ K_t(x) = \frac{1}{(4\pi t)^{n/2}} \, e^{-|x|^2/(4t)} , \qquad x \in \mathbb{R}^n , \; t > 0 . $$ {#eq:pht-kernel}
N8 tìm ra nó bằng phép biến đổi Fourier (@def:fpde-heat-kernel), và có một họ hàng của nó trên đường tròn (@def:fwrk-heat-kernel). @fig:pht-scaling cho thấy các đường cong của @fig:pht-opening rơi lên cùng một đường cong như thế nào.

::: figure fig:pht-scaling {fig=n9-pht-scaling width=0.95}
(a) Nhân $K_t(x)$ với $n = 1$ và $t = \frac14, 1, 4$. (b) Cũng ba đường cong đó, với $\sqrt t \, K_t(x)$ vẽ theo $\frac{x}{\sqrt t}$. Chúng là một đường cong duy nhất, biên dạng $(4\pi)^{-1/2} e^{-y^2/4}$. Các điểm đánh dấu là các giá trị của ba đường cong.
:::

::: proposition prop:pht-kernel (Nhân nhiệt) {lean="none: thư viện này chỉ có việc nhân dương và có tích phân bằng `1`, chưa có phương trình nhiệt và quy tắc cho `K_s * K_t`"}
1. Hàm $K_t(x)$ dương và có các đạo hàm riêng liên tục mọi cấp trên $\mathbb{R}^n \times (0, \infty)$. Nó giải $u_t = \Delta u$ trên tập đó.
2. Với mọi $t > 0$ ta có $\int_{\mathbb{R}^n} K_t(x) \, dx = 1$ và $\int_{\mathbb{R}^n} |x|^2 K_t(x) \, dx = 2nt$.
3. Với mỗi $\delta > 0$, $\int_{|x| > \delta} K_t(x) \, dx \to 0$ khi $t \to 0$.
4. Ta có $K_s * K_t = K_{s+t}$ với $s, t > 0$.
:::

::: proof
Phần 1. Công thức cho thấy $K_t(x)$ dương và trơn. Phép tính ở trên cho phương trình khi $x \ne 0$. Hai vế đều liên tục, nên phương trình cũng đúng tại $x = 0$.

Phần 2. Phép đổi biến $x = \sqrt{4t} \, z$ cho $\int K_t \, dx = \pi^{-n/2} \int e^{-|z|^2} \, dz = 1$ theo @prop:cvar-gaussian. Tương tự, $\int |x|^2 K_t \, dx = 4t \, \pi^{-n/2} \int |z|^2 e^{-|z|^2} \, dz$. Theo định lý Fubini (@thm:fub-fubini), tích phân cuối bằng $n \pi^{(n-1)/2} \int_{\mathbb{R}} z^2 e^{-z^2} \, dz$. Một lần tích phân từng phần cho $\int_{\mathbb{R}} z^2 e^{-z^2} \, dz = \frac12 \int_{\mathbb{R}} e^{-z^2} \, dz = \frac12 \sqrt\pi$. Vậy kết quả là $4t \cdot \frac n2 = 2nt$.

Phần 3. Trên $|x| > \delta$ ta có $1 \le \frac{|x|^2}{\delta^2}$, nên theo phần 2, tích phân không vượt quá $\frac{2nt}{\delta^2}$.

Phần 4. Theo @thm:ftr-gaussian và quy tắc đổi thang đo (@prop:ftr-rules), biến đổi Fourier của $K_t$ là $e^{-4\pi^2 t |\xi|^2}$. Phép biến đổi biến tích chập thành tích (@thm:ftr-convolution), nên hai vế có cùng biến đổi $e^{-4\pi^2 (s + t) |\xi|^2}$. Theo @cor:ftr-injective, chúng bằng nhau hầu khắp nơi, và cả hai đều liên tục. @exr:pht-semigroup cho một chứng minh không dùng phép biến đổi.
:::

Theo phần 4, một giọt lan ra trong thời gian $s$ rồi trong thời gian $t$ thì đã lan ra trong thời gian $s + t$. Theo phần 3, ở các thời điểm nhỏ, gần như toàn bộ lượng mực nằm gần $0$. Vậy $K_t$ là nghiệm tự đồng dạng của giọt mực.

::: example ex:pht-ink (Mực đi xa đến đâu?)
Theo phần 2, trung bình của bình phương khoảng cách tới điểm xuất phát bằng $2nt$, hay $2nkt$ với hệ số khuếch tán $k$. Với các phân tử nhỏ trong nước, $k$ vào khoảng $10^{-9} \, \mathrm{m^2/s}$. Trong một ống mảnh, ứng với $n = 1$, căn của trung bình bình phương sau một ngày bằng $\sqrt{2 \cdot 10^{-9} \cdot 86400} \, \mathrm{m} = 0.0131 \, \mathrm{m}$. Sau $100$ ngày, nó bằng $13$ xentimét. Trên khoảng cách $10^{-5} \, \mathrm{m}$, cỡ của một tế bào, sự khuếch tán mất khoảng $0.05 \, \mathrm{s}$. Trong một cái cốc, mực lan nhanh hơn nhiều, vì nước chuyển động.

Một nửa lượng mực trong ống nằm trong $|x| \le 0.954 \sqrt{kt}$, và $90$ phần trăm nằm trong $|x| \le 2.326 \sqrt{kt}$. Với $kt = 1$, đó là các số $r$ sao cho $\int_{-r}^r K_1 \, dx = 0.5$ và $0.9$.
:::

Đám mực không có một mép trước thực sự. Khoảng cách $\sqrt{2kt}$ tăng với tốc độ $\sqrt{k/(2t)}$, tốc độ này lớn lúc đầu rồi dần tới $0$. Với phương trình vận chuyển của Chương 2, tốc độ là hằng.

::: check chk:pht-opening
1. Mực cần một giờ để một nửa lượng mực ở xa điểm xuất phát hơn một xentimét. Khi nào thì một nửa lượng mực ở xa hơn ba xentimét?
2. Chứng minh rằng $u(x, t) = x$ và $u(x, t) = x^2 + 2t$ là các nghiệm với $n = 1$. Với $\alpha$ nào trong @eq:pht-similarity thì chúng là các nghiệm tự đồng dạng?
3. Tính $K_t(0)$ với $n = 1$ và $t = 1$. Nó giảm đi bao nhiêu lần khi $t$ tăng lên $100$ lần?
:::
