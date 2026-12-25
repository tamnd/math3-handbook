---
title: Chọn có lặp
source: content/D1-discrete-mathematics/02-permutations-combinations/03-selections-with-repetition.md
source_hash: "190ac2a7"
translator: agent
reviewed_by: ""
---

Một cửa hàng bán bánh donut thuộc 4 loại, loại nào cũng còn nhiều, và ta mua 6 chiếc. Hai hộp bánh được xem là như nhau khi chúng chứa cùng số bánh của mỗi loại, nên thứ tự không có ý nghĩa, và một loại có thể xuất hiện nhiều lần. Đây là một tổ hợp lặp, và số đếm không phải là $\binom{4}{6} = 0$, cũng không phải là $4^6$.

## Đa tập

::: definition def:multiset-selection (Tổ hợp lặp)
Cho $A$ là một tập hữu hạn và $k \ge 0$. Một **đa tập** $k$ phần tử trên $A$, hay một tổ hợp lặp chập $k$ của $A$, là một hàm $m \colon A \to \{0, 1, 2, \dots\}$ với $\sum_{a \in A} m(a) = k$. Số $m(a)$ là số bội của $a$.
:::

::: lean def:multiset-selection
:::

Một hộp bánh là một đa tập 6 phần tử trên tập 4 loại bánh: $m(a)$ là số bánh thuộc loại $a$. Ta viết một đa tập bằng cách liệt kê các phần tử theo thứ tự tăng, có lặp lại, như $\{1, 1, 3, 4, 4, 4\}$, nghĩa là $m(1) = 2$, $m(2) = 0$, $m(3) = 1$ và $m(4) = 3$. Nếu $A = [n]$, các đa tập $k$ phần tử trên $A$ chính là các nghiệm của
$$ x_1 + x_2 + \cdots + x_n = k $$ {#eq:sel-solutions}
trong các số nguyên $x_i \ge 0$, với $x_i = m(i)$. Vậy một phép đếm trả lời cả hai câu hỏi.

## Sao và vạch

Vẽ hộp $\{1, 1, 3, 4, 4, 4\}$ thành một hàng 6 ngôi sao, mỗi sao là một chiếc bánh, với 3 vạch ngăn cách các loại:
$$ \star \star \mid \; \mid \star \mid \star \star \star $$
Các sao đứng trước vạch thứ nhất thuộc loại 1, các sao giữa vạch thứ nhất và vạch thứ hai thuộc loại 2, và cứ thế. Loại 2 không có chiếc bánh nào, nên hai vạch đứng cạnh nhau. @fig:stars-bars vẽ thêm một số hộp.

::: figure fig:stars-bars {fig=d1-stars-bars width=0.9}
Ba hộp, mỗi hộp 6 chiếc bánh thuộc 4 loại, vẽ thành các hàng gồm 6 sao và 3 vạch. Vị trí của 3 vạch trong 9 vị trí xác định hộp bánh, nên có $\binom{9}{3} = 84$ hộp.
:::

::: theorem thm:stars-and-bars (Sao và vạch)
Cho $n \ge 1$ và $k \ge 0$. Số đa tập $k$ phần tử trên một tập $n$ phần tử, và cũng là số nghiệm nguyên không âm của @eq:sel-solutions, bằng
$$ \binom{n + k - 1}{k} = \binom{n + k - 1}{n - 1} . $$
:::

::: proof
Cho $(x_1, \dots, x_n)$ là một nghiệm của @eq:sel-solutions. Gửi nó tới từ độ dài $n + k - 1$ trên $\{\star, \mid\}$ gồm $x_1$ sao, một vạch, $x_2$ sao, một vạch, và cứ thế, kết thúc bằng $x_n$ sao. Từ này có $k$ sao và $n - 1$ vạch. Ngược lại, mỗi từ có $k$ sao và $n - 1$ vạch đến từ đúng một nghiệm. Trong từ đó, $x_1$ là số sao đứng trước vạch thứ nhất, $x_i$ là số sao giữa vạch thứ $i - 1$ và vạch thứ $i$, và $x_n$ là số sao đứng sau vạch cuối cùng. Vậy ánh xạ này là một song ánh. Một từ có $n - 1$ vạch trong $n + k - 1$ vị trí được xác định bởi tập con $(n-1)$ phần tử gồm các vị trí chứa vạch, nên @thm:count-combinations cho $\binom{n + k - 1}{n - 1}$ từ. Hai dạng của đáp số bằng nhau theo quy tắc phần bù $\binom{N}{j} = \binom{N}{N - j}$ của @ex:sel-complement-subsets.
:::

::: lean thm:stars-and-bars
:::

Với các chiếc bánh, $n = 4$ và $k = 6$, nên có $\binom{9}{3} = 84$ hộp. Chứng minh trên là một chứng minh song ánh theo nghĩa của Chương 1: tập khó (các hộp bánh) và tập dễ (các từ có 3 vạch) có một song ánh giữa chúng.

::: example ex:sel-dice (Ba con xúc xắc)
Gieo ba con xúc xắc cùng màu và ghi kết quả dưới dạng một đa tập các mặt, sao cho 1, 3, 3 và 3, 1, 3 là cùng một kết quả. Khi đó có $\binom{6 + 3 - 1}{3} = \binom{8}{3} = 56$ kết quả. Với ba con xúc xắc khác màu thì có $6^3 = 216$ kết quả, vì khi đó thứ tự có ý nghĩa.
:::

216 kết quả của các xúc xắc khác màu không chia đều cho 56 kết quả của các xúc xắc cùng màu. Kết quả 1, 1, 1 đến từ một lần gieo xúc xắc khác màu, còn 1, 2, 3 đến từ 6 lần gieo. Vậy ta không thể nhận được 56 bằng cách chia 216 cho $3!$, và $216 / 6 = 36$ là sai. Phép chia chỉ đúng khi mỗi lớp có cùng số phần tử, đó là giả thiết của quy tắc chia ở Mục 5.

## Nghiệm nguyên dương và cận dưới

::: corollary cor:sel-positive (Nghiệm nguyên dương)
Cho $1 \le n \le k$. Số nghiệm của @eq:sel-solutions trong các số nguyên $x_i \ge 1$ là $\binom{k - 1}{n - 1}$.
:::

::: proof
Đặt $y_i = x_i - 1$. Khi đó $x_i \ge 1$ khi và chỉ khi $y_i \ge 0$, và phương trình trở thành $y_1 + \cdots + y_n = k - n$. Ánh xạ $(x_i) \mapsto (y_i)$ là một song ánh giữa hai tập nghiệm, với ánh xạ ngược $y_i \mapsto y_i + 1$. Theo @thm:stars-and-bars, có $\binom{n + (k - n) - 1}{n - 1} = \binom{k - 1}{n - 1}$ nghiệm.
:::

::: lean cor:sel-positive
:::

Cùng một phép thế như vậy xử lý được mọi cận dưới. Hệ quả này còn có một chứng minh thứ hai: trong một hàng $k$ sao có $k - 1$ khe hở, và một nghiệm nguyên dương đặt $n - 1$ vạch vào các khe khác nhau. Cận trên thì khó hơn. @exr:sel-nonneg-solutions loại bỏ các nghiệm vi phạm một cận trên bằng phần bù, và Chương 5 xử lý nhiều cận trên cùng lúc.

::: example ex:sel-candy (Chia kẹo)
Chia 10 chiếc kẹo giống nhau cho 4 em nhỏ. Không có điều kiện gì thì có $\binom{13}{3} = 286$ cách. Nếu mỗi em được ít nhất một chiếc, có $\binom{9}{3} = 84$ cách. Nếu mỗi em được ít nhất 2 chiếc, đặt $y_i = x_i - 2$, ta được $y_1 + \cdots + y_4 = 2$, phương trình này có $\binom{5}{3} = 10$ nghiệm.
:::

::: pitfall pit:sel-identical-or-not (Giống nhau hay khác nhau)
Trước khi đếm, hãy quyết định đối tượng nào giống nhau và đối tượng nào khác nhau. Chia 10 chiếc kẹo giống nhau cho 4 em nhỏ có 286 cách. Chia 10 món đồ chơi khác nhau cho 4 em nhỏ có $4^{10} = 1\,048\,576$ cách, vì mỗi món đồ chơi chọn một em. Trong cả hai bài toán, các em nhỏ đều khác nhau. Mục 6 liệt kê mọi trường hợp.
:::

::: check chk:sel-repetition
1. Có bao nhiêu cách chọn 5 đồng xu từ một đống lớn gồm các đồng 1, 2, 5 và 10 xu?
2. Phương trình $x_1 + x_2 + x_3 = 7$ có bao nhiêu nghiệm nguyên dương?
3. Viết hộp gồm 2 chiếc bánh loại 2 và 4 chiếc bánh loại 3 (trong các loại từ 1 đến 4) dưới dạng sao và vạch.
:::
