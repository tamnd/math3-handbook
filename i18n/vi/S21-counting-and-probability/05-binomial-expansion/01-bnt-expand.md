---
title: "Khai triển các dấu ngoặc"
source: content/S21-counting-and-probability/05-binomial-expansion/01-bnt-expand.md
source_hash: "808a887c"
translator: agent
reviewed_by: ""
---

Ở S15, bạn đã khai triển $(a + b)^2$. Ta hãy đi lên một lũy thừa nữa, và theo dõi mỗi số hạng đến từ đâu.

## Các lũy thừa đầu tiên

Nhân $(a + b)^2 = a^2 + 2ab + b^2$ với $a + b$:
$$ (a + b)^3 = a^3 + 2a^2 b + ab^2 + a^2 b + 2ab^2 + b^3 = a^3 + 3a^2 b + 3ab^2 + b^3. $$
Nhân một lần nữa với $a + b$:
$$ (a + b)^4 = a^4 + 4a^3 b + 6a^2 b^2 + 4ab^3 + b^4. $$
Các số đứng trước các số hạng là 1, 2, 1, rồi 1, 3, 3, 1, rồi 1, 4, 6, 4, 1. Đây là các hàng 2, 3 và 4 của tam giác Pascal. Cách này cho mỗi lũy thừa từ lũy thừa trước nó, nhưng nó chậm với $(a + b)^{10}$. Ta muốn biết trước các số đó.

## Một chữ cái từ mỗi dấu ngoặc

Viết $(a + b)^3$ thành tích của ba dấu ngoặc, $(a + b)(a + b)(a + b)$. Để khai triển, ta lấy một chữ cái từ dấu ngoặc thứ nhất, một chữ cái từ dấu ngoặc thứ hai và một chữ cái từ dấu ngoặc thứ ba, rồi nhân ba chữ cái đó. Ta làm điều này theo mọi cách có thể, và cộng tất cả các tích.

Mỗi cách lấy các chữ cái là một xâu gồm ba chữ cái a và b. Chẳng hạn, xâu $aba$ lấy $a$ từ dấu ngoặc thứ nhất, $b$ từ dấu ngoặc thứ hai và $a$ từ dấu ngoặc thứ ba, và nó cho tích $a \cdot b \cdot a = a^2 b$. @fig:bnt-tree cho thấy tất cả các xâu dưới dạng một cây. Theo quy tắc nhân, có $2 \cdot 2 \cdot 2 = 8$ xâu, nên trước khi ta thu gọn các số hạng, $(a + b)^3$ là tổng của 8 tích.

::: figure fig:bnt-tree {fig=s21-bnt-tree width=0.8}
Cây các lựa chọn cho $(a + b)(a + b)(a + b)$. Ở mỗi dấu ngoặc, cây lấy $a$ hoặc $b$. 8 nút cuối là 8 xâu, và mỗi xâu cho một tích. Một xâu cho $a^3$, ba xâu cho $a^2 b$, ba xâu cho $ab^2$ và một xâu cho $b^3$.
:::

Bây giờ thu gọn. Tích của một xâu chỉ phụ thuộc vào số chữ cái $b$ trong xâu. Các xâu $aab$, $aba$ và $baa$ có một chữ cái $b$, và cả ba đều cho $a^2 b$. Vậy hệ số của $a^2 b$ là 3, là số các xâu có đúng một chữ $b$. Tương tự, hệ số của $ab^2$ là số các xâu có đúng hai chữ cái $b$, cũng bằng 3.

::: proposition prop:bnt-strings (Các tích trong $(a + b)^n$)
Cho $n \ge 1$. Khai triển $(a + b)^n$ như tích của $n$ dấu ngoặc, và chưa thu gọn các số hạng. Khi đó có một tích cho mỗi xâu gồm $n$ chữ cái a và b, nên có $2^n$ tích. Tích của một xâu có $k$ chữ cái b và $n - k$ chữ cái a là $a^{n-k} b^k$. Vậy hệ số của $a^{n-k} b^k$ trong $(a + b)^n$ là số các xâu độ dài $n$ có đúng $k$ chữ cái b.
:::

::: proof
Khai triển một tích các dấu ngoặc nghĩa là: lấy một số hạng từ mỗi dấu ngoặc theo mỗi cách có thể, nhân các số hạng đã lấy, và cộng tất cả các tích. Một cách lấy một chữ cái từ mỗi dấu ngoặc trong $n$ dấu ngoặc là một xâu độ dài $n$, trong đó chữ cái thứ $i$ là chữ cái ta lấy từ dấu ngoặc thứ $i$. Theo quy tắc nhân, có $2^n$ xâu như vậy. Thứ tự các thừa số trong một tích không quan trọng, nên một xâu có $k$ chữ cái b và $n - k$ chữ cái a cho $a^{n-k} b^k$. Khi ta thu gọn các số hạng, $a^{n-k} b^k$ được cộng thêm một cho mỗi xâu như vậy.
:::

::: example ex:bnt-four (Số hạng $a^2 b^2$ của $(a + b)^4$)
Các xâu độ dài 4 có đúng hai chữ cái b là
$$ aabb, \quad abab, \quad abba, \quad baab, \quad baba, \quad bbaa. $$
Có 6 xâu, nên hệ số của $a^2 b^2$ trong $(a + b)^4$ là 6, như ta đã tìm được khi nhân.
:::

Vậy câu hỏi “hệ số của $a^{n-k} b^k$ là bao nhiêu?” là một câu hỏi đếm. @thm:cmb-formula đã trả lời nó: một xâu có $k$ chữ cái b được xác định bởi $k$ vị trí của các chữ cái b trong $n$ vị trí, và có $\binom{n}{k}$ cách chọn chúng. Mục tiếp theo phát biểu điều này thành một định lý.

::: pitfall pit:bnt-freshman (Lũy thừa của một tổng không phải là tổng các lũy thừa)
Nhiều học sinh viết $(a + b)^2 = a^2 + b^2$, hoặc $(a + b)^3 = a^3 + b^3$. Hãy thử với các số: $(1 + 1)^3 = 8$, nhưng $1^3 + 1^3 = 2$. Các xâu cho thấy phần bị mất. Các số hạng $a^n$ và $b^n$ đến từ hai xâu $aa \dots a$ và $bb \dots b$. $2^n - 2$ xâu còn lại cho các số hạng hỗn hợp, và chúng chiếm phần lớn các tích.
:::

::: check chk:bnt-expand
1. Nhân $(a + b)^4$ với $a + b$ và tìm $(a + b)^5$.
2. Liệt kê các xâu độ dài 4 có đúng một chữ cái b. Hệ số của $a^3 b$ trong $(a + b)^4$ là bao nhiêu?
3. $(a + b)^6$ có bao nhiêu tích trước khi ta thu gọn các số hạng? Bao nhiêu tích trong số đó là $a^3 b^3$?
4. $(x + 2)^2 = x^2 + 4$ có đúng với mọi $x$ không? Tìm tất cả các giá trị $x$ để đẳng thức đúng.
:::
