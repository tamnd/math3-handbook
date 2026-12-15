---
title: "Phương trình $x^2 = c$"
source: content/S15-polynomials-and-quadratic-equations/02-square-roots/05-surd-equations.md
source_hash: "c2c783c5"
translator: agent
reviewed_by: ""
---

Một viên gạch hình vuông có diện tích 20 cm². Cạnh $s$ của nó thỏa mãn $s^2 = 20$, nên $s = \sqrt{20} = 2\sqrt{5} \approx 4.47$ cm. Bây giờ hãy bỏ viên gạch đi và đặt một câu hỏi chỉ về các số: những số $x$ nào thỏa mãn $x^2 = 20$? Số $2\sqrt{5}$ thỏa mãn, và số $-2\sqrt{5}$ cũng vậy, vì $\left(-2\sqrt{5}\right)^2 = 4 \cdot 5 = 20$. Còn số nào khác nữa không?

## Hai nghiệm, một nghiệm hay vô nghiệm

::: proposition prop:surd-square-equation (Phương trình $x^2 = c$)
Cho $c$ là một số.

1. Nếu $c > 0$, phương trình $x^2 = c$ có đúng hai nghiệm, $x = \sqrt{c}$ và $x = -\sqrt{c}$.
2. Nếu $c = 0$, nó có đúng một nghiệm, $x = 0$.
3. Nếu $c < 0$, nó vô nghiệm.
:::

::: proof
Trường hợp 3. Bình phương của mọi số đều bằng 0 hay là số dương (Chương 1), nên nó không bao giờ bằng một số âm $c$.

Trường hợp 1. Trước hết, cả hai số đều là nghiệm: $\left(\sqrt{c}\right)^2 = c$, và $\left(-\sqrt{c}\right)^2 = \left(\sqrt{c}\right)^2 = c$ theo quy tắc dấu cho lũy thừa bậc chẵn. Chúng khác nhau, vì $\sqrt{c} > 0$. Tiếp theo, cho $x$ là một nghiệm bất kỳ. Khi đó $|x| \ge 0$ và $|x|^2 = x^2 = c$. Theo @lem:surd-unique, $|x| = \sqrt{c}$. Vậy $x = \sqrt{c}$ hay $x = -\sqrt{c}$, và không có nghiệm nào khác.

Trường hợp 2. Số 0 là một nghiệm. Nếu $x^2 = 0$ thì $|x|^2 = 0$, nên $|x| = \sqrt{0} = 0$ theo @lem:surd-unique, và $x = 0$.
:::

Hai nghiệm trong trường hợp 1 chỉ khác nhau về dấu. Ta viết chúng gộp lại là $x = \pm\sqrt{c}$, đọc là “cộng trừ căn $c$”. Dấu $\pm$ là một cách viết ngắn gọn hai số, một số với $+$ và một số với $-$.

@fig:surd-parabola cho thấy ba trường hợp. Các nghiệm của $x^2 = c$ là hoành độ của các điểm mà đồ thị của $y = x^2$ gặp đường nằm ngang $y = c$.

::: figure fig:surd-parabola {fig=s15-surd-parabola width=0.8}
Đồ thị của $y = x^2$ và ba đường nằm ngang. Đường $y = 5$ gặp đồ thị tại hai điểm có $x = \pm\sqrt{5} \approx \pm 2.24$. Đường $y = 0$ chạm đồ thị tại một điểm có $x = 0$. Đường $y = -2$ không gặp đồ thị.
:::

::: example ex:surd-square-equation
Giải các phương trình.

(a) $x^2 = 49$. Ở đây $c = 49 > 0$, nên $x = \pm 7$.

(b) $x^2 = 12$. Vậy $x = \pm\sqrt{12} = \pm 2\sqrt{3}$.

(c) $3x^2 = 15$. Chia cả hai vế cho 3: $x^2 = 5$, nên $x = \pm\sqrt{5}$.

(d) $x^2 + 9 = 0$. Khi đó $x^2 = -9$, phương trình này vô nghiệm.

(e) $4x^2 - 1 = 0$. Khi đó $x^2 = \frac{1}{4}$, nên $x = \pm\frac{1}{2}$.
:::

::: pitfall pit:surd-plus-minus ($\sqrt{9} = \pm 3$ có đúng không?)
Không. Số $\sqrt{9}$ là một số, 3, vì một căn bậc hai không bao giờ âm. Phương trình $x^2 = 9$ có hai nghiệm, $x = 3$ và $x = -3$. Dấu $\pm$ đến từ phương trình, không phải từ căn. Hãy viết $x = \pm\sqrt{9} = \pm 3$, đừng viết $\sqrt{9} = \pm 3$.
:::

::: pitfall pit:surd-lose-root ($x = \sqrt{c}$ có phải là toàn bộ đáp số không?)
Không. Phương trình $x^2 = 16$ còn có nghiệm $x = -4$. Khi bạn lấy căn của cả hai vế của $x^2 = c$, bạn được $|x| = \sqrt{c}$, không phải $x = \sqrt{c}$, theo @prop:surd-sqrt-square. Chỉ khi ta biết $x \ge 0$, như với cạnh của một hình vuông, ta mới bỏ nghiệm âm.
:::

