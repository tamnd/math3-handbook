---
title: "Mệnh đề tuyển có hai literal"
source: content/C7-combinatorial-optimization/11-semidefinite/07-sdpr-two-sat.md
source_hash: "eefba915"
translator: agent
reviewed_by: ""
---

## Một vectơ cho “đúng”

Hai công tắc $x$ và $y$ và hai nguyện vọng: “$x$ hoặc $y$” và “không $x$ hoặc $y$”. Bật $y$ lên, và cả hai nguyện vọng được thỏa mãn. Làm sao các vectơ diễn tả được điều này? Nếu ta đổi chỗ hai phía của một lát cắt, lát cắt vẫn như cũ. Nhưng một mệnh đề tuyển muốn “đúng” chứ không phải “sai”.

Vì vậy ta thêm một vectơ $v_0$ có nghĩa là “đúng”. Một biến $x_i$ đúng nếu $v_i = v_0$ và sai nếu $v_i = -v_0$. Phủ định $\neg x_i$ có vectơ $-v_i$. Với một literal có vectơ $a$, số $\frac12 (1 + v_0 \cdot a)$ bằng 1 cho “đúng” và bằng 0 cho “sai”.

Một mệnh đề tuyển có hai literal $a$ và $b$ chỉ hỏng nếu cả hai đều sai. Với các dấu, điều này là tích của $\frac12 (1 - v_0 \cdot a)$ và $\frac12 (1 - v_0 \cdot b)$. Một bài toán quy hoạch vectơ không cho phép tích của hai tích trong, nhưng với các dấu thì $(v_0 \cdot a)(v_0 \cdot b) = a \cdot b$. Vậy mệnh đề tuyển này được tính là
$$ 1 - \frac{1 - v_0 \cdot a - v_0 \cdot b + a \cdot b}{4} = \frac{3 + v_0 \cdot a + v_0 \cdot b - a \cdot b}{4} . $$ {#eq:sdpr-clause}
Với hai nguyện vọng trên, gọi $v_1$ là vectơ của $x$ và $v_2$ là vectơ của $y$. Khi đó các literal $\neg x$ và $y$ có các vectơ $-v_1$ và $v_2$. Trong tổng của hai mệnh đề tuyển, các số hạng có $v_1$ triệt tiêu, và còn lại $\frac12 (3 + v_0 \cdot v_2)$. Nó lớn nhất khi $v_2 = v_0$, và khi đó nó bằng 2. Vectơ $v_1$ tự do. Bài toán quy hoạch đã hiểu rằng $y$ phải đúng và $x$ không quan trọng. @fig:sdpr-two-sat cho thấy các vectơ như vậy với các literal khác.

::: figure fig:sdpr-two-sat {fig=c7-sdpr-two-sat width=0.95}
Vectơ $v_0$ cho “đúng” và các vectơ $a$ và $b$ của hai literal. (a) Nửa hình tròn tô bóng cho thấy các literal trở thành đúng: chúng ở cùng phía với $v_0$ so với đường thẳng ngẫu nhiên nét đứt. Ở đây $a$ đúng và $b$ sai. (b) Nếu $a$ và $b$ có góc 60 độ với $v_0$ ở hai phía khác nhau, thì mệnh đề tuyển “$a$ hoặc $b$” được tính là $\frac98$, lớn hơn 1.
:::

## Bài toán quy hoạch và cách làm tròn

Cho các mệnh đề tuyển $C_1, \dots, C_m$, mỗi mệnh đề tuyển có một hoặc hai literal, với các trọng số $w_1, \dots, w_m \ge 0$. Như trong @def:lpro-max-sat, không biến nào xuất hiện hai lần trong một mệnh đề tuyển. Trước khi bắt đầu, ta thay “$x$ hoặc $x$” bằng mệnh đề tuyển $x$, và ta xóa “$x$ hoặc $\neg x$” rồi cộng trọng số của nó vào kết quả, vì nó luôn đúng. Bài toán quy hoạch vectơ là
$$ \max \sum_{l=1}^{m} w_l \, p_l(v) \quad \text{với điều kiện} \quad v_i \cdot v_i = 1 \quad \text{với } i = 0, 1, \dots, n , $$ {#eq:sdpr-sat-program}
trong đó $p_l(v)$ là $\frac12 (1 + v_0 \cdot a)$ với một mệnh đề tuyển có một literal và là @eq:sdpr-clause với một mệnh đề tuyển có hai literal.

Một giá trị trên 1 cho một mệnh đề tuyển trông thật lạ, xem @fig:sdpr-two-sat. Nó làm cho cận yếu hơn, nhưng nó không phải là lỗi. Ta có thể thêm bất đẳng thức $v_0 \cdot a + v_0 \cdot b - a \cdot b \le 1$, đúng với mọi dấu. Định lý không cần nó.

*Làm tròn.* Chọn một vectơ ngẫu nhiên $g$ như trước. Biến $x_i$ trở thành đúng nếu $g \cdot v_i$ và $g \cdot v_0$ có cùng dấu. Việc $v_0$ có ở phía dương hay không thì không quan trọng, vì chỉ có phép so sánh được tính đến.

::: theorem thm:sdpr-max-2sat (Mệnh đề tuyển có nhiều nhất hai literal) {lean="none: Mathlib không có bài toán tối ưu cho các công thức"}
Cho $w \ge 0$, và cho $v_0, \dots, v_n$ là các vectơ đơn vị có giá trị $Z$ trong @eq:sdpr-sat-program. Khi đó phép làm tròn cho các giá trị chân lý sao cho trọng số kỳ vọng của các mệnh đề tuyển đúng ít nhất là $\alpha_{\mathrm{GW}} Z$. Với một nghiệm tối ưu của bài toán quy hoạch, trọng số này ít nhất là $\alpha_{\mathrm{GW}}$ lần trọng số lớn nhất có thể.
:::

::: proof
*Hai loại số hạng.* Ta viết mỗi $p_l$ thành một tổng của các số hạng $\frac12 (1 + u \cdot v)$ và $\frac12 (1 - u \cdot v)$ với các thừa số ít nhất là 0. Với một literal, nó là $\frac12 (1 + v_0 \cdot a)$. Với hai literal, nó là
$$ \frac{3 + v_0 \cdot a + v_0 \cdot b - a \cdot b}{4} = \frac12 \cdot \frac{1 + v_0 \cdot a}{2} + \frac12 \cdot \frac{1 + v_0 \cdot b}{2} + \frac12 \cdot \frac{1 - a \cdot b}{2} . $$ {#eq:sdpr-split}

*Các dấu thỏa mãn cùng một đẳng thức.* Gọi $\sigma(u) \in \{-1, 1\}$ là dấu của $g \cdot u$. Với xác suất 1, không số nào trong các số này bằng 0, và $\sigma(-u) = -\sigma(u)$. Sau khi làm tròn, một literal có vectơ $a$ đúng khi và chỉ khi $\sigma(a) = \sigma(v_0)$. Vậy số được tính cho mệnh đề tuyển, 1 hoặc 0, được cho bởi @eq:sdpr-split khi thay $v_0 \cdot a$ bằng $\sigma(v_0) \sigma(a)$, và cứ thế với các tích khác. Điều này đúng vì @eq:sdpr-clause đúng với các dấu.

*Hai bất đẳng thức.* Cho $u$ và $v$ có góc $\theta$. Số $\frac12 (1 - \sigma(u)\sigma(v))$ bằng 1 nếu mặt phẳng tách hai vectơ. Giá trị kỳ vọng của nó là $\frac\theta\pi \ge \alpha_{\mathrm{GW}} \cdot \frac12 (1 - \cos\theta)$. Số $\frac12 (1 + \sigma(u) \sigma(v))$ bằng 1 nếu mặt phẳng không tách chúng. Giá trị kỳ vọng của nó là $1 - \frac\theta\pi = \frac{\pi - \theta}{\pi}$. Bây giờ dùng bất đẳng thức thứ nhất cho góc $\pi - \theta$, là góc giữa $u$ và $-v$:
$$ 1 - \frac\theta\pi \ge \alpha_{\mathrm{GW}} \, \frac{1 - \cos(\pi - \theta)}{2} = \alpha_{\mathrm{GW}} \, \frac{1 + \cos\theta}{2} . $$ {#eq:sdpr-plus}

*Tổng.* Mọi thừa số trong @eq:sdpr-split và mọi trọng số ít nhất là 0. Vậy trọng số kỳ vọng ít nhất là $\alpha_{\mathrm{GW}} \sum_l w_l p_l(v) = \alpha_{\mathrm{GW}} Z$. Câu cuối đúng vì các giá trị chân lý là một nghiệm chấp nhận được của bài toán quy hoạch với $v_i = \pm v_0$. Các mệnh đề tuyển luôn đúng cộng cùng một trọng số vào cả hai vế, và $\alpha_{\mathrm{GW}} < 1$.
:::

Đồng xu tốt hơn trong hai đồng xu ở Mục 10.4 đạt $\frac34$ với mọi mệnh đề tuyển (@thm:lpro-max-sat). Với các mệnh đề tuyển có nhiều nhất hai literal, bây giờ ta có $0.878$. Lát cắt lớn nhất là một trường hợp riêng: với một cạnh $ij$, lấy hai mệnh đề tuyển “$x_i$ hoặc $x_j$” và “$\neg x_i$ hoặc $\neg x_j$”. Nếu cạnh bị cắt, cả hai đều đúng, còn nếu không thì đúng một trong hai mệnh đề tuyển đúng. Vậy số tính được từ các mệnh đề tuyển là tổng trọng số cộng với lát cắt, và một tỉ số cho các mệnh đề tuyển không cho cùng tỉ số đó với lát cắt.

::: check chk:sdpr-two-sat
1. Viết mệnh đề tuyển “$\neg x$ hoặc $\neg y$” với $v_0, v_1, v_2$. Kiểm tra bốn trường hợp với $v_i = \pm v_0$.
2. Công thức chỉ có các mệnh đề tuyển $x$ và $\neg x$, cả hai có trọng số 1. Tìm giá trị tối ưu, giá trị của bài toán quy hoạch, và trọng số kỳ vọng sau khi làm tròn.
3. Một công thức chỉ có các mệnh đề tuyển có hai literal và mọi trọng số bằng 1, và bài toán quy hoạch có giá trị $m$, tức là số mệnh đề tuyển. Sau khi làm tròn, tính trung bình có ít nhất bao nhiêu mệnh đề tuyển đúng? So sánh với một đồng xu cân đối.
:::
