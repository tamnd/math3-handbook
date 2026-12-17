---
title: Định lý Denjoy
source: content/N10-dynamical-systems/06-circle-homeomorphisms/05-rotn-denjoy.md
source_hash: "d6d8d62a"
translator: agent
reviewed_by: ""
---

Ví dụ của Denjoy là một vi phôi $C^1$, và các khoảng lang thang co lại dọc theo quỹ đạo với một tốc độ mà đạo hàm theo kịp được. Nếu đạo hàm biến thiên quá ít, các khoảng không thể co lại đủ nhanh. Mục này chứng minh định lý Denjoy: một vi phôi $C^2$ của đường tròn có số quay vô tỉ thì liên hợp với phép quay.

## Các lần trở về gần nhất

Chứng minh so sánh ánh xạ tại những thời điểm một quỹ đạo trở về gần điểm xuất phát nhất. Với một số thực $t$, gọi $\| t \|$ là khoảng cách từ nó tới số nguyên gần nhất, để $\| n\rho \|$ là khoảng cách trên đường tròn từ $0$ tới $R_\rho^n(0)$.

Cho $\rho$ vô tỉ. Một số $q \ge 1$ là một *thời điểm trở về gần nhất* của $\rho$ nếu $\| q\rho \| < \| j\rho \|$ với $1 \le j < q$. Số $1$ là một thời điểm như vậy, và có vô hạn thời điểm như vậy, vì $\| j\rho \|$ không bao giờ bằng $0$ nhưng nhận những giá trị nhỏ tùy ý, theo @thm:orb-irrational-rotation. @sec:rotn-link-t1 tìm tất cả chúng từ liên phân số của $\rho$; với tỉ số vàng chúng là các số Fibonacci $1, 2, 3, 5, 8, \ldots$

::: lemma lem:rotn-disjoint-arcs (Các cung cho tới một lần trở về gần nhất)
Cho $f$ là một đồng phôi đường tròn có số quay vô tỉ $\rho$, cho $q$ là một thời điểm trở về gần nhất của $\rho$, và cho $x \in \mathbb{S}$. Gọi $J_0$ là cung ngắn hơn trong hai cung mở có các đầu mút $-q\rho$ và $0$, có độ dài $\| q\rho \|$. Gọi $J$ là cung mở có các đầu mút $f^{-q}(x)$ và $x$ chạy theo cùng chiều với $J_0$. Như vậy $J$ chạy từ $f^{-q}(x)$ tới $x$ theo chiều dương nếu $J_0$ chạy từ $-q\rho$ tới $0$ theo chiều dương, và từ $x$ tới $f^{-q}(x)$ trong trường hợp ngược lại. Khi đó các cung $J, f(J), \ldots, f^{q-1}(J)$ đôi một rời nhau.
:::

::: proof
Trước hết cho $f = R_\rho$ và $x = 0$. Khi đó $J = J_0$ là một cung có độ dài $\| q\rho \|$ với các đầu mút $0$ và $-q\rho$, và $R_\rho^i(J)$ là chính cung đó dời đi một đoạn $i\rho$. Hai cung có cùng độ dài $\| q\rho \|$ mà chồng lên nhau thì có các đầu mút tương ứng cách nhau ít hơn $\| q\rho \|$. Với $0 \le i < k < q$, các đầu mút của $R_\rho^i(J)$ và $R_\rho^k(J)$ khác nhau $(k - i)\rho$ theo modulo $1$, và $\| (k - i)\rho \| > \| q\rho \|$ vì $0 < k - i < q$. Vậy các cung rời nhau.

Với một $f$ tổng quát, các cung $f^i(J)$ có các đầu mút trong quỹ đạo của $x$, tại các vị trí $i - q$ và $i$. Theo @prop:rotn-order, các điểm $f^n(x)$, $-q \le n < q$, nằm trên đường tròn theo cùng thứ tự vòng như các điểm $n\rho$. Hai cung có đầu mút trong một quỹ đạo có chồng lên nhau hay không chỉ phụ thuộc vào thứ tự vòng của bốn đầu mút và vào chiều của các cung. Vậy các cung $f^i(J)$ rời nhau vì các cung $R_\rho^i(J_0)$ rời nhau.
:::

## Định lý

Ta đo mức biến thiên của đạo hàm bằng biến phân toàn phần của $\log f'$ quanh đường tròn, như trong @def:bv-variation của N3:
$$ V = \sup \sum_{i = 1}^{k} | \log f'(t_i) - \log f'(t_{i-1}) | , $$
lấy trên mọi bộ điểm $t_0 < t_1 < \cdots < t_k = t_0 + 1$. Nếu $f$ thuộc lớp $C^2$, thì $\log f'$ thuộc lớp $C^1$ và $V = \int_0^1 |f''/f'| \, dt$ hữu hạn, theo @prop:bv-lipschitz.

