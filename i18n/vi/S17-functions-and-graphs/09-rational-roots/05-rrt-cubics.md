---
title: "Đa thức bậc ba không có nghiệm hữu tỉ"
source: content/S17-functions-and-graphs/09-rational-roots/05-rrt-cubics.md
source_hash: "0c28b36a"
translator: agent
reviewed_by: ""
---

Việc tìm kiếm ở Mục 3 có thể kết thúc mà không có nghiệm nào, như với $x^3 - 3x + 1$. Với một đa thức bậc hai, công thức nghiệm của S15 (@thm:qf-formula) cho các nghiệm bằng một căn bậc hai. Có một công thức kiểu này cho mọi đa thức bậc ba không? Vào thế kỉ mười sáu, các nhà toán học ở Ý đã tìm ra một công thức như vậy, với căn bậc hai và căn bậc ba. Phần ghi chú ở cuối chương kể lại câu chuyện này. Trong mục này ta xây dựng công thức cho một dạng đặc biệt của đa thức bậc ba, và ta so sánh nó với việc tìm nghiệm hữu tỉ.

Ta dùng căn bậc ba thực. Mỗi số thực $c$ có đúng một số thực $u$ với $u^3 = c$, và ta viết $u = \sqrt[3]{c}$. Chẳng hạn, $\sqrt[3]{-8} = -2$, vì $(-2)^3 = -8$.

## Loại bỏ hạng tử bậc hai

::: definition def:rrt-depressed (Phương trình bậc ba thu gọn)
Một **phương trình bậc ba thu gọn** là một đa thức $t^3 + pt + q$, với hệ số cao nhất bằng 1 và không có hạng tử chứa $t^2$.
:::

Trong mục này, các chữ $p$ và $q$ là hai hệ số của một phương trình bậc ba thu gọn, chứ không phải tử số và mẫu số. Mệnh đề tiếp theo cho thấy mọi phương trình bậc ba đều có thể đổi thành một phương trình bậc ba thu gọn. Ý tưởng giống như phương pháp hoàn thành bình phương cho một đa thức bậc hai trong S15.

::: proposition prop:rrt-depress (Mọi đa thức bậc ba đều có thể thu gọn)
Cho $a \ne 0$, và đặt $h = \frac{b}{3a}$. Phép thế $x = t - h$ biến $ax^3 + bx^2 + cx + d$ thành $a\left(t^3 + pt + q\right)$ với các số $p$ và $q$ nào đó.
:::

::: proof
Ta khai triển $(t - h)^3 = t^3 - 3ht^2 + 3h^2t - h^3$ và $(t - h)^2 = t^2 - 2ht + h^2$. Trong
$$ a(t - h)^3 + b(t - h)^2 + c(t - h) + d $$
hạng tử $t^3$ chỉ đến từ phần đầu tiên, với hệ số $a$. Các hạng tử chứa $t^2$ đến từ hai phần đầu, với hệ số $-3ah + b$. Với $h = \frac{b}{3a}$, hệ số này là $-b + b = 0$. Vậy kết quả là $at^3 + Pt + Q$ với các số $P$ và $Q$ nào đó. Với $p = \frac{P}{a}$ và $q = \frac{Q}{a}$, nó là $a\left(t^3 + pt + q\right)$.
:::

Các nghiệm $x$ của đa thức bậc ba và các nghiệm $t$ của phương trình bậc ba thu gọn liên hệ với nhau bởi $x = t - h$. Vậy nếu ta giải được phương trình bậc ba thu gọn, thì ta giải được phương trình bậc ba.

::: example ex:rrt-depress-example (Một phương trình bậc ba thu gọn)
Cho $f(x) = x^3 - 6x^2 + 18x - 40$. Ở đây $h = \frac{-6}{3} = -2$, nên ta đặt $x = t + 2$:
$$ (t + 2)^3 - 6(t + 2)^2 + 18(t + 2) - 40 = \left(t^3 + 6t^2 + 12t + 8\right) - \left(6t^2 + 24t + 24\right) + 18t + 36 - 40. $$
Các hạng tử chứa $t^2$ triệt tiêu, và ta được $t^3 + 6t - 20$. Vậy $p = 6$ và $q = -20$.
:::

## Công thức Cardano

