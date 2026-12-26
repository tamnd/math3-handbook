---
title: Định lý Montel
source: content/N5-complex-analysis/10-riemann-mapping/02-rmt-montel.md
source_hash: "cc5a2242"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{C}$ mọi dãy bị chặn đều có một dãy con hội tụ. Trong $C(U)$ điều này sai: các hàm $\sin(k x)$ trên một khoảng bị chặn bởi $1$, và không có dãy con nào hội tụ đều. Với các hàm chỉnh hình thì cận là đủ. Một cận trên một họ hàm chỉnh hình chặn các đạo hàm của chúng trên các tập nhỏ hơn, nhờ các đánh giá Cauchy, và định lý Arzelà-Ascoli làm phần còn lại.

## Họ bị chặn địa phương và họ chuẩn tắc

::: definition def:rmt-locally-bounded (Họ bị chặn địa phương)
Cho $U$ mở. Một họ $\mathcal{F}$ các hàm trên $U$ là **bị chặn địa phương** nếu với mỗi tập compact $K \subseteq U$ có một số $M_K$ với $|f(z)| \le M_K$ với mọi $f \in \mathcal{F}$ và mọi $z \in K$.
:::

::: lean def:rmt-locally-bounded
:::

Điều này tương đương với việc đòi hỏi một cận gần mỗi điểm: mỗi $a \in U$ có một đĩa $D(a, r)$ trên đó mọi phần tử của $\mathcal{F}$ bị chặn bởi cùng một số. Thật vậy, một tập compact được phủ bởi hữu hạn đĩa như vậy. Một họ bị chặn trên toàn bộ $U$ bởi một số là một **họ bị chặn địa phương**, nhưng điều ngược lại sai. Họ $\{ n z^n : n \ge 1 \}$ trên $\mathbb{D}$ bị chặn bởi $\max_n n r^n$ trên $\bar D(0, r)$, và nó không bị chặn trên $\mathbb{D}$.

::: definition def:rmt-normal-family (Họ chuẩn tắc)
Một họ $\mathcal{F} \subseteq H(U)$ là một **họ chuẩn tắc** nếu mọi dãy trong $\mathcal{F}$ có một dãy con hội tụ đều địa phương trên $U$.
:::

::: lean def:rmt-normal-family
:::

Giới hạn không nhất thiết thuộc $\mathcal{F}$, nhưng nó thuộc $H(U)$ theo @thm:cif-weierstrass. Theo ngôn ngữ không gian mêtric, $\mathcal{F}$ chuẩn tắc khi và chỉ khi bao đóng của nó trong $H(U)$ compact. Một số sách cũng cho phép các dãy con tiến tới $\infty$ đều địa phương. Ở đây ta không cho phép.

::: example ex:rmt-powers (Các lũy thừa của z)
Cho $f_n(z) = z^n$. Trên $\mathbb{D}$ họ này bị chặn bởi $1$, và $f_n \to 0$ đều địa phương, vì $|z^n| \le r^n$ trên $\bar D(0, r)$. Vậy họ này chuẩn tắc trên $\mathbb{D}$. Trên một miền chứa một điểm $a$ với $|a| = 1$ nó không chuẩn tắc. Một dãy con hội tụ đều địa phương sẽ hội tụ trên một đĩa quanh $a$. Đĩa đó chứa các điểm $z$ với $|z| > 1$, tại đó $|z^n| \to \infty$. @fig:rmt-montel cho thấy các hàm này trên trục thực.
:::

::: figure fig:rmt-montel {fig=n5-rmt-montel width=0.5}
Các hàm $x^n$ trên $[0, 1.25]$ với $n = 1, 3, 8, 20, 50$, bị cắt ở độ cao $1.25$. Bên trái $1$ chúng tiến tới $0$ đều trên mỗi khoảng $[0, r]$ với $r < 1$. Bên phải $1$ chúng tăng không bị chặn.
:::

## Tính đồng liên tục từ các đánh giá Cauchy

::: proposition prop:rmt-equicontinuous (Họ bị chặn địa phương là đồng liên tục)
Cho $\mathcal{F} \subseteq H(U)$ bị chặn địa phương, và cho $K \subseteq U$ compact. Khi đó có một số $L$ với $|f(z) - f(w)| \le L |z - w|$ với mọi $f \in \mathcal{F}$ và mọi $z, w \in K$ với $|z - w| < r$, trong đó $r > 0$ chỉ phụ thuộc vào $K$ và $U$. Nói riêng, các thu hẹp của các phần tử của $\mathcal{F}$ lên $K$ tạo thành một họ đồng liên tục (@def:asc-equicontinuous).
:::

