---
title: Lời giải
source: content/D2-combinatorics/05-partition-identities/solutions.md
source_hash: "b55a2141"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ptid-generating-functions
1. Vì $\lambda_3 = 3 \ge 3$ và $\lambda_4 = 3 < 4$, hình vuông Durfee có cạnh 3. Bên phải nó có $6 - 3$ và $4 - 3$ ô, phân hoạch $3 + 1$. Bên dưới nó là các phần $3 + 1$.
2. Số hạng $d = 1$ là $q/(1 - q)^2$, với hệ số 5 tại $q^5$. Số hạng $d = 2$ là $q^4/(q)_2^2$, và $1/(q)_2^2 = 1 + 2q + \dots$ cho 2. Tổng là $7 = p(5)$.
3. Các phần là $1, 4, 7, \dots$, nên chuỗi là $\prod_{n \ge 0} 1/(1 - q^{3n+1}) = 1/(q; q^3)_\infty$.
:::

::: answer chk:ptid-bijections
1. Phần 3 xuất hiện $4 = 2^2$ lần và trở thành 12, nên $G_2$ cho $12 + 1$. Phần 2 xuất hiện $4 = 1 + 1 \cdot 3$ lần, nên $G_3$ cho $6 + 2$.
2. Ở đây $\ell = 3$, $m_1 = 1$ và $\ell_3 = 3$, nên $d_1 = 4$ và $d_2 = 3$. Phần còn lại là $1 + 1$, cho $d_3 = 2$. Ảnh $4 + 3 + 2$ có một dãy liền, và $3 + 3 + 3$ có một phần khác nhau.
3. Ở đây $S(\lambda^-) = 3$, nên $\lambda^- = 1 + 1 + 1$ có 3 phần. Khi đó $m_1 = 4 - 3 = 1$, và $\lambda$ có $5 - 4 - 1 = 0$ phần bằng 1. Vậy $\lambda = 3 + 3 + 3 + 3$.
:::

::: answer chk:ptid-pentagonal
1. Cùng các dấu: $0 (+)$, $1, 2 (-)$, $5, 7 (+)$, $12, 15 (-)$, $22, 26 (+)$, $35, 40 (-)$.
2. Với $9 + 8 + 7 + 2$, $s = 2 \le t = 3$, nên bước A cho $10 + 9 + 7$. Ở đó $s = 7 > t = 2$, và bước B cho lại $9 + 8 + 7 + 2$.
3. $22 = 4 \cdot 11/2$ với $k = 4$, nên điểm bất động là $7 + 6 + 5 + 4$, với dấu $(-1)^4 = +1$.
:::

::: answer chk:ptid-recurrence
1. $p(13) = p(12) + p(11) - p(8) - p(6) + p(1) = 77 + 56 - 22 - 11 + 1 = 101$.
2. Các số ngũ giác mở rộng dương đến 100 là $k(3k \mp 1)/2$ với $k = 1, \dots, 8$, số cuối cùng là $100 = 8 \cdot 25/2$. Vậy có 16 số hạng.
3. $\sigma(13) = \sigma(12) + \sigma(11) - \sigma(8) - \sigma(6) + \sigma(1) = 28 + 12 - 15 - 12 + 1 = 14 = 1 + 13$.
:::

::: answer chk:ptid-triple-product
1. Ở đây $a = 2$, $b = 1$ và $k = 1$. Khi đó $\alpha = (3 - 2, 1 - 1) = (1)$ và $\beta = (0)$. Hình chữ nhật là một hàng 2 ô, và $\alpha' = (1)$ nằm bên dưới: $\lambda = 2 + 1$. Trọng số là $4 = 3 + 1 \cdot 2/2$.
2. $f(1) = 2$, $f(2) = -1$ và $f(3) = -3$, nên $b = 2$ và $a = 1$. Khi đó $\beta = (2, 0)$, $B = \{3, 0\}$, và $\alpha$ rỗng, $A = \{1\}$. Kiểm tra: $1 + 3 + 0 = 4 = |\lambda| + 0$.
3. $(q; q)_\infty / (-q; q)_\infty = 1 - 2q + 2q^4 + \dots$, với các hệ số bằng không tại $q^2$ và $q^3$, như @eq:ptid-gauss nói.
:::

