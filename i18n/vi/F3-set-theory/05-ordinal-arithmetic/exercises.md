---
title: Bài tập
source: content/F3-set-theory/05-ordinal-arithmetic/exercises.md
source_hash: "54effdf0"
translator: agent
reviewed_by: ""
---

::: exercise exr:oar-compute-sums {level=1}
Tính mỗi số thứ tự, và viết nó ở dạng chuẩn Cantor.

1. $3 + \omega + 5$
2. $\omega + 3 + \omega^2$
3. $(\omega + 1) + (\omega + 1)$
4. $2 \cdot \omega \cdot 3$
5. $\omega \cdot 2 \cdot \omega$
6. $(\omega \cdot 2 + 1) \cdot 2$
7. $(\omega + 5) \cdot \omega$
8. $\omega \cdot (\omega + 5)$
:::

::: exercise exr:oar-normal-forms {level=1}
1. Viết ở dạng chuẩn Cantor: $\omega \cdot 3 + \omega^2 \cdot 2 + \omega^3 + 4$; $(\omega^2 + \omega + 1) \cdot 3$; $(\omega + 2)^2$; $\omega^{1 + \omega} \cdot 2 + \omega^{\omega + 1}$.
2. Viết ở dạng chuẩn Cantor, với $2^\omega = \omega$: $2^{\omega + 3}$ và $2^{\omega \cdot 2 + 1}$.
3. Viết $\omega + 5$ ở dạng chuẩn cơ số $2$.
:::

::: exercise exr:oar-which-equalities {level=1}
Đẳng thức nào sau đây đúng với mọi số thứ tự $\alpha$, $\beta$ và $\gamma$? Với mỗi đẳng thức sai, hãy cho các số thứ tự làm nó sai.

1. $\alpha + \beta = \beta + \alpha$
2. $(\alpha + \beta) \cdot \gamma = \alpha \cdot \gamma + \beta \cdot \gamma$
3. $\alpha \cdot (\beta + \gamma) = \alpha \cdot \beta + \alpha \cdot \gamma$
4. $(\alpha \cdot \beta)^\gamma = \alpha^\gamma \cdot \beta^\gamma$
5. $\alpha^{\beta + \gamma} = \alpha^\beta \cdot \alpha^\gamma$
6. nếu $\beta + \alpha = \gamma + \alpha$, thì $\beta = \gamma$
7. nếu $\alpha < \beta$, thì $\alpha + \gamma < \beta + \gamma$
8. $\alpha^2 = \alpha \cdot \alpha$
:::

::: exercise exr:oar-order-pictures {level=1}
Cho kiểu thứ tự của mỗi thứ tự tốt.

1. $\mathbb{N}$ theo sau bởi một bản sao của $\{0, 1, 2\}$.
2. $\{0, 1, 2\}$ theo sau bởi một bản sao của $\mathbb{N}$.
3. $\mathbb{N} \times \{0, 1, 2\}$, sắp theo tọa độ thứ nhất rồi theo tọa độ thứ hai; và cùng tập đó sắp theo tọa độ thứ hai rồi theo tọa độ thứ nhất.
4. Tập $\{m - \tfrac{1}{n} : m, n \ge 1\}$ với thứ tự thông thường của $\mathbb{Q}$.
5. Tập $\mathbb{N}^3$, sắp theo tọa độ thứ nhất, rồi thứ hai, rồi thứ ba.
6. Các tập con hữu hạn của $\mathbb{N}$, với $A < B$ khi phần tử lớn nhất của hiệu đối xứng $(A \setminus B) \cup (B \setminus A)$ nằm trong $B$.
:::

::: exercise exr:oar-left-cancellation {level=2}
1. Chứng minh phần 4 của @prop:oar-add-laws từ phần 3, và phần 5 của @prop:oar-mul-laws từ phần 4.
2. Tìm mọi số thứ tự $\xi$ với $\xi + \omega = \omega$, và mọi $\xi$ với $\xi \cdot \omega = \omega$.
3. Kết luận rằng luật giản ước bên phải sai với cả hai phép toán.
:::

::: exercise exr:oar-omega-plus-one-squared {level=2}
1. Tính $(\omega + 1)^2$ ở dạng chuẩn Cantor. So sánh nó với $\omega^2 + \omega \cdot 2 + 1$, giá trị mà công thức nhị thức của các số tự nhiên sẽ cho.
2. Chứng tỏ rằng $\omega^n \le (\omega + 1)^n < \omega^{n + 1}$ với mỗi số tự nhiên $n \ge 1$, và kết luận rằng $(\omega + 1)^\omega = \omega^\omega$.
3. Tính $(\omega + 1)^{\omega + 1}$.
:::

