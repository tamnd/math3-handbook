---
title: Viết bằng chữ
source: content/S11-expressions-and-equations/01-letters/02-writing-with-letters.md
source_hash: "798327dc"
translator: agent
reviewed_by: ""
---

Một cửa hàng bán kẹo theo túi. Túi nào cũng có cùng một số viên kẹo, và ta gọi số đó là $n$. Bạn mua 3 túi và 2 viên kẹo lẻ, như trong @fig:let-bags. Bạn có bao nhiêu viên kẹo? Mỗi túi cho $n$ viên, nên ba túi cho $n + n + n$ viên, tức là $3 \times n$. Thêm 2 viên kẹo lẻ, bạn có $3 \times n + 2$ viên kẹo.

::: figure fig:let-bags {fig=s11-let-bags width=0.5}
Ba túi, mỗi túi có $n$ viên kẹo, và hai viên kẹo lẻ. Tất cả là $3n + 2$ viên kẹo, dù $n$ là số nào.
:::

Nếu một túi có 10 viên, bạn có 32 viên kẹo. Nếu một túi có 25 viên, bạn có 77 viên. Dòng ngắn $3 \times n + 2$ chứa tất cả các đáp số này cùng một lúc.

## Cách viết gọn

Người làm toán viết chữ theo một cách gọn. Đây là các quy tắc mà cả cuốn sách dùng.

| Cách viết đầy đủ | Cách viết gọn | Đọc là |
| --- | --- | --- |
| $3 \times n$ | $3n$ | “ba $n$” |
| $n \times 3$ | $3n$ | số đứng trước |
| $1 \times n$ | $n$ | không viết số 1 |
| $a \times b$ | $ab$ | “$a$ $b$” |
| $n \times n$ | $n^2$ | “$n$ bình phương” |
| $n \times n \times n$ | $n^3$ | “$n$ lập phương” |
| $n \div 4$ | $\frac{n}{4}$ | “$n$ phần 4” |
| $3 \times (n + 2)$ | $3(n + 2)$ | “ba nhân mở ngoặc $n$ cộng 2” |

Giữa hai số, ta giữ một dấu cho phép “nhân”, vì $3 \times 4$ mà viết thành $34$ là một số khác. Trong cuốn sách này, dấu đó là một dấu chấm ở giữa dòng: $3 \cdot 4 = 12$. Dấu $\times$ dễ nhầm với chữ $x$, nên khi chữ xuất hiện nhiều hơn, ta ít dùng dấu này hơn.

Bình phương $n^2$ có một hình vẽ: đó là số ô vuông nhỏ trong một hình vuông có $n$ ô trên mỗi cạnh. @fig:let-square cho thấy bốn hình vuông đầu tiên.

::: figure fig:let-square {fig=s11-let-square width=0.7}
Một hình vuông cạnh $n$ chứa $n \cdot n = n^2$ ô vuông nhỏ. Các số $1, 4, 9, 16$ là những số chính phương đầu tiên.
:::

## Biểu thức

Dòng $3n + 2$ là một biểu thức. Nó cho bạn biết cách tính ra một số khi bạn biết $n$.

::: definition def:let-expression (Biểu thức) {lean="none: a word of school algebra; Lean has its own terms"}
**Biểu thức** là một dãy gồm các số, các chữ, các dấu phép tính và các dấu ngoặc, cho ra một số khi mỗi chữ được thay bằng một số. Một biểu thức có ít nhất một chữ còn được gọi là **biểu thức đại số**.
:::

::: example ex:let-expressions (Các biểu thức)
Mỗi dòng sau là một biểu thức.

- $3n + 2$, số kẹo của @fig:let-bags.
- $2a + 2b$, chu vi của một hình chữ nhật có các cạnh $a$ và $b$.
- $n^2$, số ô vuông nhỏ trong một hình vuông cạnh $n$.
- $\frac{p}{4}$, phần của mỗi người khi 4 người bạn chia nhau $p$ euro.
- $7$, một biểu thức không có chữ. Giá trị của nó luôn là 7.
:::

Hai dãy ký hiệu sau không phải là biểu thức. Dãy $3 + \times n$ không có nghĩa, vì bên phải dấu $+$ không có gì. Dãy $3n + 2 = 17$ là một câu nói rằng hai biểu thức bằng nhau: câu đó đúng với một số $n$ và sai với mọi số khác. Một câu như vậy là một phương trình, và Chương 5 nói về phương trình. Một biểu thức không đúng cũng không sai; nó là một chỉ dẫn để tính ra một số.

## Từ lời sang chữ

Để viết một biểu thức từ một quy tắc, hãy chọn một chữ cho số thay đổi, nói rõ chữ đó thay cho số nào, rồi viết từng bước của quy tắc.

::: example ex:let-words (Từ quy tắc đến biểu thức)
Một vé xem phim giá 9 euro và một cốc nước giá 3 euro. Một nhóm $g$ người bạn, mỗi người mua một vé và một cốc nước. Hãy viết tổng số tiền.

Bước 1. Chữ: $g$ là số người trong nhóm.

Bước 2. Một người trả $9 + 3 = 12$ euro.

Bước 3. Cả nhóm trả $g$ lần $12$ euro, tức là $12g$ euro.

Nếu bạn cộng riêng tiền vé và tiền nước, bạn được $9g + 3g$ euro. Đó là cùng một số với mọi $g$, và Chương 3 chỉ cho bạn cách thấy ngay điều này.
:::

::: pitfall pit:let-three-forms (Ba biểu thức trông giống nhau)
Các biểu thức $2n$, $n + 2$ và $n^2$ là khác nhau. Với $n = 5$, chúng bằng $10$, $7$ và $25$. Hãy đọc to từng biểu thức: “hai nhân $n$”, “$n$ cộng hai”, “$n$ nhân $n$”. Đừng viết $n2$ thay cho $2n$: số đứng trước.
:::

::: check chk:let-writing
1. Viết gọn: $5 \times x$, $y \times 4$, $1 \times t$, $m \times m$.
2. Một cây bút chì giá $p$ cent. Hãy viết giá của 6 cây bút chì và một cây thước giá 80 cent.
3. $4 + 5 = 9$ có phải là một biểu thức không?
4. Với $n = 3$, hãy tính $2n$, $n + 2$ và $n^2$.
:::