::: answer chk:ptid-rogers-ramanujan
1. Các phần hơn kém nhau ít nhất 2: $10$, $9 + 1$, $8 + 2$, $7 + 3$, $6 + 4$, $6 + 3 + 1$. Các phần thuộc $\{1, 4, 6, 9\}$: $9 + 1$, $6 + 4$, $6 + 1 + 1 + 1 + 1$, $4 + 4 + 1 + 1$, $4$ cùng sáu phần 1, và mười phần 1. Mỗi loại có sáu phân hoạch.
2. Các phần ít nhất bằng 2 và hơn kém nhau ít nhất 2: $10$, $8 + 2$, $7 + 3$, $6 + 4$. Các phần thuộc $\{2, 3, 7, 8\}$: $8 + 2$, $7 + 3$, $3 + 3 + 2 + 2$, $2 + 2 + 2 + 2 + 2$. Mỗi loại có bốn phân hoạch.
3. Số hạng $k = 1$ cho 1, số hạng $k = 2$ cho 3 phân hoạch của 5 thành các phần nhiều nhất bằng 2, và số hạng $k = 3$ cho 1. Tổng là 5.
:::

## Bài tập

::: solution exr:ptid-partitions-of-seven
1. Các phần phân biệt: $7$, $6 + 1$, $5 + 2$, $4 + 3$, $4 + 2 + 1$. Các phần lẻ: $7$, $5 + 1 + 1$, $3 + 3 + 1$, $3 + 1 + 1 + 1 + 1$, và bảy phần 1.
2. $G_2$ gửi chúng thành $7$, $5 + 2$, $6 + 1$, $4 + 3$, $4 + 2 + 1$. Ánh xạ của Sylvester gửi chúng thành $4 + 3$, $5 + 2$, $4 + 2 + 1$, $6 + 1$, $7$. Chúng trùng nhau trên $5 + 1 + 1$.
3. Các ảnh $4 + 3$, $5 + 2$, $4 + 2 + 1$, $6 + 1$, $7$ có $1, 2, 2, 2, 1$ dãy liền, và các phân hoạch có $1, 2, 2, 2, 1$ phần khác nhau.
:::

::: solution exr:ptid-small-numbers
1. $p(0), \dots, p(15) = 1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42, 56, 77, 101, 135, 176$.
2. `Numbers(15)` cho cùng danh sách.
3. Giá trị $p(m)$ có một số hạng ứng với mỗi số ngũ giác mở rộng dương đến $m$. Với $m = 1, \dots, 15$, các số số hạng này là $1, 2, 2, 2, 3, 3, 4, 4, 4, 4, 4, 5, 5, 5, 6$, có tổng 54. Vậy phần 1 cần $54 - 15 = 39$ phép cộng và phép trừ. @alg:partition-numbers thực hiện $15 + 14 + \dots + 1 = 120$ phép cộng.
:::

::: solution exr:ptid-durfee-small
1. Các cạnh là 2, 4, 1 và 2.
2. Các phân hoạch với $d = 2$ gồm một hình vuông 4 ô, một phân hoạch $\alpha$ có nhiều nhất 2 phần và một phân hoạch $\beta$ có các phần nhiều nhất bằng 2, với $|\alpha| + |\beta| = 5$. Một số $m$ có $\lfloor m/2 \rfloor + 1$ phân hoạch mỗi loại, nên số đếm là $\sum_{m=0}^{5} c_m c_{5-m}$ với $c = 1, 1, 2, 2, 3, 3$, tức là $3 + 3 + 4 + 4 + 3 + 3 = 20$.
:::

