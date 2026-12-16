---
title: "Xâu và tập con"
source: content/S21-counting-and-probability/01-multiplication-principle/04-mpr-words.md
source_hash: "d5ccbab6"
translator: agent
reviewed_by: ""
---

Một mật khẩu, một biển số xe và một mã cửa đều là những danh sách ký hiệu trong đó thứ tự là quan trọng và một ký hiệu có thể lặp lại. Danh sách kiểu này là đối tượng hay gặp nhất của phép đếm, nên ta đặt cho nó một cái tên.

## Xâu

::: definition def:mpr-string (Xâu)
Cho $S$ là một tập hữu hạn các ký hiệu. Một **xâu** độ dài $n$ từ $S$ là một danh sách $s_1 s_2 \dots s_n$ gồm $n$ ký hiệu của $S$, theo thứ tự. Một ký hiệu có thể xuất hiện nhiều lần. Hai xâu bằng nhau khi chúng có cùng ký hiệu ở mỗi vị trí.
:::

Như vậy ABA và AAB là hai xâu khác nhau độ dài 3 từ $\{\text{A}, \text{B}\}$. Tập $S$ thường được gọi là bảng chữ cái, ngay cả khi các ký hiệu của nó là chữ số.

Với một tập hữu hạn $A$, ta viết $|A|$ cho số phần tử của nó. Chẳng hạn, $|\{\text{H}, \text{T}\}| = 2$ và $|\{0, 1, \dots, 9\}| = 10$.

::: theorem thm:mpr-strings (Số các xâu)
Cho $S$ là một tập hợp với $|S| = k$, và cho $n \ge 1$. Có $k^n$ xâu độ dài $n$ từ $S$.
:::

::: proof
Chọn các ký hiệu của xâu lần lượt từng vị trí một. Mỗi vị trí trong $n$ vị trí có thể nhận bất kỳ ký hiệu nào trong $k$ ký hiệu, bất kể các vị trí trước là gì. Theo @cor:mpr-steps, có $k \cdot k \cdots k = k^n$ xâu.
:::

::: example ex:mpr-passwords (Mật khẩu gồm 8 ký tự)
Một trang web chấp nhận mật khẩu gồm 8 ký tự. Mỗi ký tự là một chữ cái thường, một chữ cái hoa hoặc một chữ số, nên bảng chữ cái có $26 + 26 + 10 = 62$ ký hiệu. Theo @thm:mpr-strings, có
$$ 62^8 = 218\,340\,105\,584\,896 $$
mật khẩu, hơn 200 nghìn tỉ. Nếu chỉ dùng chữ cái thường, có $26^8 = 208\,827\,064\,576$ mật khẩu, ít hơn khoảng một nghìn lần.

Một máy tính thử một tỉ mật khẩu mỗi giây cần khoảng $62^8 / 10^9 \approx 218\,000$ giây để thử hết, tức khoảng hai ngày rưỡi. Nếu chỉ dùng chữ cái thường, nó cần chưa đến bốn phút.
:::

## Tập con

::: definition def:mpr-subset (Tập con)
Cho $A$ là một tập hợp. Một tập hợp $B$ là một **tập con** của $A$ khi mỗi phần tử của $B$ là một phần tử của $A$. Tập rỗng $\{\ \}$ và chính tập $A$ đều là tập con của $A$.
:::

Một tiệm pizza có 3 loại nhân phủ: giăm bông, ô liu và nấm. Một cái pizza có thể có bất kỳ tổ hợp nhân phủ nào, từ không có loại nào đến cả ba loại. Mỗi cách chọn là một tập con của $\{h, o, m\}$. Có bao nhiêu cách chọn?

Lần lượt xét từng loại nhân phủ và trả lời câu hỏi “loại này có trên pizza không?” bằng Y nếu có (yes) hoặc N nếu không (no). Mỗi cái pizza cho một xâu độ dài 3 từ $\{\text{Y}, \text{N}\}$: giăm bông và nấm cho YNY, còn pizza không nhân phủ cho NNN. @fig:mpr-subsets cho thấy tất cả các xâu đó.

