---
title: Bài tập
source: content/D1-discrete-mathematics/16-asymptotics/exercises.md
source_hash: "9c7768b0"
translator: agent
reviewed_by: ""
---

::: exercise exr:asy-order {level=1}
Sắp xếp các hàm sau theo tốc độ tăng, từ chậm nhất đến nhanh nhất. Giải thích mỗi bước bằng @prop:growth-hierarchy và @thm:big-o-rules.
$$ n \log_2 n, \quad 10^6 n, \quad 2^{n/2}, \quad (\log_2 n)^{10}, \quad n^{3/2}, \quad 3^n, \quad \frac{n^2}{\log_2 n}, \quad n! $$
:::

::: exercise exr:asy-constants {level=1}
Chứng minh mỗi khẳng định với các hằng số $C$ (hoặc $c$) và $n_0$ cụ thể.

1. $5n^3 - 2n^2 + 100 = O(n^3)$.
2. $n^2 - 10 n = \Omega(n^2)$.
3. $\sqrt{n} + \log_2 n = O(\sqrt{n})$. (Trước hết hãy chỉ ra rằng $\log_2 n \le \sqrt{n}$ với $n \ge 64$.)
4. $(n + 1)^5 = \Theta(n^5)$.
5. $2^{n+10} = O(2^n)$, nhưng $4^n$ không là $O(2^n)$.
:::

::: exercise exr:asy-count-loops {level=1}
Đếm chính xác số lượt qua dòng trong cùng của mỗi chương trình, như một hàm của $n$, và cho kết quả dưới dạng $\Theta$.

```text
(a) for i = 1, ..., n:
        for j = 1, ..., i:
            for k = 1, ..., j:
                count
(b) m = n
    while m > 1:
        m = floor(m / 2)
        count
(c) for i = 1, ..., n:
        j = 1
        while j < i:
            j = 2 * j
            count
```

Với (c), một cận $O(n \log n)$ là đủ; sau đó hãy chỉ ra rằng nó cũng là $\Omega(n \log n)$.
:::

::: exercise exr:asy-dijkstra-run {level=1}
Chạy thuật toán Dijkstra từ $s$ trên đồ thị có các đỉnh $s, a, b, c, d$ và các trọng số $w(sa) = 7$, $w(sb) = 2$, $w(sc) = 6$, $w(ab) = 3$, $w(bc) = 4$, $w(ad) = 2$, $w(cd) = 5$. Liệt kê các đỉnh theo thứ tự chúng được hoàn tất, cùng với $D$ và $P$ của mỗi đỉnh, và vẽ cây các đường đi ngắn nhất.
:::

::: exercise exr:asy-big-o-rules {level=1}
Chứng minh @thm:big-o-rules từ @def:big-o. Bắt đầu từ các hằng số $C_1, n_1$ cho $f_1$ và $C_2, n_2$ cho $f_2$, và dùng $N = \max(n_1, n_2)$. Trong quy tắc 1, tại sao hằng số $|a|$ không phải lúc nào cũng đủ?
:::

::: exercise exr:asy-binary-cost {level=2}
Gọi $R(n)$ là số vòng lớn nhất mà tìm kiếm nhị phân thực hiện trên một danh sách đã sắp xếp có độ dài $n$.

1. Chứng minh rằng một lần tìm một số $x < a_0$ mất đúng $\lfloor \log_2 n \rfloor + 1$ vòng. Vậy $R(n) = \lfloor \log_2 n \rfloor + 1$, và cận của @prop:asy-binary-search là chính xác.
2. Cho $n = 2^k - 1$. Chứng minh rằng mọi lần tìm một số không có trong danh sách đều mất đúng $k$ vòng.
3. Với $n = 16$, một lần tìm một số $x$ lớn hơn mọi phần tử mất bao nhiêu vòng? Giải thích vì sao hai phía hành xử khác nhau.
:::

::: exercise exr:asy-insertion-invariant {level=2}
Xét lượt của sắp xếp chèn với một $i$ cố định, và gọi $b_0 \le b_1 \le \dots \le b_{i-1}$ là các giá trị của $a_0, \dots, a_{i-1}$ trước lượt đó. Chứng minh rằng vòng lặp trong của các dòng 3 và 4 có bất biến sau: trước mỗi lần kiểm tra ở dòng 3,

