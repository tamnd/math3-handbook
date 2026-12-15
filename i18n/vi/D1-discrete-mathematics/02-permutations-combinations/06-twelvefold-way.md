---
title: Mười hai cách đếm
source: content/D1-discrete-mathematics/02-permutations-combinations/06-twelvefold-way.md
source_hash: "00c0cf88"
translator: agent
reviewed_by: ""
---

Phần lớn các phép đếm của chương này là đặt $k$ quả bóng vào $n$ cái hộp. Một từ độ dài $k$ trên $n$ chữ cái đặt quả bóng $i$ vào hộp $w_i$. Một tập con $k$ phần tử của $[n]$ đặt $k$ quả bóng giống nhau vào $n$ hộp, mỗi hộp nhiều nhất một quả. Một hộp bánh donut đặt 6 quả bóng giống nhau (các chiếc bánh) vào 4 hộp (các loại bánh). Mục này gom các số đếm đó vào một bảng, được biết đến với tên gọi mười hai cách đếm (twelvefold way), theo G.-C. Rota [@stanley2012, Section 1.9].

## Ba câu hỏi

Cho $K$ là một tập gồm $k$ quả bóng và $N$ là một tập gồm $n$ hộp. Một cách đặt là một hàm $f \colon K \to N$, đặt quả bóng $x$ vào hộp $f(x)$. Ba câu hỏi xác định bài toán.

1. Các quả bóng khác nhau hay giống nhau?
2. Các hộp khác nhau hay giống nhau?
3. Mọi cách đặt đều được phép, hay mỗi hộp có nhiều nhất một quả bóng ($f$ là đơn ánh), hay mỗi hộp có ít nhất một quả bóng ($f$ là toàn ánh)?

Các quả bóng giống nhau nghĩa là hai cách đặt được xem là như nhau khi cách này nhận được từ cách kia bằng một hoán vị của các quả bóng. Khi đó chỉ số quả bóng trong mỗi hộp là quan trọng. Các hộp giống nhau nghĩa là hai cách đặt được xem là như nhau khi cách này nhận được từ cách kia bằng một hoán vị của các hộp. Khi đó chỉ cách các quả bóng được nhóm lại là quan trọng. Ba câu hỏi cho $2 \cdot 2 \cdot 3 = 12$ bài toán.

## Bảng đếm

@fig:twelvefold-way cho mười hai số đếm. Trong bảng, $S(k, j)$ là số cách chia một tập $k$ phần tử thành $j$ khối khác rỗng, một số Stirling loại hai. Số $p_j(k)$ đếm các cách viết $k$ thành tổng của đúng $j$ số nguyên dương, không kể thứ tự, tức là các phân hoạch của $k$ thành $j$ phần. Ký hiệu ngoặc $[k \le n]$ bằng 1 khi $k \le n$ và bằng 0 trong trường hợp ngược lại.

::: figure fig:twelvefold-way {fig=d1-twelvefold-way width=1.0}
Mười hai cách đếm: số cách đặt $k$ quả bóng vào $n$ hộp. Các hàng cho biết các quả bóng và các hộp khác nhau (D) hay giống nhau (I). Các cột cho biết mọi cách đặt đều được phép, hay mỗi hộp có nhiều nhất một quả bóng, hay mỗi hộp có ít nhất một quả bóng. Các ô tô màu được chứng minh ở Chương 1 và Chương 2; mỗi ô còn lại ghi tên chương chứng minh nó.
:::

Bảy ô đến từ chương này và Chương 1. Ở hai hàng đầu, mọi ô trừ ô toàn ánh của hàng đầu tiên đều đã được chứng minh:

