---
title: Chặn từng điểm và chặn đều
source: content/N3-real-analysis/10-arzela-ascoli/02-asc-bounded.md
source_hash: "ea00633e"
translator: agent
reviewed_by: ""
---

Từ đây trở đi, $K$ là một không gian mêtric compact và $C(K)$ là không gian Banach các hàm thực liên tục trên $K$, với chuẩn max $\lVert f \rVert_\infty = \max_{x \in K} |f(x)|$ (@thm:nsp-ck-banach). Một tập bị chặn của $C(K)$ là một họ có một cận chung cho mọi giá trị của mọi hàm trong họ. Một điều kiện yếu hơn chỉ đòi một cận tại mỗi điểm.

::: definition def:asc-pointwise-bounded (Họ bị chặn từng điểm)
Một họ $\mathcal{F}$ các hàm thực trên một tập $X$ là một **họ bị chặn từng điểm** khi $\sup_{f \in \mathcal{F}} |f(x)| < \infty$ với mỗi $x \in X$. Nó **bị chặn đều** khi $\sup_{f \in \mathcal{F}} \sup_{x \in X} |f(x)| < \infty$.
:::

::: lean def:asc-pointwise-bounded
:::

Một tập con của $C(K)$ bị chặn đều khi và chỉ khi nó là một tập bị chặn của không gian định chuẩn $C(K)$. Một họ bị chặn đều thì bị chặn từng điểm. Chiều ngược lại sai, ngay cả trên $[0, 1]$.

::: example ex:asc-pointwise-not-uniform (Chặn từng điểm mà không chặn đều)
Với $n \ge 1$, cho $f_n$ là hàm lều trên $[0, 1]$ bằng $0$ bên ngoài $(\tfrac1{2n}, \tfrac1n)$ và nhận giá trị $n$ tại trung điểm $\tfrac{3}{4n}$. Tại $x = 0$, mọi giá trị đều bằng $0$. Tại $x > 0$, chỉ những $n$ với $\tfrac{1}{2n} < x$ và $x < \tfrac1n$ cho một giá trị khác $0$, và có nhiều nhất hữu hạn $n$ như thế. Vậy họ bị chặn từng điểm. Nhưng $\lVert f_n \rVert_\infty = n$, nên họ không bị chặn đều. Họ không đồng liên tục tại $0$: với mỗi $\delta > 0$ và mỗi $n > 1/\delta$, điểm $\tfrac{3}{4n}$ nằm trong khoảng cách $\delta$ tới $0$, và $f_n$ thay đổi một lượng $n \ge 1$ giữa hai điểm.
:::

Các cái lều dốc dần khi chúng cao dần. Trên một không gian compact, tính đồng liên tục cấm điều này, và các cận từng điểm trở thành một cận chung.

::: proposition prop:asc-uniform-bound (Các họ đồng liên tục thì bị chặn)
Cho $\mathcal{F} \subseteq C(K)$ đồng liên tục và bị chặn từng điểm. Khi đó $\mathcal{F}$ bị chặn đều.
:::

::: proof
Theo @thm:asc-uniform-equicontinuity, họ là đồng liên tục đều. Lấy $\delta$ ứng với $\varepsilon = 1$ trong @eq:asc-uniformly-equicontinuous. Không gian compact $K$ hoàn toàn bị chặn, nên nó có một $\delta$-lưới hữu hạn $x_1, \dots, x_m$ (@def:cpt-epsilon-net). Đặt $M_i = \sup_{f \in \mathcal{F}} |f(x_i)|$, số này hữu hạn vì họ bị chặn từng điểm. Với $x \in K$, chọn $i$ sao cho $d(x, x_i) < \delta$. Khi đó với mỗi $f \in \mathcal{F}$,
$$ |f(x)| \le |f(x_i)| + |f(x) - f(x_i)| < \max(M_1, \dots, M_m) + 1 . $$
:::

::: lean prop:asc-uniform-bound
:::

