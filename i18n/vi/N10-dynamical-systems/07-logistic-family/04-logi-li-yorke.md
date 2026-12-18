---
title: Chu kỳ ba và Li và Yorke
source: content/N10-dynamical-systems/07-logistic-family/04-logi-li-yorke.md
source_hash: "04996e4a"
translator: agent
reviewed_by: ""
---

Chu kỳ $3$ là chu kỳ đầu tiên trong thứ tự Sharkovskii, và nó xuất hiện sau cùng trong họ logistic, tại $\mu = 1 + \sqrt8$. Mục này xem xét cửa sổ mở ra tại đó, và định lý của Li và Yorke. Họ tìm ra trường hợp chu kỳ ba mười một năm sau Sharkovskii, mà không biết công trình của ông, và rút ra từ đó một khái niệm hỗn loạn.

## Cửa sổ chu kỳ ba

Các chu trình $3$ điểm của $f_\mu$ là các điểm bất động của $f_\mu^3$ mà $f_\mu$ không giữ cố định. Đa thức $f_\mu^3(x) - x$ có bậc $8$, và chia đi nhân tử $x (\mu x - (\mu - 1))$ của các điểm bất động thì còn lại một đa thức $Q_\mu$ bậc $6$, có các nghiệm là các điểm của các chu trình $3$ điểm. Một hệ đại số máy tính tìm biệt thức của nó theo $x$:
$$ \mu^{30} (\mu^2 - 5\mu + 7)^2 (\mu^2 + \mu + 1)^2 (\mu^2 - 2\mu - 7)^3 . $$
Các nghiệm của $Q_\mu$ di chuyển liên tục theo $\mu$, và các nghiệm thực chỉ có thể xuất hiện hoặc biến mất theo từng cặp, tại nơi hai nghiệm gặp nhau và biệt thức triệt tiêu. Hai nhân tử bậc hai đầu tiên không có nghiệm thực, nên với $\mu > 0$ điều này chỉ xảy ra tại $\mu^2 - 2\mu - 7 = 0$, tức là tại $\mu = 1 + \sqrt8 = 3.828427$. Tại $\mu = 3$ đa thức $Q_\mu$ không có nghiệm thực, và tại $\mu = 4$ cả sáu nghiệm đều thực. Chúng là ảnh qua phép liên hợp của @prop:orb-tent-logistic của hai chu trình $3$ điểm $\{ \frac27, \frac47, \frac67 \}$ và $\{ \frac29, \frac49, \frac89 \}$ của ánh xạ lều. Một nghiệm thực nằm ngoài $[0, 1]$ không thể nằm trên một chu trình, vì quỹ đạo của nó dần tới $-\infty$. Vậy $f_\mu$ không có chu trình $3$ điểm nào với $\mu < 1 + \sqrt8$ và có hai chu trình $3$ điểm với $1 + \sqrt8 < \mu \le 4$.

Tại $\mu = 1 + \sqrt8$ đồ thị của $f_\mu^3$ tiếp xúc với đường chéo tại ba điểm, và khi $\mu$ tăng mỗi điểm tiếp xúc tách thành hai giao điểm. Một trong hai chu trình mới có nhân tử lớn hơn $1$ và đẩy. Chu trình kia bắt đầu với nhân tử $1$, nhân tử này giảm khi $\mu$ tăng, và nó hút. Chương 5 gọi sự kiện này là một rẽ nhánh yên-nút. Theo @thm:logi-sharkovskii, từ đó trở đi ánh xạ có các chu trình với mọi chu kỳ.

@fig:logi-window phóng to cửa sổ. Hơi dưới $1 + \sqrt8$ quỹ đạo của $\frac12$ lang thang trên các dải. Hơi trên đó, nó đi vào chu trình hút $3$ điểm. Rồi chu trình $3$ điểm trải qua thác phép lật của riêng nó, tới các chu kỳ $6$, $12$, $24$ và cứ thế, với cùng các tỉ lệ như thác chính, và gần $3.857$ các dải quay lại. Mỗi nhánh trong ba nhánh của cửa sổ là một bản sao nhỏ của toàn bộ biểu đồ.

::: figure fig:logi-window {fig=n10-logi-window panels=2 width=1.0}
Cửa sổ chu kỳ ba. (a) Biểu đồ rẽ nhánh với $3.82 \le \mu \le 3.86$, được tính như trong @fig:logi-opening, với $1 + \sqrt8$ được đánh dấu (nét đứt). Chu trình hút $3$ điểm xuất hiện tại đó, nhân đôi thành chu kỳ $6$ gần $3.8415$, và các dải quay lại gần $3.857$. (b) Nhánh giữa, $0.44 \le x \le 0.56$, được phóng to. Nó lặp lại thác của @fig:logi-opening ở quy mô nhỏ.
:::

