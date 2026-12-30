---
title: "Các số vô cùng bé"
source: content/F8-model-theory/03-ultraproducts/09-ulpr-hyperreals.md
source_hash: "5158636f"
translator: agent
reviewed_by: ""
---

F2 kết thúc mục về siêu tích bằng một số dương nhỏ hơn mọi $1/n$. Mục này dùng những số như vậy cho giải tích.

## Trường mở rộng

Gọi $\mathfrak{R}$ là trường số thực với một ký hiệu cho mỗi quan hệ trên $\mathbb{R}$ và cho mỗi hàm $\mathbb{R}^k \to \mathbb{R}$. Cho $U$ là một siêu lọc không chính trên $\mathbb{N}$, và gọi ${}^*\mathbb{R}$ là miền của siêu lũy thừa $\mathfrak{R}^{\mathbb{N}} / U$. Các phần tử của ${}^*\mathbb{R}$ được gọi là các **số thực không chuẩn**. Ta xem $\mathbb{R}$ là một tập con nhờ ánh xạ đường chéo, nên $\mathfrak{R} \preccurlyeq \mathfrak{R}^{\mathbb{N}} / U$. Nói riêng, ${}^*\mathbb{R}$ là một trường sắp thứ tự chứa $\mathbb{R}$.

Với $A \subseteq \mathbb{R}$, gọi ${}^*A$ là nghĩa của ký hiệu của $A$ trong siêu lũy thừa. Theo Mục 3.2, đây là tập các lớp $[a]$ sao cho $a(i) \in A$ với hầu hết $i$ theo $U$. Một hàm $f \colon A \to \mathbb{R}$ cho một hàm ${}^*f \colon {}^*A \to {}^*\mathbb{R}$ với ${}^*f([a]) = [i \mapsto f(a(i))]$, theo @prop:ulpr-definable-sets. Một câu về $\mathbb{R}$, $A$ và $f$ là đúng khi và chỉ khi câu ấy đúng với ${}^*\mathbb{R}$, ${}^*A$ và ${}^*f$. Sự kiện này được gọi là *nguyên lý chuyển* (transfer).

Một phần tử $x \in {}^*\mathbb{R}$ là *hữu hạn* nếu $\lvert x \rvert < r$ với một số thực $r$ nào đó. Phần tử $x$ là *vô cùng bé* nếu $\lvert x \rvert < r$ với mỗi số thực $r > 0$. Ta viết $x \approx y$, và gọi $x$ và $y$ là *gần nhau vô hạn*, nếu $x - y$ là vô cùng bé. Nếu $x \approx y$ và $y \approx z$, thì $x \approx z$, vì $\lvert x - z \rvert < r/2 + r/2$ với mỗi số thực $r > 0$. Phần tử $\varepsilon = [(1, \tfrac{1}{2}, \tfrac{1}{3}, \dots)]$ dương và vô cùng bé, còn $1/\varepsilon = [(1, 2, 3, \dots)]$ không hữu hạn.

::: proposition prop:ulpr-standard-part (Phần chuẩn)
1. Với mỗi $x \in {}^*\mathbb{R}$ hữu hạn, có đúng một số thực $r$ thỏa mãn $x \approx r$. Số này được gọi là **phần chuẩn** của $x$, viết là $\operatorname{st}(x)$.
2. Cho $x$ và $y$ hữu hạn. Khi đó $x + y$ và $xy$ hữu hạn, $\operatorname{st}(x + y) = \operatorname{st}(x) + \operatorname{st}(y)$ và $\operatorname{st}(xy) = \operatorname{st}(x) \operatorname{st}(y)$. Nếu $x \leq y$, thì $\operatorname{st}(x) \leq \operatorname{st}(y)$.
:::

