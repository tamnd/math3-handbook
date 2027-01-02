---
title: Căn bậc hai của các số âm
source: content/F12-history-of-mathematics/07-fibonacci-and-the-cubic/05-rena-imaginary.md
source_hash: "d868d537"
translator: agent
reviewed_by: ""
---

Chương XXXVII của Ars Magna bàn về các quy tắc có một số âm. Một trong các bài toán của chương đòi tìm hai phần của 10 có tích bằng 40. Quy tắc thông thường cho một bài toán như vậy lấy một nửa của 10, bình phương nó thành 25, và trừ đi 40. Phần còn lại là $-15$, và căn bậc hai của nó không phải là một số. Cardano viết tiếp: “imaginaberis R m: 15”, bạn sẽ tưởng tượng căn của trừ 15 [@cardano1545, fol. 66r]. Khi đó các phần là “5 p: R m: 15, & 5 m: R m: 15”, tức là $5 + \sqrt{-15}$ và $5 - \sqrt{-15}$.

Ông nhân chúng với nhau. Theo lời của ông, “dimissis incruciationibus, fit 25 m: m: 15, quod est p: 15, igitur hoc productum est 40” [@cardano1545, fol. 66r]. Bỏ đi các tích chéo, ta được 25 trừ trừ 15, tức là cộng 15, vậy tích này là 40. Bằng các ký hiệu hiện đại, $(5 + \sqrt{-15})(5 - \sqrt{-15}) = 25 - (-15) = 40$. Các tích chéo $\pm 5\sqrt{-15}$ triệt tiêu nhau, và tổng của hai phần là 10. Cardano gọi đại lượng này là một đại lượng “quae uere est sophistica”, thật sự là ngụy biện. Vài dòng sau, ông kết thúc: “hucusque progreditur Arithmetica subtilitas, cuius hoc extremum ut dixi, adeo est subtile, ut sit inutile” [@cardano1545, fol. 66r]. Sự tinh tế của số học đi tới đây, và bước cuối cùng của nó tinh tế đến mức vô dụng.

## Trường hợp mà quy tắc không thể tránh

Bài toán của chương XXXVII có một lối thoát dễ dàng: nó không có đáp số, vì hai số thực có tổng bằng 10 có tích nhiều nhất là 25. Phương trình bậc ba không có lối thoát như vậy. Chương XII bàn về lập phương bằng các vật và một số, $x^3 = px + q$, và quy tắc của chương lấy căn bậc hai của $(q/2)^2 - (p/3)^3$. Với $x^3 = 15x + 4$, số này là $4 - 125 = -121$. Nhưng $4^3 = 64 = 60 + 4$, nên 4 là một nghiệm. Quy tắc cần căn của một số âm để đi tới một nghiệm thật sự tồn tại.

Để thấy khi nào điều này xảy ra, hãy viết một phương trình bậc ba thực dưới dạng $t^3 + pt + q = 0$, như trong @thm:rrt-cardano, với $p$ và $q$ mang dấu bất kỳ. Phương trình bậc ba $x^3 = px + q$ của chương XII là trường hợp có các hệ số $-p$ và $-q$. Ở dạng này, số nằm dưới căn luôn là $D = (q/2)^2 + (p/3)^3$. Dấu của $D$ quyết định phương trình bậc ba có bao nhiêu nghiệm thực. @fig:rena-casus cho thấy hai mặt của câu hỏi.

::: figure fig:rena-casus {fig=f12-rena-casus width=0.95}
Trái: đồ thị của $t^3 - 3t + 1$, cắt trục ba lần; ở đây $p = -3$, $q = 1$ và $D = -3/4$. Phải: mặt phẳng $(p, q)$. Trong miền tô bóng, $4p^3 + 27q^2 < 0$, nên $D < 0$ và phương trình bậc ba có ba nghiệm thực phân biệt. Điểm chấm đánh dấu $(-3, 1)$.
:::

::: proposition prop:rena-casus (Dấu của D) {lean="none: a discriminant identity proved here by expanding symmetric functions"}
Cho $p$ và $q$ là các số thực, và cho $r_1, r_2, r_3$ là các nghiệm phức của $t^3 + pt + q$, tính cả bội. Khi đó
$$ \bigl((r_1 - r_2)(r_1 - r_3)(r_2 - r_3)\bigr)^2 = -4p^3 - 27q^2 = -108\,D . $$
Vậy phương trình bậc ba có ba nghiệm thực phân biệt nếu $D < 0$, có một nghiệm thực và hai nghiệm không thực nếu $D > 0$, và có một nghiệm bội nếu $D = 0$.
:::

::: proof
Kế hoạch là viết vế trái thành một tích các giá trị của đạo hàm, rồi khai triển tích đó bằng các tổng của các nghiệm.

Gọi vế trái là $\Delta$, và cho $f(t) = (t - r_1)(t - r_2)(t - r_3)$. Khi đó $f^{\prime}(r_1) = (r_1 - r_2)(r_1 - r_3)$, và điều tương tự đúng cho $r_2$ và $r_3$. Tích $f^{\prime}(r_1)f^{\prime}(r_2)f^{\prime}(r_3)$ chứa mỗi hiệu $r_i - r_j$ hai lần, mỗi lần với một dấu. Ba dấu đổi, nên $\Delta = -f^{\prime}(r_1)f^{\prime}(r_2)f^{\prime}(r_3)$.

