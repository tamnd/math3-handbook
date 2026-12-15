---
title: "Căn bậc hai và căn thức"
source: content/S15-polynomials-and-quadratic-equations/02-square-roots/index.md
source_hash: "b8e598ec"
translator: agent
reviewed_by: ""
---

Một gia đình muốn có một khu vườn hình vuông với diện tích 50 m². Mỗi cạnh dài bao nhiêu? Cạnh $s$ phải thỏa mãn $s^2 = 50$. Vì $7^2 = 49$, cạnh dài hơn 7 m một chút. Máy tính cho 7.0710678, nhưng số này cũng không chính xác: $7.0710678^2 = 49.99999986\ldots$. Cạnh chính xác là căn bậc hai của 50, viết là $\sqrt{50}$.

Có một cách thứ hai để nhìn cạnh này. Hãy vẽ hình vuông với bốn đỉnh là bốn điểm của một lưới ô vuông có cạnh 1 m, như trong @fig:surd-opening. Hình vuông nằm nghiêng ở phần (b) gồm 25 hình vuông nhỏ nằm nghiêng, xếp thành 5 hàng, mỗi hàng 5 hình. Mỗi hình vuông nhỏ gồm bốn nửa ô vuông của lưới, nên diện tích của nó là 2 m². Cạnh của nó là đường chéo của một ô vuông của lưới, dài $\sqrt{1^2 + 1^2} = \sqrt{2}$ m. Vậy cạnh của khu vườn gồm 5 cạnh nhỏ: $\sqrt{50} = 5\sqrt{2}$.

::: figure fig:surd-opening {fig=s15-surd-opening width=1}
Một khu vườn hình vuông có diện tích 50 m² trên một lưới 1 m. (a) Các đỉnh của nó là các điểm lưới: một cạnh đi sang phải 7 m và lên trên 1 m, và $7^2 + 1^2 = 50$. (b) Cùng diện tích đó dưới dạng một hình vuông nằm nghiêng gồm 25 hình vuông nhỏ có diện tích 2 m², xếp thành 5 hàng, mỗi hàng 5 hình. Mỗi cạnh gồm 5 đường chéo của một ô vuông của lưới, nên nó dài $5\sqrt{2}$ m.
:::

Hai đáp số $\sqrt{50}$ và $5\sqrt{2}$ là tên của cùng một số. Chương này đưa ra các quy tắc biến dạng này thành dạng kia. Ta dùng chúng để rút gọn các căn, để cộng và nhân chúng, và để loại chúng ra khỏi mẫu số của một phân số. Cuối chương, ta giải phương trình $x^2 = c$. Đó là phương trình bậc hai đầu tiên của cuốn sách này, và các Chương 6 đến 8 được xây dựng trên nó.

::: note {for=teachers}
Học sinh đã gặp $\sqrt{a}$ trong S12, Chương 7, và chứng minh rằng $\sqrt{2}$ không phải là một phân số trong S12, Chương 8. Ở đây ta nhắc lại cả hai, rồi chứng minh các quy tắc về tích và thương của các căn từ một sự kiện: hai số bằng 0 hay dương có cùng bình phương thì bằng nhau (@lem:surd-unique). Chương này nhấn mạnh điều kiện $a \ge 0$ trong mỗi quy tắc, vì các lỗi thường gặp đến từ việc dùng quy tắc ngoài phạm vi của nó: $\sqrt{a^2} = a$ với $a$ âm (@pit:surd-sqrt-square), $\sqrt{a} + \sqrt{b} = \sqrt{a + b}$ (@pit:surd-sum) và $\sqrt{9} = \pm 3$ (@pit:surd-plus-minus). Mục cuối chuẩn bị cho các Chương 6 đến 8: phương trình $x^2 = c$ có hai nghiệm, một nghiệm hay vô nghiệm (@prop:surd-square-equation).
:::

## Mục tiêu

Sau chương này bạn có thể:

1. nói được $\sqrt{a}$ có nghĩa là gì, và dùng $\sqrt{a^2} = |a|$ và thứ tự của các căn bậc hai;
2. chứng minh và dùng các quy tắc $\sqrt{a}\sqrt{b} = \sqrt{ab}$ và $\frac{\sqrt{a}}{\sqrt{b}} = \sqrt{\frac{a}{b}}$ với $a, b \ge 0$;
3. viết một căn thức ở dạng tối giản, và cộng, trừ các căn thức đồng dạng;
4. trục căn thức ở mẫu của một phân số có $\sqrt{b}$ hay $p + q\sqrt{r}$ ở mẫu số;
5. giải các phương trình $x^2 = c$ và $(x - h)^2 = c$, và biết khi nào chúng có hai nghiệm, một nghiệm hay vô nghiệm.

## Kiến thức cần có

Bạn cần các quy tắc tính lũy thừa với số mũ tự nhiên ở Chương 1, đặc biệt là $(ab)^2 = a^2 b^2$ và $\left(\frac{a}{b}\right)^2 = \frac{a^2}{b^2}$. Bạn cần căn bậc hai và giá trị tuyệt đối $|a|$ (S12, Chương 7), và sự kiện $\sqrt{2}$ không phải là một phân số (S12, Chương 8). Định lí Pythagoras (S12, Chương 9) xuất hiện trong một số ví dụ. Ta cũng dùng tính chất phân phối để khai triển một tích của hai tổng.
