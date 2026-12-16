---
title: "Bài tập"
source: content/C1-numerical-analysis/01-floating-point/exercises.md
source_hash: "bb563a9d"
translator: agent
reviewed_by: ""
---

::: exercise exr:flp-single {level=1}
Độ chính xác đơn IEEE có $\beta = 2$, $p = 24$, $e_{\min} = -126$ và $e_{\max} = 127$.

1. Tìm $\varepsilon_{\mathrm{mach}}$, $u$, số lớn nhất, số chuẩn nhỏ nhất và số dưới chuẩn nhỏ nhất, dưới dạng lũy thừa của 2 và dưới dạng thập phân.
2. Định dạng này cần bao nhiêu bit cho dấu, cho số mũ và cho các chữ số sau $d_0$?
3. Một số trong định dạng này giữ được khoảng bao nhiêu chữ số thập phân đúng?
:::

::: exercise exr:flp-count {level=1}
1. Đếm các số của hệ $F(2, 3, -1, 2)$ trong @ex:flp-toy, kể cả các số âm và $0$.
2. Chứng minh rằng $F(\beta, p, e_{\min}, e_{\max})$ có $(e_{\max} - e_{\min} + 1)(\beta - 1) \beta^{p - 1}$ số chuẩn dương và $\beta^{p - 1} - 1$ số dưới chuẩn dương.
3. Đếm các số của độ chính xác kép. So sánh với $2^{64}$ mẫu của 64 bit, và giải thích sự chênh lệch.
:::

::: exercise exr:flp-tenth {level=1}
1. Tìm khai triển nhị phân của $0.1$. Khối chữ số nào lặp lại?
2. Làm tròn nó đến 53 chữ số nhị phân có nghĩa, và chứng minh rằng $\operatorname{fl}(0.1) = (1.1001\,1001 \ldots 1001\,1010)_2 \cdot 2^{-4}$, trong Go viết là `0x1.999999999999ap-4`.
3. $\operatorname{fl}(0.1)$ lớn hơn hay nhỏ hơn $0.1$? Sai số tương đối của nó là $5.55 \cdot 10^{-17}$. Hãy biểu diễn sai số này theo đơn vị $u$.
:::

::: exercise exr:flp-exact {level=1}
1. Trong độ chính xác kép, kết quả nào sau đây bằng đúng số thực chính xác: $\operatorname{fl}(2^{60} + 1)$, $\operatorname{fl}(3/2)$, $\operatorname{fl}(0.75 - 0.5)$, $\operatorname{fl}(1/3)$ và $\operatorname{fl}(2^{-1074}/2)$? Nêu lý do cho từng kết quả.
2. Chứng minh rằng với các số $x \ne y$ của độ chính xác kép, $\operatorname{fl}(x - y) \ne 0$. Dùng sự kiện mọi số của định dạng đều là một bội nguyên của $2^{-1074}$.
3. Một bộ xử lý đưa các kết quả dưới chuẩn về $0$ sẽ làm hỏng khẳng định của phần 2. Tìm $x \ne y$ với $x - y$ có độ lớn dưới $2^{-1022}$.
:::

::: exercise exr:flp-delta-sharp {level=2}
Chứng minh dạng mạnh hơn của @thm:flp-rounding: $\operatorname{fl}(x) = x(1 + \delta)$ với $\lvert \delta \rvert \le u/(1 + u)$. Xét riêng hai trường hợp $\beta^{e} \le \lvert x \rvert < \beta^{e}(1 + u)$ và $\lvert x \rvert \ge \beta^{e}(1 + u)$, và chứng minh rằng $x = 1 + u$ đạt được cận này.
:::

::: exercise exr:flp-product {level=2}
1. Cho $x_1, \dots, x_n$ là các số của $F$, và cho $\hat{P}$ là tích của chúng tính theo một thứ tự bất kỳ theo mô hình chuẩn, không tràn số và không có kết quả nào dưới miền chuẩn. Chứng minh rằng $\hat{P} = x_1 \cdots x_n (1 + \theta)$ với $\lvert \theta \rvert \le \gamma_{n - 1}$.
2. Cho một cận cùng loại với giá trị tính được của $x_1 x_2 / (x_3 x_4)$.
3. So sánh với @thm:flp-recursive-sum. Vì sao sai số tương đối của một tích nhỏ với mọi dữ liệu, còn của một tổng thì không?
:::

