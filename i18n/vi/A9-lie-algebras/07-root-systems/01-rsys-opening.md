---
title: "Bốn hình trong mặt phẳng"
source: content/A9-lie-algebras/07-root-systems/01-rsys-opening.md
source_hash: "26c515e1"
translator: agent
reviewed_by: ""
---

Ta nhìn các hình trước, rồi sau đó mới hỏi các quy tắc của chúng.

## Các nghiệm mà ta đã biết

Trong Chương 6 các nghiệm của ba đại số là các vectơ trong một mặt phẳng.

- $\mathfrak{so}_4$ có bốn nghiệm $\pm(\varepsilon_1 - \varepsilon_2)$ và $\pm(\varepsilon_1 + \varepsilon_2)$ trên hai đường thẳng trực giao (@ex:rtsp-so4). Đây là hình (a) của @fig:rsys-opening, sai khác một phép quay. Tên của nó là $A_1 \times A_1$.
- $\mathfrak{sl}_3$ có sáu nghiệm, là các đỉnh của một lục giác đều (@ex:rtsp-hexagon). Đây là hình (b), với tên $A_2$.
- $\mathfrak{so}_5$ có bốn nghiệm ngắn trên các trục và bốn nghiệm dài trên các đường chéo (@ex:rtsp-so5). Đây là hình (c), với tên $B_2$.

Hình (d) có tên $G_2$. Mười hai vectơ của nó xuất hiện từ một phép tính với các dây trong @exr:rtsp-g2. Ta chưa dựng một đại số Lie cho chúng, và Chương 9 làm việc đó. Như một tập vectơ, ta có thể nghiên cứu nó ngay bây giờ.

## Các gương

Cho $\alpha$ là một trong các vectơ của một hình. Phép phản xạ qua đường thẳng trực giao với $\alpha$ đưa hình đến chính nó. Với $\mathfrak{so}_4$, $\mathfrak{sl}_3$ và $\mathfrak{so}_5$ đây là phần 3 của @thm:rtsp-euclidean. @fig:rsys-a2 cho thấy ba gương của lục giác. Gương của $\alpha$ cũng là gương của $-\alpha$, nên sáu nghiệm cho ba đường thẳng.

::: figure fig:rsys-a2 {fig=a9-rsys-a2 width=0.5}
Sáu nghiệm của $A_2$ và ba đường gương, vẽ bằng nét đứt. Đường chấm cho thấy phép phản xạ qua gương của $\alpha$: nó đưa $\beta$ đến $\alpha + \beta$.
:::

Lục giác có sáu trục đối xứng. Chỉ ba trong số đó trực giao với một nghiệm. Ba trục còn lại đi qua các đỉnh đối diện, và chúng không là gương của nghiệm nào.

## Góc và độ dài

Bảng sau liệt kê những gì ta có thể đo.

| Hình | Số nghiệm | Góc nhỏ nhất | Góc giữa các nghiệm | Tỉ số độ dài |
| --- | --- | --- | --- | --- |
| $A_1 \times A_1$ | $4$ | $90^\circ$ | bội của $90^\circ$ | bất kỳ |
| $A_2$ | $6$ | $60^\circ$ | bội của $60^\circ$ | $1$ |
| $B_2$ | $8$ | $45^\circ$ | bội của $45^\circ$ | $1$ hoặc $\sqrt2$ |
| $G_2$ | $12$ | $30^\circ$ | bội của $30^\circ$ | $1$ hoặc $\sqrt3$ |

Mọi góc trong bảng là một bội của $30$ hoặc của $45$ độ. Một ngũ giác đều cũng có các gương, và mười vectơ đến các đỉnh của một thập giác đều được mỗi gương của chúng đưa đến chính tập đó. Nhưng $36$ độ không có trong bảng, và không đại số Lie nửa đơn nào có mười nghiệm này. Điều gì loại chúng ra? Trong một tập các nghiệm, phép phản xạ chuyển dời $\beta$ đi một bội nguyên của $\alpha$. Trong thập giác với các vectơ có độ dài $1$, gương của $\alpha$ chuyển dời một vectơ kề $\beta$ đi $2\cos36^\circ = 1.618\ldots$ lần $\alpha$.

Vậy ta có hai câu hỏi.

- Các tiên đề nào cho các hình này và loại thập giác ra?
- Các tiên đề cho phép bao nhiêu hình, trong mặt phẳng và trong các số chiều khác?

Mục 7.2 trả lời câu hỏi thứ nhất, và Mục 7.4 trả lời câu hỏi thứ hai cho mặt phẳng. Chương 9 trả lời nó trong mọi số chiều.

::: check chk:rsys-opening
1. Trong hình của $B_2$, cho $\alpha = \varepsilon_1$ và $\beta = \varepsilon_1 + \varepsilon_2$. Tìm ảnh của $\beta$ qua gương của $\alpha$ và ảnh của $\alpha$ qua gương của $\beta$.
2. Những nghiệm nào của $A_2$ nằm trên một đường gương của $A_2$? Trả lời cùng câu hỏi đó cho $B_2$.
3. Tám vectơ đến các đỉnh của một bát giác đều có độ dài bằng nhau. Gương của $\alpha$ chuyển dời một vectơ kề $\alpha$ đi bội nào của $\alpha$?
:::