::: proof
Khoảng cách $d$ từ $K$ tới tập đóng $\mathbb{C} \setminus U$ dương, vì $K$ compact. Chọn $r > 0$ với $3 r < d$, và đặt $K' = \{ z : \operatorname{dist}(z, K) \le 2 r \}$. Khi đó $K'$ là một tập con compact của $U$, và $|f| \le M$ trên $K'$ với mọi $f \in \mathcal{F}$. Mỗi điểm $\zeta$ với $\operatorname{dist}(\zeta, K) \le r$ có $\bar D(\zeta, r) \subseteq K'$, nên theo các đánh giá Cauchy (@thm:cif-estimates) $|f'(\zeta)| \le M/r$. Cho $z, w \in K$ với $|z - w| < r$. Đoạn $[z, w]$ nằm trong $D(z, r)$, nơi $|f'| \le M/r$, nên
$$ |f(z) - f(w)| = \Big| \int_{[w, z]} f'(\zeta) \, d\zeta \Big| \le \frac{M}{r} |z - w| . $$
Vậy $L = M/r$ thỏa mãn. Cho $\varepsilon > 0$, số $\delta = \min(r, \varepsilon / L)$ dùng được cho mọi $f$ tại mọi điểm của $K$.
:::

::: lean prop:rmt-equicontinuous
:::

## Định lý Montel

::: theorem thm:rmt-montel (Định lý Montel) {lean="none: thư viện này chỉ có việc các giới hạn là chỉnh hình, chưa có việc một họ bị chặn địa phương là chuẩn tắc"}
Một họ bị chặn địa phương $\mathcal{F} \subseteq H(U)$ là chuẩn tắc. Giới hạn của các dãy hội tụ trong họ là hàm chỉnh hình trên $U$.
:::

::: proof
Cho $(f_k)$ là một dãy trong $\mathcal{F}$ và cho $(K_n)$ là một dãy vét cạn của $U$. Trên tập compact $K_1$ các hàm $f_k$ bị chặn bởi cùng một số và đồng liên tục theo @prop:rmt-equicontinuous. Khi đó các phần thực $\operatorname{Re} f_k$ trên $K_1$ là một họ bị chặn và đồng liên tục trong $C(K_1)$, nên theo định lý Arzelà-Ascoli (@thm:asc-arzela-ascoli) một dãy con của chúng hội tụ đều trên $K_1$. Áp dụng định lý một lần nữa cho các phần ảo của dãy con này. Kết quả là một dãy con $(f_{1, k})$ của $(f_k)$ hội tụ đều trên $K_1$.

Tương tự, $(f_{1, k})$ có một dãy con $(f_{2, k})$ hội tụ đều trên $K_2$, và cứ thế. Dãy đường chéo $g_k = f_{k, k}$ là một dãy con của $(f_k)$, và từ chỉ số $n$ trở đi nó là một dãy con của $(f_{n, k})$, như trong @prop:asc-diagonal. Vậy $(g_k)$ hội tụ đều trên mọi $K_n$. Mọi tập con compact của $U$ nằm trong một $K_n$ nào đó, nên $(g_k)$ hội tụ đều địa phương. Giới hạn của nó chỉnh hình theo @thm:cif-weierstrass.
:::

Ta gọi @thm:rmt-montel là **định lý Montel**. Nó cho tính compact miễn phí một khi đã biết một cận, và các cận trong định lý ánh xạ đến từ đĩa: một họ các ánh xạ vào $\mathbb{D}$ bị chặn bởi $1$. Điều ngược lại cũng đúng: một họ chuẩn tắc thì bị chặn địa phương (@exr:rmt-montel-converse). Vậy trong $H(U)$ một tập có bao đóng compact khi và chỉ khi nó bị chặn địa phương, giống như trong $\mathbb{C}^n$, nơi một tập có bao đóng compact khi và chỉ khi nó bị chặn.

::: example ex:rmt-normal-families (Chuẩn tắc và không chuẩn tắc)
Họ tất cả các hàm chỉnh hình $f \colon \mathbb{D} \to \mathbb{D}$ bị chặn bởi $1$, nên nó chuẩn tắc. Họ $\{ n z : n \ge 1 \}$ trên $\mathbb{D}$ không chuẩn tắc: tại $z = 1/2$ các giá trị $n/2$ không có dãy con hội tụ nào. Họ các đa thức $p$ với $|p| \le 1$ trên $\mathbb{D}$ là chuẩn tắc, và các giới hạn của nó bao gồm $e^{z - 1}$, hàm này không phải là đa thức. Vậy giới hạn của một họ chuẩn tắc có thể nằm ngoài họ.
:::

Khẳng định cuối dễ kiểm tra. Các đa thức $s_n(z) = e^{-1} \sum_{k = 0}^{n} \frac{z^k}{k!}$ thỏa mãn $|s_n(z)| \le e^{-1} \sum_{k} \frac{1}{k!} = 1$ trên $\mathbb{D}$, và $s_n \to e^{z - 1}$ đều địa phương.

::: check chk:rmt-montel
Họ nào sau đây trên $\mathbb{D}$ là chuẩn tắc: (a) $\{ z^n + 1/n \}$; (b) $\{ e^{n z} \}$; (c) $\{ f \in H(\mathbb{D}) : |f(z)| \le \frac{1}{1 - |z|} \}$?
:::