::: exercise exr:flp-sterbenz-fails {level=2}
1. Trong hệ $F(2, 3, -1, 2)$ của @ex:flp-toy, tìm hai số $x > y > 0$ có hiệu không thuộc hệ. Kiểm tra rằng chúng không thỏa mãn $y/2 \le x \le 2y$.
2. Chứng minh rằng điều kiện của @lem:flp-sterbenz không thể nới thành $y/2 \le x \le 3y$: tìm các số của $F(2, 3, -1, 2)$ với $2y < x \le 3y$ có hiệu không thuộc hệ.
3. Kiểm tra rằng chứng minh của @lem:flp-sterbenz đúng với mọi cơ số $\beta$. Sau đó, trong hệ thập phân với $p = 3$, tìm các số $x > 2y > 0$ có hiệu cần nhiều hơn ba chữ số.
:::

::: exercise exr:flp-rewrite {level=2}
Viết lại mỗi biểu thức để nó không bị triệt tiêu với $x$ đã cho, và kiểm tra công thức của bạn bằng Go tại một giá trị của $x$.

1. $\dfrac{1}{x + 1} - \dfrac{1}{x}$ với $x$ lớn.
2. $\sqrt{x^2 + 1} - 1$ với $x$ nhỏ.
3. $\sin(a + x) - \sin a$ với $x$ nhỏ và $a$ cố định.
:::

::: exercise exr:flp-condition-examples {level=2}
1. Tìm $\kappa_f(x)$ với $f(x) = \log x$. Nó lớn ở đâu?
2. Tìm $\kappa_f(x)$ với $f(x) = x^{n}$. Vì sao nó không phụ thuộc vào $x$?
3. Với tổng $f(x) = x_1 + \dots + x_n$, đo một thay đổi của dữ liệu bằng $\varepsilon = \max_i \lvert \Delta x_i \rvert / \lvert x_i \rvert$. Chứng minh rằng số điều kiện là $\sum_i \lvert x_i \rvert / \lvert \sum_i x_i \rvert$, và rằng @ex:flp-backward-sum cùng @thm:flp-forward-backward cho lại @eq:flp-sum-forward.
:::

::: exercise exr:flp-backward-subtraction {level=2}
1. Chứng minh rằng hiệu tính được $\operatorname{fl}(x - y)$ của hai số của $F$ là hiệu chính xác của $x(1 + \delta)$ và $y(1 + \delta)$, nên sai số ngược của nó không quá $u$ khi cả hai dữ liệu đều được phép thay đổi.
2. Bây giờ chỉ cho $x$ thay đổi. Tìm thay đổi tương đối của $x$ làm cho $\operatorname{fl}(x - y)$ chính xác, và chỉ ra bằng một ví dụ rằng nó có thể lớn hơn $u$ nhiều.
3. Điều này nói gì về việc chọn chuẩn trong @eq:flp-backward-error?
:::

::: exercise exr:flp-float32-sum {level=2 compute=true}
Chép `SumRecursive`, `SumPairwise` và `SumKahan` của `examples/C1/floating` thành các phiên bản cho `float32`. Lấy $n = 10^{8}$ số theo phân phối đều trên $[0, 1]$, lưu chúng trong `float32`, và tính tổng bằng ba phương pháp trong `float32` và bằng `SumKahan` trong `float64`.

1. Lấy tổng có bù trong `float64` làm giá trị chính xác, và in sai số tương đối của mỗi kết quả `float32`.
2. Tổng đệ quy trong `float32` ngừng tăng gần $2^{24} \approx 1.7 \cdot 10^{7}$. Giải thích vì sao, bằng $\operatorname{ulp}$.
3. So sánh ba sai số với các cận của @thm:flp-recursive-sum, @prop:flp-pairwise và @thm:flp-kahan, và với @fig:flp-summation.
:::

::: exercise exr:flp-dekker {level=3}
Bài tập này chứng minh trường hợp chính của khẳng định đứng sau @thm:flp-kahan. Cho $s \ge y \ge 0$ là các số của một hệ với $\beta = 2$, và cho $t = \operatorname{fl}(s + y)$.