::: exercise exr:oar-absorption {level=2}
1. Cho $\alpha < \omega^\gamma \le \beta$. Chứng minh rằng $\alpha + \beta = \beta$. Gợi ý: viết $\beta = \omega^\gamma + \delta$ theo @thm:oar-division, và dùng @lem:oar-absorb.
2. Chứng minh rằng $\alpha + \beta = \beta$ đúng khi và chỉ khi $\alpha \cdot \omega \le \beta$.
:::

::: exercise exr:oar-two-to-omega {level=2}
1. Chứng minh $2^\omega = \omega$ từ @def:oar-exponentiation, rồi $n^\omega = \omega$ với mỗi số tự nhiên $n \ge 2$.
2. Tính $2^{\omega + 1}$, $2^{\omega \cdot 2}$ và $4^\omega$.
3. So sánh $(2^2)^\omega$ với $2^{2 \cdot \omega}$ và với $2^{\omega \cdot 2}$. Phần 3 của @prop:oar-exp-laws cho cái nào trong số chúng?
:::

::: exercise exr:oar-no-right-division {level=2}
1. Chứng tỏ rằng các nghiệm $\xi$ của $\xi + \omega = \omega \cdot 2$ là các số thứ tự $\omega + n$, với $n \in \omega$. Vậy một hiệu bên phải, khi tồn tại, không nhất thiết duy nhất.
2. Chứng tỏ rằng $\xi \cdot \omega$ là $0$ hoặc một lũy thừa của $\omega$ với mỗi $\xi$. Kết luận rằng $\xi \cdot \omega = \omega \cdot 2$ không có nghiệm.
3. Chứng tỏ rằng không có các số thứ tự $q$ và $r < 2$ với $\omega = q \cdot 2 + r$. Vậy phép chia với số chia ở bên phải không thực hiện được.
:::

::: exercise exr:oar-compute-goodstein {level=2 compute=true}
Dùng gói `examples/F3/cnf` hoặc chương trình của riêng bạn.

1. Tính các dãy Goodstein của $2$ và của $3$, cùng số thứ tự $o_{k + 2}(g_k)$ của mỗi số hạng.
2. Tính 12 số hạng đầu của dãy Goodstein của $4$, và các số thứ tự của $g_9$ và $g_{10}$. Tại các số hạng nào chữ số cuối là $0$?
3. Tính 5 số hạng đầu của dãy của $5$, cùng các số thứ tự của chúng.
:::

::: exercise exr:oar-division-least {level=3}
Bài tập này cho một chứng minh thứ hai của phần 2 của @thm:oar-division, với một phần tử nhỏ nhất thay cho cận trên nhỏ nhất. Cho $\beta > 0$.

1. Chứng tỏ rằng $\alpha < \beta \cdot (\alpha + 1)$, nên có một $\xi$ nhỏ nhất với $\alpha < \beta \cdot \xi$. Gọi nó là $\xi_0$.
2. Chứng tỏ rằng $\xi_0$ không bằng $0$ và không là một giới hạn. Gợi ý: dùng phần 8 của @prop:oar-mul-laws.
3. Viết $\xi_0 = q + 1$. Chứng tỏ rằng $\beta \cdot q \le \alpha < \beta \cdot q + \beta$, và hoàn tất chứng minh bằng phép trừ bên trái.
:::

::: exercise exr:oar-change-of-base {level=3}
1. Cho $\alpha = 2^{\delta_1} + \dots + 2^{\delta_k}$ là dạng chuẩn cơ số $2$ của $\alpha$, với $\delta_1 > \dots > \delta_k$. Chia mỗi số mũ cho $\omega$, thành $\delta_i = \omega \cdot \eta_i + n_i$ với $n_i < \omega$. Chứng tỏ rằng $2^{\delta_i} = \omega^{\eta_i} \cdot 2^{n_i}$.
2. Gộp các số hạng có cùng $\eta_i$, và chứng tỏ rằng kết quả là dạng chuẩn Cantor của $\alpha$.
3. Dùng điều này để viết $2^{\omega^2 + \omega \cdot 3 + 1} + 2^{\omega^2 + 4} + 2^{\omega + 2} + 2^{\omega}$ ở dạng chuẩn Cantor.
4. Chứng minh phần duy nhất của @thm:oar-cantor-normal-form với $b = \omega$ từ @prop:oar-normal-compare.
:::

