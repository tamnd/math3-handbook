---
title: "Lời giải"
source: content/F13-proof-theory/05-provably-total/solutions.md
source_hash: "624d5bb8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ptot-opening

1. Đó là câu “chương trình của $p$ dừng với mỗi đầu vào”. Chương trình của hàm tháp gọi chương trình ấy với các đầu vào $t(0), t(1), \dots$, và ta không biết trước các số này.
2. Để tính $F_1(3)$, ta áp dụng $F_0$ bốn lần: $3 \to 4 \to 5 \to 6 \to 7$. Để tính $F_2(2)$, ta áp dụng $F_1$ ba lần: $2 \to 5 \to 11 \to 23$.
3. Các chương trình như vậy chỉ tính được các hàm đệ quy nguyên thủy, theo @thm:prec-loop của F5. Hàm $a$ không đệ quy nguyên thủy.
:::

::: answer chk:ptot-definition

1. Với chương trình B, phần 1 không đúng: nó không dừng, nên nó không tính hàm toàn phần nào. Phần 2 cũng không đúng, vì mọi định lý của $\mathsf{PA}$ đều đúng mà $\mathrm{Tot}$ sai với B. Với chương trình C, phần 1 đúng. Phần 2 không đúng, vì $\mathrm{Tot}$ cho C sẽ cho ta $\mathrm{Con}_{\mathsf{PA}}$.
2. Lần chạy là một phép tính hữu hạn, và $\mathsf{PRA}$ kiểm tra nó từng dòng một (@thm:hilp-provable-completeness). Vậy có một chứng minh cho mỗi $n$. Các chứng minh này khác nhau, còn $\mathrm{Tot}(\bar{e})$ cần một chứng minh chung cho mọi $n$.
3. Để có danh sách tính được $e_0, e_1, e_2, \dots$. Nếu không có một danh sách như vậy thì hàm $d$ không nhất thiết tính được.
4. Lý thuyết $T$ không chứng minh rằng chương trình này là toàn phần. Muốn vậy, nó phải biết rằng mỗi $e_n$ dừng với đầu vào $n$. Nó có một chứng minh cho mỗi $e_n$, nhưng nó không biết rằng một chứng minh là một bảo đảm. @sec:ptot-reflection bàn về loại niềm tin này.
:::

::: answer chk:ptot-fast

1. Ta có $F_{\omega + 1}(0) = 1$, và $F_{\omega + 1}(1) = F_\omega(F_\omega(1)) = F_\omega(7) = F_8(7)$.
2. Từ $n = 3$ trở đi, vì $N(\omega + 1) = 3$.
3. Ở bất đẳng thức thứ hai của @eq:ptot-limit-step. Với $n = 1$, ta cần $\lambda[2] \to_2 \lambda[1]$. Ở đây $\lambda[2] = \omega$ và $\lambda[1] = 4$. Đường đi từ $\omega$ với số 2 đi đến 3 và bỏ qua 4.
4. Phần 1 và phần 2. Tại 0, mỗi $F_m$ có giá trị 1, còn $f(0)$ có thể là một số bất kỳ. Trong phần 2, $A(0, 0) = 1 = F_\omega(0)$, nên bất đẳng thức ngặt không đúng.
:::

::: answer chk:ptot-hardy

1. Đường đi bắt đầu ở hàng 2 của bảng và kết thúc ở hàng 9. Nó có bảy bước, và sáu bước trong số đó là bước kế tiếp. Điều này khớp với giá trị: $7 = 1 + 6$.
2. Ta có $H_{\omega^2 + \omega}(1) = H_{\omega^2}(H_\omega(1)) = F_2(3) = 63$.
3. Đẳng thức $(\gamma + \xi)[n] = \gamma + \xi[n]$. Vế trái là $\omega[n] = n + 1$, còn vế phải là $1 + (n + 1) = n + 2$.
:::

::: answer chk:ptot-lower

1. Ta sẽ cần quy nạp siêu hạn cho $D$ đến $\varepsilon_0$ trong một chứng minh chung. @thm:gent-lower cho ta một chứng minh cho mỗi mã, và các chứng minh này dùng ngày càng nhiều bước nhảy.
2. Cho công thức $D$ của @eq:ptot-ends. Chứng minh dùng $\mathrm{TI}(\omega^{\omega^2} + 1, D)$, vì $F_{\omega^2}$ là $H_{\omega^{\omega^2}}$.
3. Câu $D(\hat{\omega}^a)$, mà @thm:ptot-fast-total chứng minh cho từng mã $a$ riêng lẻ.
:::

::: answer chk:ptot-controlled

