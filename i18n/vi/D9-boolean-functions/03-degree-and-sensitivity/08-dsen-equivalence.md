---
title: "Từ hình lập phương đến độ nhạy"
source: content/D9-boolean-functions/03-degree-and-sensitivity/08-dsen-equivalence.md
source_hash: "e3fe171e"
translator: agent
reviewed_by: ""
---

Nhân một hàm Boole $f$ với hàm chẵn lẻ, $g = f \chi_{[n]}$. Dọc theo một cạnh, $\chi_{[n]}$ đổi dấu, nên $g$ giữ nguyên giá trị khi và chỉ khi $f$ đổi giá trị. Gotsman và Linial đã thấy rằng phép nhân này biến độ nhạy của $f$ thành các bậc của hai đồ thị con cảm sinh, và biến bậc của $f$ thành kích thước của hai tập.

## Bổ đề của Gotsman và Linial

::: lemma lem:dsen-gotsman-linial (Gotsman và Linial) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Cho $n \ge 1$ và cho $K$ là một số thực. Hai phát biểu sau là tương đương.

1. Mọi hàm Boole $f$ trên $n$ bit có $\deg f = n$ đều có $s(f) \ge K$.
2. Với mọi tập $H$ gồm các đỉnh của $Q_n$ có $|H| \ne 2^{n-1}$, có một đỉnh trong $H$ có ít nhất $K$ đỉnh kề trong $H$, hoặc có một đỉnh ngoài $H$ có ít nhất $K$ đỉnh kề ngoài $H$.
:::

::: proof
Kế hoạch: ghép mỗi $f$ với tập $H = \{x : f(x) \chi_{[n]}(x) = 1\}$. Phép ghép này là một song ánh, hệ số bậc cao nhất của $f$ đo khoảng cách từ $|H|$ đến $2^{n-1}$, và các tọa độ nhạy ứng với các cạnh nằm trọn ở một phía.

Cho $f$ là hàm Boole, $g = f \chi_{[n]}$ và $H = \{x : g(x) = 1\}$. Ngược lại, mỗi tập $H$ cho hàm $g$ bằng $1$ trên $H$ và bằng $-1$ ngoài $H$, và $f = g \chi_{[n]}$, vì $\chi_{[n]}^2 = 1$. Vậy phép ghép là một song ánh giữa các hàm Boole và các tập đỉnh. Ta chứng minh hai sự kiện về một cặp $f$ và $H$.

Thứ nhất, theo công thức của các hệ số (@thm:wcub-expansion),

$$ \hat{f}([n]) = 2^{-n} \sum_x f(x) \chi_{[n]}(x) = 2^{-n} \sum_x g(x) = 2^{-n} \big( 2|H| - 2^n \big) . $$

Không tập nào lớn hơn $[n]$, nên $\deg f = n$ khi và chỉ khi $\hat{f}([n]) \ne 0$, tức là khi và chỉ khi $|H| \ne 2^{n-1}$.

Thứ hai, đặt $y = x^{\oplus \{i\}}$. Vì $\chi_{[n]}(y) = -\chi_{[n]}(x)$, ta có $g(y) = g(x)$ khi và chỉ khi $f(y) = -f(x)$. Vậy $s(f, x)$ là số đỉnh kề của $x$ nằm cùng phía với $x$, tức là cùng thuộc $H$ hoặc cùng nằm ngoài $H$ với $x$.

Bây giờ giả sử phát biểu 1 đúng, và cho $|H| \ne 2^{n-1}$. Hàm $f$ được ghép có $\deg f = n$, nên $s(f, x) \ge K$ tại một $x$ nào đó, và $x$ có ít nhất $K$ đỉnh kề ở cùng phía với nó. Ngược lại, giả sử phát biểu 2 đúng, và cho $\deg f = n$. Tập $H$ được ghép có $|H| \ne 2^{n-1}$, nên có một $x$ có ít nhất $K$ đỉnh kề ở cùng phía với nó, và khi đó $s(f) \ge s(f, x) \ge K$.
:::

## Độ nhạy và bậc

::: theorem thm:dsen-sensitivity (Định lý độ nhạy) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Mọi hàm Boole $f$ đều thỏa mãn $s(f) \ge \sqrt{\deg f}$ và $\mathrm{bs}(f) \le 2 s(f)^4$.
:::