::: theorem thm:rotn-denjoy (Định lý Denjoy)
Cho $f$ là một vi phôi đường tròn $C^1$ có số quay vô tỉ $\rho$, và giả sử $\log f'$ có biến phân bị chặn $V < \infty$. Nói riêng, $f$ có thể là một vi phôi đường tròn $C^2$ bất kỳ. Khi đó $f$ không có khoảng lang thang nào, và $f$ liên hợp với phép quay $R_\rho$.
:::

::: proof
Chứng minh dựa vào một cận cho độ méo của $f^q$. Cho $x$ và $y$ là các điểm sao cho các cung giữa $f^i(x)$ và $f^i(y)$, với $0 \le i < q$, đôi một rời nhau. Theo quy tắc dây chuyền,
$$ | \log (f^q)'(x) - \log (f^q)'(y) | \le \sum_{i=0}^{q-1} | \log f'(f^i(x)) - \log f'(f^i(y)) | \le V , $$ {#eq:rotn-distortion}
vì $q$ số hạng là các hiệu của $\log f'$ trên các cung rời nhau, và tổng của chúng không vượt quá biến phân toàn phần.

Cho $q$ là một thời điểm trở về gần nhất và $x \in \mathbb{S}$, và đặt $y = f^{-q}(x)$. Theo @lem:rotn-disjoint-arcs, các cung $f^i(J)$ giữa $f^i(y)$ và $f^i(x)$ rời nhau với $0 \le i < q$. Vậy @eq:rotn-distortion đúng, và vì $(f^{-q})'(x) = 1/(f^q)'(y)$,
$$ (f^q)'(x) \, (f^{-q})'(x) = \frac{(f^q)'(x)}{(f^q)'(y)} \ge e^{-V} . $$ {#eq:rotn-denjoy-product}

Bây giờ giả sử $I$ là một khoảng lang thang, và viết $|I|$ cho độ dài của một cung. Các cung $f^n(I)$, $n \in \mathbb{Z}$, rời nhau, nên $\sum_n |f^n(I)| \le 1$, và $|f^n(I)| \to 0$ khi $|n| \to \infty$. Với mỗi $q$, các cung $I, f(I), \ldots, f^{q-1}(I)$ rời nhau, nên @eq:rotn-distortion đúng với hai điểm bất kỳ của $I$, và tương tự với $f^{-q}$ và các cung $f^{-1}(I), \ldots, f^{-q}(I)$. Theo định lý giá trị trung bình có $\xi$ và $\eta$ trong $I$ với $|f^q(I)| = (f^q)'(\xi) |I|$ và $|f^{-q}(I)| = (f^{-q})'(\eta) |I|$. Cố định $x \in I$. Khi đó, dùng cận độ méo hai lần và @eq:rotn-denjoy-product,
$$ |f^q(I)| \, |f^{-q}(I)| \ge e^{-2V} (f^q)'(x) (f^{-q})'(x) |I|^2 \ge e^{-3V} |I|^2 $$
với mọi thời điểm trở về gần nhất $q$. Có vô hạn thời điểm như vậy, và vế trái dần tới $0$ dọc theo chúng. Đây là một mâu thuẫn, nên $f$ không có khoảng lang thang nào.

Theo thảo luận sau @def:rotn-wandering-interval, khi đó tập $\Omega$ của @thm:rotn-poincare là cả đường tròn, mọi quỹ đạo đều trù mật, và $f$ liên hợp với $R_\rho$ theo phần 2 của định lý đó.
:::

Phép liên hợp $h$ của định lý Denjoy là một phép đồng phôi, nhưng nó không nhất thiết trơn. Arnold chứng minh rằng $h$ giải tích khi $f$ là một ánh xạ giải tích gần một phép quay và $\rho$ thỏa mãn một điều kiện Diophantus, điều kiện giữ nó cách xa các phân số có mẫu số nhỏ. Herman chứng minh một phiên bản toàn cục: với hầu hết mọi $\rho$, một $f$ trơn liên hợp trơn với $R_\rho$ [@arnold1961; @herman1979]. Với các $\rho$ vô tỉ khác, phép liên hợp có thể không trơn, và thậm chí không liên tục tuyệt đối.

Kết luận của định lý Denjoy mở rộng được cho các ánh xạ như các ánh xạ Arnold $f_{\omega, 1}$, vốn không phải là vi phôi tại một điểm. Yoccoz chứng minh rằng các ánh xạ này cũng không có khoảng lang thang, bằng một nghiên cứu tinh tế hơn về độ méo gần điểm tới hạn [@demelo1993]. Vậy với $0 \le K \le 1$, mọi thành viên của họ Arnold có số quay vô tỉ đều liên hợp với một phép quay, và mọi quỹ đạo đều trù mật.

::: check chk:rotn-denjoy
1. Tính biến phân $V$ của $\log F'$ với ánh xạ Arnold $F_{\omega, K}$ khi $K = \frac12$.
2. Vì sao định lý Denjoy không áp dụng được cho ví dụ của Denjoy trong @prop:rotn-denjoy-example?
3. Ánh xạ Arnold $f_{\omega, 1}$ có phải là một vi phôi $C^2$ không?
:::