1. Phần tử đầu tiên được phép có chuẩn 6, nên dãy dài nhất là $6, 5, \dots, 0$ với độ dài 7. Với $n = 0$, hạn mức luôn là 0. Chỉ mã 0 được phép, và độ dài là 1.
2. Với $n \le 4$, phần tử đầu tiên có chuẩn nhiều nhất bằng 5. Mã $\omega^2 \cdot 2$ có chuẩn 6. Mã lớn nhất dưới $\omega^3$ có chuẩn nhiều nhất bằng 5 là $\omega^2 + \omega$, và mã này cũng ở dưới $\omega^2 \cdot 2$. Vậy phần tử đầu tiên giống nhau cho cả hai mã bắt đầu.
3. Ta có $\hat{\eta} = \omega^5 + \omega^3 \cdot 2$. Chuẩn của $\eta$ là 5. Chuẩn của $\hat{\eta} + \omega^3$ là $6 + 3 \cdot 4 = 18$, và cận là $4 \cdot 6 = 24$.
4. Việc nó có kiểm soát cho ta cận $M_i$ cho chuẩn của $\hat{\eta} + \omega^k$, nhờ điều (b). Việc nó nhỏ hơn cho ta điều (a).
:::

::: answer chk:ptot-classification

1. Tiền đề số 1. Phần $z < 1$ đúng với $z = 0$ và sai với $z = 1$, và $1 < 3$.
2. Số $n$ được đưa vào bằng một phép nghịch đảo, và một phép nghịch đảo không thay đổi số thứ tự của một tên. Nó thay đổi mã của tên, nên $n$ đi vào cận qua số $m(n)$.
3. Dữ kiện này chưa quyết định được điều đó. Theo định lý, $\mathsf{PA}$ chứng minh rằng *một chương trình nào đó* của $f$ là toàn phần. Theo @prop:ptot-other-program, có những chương trình của $f$ không có chứng minh, và chúng cũng có thể có một cận thời gian.
4. Không. Nếu có thì một chương trình nào đó của $f$ sẽ có một cận thời gian $F_\alpha(n + 1)$, mà $F_{\varepsilon_0}$ trội hơn hàm này.
:::

::: answer chk:ptot-reflection

1. Lý thuyết tập hợp chứng minh rằng các tiên đề của $\mathsf{PA}$ đúng trong $\mathbb{N}$ và các quy tắc dẫn từ các câu đúng đến các câu đúng. Vậy mỗi định lý đều đúng. Nếu $\exists s \, \mathrm{Run}(e, x, s)$ là một định lý thì có một lần chạy như vậy.
2. Có $e$ và $x$ sao cho $T$ chứng minh rằng $e$ dừng trên $x$, mặc dù chương trình ấy không dừng. Đây là một định lý sai. Lý thuyết $T$ không nhất thiết mâu thuẫn, như @ex:ptot-bad-reflection cho thấy.
3. Năm. Với $n$, có $n + 2$ lượt, và mỗi lượt dùng một bước nhảy.
4. Hàm $\operatorname{next}$ cần một phép thử đệ quy nguyên thủy chung cho tính đúng của mọi công thức nhỏ. Với một công thức chung $\theta$, các mã $e$ và $x$ chỉ là những số đứng trong công thức ấy, và $f$ là một ký hiệu hàm chung cho mọi chương trình và mọi chứng minh.
:::

::: answer chk:ptot-computing

1. Chỉ biết rằng đường đi có nhiều hơn 5000 bước. Giá trị bằng 2 cộng với số bước kế tiếp, và câu trả lời không nói có bao nhiêu bước thuộc loại này. Hàm `Fast` tìm được giá trị chính xác, vì nó dùng công thức của $F_2$.
2. Một bước chỉ thay đổi số hạng cuối của mã. Vậy trong mỗi bước, nhiều nhất một số hạng mất đi.
3. Đó là $\omega \cdot 2 + 1$. Một số hạng $\omega$ có chuẩn 2 và một số hạng 1 có chuẩn 1, và hai số hạng $\omega$ còn để lại chỗ cho một ký hiệu nữa.
4. Vòng lặp ấy không có cận nào mà ta có thể đọc ra từ nó trước khi chạy. Đường đi thì có một cận: độ dài của nó bị chặn bởi số thứ tự của tên và sự tăng trưởng của các mã. Cách này dùng được cho mọi định lý có dạng này, chứ không chỉ cho phép lấy một nửa của một số.
:::

## Bài tập

::: solution exr:ptot-f-two-six
Ta có $F_1(n) = 2n + 1$, và ta áp dụng hàm này bảy lần: $6 \to 13 \to 27 \to 55 \to 111 \to 223 \to 447 \to 895$. Vậy $F_2(6) = 895$. Tiếp theo, $F_{\omega + 1}(0) = F_\omega(0) = F_1(0) = 1$, và $F_\omega(1) = F_2(1) = 7$.
:::

