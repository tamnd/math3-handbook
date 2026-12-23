---
title: "Các tập nhỏ phủ một hình tròn rẻ đến mức nào?"
source: content/N20-geometric-measure-theory/01-hausdorff-coverings/01-hcov-opening.md
source_hash: "28c11948"
translator: agent
reviewed_by: ""
---

## Bốn hình dạng

Cho $D$ là một hình tròn có diện tích $1$. Hãy đặt lên nó một lưới các hình vuông cạnh $h$, và giữ lại các hình vuông giao với $D$. Mỗi hình vuông có đường kính $\sqrt2 \, h$, nên bình phương đường kính của nó là $2h^2$, gấp đôi diện tích của nó. Tổng diện tích của chúng tiến tới $1$ khi $h \to 0$, vì chúng nằm cách $D$ một khoảng không quá $\sqrt2 \, h$. Vậy tổng các bình phương đường kính tiến tới $2$.

Phép đếm này cũng dùng được cho mọi hình dạng lát kín mặt phẳng. Một viên gạch có diện tích $a$ và đường kính $d$ cho giới hạn $d^2/a$. Với hình tròn, số $d^2/a$ là $4/\pi$, nhưng các hình tròn không lát kín mặt phẳng. Chúng để lại các khe hở, và ta lấp đầy các khe hở bằng các hình tròn nhỏ hơn.

::: example ex:hcov-four-numbers (Bốn con số)
| Hình dạng | Đường kính | Diện tích | Giới hạn $d^2/a$ |
| --- | --- | --- | --- |
| tam giác đều, cạnh $h$ | $h$ | $\frac{\sqrt3}{4} h^2$ | $\frac{4}{\sqrt3} = 2.309$ |
| hình vuông, cạnh $h$ | $\sqrt2 \, h$ | $h^2$ | $2$ |
| hình lục giác đều, cạnh $h$ | $2h$ | $\frac{3\sqrt3}{2} h^2$ | $\frac{8}{3\sqrt3} = 1.540$ |
| hình tròn, bán kính $h$ | $2h$ | $\pi h^2$ | $\frac{4}{\pi} = 1.273$ |

Dòng cuối cần một chứng minh rằng các hình tròn rời nhau có thể lấp đầy $D$, sai khác một tập $Z$ có độ đo không. Tập $Z$ không tốn gì: với mỗi $\varepsilon > 0$, các hình vuông nhỏ có tổng diện tích $\varepsilon$ phủ nó, và tổng các bình phương đường kính của chúng là $2\varepsilon$. Vậy tổng có thể đến gần $4/\pi$.
:::

@fig:hcov-opening cho thấy ba trong bốn phép phủ. Các mảnh tròn hơn thì rẻ hơn. Có hình dạng nào khác thắng được hình tròn không? Hình vẽ không quyết định được điều này. Có những tập khác có bề rộng $1$ theo mọi hướng, chẳng hạn tam giác Reuleaux trong @sec:hcov-isodiametric.

## Kế hoạch

Mục 1.2 đến 1.4 trả lời câu hỏi trong mọi số chiều. Không tập nào có đường kính $d$ lại có thể tích lớn hơn một hình cầu có đường kính $d$. Vậy $4/\pi$ là số nhỏ nhất có thể trong mặt phẳng, và với hằng số đúng ở trước, độ đo Hausdorff $\mathcal{H}^n$ là thể tích.

Mục 1.5 và 1.6 thay thể tích bằng một độ đo Radon bất kỳ. Định lý phủ Besicovitch cho đạo hàm của một độ đo theo một độ đo khác. Trong Mục 1.7, khối lượng của các hình cầu nhỏ quyết định một độ đo so với $\mathcal{H}^s$ như thế nào. Mục 1.8 xét các độ đo có giá trị trong $\mathbb{R}^N$ và các giới hạn của chúng.

::: check chk:hcov-opening
1. Các hình tròn bán kính $h$ chồng lên nhau có thể phủ mặt phẳng nếu mỗi hình tròn chứa một hình lục giác đều cạnh $h$ của một cách lát. Bạn được giới hạn nào cho tổng các bình phương đường kính của các hình tròn này?
2. Các hình chữ nhật có cạnh $h$ và $kh$ lát kín mặt phẳng. Chúng cho giới hạn nào, và điều gì xảy ra khi $k$ lớn?
3. Vì sao tổng các lũy thừa bậc nhất của các đường kính tiến tới vô cực với mỗi hình dạng trong bốn hình dạng?
:::
