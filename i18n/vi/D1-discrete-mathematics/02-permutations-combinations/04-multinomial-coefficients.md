---
title: Hệ số đa thức
source: content/D1-discrete-mathematics/02-permutations-combinations/04-multinomial-coefficients.md
source_hash: "3c4dac02"
translator: agent
reviewed_by: ""
---

Từ MATHS có 120 từ đảo chữ, mỗi từ ứng với một hoán vị của 5 chữ cái khác nhau của nó. Từ BOOK có ít hơn $4! = 24$ từ đảo chữ, vì đổi chỗ hai chữ O cho ra cùng một từ. Mục này đếm các từ có chữ cái lặp lại, và phép đếm dẫn tới các hệ số đa thức.

## Từ đảo chữ

Đánh dấu hai chữ O thành O$_1$ và O$_2$. Khi đó 4 chữ cái B, O$_1$, O$_2$, K đôi một khác nhau, nên chúng có $4! = 24$ cách sắp xếp. Xóa các dấu đi: mỗi từ đảo chữ của BOOK đến từ đúng 2 cách sắp xếp, một cách có O$_1$ đứng trước O$_2$ và một cách có O$_2$ đứng trước, như ở @fig:anagrams. Vậy BOOK có $24 / 2 = 12$ từ đảo chữ. Cùng ý tưởng đó dùng được với số chữ cái lặp lại bất kỳ.

::: figure fig:anagrams {fig=d1-anagrams width=0.9}
Có $4! = 24$ cách sắp xếp B, O$_1$, O$_2$, K, trong đó hai chữ O được đánh dấu để phân biệt, và chúng chia thành 12 cặp. Hai cách trong mỗi cặp chỉ khác nhau ở việc đổi chỗ O$_1$ và O$_2$, và mỗi cặp cho một trong 12 từ đảo chữ của BOOK.
:::

::: definition def:multinomial-coefficient (Hệ số đa thức)
Cho $k_1, \dots, k_m \ge 0$ là các số nguyên có tổng bằng $n$. **Hệ số đa thức** là
$$ \binom{n}{k_1, k_2, \dots, k_m} = \frac{n!}{k_1! \, k_2! \cdots k_m!} . $$
:::

::: lean def:multinomial-coefficient
:::

Với $m = 2$, hệ số đa thức $\binom{n}{k, n - k}$ chính là hệ số nhị thức $\binom{n}{k}$. Định nghĩa không cho thấy thương này là một số nguyên. Định lý tiếp theo cho thấy điều đó, vì một số đếm luôn là số nguyên.

::: theorem thm:multinomial-count (Đếm các từ với số lần xuất hiện cho trước của mỗi chữ cái)
Cho $k_1, \dots, k_m \ge 0$ có tổng bằng $n$. Số từ độ dài $n$ trên các chữ cái $a_1, \dots, a_m$ trong đó $a_i$ xuất hiện đúng $k_i$ lần là $\binom{n}{k_1, \dots, k_m}$. Cùng số đó đếm các cách đặt $n$ đối tượng khác nhau vào $m$ hộp có đánh số sao cho hộp $i$ chứa $k_i$ đối tượng.
:::

::: proof
Ta dùng quy tắc nhân. Một từ được xác định bởi tập $k_1$ vị trí chứa $a_1$, rồi tập $k_2$ vị trí chứa $a_2$ trong $n - k_1$ vị trí còn lại, và cứ thế. Bước $i$ chọn $k_i$ vị trí trong $n - k_1 - \cdots - k_{i-1}$ vị trí còn trống, và số lựa chọn không phụ thuộc vào các bước trước. Vậy số đếm là
$$ \binom{n}{k_1} \binom{n - k_1}{k_2} \binom{n - k_1 - k_2}{k_3} \cdots \binom{k_m}{k_m} . $$
Viết mỗi thừa số dưới dạng $\frac{(n - k_1 - \cdots - k_{i-1})!}{k_i! \, (n - k_1 - \cdots - k_i)!}$. Mẫu số của thừa số $i$ triệt tiêu tử số của thừa số $i + 1$, và mẫu số cuối cùng có $0! = 1$. Phần còn lại là $n! / (k_1! \cdots k_m!)$. Với các hộp, đánh số các đối tượng $1, \dots, n$ và viết từ có chữ cái thứ $j$ là $a_i$ khi đối tượng $j$ vào hộp $i$. Đây là một song ánh giữa các cách đặt và các từ.
:::

::: lean thm:multinomial-count
:::

Lập luận đánh dấu với BOOK cho một chứng minh thứ hai, bằng cách đếm bằng hai cách. Đánh dấu các bản sao của mỗi chữ cái để phân biệt chúng, sao cho cả $n$ chữ cái đôi một khác nhau. Theo quy tắc nhân, mỗi từ có $k_i$ bản sao của $a_i$ đến từ $k_1! \cdots k_m!$ cách sắp xếp có đánh dấu, mỗi cách ứng với một cách sắp thứ tự các dấu của từng chữ cái. Như vậy $n!$ cách sắp xếp có đánh dấu chia thành các lớp có cùng số phần tử đó, nên có $n! / (k_1! \cdots k_m!)$ từ.

