---
title: Bài tập
source: content/F3-set-theory/04-transfinite-recursion/exercises.md
source_hash: "8ed157bc"
translator: agent
reviewed_by: ""
---

::: exercise exr:tfr-induction-facts {level=1}
Chứng minh mỗi mệnh đề bằng quy nạp siêu hạn, với ba trường hợp của @prop:tfr-induction-three ở nơi chúng có ích.

1. Đặt $F(0) = \emptyset$, $F(\alpha + 1) = F(\alpha) \cup \{F(\alpha)\}$ và $F(\lambda) = \bigcup_{\beta < \lambda} F(\beta)$ với các giới hạn $\lambda$. Khi đó $F(\alpha) = \alpha$ với mỗi $\alpha$.
2. Đặt $g(0) = 1$, $g(\alpha + 1) = g(\alpha) + 1$ và $g(\lambda) = \lambda$ với các giới hạn $\lambda$. Tính $g(3)$, $g(\omega)$ và $g(\omega + 2)$. Sau đó chứng tỏ rằng $g(\alpha) = \alpha + 1$ với mỗi $\alpha < \omega$ và $g(\alpha) = \alpha$ với mỗi $\alpha \ge \omega$.
:::

::: exercise exr:tfr-ranks-small {level=1}
Trên tập $A = \{1, 2, \dots, 12\}$, đặt $y \mathrel{R} x$ khi $y$ chia hết $x$ và $y \ne x$.

1. Tính hạng của mỗi phần tử của $A$ bằng quy tắc của @sec:tfr-well-founded.
2. Đưa ra một xích giảm dài nhất từ $12$.
3. Chứng tỏ rằng hạng của $n$ là số thừa số nguyên tố của $n$, tính cả bội.
:::

::: exercise exr:tfr-which-well-founded {level=1}
Quan hệ nào sau đây là bị chặn dưới tốt? Với mỗi quan hệ không bị chặn dưới tốt, hãy đưa ra một tập khác rỗng không có phần tử tối tiểu.

1. $y \mathrel{R} x \iff y > x$, trên $\omega$.
2. $y \mathrel{R} x \iff y \subsetneq x$, trên tập các tập con hữu hạn của $\omega$.
3. $y \mathrel{R} x \iff y = x + 1$, trên $\omega$.
4. $y \mathrel{R} x \iff |y| < |x|$, trên tập các số nguyên, với $|y|$ là giá trị tuyệt đối.
5. $\in$ trên một tập bất kỳ.
6. Một quan hệ hữu hạn không có chu trình $x_0 \mathrel{R} x_1 \mathrel{R} \dots \mathrel{R} x_k \mathrel{R} x_0$, với $k \ge 0$. Chứng minh câu trả lời của bạn.
:::

::: exercise exr:tfr-which-extensional {level=1}
Quan hệ nào sau đây có tính ngoại diên (@def:tfr-extensional)?