::: solution exr:ptid-at-most-k
1. Theo phép liên hợp, đếm các phân hoạch có các phần nhiều nhất bằng 2. Một phân hoạch như vậy được xác định bởi số $j$ các phần bằng 2 của nó, với $0 \le j \le \lfloor n/2 \rfloor$.
2. $p_{\le 3}(0), \dots, p_{\le 3}(12) = 1, 1, 2, 3, 4, 5, 7, 8, 10, 12, 14, 16, 19$.
3. Các giá trị $(n + 3)^2/12$ là $0.75, 1.33, 2.08, 3, 4.08, 5.33, 6.75, 8.33, 10.08, 12, 14.08, 16.33, 18.75$, và các số nguyên gần nhất là các giá trị của phần 2.
:::

::: solution exr:ptid-twice
1. Đây là @prop:ptid-k-regular với $k = 3$.
2. Không phần nào xuất hiện quá hai lần: $6$, $5 + 1$, $4 + 2$, $4 + 1 + 1$, $3 + 3$, $3 + 2 + 1$, $2 + 2 + 1 + 1$. Không phần nào chia hết cho 3: $5 + 1$, $4 + 2$, $4 + 1 + 1$, $2 + 2 + 2$, $2 + 2 + 1 + 1$, $2 + 1 + 1 + 1 + 1$, và sáu phần 1. Ánh xạ $G_3$ giữ cố định phân hoạch thứ nhất, thứ hai, thứ ba và thứ năm, và gửi $2 + 2 + 2 \mapsto 6$, $2 + 1 + 1 + 1 + 1 \mapsto 3 + 2 + 1$ và sáu phần 1 thành $3 + 3$.
3. $\prod_{j \ge 1} (1 + q^j + q^{2j}) = (q^3; q^3)_\infty / (q; q)_\infty$.
:::

::: solution exr:ptid-franklin-twelve
1. $12$, $11 + 1$, $10 + 2$, $9 + 3$, $9 + 2 + 1$, $8 + 4$, $8 + 3 + 1$, $7 + 5$, $7 + 4 + 1$, $7 + 3 + 2$, $6 + 5 + 1$, $6 + 4 + 2$, $6 + 3 + 2 + 1$, $5 + 4 + 3$, $5 + 4 + 2 + 1$.
2. Các cặp là $12 \leftrightarrow 11 + 1$, $10 + 2 \leftrightarrow 9 + 2 + 1$, $9 + 3 \leftrightarrow 8 + 3 + 1$, $8 + 4 \leftrightarrow 7 + 4 + 1$, $7 + 5 \leftrightarrow 6 + 5 + 1$, $7 + 3 + 2 \leftrightarrow 6 + 3 + 2 + 1$ và $6 + 4 + 2 \leftrightarrow 5 + 4 + 2 + 1$. Điểm bất động là $5 + 4 + 3$.
3. Điểm bất động có 3 phần và dấu $-1$. Vì $12 = 3 \cdot 8/2$ với $k = 3$, hệ số của $q^{12}$ là $(-1)^3 = -1$.
:::

::: solution exr:ptid-sigma-small
1. Viết $[n]$ cho một số hạng $\sigma(0)$, được đọc là $n$. Khi đó $\sigma(1) = [1] = 1$, $\sigma(2) = \sigma(1) + [2] = 3$, $\sigma(3) = 3 + 1 = 4$, $\sigma(4) = 4 + 3 = 7$, $\sigma(5) = 7 + 4 - [5] = 6$, $\sigma(6) = 6 + 7 - 1 = 12$, $\sigma(7) = 12 + 6 - 3 - [7] = 8$, $\sigma(8) = 8 + 12 - 4 - 1 = 15$, $\sigma(9) = 15 + 8 - 7 - 3 = 13$, $\sigma(10) = 13 + 15 - 6 - 4 = 18$.
2. Chẳng hạn, các ước của 10 là $1, 2, 5, 10$, có tổng 18.
3. Chương trình theo @alg:ptid-euler-recurrence với $\sigma$ thay cho $p$. Một số hạng với $g = m$ cộng thêm $\pm m$.
:::