::: solution exr:ptot-formulas
Hàm $F_1(n) = F_0^{(n + 1)}(n)$ cộng 1 tổng cộng $n + 1$ lần, nên nó bằng $2n + 1$. Công thức của $F_1^{(k)}$ đúng với $k = 0$. Nếu nó đúng với $k$ thì
$$ F_1^{(k + 1)}(n) = 2 \bigl( 2^k (n + 1) - 1 \bigr) + 1 = 2^{k + 1}(n + 1) - 1 . $$
Với $k = n + 1$, đây là $F_2(n) = 2^{n + 1}(n + 1) - 1$.
:::

::: solution exr:ptot-hardy-small
Có hai bước giới hạn. Bước giới hạn thứ nhất đi từ $(\omega \cdot 2, 3)$ đến $(\omega + 4, 3)$. Bốn bước kế tiếp dẫn đến $(\omega, 7)$. Bước giới hạn thứ hai đi đến $(8, 7)$, và tám bước kế tiếp dẫn đến $(0, 15)$. Vậy giá trị là 15. Đường đi có 14 bước, và 12 bước trong số đó là bước kế tiếp.
:::

::: solution exr:ptot-self-power
Câu trả lời là $\alpha = 3$.

Thứ nhất, $s(n) > F_2(n)$ với mọi $n \ge 4$. Với $n = 4$, ta có $256 > 159$. Với $n \ge 4$, $s(n + 1) \ge (n + 1) \, n^n \ge 5 s(n)$, và $F_2(n + 1) + 1 = 2 \cdot \frac{n + 2}{n + 1} (F_2(n) + 1) \le 2.4 \, (F_2(n) + 1)$. Vậy bất đẳng thức $s(n) \ge F_2(n) + 1$ được truyền từ $n$ sang $n + 1$. Do đó $F_2$ không trội hơn $s$, và $F_0$ cùng $F_1$ cũng không trội hơn $s$. Với $n \le 3$, các giá trị của $s$ là 1, 1, 4, 27, còn các giá trị của $F_2$ là 1, 7, 23, 63. Vậy $s(n) > F_2(n)$ đúng khi và chỉ khi $n \ge 4$.

Thứ hai, $F_3(n) > s(n)$ với mọi $n \ge 1$. Ta có $F_3(n) \ge F_2(F_2(n)) > 2^{F_2(n)}$ và $F_2(n) \ge n^2$, nên $F_3(n) > 2^{n^2} \ge n^n$, vì $2^n \ge n$. Với $n = 0$, cả hai hàm có giá trị 1.
:::

::: solution exr:ptot-tower

1. Với $n = 0$, cả hai vế là 1, và đây là ngoại lệ. Cho $n \ge 1$. Ta chỉ ra $F_2^{(j)}(n) \ge t(j)$ với $j \ge 1$ bằng quy nạp theo $j$. Với $j = 1$, điều này nói rằng $F_2(n) \ge 2$. Trong bước quy nạp, ta dùng $F_2(y) \ge 2^{y + 1} - 1 \ge 2^y$:
$$ F_2^{(j + 1)}(n) \ge 2^{F_2^{(j)}(n)} \ge 2^{t(j)} = t(j + 1) . $$

   Với $j = n + 1$, ta được $F_3(n) \ge t(n + 1) > t(n)$.

2. Với $n = 4$, ta có $t(4) = 65536 > 159 = F_2(4)$. Giả sử $t(n) \ge F_2(n) + 1 = 2^{n + 1}(n + 1)$ với $n \ge 4$. Số này ít nhất bằng $2n + 4$. Vậy
$$ t(n + 1) = 2^{t(n)} \ge 2^{2n + 4} = 2^{n + 2} \cdot 2^{n + 2} \ge 2^{n + 2} (n + 2) = F_2(n + 1) + 1 . $$
:::

::: solution exr:ptot-composition

1. Cho $e_g$ và $e_f$ là các chương trình toàn phần chứng minh được của $g$ và $f$. Gọi $R(x, s)$ là công thức nói rằng $s$ là mã của một cặp $(s_1, s_2)$ có $\mathrm{Run}(\bar{e}_g, x, s_1)$ và $\mathrm{Run}(\bar{e}_f, U(s_1), s_2)$, và đặt $u(x, s) = U(s_2)$. Lý thuyết $T$ chứng minh rằng $s_1$ tồn tại với mỗi $x$, rồi chứng minh rằng $s_2$ tồn tại cho đầu vào $U(s_1)$. Vậy $T \vdash \forall x \, \exists s \, R(x, s)$, và chương trình của @lem:ptot-search là toàn phần chứng minh được. Nó tính $f(g(x))$.
2. Cho $e$ là một chương trình toàn phần chứng minh được của $f$. Gọi $R(n, s)$ là công thức nói rằng $s$ mã hóa một dãy $s_0, \dots, s_{n - 1}$, trong đó $s_0$ là một lần chạy của $e$ trên đầu vào 1 và mỗi $s_{i + 1}$ là một lần chạy của $e$ trên đầu vào $U(s_i)$. Lý thuyết $\mathsf{PA}$ chứng minh $\exists s \, R(n, s)$ bằng quy nạp theo $n$: dãy rỗng dùng được cho $n = 0$, và $\mathrm{Tot}(\bar{e})$ cho thêm một lần chạy. Phép quy nạp dành cho công thức $\Sigma_1$ là $\exists s \, R(n, s)$. Chương trình tìm $s$ rồi in ra $U(s_{n - 1})$, hoặc in ra 1 nếu $n = 0$.
:::