::: exercise exr:oar-weak-goodstein {level=3}
*Dãy Goodstein yếu* của $n$ viết mỗi số hạng trong cơ số $b$ theo cách thông thường, không viết các số mũ trong cơ số $b$. Vậy $h_0 = n$, và nếu $h_k = \sum_i (k + 2)^{e_i} \cdot d_i$ trong cơ số $k + 2$, thì $h_{k + 1} = \sum_i (k + 3)^{e_i} \cdot d_i - 1$, chừng nào $h_k > 0$.

1. Gán cho $h_k$ số thứ tự $\sum_i \omega^{e_i} \cdot d_i$, và chứng tỏ rằng các số thứ tự này giảm ngặt. Kết luận rằng mỗi dãy Goodstein yếu đều đạt tới $0$, với các số thứ tự dưới $\omega^\omega$.
2. Tính dãy Goodstein yếu của $4$, và chứng tỏ rằng nó đạt tới $0$ tại $h_{21}$.
3. Giải thích chỗ nào chứng minh của @thm:oar-goodstein cần các số thứ tự tới $\varepsilon_0$, còn chứng minh này chỉ cần các số thứ tự dưới $\omega^\omega$.
:::

::: exercise exr:oar-epsilon-countable {level=3}
1. Chứng tỏ rằng $\alpha + \beta$ và $\alpha \cdot \beta$ đếm được khi $\alpha$ và $\beta$ đếm được. Gợi ý: @prop:oar-add-type và @prop:oar-mul-type.
2. Chứng tỏ rằng $\alpha^\beta$ đếm được khi $\alpha$ và $\beta$ đếm được. Gợi ý: @prop:oar-finite-support.
3. Kết luận rằng mỗi $e_n$ của @eq:oar-epsilon-zero là đếm được.
4. Chứng minh rằng $\varepsilon_0$ đếm được mà không dùng tiên đề chọn: viết mỗi số thứ tự dưới $\varepsilon_0$ thành một xâu hữu hạn các ký hiệu, theo cây của nó, và dùng @thm:oar-cantor-normal-form.
:::

::: exercise exr:oar-normal-product {level=3}
Cho $\alpha > 0$ và $\alpha' > 0$ có các số mũ dẫn đầu $\beta_1$ và $\beta'_1$.

1. Chứng tỏ rằng vế phải của công thức tích trong @sec:oar-computing đã là một dạng chuẩn Cantor, không có số hạng nào bị hấp thụ hay gộp lại, và rằng số mũ dẫn đầu của $\alpha \cdot \alpha'$ là $\beta_1 + \beta'_1$.
2. Suy ra rằng số mũ dẫn đầu của $\alpha^n$ là $\beta_1 \cdot n$ với mỗi số tự nhiên $n \ge 1$.
3. Chứng minh rằng $\alpha^\omega = \omega^{\beta_1 \cdot \omega}$ khi $\alpha \ge \omega$. Tìm $(\omega^2 + 1)^\omega$ và $(\omega^\omega + \omega)^\omega$.
:::

::: exercise exr:oar-cantor-paper {level=4 source=cantor1897}
Đọc các mục 14 đến 20 của phần thứ hai trong *Beiträge* của Cantor [@cantor1897], bằng tiếng Đức hoặc trong bản dịch tiếng Anh của Jourdain. Cantor định nghĩa tổng và tích của hai kiểu thứ tự như thế nào, và ông đặt thừa số nhân ở bên nào? So sánh dạng chuẩn của ông ở mục 19 với @thm:oar-cantor-normal-form, và các số epsilon của ông ở mục 20 với @def:oar-epsilon-number. Lý thuyết của ông bao quát những số nào, và lý thuyết của ta bao quát những số nào?
:::

::: exercise exr:oar-goodstein-paper {level=4 source=goodstein1944}
Đọc bài báo năm 1944 của Goodstein [@goodstein1944], cùng bài trình bày của Rathjen [@rathjen2015]. Định lý số thứ tự hạn chế là gì, và Goodstein chứng minh phát biểu nào về số tự nhiên là tương đương với nó? Giải thích chứng minh của @thm:oar-goodstein dùng một chiều của sự tương đương này như thế nào. Vì sao định lý của Gentzen [@gentzen1936] làm cho các số thứ tự dưới $\varepsilon_0$ được quan tâm vào năm 1944?
:::

::: exercise exr:oar-kirby-paris {level=4 source=kirby1982}
Đọc bài báo của Kirby và Paris [@kirby1982]. Phát biểu kết quả của họ về dãy Goodstein, và nói nó đúng trong lý thuyết nào. Mô tả trò chơi hydra của họ, và vai trò của các số thứ tự dưới $\varepsilon_0$ trong đó. Vì sao kết quả này không mâu thuẫn với @thm:oar-goodstein?
:::