Bây giờ $f^{\prime}(t) = 3t^2 + p$. So sánh các hệ số của $f$ cho $r_1 + r_2 + r_3 = 0$, $r_1r_2 + r_1r_3 + r_2r_3 = p$ và $r_1r_2r_3 = -q$. Bình phương tổng thứ nhất cho $\sum r_i^2 = 0 - 2p = -2p$. Bình phương tổng thứ hai cho $\sum_{i<j} r_i^2r_j^2 = p^2 - 2r_1r_2r_3(r_1 + r_2 + r_3) = p^2$. Khai triển tích:
$$ \begin{aligned} \prod_{i=1}^{3}(3r_i^2 + p) &= 27(r_1r_2r_3)^2 + 9p \sum_{i<j} r_i^2r_j^2 + 3p^2 \sum_i r_i^2 + p^3 \\ &= 27q^2 + 9p^3 - 6p^3 + p^3 = 27q^2 + 4p^3 . \end{aligned} $$
Vậy $\Delta = -4p^3 - 27q^2$, và $-108D = -27q^2 - 4p^3$ là cùng một số.

Một phương trình bậc ba thực có một nghiệm thực, và các nghiệm không thực của nó đi thành từng cặp liên hợp. Nếu ba nghiệm là thực và phân biệt, thì $\Delta$ là bình phương của một số thực khác 0, nên $\Delta > 0$ và $D < 0$. Nếu các nghiệm là $r$ và $\sigma \pm \tau i$ với $\tau \ne 0$, thì
$$ \Delta = \bigl((r - \sigma)^2 + \tau^2\bigr)^2 (2\tau i)^2 = -4\tau^2\bigl((r - \sigma)^2 + \tau^2\bigr)^2 < 0 , $$
nên $D > 0$. Nếu có một nghiệm bội, thì $\Delta = 0$ và $D = 0$. Ba trường hợp này phủ mọi phương trình bậc ba thực, nên dấu của $D$ cho biết trường hợp nào xảy ra.
:::

Vậy quy tắc Cardano làm việc được với các số thực khi và chỉ khi $D \ge 0$, tức là khi phương trình bậc ba có một nghiệm thực hoặc có một nghiệm bội. Khi cả ba nghiệm là thực và phân biệt, quy tắc lấy căn bậc hai của số âm $D$. Với các loại của Cardano, trường hợp này xuất hiện trong chương XII, như ví dụ ở trên cho thấy.

## Tên gọi và định lý Hölder

Một phương trình bậc ba có hệ số hữu tỉ, bất khả quy trên $\mathbb{Q}$ và có ba nghiệm thực, là **trường hợp bất khả quy (casus irreducibilis)**. Ví dụ $x^3 - 3x + 1$ của A5 là một trường hợp như vậy (@exr:kumm-casus-x3-3x-1). Giá trị $D$ của nó là $1/4 - 1 = -3/4$, và các nghiệm của nó là $2\cos(2\pi/9) = 1.5320888862$, $2\cos(4\pi/9) = 0.3472963553$ và $2\cos(8\pi/9) = -1.8793852416$. Các tích của các hiệu của chúng cho $\Delta = 81 = -4(-3)^3 - 27$.

Phương trình bậc ba $x^3 = 15x + 4$ không phải là một trường hợp như vậy, vì nó có nghiệm hữu tỉ 4. Với nó, có một con đường đi qua các căn thức thực, vì các nghiệm còn lại của nó là $-2 \pm \sqrt 3$. Với một phương trình bậc ba bất khả quy có ba nghiệm thực, không có con đường như vậy. Trang đầu tiên của bài báo năm 1891 của Hölder có những chữ “Es ist meines Wissens noch nicht streng bewiesen worden” [@holder1891, p. 307]. Nó viết tiếp: “dass der casus irreducibilis die Eigenschaft besitzt, nach der er genannt ist”. Theo chỗ ông biết, chưa ai chứng minh chặt chẽ rằng casus irreducibilis có tính chất mà nó được đặt tên theo. Bằng lời hiện đại, tính chất đó là như sau.

::: theorem thm:rena-holder (Hölder, 1891) {lean="none: stated here and not proved in this volume"}
Cho $f \in \mathbb{Q}[x]$ là một đa thức bậc ba bất khả quy có ba nghiệm thực. Khi đó không có nghiệm nào của $f$ nằm trong một mở rộng căn $R$ của $\mathbb{Q}$ với $R \subseteq \mathbb{R}$.
:::

Một mở rộng căn là đỉnh của một tháp các trường, trong đó mỗi bước ghép thêm một căn của một phần tử của bước trước (@def:kumm-radical-extension). Cuốn sách này không chứng minh định lý. A5 chứng minh nó, trên mọi trường thực, trong @exr:kumm-casus và lời giải của bài đó. Không có chứng minh nào trong chương này dùng nó.

*Phát biểu lại mất đi những gì.* Cardano thấy một quy tắc thất bại trong một số trường hợp của chương XII, và ông không nói rằng sự thất bại có một lý do. Định lý nói rằng sự thất bại thuộc về phương trình bậc ba chứ không thuộc về quy tắc. Nó cũng cần trường các số thực và khái niệm về mọi công thức căn thức, những điều mà không tác giả nào được bàn tới trong chương này có.

::: check chk:rena-imaginary

1. Kiểm tra rằng $5 + \sqrt{-15}$ và $5 - \sqrt{-15}$ có tổng bằng 10 và tích bằng 40.
2. Phương trình bậc ba $t^3 - 7t + 6$ có các nghiệm $1$, $2$ và $-3$. Tính $D$ và $\Delta$, và kiểm tra rằng $\Delta = -108D$.
3. $t^3 - 7t + 6$ có phải là một trường hợp bất khả quy không?
:::