- $a_0, \dots, a_{j-1}$ là $b_0, \dots, b_{j-1}$,
- $a_{j+1}, \dots, a_i$ là $b_j, \dots, b_{i-1}$, và mỗi số trong chúng lớn hơn $x$.

Suy ra rằng, khi vòng lặp dừng, mọi số trong $a_0, \dots, a_{j-1}$ đều không quá $x$, và dòng 5 làm cho $a_0, \dots, a_i$ được sắp xếp. Vì sao vòng lặp trong dừng?
:::

::: exercise exr:asy-merge-proof {level=2}
Chứng minh @lem:asy-merge. Chứng minh rằng vòng lặp giữ bất biến sau: đầu ra đã được sắp xếp, và phần tử cuối của nó không quá $x_i$ (nếu $i < p$) và không quá $y_j$ (nếu $j < q$). Sau đó đếm các phép so sánh.
:::

::: exercise exr:asy-merge-count {level=2}
1. Chứng minh rằng việc trộn hai danh sách đã sắp xếp có độ dài $p$ và $q$ cần ít nhất $\min(p, q)$ phép so sánh, và tìm các danh sách mà việc trộn chúng cần đúng $\min(p, q)$ phép so sánh.
2. Suy ra rằng sắp xếp trộn thực hiện ít nhất $\frac{n}{2} \log_2 n$ phép so sánh trên mọi danh sách có độ dài $n = 2^k$. Vậy số phép so sánh của nó là $\Theta(n \log n)$ với mọi đầu vào, không chỉ trong trường hợp xấu nhất.
3. Tìm một danh sách có độ dài 4 mà trên đó sắp xếp trộn thực hiện 5 phép so sánh, và một danh sách mà trên đó nó thực hiện 4 phép so sánh.
:::

::: exercise exr:asy-harmonic {level=2}
1. Chứng minh rằng $\frac{1}{2} \le H_{2n} - H_n \le 1$ với $n \ge 1$, bằng cách so sánh mỗi số hạng với $1/(2n)$ và $1/n$.
2. Dùng @prop:harmonic-log để chỉ ra rằng $H_n \ge 10$ với $n \ge 22\,026$, và $H_n < 10$ với $n \le 8103$. Dùng $e^9 \approx 8103.1$ và $e^{10} \approx 22\,026.5$.
3. Một chương trình chạy `for k = 1, ..., n: for j = k, 2k, 3k, ... up to n: count`. Chứng minh rằng số lần đếm là $\sum_{k=1}^{n} \lfloor n/k \rfloor$, và số này là $\Theta(n \log n)$.
:::

::: exercise exr:asy-master-apply {level=2}
Giải mỗi hệ thức truy hồi bằng @thm:master-theorem, với $n$ là một lũy thừa của $b$, hoặc giải thích vì sao định lý không áp dụng được.

1. $T(n) = 3 T(n/3) + n$.
2. $T(n) = 2 T(n/4) + 1$.
3. $T(n) = 2 T(n/4) + \sqrt{n}$.
4. $T(n) = 16 T(n/4) + n$.
5. $T(n) = 2 T(n/2) + n^3$.
6. $T(n) = T(n - 1) + n$.

Với phần 3, số mũ $d = 1/2$ không phải là số nguyên; hãy kiểm tra rằng chứng minh của định lý vẫn đúng.
:::

::: exercise exr:asy-dijkstra-negative {level=2}
1. Trong đồ thị của @pit:asy-negative-weights, cộng 2 vào mỗi trọng số, để mọi trọng số đều không âm. Tìm các đường đi ngắn nhất từ $s$ trong đồ thị mới. Chúng có là các đường đi ngắn nhất trong đồ thị cũ không?
2. Chỉ ra bằng một ví dụ rằng việc cộng cùng một hằng số vào mọi trọng số có thể thay đổi đường đi nào từ $s$ đến $t$ là ngắn nhất, ngay cả khi mọi trọng số đều dương.
3. Chứng minh rằng thuật toán Dijkstra hoàn tất các đỉnh theo thứ tự khoảng cách của chúng: nếu $u$ được hoàn tất trước $v$, thì $d_w(s, u) \le d_w(s, v)$.
:::

::: exercise exr:asy-growth-proof {level=2}
Chứng minh @prop:growth-hierarchy.