::: proof
1. Đặt $S = \{s \in \mathbb{R} : s \leq x\}$. Vì $x$ hữu hạn, $S$ không rỗng và có một cận trên trong $\mathbb{R}$. Đặt $r = \sup S$ (@def:reals-complete-field), và cho $t > 0$ là một số thực. Khi đó $r + t \notin S$, nên $x < r + t$. Có một $s \in S$ với $s > r - t$, nên $x \geq s > r - t$. Do đó $\lvert x - r \rvert < t$ với mỗi số thực $t > 0$. Nếu $x \approx r$ và $x \approx r'$ với $r$ và $r'$ là các số thực, thì $\lvert r - r' \rvert < t$ với mỗi số thực $t > 0$, nên $r = r'$.
2. Viết $x = r + \delta$ và $y = s + \delta'$, trong đó $r$, $s$ là các số thực và $\delta$, $\delta'$ là vô cùng bé. Khi đó $(x + y) - (r + s) = \delta + \delta'$, và tổng này là vô cùng bé. Tiếp theo, $xy - rs = r \delta' + s \delta + \delta \delta'$. Với mỗi số thực $t$ thỏa mãn $0 < t < 1$, ta có $\lvert \delta \rvert < t$ và $\lvert \delta' \rvert < t$, nên giá trị tuyệt đối của hiệu này nhỏ hơn $(\lvert r \rvert + \lvert s \rvert + 1) t$. Vì $t$ là tùy ý, $xy \approx rs$. Một số gần vô hạn với một số thực thì hữu hạn. Cuối cùng, giả sử $r > s$ và đặt $t = (r - s)/2$. Khi đó $x > r - t = s + t > y$. Vậy $x \leq y$ kéo theo $r \leq s$.
:::

::: lean prop:ulpr-standard-part
:::

Số $1/\varepsilon$ có thể dùng làm một độ phóng đại, như ở @fig:ulpr-hyperreal.

::: figure fig:ulpr-hyperreal {fig=f8-ulpr-hyperreal width=0.95}
Đường thẳng ${}^*\mathbb{R}$ với một kính hiển vi đặt tại điểm thực $r$. Các số gần $r$ vô hạn đều có phần chuẩn $r$. Độ phóng đại là $1/\varepsilon$, và các điểm $r - \varepsilon$, $r$, $r + \varepsilon$ và $r + 2\varepsilon$ tách rời nhau trong thấu kính. Hình vẽ bỏ qua các số không hữu hạn, và bỏ qua điểm $r + \varepsilon^2$, là điểm mà ngay cả thấu kính này cũng không tách khỏi $r$.
:::

## Tính liên tục

::: theorem thm:ulpr-continuity (Tính liên tục qua các điểm gần nhau vô hạn)
Cho $A \subseteq \mathbb{R}$ không rỗng và $f \colon A \to \mathbb{R}$.

1. Hàm $f$ liên tục tại $a \in A$ khi và chỉ khi ${}^*f(x) \approx f(a)$ với mỗi $x \in {}^*A$ thỏa mãn $x \approx a$.
2. Hàm $f$ liên tục đều trên $A$ khi và chỉ khi ${}^*f(x) \approx {}^*f(y)$ với mọi $x, y \in {}^*A$ thỏa mãn $x \approx y$.
:::

::: proof
Ta chứng minh phần 2. Giả sử $f$ liên tục đều, cho $x \approx y$ trong ${}^*A$, và cho $e > 0$ là một số thực. Có một số thực $\delta > 0$ sao cho câu “nếu $u, v \in A$ và $\lvert u - v \rvert < \delta$, thì $\lvert f(u) - f(v) \rvert < e$” là đúng. Theo nguyên lý chuyển, câu này đúng với ${}^*A$ và ${}^*f$. Vì $\lvert x - y \rvert < \delta$, ta được $\lvert {}^*f(x) - {}^*f(y) \rvert < e$. Bất đẳng thức này đúng với mỗi $e$, nên ${}^*f(x) \approx {}^*f(y)$.