::: proof
Kế hoạch: hạn chế $f$ vào $d = \deg f$ bit, sao cho vẫn giữ một hệ số bậc cao nhất. Hạn chế có bậc đầy đủ và độ nhạy không lớn hơn. Định lý Huang cho phát biểu thứ hai của @lem:dsen-gotsman-linial với $K = \sqrt{d}$, và phát biểu thứ nhất cho cận. Sau đó dùng @thm:dsen-degree-bs.

Nếu $d = 0$ thì cận $s(f) \ge 0$ đúng. Cho $d \ge 1$, và chọn $S$ với $|S| = d$ và $\hat{f}(S) \ne 0$. Cố định một $z \in \{-1, 1\}^{\bar{S}}$ bất kỳ, và gọi $f_z$ là hạn chế của $f$ vào các tọa độ trong $S$, với $z$ trên các tọa độ khác. Theo @prop:wcub-restriction,

$$ \hat{f}_z(S) = \sum_{T \subseteq \bar{S}} \hat{f}(S \cup T) \, \chi_T(z) = \hat{f}(S) \ne 0 , $$

vì $|S \cup T| > d$ với $T \ne \emptyset$. Vậy $f_z$ là một hàm Boole bậc $d$ trên $d$ bit của $S$. Một tọa độ nhạy đối với $f_z$ tại $y$ thì nhạy đối với $f$ tại điểm có $y$ trên $S$ và $z$ trên $\bar{S}$. Vậy $s(f_z) \le s(f)$.

Bây giờ kiểm tra phát biểu 2 của @lem:dsen-gotsman-linial cho $Q_d$ và $K = \sqrt{d}$. Cho $|H| \ne 2^{d-1}$. Khi đó $H$ hoặc phần bù của nó có nhiều hơn $2^{d-1}$ đỉnh. Theo @thm:dsen-huang và nhận xét sau chứng minh của nó, tập đó có một đỉnh có ít nhất $\sqrt{d}$ đỉnh kề trong tập. Vậy phát biểu 1 đúng, và $s(f) \ge s(f_z) \ge \sqrt{d}$.

Với cận thứ hai, @thm:dsen-degree-bs cho $\mathrm{bs}(f) \le 2d^2 \le 2 (s(f)^2)^2 = 2 s(f)^4$.
:::

Với cận của Tal $\mathrm{bs}(f) \le (\deg f)^2$ [@tal2013], mà cuốn sách này phát biểu nhưng không chứng minh, các bước như trên cho $\mathrm{bs}(f) \le s(f)^4$. Đây là dạng của Huang [@huang2019]. Vậy bây giờ mọi số đo của chương này đều bị chặn bởi các lũy thừa của nhau:

$$ s \le \mathrm{bs} \le C \le D \le C^0 C^1 , \qquad \mathrm{bs} \le 2 \deg^2 , \qquad \deg \le s^2 , \qquad D \le \mathrm{bs}^4 . $$ {#eq:dsen-all}

Ở đây $\deg \le D$ theo @prop:dsen-certificates, và $D \le \mathrm{bs}^4$ theo @cor:dsen-depth-degree. Câu hỏi của N. Nisan và M. Szegedy, còn mở từ đầu những năm 1990, là liệu $\mathrm{bs}$ có không quá một lũy thừa của $s$ hay không. Bây giờ câu trả lời là có: $\mathrm{bs} \le 2 s^4$ theo @thm:dsen-sensitivity, và $\mathrm{bs} \le s^4$ với cận của Tal. @fig:dsen-map cho thấy các cận mà chương này chứng minh.

::: figure fig:dsen-map {fig=d9-dsen-map width=0.8}
Năm số đo $s$, $\mathrm{bs}$, $C$, $D$ và $\deg$ là các nút. Một mũi tên từ $a$ đến $b$ có nhãn $k$ nghĩa là $a \le c \, b^k$ với một hằng số $c$, và chương này chứng minh bất đẳng thức đó. Các mũi tên có nhãn 1 tạo thành dãy $s \le \mathrm{bs} \le C \le D$, và $\deg \le D$. Các mũi tên còn lại là $\mathrm{bs} \le 2 \deg^2$, $\deg \le s^2$, $C \le s \cdot \mathrm{bs} \le \mathrm{bs}^2$ và $D \le C^2$.
:::

Cận $\deg \le s^2$ là chặt. AND của $m$ hàm OR, mỗi hàm trên $m$ bit, có $s = m$ theo @ex:dsen-and-or, và có bậc $m^2$ theo chứng minh của @prop:dsen-sharp, chứng minh này chỉ ra $\hat{f}([n]) \ne 0$.

## Các số đo có thể cách nhau bao xa?

Các cận của @eq:dsen-all có số mũ. Các số mũ tốt nhất có thể là một đề tài nghiên cứu. Bảng này liệt kê các ví dụ có độ chênh lớn. Mỗi hàng nêu nguồn mà chúng tôi đã mở cho hàng đó.

| Các số đo | Ví dụ | Độ chênh | Nguồn |
| --- | --- | --- | --- |
| $s$ và $\mathrm{bs}$ | Rubinstein, 1995 | $\mathrm{bs} = s^2 / 2$ | [@rubinstein1995], @exr:dsen-rubinstein |
| $s$ và $\mathrm{bs}$ | Ambainis và Sun, 2011 | $\mathrm{bs} = \frac{2}{3} s^2 - \frac{1}{3} s$ | được nêu trong [@huang2019] |
| $s$ và $\deg$ | AND của các OR | $\deg = s^2$ | [@buhrmandewolf2002], [@huang2019] |
| $C$ và $D$ | AND của các OR | $D = C^2$ | [@buhrmandewolf2002] |
| $\deg$ và $s$ | $E_{12}$ qua $k$ tầng | $s = D = n = \deg^{\log_2 3}$ | [@nisanszegedy1994], [@buhrmandewolf2002] |

Hàng cuối cần một lời giải thích. $E_{12}$ là hàm trên 3 bit bằng $-1$ khi các bit không bằng nhau hết; nó là số đối của hàm ở đầu @sec:dsen-degree, nên bậc của nó là 2. Đặt các bản sao của nó vào chính ba đầu vào của nó, và tiếp tục như vậy cho đến khi có $k$ tầng. Kết quả có $n = 3^k$ bit, bậc $2^k$ và $s = n$ tại điểm $(1, \dots, 1)$. Buhrman và de Wolf nêu một ví dụ sau này của E. Kushilevitz với độ chênh lớn hơn một chút [@buhrmandewolf2002].

Hai khẳng định năm 2026 liên quan đến các số đo mà chương này không định nghĩa. Cả hai bài báo đều chưa được bình duyệt, và chúng tôi chỉ thuật lại điều mà phần tóm tắt của chúng nói. Ngày 1 tháng 8 năm 2026, A. Meiburg (arXiv 2608.00851) đưa ra một hàm có $\mathrm{bs} \ge \lambda^{2.127}$, trong đó $\lambda$ là độ nhạy phổ, tức là trị riêng lớn nhất của đồ thị các cạnh nhạy. Phần tóm tắt nói rằng kết quả chính đã được kiểm tra bằng Lean. Ngày 31 tháng 8 năm 2026, K. Balodis (arXiv 2608.30351) đưa ra các hàm có độ phức tạp chứng chỉ vào khoảng lũy thừa bậc bốn của bậc xấp xỉ, sai khác các thừa số $\log n$.

Một câu hỏi còn lại cho chương sau: $f$ thay đổi thế nào nếu mỗi bit có một khả năng nhỏ bị lỗi?

::: check chk:dsen-equivalence

1. Với $f = \chi_{[n]}$, tập $H$ trong chứng minh của @lem:dsen-gotsman-linial là gì? Nó có phù hợp với $\deg f = n$ không?
2. Một hàm có $s(f) = 3$. @thm:dsen-sensitivity cho điều gì về $\deg f$ và về $\mathrm{bs}(f)$?
3. Với $f = \mathrm{OR}_n$, tìm $|H|$ và kiểm tra rằng đỉnh $(1, \dots, 1)$ có $n$ đỉnh kề ở cùng phía với nó.
:::
