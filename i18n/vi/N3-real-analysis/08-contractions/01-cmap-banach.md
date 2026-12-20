---
title: Ánh xạ co và định lý điểm bất động
source: content/N3-real-analysis/08-contractions/01-cmap-banach.md
source_hash: "9d51e966"
translator: agent
reviewed_by: ""
---

Một [điểm bất động]{.idx} của một ánh xạ $f \colon X \to X$ là một điểm $p$ với $f(p) = p$. Một ánh xạ co của N1 là một ánh xạ trên một đoạn thu nhỏ mọi khoảng cách theo một hệ số $L < 1$ (@def:contraction). Định nghĩa này chỉ dùng khoảng cách, nên nó có nghĩa trong mọi không gian mêtric.

::: definition def:cmap-contraction (Ánh xạ co)
Cho $(X, d)$ là một không gian mêtric. Một ánh xạ $f \colon X \to X$ là một **ánh xạ co trên không gian mêtric**, hay gọn hơn là một ánh xạ co, nếu có một số $L$ với $0 \le L < 1$ và
$$ d(f(x), f(y)) \le L \, d(x, y) \qquad \text{với mọi } x, y \in X . $$ {#eq:cmap-contraction}
Một số $L$ như vậy là một hằng số co của $f$.
:::

::: lean def:cmap-contraction
:::

Một ánh xạ co là một ánh xạ Lipschitz với hằng số nhỏ hơn $1$ (@def:mcont-lipschitz), nên nó liên tục. Trong @fig:cmap-shrinking-images, một ánh xạ co của mặt phẳng biến một hình tròn vào một hình tròn nhỏ hơn, rồi lại vào một hình tròn nhỏ hơn nữa, và các ảnh khép lại tại một điểm.

::: figure fig:cmap-shrinking-images {fig=n3-cmap-shrinking-images width=0.55}
Một hình tròn $D$ và các ảnh $f(D), \dots, f^5(D)$ của nó qua ánh xạ $f$ quay mặt phẳng một góc $40^\circ$ quanh gốc tọa độ, thu nhỏ nó theo hệ số $0.6$ rồi tịnh tiến nó theo vectơ $(1, 0.4)$. Các bán kính co lại theo hệ số $0.6$ ở mỗi bước, và các hình tròn khép lại tại điểm bất động $p$ của $f$.
:::

Ta viết $f^n$ cho hợp của $n$ bản sao của $f$, với $f^0$ là ánh xạ đồng nhất. Với một điểm $x_0$, dãy $x_n = f^n(x_0)$ là dãy các bước lặp của $x_0$, và $x_{n+1} = f(x_n)$.

::: theorem thm:cmap-banach (Định lý điểm bất động Banach)
Cho $(X, d)$ là một không gian mêtric đầy đủ không rỗng, và cho $f \colon X \to X$ là một ánh xạ co với hằng số $L$. Khi đó:

1. $f$ có đúng một điểm bất động $p$;
2. với mỗi $x_0 \in X$, các bước lặp $x_n = f^n(x_0)$ hội tụ về $p$;
3. cận tiên nghiệm đúng với mọi $n$:
$$ d(x_n, p) \le \frac{L^n}{1 - L} \, d(x_0, x_1) . $$ {#eq:cmap-apriori}
:::

::: proof
Với $n \ge 1$, @eq:cmap-contraction cho $d(x_n, x_{n+1}) = d(f(x_{n-1}), f(x_n)) \le L \, d(x_{n-1}, x_n)$. Bằng quy nạp, $d(x_n, x_{n+1}) \le L^n d(x_0, x_1)$. Theo @prop:cmpl-geometric-steps với $C = d(x_0, x_1)$ và $r = L$, dãy $(x_n)$ là một dãy Cauchy, và $d(x_n, x_m) \le L^n d(x_0, x_1)/(1 - L)$ với $m > n$. Không gian $X$ đầy đủ, nên $x_n$ có một giới hạn $p$.

Ánh xạ $f$ liên tục, nên $f(x_n) \to f(p)$. Nhưng $f(x_n) = x_{n+1} \to p$, và một dãy có nhiều nhất một giới hạn (@prop:mtop-limit-unique). Vậy $f(p) = p$. Nếu $q$ là một điểm bất động thứ hai, thì $d(p, q) = d(f(p), f(q)) \le L \, d(p, q)$. Vì $L < 1$, điều này buộc $d(p, q) = 0$, nên $q = p$. Điều này chứng minh phần 1 và 2. Với phần 3, cho $m \to \infty$ trong cận của $d(x_n, x_m)$, dùng tính liên tục của khoảng cách.
:::

::: lean thm:cmap-banach
:::

Cận tiên nghiệm cho biết trước cần bao nhiêu bước để đạt một độ chính xác mong muốn. Một cận thứ hai dùng bước cuối cùng của phép lặp, và nó thường sắc hơn nhiều.

::: proposition prop:cmap-a-posteriori (Cận hậu nghiệm)
Cho $f$, $L$ và $p$ như trong @thm:cmap-banach. Khi đó với mỗi $x \in X$
$$ d(x, p) \le \frac{d(x, f(x))}{1 - L} , $$ {#eq:cmap-distance-bound}
và các bước lặp thỏa mãn $d(x_n, p) \le \dfrac{L}{1 - L} \, d(x_{n-1}, x_n)$ với $n \ge 1$.
:::

::: proof
Theo bất đẳng thức tam giác, $d(x, p) \le d(x, f(x)) + d(f(x), f(p)) \le d(x, f(x)) + L \, d(x, p)$. Chuyển số hạng cuối sang vế trái và chia cho $1 - L$. Với cận thứ hai, $d(x_n, p) = d(f(x_{n-1}), f(p)) \le L \, d(x_{n-1}, p)$, và @eq:cmap-distance-bound với $x = x_{n-1}$ cho $d(x_{n-1}, p) \le d(x_{n-1}, x_n)/(1 - L)$.
:::

::: lean prop:cmap-a-posteriori
:::

Cận @eq:cmap-distance-bound nói nhiều hơn cận cho các bước lặp. Một điểm mà $f$ chỉ dịch đi một chút thì ở gần điểm bất động. Vậy độ lớn của $d(x, f(x))$ kiểm tra được mọi nghiệm xấp xỉ, dù nó đến từ đâu.

## Trường hợp một đoạn

Một đoạn đóng $I$ của $\mathbb{R}$ là một tập đóng của không gian đầy đủ $\mathbb{R}$, nên nó đầy đủ theo @thm:cmpl-closed-subspace. Với $X = I$, @thm:cmap-banach và @prop:cmap-a-posteriori cho lại @thm:contraction-fixed-point của N1. N1 tìm các hằng số co từ đạo hàm: nếu $g$ biến $I$ vào chính nó và $|g'| \le L < 1$ trên $I$, thì $g$ là một ánh xạ co với hằng số $L$ (@prop:num-derivative-contraction).

Với $g = \cos$ trên $[0, 1]$, các giá trị nằm trong $[\cos 1, 1] \subseteq [0, 1]$, và $|g'| = |\sin| \le \sin 1 \approx 0.8415$. @fig:cmap-opening cho thấy các bước lặp từ $x_0 = 0$, và @exr:cmap-cosine so sánh hai cận cho chúng.

Phương pháp này cũng dùng được trong mặt phẳng, với chuẩn max $|(x, y)|_\infty = \max(|x|, |y|)$ và khoảng cách mà nó sinh ra.

::: example ex:cmap-plane-system (Một hệ hai phương trình)
Xét hệ
$$ x = \tfrac13 \sin(x + y) , \qquad y = \tfrac13 \cos(x - y) . $$
Đặt $f(x, y) = \big( \tfrac13 \sin(x + y), \tfrac13 \cos(x - y) \big)$ trên $\mathbb{R}^2$. Hàm sin và hàm côsin là các hàm Lipschitz với hằng số $1$, nên
$$ \tfrac13 |\sin(x + y) - \sin(x' + y')| \le \tfrac13 \big( |x - x'| + |y - y'| \big) \le \tfrac23 \, |(x, y) - (x', y')|_\infty , $$
và cận tương tự đúng với tọa độ thứ hai. Vậy $f$ là một ánh xạ co của không gian đầy đủ $(\mathbb{R}^2, d_\infty)$ với $L = \tfrac23$, và hệ có đúng một nghiệm. Từ $(0, 0)$, bước lặp đầu tiên là $(0, \tfrac13)$, nên để sai số dưới $10^{-6}$, cận tiên nghiệm cần $(\tfrac23)^n \le 10^{-6}$, tức là $n \ge 35$. Cận hậu nghiệm $2 \, d_\infty(x_{n-1}, x_n)$ xuống dưới $10^{-6}$ tại $n = 14$. Nghiệm là $(0.154873, 0.328331)$, chính xác tới sáu chữ số thập phân.
:::

## Hai điều kiện

Cả hai điều kiện của @thm:cmap-banach đều cần thiết. Ánh xạ $f(x) = x/2$ trên không gian $(0, 1]$ là một ánh xạ co với $L = \tfrac12$, nhưng nó không có điểm bất động, vì các bước lặp của nó hội tụ về $0$, nằm ngoài không gian. Không gian này không đầy đủ.

Hệ số $L < 1$ phải như nhau với mọi cặp điểm. Việc $f$ thu nhỏ từng khoảng cách là chưa đủ.

::: example ex:cmap-no-fixed-point (Một ánh xạ thu nhỏ khoảng cách mà không có điểm bất động)
Đặt $f(x) = \sqrt{x^2 + 1}$ trên $\mathbb{R}$. Đạo hàm $x/\sqrt{x^2 + 1}$ của nó có độ lớn nhỏ hơn $1$, nên định lý giá trị trung bình cho $|f(x) - f(y)| < |x - y|$ với $x \ne y$. Nhưng $f(x) > |x| \ge x$ với mọi $x$, nên $f$ không có điểm bất động. Tỉ số $|f(x) - f(y)|/|x - y|$ dần tới $1$ khi $x$ và $y$ dần tới $\infty$, nên không có hằng số $L < 1$ nào dùng được.
:::

@sec:cmap-beyond chỉ ra rằng trên một không gian compact, điều kiện yếu hơn $d(f(x), f(y)) < d(x, y)$ là đủ. Chương 6 đã tìm được một điểm bất động của mỗi ánh xạ liên tục từ $[0, 1]$ vào chính nó, không cần điều kiện nào về khoảng cách (@ex:mcon-fixed-point). Chứng minh đó không cho tính duy nhất, cũng không cho cách tìm điểm đó. Nguyên lý ánh xạ co cho cả hai, và thêm một cận sai số.

::: check chk:cmap-banach
1. $f(x) = x/2 + 1$ có là một ánh xạ co của $\mathbb{R}$ không? Tìm điểm bất động của nó và $f^n(0)$.
2. $f(x) = x^2$ có là một ánh xạ co của $[0, \tfrac13]$ không? Của $[0, 1]$ thì sao?
3. Một ánh xạ co với $L = \tfrac12$ dịch điểm $x$ đi $d(x, f(x)) = 10^{-3}$. Hãy chặn khoảng cách từ $x$ tới điểm bất động.
:::