Ngược lại, giả sử $f$ không liên tục đều. Khi đó có một số thực $e > 0$ và, với mỗi $i \in \mathbb{N}$, có các điểm $x(i), y(i) \in A$ thỏa mãn $\lvert x(i) - y(i) \rvert < 1/(i + 1)$ và $\lvert f(x(i)) - f(y(i)) \rvert \geq e$. Theo định lý Łoś, $\lvert [x] - [y] \rvert < \varepsilon$, nên $[x] \approx [y]$, và $\lvert {}^*f([x]) - {}^*f([y]) \rvert \geq e$. Vậy ${}^*f([x]) \not\approx {}^*f([y])$.

Chứng minh của phần 1 cũng như vậy, với số thực $a$ thay cho $v$, $y$ và $y(i)$.
:::

::: lean thm:ulpr-continuity
:::

Trong phần 1, một trong hai điểm là một số thực trong $A$. Trong phần 2, cả hai điểm chạy khắp ${}^*A$, và không nhất thiết có điểm nào của $A$ gần chúng vô hạn.

::: example ex:ulpr-one-over-x (Hàm $1/x$ trên $(0, 1)$)
Đặt $f(x) = 1/x$ trên $A = (0, 1)$. Nếu $a \in A$ là một số thực và $x \approx a$, thì $\operatorname{st}(x) = a \neq 0$ và $f(x) - f(a) = (a - x)/(ax)$ là vô cùng bé. Vậy $f$ liên tục tại mỗi điểm. Bây giờ lấy $x = \varepsilon$ và $y = \varepsilon + \varepsilon^2$ trong ${}^*A$. Hai điểm này gần nhau vô hạn, và
$$ \frac{1}{\varepsilon} - \frac{1}{\varepsilon + \varepsilon^2} = \frac{\varepsilon^2}{\varepsilon^2 (1 + \varepsilon)} = \frac{1}{1 + \varepsilon} , $$
số này có phần chuẩn $1$. Vậy $f$ không liên tục đều. Tại chỉ số có $\varepsilon = 0.1$, hai điểm là $0.1$ và $0.11$, và các giá trị $10$ và $9.09\dots$ của chúng hơn kém nhau $1/1.1$. Cả hai điểm đều gần $0$, là điểm không thuộc $A$.
:::

Nếu với mỗi điểm của ${}^*A$ có một điểm của $A$ gần điểm ấy vô hạn, thì hiện tượng này không thể xảy ra. Vậy ta được định lý Heine-Cantor, mà N1 chứng minh bằng các dãy con (@thm:heine-cantor).

::: corollary cor:ulpr-heine-cantor (Heine và Cantor)
Một hàm liên tục $f \colon [a, b] \to \mathbb{R}$ là liên tục đều.
:::

::: proof
Cho $x \approx y$ trong ${}^*[a, b]$. Theo nguyên lý chuyển, $a \leq x \leq b$, nên $x$ hữu hạn. Đặt $r = \operatorname{st}(x) = \operatorname{st}(y)$. Khi đó $a \leq r \leq b$ theo @prop:ulpr-standard-part. Vì $f$ liên tục tại $r$, ta được ${}^*f(x) \approx f(r) \approx {}^*f(y)$.
:::

::: lean cor:ulpr-heine-cantor
:::

::: check chk:ulpr-hyperreals
1. Tìm phần chuẩn của $(3 + \varepsilon)^2$ và của $\dfrac{2 + \varepsilon}{1 - \varepsilon}$.
2. Có số vô cùng bé dương nhỏ nhất không? Có số vô cùng bé dương lớn nhất không?
3. Câu nào sau đây của N1 về $\mathbb{R}$ sai trong ${}^*\mathbb{R}$: các số dương có căn bậc hai, hay các tập không rỗng bị chặn có cận trên nhỏ nhất? Vì sao nguyên lý chuyển không cho cả hai câu?
:::