::: solution exr:ptot-two-programs
Cho chương trình đi từ $(\omega^{e_x}, x)$ theo quy tắc @eq:ptot-hardy-step cho đến khi mã là 0, rồi in ra $x^2$. Đây là chương trình tìm kiếm cho $R(x, i) \colon \operatorname{cd}(\hat{\omega}^{e_x}, x, i) = 0$ và $u(x, i) = x^2$. Mỗi đường đi đều kết thúc, nên chương trình tính $q$. Giả sử $\mathsf{PA}$ chứng minh rằng nó là toàn phần. Theo @lem:ptot-search, khi đó $\mathsf{PA}$ chứng minh $\forall x \, \exists i \, R(x, i)$. Với công thức $R$ này và với $u = \operatorname{nb}$, bổ đề cho ta một chương trình toàn phần chứng minh được của $F_{\varepsilon_0}$. Điều này mâu thuẫn với @cor:ptot-epsilon.
:::

::: solution exr:ptot-n-iterations

1. Ta có $G_1(n) = 2n$ và $G_2(n) = 2^n n$. Các giá trị cần tính là $G_3(0) = 0$, $G_3(1) = G_2(1) = 2$ và $G_3(2) = G_2(G_2(2)) = G_2(8) = 2048$. Hai hàm $G_0$ và $F_0$ là cùng một hàm. Hàm $G_1$ có các giá trị 0, 2, 4, còn $F_1$ có 1, 3, 5. Hàm $G_2$ có 0, 2, 8, còn $F_2$ có 1, 7, 23. Vậy với $k = 1$ và $k = 2$, chúng khác nhau tại mọi $n \le 2$.
2. Đặt $S(n) = n + 1$. Khẳng định là $G_k \circ S = S \circ F_k$, và nó rõ ràng với $k = 0$. Nếu nó đúng với $k$ thì $G_k^{(r)} \circ S = S \circ F_k^{(r)}$ với mỗi $r$: hãy chuyển $S$ từ phải sang trái, lần lượt qua từng $G_k$. Với $r = n + 1$,
$$ G_{k + 1}(n + 1) = G_k^{(n + 1)}(n + 1) = F_k^{(n + 1)}(n) + 1 = F_{k + 1}(n) + 1 . $$

   Vậy $F_3(1) = G_3(2) - 1 = 2047$.

3. Ta muốn có $G_\omega(n + 1) = F_\omega(n) + 1 = F_{n + 1}(n) + 1 = G_{n + 1}(n + 1)$. Vậy với các hàm $G$, ta lấy $\omega[n] = n$.
:::

::: solution exr:ptot-other-omega

1. Theo phần 2 của @thm:ptot-domination, $F_{h(n)}(n) < F_{h(n)}(n + 1)$. Theo @eq:ptot-succ-step, $F_k(m) \le F_{k + 1}(m)$ với mọi $k$, và do đó $F_{h(n)}(n + 1) \le F_{h(n + 1)}(n + 1)$.
2. Với $n \ge 1$, các số $F_0(n) < F_1(n) < F_2(n) < \dots$ tăng ngặt, nên chúng vượt qua $f(n)$. Đặt $h(0) = 0$, và gọi $h(n)$ là số nhỏ nhất lớn hơn $h(n - 1)$ có $F_{h(n)}(n) > f(n)$. Tại $n = 0$, giá trị của $F^h$ là 1, bất kể $h$ là hàm nào.
3. Hàm $F_{\varepsilon_0}$ tính được, nên phép tìm kiếm $h(n)$ là một chương trình, và nó dừng. Nhưng $h$ không phải là toàn phần chứng minh được trong $\mathsf{PA}$, vì nếu $h$ có tính chất này thì $n \mapsto F_{h(n)}(n)$ cũng sẽ là toàn phần chứng minh được. Mà với $n \ge 1$, hàm này lớn hơn $F_{\varepsilon_0}(n)$, và theo phần 1 và phần 2 của @cor:ptot-epsilon, không có hàm toàn phần chứng minh được nào có tính chất ấy. Vậy với một dãy cơ bản tính được, $F_\omega$ có thể lớn hơn $F_{\varepsilon_0}$ với các dãy cơ bản của ta. Một câu như thế chỉ có nghĩa nếu người ta nêu rõ các dãy cơ bản.
:::

::: solution exr:ptot-hardy-increasing

