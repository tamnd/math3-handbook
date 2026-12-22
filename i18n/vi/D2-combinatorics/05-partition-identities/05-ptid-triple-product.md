---
title: Tích ba Jacobi
source: content/D2-combinatorics/05-partition-identities/05-ptid-triple-product.md
source_hash: "bc807ed4"
translator: agent
reviewed_by: ""
---

Định lý số ngũ giác có một dạng gốc với một biến thứ hai. C. G. J. Jacobi tìm ra nó năm 1829 trong công trình của ông về các hàm elliptic, nơi các tổng $\sum_k x^k q^{k^2}$ là các hàm theta. Ta chứng minh nó bằng một song ánh của E. M. Wright [@wright1965], song ánh này cắt một biểu đồ Ferrers bằng một hình chữ nhật thay vì một hình vuông. Sau đó ta suy ra từ nó định lý số ngũ giác và hai đẳng thức của Gauss.

## Phát biểu

Các tích trong mục này có các thừa số $1 + x q^j$ và $1 + x^{-1} q^j$. Ta làm việc với các chuỗi lũy thừa hình thức theo $q$ có hệ số là các đa thức Laurent theo $x$, tức là các tổng hữu hạn $\sum_k c_k x^k$ với $k \in \mathbb{Z}$. Các chuỗi như vậy có thể cộng và nhân như thường lệ, vì mỗi hệ số của một tích là một tổng hữu hạn.