Các cửa sổ với các chu kỳ khác có ở khắp nơi sau $\mu_\infty$. Các phép thử của gói `logistic` tìm thấy một chu trình $5$ điểm tại $\mu = 3.74$, trong một cửa sổ chu kỳ $5$ mở ra gần $3.738$. Một định lý của Graczyk, Świątek và Lyubich, từ năm 1997, nói rằng các tham số có một chu trình hút là trù mật trong $[0, 4]$.

## Tập xáo trộn

Bên trong cửa sổ, $f_\mu$ có các chu trình với mọi chu kỳ, theo @thm:logi-period-three, nhưng hình chỉ cho thấy chu trình hút $3$ điểm. Các chu trình khác đẩy, và các quỹ đạo chỉ đi gần chúng trong một thời gian. Li và Yorke chứng tỏ rằng một ánh xạ có chu kỳ ba luôn có một tập lớn các quỹ đạo không bao giờ ổn định, dù các quỹ đạo này có thể vô hình trong một hình vẽ [@li1975].

::: definition def:logi-scrambled (Tập xáo trộn)
Cho $f$ là một ánh xạ liên tục từ một khoảng $I$ vào chính nó. Một tập $S \subseteq I$ là một **tập xáo trộn** của $f$ nếu với mọi $x \ne y$ trong $S$
$$ \limsup_{n \to \infty} |f^n(x) - f^n(y)| > 0 \quad \text{và} \quad \liminf_{n \to \infty} |f^n(x) - f^n(y)| = 0 . $$
:::

Hai quỹ đạo từ một tập xáo trộn đến gần nhau tùy ý, rồi lại tách xa nhau, không bao giờ dứt. Nhiều nhất một điểm của một tập xáo trộn có quỹ đạo dần tới một chu trình. Hai quỹ đạo dần tới cùng một chu trình và cùng pha có $|f^n(x) - f^n(y)| \to 0$. Hai quỹ đạo dần tới các chu trình khác nhau, hoặc tới một chu trình nhưng lệch pha, thì luôn cách xa nhau, nên $\liminf$ dương.

::: theorem thm:logi-li-yorke (Li và Yorke)
Cho $f$ là một ánh xạ liên tục từ một khoảng $I$ vào chính nó có một điểm chu kỳ $3$. Khi đó

1. $f$ có một điểm chu kỳ nguyên tố $n$ với mọi $n \ge 1$;
2. có một tập xáo trộn không đếm được $S \subseteq I$, và với mọi $x \in S$ và mọi điểm tuần hoàn $p$
$$ \limsup_{n \to \infty} |f^n(x) - f^n(p)| > 0 . $$
:::

Phần thứ nhất là @thm:logi-period-three. Chứng minh phần thứ hai dùng cùng các khoảng phủ $I$ và $J$. Với mỗi dãy trong một họ lớn các vòng qua đồ thị phủ, nó dựng một điểm có quỹ đạo đi theo vòng đó; @exr:logi-li-yorke-chaos đi theo chứng minh này. Li và Yorke gọi kết luận này là hỗn loạn, và tiêu đề bài báo của họ, “Period three implies chaos” (Chu kỳ ba kéo theo hỗn loạn), đã cho từ này cách dùng toán học của nó.

Định lý không nói gì về việc có bao nhiêu quỹ đạo bị xáo trộn. Khi $f_\mu$ có một chu trình hút, như tại $\mu = 3.835$, quỹ đạo của hầu hết mọi điểm của $[0, 1]$, theo nghĩa độ dài, dần tới nó [@demelo1993]. Tập xáo trộn tồn tại, nhưng nó có độ dài $0$, và một máy tính chọn điểm ngẫu nhiên không bao giờ thấy nó. Chương 10 xét các khái niệm hỗn loạn mạnh hơn, đo xem có bao nhiêu quỹ đạo tách xa nhau.

::: check chk:logi-li-yorke
1. $f_\mu$ có những chu kỳ nào với $\mu = 3.835$? Những chu trình nào của nó hút?
2. Tập $\{ x, y \}$, trong đó $x$ và $y$ là hai điểm của chu trình $2$ điểm của $f_{3.2}$, có phải là một tập xáo trộn không?
3. Một ánh xạ của một khoảng có một điểm chu kỳ nguyên tố $5$ có thỏa mãn giả thiết của @thm:logi-li-yorke không?
:::
