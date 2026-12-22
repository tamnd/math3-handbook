---
title: Bài tập
source: content/D2-combinatorics/05-partition-identities/exercises.md
source_hash: "8599cf8e"
translator: agent
reviewed_by: ""
---

::: exercise exr:ptid-partitions-of-seven {level=1}
1. Liệt kê các phân hoạch của 7 thành các phần phân biệt và các phân hoạch của 7 thành các phần lẻ.
2. Áp dụng ánh xạ $G_2$ của Glaisher và ánh xạ của Sylvester cho mỗi phân hoạch thành các phần lẻ. Hai ánh xạ có trùng nhau trên phân hoạch nào không?
3. Với mỗi ảnh của ánh xạ của Sylvester, đếm các dãy liền, và so sánh với số các phần khác nhau.
:::

::: exercise exr:ptid-small-numbers {level=1 compute=true}
1. Tính $p(n)$ với $n \le 15$ bằng @eq:ptid-euler-recurrence, bắt đầu từ $p(0) = 1$.
2. Chạy `Numbers` của `examples/D2/partitions` với $n = 15$ và so sánh.
3. Phần 1 cần bao nhiêu phép cộng và phép trừ? So sánh với số phép tính của @alg:partition-numbers.
:::

::: exercise exr:ptid-durfee-small {level=1}
1. Tìm hình vuông Durfee của $5 + 5 + 2$, $4 + 4 + 4 + 4$, $7 + 1 + 1 + 1$ và $3 + 3 + 2 + 1$.
2. Dùng chứng minh của @thm:ptid-durfee để đếm các phân hoạch của 9 có hình vuông Durfee cạnh 2.
:::

::: exercise exr:ptid-at-most-k {level=2 lean=true}
Cho $p_{\le k}(n)$ là số phân hoạch của $n$ thành nhiều nhất $k$ phần.

1. Chứng minh $p_{\le 2}(n) = \lfloor n/2 \rfloor + 1$.
2. Tính $p_{\le 3}(n)$ với $n \le 12$ từ @eq:ptid-at-most-k-parts.
3. Kiểm tra rằng $p_{\le 3}(n)$ là số nguyên gần $(n + 3)^2/12$ nhất với $n \le 12$.
:::

::: lean exr:ptid-at-most-k
:::

::: exercise exr:ptid-twice {level=2}
1. Chứng minh rằng các phân hoạch của $n$ trong đó không phần nào xuất hiện quá hai lần nhiều như các phân hoạch của $n$ không có phần nào chia hết cho 3.
2. Liệt kê cả hai loại với $n = 6$, và áp dụng $G_3$ của @thm:ptid-glaisher cho mỗi phân hoạch không có phần nào chia hết cho 3.
3. Tìm hàm sinh của các phân hoạch trong đó không phần nào xuất hiện quá hai lần, dưới dạng một tích các thừa số $1 + q^j + q^{2j}$ và dưới dạng một thương của các ký hiệu $q$-Pochhammer.
:::

::: exercise exr:ptid-franklin-twelve {level=2 compute=true}
1. Liệt kê 15 phân hoạch của 12 thành các phần phân biệt.
2. Áp dụng phép đối hợp Franklin $\varphi$ cho mỗi phân hoạch, và ghép chúng thành cặp. Phân hoạch nào được giữ cố định?
3. Kiểm tra kết quả bằng `Franklin` của `examples/D2/partitions`, và bằng hệ số của $q^{12}$ trong @eq:ptid-pentagonal.
:::

::: exercise exr:ptid-sigma-small {level=2 compute=true}
1. Tính $\sigma(n)$ với $n \le 10$ bằng @eq:ptid-sigma-recurrence.
2. Kiểm tra mỗi giá trị bằng cách liệt kê các ước.
3. Viết một chương trình tính $\sigma(n)$ với $n \le 1000$ bằng hệ thức truy hồi, và so sánh nó với các tổng ước.
:::