::: theorem thm:ptid-triple-product (Tích ba Jacobi) {lean="none: rests on Wright's bijection"}
Dưới dạng chuỗi lũy thừa hình thức theo $q$ có hệ số là các đa thức Laurent theo $x$,
$$ \prod_{n \ge 1} (1 - q^n)(1 + x q^n)(1 + x^{-1} q^{n-1}) = \sum_{k = -\infty}^{\infty} x^k q^{k(k+1)/2} , $$ {#eq:ptid-triple-wright}
và một cách tương đương
$$ \prod_{n \ge 1} (1 - q^{2n})(1 + x q^{2n-1})(1 + x^{-1} q^{2n-1}) = \sum_{k = -\infty}^{\infty} x^k q^{k^2} . $$ {#eq:ptid-triple-product}
:::

Đẳng thức @eq:ptid-triple-product là **tích ba Jacobi**. Ở vế phải của nó, số hạng $x^k q^{k^2}$ có $|k| \le \sqrt{m}$ khi $q^m$ cố định, nên mỗi hệ số của $q^m$ là một đa thức Laurent theo $x$. Ở vế trái cũng vậy: hệ số của $q^m$ chỉ liên quan đến các thừa số với $2n - 1 \le m$. Dạng thứ nhất @eq:ptid-triple-wright là dạng mà song ánh của Wright chứng minh. Ta suy ra dạng thứ hai từ nó ở cuối chứng minh.

## Song ánh của Wright

Chia @eq:ptid-triple-wright cho $(q; q)_\infty$. Khẳng định trở thành
$$ \prod_{n \ge 1} (1 + x q^n)(1 + x^{-1} q^{n-1}) = \frac{1}{(q; q)_\infty} \sum_{k = -\infty}^{\infty} x^k q^{k(k+1)/2} . $$ {#eq:ptid-triple-divided}
Khai triển vế trái như trong @eq:ptid-signed-distinct. Một số hạng chọn một tập hữu hạn $A$ các số nguyên dương từ các thừa số $1 + x q^n$, và một tập hữu hạn $B$ các số nguyên $\ge 0$ từ các thừa số $1 + x^{-1} q^{n-1}$. Số hạng đó là $x^{|A| - |B|} q^{\Sigma A + \Sigma B}$, trong đó $\Sigma A$ là tổng các phần tử của $A$. Vậy hệ số của $x^k$ ở vế trái là tổng của $q^{\Sigma A + \Sigma B}$ trên các cặp $(A, B)$ với $|A| - |B| = k$. Ở vế phải nó là $q^{k(k+1)/2}$ nhân với hàm sinh của mọi phân hoạch. Một song ánh chứng minh đẳng thức với mỗi $k$.

Cho $|A| = a$ và $|B| = b$, nên $k = a - b$, và liệt kê các phần tử theo thứ tự giảm dần, $A_1 > \dots > A_a \ge 1$ và $B_1 > \dots > B_b \ge 0$. Trừ một bậc thang khỏi mỗi tập:
$$ \alpha_i = A_i - (a - i + 1) , \qquad \beta_i = B_i - (b - i) . $$ {#eq:ptid-wright-staircases}
Vì các $A_i$ giảm ít nhất 1 ở mỗi bước, $\alpha_1 \ge \dots \ge \alpha_a \ge 0$, nên $\alpha$ là một phân hoạch có nhiều nhất $a$ phần, và $\beta$ là một phân hoạch có nhiều nhất $b$ phần. Bây giờ dựng $\lambda$ từ ba mảnh, như trong @fig:ptid-triple-product:

- một hình chữ nhật gồm $b$ hàng và $a$ cột ở góc trên bên trái;
- các phần của $\beta$ ở bên phải hình chữ nhật, sao cho hàng $i \le b$ có $a + \beta_i$ ô;
- liên hợp $\alpha'$ ở bên dưới hình chữ nhật. Nó có các phần nhiều nhất bằng $a$, vì $\alpha$ có nhiều nhất $a$ phần.

::: figure fig:ptid-triple-product {fig=d2-ptid-triple-product width=0.95}
Ánh xạ của Wright trên cặp $A = \{7, 5, 4, 1\}$, $B = \{3, 0\}$, với $k = 4 - 2 = 2$. Các bậc thang $4, 3, 2, 1$ và $1, 0$ để lại $\alpha = 3 + 2 + 2$ và $\beta = 2$. Phân hoạch $\lambda = 6 + 4 + 3 + 3 + 1$ là một hình chữ nhật gồm 2 hàng và 4 cột, được tô màu, với $\beta$ ở bên phải và liên hợp $3 + 3 + 1$ của $\alpha$ ở bên dưới. Kích thước của nó là $20 - 3 = 17$.
:::

Các bậc thang có $a(a + 1)/2$ và $b(b - 1)/2$ ô. Vậy $\Sigma A + \Sigma B = |\alpha| + |\beta| + a(a + 1)/2 + b(b - 1)/2$, trong khi $|\lambda| = ab + |\alpha| + |\beta|$. Hiệu là
$$ \frac{a(a + 1)}{2} + \frac{b(b - 1)}{2} - ab = \frac{(a - b)^2 + (a - b)}{2} = \frac{k(k + 1)}{2} . $$ {#eq:ptid-wright-weight}

::: lemma lem:ptid-wright (Song ánh của Wright) {lean="none: a long bijection"}
Với mỗi số nguyên $k$, ánh xạ $(A, B) \mapsto \lambda$ là một song ánh từ các cặp với $|A| - |B| = k$ đến mọi phân hoạch, và $\Sigma A + \Sigma B = |\lambda| + k(k + 1)/2$.
:::

::: proof
Trọng số là @eq:ptid-wright-weight. Ta tìm ánh xạ ngược. Cho $\lambda$ là một phân hoạch, với $\lambda_r = 0$ khi $r$ vượt quá số phần của nó. Các số $f(r) = \lambda_r - r$ giảm ngặt theo $r$, và $f(r) \to -\infty$. Cho $b$ là $r \ge 0$ nhỏ nhất với $f(r + 1) < k$. Nếu cặp $(A, B)$ tồn tại, đây là $b$ của nó: hàng $b$ của hình chữ nhật có $\lambda_b \ge a = b + k$ ô, và hàng $b + 1$ có $\lambda_{b+1} = \alpha'_1 \le a$ ô, nên $f(b) \ge k > f(b + 1)$.

Ngược lại, đặt $a = b + k$. Nếu $k < 0$, thì $f(r + 1) \ge -r - 1 \ge k$ với $r < -k$, nên $b \ge -k$ và $a \ge 0$. Theo cách chọn $b$, $\lambda_b \ge b + k = a$ khi $b \ge 1$, và $\lambda_{b+1} \le a$. Vậy $b$ hàng đầu tiên chứa hình chữ nhật, và các hàng bên dưới có nhiều nhất $a$ ô. Đặt $\beta_i = \lambda_i - a$ với $i \le b$, và cho $\alpha$ là liên hợp của $(\lambda_{b+1}, \lambda_{b+2}, \dots)$, có nhiều nhất $a$ phần. Khi đó @eq:ptid-wright-staircases cho lại $A$ và $B$, và hai ánh xạ là ngược của nhau.
:::

::: proof (Chứng minh tích ba)
Theo @lem:ptid-wright và @eq:ptid-euler-product, các cặp với $|A| - |B| = k$ có hàm sinh $q^{k(k+1)/2} / (q; q)_\infty$. Nhân với $x^k$ và cộng theo $k$. Điều này chứng minh @eq:ptid-triple-divided, và @eq:ptid-triple-wright suy ra khi nhân với $(q; q)_\infty$.

Với @eq:ptid-triple-product, thay $q$ bằng $q^2$ và $x$ bằng $x q^{-1}$ trong @eq:ptid-triple-wright. Các thừa số trở thành $1 - q^{2n}$, $1 + x q^{2n-1}$ và $1 + x^{-1} q^{2n-1}$, và $x^k q^{k(k+1)}$ trở thành $x^k q^{k^2}$. Phép thế gửi một số hạng $x^k q^m$ thành $x^k q^{2m - k}$. Một số hạng của vế trái có $k \le |A| \le \Sigma A \le m$, nên $2m - k \ge m$. Do đó mỗi hệ số của kết quả là một tổng hữu hạn, và phép thế bảo toàn tổng và tích.
:::

Chứng minh cho nhiều hơn định lý. Với $k \ge 0$ cố định, kích thước của hình chữ nhật phân loại các phân hoạch, và các mảnh có chuỗi của @prop:ptid-at-most-k-parts. Vậy
$$ \sum_{b \ge 0} \frac{q^{b(b + k)}}{(q)_b \, (q)_{b+k}} = \frac{1}{(q; q)_\infty} , $$ {#eq:ptid-durfee-rectangle}
và đây là @eq:ptid-durfee với $k = 0$. @exr:ptid-durfee-rectangle chứng minh nó trực tiếp bằng hình chữ nhật $b \times (b + k)$ ô lớn nhất.

## Các trường hợp riêng

Mỗi giá trị của $x$ làm cả hai vế có nghĩa cho một đẳng thức. Định lý số ngũ giác quay lại trước tiên.

::: proof (Chứng minh thứ hai của định lý số ngũ giác)
Thay $q$ bằng $q^3$ và $x$ bằng $-q^{-1}$ trong @eq:ptid-triple-wright. Các thừa số trở thành $1 - q^{3n}$, $1 - q^{3n-1}$ và $1 - q^{3n-2}$, và cùng nhau chúng cho $(q; q)_\infty$. Số hạng $x^k q^{3k(k+1)/2}$ trở thành $(-1)^k q^{k(3k+1)/2}$. Thay $k$ bằng $-k$ để được @eq:ptid-pentagonal. Như trước, một số hạng $x^k q^m$ đi đến $\pm q^{3m - k}$ với $3m - k \ge 2m$, nên phép thế hợp lệ.
:::

Hai đẳng thức nữa đến từ $x = \pm 1$. C. F. Gauss đã biết chúng.

::: corollary cor:ptid-gauss-identities (Các đẳng thức của Gauss) {lean="none: rests on the triple product"}
Dưới dạng chuỗi lũy thừa hình thức theo $q$,
$$ \sum_{k = -\infty}^{\infty} (-1)^k q^{k^2} = \frac{(q; q)_\infty}{(-q; q)_\infty} \qquad \text{và} \qquad \sum_{k \ge 0} q^{k(k+1)/2} = \frac{(q^2; q^2)_\infty}{(q; q^2)_\infty} . $$ {#eq:ptid-gauss}
:::

::: proof
Mỗi hệ số của $q^m$ trong @eq:ptid-triple-product và @eq:ptid-triple-wright là một đa thức Laurent theo $x$, nên ta có thể đặt $x = \pm 1$. Trong @eq:ptid-triple-product với $x = -1$, vế trái là $\prod (1 - q^{2n})(1 - q^{2n-1})^2 = (q; q)_\infty \, (q; q^2)_\infty$, và $(q; q^2)_\infty = 1/(-q; q)_\infty$ theo @eq:ptid-odd-distinct. Trong @eq:ptid-triple-wright với $x = 1$, vế trái là $2 (q; q)_\infty (-q; q)_\infty^2$, vì thừa số $1 + x^{-1} q^0$ bằng 2. Ở vế phải, $k$ và $-1 - k$ cho cùng số mũ, nên tổng bằng hai lần tổng trên $k \ge 0$. Chia cho 2, và dùng $(q; q)_\infty (-q; q)_\infty = (q^2; q^2)_\infty$ cùng @eq:ptid-odd-distinct một lần nữa.
:::

Đẳng thức thứ nhất khai triển thành $1 - 2q + 2q^4 - 2q^9 + 2q^{16} - \dots$, và đẳng thức thứ hai cộng $q^n$ trên các số tam giác $n = 0, 1, 3, 6, 10, \dots$. Mỗi đẳng thức nói rằng một tích đếm các phân hoạch có dấu, và số đếm có dấu bằng không trừ tại các số chính phương hoặc tại các số tam giác. @exr:ptid-gauss đọc chúng theo cách này. Giá trị $x = -1$ trong @eq:ptid-triple-wright cho $0 = 0$, vì thừa số $1 + x^{-1}$ bằng không và các số hạng $k$ và $-1 - k$ triệt tiêu nhau.

::: check chk:ptid-triple-product
1. Áp dụng ánh xạ của Wright cho $A = \{3, 1\}$ và $B = \{0\}$, và kiểm tra trọng số.
2. Tìm cặp $(A, B)$ với $k = -1$ mà ánh xạ của Wright gửi thành $\lambda = 3 + 1$.
3. Khai triển $(q; q)_\infty / (-q; q)_\infty$ đến $q^4$, và so sánh với @eq:ptid-gauss.
:::