::: figure fig:mpr-subsets {fig=s21-mpr-subsets width=1}
8 tập con của $\{h, o, m\}$, mỗi tập con đặt trên xâu Y và N của nó. Chữ cái thứ nhất của xâu trả lời câu hỏi “$h$ có thuộc tập con không?”, chữ cái thứ hai hỏi về $o$, và chữ cái thứ ba hỏi về $m$.
:::

Mỗi tập con cho đúng một xâu. Mỗi xâu cho lại đúng một tập con: lấy các loại nhân phủ có chữ Y. Vậy các tập con và các xâu được ghép một đối một, và số tập con bằng số xâu, là $2^3 = 8$.

::: theorem thm:mpr-subsets (Số các tập con)
Một tập hợp có $n$ phần tử có $2^n$ tập con.
:::

::: proof
Viết các phần tử theo một thứ tự cố định $a_1, a_2, \dots, a_n$. Cho mỗi tập con $B$ ứng với xâu độ dài $n$ từ $\{\text{Y}, \text{N}\}$ có Y ở vị trí $j$ khi $a_j$ thuộc $B$, và có N khi không thuộc. Hai tập con khác nhau thì khác nhau ở một phần tử $a_j$ nào đó, nên xâu của chúng khác nhau ở vị trí $j$. Mỗi xâu đều đến từ một tập con: tập các $a_j$ có Y ở vị trí $j$. Vậy quy tắc này ghép các tập con một đối một với các xâu, và theo @thm:mpr-strings có $2^n$ xâu.
:::

Chứng minh này không đếm trực tiếp các tập con. Nó ghép chúng với các xâu, là những thứ dễ đếm. Phần lớn các phép đếm trong cuốn sách này làm theo cách đó: tìm một tập hợp có cùng số phần tử nhưng dễ đếm hơn.

::: example ex:mpr-toppings (Pizza với 8 loại nhân phủ)
Một tiệm có 8 loại nhân phủ. Một cái pizza có thể có bất kỳ tập con nào của chúng, nên có $2^8 = 256$ loại pizza. Nếu mỗi cái pizza phải có ít nhất một loại nhân phủ, ta bỏ tập rỗng, và còn 255 loại.
:::

::: example ex:mpr-divisors (Các ước của 72)
$72 = 2^3 \cdot 3^2$ có bao nhiêu ước dương? Một ước có dạng $2^a \cdot 3^b$ với $a$ từ 0 đến 3 và $b$ từ 0 đến 2, và các cặp khác nhau cho các ước khác nhau, theo tính duy nhất của phân tích ra thừa số nguyên tố ở S10. Vậy có $4 \cdot 3 = 12$ ước.
:::

::: pitfall pit:mpr-power-order (Số nào là số mũ?)
“Có $8^2 = 64$ loại pizza với 8 loại nhân phủ.” Câu này nhầm lẫn hai số. Mỗi loại trong 8 loại nhân phủ có 2 phương án, có hoặc không, nên số đếm là $2 \cdot 2 \cdots 2 = 2^8$. Trong $k^n$, số vị trí $n$ là số mũ, và số phương án $k$ ở mỗi vị trí là cơ số.
:::

::: check chk:mpr-words
1. Có thể tạo được bao nhiêu xâu độ dài 5 từ các chữ cái A, B và C?
2. Có bao nhiêu mật khẩu gồm 6 ký tự lấy từ 10 chữ số? Bao nhiêu mật khẩu lấy từ 26 chữ cái thường?
3. Liệt kê các tập con của $\{1, 2\}$, và cho biết xâu của mỗi tập con.
4. Một tập hợp có 1024 tập con. Nó có bao nhiêu phần tử?
:::
