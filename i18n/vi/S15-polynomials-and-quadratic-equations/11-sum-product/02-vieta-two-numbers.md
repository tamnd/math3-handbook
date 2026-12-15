---
title: "Tìm hai số biết tổng và tích"
source: content/S15-polynomials-and-quadratic-equations/11-sum-product/02-vieta-two-numbers.md
source_hash: "030b627c"
translator: agent
reviewed_by: ""
---

Hệ thức Vi-ét đi từ một phương trình tới tổng và tích các nghiệm của nó. Trong mục này ta đi ngược lại: từ một tổng và một tích tới các số. Điều này trả lời các câu hỏi ở phần mở đầu chương.

## Mệnh đề đảo

::: proposition prop:vieta-converse (Các số có tổng và tích cho trước)
Cho $S$ và $P$ là các số.

1. Nếu hai số $u$ và $v$ thỏa mãn $u + v = S$ và $uv = P$, thì $u$ và $v$ là các nghiệm của phương trình
$$ t^2 - St + P = 0. $$
2. Hai số như vậy tồn tại khi và chỉ khi $S^2 \ge 4P$. Khi đó chúng là
$$ \frac{S + \sqrt{S^2 - 4P}}{2} \quad \text{và} \quad \frac{S - \sqrt{S^2 - 4P}}{2}, $$
theo một thứ tự nào đó.
:::

::: proof
1. Với mọi $t$,
$$ (t - u)(t - v) = t^2 - (u + v)t + uv = t^2 - St + P. $$
Vậy $t^2 - St + P = 0$ khi và chỉ khi $(t - u)(t - v) = 0$, tức là khi $t = u$ hoặc $t = v$.

2. Phương trình $t^2 - St + P = 0$ có biệt thức $S^2 - 4P$. Giả sử $S^2 < 4P$. Khi đó phương trình không có nghiệm, nên theo phần 1 không có hai số $u$ và $v$ như vậy. Giả sử $S^2 \ge 4P$. Gọi $u$ và $v$ là hai nghiệm cho bởi công thức nghiệm; chúng là hai số ở trên. Theo @thm:vieta-formulas, $u + v = -\frac{-S}{1} = S$ và $uv = \frac{P}{1} = P$. Theo phần 1, mọi cặp khác có tổng và tích này cũng là một cặp nghiệm, nên nó là cùng cặp đó theo một thứ tự nào đó.
:::

Công thức của mệnh đề là phương pháp Babylon ở phần mở đầu chương. Hãy viết nó dưới dạng
$$ \frac{S}{2} + \sqrt{\left(\frac{S}{2}\right)^2 - P} \quad \text{và} \quad \frac{S}{2} - \sqrt{\left(\frac{S}{2}\right)^2 - P}. $$
Lấy một nửa của tổng, bình phương nó, trừ đi tích, rồi khai căn. Hai số là nửa tổng cộng và trừ căn này.

::: example ex:vieta-two-numbers
(a) Tổng 10, tích 21. Phương trình $t^2 - 10t + 21 = 0$ có các nghiệm $5 \pm \sqrt{25 - 21} = 5 \pm 2$. Hai số là 7 và 3.

(b) Tổng 10, tích 20. Các nghiệm là $5 \pm \sqrt{25 - 20} = 5 \pm \sqrt5$. Hai số là $5 + \sqrt5$ và $5 - \sqrt5$. Chúng không phải là số nguyên, nên không cách thử nào tìm ra chúng.

(c) Tổng 10, tích 26. Ở đây $S^2 = 100 < 104 = 4P$, nên không có hai số thực nào có tổng này và tích này.
:::

Phần (c) phù hợp với Chương 10. Hai số có tổng bằng 10 có tích không lớn hơn 25 (@prop:mm-square-largest). @fig:vieta-rectangles cho thấy các hình chữ nhật có nửa chu vi bằng 10: diện tích của chúng tăng khi hình dạng gần với hình vuông hơn, và không diện tích nào vượt quá 25.

::: figure fig:vieta-rectangles {fig=s15-vieta-rectangles width=1}
Các hình chữ nhật có nửa chu vi bằng 10 (tổng các cạnh). Các diện tích là 9, 16, 21, 24 và 25. Hình vuông có diện tích lớn nhất, nên không hình chữ nhật nào loại này có diện tích 26.
:::

## Mặt phẳng của tổng và tích

Mỗi cặp $(S, P)$ là một điểm của một mặt phẳng. Theo @prop:vieta-converse, cặp này đến từ hai số thực khi và chỉ khi $P \le \frac{S^2}{4}$, tức là khi điểm nằm trên hoặc nằm dưới parabol $P = \frac{S^2}{4}$ (@fig:vieta-sp-plane). Trên parabol hai số bằng nhau, $u = v = \frac{S}{2}$.