Một công thức cho $t^3 + pt + q$ từ đâu mà có? Hãy thử $t = u + v$ với hai số chưa biết $u$ và $v$. Theo khai triển nhị thức,
$$ (u + v)^3 = u^3 + v^3 + 3uv(u + v). $$
Vậy $t = u + v$ là một nghiệm của $t^3 - 3uv\,t - \left(u^3 + v^3\right)$. Đây chính là đa thức bậc ba của ta nếu $uv = -\frac{p}{3}$ và $u^3 + v^3 = -q$. Khi đó $u^3$ và $v^3$ có tổng $-q$ và tích $-\left(\frac{p}{3}\right)^3$. Theo hệ thức Vi-ét (@thm:vieta-formulas), chúng là các nghiệm của đa thức bậc hai $z^2 + qz - \left(\frac{p}{3}\right)^3$. Công thức nghiệm cho
$$ z = -\frac{q}{2} \pm \sqrt{D}, \qquad D = \left(\frac{q}{2}\right)^2 + \left(\frac{p}{3}\right)^3. $$
Cách tìm này gợi ý công thức. Định lí phát biểu công thức, và chứng minh của nó kiểm tra công thức một cách trực tiếp.

::: theorem thm:rrt-cardano (Công thức Cardano)
Cho $p$ và $q$ là các số thực với $D = \left(\frac{q}{2}\right)^2 + \left(\frac{p}{3}\right)^3 \ge 0$. Khi đó
$$ t_0 = \sqrt[3]{-\frac{q}{2} + \sqrt{D}} + \sqrt[3]{-\frac{q}{2} - \sqrt{D}} $$
là một nghiệm của $t^3 + pt + q$.
:::

::: proof
Đặt $u = \sqrt[3]{-\frac{q}{2} + \sqrt{D}}$ và $v = \sqrt[3]{-\frac{q}{2} - \sqrt{D}}$. Khi đó $u^3 + v^3 = -q$, và
$$ (uv)^3 = u^3v^3 = \left(-\frac{q}{2} + \sqrt{D}\right)\left(-\frac{q}{2} - \sqrt{D}\right) = \left(\frac{q}{2}\right)^2 - D = -\left(\frac{p}{3}\right)^3 = \left(-\frac{p}{3}\right)^3. $$
Hai số thực có cùng lập phương thì bằng nhau. Thật vậy, nếu $a \ne b$, thì
$$ a^3 - b^3 = (a - b)\left(a^2 + ab + b^2\right), \qquad a^2 + ab + b^2 = \left(a + \frac{b}{2}\right)^2 + \frac{3b^2}{4}. $$
Tổng cuối cùng dương, vì nó bằng 0 chỉ khi $a = b = 0$. Vậy $a^3 \ne b^3$. Do đó $uv = -\frac{p}{3}$. Bây giờ
$$ t_0^3 = (u + v)^3 = u^3 + v^3 + 3uv(u + v) = -q - p\,t_0, $$
nên $t_0^3 + pt_0 + q = 0$.
:::

::: example ex:rrt-cardano-example (Công thức che giấu một số nguyên)
Với $t^3 + 6t - 20$ ta có $\frac{q}{2} = -10$ và $\frac{p}{3} = 2$, nên $D = 100 + 8 = 108$. Công thức cho
$$ t_0 = \sqrt[3]{10 + \sqrt{108}} + \sqrt[3]{10 - \sqrt{108}}. $$
Máy tính cho khoảng $2.732 - 0.732 = 2$. Thật ra $\sqrt{108} = 6\sqrt{3}$, và
$$ \left(1 + \sqrt{3}\right)^3 = 1 + 3\sqrt{3} + 9 + 3\sqrt{3} = 10 + 6\sqrt{3}, \qquad \left(1 - \sqrt{3}\right)^3 = 10 - 6\sqrt{3}. $$
Vậy $t_0 = \left(1 + \sqrt{3}\right) + \left(1 - \sqrt{3}\right) = 2$, một số nguyên. Việc tìm nghiệm hữu tỉ tìm ra nó nhanh hơn: $2^3 + 12 - 20 = 0$. Với đa thức bậc ba $x^3 - 6x^2 + 18x - 40$ của @ex:rrt-depress-example, nghiệm là $x = t_0 + 2 = 4$. Việc tìm kiếm cũng tìm ra 4 trong số các ước của 40.
:::

## Một nghiệm hay ba nghiệm

Công thức cho một nghiệm. Định lí về nghiệm và nhân tử cho các nghiệm còn lại: chia cho $t - t_0$ và giải một phương trình bậc hai. Với $D > 0$, đa thức bậc hai này không có nghiệm thực.

::: proposition prop:rrt-one-root (D dương cho một nghiệm thực)
Nếu $D > 0$, thì số $t_0$ của @thm:rrt-cardano là nghiệm thực duy nhất của $t^3 + pt + q$.
:::