Chứng minh dùng hữu hạn điểm tại đó các giá trị đã được biết, và tính đồng liên tục mang cận từ các điểm đó tới toàn bộ $K$. Định lý Arzelà và Ascoli trong @sec:asc-theorem dùng cùng ý này cho sự hội tụ thay cho các cận.

Cả hai giả thiết, về $K$ và về $\mathcal{F}$, đều cần thiết. Các hàm $f_n(x) = \min(x, n)$ trên $[0, \infty)$ có độ dốc nhiều nhất là $1$, nên chúng tạo thành một họ đồng liên tục đều. Tại mỗi $x$ chúng bị chặn bởi $x$. Nhưng $\sup_x f_n(x) = n$, nên không có một số nào chặn tất cả các hàm đó. Ở đây không gian $[0, \infty)$ không compact.

## Lại nói về định lý Osgood

@prop:baire-osgood cho một cận trên một hình cầu nào đó, với mọi họ hàm liên tục trên một không gian đầy đủ mà bị chặn tại mỗi điểm. Cận đó đến từ định lý phạm trù Baire, và nó không kiểm soát được gì bên ngoài hình cầu đó. @prop:asc-uniform-bound cho cận trên toàn bộ $K$, và chứng minh của nó ngắn hơn, nhưng nó đòi tính đồng liên tục. Hai kết quả trả lời hai câu hỏi khác nhau. Định lý Baire dùng được cho mọi họ, còn tính đồng liên tục là một giả thiết mạnh, chỉ đúng với những họ đặc biệt, chẳng hạn các nghiệm của một phương trình vi phân.

## Bao đóng của các họ đồng liên tục

Định lý của mục sau nói về các tập đóng của $C(K)$. Một giới hạn của các hàm trong một họ đồng liên tục giữ nguyên số $\delta$.

::: lemma lem:asc-closure (Bao đóng giữ tính đồng liên tục)
Cho $\mathcal{F}$ là một họ hàm thực trên một không gian mêtric $X$, và cho $\overline{\mathcal{F}}$ là tập các hàm $g \colon X \to \mathbb{R}$ là giới hạn từng điểm của các dãy trong $\mathcal{F}$. Nếu $\mathcal{F}$ đồng liên tục tại $x_0$, hoặc đồng liên tục đều, thì $\overline{\mathcal{F}}$ cũng vậy, với cùng số $\delta$ cho mỗi $\varepsilon$. Nếu $\mathcal{F}$ bị chặn từng điểm, thì $\overline{\mathcal{F}}$ cũng vậy. Nói riêng, bao đóng trong $C(K)$ của một tập đồng liên tục và bị chặn từng điểm là đồng liên tục và bị chặn từng điểm.
:::

::: proof
Cho $g = \lim f_n$ theo từng điểm với $f_n \in \mathcal{F}$. Cho $\varepsilon > 0$, và cho $\delta$ ứng với $\varepsilon/2$ tại $x_0$ đối với họ $\mathcal{F}$. Nếu $d(x, x_0) < \delta$, thì $|f_n(x) - f_n(x_0)| < \varepsilon/2$ với mọi $n$, và qua giới hạn $|g(x) - g(x_0)| \le \varepsilon/2 < \varepsilon$. Cùng lập luận đó dùng được cho điều kiện đều. Cận $|f_n(x)| \le \sup_{f \in \mathcal{F}} |f(x)|$ cũng chuyển qua giới hạn. Hội tụ đều kéo theo hội tụ từng điểm, nên bao đóng trong $C(K)$ nằm trong $\overline{\mathcal{F}}$.
:::

::: check chk:asc-bounded
1. Họ $\{ f_n(x) = \sin(nx) \}$ trên $[0, \pi]$ có bị chặn từng điểm không? Có bị chặn đều không?
2. Họ $\{ f_n(x) = n x \}$ trên $[0, 1]$ có bị chặn từng điểm không? Nó có đồng liên tục tại $0$ không?
3. Trong chứng minh của @prop:asc-uniform-bound, vì sao ta không thể dùng trực tiếp cận từng điểm tại mỗi điểm của $K$?
:::