1. Cho $\alpha$ là một mã giới hạn, và giả sử phần 1 và phần 2 đúng với mọi mã nhỏ hơn và mọi $n$. Theo phần 1 cho $\alpha[n]$, $H_\alpha(n) = H_{\alpha[n]}(n) \ge n$. Tiếp theo,
$$ H_\alpha(n) = H_{\alpha[n]}(n) < H_{\alpha[n]}(n + 1) \le H_{\alpha[n + 1]}(n + 1) = H_\alpha(n + 1) . $$

   Bất đẳng thức thứ nhất là phần 1 cho $\alpha[n]$. Bất đẳng thức thứ hai là phần 2 cho $\alpha[n + 1]$ và số $n + 1$, cùng với phần 2 của @lem:ptot-walks. Nếu $\alpha \to_n \beta$ và $\beta \ne \alpha$ thì $\alpha[n] \to_n \beta$, và phần 2 cho $\alpha[n]$ cho ta $H_\beta(n) \le H_{\alpha[n]}(n) = H_\alpha(n)$.

2. Ta có $H_5(n) = n + 5$ và $H_\omega(n) = 2n + 1$. Vậy $H_5(n) \le H_\omega(n)$ đúng khi và chỉ khi $n \ge 4$, còn bất đẳng thức ngặt đúng khi và chỉ khi $n \ge 5$. Chuẩn của 5 là 5, nên bổ đề cho ta bất đẳng thức từ $n = 5$ trở đi. Nó bỏ sót trường hợp $n = 4$, khi cả hai giá trị là 9.
:::

::: solution exr:ptot-walk-omega-two
Ta luôn lấy mã lớn nhất mà hạn mức cho phép.

1. Phần tử đầu tiên có chuẩn nhiều nhất bằng $n + 1$, nên đó là $\omega + (n - 1)$. Các phần tử từ đó xuống đến $\omega$ là $n$ mã. Phần tử số $n + 1$ được phép có chuẩn $2n + 1$, nên đó là số $2n + 1$. Từ đó xuống đến 0 có $2n + 2$ phần tử. Tổng cộng là $3n + 2$.
2. Phần tử đầu tiên là $\omega \cdot 2 + (n - 3)$, và các phần tử từ đó xuống đến $\omega \cdot 2$ là $n - 2$ mã. Lúc này hạn mức là $n' = 2n - 2$. Theo phần 1, còn thêm $3 n' + 2 = 6n - 4$ phần tử. Tổng cộng là $7n - 6$.
3. Phần tử đầu tiên có chuẩn nhiều nhất bằng 6, nên đó là $\omega \cdot 3$. Lúc này hạn mức là 6, và phần 2 cho ta thêm $7 \cdot 6 - 6 = 36$ phần tử. Vậy độ dài là 37, như trong bảng của @sec:ptot-controlled.
:::

::: solution exr:ptot-slow-function

1. Ta có $F_{\varepsilon_0}(0) = 1$, nên $f(0) = 0$ và $f(1) = 1$. Đẳng thức $f(x) = 1$ đúng với $1 \le x < F_{\varepsilon_0}(1)$, tức là với $F_{\omega^\omega}(1) - 1$ số. Gọi $x$ là số lớn nhất trong các số $F_{\varepsilon_0}(0), \dots, F_{\varepsilon_0}(y)$. Khi đó $f(x)$ lớn hơn $y$, nên $f$ không bị chặn.
2. Giả sử $\mathsf{PA}$ chứng minh rằng chương trình này là toàn phần. Ta lập luận trong $\mathsf{PA}$ và chỉ ra bằng quy nạp theo $m$ rằng các giá trị $F_{\varepsilon_0}(j)$ tồn tại với mọi $j < m$. Đây là một công thức $\Sigma_1$, và với $m = 0$ thì không có gì phải chỉ ra. Trong bước quy nạp, gọi $x$ là số lớn nhất trong các giá trị này, hoặc là 0 nếu $m = 0$. Chương trình dừng trên $x$. Nó đã tính trọn vẹn các giá trị cho đến khi một giá trị lớn hơn $x$. Các giá trị thứ nhất đến thứ $m$ đều nhiều nhất bằng $x$, nên lần chạy chứa giá trị $F_{\varepsilon_0}(m)$. Vậy $\mathsf{PA}$ chứng minh rằng $F_{\varepsilon_0}(m)$ tồn tại với mọi $m$, và điều này mâu thuẫn với @cor:ptot-epsilon.
:::

::: solution exr:ptot-controlled-code
Có 37 mã có chuẩn nhiều nhất bằng 5. Phép kiểm thử của `examples/F13/fastgrowing` tính ra các độ dài sau. Một dòng như “$\omega + 2$ đến $\omega^2$” có nghĩa là mọi mã có chuẩn như trên nằm giữa hai mã này, kể cả hai đầu.

