---
title: Định lý Mittag-Leffler
source: content/N5-complex-analysis/11-entire/04-ent-mittag-leffler.md
source_hash: "aefb4647"
translator: agent
reviewed_by: ""
---

Định lý Weierstrass quy định trước các không điểm. Câu hỏi tương tự cho cực điểm đòi một hàm phân hình với các cực điểm cho trước và các phần chính cho trước. Câu trả lời có cùng dạng: một tổng các phần chính, mỗi phần chính được hiệu chỉnh bởi một đa thức để chuỗi hội tụ.

## Các phần chính cho trước

Một [[principal-part|phần chính]] tại một điểm $b$ là một tổng hữu hạn $\sum_{k=1}^{m} c_k (z - b)^{-k}$, một đa thức không có hạng tử tự do theo $\frac{1}{z - b}$.

::: theorem thm:ent-mittag-leffler (Định lý Mittag-Leffler) {lean="none: the theorem of Mittag-Leffler for meromorphic functions is not in Mathlib; the proof is long"}
Cho $b_1, b_2, \dots$ là các điểm phân biệt với $|b_n| \to \infty$, và cho $h_n(z)$ là một phần chính tại $b_n$ với mỗi $n$. Khi đó có các đa thức $q_n$ sao cho
$$ f(z) = \sum_{n=1}^{\infty} \big( h_n(z) - q_n(z) \big) $$ {#eq:ent-mittag-leffler}
hội tụ đều địa phương trên $\mathbb{C}$ bỏ đi các điểm $b_n$. Hàm $f$ phân hình trên $\mathbb{C}$, các cực điểm của nó là các điểm $b_n$, và phần chính của nó tại $b_n$ là $h_n$. Mọi hàm phân hình trên $\mathbb{C}$ có các cực điểm và các phần chính này đều có dạng $f + \varphi$ với $\varphi$ là hàm nguyên.
:::

::: proof
Nếu một $b_n$ nào đó bằng $0$, đặt $q_n = 0$ cho nó. Với $b_n \ne 0$, hàm $h_n$ chỉnh hình trên đĩa $D(0, |b_n|)$, nên chuỗi Taylor của nó tại $0$ hội tụ đều trên đĩa nhỏ hơn $|z| \le |b_n|/2$ (@thm:cif-analytic). Cho $q_n$ là một tổng riêng phần của chuỗi này với
$$ |h_n(z) - q_n(z)| \le 2^{-n} \qquad \text{với } |z| \le |b_n|/2 . $$
Cố định $r > 0$. Chỉ có hữu hạn $n$ với $|b_n| < 2r$. Với các $n$ còn lại, các số hạng của @eq:ent-mittag-leffler chỉnh hình trên $D(0, 2r)$ và bị chặn bởi $2^{-n}$ trên $|z| \le r$. Theo tiêu chuẩn M, tổng của chúng hội tụ đều trên $|z| \le r$, và theo @thm:cif-weierstrass nó chỉnh hình trên $D(0, r)$. Hữu hạn số hạng với $|b_n| < 2r$ là phân hình, và $h_n - q_n$ có phần chính $h_n$ tại $b_n$ và không có cực điểm nào khác. Vậy trên $D(0, r)$ hàm $f$ phân hình với các cực điểm và các phần chính đã cho. Vì $r$ tùy ý, điều này đúng trên $\mathbb{C}$.

Nếu $F$ là một hàm thứ hai như vậy, thì $F - f$ có phần chính $0$ tại mỗi $b_n$. Vậy các kỳ dị của nó khử được, và nó thác triển thành một hàm nguyên $\varphi$.
:::

**Định lý Mittag-Leffler** là phiên bản cộng tính song sinh của định lý Weierstrass. Các đa thức $q_n$ đóng vai trò của các hàm mũ trong các nhân tử sơ cấp. Nếu $\sum_n \sup_{|z| \le r} |h_n(z)| < \infty$ với mỗi $r$, thì không cần hiệu chỉnh, và $q_n = 0$ dùng được.

@fig:ent-mittag-leffler cho thấy trường hợp đơn giản nhất cần hiệu chỉnh: một cực điểm đơn với thặng dư $1$ tại mỗi số nguyên dương. Tổng $\sum_{n \ge 1} \frac{1}{z - n}$ phân kỳ tại mọi $z$, vì các số hạng của nó gần bằng $-\frac{1}{n}$. Số hạng Taylor đầu tiên của $\frac{1}{z - n}$ tại $0$ là hằng số $-\frac{1}{n}$, và với $q_n = -\frac{1}{n}$ các số hạng trở thành
$$ \frac{1}{z - n} + \frac{1}{n} = \frac{z}{n (z - n)} , $$
và chúng không vượt quá $\frac{2r}{n^2}$ trên $|z| \le r$ với $n \ge 2r$.

::: figure fig:ent-mittag-leffler {fig=n5-ent-mittag-leffler width=0.84 panels=2}
(a) Hàm $f(x) = \sum_{n \ge 1} \big( \frac{1}{x - n} + \frac{1}{n} \big)$ với $-1 < x < 4.6$, cùng các cực điểm tại $1$, $2$, $3$ và $4$ (các đường nét đứt) và $f(0) = 0$. (b) Các tổng riêng phần tại $x = 0.3$ với $N = 1, \dots, 40$ số hạng, không có các số hạng $\frac{1}{n}$ (chấm rỗng) và có chúng (chấm đặc). Dãy thứ nhất giảm như $-\log N$, dãy thứ hai ổn định tại $f(0.3) = -0.643$.
:::

## Hai chuỗi

Hàm côtang của @eq:ent-cotangent có dạng này, với các cực điểm tại mọi số nguyên và các phần chính $\frac{1}{z - n}$:
$$ \pi \cot \pi z = \frac{1}{z} + \sum_{n \ne 0} \Big( \frac{1}{z - n} + \frac{1}{n} \Big) . $$
Ghép $n$ với $-n$ thì các hiệu chỉnh triệt tiêu, và ta lại được @eq:ent-cotangent. Các bình phương không cần hiệu chỉnh.

::: example ex:ent-sine-squares (Nghịch đảo của bình phương hàm sin)
Với $z \in \mathbb{C} \setminus \mathbb{Z}$,
$$ \frac{\pi^2}{\sin^2 \pi z} = \sum_{n \in \mathbb{Z}} \frac{1}{(z - n)^2} . $$ {#eq:ent-sine-squares}
Chứng minh của @prop:ent-cotangent đã lấy điều này từ Chương 6. Đây là một chứng minh thứ hai, bằng phương pháp nhận diện hầu hết các chuỗi loại này. Cho $g$ là vế trái trừ vế phải. Vế phải hội tụ đều địa phương ngoài $\mathbb{Z}$, khi so sánh với $\sum 1/n^2$.

Thứ nhất, $g$ là hàm nguyên. Cả hai vế đều có chu kỳ $1$. Tại $0$, chuỗi @eq:res-cot-series cho $\pi \cot \pi z = \frac{1}{z} - \frac{\pi^2}{3} z + \cdots$. Vì đạo hàm của $\pi \cot \pi z$ là $-\pi^2/\sin^2 \pi z$, vế trái bằng $\frac{1}{z^2} + \frac{\pi^2}{3} + \cdots$, với phần chính $\frac{1}{z^2}$. Vế phải có cùng phần chính. Nhờ tính tuần hoàn, điều tương tự đúng tại mỗi số nguyên, nên mọi kỳ dị của $g$ đều khử được.

Thứ hai, $g$ bị chặn. Cho $z = x + iy$ với $0 \le x \le 1$. Khi đó $|\sin \pi z|^2 = \sin^2 \pi x + \sinh^2 \pi y$, nên vế trái dần tới $0$ khi $|y| \to \infty$. Với $n \ne 0$, số hạng có chỉ số $n$ ở vế phải không vượt quá $\frac{1}{(|n| - 1)^2 + y^2}$, và với $n = 0$ nó không vượt quá $\frac{1}{y^2}$. Vậy vế phải cũng dần tới $0$. Do đó $g$ bị chặn trên dải $0 \le x \le 1$ với $|y| \ge 1$, và trên phần compact với $|y| \le 1$ nhờ tính liên tục. Nhờ tính tuần hoàn, $g$ bị chặn trên $\mathbb{C}$.

Theo [[liouville-theorem|định lý Liouville]], $g$ là hằng, và giới hạn khi $y \to \infty$ cho thấy hằng số đó bằng $0$.
:::

## Thương của các hàm nguyên

Một hàm phân hình trên $\mathbb{C}$ có thể có vô hạn cực điểm, như $\pi \cot \pi z$. Nó vẫn là thương của hai hàm nguyên.

::: theorem thm:ent-quotient (Hàm phân hình là thương) {lean="none: rests on thm:ent-weierstrass"}
Cho $f$ phân hình trên $\mathbb{C}$. Khi đó $f = g/h$ với $g$ và $h$ là các hàm nguyên, và có thể chọn $h$ có các không điểm đúng tại các cực điểm của $f$, với cùng cấp.
:::

::: proof
Các cực điểm của $f$ không có điểm giới hạn trong $\mathbb{C}$, nên trong mỗi đĩa chỉ có hữu hạn cực điểm, và ta có thể liệt kê chúng thành $b_n$ với $|b_n| \to \infty$. Theo @thm:ent-weierstrass có một hàm nguyên $h$ có các không điểm là các $b_n$, với cấp bằng cấp của các cực điểm. Khi đó $g = fh$ chỉnh hình ngoài các $b_n$. Tại $b_n$, cực điểm cấp $k$ của $f$ gặp không điểm cấp $k$ của $h$, nên kỳ dị của $g$ khử được. Vậy $g$ là hàm nguyên và $f = g/h$.
:::

Điều tương tự đúng trên mọi miền, với các hàm chỉnh hình trên miền đó thay cho các hàm nguyên (@exr:ent-quotient-region). Với $f = \pi \cot \pi z$ ta có thể lấy $h = \sin \pi z$ và $g = \pi \cos \pi z$.

::: check chk:ent-mittag-leffler
1. Cho một hàm phân hình trên $\mathbb{C}$ có một cực điểm kép với phần chính $\frac{1}{(z - n)^2}$ tại mỗi số nguyên $n \ge 1$, và không có cực điểm nào khác.
2. Tại sao các số hạng $\frac{1}{z - n}$ với $n \ge 1$ cần hiệu chỉnh, còn các số hạng $\frac{1}{(z - n)^2}$ thì không?
3. Viết $\tan z$ dưới dạng thương của các hàm nguyên, và liệt kê các cực điểm của nó.
:::