- bóng khác nhau, hộp khác nhau, mọi cách đặt: các hàm từ $K$ tới $N$, có $n^k$ hàm theo @thm:count-functions;
- bóng khác nhau, hộp khác nhau, mỗi hộp nhiều nhất một quả: các đơn ánh, có $n^{\underline{k}}$ đơn ánh theo @thm:count-injections;
- bóng giống nhau, hộp khác nhau, mọi cách đặt: các đa tập $k$ phần tử trên $N$, theo @thm:stars-and-bars;
- bóng giống nhau, hộp khác nhau, mỗi hộp nhiều nhất một quả: các tập con $k$ phần tử của $N$, theo @thm:count-combinations;
- bóng giống nhau, hộp khác nhau, mỗi hộp ít nhất một quả: các nghiệm nguyên dương của $x_1 + \cdots + x_n = k$, theo @cor:sel-positive.

Hai ô $[k \le n]$ là hai ô còn lại trong bảy ô. Nếu các hộp giống nhau và mỗi hộp chứa nhiều nhất một quả bóng, mọi cách đặt trông như nhau: $k$ hộp, mỗi hộp một quả bóng, và các hộp còn lại rỗng. Vậy có một cách đặt nếu $k \le n$ và không có cách nào trong trường hợp ngược lại.

Các ô còn lại cần đến công cụ của các chương sau. Một toàn ánh từ $K$ tới $N$ chia $K$ thành $n$ khối khác rỗng $f^{-1}(y)$, mỗi khối ứng với một hộp $y$. Bỏ qua tên các hộp, ta được một phân hoạch của $K$ thành $n$ khối, và mỗi phân hoạch như thế đến từ $n!$ toàn ánh, mỗi toàn ánh ứng với một cách đặt tên cho các khối. Theo quy tắc chia, số toàn ánh là $n! \, S(k, n)$. Chương 5 đếm các toàn ánh bằng nguyên lý bao hàm và loại trừ, và từ đó tìm ra một công thức cho $S(k, n)$. Chương 8 nghiên cứu $S(k, n)$ và $p_n(k)$, còn Chương 7 tìm $p_n(k)$ bằng hàm sinh. Theo quy tắc cộng, các ô ở cột “mọi cách đặt” của hai hàng cuối bằng tổng các ô ứng với $1, 2, \dots, n$ hộp khác rỗng.

::: example ex:sel-small-table (Ba quả bóng, hai hộp)
Lấy $k = 3$ và $n = 2$. Bóng khác nhau vào hộp khác nhau: có $2^3 = 8$ cách đặt, trong đó $8 - 2 = 6$ cách không để hộp nào rỗng. Bóng giống nhau: có $\binom{4}{3} = 4$ cách đặt (3 và 0, 2 và 1, 1 và 2, 0 và 3), trong đó $\binom{2}{1} = 2$ cách là toàn ánh. Bóng khác nhau vào hộp giống nhau, mỗi hộp ít nhất một quả: một hộp chứa một quả và hộp kia chứa hai quả, nên $S(3, 2) = 3$, và quả thật $2! \cdot 3 = 6$. Bóng giống nhau và hộp giống nhau, mỗi hộp ít nhất một quả: chỉ có $3 = 2 + 1$, nên $p_2(3) = 1$.
:::

::: pitfall pit:sel-which-cell (Tìm ô trước)
Một bài toán bằng lời hiếm khi nói đến “quả bóng” và “hộp”. Hãy quyết định cái gì đóng vai trò nào, rồi trả lời ba câu hỏi, và chỉ khi đó mới tính toán. “Chia 5 chiếc kẹo giống nhau cho 3 em nhỏ” có bóng giống nhau và hộp khác nhau. “Chia 6 người thành 2 đội không có tên” có bóng khác nhau và hộp giống nhau, mỗi hộp ít nhất một quả.
:::

::: check chk:sel-twelvefold
1. Ô nào đếm số cách bỏ 4 lá thư khác nhau vào 3 hộp thư khác nhau, sao cho không hộp thư nào rỗng?
2. Ô nào đếm số cách chia 8 đồng xu giống nhau cho 3 người? Hãy tính nó.
3. Dùng bảng để đếm số cách đặt 4 quả bóng giống nhau vào 4 hộp giống nhau, mỗi hộp nhiều nhất một quả.
:::
