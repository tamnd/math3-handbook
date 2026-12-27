---
title: "Phương pháp Borel"
source: content/N23-special-functions-asymptotics-approximation/03-summability/05-smby-borel.md
source_hash: "05829bc9"
translator: agent
reviewed_by: ""
---

## Hai dạng của định nghĩa

Công thức $n! = \int_0^\infty e^{-t} t^n \, dt$ cho $a_n = \int_0^\infty e^{-t} \frac{a_n t^n}{n!} \, dt$. Nếu ta đổi được thứ tự của tổng và tích phân thì tổng của chuỗi sẽ là $\int_0^\infty e^{-t} \sum \frac{a_n t^n}{n!} \, dt$. Đối với một chuỗi phân kỳ, việc đổi thứ tự này là sai. Nhưng tích phân mới vẫn có thể hội tụ, vì phép chia cho $n!$ làm các số hạng nhỏ đi. Borel đã dùng con số này làm định nghĩa của một tổng.

::: definition def:smby-borel (Tổng Borel) {lean="none: Mathlib không có phép lấy tổng Borel"}
Cho $\sum a_n$ là một chuỗi sao cho
$$ a(t) = \sum_{n=0}^{\infty} \frac{a_n t^n}{n!} $$
hội tụ với mọi $t \ge 0$. Chuỗi này *khả tổng Borel* nếu giới hạn
$$ s = \lim_{T \to \infty} \int_0^T e^{-t} a(t) \, dt $$ {#eq:smby-borel}
tồn tại. Số $s$ là **tổng Borel** của chuỗi.
:::

Một chuỗi lũy thừa hội tụ với mọi $t \ge 0$ thì hội tụ với mọi $t$ phức, nên $a(t)$ là một hàm nguyên.

Có một dạng thứ hai dùng các tổng riêng. Đặt $S(t) = \sum_{n \ge 0} \frac{s_n t^n}{n!}$. Chuỗi này hội tụ với mọi $t$ nếu $a(t)$ hội tụ với mọi $t$. Thật vậy, khi đó với mỗi $R > 1$ có một $C_R$ thỏa mãn $\frac{|a_n|}{n!} \le C_R R^{-n}$, và
$$ \frac{|s_n|}{n!} \le \sum_{j=0}^{n} \frac{j!}{n!} \, C_R R^{-j} \le C_R R^{-n} \sum_{j=0}^{n} \frac{R^{n-j}}{(n - j)!} \le C_R e^R R^{-n} , $$
vì $\frac{j!}{n!} \le \frac{1}{(n - j)!}$. *Dạng mũ* của phương pháp Borel gán cho $\sum a_n$ tổng $s$ nếu $e^{-t} S(t) \to s$ khi $t \to \infty$. Đây là một trung bình của các tổng riêng. Các trọng số $e^{-t} \frac{t^n}{n!}$ là các trọng số của phân phối Poisson, và phần lớn trọng số nằm gần $n = t$.

Hai dạng này liên hệ với nhau thế nào? Hệ số của $\frac{t^n}{n!}$ trong $S' - S$ là $s_{n+1} - s_n = a_{n+1}$, và đây cũng là hệ số trong $a'$. Vậy
$$ \frac{d}{dt} \big( e^{-t} S(t) \big) = e^{-t} \big( S'(t) - S(t) \big) = e^{-t} a'(t) . $$ {#eq:smby-borel-derivative}
Ta lấy tích phân từ 0 đến $T$, và tính vế phải bằng tích phân từng phần. Vì $s_0 = a_0$, ta được
$$ e^{-T} S(T) = e^{-T} a(T) + \int_0^T e^{-t} a(t) \, dt . $$ {#eq:smby-borel-forms}
Vậy hai dạng khác nhau một lượng $e^{-T} a(T)$. Ký hiệu tích phân này là $I(T)$. Khi đó $I'(T) = e^{-T} a(T)$, và dạng mũ xét hàm $E = I + I'$.

- Nếu $E(T) \to s$ thì $I(T) \to s$. Để thấy điều này, ta giải phương trình $I + I' = E$ với $I(0) = 0$. Nghiệm là $I(T) = e^{-T} \int_0^T e^t E(t) \, dt$. Các trọng số $e^{t - T}$ đều dương, tích phân của chúng là $1 - e^{-T} \to 1$, và trọng số của mỗi khoảng cố định $[0, T_0]$ tiến tới 0. Vậy $I(T)$ có cùng giới hạn.
- Chiều ngược lại sai. Với hàm nguyên $a(t) = e^t \sin(e^t)$, tích phân $I(T) = \int_0^T \sin(e^t) \, dt = \int_1^{e^T} \frac{\sin u}{u} \, du$ hội tụ khi $T \to \infty$. Nhưng $e^{-T} a(T) = \sin(e^T)$ không có giới hạn, nên $E$ cũng không có giới hạn.

Vậy dạng tích phân lấy được tổng của nhiều chuỗi hơn, và không bao giờ mâu thuẫn với dạng mũ. Ở đây, cụm từ “khả tổng Borel” luôn chỉ dạng tích phân.

::: theorem thm:smby-borel-regular (Phương pháp Borel là chính quy) {lean="none: Mathlib không có phép lấy tổng Borel"}
Cho $\sum a_n$ hội tụ với tổng $s$. Khi đó $a(t)$ hội tụ với mọi $t$, $e^{-T} S(T) \to s$ khi $T \to \infty$, và chuỗi khả tổng Borel với tổng $s$.
:::

::: proof
Các số hạng $a_n$ bị chặn, nên $a(t)$ hội tụ với mọi $t$. Cho $T_m \to \infty$ là một dãy số dương. Ma trận $a_{mn} = e^{-T_m} \frac{T_m^n}{n!}$ có các phần tử dương và các tổng hàng bằng 1. Với $n$ cố định, các phần tử tiến tới 0 khi $m \to \infty$. Theo @thm:smby-silverman-toeplitz, ma trận này chính quy, nên $e^{-T_m} S(T_m) \to s$. Điều này đúng với mỗi dãy $(T_m)$, do đó $E(T) = e^{-T} S(T) \to s$ khi $T \to \infty$. Theo điểm thứ nhất ở trên, $I(T) \to s$.
:::

::: remark rem:smby-borel-shift (Dạng tích phân không ổn định)
Theo @eq:smby-borel-derivative, $e^{-T} S(T) - a_0 = \int_0^T e^{-t} a'(t) \, dt$, và hàm $a'(t) = \sum a_{n+1} \frac{t^n}{n!}$ ứng với chuỗi $a_1 + a_2 + \cdots$. Vậy $\sum a_n$ có tổng $s$ theo dạng mũ khi và chỉ khi chuỗi bỏ đi số hạng đầu tiên có tổng Borel $s - a_0$. Do đó ta luôn được phép đặt thêm một số hạng mới vào trước một chuỗi khả tổng Borel. Nhưng không phải lúc nào ta cũng được phép bỏ số hạng đầu tiên: chuỗi của $e^t \sin(e^t)$ sẽ mất tổng Borel nếu ta làm như vậy.
:::

## Chuỗi hình học

::: proposition prop:smby-borel-geometric (Tổng Borel của chuỗi hình học) {lean="none: Mathlib không có phép lấy tổng Borel"}
Cho $z \in \mathbb{C}$. Chuỗi $\sum_{n \ge 0} z^n$ khả tổng Borel khi và chỉ khi $\operatorname{Re} z < 1$, và khi đó tổng Borel của nó là $\frac{1}{1 - z}$. Dạng mũ lấy được tổng của chuỗi này với đúng những $z$ đó.
:::

::: proof
Ở đây $a(t) = \sum \frac{(zt)^n}{n!} = e^{zt}$. Với $z = 1$, tích phân là $I(T) = T$, không có giới hạn. Với $z \ne 1$
$$ I(T) = \int_0^T e^{(z - 1) t} \, dt = \frac{1 - e^{(z - 1) T}}{1 - z} . $$
Nếu $\operatorname{Re} z < 1$ thì $e^{(z-1)T} \to 0$, và giới hạn là $\frac{1}{1 - z}$. Nếu $\operatorname{Re} z > 1$ thì $|e^{(z-1)T}| \to \infty$. Nếu $\operatorname{Re} z = 1$ và $z \ne 1$ thì $e^{(z-1)T}$ chạy quanh đường tròn đơn vị với tốc độ không đổi $|z - 1| > 0$, và không có giới hạn.

Theo @eq:smby-borel-forms, dạng mũ có $E(T) = I(T) + e^{(z-1)T}$. Với $\operatorname{Re} z < 1$, hàm này có cùng giới hạn. Nếu $E$ có giới hạn thì $I$ cũng có giới hạn, nên không thể có $z$ nào khác.
:::

Chuỗi $1 + z + z^2 + \cdots$ chỉ hội tụ với $|z| < 1$, và phương pháp Abel lấy được tổng của chuỗi này với $|z| \le 1$, $z \ne 1$. Phương pháp Borel lấy được tổng của nó trong một nửa mặt phẳng. Trong nửa mặt phẳng này, tổng luôn là giá trị của thác triển chỉnh hình $\frac{1}{1 - z}$. @fig:smby-regions cho thấy tập này cùng với đĩa của một phương pháp Euler trong @sec:smby-euler.

::: figure fig:smby-regions {fig=n23-smby-regions width=0.78}
Những nơi mà các phương pháp lấy được tổng của chuỗi hình học $\sum z^n$. Sự hội tụ thông thường: đĩa mở $|z| < 1$ (đậm). Các trung bình $(E, 2)$ của @sec:smby-euler: đĩa mở $|z + 2| < 3$ (nhạt). Phương pháp Borel: nửa mặt phẳng $\operatorname{Re} z < 1$ ở bên trái đường thẳng đứng. Cả ba tập đều có điểm $z = 1$, cực điểm của tổng, trên biên.
:::

::: example ex:smby-borel-powers (Chuỗi 1 - 2 + 4 - 8 + ...)
Với $z = -2$, tổng Borel là $\frac13$, giá trị duy nhất mà một quy tắc tuyến tính và ổn định có thể cho. Tích phân tính đến $T$ là $\frac13 (1 - e^{-3T})$. Tại $T = 2$, tích phân đã là $0.33251$, và tại $T = 5$, sai số là $1.0 \cdot 10^{-7}$. Phương pháp Abel không lấy được tổng của chuỗi này, vì $\sum (-2)^n x^n$ phân kỳ với $x > \frac12$.
:::

## Một chuỗi tăng như các giai thừa

Phương pháp này cho kết quả gì đối với $1 - x + 2! \, x^2 - 3! \, x^3 + \cdots$ với $x > 0$? Chuỗi này phân kỳ với mọi $x$ như vậy. Ở đây
$$ a(t) = \sum_{n=0}^{\infty} (-1)^n (xt)^n = \frac{1}{1 + xt} \qquad \text{chỉ với } 0 \le t < \frac1x . $$
Với $t \ge \frac1x$, chuỗi $a(t)$ phân kỳ. Vậy $\sum (-1)^n n! \, x^n$ *không* khả tổng Borel theo @def:smby-borel. Nhưng hàm $\frac{1}{1 + xt}$ chỉnh hình trong một lân cận của cả nửa đường thẳng $[0, \infty)$, và là thác triển duy nhất của $a(t)$. Nếu dùng hàm này, ta được số
$$ S(x) = \int_0^\infty \frac{e^{-t}}{1 + xt} \, dt . $$ {#eq:smby-factorial}
Chẳng hạn $S(1) = 0.5963473623$, con số mà Euler đã gắn cho $1 - 1 + 2 - 6 + 24 - \cdots$. Đây là phương pháp Borel theo nghĩa rộng hơn, với một thác triển của $a(t)$ dọc theo nửa trục dương. Chương 5 nghiên cứu phương pháp này. Trong chương đó, $S(x)$ là ví dụ đầu tiên về một hàm có chuỗi tiệm cận phân kỳ, và phương pháp rộng hơn tìm lại được hàm từ chuỗi của nó.

::: pitfall pit:smby-borel-continuation (Hãy nói rõ bạn dùng phương pháp nào)
Nhiều tài liệu cũng gọi phương pháp rộng hơn này là “phép lấy tổng Borel”. Đối với $\sum (-1)^n n! \, x^n$, câu trả lời cho câu hỏi “chuỗi có khả tổng Borel không?” phụ thuộc vào lựa chọn này. Theo @def:smby-borel, câu trả lời là “không”.
:::

::: check chk:smby-borel
1. Tìm tổng Borel của $\sum_{n \ge 0} (-1)^n (n + 1)$ từ $a(t)$, và so sánh với tổng Abel.
2. Chuỗi $\sum_{n \ge 0} i^n$ có khả tổng Borel không? Chuỗi $\sum_{n \ge 0} (1 + i)^n$ có khả tổng Borel không?
3. Với $a(t) = e^t \sin(e^t)$, tính $e^{-T} S(T)$ sai khác một số hạng có giới hạn, và nói vì sao dạng mũ không cho tổng nào.
:::
