---
title: Bài tập
source: content/F12-history-of-mathematics/03-greek-mathematics/exercises.md
source_hash: "7d73fa52"
translator: agent
reviewed_by: ""
---

Các Bài tập 1 đến 5 làm các trường hợp của chương với các số cụ thể. Các Bài tập 6 đến 12 chứng minh các sự kiện mà các mục phát biểu, và các Bài tập 13 đến 15 cần một lập luận dài hơn.

::: exercise exr:eucl-21-13 {level=1}
Thực hiện anthyphairesis của 21 và 13. Kiểm tra rằng nó kết thúc với phần dư 1 và cho danh sách $1, 1, 1, 1, 1, 2$.
:::

::: exercise exr:eucl-golden {level=1}
Cho $g = (1 + \sqrt 5)/2$, để $g^2 = g + 1$. Chỉ ra rằng anthyphairesis của $g$ và 1 cho danh sách $1, 1, 1, \ldots$ và không bao giờ kết thúc.
:::

::: exercise exr:eucl-sd-numbers {level=1}
Kiểm tra rằng $(5, 7)$, $(12, 17)$, $(29, 41)$ và $(70, 99)$ là các cặp $(a_n, d_n)$ của @eq:eucl-side-diagonal, và rằng $d^2 - 2a^2 = \pm 1$ với mỗi cặp.
:::

::: exercise exr:eucl-ii5-identity {level=1}
Chứng minh rằng $(a + b)(a - b) + b^2 = a^2$ với $a > b > 0$. Trong II.5, đường thẳng $AB$ bị cắt thành hai đoạn bằng nhau tại $C$ và thành hai đoạn không bằng nhau tại $D$. Với $CB = a$ và $CD = b$, những đoạn nào có độ dài $a + b$ và $a - b$?
:::

::: exercise exr:eucl-perfect-numbers {level=1}
Tìm 6, 28, 496 và 8128 bằng @prop:eucl-perfect. Chỉ ra rằng $2^{11} - 1 = 2047 = 23 \cdot 89$, và kiểm tra rằng $2^{10} \cdot 2047$ không phải là số hoàn hảo.
:::

::: exercise exr:eucl-root-n {level=2}
Chứng minh rằng $\sqrt n$ là số vô tỉ với mỗi $n$ từ 2 đến 17 không phải là số chính phương. Dùng phân tích của $n$ ra thừa số nguyên tố.
:::

::: exercise exr:eucl-sharper {level=2}
Từ $d_n^2 - 2a_n^2 = (-1)^n$ (@prop:eucl-side-diagonal-numbers), chứng minh rằng $|d_n/a_n - \sqrt 2| < 1/a_n^2$.
:::

::: exercise exr:eucl-last-rest {level=2}
Chứng minh rằng nếu anthyphairesis của hai số kết thúc thì phần dư cuối cùng của nó là ước chung lớn nhất của chúng. So sánh chứng minh của bạn với @thm:euclid-algorithm.
:::

::: exercise exr:eucl-ratio-tests {level=2}
Dùng Định nghĩa 5 của Quyển V (@eq:eucl-def5). Chứng minh rằng $2 : 1 = 6 : 3$ với các số. Sau đó chứng minh rằng cạnh và đường chéo của một hình vuông không theo tỉ số $m : n$ của hai số nào cả.
:::

::: exercise exr:eucl-ii5-solution {level=2}
Giải $x(a - x) = c^2$ với $0 < c < a/2$ bằng II.5 và @fig:eucl-ii5, và tìm cả hai nghiệm. Vì sao phép dựng cần $c \le a/2$?
:::

::: exercise exr:eucl-halves {level=2}
Chứng minh @lem:eucl-x1 khi ở mỗi bước lấy đi đúng một nửa, thay cho nhiều hơn một nửa.
:::

::: exercise exr:eucl-hyperbola {level=2}
Trong lời giải khác của mình, Menaechmus cho parabol $y^2 = bx$ cắt đường hypebol $xy = ab$. Chỉ ra rằng với $x > 0$ chúng cắt nhau tại đúng một điểm, với $x^3 = a^2 b$, và rằng tại đó $a : x = x : y = y : b$.
:::

::: exercise exr:eucl-def5-equivalence {level=3}
Cho các đại lượng cùng một loại thỏa mãn các sự kiện của @sec:eucl-eudoxus. Chứng minh rằng “$a : b = c : d$” theo nghĩa của Định nghĩa 5 của Quyển V là một quan hệ tương đương trên các cặp. Sau đó chứng minh rằng với các số thực dương, nó đúng khi và chỉ khi $a/b = c/d$.
:::

::: exercise exr:eucl-pentagon {level=3}
Trong một hình ngũ giác đều, chứng minh bằng anthyphairesis rằng đường chéo và cạnh là vô ước. Chỉ ra rằng bước đầu tiên để lại cạnh và đường chéo của một hình ngũ giác đều nhỏ hơn.
:::

::: exercise exr:eucl-theodorus {level=4}
Mở. Tìm một chứng minh rằng $\sqrt n$ là số vô tỉ, dùng được với mỗi $n$ không chính phương từ 2 đến 15 và không dùng được với $n = 17$. Gợi ý: làm việc với lẻ và chẵn. Heath thuật lại các giả thuyết thuộc loại này [@heath1921v1, pp. 202-209]. Nói vì sao một chứng minh như thế chỉ là một giả thuyết về điều Theodorus đã làm.
:::

## Cùng trao đổi

1. Euclid chứng minh các sự kiện về số trong các Quyển VII đến IX và các sự kiện về đại lượng trong các Quyển V và X. Một chứng minh duy nhất cho cả hai sẽ cần gì?
2. Đọc Euclid như “đại số hình học” là một cách đọc hiện đại, và Unguru cho rằng cách đọc đó không thể chấp nhận được về mặt lịch sử. Một cách đọc có thể giúp một học sinh mà vẫn sai về mặt lịch sử không?
3. Một số câu chuyện của chương này, như vụ đắm tàu của Hippasus và bàn thờ ở Delos, là truyền thuyết. Một cuốn lịch sử toán học có nên kể chúng hay không?