::: example ex:sel-mississippi (MISSISSIPPI)
Từ MISSISSIPPI có 11 chữ cái: một chữ M, bốn chữ I, bốn chữ S và hai chữ P. Nó có
$$ \binom{11}{1, 4, 4, 2} = \frac{11!}{1! \, 4! \, 4! \, 2!} = \frac{39\,916\,800}{1152} = 34\,650 $$
từ đảo chữ. Theo dạng tích, đặt chữ M theo 11 cách và bốn chữ I vào 10 vị trí còn lại theo $\binom{10}{4} = 210$ cách. Sau đó đặt bốn chữ S theo $\binom{6}{4} = 15$ cách, và hai chữ P vào 2 vị trí cuối cùng. Quả thật, $11 \cdot 210 \cdot 15 = 34\,650$.
:::

::: example ex:sel-teams (Các đội có tên)
Mười hai học sinh chia thành một đội 5 người lo vở kịch, một đội 4 người lo âm nhạc và một đội 3 người lo sân khấu. Có $\binom{12}{5, 4, 3} = \frac{12!}{5! \, 4! \, 3!} = 27\,720$ cách chia. Nếu thay vào đó 12 học sinh lập thành ba đội 4 người không có tên, thì mỗi cách chia thành các đội không tên đến từ $3! = 6$ cách chia thành các đội có tên, nên có $\binom{12}{4, 4, 4} / 6 = 34\,650 / 6 = 5775$ cách chia.
:::

Ví dụ cuối chia cho $3!$, và ở đây phép chia là đúng. Ba đội của một cách chia là ba tập khác nhau, vì chúng không có thành viên chung và không đội nào rỗng. Vậy $3!$ cách gán các tên kịch, âm nhạc và sân khấu cho chúng cho ra $3!$ cách chia có tên khác nhau.

## Định lý đa thức

::: theorem thm:sel-multinomial-theorem (Định lý đa thức)
Với các số $x_1, \dots, x_m$ và một số nguyên $n \ge 0$,
$$ (x_1 + x_2 + \cdots + x_m)^n = \sum \binom{n}{k_1, \dots, k_m} x_1^{k_1} x_2^{k_2} \cdots x_m^{k_m} , $$
trong đó tổng lấy trên mọi danh sách $(k_1, \dots, k_m)$ gồm các số nguyên không âm có tổng bằng $n$.
:::

::: proof
Khai triển tích của $n$ thừa số $(x_1 + \cdots + x_m)$ mà không gom các số hạng. Mỗi số hạng của khai triển lấy một biến từ mỗi thừa số. Vậy các số hạng tương ứng với các từ độ dài $n$ trên $\{x_1, \dots, x_m\}$, và từ $w$ cho số hạng bằng tích các chữ cái của nó. Số hạng đó là $x_1^{k_1} \cdots x_m^{k_m}$, trong đó $k_i$ là số lần $x_i$ xuất hiện trong $w$. Theo @thm:multinomial-count, có đúng $\binom{n}{k_1, \dots, k_m}$ từ cho số hạng này.
:::

::: lean thm:sel-multinomial-theorem
:::

Chẳng hạn, hệ số của $a^2 b c$ trong $(a + b + c)^4$ là $\binom{4}{2, 1, 1} = 12$, bằng số từ đảo chữ của AABC. Tổng mọi hệ số là giá trị tại $x_1 = \cdots = x_m = 1$, tức là $m^n$: mỗi từ độ dài $n$ trên $m$ chữ cái có một danh sách số lần xuất hiện của các chữ cái nào đó. Trường hợp $m = 2$ là định lý nhị thức, mà Chương 3 sẽ nghiên cứu.

::: pitfall pit:sel-divide-equal-classes (Chỉ chia khi các lớp có cùng cỡ)
Quy tắc “chia cho số thứ tự” chỉ an toàn khi mỗi kết quả đến từ cùng một số cách sắp xếp. Với các từ đảo chữ của BOOK, mỗi từ đến từ đúng 2 cách sắp xếp có đánh dấu. Với ba con xúc xắc cùng màu ở Mục 3, các kết quả đến từ 1, 3 hoặc 6 lần gieo xúc xắc khác màu, và chia cho 6 cho một đáp số sai. Hãy kiểm tra cỡ của các lớp trước khi chia.
:::

::: check chk:sel-multinomial
1. Từ LEVEL có bao nhiêu từ đảo chữ?
2. Hệ số của $x^2 y^3 z$ trong $(x + y + z)^6$ là bao nhiêu?
3. Có bao nhiêu cách phát 9 cuốn sách khác nhau cho 3 học sinh sao cho mỗi người nhận 3 cuốn?
:::