1. $<$ trên $\omega$.
2. $\in$ trên tập $\{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$.
3. $\in$ trên tập $\{\{\emptyset\}, \{\{\emptyset\}\}\}$.
4. Quan hệ chia hết thực sự trên $\{1, 2, 3, 6\}$.
5. Quan hệ chia hết thực sự trên $\{1, 2, 4, 8\}$.
:::

::: exercise exr:tfr-wf-induction-proof {level=2}
Chứng minh @prop:tfr-well-founded-induction. Sau đó dùng nó để chứng minh: nếu $R$ bị chặn dưới tốt trên $A$ và $F$ và $F'$ là các hàm trên $A$ với $F(x) = G(x, F \restriction \operatorname{pred}_R(x))$ và $F'(x) = G(x, F' \restriction \operatorname{pred}_R(x))$ với mỗi $x$, thì $F = F'$.
:::

::: exercise exr:tfr-descending {level=2}
Cho $R$ là một quan hệ trên một tập $A$.

1. Chứng minh rằng nếu $R$ bị chặn dưới tốt, thì không có dãy $(x_n)_{n \in \omega}$ nào trong $A$ với $x_{n+1} \mathrel{R} x_n$ với mỗi $n$.
2. Giả sử $R$ không bị chặn dưới tốt, và cho $X$ là một tập con khác rỗng của $A$ không có phần tử tối tiểu. Dựng một dãy như trong phần 1, chọn $x_0$ rồi chọn mỗi $x_{n+1}$ từ $x_n$. Hãy nói phép dựng thực hiện những lựa chọn nào. Chương 7 đặt tên cho nguyên lý cho phép chúng, tiên đề chọn phụ thuộc.
3. Chứng tỏ rằng với một tập hữu hạn $A$ không cần nguyên lý chọn nào: $R$ bị chặn dưới tốt khi và chỉ khi nó không có chu trình.
:::

::: exercise exr:tfr-iterates {level=2}
Cho $f$ và $g$ là các hàm chuẩn tắc.

1. Chứng minh rằng $f \circ g$ là chuẩn tắc.
2. Chứng minh rằng nếu $f(\alpha) > \alpha$, thì các lần lặp $f^n(\alpha)$ tăng ngặt, nên cận trên nhỏ nhất của chúng là một số thứ tự giới hạn.
3. Với $f(\alpha) = \omega + \alpha$, tính các lần lặp $f^n(1)$ với $n \le 3$ và cận trên nhỏ nhất của chúng. So sánh với $\sup_n f^n(0)$.
4. Với $h(\alpha) = \alpha + 1$, tính $\sup_n h^n(0)$. Nó có phải là một điểm bất động của $h$ không? Giả thiết nào của @thm:tfr-fixed-point không thỏa?
:::

::: exercise exr:tfr-hf-ranks {level=2}
Quan hệ thuộc trên mỗi tập là bị chặn dưới tốt, nên mỗi phần tử của một tập hữu hạn bắc cầu $T$ có một hạng trong $(T, \in)$.

1. Chứng tỏ rằng hạng của $x$ không phụ thuộc vào tập bắc cầu $T$ chứa $x$.
2. Tính hạng của $\emptyset$, $\{\emptyset\}$, $\{\{\emptyset\}\}$, $\{\emptyset, \{\emptyset\}\}$ và $\{\{\{\emptyset\}\}\}$.
3. Chứng minh rằng hạng của số tự nhiên $n$ là $n$.
4. Chứng minh rằng một tập hữu hạn di truyền có hạng $n$ khi và chỉ khi nó thuộc $H_{n+1}$ và không thuộc $H_n$, với các tập $H_n$ của @sec:zfc-hereditarily-finite.
:::

::: exercise exr:tfr-which-normal {level=2}
Hàm lớp nào sau đây là chuẩn tắc? Với mỗi hàm không chuẩn tắc, hãy nói điều kiện nào của @def:tfr-normal không thỏa.

1. $f(\alpha) = \alpha + 2$.
2. $f(0) = 5$, $f(\alpha + 1) = f(\alpha) + 1$, $f(\lambda) = \sup_{\beta < \lambda} f(\beta)$.
3. $f(0) = 0$, $f(\alpha + 1) = f(\alpha) + 2$, $f(\lambda) = \sup_{\beta < \lambda} f(\beta) + 1$.
4. $f(\alpha) = \sup \{\beta + 1 : \beta < \alpha\}$.
:::

::: exercise exr:tfr-recursion-proof {level=3}
Chứng minh @thm:tfr-recursion-wf. Gọi một tập $D \subseteq A$ là đóng xuống dưới nếu $y \mathrel{R} x$ và $x \in D$ kéo theo $y \in D$. Gọi một hàm $g$ là một xấp xỉ nếu tập xác định của nó là một tập $D$ đóng xuống dưới và $g(x) = G(x, g \restriction \operatorname{pred}_R(x))$ với mỗi $x \in D$.

1. Chứng minh rằng hai xấp xỉ trùng nhau trên giao của các tập xác định của chúng.
2. Với $x \in A$, gọi $\downarrow x$ là tập đóng xuống dưới nhỏ nhất chứa $x$. Chứng tỏ rằng nó tồn tại, và chứng minh bằng @prop:tfr-well-founded-induction rằng mỗi $x$ có một xấp xỉ với tập xác định $\downarrow x$.
3. Chứng tỏ rằng hợp của các xấp xỉ này là hàm $F$ của định lý, và nó là duy nhất.
4. Hãy nói chứng minh của bạn dùng tiên đề thay thế ở đâu.
:::

::: exercise exr:tfr-fixed-point-proof {level=3}
Chứng minh @thm:tfr-fixed-point. Cho $f$ là chuẩn tắc và $\beta = \sup_n f^n(\alpha)$.

1. Chứng minh rằng $f(\beta) = \beta$, trong hai trường hợp của văn bản: các lần lặp dừng ở một điểm bất động, hoặc chúng tăng ngặt.
2. Chứng minh rằng $\alpha \le \beta$, và mỗi điểm bất động $\delta \ge \alpha$ có $f^n(\alpha) \le \delta$ với mỗi $n$. Suy ra $\beta$ là điểm bất động nhỏ nhất $\ge \alpha$.
3. Cho $S$ là một tập khác rỗng các điểm bất động. Chứng minh rằng $\sup S$ là một điểm bất động. Xét riêng trường hợp $S$ có phần tử lớn nhất.
4. Chứng minh rằng có một hàm chuẩn tắc $g$ có các giá trị là các điểm bất động của $f$, theo thứ tự tăng dần.
:::

::: exercise exr:tfr-mostowski-proof {level=3}
Hoàn thành chứng minh của @thm:tfr-mostowski. Cho $R$ bị chặn dưới tốt và ngoại diên trên $A$, và cho $\pi$ và $T$ như trong chứng minh.

1. Chứng minh rằng $\pi$ là đơn ánh. Dùng @prop:tfr-well-founded-induction trên tập các $x$ sao cho $\pi(x) = \pi(y)$ kéo theo $x = y$ với mỗi $y \in A$.
2. Chứng minh rằng $\pi(y) \in \pi(x)$ kéo theo $y \mathrel{R} x$.
3. Cho $T'$ là một tập bắc cầu và $\sigma : A \to T'$ là một song ánh với $y \mathrel{R} x \iff \sigma(y) \in \sigma(x)$. Chứng minh rằng $\sigma(x) = \{\sigma(y) : y \mathrel{R} x\}$ với mỗi $x$. Suy ra $\sigma = \pi$ và $T' = T$.
:::

::: exercise exr:tfr-collapse-omega {level=3}
1. Tính phép co Mostowski của $(\omega, <)$. Chứng minh câu trả lời của bạn bằng quy nạp.
2. Trên $\omega$, đặt $\prec$ là thứ tự $1 \prec 2 \prec 3 \prec \dots \prec 0$: thứ tự thông thường trên các số nguyên dương, với $0$ đứng sau tất cả chúng. Tính phép co của $(\omega, \prec)$ và ảnh của nó.
3. Trang bị cho $\omega \times \omega$ thứ tự từ điển. Tính phép co của điểm $(1, 0)$, điểm $(1, 3)$ và điểm $(2, 0)$.
:::

::: exercise exr:tfr-hartogs {level=4 source=hartogs1915}
Bài tập này chứng minh định lý Hartogs mà không dùng tiên đề chọn. Cho $X$ là một tập.

1. Chứng tỏ rằng các cặp $(Y, <)$ với $Y \subseteq X$ và $<$ là một thứ tự tốt trên $Y$ tạo thành một tập $W(X)$, bằng tiên đề tách từ $\mathcal{P}(X) \times \mathcal{P}(X \times X)$.
2. Gửi mỗi cặp trong $W(X)$ tới kiểu thứ tự của nó, ảnh của phép co Mostowski của nó (@ex:tfr-collapse-well-order). Chứng tỏ bằng tiên đề thay thế rằng các kiểu thứ tự tạo thành một tập $h(X)$.
3. Chứng tỏ rằng $h(X)$ là tập các số thứ tự $\alpha$ mà có một đơn ánh $\alpha \to X$, rằng $h(X)$ là một số thứ tự, và rằng không có đơn ánh $h(X) \to X$ nào.
4. Giả sử với hai tập bất kỳ $A$ và $B$ có một đơn ánh $A \to B$ hoặc một đơn ánh $B \to A$. Chứng minh rằng mỗi tập đều có thể được sắp thứ tự tốt.
5. Đọc phần tóm tắt bài báo năm 1915 của Hartogs trong phần ghi chú. Ông làm việc trong hệ tiên đề nào, và kết quả của ông cho thấy gì về tính so sánh được của các tập và tiên đề chọn?
:::

::: exercise exr:tfr-cantor-derived {level=4 source=cantor1883}
Với một tập đóng $P$ các số thực, tập dẫn xuất $P'$ của nó là tập các điểm giới hạn của nó. Đó là các $x$ sao cho mỗi khoảng mở quanh $x$ chứa một điểm của $P$ khác $x$. Định nghĩa $P^{(0)} = P$, $P^{(\alpha + 1)} = (P^{(\alpha)})'$, và $P^{(\lambda)} = \bigcap_{\beta < \lambda} P^{(\beta)}$ với các giới hạn $\lambda$.

1. Tính $P'$ và $P''$ với $P = \{0\} \cup \{1/n : n \ge 1\}$. Chứng tỏ rằng $P = \{0\} \cup \{1/m + 1/n : m, n \ge 1\}$ là đóng, và tính $P'$, $P''$ và $P'''$.
2. Chứng minh rằng mỗi $P^{(\alpha)}$ là đóng, và $P^{(\beta)} \subseteq P^{(\alpha)}$ với $\alpha \le \beta$.
3. Chứng minh rằng nếu $P^{(\alpha + 1)} = P^{(\alpha)}$, thì $P^{(\beta)} = P^{(\alpha)}$ với mỗi $\beta \ge \alpha$.
4. Chứng minh rằng có một số thứ tự đếm được $\alpha$ với $P^{(\alpha + 1)} = P^{(\alpha)}$. Gửi mỗi $\alpha$ với $P^{(\alpha + 1)} \ne P^{(\alpha)}$ tới một khoảng có hai đầu mút hữu tỉ cắt $P^{(\alpha)}$ tại đúng một điểm, và chứng tỏ rằng ánh xạ này là đơn ánh.
5. Đọc phần ghi chú về các bài báo của Cantor về tập điểm. Cantor dùng những số nào để đánh chỉ số các tập dẫn xuất, và phép lặp dẫn tới định lý nào về các tập đóng?
:::

::: exercise exr:tfr-collapse-compute {level=2 compute=true}
Trên $A = \{a, b, c, d, e, f\}$, cho $R$ có các cặp
$$ a \mathrel{R} b , \quad b \mathrel{R} c , \quad a \mathrel{R} d , \quad b \mathrel{R} d , \quad a \mathrel{R} e , \quad c \mathrel{R} e , \quad d \mathrel{R} f , \quad e \mathrel{R} f . $$

1. Tính các hạng bằng @alg:tfr-rank, và kiểm tra rằng $R$ có tính ngoại diên.
2. Tính phép co $\pi(x)$ của mỗi điểm dưới dạng một tập, và mã Ackermann của nó bằng @alg:tfr-collapse.
3. Thêm một điểm $g$ với $a \mathrel{R} g$. Quan hệ còn có tính ngoại diên không? Điểm $g$ nhận mã nào?
:::
