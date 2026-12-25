---
title: Đếm nghĩa là gì
source: content/D1-discrete-mathematics/01-counting/01-what-counting-means.md
source_hash: "1e3072c0"
translator: agent
reviewed_by: ""
---

Hãy đếm số ghế trong một căn phòng. Bạn chỉ vào một chiếc ghế và nói “một”, chỉ vào chiếc khác và nói “hai”, và cứ thế cho đến khi mỗi chiếc ghế đã nhận một số và không chiếc nào nhận hai số. Nếu số cuối cùng bạn nói là 12, căn phòng có 12 chiếc ghế. Trong lúc đếm, bạn đã dựng một phép ghép cặp giữa các số từ 1 đến 12 và các chiếc ghế: mỗi số ứng với một chiếc ghế, và mỗi chiếc ghế nhận một số. Theo ngôn ngữ của F1 Chương 5, bạn đã dựng một [[bijective|song ánh]] từ $\{1, 2, \dots, 12\}$ tới tập các chiếc ghế.

Như vậy, đếm là lập một song ánh với một đoạn đầu của tập các số nguyên dương. Đây là định nghĩa làm nền cho cả tập sách.

::: definition def:finite-count (Số phần tử của một tập hữu hạn)
Với số nguyên $n \ge 0$, đặt $[n] = \{1, 2, \dots, n\}$, với $[0] = \varnothing$. Một tập $A$ là [hữu hạn]{.idx} và có $n$ phần tử nếu có một song ánh $f \colon [n] \to A$. Số $n$ là [số phần tử]{.idx} của $A$, ký hiệu $\lvert A \rvert$.
:::

::: lean def:finite-count
:::

Song ánh $f$ là một danh sách các phần tử của $A$, không lặp và không sót: $f(1)$ là phần tử thứ nhất, $f(2)$ là phần tử thứ hai, và cứ thế. Có nhiều danh sách của $A$, mỗi thứ tự cho một danh sách. Tất cả chúng có cùng độ dài. F1 Chương 10 chứng minh điều này: không có song ánh nào từ $[m]$ tới $[n]$ khi $m \ne n$. Vậy $\lvert A \rvert$ không phụ thuộc vào thứ tự bạn đếm, đúng như mọi người vẫn chờ đợi ở một phép đếm, và tập sách này lấy kết quả đó từ F1.

::: example ex:cnt-range (Các số từ 15 đến 40)
Có bao nhiêu số nguyên $k$ thỏa mãn $15 \le k \le 40$? Ánh xạ $f \colon [26] \to \{15, 16, \dots, 40\}$ với $f(i) = i + 14$ là một song ánh, có ánh xạ ngược $k \mapsto k - 14$. Vậy có 26 số nguyên như thế. Tổng quát, với $a \le b$, có $b - a + 1$ số nguyên từ $a$ đến $b$.
:::

::: example ex:cnt-multiples (Các bội của 7)
Có bao nhiêu bội của 7 nằm giữa 100 và 1000? Bội nhỏ nhất là $105 = 7 \cdot 15$ và bội lớn nhất là $994 = 7 \cdot 142$. Các bội đó là $7j$ với $j = 15, 16, \dots, 142$, và ánh xạ $j \mapsto 7j$ là một song ánh từ $\{15, \dots, 142\}$ tới tập các bội đó. Theo @ex:cnt-range, có $142 - 15 + 1 = 128$ bội như thế.
:::

Ví dụ thứ hai không đếm trực tiếp các bội. Nó tìm một song ánh với một tập mà ta đã biết số phần tử. Bước đó cần một sự kiện nhỏ, mà ta sẽ dùng nhiều lần trong tập sách này.

::: proposition prop:cnt-same-size (Song ánh bảo toàn số phần tử)
Cho $A$ là một tập hữu hạn và $g \colon A \to B$ là một song ánh. Khi đó $B$ hữu hạn và $\lvert B \rvert = \lvert A \rvert$.
:::

::: proof
Đặt $n = \lvert A \rvert$ và lấy một song ánh $f \colon [n] \to A$. Hàm hợp $g \circ f \colon [n] \to B$ là một song ánh, vì hợp của các song ánh là một song ánh (F1 Chương 5). Vậy $B$ hữu hạn và có $n$ phần tử.
:::

::: lean prop:cnt-same-size
:::

Không phải danh sách nào cũng là một phép đếm. Từ MISSISSIPPI có 11 chữ cái, nhưng tập các chữ cái của nó là $\{\mathrm{M}, \mathrm{I}, \mathrm{S}, \mathrm{P}\}$, có 4 phần tử. Một danh sách có lặp không phải là song ánh lên tập các giá trị của nó, nên độ dài của danh sách không cho biết trực tiếp số phần tử của tập đó. Trong chương này ta luôn phân biệt hai thứ: một tập không có thứ tự và không có phần tử lặp, còn một từ, ở @sec:functions-subsets-words, có cả hai.

::: pitfall pit:cnt-fencepost (Thiếu mất một)
Một hàng rào dài 30 mét, cứ 3 mét có một cột, thì có 11 cột chứ không phải 10. Các cột đứng tại $0, 3, \dots, 30$, tức là $3j$ với $j = 0, 1, \dots, 10$. Lỗi này cũng ẩn trong câu “các số nguyên từ 15 đến 40”: hiệu $40 - 15 = 25$ đếm các khoảng cách giữa chúng, còn số các số nguyên thì nhiều hơn số khoảng cách một đơn vị.
:::

::: check chk:cnt-meaning
1. Có bao nhiêu số nguyên nằm trong phạm vi $37 \le k \le 213$?
2. Có bao nhiêu bội của 6 nằm trong $[500]$?
3. Hãy cho một song ánh từ $[50]$ tới tập các số lẻ từ 1 đến 99, cùng ánh xạ ngược của nó.
:::