::: exercise exr:ptid-pentagonal-dots {level=2}
1. Chứng minh rằng $n$ là một số ngũ giác mở rộng đúng khi $24n + 1$ là bình phương của một số nguyên nguyên tố cùng nhau với 6.
2. Dùng phần 1 để xác định xem 70, 80 và 100 có phải là các số ngũ giác mở rộng không.
3. Đếm các chấm của @fig:ptid-pentagonal-numbers theo từng lớp, và chứng minh rằng ngũ giác chỉ số $k$ thêm $3k - 2$ chấm.
:::

::: exercise exr:ptid-franklin-full {level=3 lean=true}
Hoàn thành chứng minh của @prop:ptid-franklin-involution. Cho $\lambda$ có các phần phân biệt, với $s > t$, và không có đồng thời $t = r$ và $s = t + 1$. Cho $\mu$ là kết quả của bước B.

1. Chứng tỏ rằng $\mu$ có các phần phân biệt, rằng đáy của nó là $t$ và rằng đường dốc của nó ít nhất bằng $t$.
2. Chứng tỏ rằng bước A áp dụng được cho $\mu$ và cho lại $\lambda$.
3. Kết luận rằng $\varphi$ là một phép đối hợp, và từ đó chứng minh @thm:ptid-pentagonal.
:::

::: exercise exr:ptid-gauss {level=3 lean=true}
1. Suy ra cả hai đẳng thức của @cor:ptid-gauss-identities từ @thm:ptid-triple-product, kiểm tra từng bước của chứng minh.
2. Đọc đẳng thức thứ nhất như một mệnh đề về phân hoạch: hệ số của $q^n$ trong $(q; q)_\infty / (-q; q)_\infty$ là một số đếm có dấu các cặp phân hoạch. Mô tả các cặp và các dấu.
3. Đặt $x = q$ trong @eq:ptid-triple-product, và chứng tỏ rằng kết quả là đẳng thức thứ hai của @eq:ptid-gauss với $q^2$ thay cho $q$.
:::

::: exercise exr:ptid-sylvester-bijection {level=3}
Cho $d_1 > d_2 > \dots > d_r \ge 1$ là một phân hoạch thành các phần phân biệt.

1. Dựng một phân hoạch $\lambda$ thành các phần lẻ với $S(\lambda) = d$, bằng quy nạp theo $r$, không dùng số đếm của @thm:odd-equals-distinct. Dùng các công thức trong chứng minh của @thm:ptid-sylvester, và kiểm tra rằng chúng cho các phần lẻ theo thứ tự giảm dần.
2. Suy ra một chứng minh thứ hai của @thm:odd-equals-distinct.
3. Tìm mọi phân hoạch thành các phần lẻ có ảnh qua $S$ chỉ có một dãy liền.
:::

::: exercise exr:ptid-self-conjugate {level=3}
Một phân hoạch là tự liên hợp khi $\lambda' = \lambda$ (@ex:ptn-self-conjugate).

1. Cắt một phân hoạch tự liên hợp tại hình vuông Durfee cạnh $d$ của nó, và chứng minh rằng các phân hoạch tự liên hợp có chuỗi $\sum_{d \ge 0} q^{d^2} / (q^2; q^2)_d$.
2. Dùng song ánh của @exr:ptn-self-conjugate để chứng minh rằng cùng chuỗi đó bằng $(-q; q^2)_\infty$.
3. Đếm các phân hoạch tự liên hợp của $n$ với $n \le 12$.
:::

::: exercise exr:ptid-durfee-rectangle {level=3}
Cho $k \ge 0$. Hình chữ nhật Durfee của một phân hoạch $\lambda$ là hình chữ nhật lớn nhất gồm $b$ hàng và $b + k$ cột ở góc trên bên trái của biểu đồ của nó.

1. Chứng minh @eq:ptid-durfee-rectangle bằng cách cắt mỗi phân hoạch tại hình chữ nhật Durfee của nó, như trong chứng minh của @thm:ptid-durfee.
2. So sánh phép cắt với ánh xạ của Wright cho cùng $k$, và chứng tỏ rằng chúng cho cùng $b$.
3. Kiểm tra @eq:ptid-durfee-rectangle với $k = 1$ đến $q^{10}$.
:::