1. Chứng minh rằng $s \le t \le 2s$, và kết luận theo @lem:flp-sterbenz rằng $\operatorname{fl}(t - s) = t - s$.
2. Chứng minh rằng $(t - s) - y$ thuộc $F$, nên dòng 5 của @alg:flp-kahan là chính xác.
3. Kết luận rằng với các số hạng không âm, chứng minh của @thm:flp-kahan không cần giả thiết nào, miễn là mỗi tổng riêng ít nhất bằng số hạng tiếp theo.
:::

::: exercise exr:flp-running-bound {level=3}
Làm lại phép suy ra @eq:flp-running mà không bỏ số hạng nào. Chứng minh rằng
$$ \lvert \hat{q}_0 - p(x) \rvert \le \frac{u}{1 - u} \Bigl( 2 \sum_{i = 0}^{n} \lvert \hat{q}_i \rvert \lvert x \rvert^{i} - \lvert \hat{q}_0 \rvert - \lvert \hat{q}_n \rvert \lvert x \rvert^{n} \Bigr) $$
khi $\mu$ được tính chính xác. Sau đó tính cận bằng tay với $p(x) = x^2 - 2x + 1$ tại $x = 1 + 2^{-27}$, nơi giá trị tính được là $0$ và giá trị đúng là $2^{-54}$.
:::

::: exercise exr:flp-root-condition {level=3}
Cho $r$ là một nghiệm đơn của một đa thức $p$, và cho $p_t(x) = p(x) + t x^{k}$.

1. Chứng minh rằng với mọi $\lvert t \rvert$ nhỏ, đa thức $p_t$ có đúng một nghiệm $r(t)$ trong một khoảng cố định quanh $r$, và $r(t)$ khả vi tại $t = 0$ với $r'(0) = -r^{k}/p'(r)$.
2. Suy ra @eq:flp-root-shift, và rằng số điều kiện tương đối của $r$ như một hàm của $a_k \ne 0$ là $\lvert a_k r^{k - 1}/p'(r) \rvert$.
3. Với một nghiệm $r$ bội 2, chứng minh rằng một thay đổi $t$ có thể dịch nghiệm đi khoảng $\sqrt{\lvert t \rvert}$.
:::

::: exercise exr:flp-kahan-full {level=4 source=kahan1965}
Chứng minh đầy đủ @thm:flp-kahan, không có giả thiết nào về dòng 5 của @alg:flp-kahan, và tìm hằng số trong số hạng $O(nu^2)$. Sau đó đọc ghi chú một trang của Kahan, nơi phương pháp được đưa ra, và chứng minh của [@goldberg1991, Theorem 8].
:::

::: exercise exr:flp-wilkinson-roots {level=4 source=wilkinson1959}
Dùng @eq:flp-root-shift để tính số điều kiện tương đối của mỗi nghiệm của đa thức Wilkinson @eq:flp-wilkinson theo $a_{19}$. Giải thích vì sao các nghiệm từ 10 đến 19 trở thành số phức dưới một thay đổi $2^{-23}$, trong khi các nghiệm đến 8 vẫn là số thực, và so sánh với tường thuật của Wilkinson.
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao `0.1 + 0.2 == 0.3` là sai trong một chương trình, và vì sao giá trị in ra `0.1` không có nghĩa là số được lưu là chính xác.
- Một chương trình cho đáp số sai. Thảo luận cách bạn quyết định bài toán có điều kiện xấu hay thuật toán không ổn định, với @fig:flp-error-model và các ví dụ của chương này.
- Nên dùng một phương pháp cộng chậm nhưng luôn chính xác, hay một phương pháp nhanh mà chính xác với hầu hết dữ liệu? Thảo luận với chi phí và các cận của @sec:flp-sums.
- Dự án nhỏ: viết một chương trình Go tính giá trị của $(x - 2)^9$ ở dạng khai triển tại nhiều điểm gần 2, bằng lược đồ Horner và cận sai số chạy cùng phép tính. Vẽ một đồ thị giống @fig:flp-horner, và chỉ ra nơi dấu của giá trị tính được là đáng tin.