::: solution exr:ptid-pentagonal-dots
1. Với $n = k(3k - 1)/2$, $24n + 1 = 36k^2 - 12k + 1 = (6k - 1)^2$. Ngược lại, nếu $24n + 1 = m^2$, thì $m$ nguyên tố cùng nhau với 6, nên $m \equiv \pm 1 \pmod 6$. Viết $m = 6k - 1$ hoặc $m = -(6k - 1)$ với $k$ nguyên, và giải tìm $n$.
2. $24 \cdot 70 + 1 = 41^2$ với $41 = 6 \cdot 7 - 1$, nên $70$ có $k = 7$. $24 \cdot 80 + 1 = 1921$ không phải là số chính phương. $24 \cdot 100 + 1 = 49^2$ với $-49 = 6 \cdot (-8) - 1$, nên $100$ có $k = -8$.
3. Ngũ giác chỉ số $k$ có chung hai cạnh với ngũ giác trước nó. Ba cạnh mới của nó có $k$ chấm mỗi cạnh, với hai đỉnh chung, nên nó thêm $3k - 2$ chấm.
:::

::: hint exr:ptid-franklin-full
1. $t$ phần lớn nhất tạo thành một dãy liền, và phần tiếp theo nhỏ hơn cuối dãy ít nhất 2. Vậy chúng vẫn phân biệt khi mỗi phần mất một ô. Nếu $t < r$, đáy $s$ không đổi và $t < s$. Nếu $t = r$, đáy trở thành $s - 1$, và $t < s - 1$ vì trường hợp $s = t + 1$ bị loại trừ. $t$ phần đã bị rút ngắn vẫn tạo thành một dãy liền, nên đường dốc ít nhất bằng $t$.
2. Đáy của $\mu$ là $t$, đường dốc của nó ít nhất bằng $t$, và $\mu$ có $r + 1 > t$ phần. Vậy bước A áp dụng được. Nó bỏ phần $t$ và thêm 1 vào mỗi phần trong $t$ phần lớn nhất.
3. Kết hợp với chứng minh trường hợp của bước A trong bài, rồi lặp lại chứng minh của @thm:ptid-pentagonal.
:::

::: hint exr:ptid-gauss
1. Làm theo chứng minh của @cor:ptid-gauss-identities, và biện minh các phép thế như trong chứng minh của @thm:ptid-triple-product.
2. Viết tích thành $(q; q)_\infty (q; q^2)_\infty$. Hệ số của $q^n$ đếm các cặp $(\lambda, \mu)$ với $\lambda$ thành các phần phân biệt, $\mu$ thành các phần lẻ phân biệt và $|\lambda| + |\mu| = n$, với dấu $(-1)^{\ell(\lambda) + \ell(\mu)}$.
3. Vế trái là $2 \prod (1 - q^{2n})(1 + q^{2n})^2$, vì thừa số $1 + q^0$ bằng 2. Vế phải là $2 \sum_{k \ge 0} q^{k(k+1)}$. Sau đó dùng $(q^2; q^2)_\infty (-q^2; q^2)_\infty = (q^4; q^4)_\infty$ và $(-q^2; q^2)_\infty = 1/(q^2; q^4)_\infty$.
:::

::: hint exr:ptid-sylvester-bijection
1. Nếu $r = 1$, lấy $d_1$ phần 1. Nếu không, dựng $\lambda^-$ từ $(d_3, \dots, d_r)$, với $\ell^-$ phần, và đặt $m_1 = d_2 - \ell^-$ và $d_1 - d_2 - 1$ phần 1. Chứng tỏ rằng $m_1 \ge 1$ và $2m_1 + 1 \ge \lambda^-_1 + 2$, nhờ $d_2 - d_3 \ge 1$.
2. Phần 1 cho ánh xạ ngược của $S$, nên $S$ là một song ánh mà không cần số đếm nào.
3. Theo @thm:ptid-sylvester, đây là các phân hoạch có một phần khác nhau, các phân hoạch gồm $j$ lần $2m + 1$.
:::

::: hint exr:ptid-self-conjugate
1. Các mảnh bên phải hình vuông và bên dưới nó là liên hợp của nhau. Mảnh bên phải là một phân hoạch bất kỳ có nhiều nhất $d$ phần, và hai mảnh cộng lại có kích thước gấp đôi nó.
2. Bóc các móc đối xứng cho các phần lẻ phân biệt. Chuỗi của các phân hoạch thành các phần lẻ phân biệt là $\prod_{j \ge 1} (1 + q^{2j - 1})$.
3. Các số đếm với $n = 0, \dots, 12$ là $1, 1, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 3$.
:::