## Bình phương của một số đã dịch chuyển

Cùng phương pháp đó giải được $(x - h)^2 = c$. Ta coi $x - h$ là một số chưa biết $u$.

::: example ex:surd-shifted
Giải $(x - 3)^2 = 5$.

Đặt $u = x - 3$. Khi đó $u^2 = 5$, nên $u = \pm\sqrt{5}$ theo @prop:surd-square-equation. Vậy $x - 3 = \sqrt{5}$ hay $x - 3 = -\sqrt{5}$. Do đó $x = 3 + \sqrt{5}$ hay $x = 3 - \sqrt{5}$, ta viết là $x = 3 \pm \sqrt{5}$.

Kiểm tra với $x = 3 + \sqrt{5}$: $(x - 3)^2 = \left(\sqrt{5}\right)^2 = 5$. Việc kiểm tra với $3 - \sqrt{5}$ cũng như vậy.

Viết dưới dạng số thập phân, $x \approx 5.24$ hay $x \approx 0.76$. Hai nghiệm nằm cách 3 cùng một khoảng $\sqrt{5}$ về hai phía (@fig:surd-shifted).
:::

::: figure fig:surd-shifted {fig=s15-surd-shifted width=0.85}
Các nghiệm $3 - \sqrt{5}$ và $3 + \sqrt{5}$ của $(x - 3)^2 = 5$ trên trục số. Cả hai đều cách 3 một khoảng $\sqrt{5} \approx 2.24$, mỗi nghiệm ở một phía.
:::

::: example ex:surd-shifted-more
(a) $(x + 2)^2 = 18$. Khi đó $x + 2 = \pm\sqrt{18} = \pm 3\sqrt{2}$, nên $x = -2 \pm 3\sqrt{2}$.

(b) $(2x - 1)^2 = 9$. Khi đó $2x - 1 = \pm 3$. Vậy $2x = 4$ hay $2x = -2$, và $x = 2$ hay $x = -1$.

(c) $(x - 4)^2 + 7 = 0$. Khi đó $(x - 4)^2 = -7$, và phương trình vô nghiệm.

(d) $2(x + 1)^2 = 6$. Khi đó $(x + 1)^2 = 3$, nên $x = -1 \pm \sqrt{3}$.
:::

Thoạt nhìn, một số phương trình không có dạng $(x - h)^2 = c$. Phương trình $x^2 - 6x + 9 = 5$ là phương trình của @ex:surd-shifted ở một dạng khác, vì $x^2 - 6x + 9 = (x - 3)^2$. Chương 7 cho thấy mọi phương trình $x^2 + bx + c = 0$ đều có thể đưa về dạng $(x - h)^2 = k$ theo cách này. Đó là cách Chương 7 và Chương 8 giải mọi phương trình bậc hai.

## Các độ dài là căn thức

Các phương trình $x^2 = c$ xuất hiện trong hình học, ở đó nghiệm âm bị loại.

::: example ex:surd-diagonal
Một hình vuông có đường chéo dài 10 cm. Cạnh của nó dài bao nhiêu? Gọi cạnh là $s$ cm với $s > 0$. Theo định lý Pythagoras, $s^2 + s^2 = 10^2$, nên $2s^2 = 100$ và $s^2 = 50$. Do đó $s = \sqrt{50} = 5\sqrt{2} \approx 7.07$ cm. Nghiệm $-5\sqrt{2}$ của phương trình không phải là một độ dài.
:::

::: example ex:surd-triangle-height
Một tam giác đều có cạnh 6 cm. Đường cao của nó chia nó thành hai tam giác vuông có cạnh huyền 6 và một cạnh góc vuông 3. Với đường cao $h > 0$, ta được $h^2 + 3^2 = 6^2$, nên $h^2 = 27$ và $h = \sqrt{27} = 3\sqrt{3} \approx 5.20$ cm. Diện tích của tam giác là $\frac{1}{2} \cdot 6 \cdot 3\sqrt{3} = 9\sqrt{3} \approx 15.6$ cm².
:::

@fig:surd-line đặt một số căn thức của chương này lên trục số, với chữ số thập phân đầu tiên của chúng.

::: figure fig:surd-line {fig=s15-surd-line width=1}
Các căn thức trên trục số: $\sqrt{2} \approx 1.41$, $\sqrt{3} \approx 1.73$, $\sqrt{5} \approx 2.24$, $2\sqrt{2} = \sqrt{8} \approx 2.83$, $\sqrt{10} \approx 3.16$ và $2\sqrt{3} = \sqrt{12} \approx 3.46$. Mỗi số nằm giữa hai số tự nhiên, như @prop:surd-increasing cho thấy.
:::

::: check chk:surd-equations
1. Giải $x^2 = 81$, $x^2 = 32$ và $x^2 = -4$.
2. Giải $(x + 5)^2 = 7$ và $(3x - 2)^2 = 16$.
3. Một người bạn viết $\sqrt{25} = \pm 5$. Sai ở chỗ nào?
4. Một hình vuông có diện tích 72 cm². Hãy tìm cạnh của nó dưới dạng căn thức tối giản.
:::