1. Viết $c = 1 + h$ với $h > 0$, và chặn dưới $c^n$ bằng số hạng $\binom{n}{k+1} h^{k+1}$ của khai triển nhị thức.
2. Với một số nguyên $m \ge 2c$, so sánh $c^n / n!$ với $(1/2)^{n-m}$.
3. Đặt $m = \lfloor \log_2 n \rfloor$ và dùng phần 1 với $c = 2$.

Sau đó chứng minh rằng mỗi hàm của danh sách tăng nhanh hơn hàm đứng trước nó.
:::

::: exercise exr:asy-master-all-n {level=2}
Chứng minh @cor:asy-master-all-n. Gọi $g$ là hàm trong kết luận, và tìm một hằng số $M$ với $g(bn) \le M g(n)$ khi $n \ge b$. Sau đó so sánh $T(n)$ với $T(b^k)$ và $T(b^{k+1})$, trong đó $b^k \le n < b^{k+1}$.
:::

::: exercise exr:asy-dijkstra-invariant {level=2}
Hoàn thành chứng minh của @thm:dijkstra-correct.

1. Chứng minh rằng (I3) đúng sau vòng mà trong đó $u$ được thêm vào $F$. Lấy một $(F \cup \{u\})$-hành trình ngắn nhất $W$ từ $s$ đến $v$, và xét đỉnh đứng trước $v$ trên $W$.
2. Chứng minh rằng $D(v) = d_w(s, v)$ với mọi đỉnh $v$ khi vòng lặp dừng, và rằng hành trình ngược từ $v$ theo $P$ đến được $s$ và cho một đường đi ngắn nhất.
:::

::: exercise exr:asy-timing {level=2 compute=true}
Phép thử `TestTiming` trong `examples/D1/sorting` đo thời gian của cả hai cách sắp xếp trên các danh sách ngẫu nhiên. Hãy chạy nó bằng `go test -run TestTiming -v ./D1/sorting` trên máy tính của bạn.

1. Ghi lại các thời gian, và khớp các số mũ bằng `FitExponent`. So sánh chúng với các độ dốc 2.09 và 0.98 của @fig:timing-plot.
2. Từ thời gian của bạn cho sắp xếp chèn tại $n = 128\,000$, hãy dự đoán thời gian của nó tại $n = 10^6$ theo tốc độ tăng $n^2$. Sau đó đo nó. Máy chủ của chúng tôi mất 6 phút 54 giây. Điều gì có thể gây ra sự khác biệt giữa dự đoán và phép đo?
3. Đổi đầu vào thành một danh sách theo thứ tự tăng, và thành một danh sách theo thứ tự giảm, rồi đo lại thời gian của cả hai cách sắp xếp. Giải thích các kết quả bằng @prop:asy-insertion-cost.
:::

::: exercise exr:asy-lean {level=2 lean=true}
Thư viện của Lean định nghĩa sắp xếp trộn trên danh sách là `List.mergeSort`, hàm này nhận một danh sách và một hàm so sánh `le : α → α → Bool`. Hãy chứng minh rằng sắp xếp trộn trên các số tự nhiên sắp xếp một danh sách và giữ nguyên các phần tử của nó:

```lean
example (l : List ℕ) :
    (l.mergeSort fun x y => decide (x ≤ y)).SortedLE ∧
    (l.mergeSort fun x y => decide (x ≤ y)).Perm l := by
  sorry
```

Dùng `List.sortedLE_mergeSort` và `List.mergeSort_perm`. Sau đó tính `#eval [5, 2, 4, 6, 1, 3].mergeSort (fun x y => decide (x ≤ y))`. Mỗi sự kiện trong hai sự kiện của thư viện phát biểu phần nào của @thm:merge-sort-correct?
:::

::: lean exr:asy-lean
:::

::: exercise exr:asy-master-general {level=3}
Cho $a \ge 1$ và $b \ge 2$ là các số nguyên và $d \ge 0$ là một số thực. Cho $T(1) \ge 0$ và $T(n) = a \, T(n/b) + f(n)$ với các lũy thừa $n$ của $b$, trong đó $c_1 n^d \le f(n) \le c_2 n^d$ với mọi $n \ge 1$, với các hằng số $0 < c_1 \le c_2$. Chứng minh rằng ba kết luận của @thm:master-theorem vẫn đúng. (So sánh $T$ với các nghiệm $T_1$ và $T_2$ của các hệ thức truy hồi trong đó $f$ được thay bằng $c_1 n^d$ và bằng $c_2 n^d$.)
:::