::: proof
Vì $t_0^3 + pt_0 + q = 0$, ta có $q = -t_0^3 - pt_0$. Hãy khai triển tích và dùng điều này:
$$ (t - t_0)\left(t^2 + t_0t + t_0^2 + p\right) = t^3 + pt - t_0^3 - pt_0 = t^3 + pt + q. $$
Một nghiệm thực khác $t_0$ là một nghiệm của nhân tử bậc hai. Biệt thức của nhân tử này là $t_0^2 - 4\left(t_0^2 + p\right) = -3t_0^2 - 4p$. Với $t_0 = u + v$ và $p = -3uv$ từ chứng minh của định lí, biệt thức bằng
$$ -3(u + v)^2 + 12uv = -3(u - v)^2. $$
Nếu $D > 0$, thì $u^3 - v^3 = 2\sqrt{D} \ne 0$, nên $u \ne v$, và biệt thức âm. Theo @thm:qf-discriminant, đa thức bậc hai không có nghiệm thực.
:::

Với $t^3 + 6t - 20 = (t - 2)\left(t^2 + 2t + 10\right)$, nhân tử bậc hai có biệt thức $4 - 40 = -36$. Vậy 2 là nghiệm thực duy nhất, như trong @fig:rrt-cubics (a).

::: figure fig:rrt-cubics {fig=s17-rrt-cubics width=1}
(a) Đồ thị của $t^3 + 6t - 20$, với $D = 108 > 0$, cắt trục một lần, tại 2. (b) Đồ thị của $x^3 - 15x - 4$, với $D = -121 < 0$, cắt trục ba lần: tại 4 và tại $-2 \pm \sqrt{3}$.
:::

::: example ex:rrt-negative-d (Một phản ví dụ: D âm)
Cho $f(x) = x^3 - 15x - 4$. Đây là một phương trình bậc ba thu gọn với $p = -15$ và $q = -4$, nên
$$ D = (-2)^2 + (-5)^3 = 4 - 125 = -121 < 0. $$
Công thức cần $\sqrt{-121}$, không phải là một số thực. Vậy @thm:rrt-cardano không áp dụng được. Nhưng việc tìm nghiệm hữu tỉ thì có hiệu quả: các nghiệm khả dĩ là $\pm 1$, $\pm 2$ và $\pm 4$, và $f(4) = 64 - 60 - 4 = 0$. Sơ đồ Horner cho
$$ x^3 - 15x - 4 = (x - 4)\left(x^2 + 4x + 1\right), $$
và công thức nghiệm cho các nghiệm $-2 \pm \sqrt{3}$. Vậy $f$ có ba nghiệm thực, và công thức không tìm ra nghiệm nào trong số đó. @fig:rrt-cubics (b) cho thấy đồ thị.
:::

Đa thức bậc ba $x^3 - 3x + 1$ của @ex:rrt-monic cũng có $D = \frac{1}{4} - 1 = -\frac{3}{4} < 0$. Ba nghiệm thực của nó là vô tỉ, nên việc tìm kiếm không tìm thấy gì, và công thức không áp dụng được. Trong S23, số phức cho $\sqrt{-121}$ một ý nghĩa, và công thức lại dùng được. Trong @exr:rrt-negative-d bạn có thể thử điều này với $x^3 - 15x - 4$.

::: pitfall pit:rrt-one-formula-root (Công thức cho một nghiệm)
Cho $f(t) = t^3 - 12t - 16$. Ở đây $D = 64 - 64 = 0$, và công thức cho $t_0 = \sqrt[3]{8} + \sqrt[3]{8} = 4$. Rất dễ dừng lại ở đây. Nhưng định lí về nghiệm và nhân tử cho
$$ t^3 - 12t - 16 = (t - 4)\left(t^2 + 4t + 4\right) = (t - 4)(t + 2)^2, $$
nên $-2$ cũng là một nghiệm. Sau khi dùng công thức, hãy luôn chia cho $t - t_0$ và xem xét đa thức bậc hai.
:::

::: check chk:rrt-cubics
1. Thay $x = t + 1$ vào $x^3 - 3x^2 + 4x - 2$. Bạn được phương trình bậc ba thu gọn nào? Tìm một nghiệm của đa thức bậc ba.
2. Tính $D$ cho $t^3 - 6t + 4$. Bạn có thể dùng @thm:rrt-cardano không? Tìm một nghiệm hữu tỉ.
3. Chứng minh rằng $\left(1 + \sqrt{2}\right)^3 = 7 + 5\sqrt{2}$. Dùng điều đó để tính nghiệm mà công thức cho đối với $t^3 + 3t - 14$.
:::