| $n$ | Bắt đầu | Độ dài |
| --- | --- | --- |
| 0 | $0$; $1$; mọi mã khác | 0; 1; 2 |
| 1 | $k$ với $k \le 2$; $3$ đến $\omega$; mọi mã khác | $k$; 3; 5 |
| 2 | $k$ với $k \le 3$; $4$ đến $\omega$; $\omega + 1$ | $k$; 4; 6 |
| 2 | $\omega + 2$ đến $\omega^2$; $\omega^2 + 1$ đến $\omega^\omega$; mọi mã khác | 8; 16; 184 |
| 3 | $k$ với $k \le 4$; $5$ đến $\omega$; $\omega + 1$; $\omega + 2$ | $k$; 5; 7; 9 |
| 3 | $\omega + 3$ và $\omega \cdot 2$; $\omega \cdot 2 + 1$ và $\omega^2$; $\omega^2 + 1$ | 11; 15; 23 |
| 3 | $\omega^2 + 2$ đến $\omega^3$; $\omega^3 + 1$ đến $\omega^\omega$; mọi mã khác | 39; 183; trên 5000 |

Vậy có 3, 5, 9 và 13 độ dài khác nhau, và với $n = 3$ còn có câu trả lời “trên 5000”. Với $n = 0$, phần tử đầu tiên có chuẩn nhiều nhất bằng 1. Vì vậy, từ một mã lớn hơn 1, phần tử đầu tiên tốt nhất là 1, và sau đó chỉ còn lại 0. Do đó độ dài là 2 cho mỗi mã bắt đầu lớn hơn 1.
:::

::: solution exr:ptot-lean-values
Tệp dưới đây đã được kiểm tra bằng Lean 4 và Mathlib. Nó không có `sorry` nào và chỉ dùng các tiên đề chuẩn của Lean. Chứng minh của `G_succ` là lập luận với hàm $S$ trong lời giải của @exr:ptot-n-iterations.

```lean
import Mathlib.Logic.Function.Iterate
import Mathlib.Tactic.Linarith

/-- `F k n`: the fast-growing functions with a finite index and `n + 1` repetitions. -/
def F : ℕ → ℕ → ℕ
  | 0, n => n + 1
  | k + 1, n => (F k)^[n + 1] n

/-- The same with `n` repetitions. -/
def G : ℕ → ℕ → ℕ
  | 0, n => n + 1
  | k + 1, n => (G k)^[n] n

theorem F_zero_iterate (k n : ℕ) : (F 0)^[k] n = n + k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [Function.iterate_succ_apply', ih]; rfl

theorem F_one (n : ℕ) : F 1 n = 2 * n + 1 := by
  change (F 0)^[n + 1] n = _
  rw [F_zero_iterate]; omega

theorem F_one_iterate (k n : ℕ) : (F 1)^[k] n + 1 = 2 ^ k * (n + 1) := by
  induction k with
  | zero => simp
  | succ k ih => rw [Function.iterate_succ_apply', F_one, pow_succ]; linarith

theorem F_two (n : ℕ) : F 2 n + 1 = 2 ^ (n + 1) * (n + 1) := F_one_iterate (n + 1) n

example : F 2 5 = 383 := by decide +kernel
example : F 3 1 = 2047 := by decide +kernel

theorem G_succ (k n : ℕ) : G k (n + 1) = F k n + 1 := by
  induction k generalizing n with
  | zero => rfl
  | succ k ih =>
    have h : Function.Semiconj (· + 1) (F k) (G k) := fun n => (ih n).symm
    exact ((h.iterate_right (n + 1)).eq n).symm
```
:::

::: solution exr:ptot-inverse

