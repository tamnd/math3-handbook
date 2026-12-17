---
title: "Một đường cong dốc đến mức nào? Hệ số góc của cát tuyến"
source: content/S24-precalculus/09-secant-slopes/index.md
source_hash: "0f4c8836"
translator: agent
reviewed_by: ""
---

Đồ thị của $y = 2^x$ dốc đến mức nào tại điểm $(0, 1)$? Một đường thẳng có cùng một hệ số góc ở mọi nơi, nhưng đường cong này dốc dần khi đi sang phải. Đường thẳng từ $(0, 1)$ đến $(1, 2)$ có hệ số góc 1, và đường thẳng từ $(-1, \frac12)$ đến $(0, 1)$ có hệ số góc $\frac12$. Đường cong tại $(0, 1)$ phải dốc hơn đường thẳng thứ hai và ít dốc hơn đường thẳng thứ nhất. Dời điểm thứ hai lại gần hơn: đường thẳng từ $(0, 1)$ đến $(0.1, 2^{0.1})$ có hệ số góc $0.7177$, và đường thẳng từ $(-0.1, 2^{-0.1})$ đến $(0, 1)$ có hệ số góc $0.6697$. Với $h = \pm 0.001$, hai hệ số góc là $0.6934$ và $0.6929$. Có một số duy nhất nằm giữa tất cả các số này không, và ta có thể tìm nó mà không cần máy tính không?

::: figure fig:sec-opening {fig=s24-sec-opening width=0.85}
Đồ thị của $y = 2^x$ gần $(0, 1)$, với các đường thẳng từ $(0, 1)$ đến các điểm của đồ thị tại $x = 1$ và tại $x = -1$, có hệ số góc 1 và $\frac12$. Đường nét đứt qua $(0, 1)$ có hệ số góc $0.693$. Nó nằm giữa hai đường kia và tiếp xúc với đường cong tại $(0, 1)$.
:::

@fig:sec-opening vẽ hai đường thẳng ấy và một đường thẳng thứ ba nằm giữa chúng, tiếp xúc với đường cong. Một đường thẳng đi qua hai điểm của một đường cong là một cát tuyến, và hệ số góc của nó là độ thay đổi của độ cao chia cho độ thay đổi của $x$. Hệ số góc của đường cong tại một điểm là số mà hệ số góc của các cát tuyến tiến tới khi điểm thứ hai tiến lại gần điểm thứ nhất. Chương 8 đã cho chữ “tiến tới” này một nghĩa chính xác đối với dãy số, và ở đây ta dùng nó với các bước $h = \frac1n$. Cùng ý tưởng đó cho vận tốc của một chiếc ô tô tại một thời điểm, tốc độ tăng của một quần thể tại một lúc, và độ dốc của mọi đồ thị trong @sec:twelve-functions. Cuối chương, mỗi hàm số có thêm một hàm số thứ hai bên cạnh, hàm hệ số góc, cho biết hàm thứ nhất dốc đến mức nào tại mỗi điểm.

::: note {for=teachers}
@sec:sec-average-rate định nghĩa tốc độ thay đổi trung bình của một hàm số trên một đoạn, và đọc nó như hệ số góc của một cát tuyến. Tốc độ này có đơn vị: mét trên giây với một chiếc ô tô đang chạy, người trên năm với một thị trấn. @sec:sec-shrinking thu nhỏ bước $h$, lập bảng hệ số góc của cát tuyến từ cả hai phía, và định nghĩa hệ số góc của một đường cong tại một điểm bằng giới hạn của dãy số từ @sec:sequence-limits. Mục này cũng chỉ ra rằng đồ thị của $|x|$ không có hệ số góc tại góc nhọn của nó. @sec:sec-powers tìm hệ số góc của $x^n$ bằng định lý nhị thức của S21, và của $\frac1x$ và $\sqrt x$ bằng biểu thức liên hợp. @sec:sec-exp-sin tìm hệ số góc của $e^x$ tại 0 từ các dây cung của S18 và hệ số góc của $\sin x$ tại 0 từ @thm:nfo-sinc. Mục này chuyển chúng tới mọi điểm bằng quy tắc tính lũy thừa và công thức cộng. @sec:sec-slope-function gom các hệ số góc thành hàm hệ số góc, phác họa hàm hệ số góc từ một đồ thị, và chỉ ra rằng hệ số góc bằng 0 tại một đỉnh và tại một đáy. Hai lỗi thường gặp là thay $h = 0$ vào hệ số góc của cát tuyến để được $\frac00$, và tin vào một bảng chỉ lập từ một phía. Hai lỗi nữa là lấy trung bình của hai tốc độ thay vì chia tổng độ thay đổi cho tổng thời gian, và làm việc với đơn vị độ. Chúng tôi giữ từ thông thường hệ số góc: N1 đặt cho ý tưởng này tên gọi chính thức của nó, cùng với giới hạn của hàm số. Một bảng tính giúp lập các bảng nhanh chóng.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tính tốc độ thay đổi trung bình của một hàm số trên một đoạn, gán đơn vị cho nó, và vẽ cát tuyến có hệ số góc là tốc độ đó;
2. lập bảng hệ số góc của cát tuyến từ cả hai phía của một điểm, và quyết định từ bảng và từ đại số xem đường cong có hệ số góc tại đó hay không;
3. chứng minh rằng hệ số góc của $y = x^n$ tại $x = a$ là $n a^{n-1}$, và tìm hệ số góc của $\frac1x$, $\sqrt x$ và của tổng các hàm như vậy;
4. tìm hệ số góc của $e^x$, $2^x$, $\sin x$ và $\cos x$ tại mọi điểm;
5. viết và phác họa hàm hệ số góc của một hàm số, và dùng các không điểm của hàm hệ số góc để tìm đỉnh và đáy.

## Kiến thức cần có

Từ S9 bạn cần [[average-speed|vận tốc trung bình]]. Từ S14 bạn cần [[slope-of-line|hệ số góc]] của một đường thẳng và [[point-slope-form|dạng điểm và hệ số góc]] của nó. Từ S15 bạn cần [[laws-of-exponents|quy tắc tính lũy thừa]], [[difference-of-squares|hiệu hai bình phương]] với [[conjugate-surd|biểu thức liên hợp]], và tiếp tuyến của một parabol với @prop:sys-tangent-slope. Từ S16 bạn cần [[secant-line|cát tuyến]] của một đường tròn. Từ S17 bạn cần [[absolute-value-function|hàm số giá trị tuyệt đối]]. Từ S18 bạn cần [[natural-exponential|hàm mũ tự nhiên]], các dây cung của nó @prop:enum-chord, quy tắc thứ tự @prop:rexp-order-real và [[natural-log|lôgarit tự nhiên]]. Từ S19 bạn cần [[radian|radian]] và [[addition-formulas|công thức cộng]]. Từ S21 bạn cần [[binomial-theorem-school|định lý nhị thức]]. Từ sách này bạn cần phép kẹp cho $\frac{\sin x}{x}$ trong @thm:nfo-sinc, các vận tốc của @sec:pmc-speed, và từ @sec:sequence-limits giới hạn @def:sql-limit, các quy tắc @thm:sql-rules, định lý kẹp @thm:sql-squeeze và giới hạn bên trong hàm số @prop:sql-inside.