::: hint exr:ptid-durfee-rectangle
1. Các ô bên phải hình chữ nhật tạo thành một phân hoạch có nhiều nhất $b$ phần, và các ô bên dưới nó có các phần nhiều nhất bằng $b + k$.
2. $b$ của Wright thỏa mãn $\lambda_b \ge b + k$ và $\lambda_{b+1} < b + 1 + k$, nghĩa là hình chữ nhật có $b$ hàng nằm vừa còn hình chữ nhật có $b + 1$ hàng thì không.
3. Cả hai vế cho $1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42$.
:::

::: hint exr:ptid-no-part-one
1. Bỏ thừa số $1 - q$ khỏi $(q; q)_\infty$.
2. Nhân @eq:ptid-pentagonal với $1/(1 - q) = 1 + q + q^2 + \dots$, nên $c_n$ là tổng các dấu của các số ngũ giác mở rộng đến $n$. Các dấu đi theo cặp $+, -, -, +, +, \dots$.
3. Bước B thêm phần $t$, bằng 1 đúng khi $t = 1$. Vậy đây là các phân hoạch với $s > t = 1$, tức là với $\lambda_1 - \lambda_2 \ge 2$ hoặc chỉ có một phần, trừ điểm bất động $2$.
:::

::: hint exr:ptid-wright-proof
1. Dùng tính chất $f(r) = \lambda_r - r$ giảm ngặt, như trong chứng minh của @lem:ptid-wright.
2. Với $k = 0$, hình chữ nhật là hình vuông Durfee. Hàng $i \le d$ có $d + \beta_i$ ô, nên có $d + \beta_i - i = B_i$ ô nằm bên phải $(i, i)$. Điều tương tự đúng với các cột và $\alpha$.
3. Thừa số $1 + x^{-1} q^0$ bằng không, và ở vế phải các số hạng $k$ và $-1 - k$ triệt tiêu nhau.
:::

::: hint exr:ptid-sudler
1. Các thừa số cho hai tập $A$ và $B$ các số lẻ dương, với trọng số $x^{|A| - |B|} q^{\Sigma A + \Sigma B}$.
2. Gửi $A$ thành $\{(a + 1)/2\}$ và $B$ thành $\{(b - 1)/2\}$, áp dụng @lem:ptid-wright, và nhân đôi các phần của kết quả.
3. Xem [@sudler1966].
:::

::: hint exr:ptid-rogers
1. $F(x) - F(xq) = \sum_{k \ge 1} x^k q^{k^2} (1 - q^k)/(q)_k$, và $(1 - q^k)/(q)_k = 1/(q)_{k-1}$. Đặt $k = j + 1$.
2. Đặt $x = 1$. Chuỗi $q F(q^2)$ đếm các phân hoạch có các phần hơn kém nhau ít nhất 2 và chứa phần 1. Bỏ phần 1 đi, phần còn lại có các phần ít nhất bằng 3 và hơn kém nhau ít nhất 2.
3. Tại $n = 500$, các số đếm là $11484904926075$ và $7147613403419$, và số lớn nhất trong phép tính nhỏ hơn $2^{63}$, nên 64 bit là đủ.
:::

::: hint exr:ptid-macmahon-mod-six
1. Thừa số ứng với phần $j$ là $1 + q^{2j} + q^{3j} + \dots = (1 - q^j + q^{2j})/(1 - q^j)$, và $1 - q^j + q^{2j} = (1 + q^{3j})/(1 + q^j)$. Rút gọn tích bằng $(q; q)_\infty (-q; q)_\infty = (q^2; q^2)_\infty$ và $(-q^3; q^3)_\infty = (q^6; q^6)_\infty / (q^3; q^3)_\infty$.
2. Các số đếm với $n = 0, \dots, 12$ là $1, 0, 1, 1, 2, 1, 4, 2, 6, 5, 9, 7, 16$.
3. Xem [@pak2006].
:::