1. Một bước kế tiếp bớt đi 1 từ $a$, và $v(a') = v(a) - 1$. Một bước giới hạn thay đổi số hạng cuối, và ta dùng quy nạp theo mã. Một số hạng $\omega^{\eta + 1}$ trở thành $\omega^\eta \cdot (m + 1)$. Số $c^{v(\eta) + 1}$ trở thành $c^{v(\eta)} (m + 1)$, và số này nhỏ hơn vì $m + 1 < c$. Một số hạng $\omega^\delta$ với $\delta$ là mã giới hạn trở thành $\omega^{\delta[m]}$. Theo giả thiết quy nạp, $v(\delta[m]) < v(\delta)$, và do đó $c^{v(\delta[m])} < c^{v(\delta)}$, vì $c \ge 2$.
2. Đặt $c = x + 2$ và $V = v(\omega^{e_y})$ với $c$ này. Đi $V$ bước từ $(\omega^{e_y}, y)$, và gọi $m$ là số ở cuối. Khi đó $F_{\varepsilon_0}(y) > x$ khi và chỉ khi $m > x$. Nếu $m > x$ thì điều này rõ ràng, vì số không bao giờ giảm. Giả sử $m \le x$. Khi đó mọi số trên đường đi đều nhiều nhất bằng $x$, nên phần 1 áp dụng được cho mỗi bước. Số $v$ không thể giảm quá $V$ lần, nên mã là 0 sau $V$ bước, và $m$ là giá trị. Hàm $v$ và trạng thái sau $V$ bước đệ quy nguyên thủy theo $x$ và $y$.
3. Vì $F_{\varepsilon_0}(x) > x$, $f(x)$ là số $y \le x$ nhỏ nhất có $F_{\varepsilon_0}(y) > x$. Đây là một phép tìm kiếm bị chặn với một phép thử đệ quy nguyên thủy. Vậy $f$ đệ quy nguyên thủy, và nó là toàn phần chứng minh được ngay trong $\mathsf{PRA}$. Điều này không mâu thuẫn với @exr:ptot-slow-function. Ở đó ta đã thấy rằng $\mathsf{PA}$ không tin một chương trình đặc biệt của $f$. Chương trình ấy tính những số lớn hơn nhiều so với mức cần thiết.
:::

::: solution exr:ptot-each-value

1. Đường đi từ $(\omega^{e_n}, n)$ đến mã 0 là một phép tính hữu hạn, và $\mathsf{PA}$ có thể kiểm tra nó từng dòng một. Theo phần 3 của @thm:ptot-hardy, nó có $F_{\varepsilon_0}(n) - n$ bước kế tiếp. Nó còn có một bước giới hạn ở đầu. Vậy có nhiều hơn $F_{\varepsilon_0}(n) - n$ dòng.
2. Chứng minh $\pi(n)$ của @eq:ptot-proof-writer là một chứng minh như vậy. Nó không đi theo đường đi; nó chứng minh quy nạp siêu hạn đến $e_{n + 2}$ bằng $n + 2$ bước nhảy. Mã của $\pi(n)$ là một hàm đệ quy nguyên thủy của $n$, và độ dài của nó cũng vậy.
3. Lý thuyết $\mathsf{PA}$ chứng minh với mọi $n$ rằng $\pi(n)$ là một chứng minh của câu ứng với $n$. Để kết luận rằng câu ứng với $n$ đúng, ta cần bước đi từ “$\mathsf{PA}$ chứng minh nó” đến “nó đúng”. Đây là nguyên lý phản xạ cho chương trình này. Lý thuyết $\mathsf{PA}$ không có bước này, theo @cor:ptot-epsilon.
:::

::: solution exr:ptot-pi-one

1. Mỗi hàm toàn phần chứng minh được của $\mathsf{PA}$ cũng là hàm toàn phần chứng minh được của $T$. Bây giờ giả sử $T \vdash \mathrm{Tot}(\bar{e})$, trong đó $e$ tính $f$. Khi đó $\mathsf{PA}$ chứng minh $\forall z \, C(z) \rightarrow \mathrm{Tot}(\bar{e})$, và do đó
$$ \mathsf{PA} \vdash \forall x \, \exists s \, \bigl( \mathrm{Run}(\bar{e}, x, s) \vee \neg C(s) \bigr) . $$

   Lấy chương trình tìm kiếm cho công thức trong ngoặc. Nó in ra $U(s)$ nếu $s$ là một lần chạy của $e$ trên $x$, và in ra 0 nếu không phải như vậy. Theo @lem:ptot-search, nó là toàn phần chứng minh được trong $\mathsf{PA}$. Vì $B$ đúng, $\neg C(s)$ không đúng với $s$ nào. Vậy chương trình tính $f$.

2. Không. Câu $\mathrm{Con}_{\mathsf{PA}}$ đúng và có dạng của $B$. Theo phần 1 và @cor:ptot-epsilon, hàm $F_{\varepsilon_0}$ không phải là toàn phần chứng minh được trong lý thuyết này.
3. Chương trình C của @ex:ptot-three-programs.
4. Ở cuối phần 1. Nếu $C(z)$ sai với một $z$ nào đó thì chương trình mới có thể in ra 0 ở chỗ mà $f$ có một giá trị khác. @ex:ptot-unsound cho thấy một tiên đề sai gây ra điều gì.
:::

::: solution exr:ptot-one-program

1. Nếu $e$ dừng trên $x$ thì mã của lần chạy là một số $s$, và $\mathsf{PRA}$ chứng minh bằng một phép tính rằng $s$ là mã của lần chạy ấy. Vậy $\mathsf{PA}$ chứng minh $A$, và cùng với $A$, nó chứng minh mỗi phép kéo theo có $A$ ở vế sau. Với chiều kia, giả sử $\mathsf{PA}$ chứng minh $\Box_{\mathsf{PA}} A \rightarrow A$. Theo định lý Löb, $\mathsf{PA}$ chứng minh $A$. (F5 có một công thức khác cho tính chứng minh được. Nhưng chứng minh ở đó chỉ cần bổ đề đường chéo và ba điều kiện suy dẫn được. Với $\Box_{\mathsf{PA}}$, ta có chúng từ @lem:hilp-diagonal và @cor:hilp-derivability.) Các định lý của $\mathsf{PA}$ đều đúng, nên $e$ dừng trên $x$.
2. Lấy một chương trình chạy mãi mãi và đầu vào 0. Theo phần 1, $\mathsf{PA}$ không chứng minh phép kéo theo cho chương trình này. Nhưng phép kéo theo ấy suy ra từ $\mathrm{Rfn}_{\mathsf{PA}}$. Vậy $\mathsf{PA}$ không chứng minh $\mathrm{Rfn}_{\mathsf{PA}}$. Ở đây định lý Löb thay cho định lý bất toàn thứ hai.
:::

::: solution exr:ptot-totality-consistency

1. Đặt $\lambda = \gamma + \omega^\delta$. Một đường đi với một số cố định $p$ luôn kết thúc. Lý thuyết $\mathsf{PA}$ biết điều này nhờ số $v$ của @exr:ptot-inverse với $c = p + 2$. Ta dùng quy nạp theo mã. Nếu $\delta = \eta + 1$ thì $\lambda[m]$ là $\lambda[k]$ có thêm $m - k$ số hạng $\omega^\eta$. Đường đi lần lượt bỏ các số hạng này. Nếu $\delta$ là mã giới hạn thì $\delta[m] \to_p \delta[k]$ theo giả thiết quy nạp, và phần 1 của @lem:ptot-walks cho ta khẳng định.
2. Phép quy nạp dành cho câu nói về mọi $a, b, k, m$. Với $a = 0$, khẳng định rõ ràng. Giả sử đường đi từ $(a, m)$ cần nhiều nhất $i + 1$ bước, với $a \ne 0$.

   - Cho $a = c + 1$. Đường đi từ $(c, m + 1)$ kết thúc trong vòng $i$ bước. Nếu $b = a$ thì bước đầu tiên từ $(b, k)$ dẫn đến $(c, k + 1)$, và giả thiết quy nạp áp dụng được với $k + 1 \le m + 1$ và $c \to_{k + 1} c$. Nếu $b \ne a$ thì $c \to_k b$, và giả thiết quy nạp áp dụng được với $k \le m + 1$.
   - Cho $a$ là một mã giới hạn. Đường đi từ $(a[m], m)$ kết thúc trong vòng $i$ bước. Theo phần 1, $a[m] \to_k a[k]$. Nếu $b = a$ thì bước đầu tiên từ $(b, k)$ dẫn đến $(a[k], k)$, và giả thiết quy nạp áp dụng được cho $a[k]$. Nếu $b \ne a$ thì $a[k] \to_k b$, nên $a[m] \to_k b$, và giả thiết quy nạp áp dụng được cho $b$.

3. Cho trước $a$ và $m$. Lấy $n$ sao cho $a \prec \hat{\omega}^{e_n}$, $N(a) \le n$ và $m \le n$. Theo tiên đề của $T$, đường đi từ $(\hat{\omega}^{e_n}, n)$ kết thúc. Theo phần 3 của @lem:ptot-walks, $\hat{\omega}^{e_n} \to_n a$. Vậy theo phần 2, đường đi từ $(a, n)$ kết thúc. Ta dùng phần 2 một lần nữa, với $b = a$, và đường đi từ $(a, m)$ cũng kết thúc. Đây là $D(a)$. Trong chứng minh này, $a$ là một biến.
4. Theo phần 3, mọi giá trị $H_a(m)$ tồn tại, nên $T$ có thể nói về chúng. Các điều (a) và (b) là những khẳng định về các mã mà $\mathsf{PA}$ chứng minh bằng quy nạp theo các mã, xem như các số. Luật tổng là phần 3 của @lem:ptot-graph, và phần 2 của bài tập này thay cho @lem:ptot-hardy-monotone. Sau đó ta chỉ ra bằng quy nạp theo $i$ rằng $M_i$ tồn tại và $H_{\hat{\alpha}_i}(M_i) \le H_{\hat{\alpha}}(q(n))$, như trong @eq:ptot-pay. Vì $M_i > i$, độ dài nhiều nhất bằng $H_{\hat{\alpha}}(q(n))$.
5. Cho $p$ là một chứng minh trong $\mathsf{PA}$ rằng $e$ dừng trên $x$, và gọi $h_0$ là tên ứng với nó. Theo phần 3 của @lem:ptot-false-path, các số thứ tự $o(h_1), o(h_2), \dots$ có kiểm soát đối với một $g$ cố định và mã của $h_0$. Theo phần 4, đường đi kết thúc, nên có một công thức đúng $\theta(e, x, k)$, và $e$ dừng trên $x$. Số thứ tự $o(h_0)$ phụ thuộc vào $p$, và nó có thể là một mã bất kỳ dưới $\varepsilon_0$. Vì thế ta cần $D(a)$ cho mọi $a$ trong một câu. Vậy $T$ chứng minh $\mathrm{Rfn}_{\mathsf{PA}}$, và theo @prop:ptot-beyond-consistency, nó chứng minh $\mathrm{Con}_{\mathsf{PA}}$.
:::