::: exercise exr:ptid-no-part-one {level=4 source=franklin1881}
Ghi chú của Franklin chứng minh @thm:ptid-pentagonal bằng các bước của @sec:ptid-pentagonal [@franklin1881].

1. Cho $c_n$ là số phân hoạch của $n$ thành một số chẵn phần phân biệt, mọi phần ít nhất bằng 2, trừ số phân hoạch thành một số lẻ phần như vậy. Chứng minh rằng $\sum_n c_n q^n = (q; q)_\infty / (1 - q)$.
2. Suy ra rằng $c_n = (-1)^k$ khi $k(3k + 1)/2 \le n < (k + 1)(3k + 2)/2$ với một $k \ge 0$ nào đó, và $c_n = 0$ với các $n$ khác.
3. Phép đối hợp Franklin không biến các phân hoạch này thành chính chúng. Tìm các phân hoạch có các phần phân biệt, mọi phần ít nhất bằng 2, mà $\varphi$ gửi thành một phân hoạch có phần 1.
:::

::: exercise exr:ptid-wright-proof {level=4 source=wright1965}
Bài báo của Wright trình bày song ánh của @lem:ptid-wright trong một trang [@wright1965].

1. Chứng minh rằng ánh xạ ngược trong chứng minh của @lem:ptid-wright cho các tập $A$ và $B$ có kích thước đúng, và rằng hai ánh xạ là ngược của nhau.
2. Với $k = 0$, chứng tỏ rằng cặp $(A, B)$ là cặp các hàng của ký hiệu Frobenius. Cho $d$ là cạnh của hình vuông Durfee và $i \le d$. Chứng tỏ rằng $B_i$ là số ô ở bên phải ô $(i, i)$ trong hàng của nó, và $A_i - 1$ là số ô bên dưới nó trong cột của nó.
3. Kiểm tra cả hai vế của @eq:ptid-triple-wright tại $x = -1$.
:::

::: exercise exr:ptid-sudler {level=4 source=sudler1966}
Sudler đưa ra thêm hai chứng minh của tích ba bằng cách đếm các phân hoạch [@sudler1966].

1. Khai triển tích $\prod_{n \ge 1} (1 + x q^{2n-1})(1 + x^{-1} q^{2n-1})$ thành một tổng trên các cặp $(A, B)$ các tập số lẻ, và tìm trọng số của mỗi cặp.
2. Chứng minh trực tiếp @eq:ptid-triple-product. Tìm một song ánh từ các cặp với $|A| - |B| = k$ đến các phân hoạch $\mu$ thành các phần chẵn, sao cho $\Sigma A + \Sigma B = |\mu| + k^2$.
3. So sánh ánh xạ của bạn với một ánh xạ của Sudler.
:::

::: exercise exr:ptid-rogers {level=4 compute=true source=rogers1893}
Rogers chứng minh các đẳng thức của @thm:ptid-rogers-ramanujan năm 1893 [@rogers1893]. Cho $F(x) = \sum_{k \ge 0} x^k q^{k^2} / (q)_k$, để các vế trái là $F(1)$ và $F(q)$.

1. Chứng minh $F(x) - F(xq) = x q F(x q^2)$.
2. Suy ra $F(1) - F(q) = q F(q^2)$, và đọc nó như một mệnh đề về các phân hoạch có các phần hơn kém nhau ít nhất 2.
3. Chạy `RogersRamanujan` của `examples/D2/partitions` với $N = 200$, và mở rộng phép kiểm tra đến $N = 500$ với các số nguyên 64 bit. Chúng có đủ không?
:::

::: exercise exr:ptid-macmahon-mod-six {level=4 compute=true source=pak2006}
1. Chứng minh rằng các phân hoạch của $n$ trong đó không phần nào xuất hiện đúng một lần nhiều như các phân hoạch của $n$ thành các phần không đồng dư với $\pm 1$ theo modulo 6.
2. Kiểm tra phần 1 bằng máy với $n \le 30$.
3. Tìm một song ánh giữa hai lớp. Bài khảo sát [@pak2006] mô tả nhiều song ánh loại này và các phương pháp đằng sau chúng.
:::