::: figure fig:vieta-sp-plane {fig=s15-vieta-sp-plane width=0.8}
Mặt phẳng của các tổng $S$ và các tích $P$. Các cặp nằm trên hoặc nằm dưới parabol $P = \frac{S^2}{4}$ đến từ hai số thực. Điểm $(10, 21)$ đến từ 3 và 7, và điểm $(10, 25)$ đến từ 5 và 5. Điểm $(4, 8)$ nằm phía trên parabol: không có số thực nào có tổng bằng 4 và tích bằng 8.
:::

## Nhẩm nghiệm

Với một phương trình $x^2 + px + q = 0$, @prop:vieta-converse nói rằng: các nghiệm là hai số có tổng $-p$ và tích $q$. Khi các nghiệm là những số nguyên nhỏ, bạn thường có thể tìm chúng mà không cần viết.

::: example ex:vieta-mental
(a) $x^2 - 9x + 20 = 0$. Ta cần hai số có tổng 9 và tích 20. Đó là 4 và 5.

(b) $x^2 + 2x - 35 = 0$. Ta cần tổng $-2$ và tích $-35$. Tích âm, nên hai số khác dấu: $5$ và $-7$.

(c) $x^2 - 15x + 26 = 0$. Tổng là 15 và tích là 26: hai số 2 và 13.
:::

Đây là quy tắc tổng và tích của Chương 5, được đọc như một phát biểu về các nghiệm.

::: pitfall pit:vieta-sign-sum (Dấu của tổng)
Phương trình có các nghiệm $u$ và $v$ là $t^2 - (u + v)t + uv = 0$, với dấu trừ trước tổng. Với các nghiệm $2$ và $5$ nó là $t^2 - 7t + 10 = 0$, không phải $t^2 + 7t + 10 = 0$. Phương trình thứ hai có các nghiệm $-2$ và $-5$.
:::

## Một phương trình có các nghiệm cho trước

@prop:vieta-converse cũng lập được một phương trình có các nghiệm cho trước. Tính tổng $S$ và tích $P$, rồi viết $t^2 - St + P = 0$. Nhân với một số để khử mẫu nếu bạn muốn các hệ số nguyên.

::: example ex:vieta-given-roots
(a) Các nghiệm $2 + \sqrt3$ và $2 - \sqrt3$. Tổng là 4, và tích là $4 - 3 = 1$. Phương trình là $x^2 - 4x + 1 = 0$.

(b) Các nghiệm $\frac23$ và $-1$. Tổng là $-\frac13$ và tích là $-\frac23$. Phương trình $x^2 + \frac13 x - \frac23 = 0$, nhân với 3, là $3x^2 + x - 2 = 0$.
:::

## Hiệu và tích

Bài toán Babylon trong @exr:vieta-babylon cho hiệu của hai số, không phải tổng của chúng. Một hình chữ nhật có diện tích 60, và chiều dài của nó lớn hơn chiều rộng 7. @fig:vieta-babylon cho thấy phương pháp của người thư lại bằng diện tích.

::: example ex:vieta-difference
Tìm chiều dài $l$ và chiều rộng $w$ với $l - w = 7$ và $lw = 60$.

Các số $l$ và $-w$ có tổng $l - w = 7$ và tích $-lw = -60$. Theo @prop:vieta-converse chúng là các nghiệm của $t^2 - 7t - 60 = 0$. Biệt thức là $49 + 240 = 289 = 17^2$, nên các nghiệm là $\frac{7 \pm 17}{2}$, tức là $12$ và $-5$. Chiều dài là $l = 12$ và chiều rộng là $w = 5$.
:::

::: figure fig:vieta-babylon {fig=s15-vieta-babylon width=1}
(a) Một hình chữ nhật có chiều rộng $w$ và chiều dài $w + 7$. Cắt dải thừa có bề rộng 7 thành hai nửa có bề rộng 3.5. (b) Chuyển một nửa lên phía trên. Hình nhận được là một hình vuông cạnh $w + 3.5$ thiếu một góc vuông cạnh 3.5. Vậy $(w + 3.5)^2 = 60 + 12.25 = 72.25$, và $w + 3.5 = 8.5$.
:::

::: check chk:vieta-two-numbers
1. Tìm hai số có (a) tổng 11 và tích 30 (b) tổng $-3$ và tích $-10$ (c) tổng 6 và tích 10.
2. Nhẩm nghiệm: (a) $x^2 - 7x + 12 = 0$ (b) $x^2 + x - 20 = 0$ (c) $x^2 + 9x + 14 = 0$.
3. Viết một phương trình có hệ số nguyên và các nghiệm $\frac12$ và $-\frac13$.
4. Một hình chữ nhật có chu vi 26 và diện tích 40. Tìm các cạnh của nó.
:::