::: exercise exr:asy-sorting-average {level=3}
1. Cho một cây nhị phân có $N \ge 1$ lá, và gọi $S$ là tổng các độ sâu của các lá của nó. Chứng minh rằng $S \ge N \log_2 N$. (Dùng quy nạp theo số đỉnh của cây. Nếu gốc có các cây con với $N_1$ và $N_2$ lá, thì $S = S_1 + S_2 + N$. Dùng $x \log_2 x + (N - x) \log_2 (N - x) \ge N \log_2 (N/2)$ với $0 < x < N$, điều này suy ra từ tính lồi của $x \log_2 x$.)
2. Suy ra rằng mọi thuật toán sắp xếp bằng so sánh thực hiện trung bình ít nhất $\log_2 n!$ phép so sánh trên $n!$ thứ tự của $n$ số phân biệt, nên trung bình là $\Omega(n \log n)$.
3. Với $n = 3$, cận này là $\log_2 6 \approx 2.58$. Tìm số phép so sánh trung bình của sắp xếp chèn trên 6 thứ tự, dùng @fig:decision-tree.
:::

::: exercise exr:asy-akra-bazzi {level=4}
Định lý Akra và Bazzi [@akra1998] giải các hệ thức truy hồi với các phần có kích thước khác nhau. Ở một dạng đơn giản: cho $T(n) = \sum_{i=1}^{k} a_i \, T(b_i n) + g(n)$ với $a_i > 0$, $0 < b_i < 1$ và $g(n) = \Theta(n^d)$, $d \ge 0$, với cách làm tròn và các giá trị ban đầu thích hợp. Gọi $p$ là số thực thỏa mãn $\sum_i a_i b_i^p = 1$. Khi đó
$$ T(n) = \Theta\Bigl( n^p \Bigl( 1 + \int_1^n \frac{g(u)}{u^{p+1}} \, du \Bigr) \Bigr) . $$

1. Chứng minh rằng định lý thợ, với $k = 1$, $a_1 = a$ và $b_1 = 1/b$, là một trường hợp đặc biệt: tính $p$ và tích phân trong ba trường hợp.
2. Áp dụng định lý cho $T(n) = T(n/3) + T(2n/3) + n$. Chứng minh rằng $p = 1$, và suy ra $T(n) = \Theta(n \log n)$.
3. Không dùng định lý, hãy chứng minh $T(n) = O(n \log n)$ cho hệ thức truy hồi này bằng quy nạp mạnh, với phiên bản $T(n) = T(\lfloor n/3 \rfloor) + T(n - \lfloor n/3 \rfloor) + n$ có $T(1) = T(2) = 1$. Thử cận $T(n) \le C n \log_2 n$ với $n \ge 2$. Kiểm tra nó trực tiếp với $n \le 7$, và với $n \ge 8$ hãy dùng $\lfloor n/3 \rfloor \ge 2$ và $n - \lfloor n/3 \rfloor \le 3n/4$. Những giá trị nào của $C$ thỏa mãn?
4. Vẽ cây các lời gọi của $T(n)$ đến độ sâu 3, với khối lượng công việc của mỗi tầng. Vì sao mỗi tầng làm nhiều nhất $n$ công việc, và vì sao có khoảng $\log_{3/2} n$ tầng?
:::

## Cùng trao đổi

- Bảng của @sec:comparing-growth cho thấy $2^n$ bước là vô dụng với $n = 100$ trên mọi máy. Hãy thảo luận xem một máy tính nhanh hơn hay một thuật toán tốt hơn giúp ích nhiều hơn, lấy sắp xếp chèn và sắp xếp trộn làm ví dụ.
- Trường hợp xấu nhất là một sự bảo đảm, nhưng phần lớn các đầu vào không phải là xấu nhất. Hãy thảo luận khi nào trường hợp trung bình là thước đo tốt hơn, và vì sao nó cần một xác suất trên các đầu vào.
- Phần lớn các nhà nghiên cứu tin rằng P khác NP, nhưng chưa ai chứng minh được điều đó. Hãy thảo luận việc một lĩnh vực toán học chấp nhận một giả thuyết làm giả định làm việc có nghĩa là gì, và điều gì có thể thay đổi nếu giả thuyết đó sai.
