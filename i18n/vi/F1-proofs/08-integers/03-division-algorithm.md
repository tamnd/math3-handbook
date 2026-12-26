---
title: Thuật toán chia
source: content/F1-proofs/08-integers/03-division-algorithm.md
source_hash: "81b15da9"
translator: agent
reviewed_by: ""
---

Không phải số nguyên nào cũng chia hết mọi số nguyên khác, nên không phải lúc nào ta cũng chia được. Nhưng ta luôn chia có dư được. Hãy đánh dấu các bội của 5 trên trục số: $\dots, -10, -5, 0, 5, 10, 15, 20, 25, \dots$. Chúng cắt trục số thành các đoạn dài 5. Mỗi số nguyên $a$ nằm trong một đoạn: nó bằng một bội $5q$ cộng với một bước $r$ là 0, 1, 2, 3 hoặc 4. Với $a = 23$, đoạn bắt đầu tại 20, và $23 = 4 \cdot 5 + 3$. Với $a = -7$, đoạn bắt đầu tại $-10$, và $-7 = (-2) \cdot 5 + 3$. @fig:division-line, ở đầu chương, minh họa cả hai trường hợp.

## Định lý

::: theorem thm:division-algorithm (Thuật toán chia)
Cho $a$ và $b$ là các số nguyên với $b > 0$. Có duy nhất các số nguyên $q$ và $r$ với
$$ a = qb + r \quad \text{và} \quad 0 \leq r < b . $$
:::

::: lean thm:division-algorithm
:::

Số nguyên $q$ là **thương** và $r$ là **số dư** của $a$ khi chia cho $b$. Ta viết $a \bmod b$ cho số dư. Vậy $23 \bmod 5 = 3$, $-7 \bmod 5 = 3$, và $20 \bmod 5 = 0$. Cái tên “thuật toán” là theo truyền thống: định lý nói rằng $q$ và $r$ tồn tại, và chứng minh chỉ ra cách tìm chúng.

Định lý có hai phần, sự tồn tại và tính duy nhất, và chứng minh cũng có hai phần. Với sự tồn tại, ta dùng hình vẽ: $r$ là khoảng cách từ $a$ xuống bội gần nhất của $b$, tức là số nhỏ nhất trong các số không âm có dạng $a - qb$. Nguyên lý sắp thứ tự tốt nói rằng số nhỏ nhất như vậy tồn tại.

::: proof
Sự tồn tại. Đặt
$$ S = \{ a - qb \mid q \in \mathbb{Z} \text{ và } a - qb \geq 0 \} , $$
một tập các số tự nhiên. Tập này khác rỗng: lấy $q = -\lvert a \rvert$. Khi đó $a - qb = a + \lvert a \rvert b \geq a + \lvert a \rvert \geq 0$, vì $b \geq 1$. Theo nguyên lý sắp thứ tự tốt (@thm:well-ordering), $S$ có một phần tử nhỏ nhất $r$, và $r = a - qb$ với một số nguyên $q$ nào đó. Khi đó $a = qb + r$ và $r \geq 0$. Giả sử $r \geq b$. Khi đó $r - b = a - (q + 1) b$ không âm, nên nó là một phần tử của $S$, và nó nhỏ hơn $r$. Điều này mâu thuẫn với việc chọn $r$ là phần tử nhỏ nhất. Vậy $r < b$.

Tính duy nhất. Giả sử $a = qb + r = q'b + r'$ với $0 \leq r < b$ và $0 \leq r' < b$. Khi đó $(q - q') b = r' - r$. Vế phải nằm thực sự giữa $-b$ và $b$, nên $\lvert q - q' \rvert b < b$, và $\lvert q - q' \rvert < 1$. Số nguyên duy nhất có giá trị tuyệt đối nhỏ hơn 1 là 0. Vậy $q = q'$, và khi đó $r = a - qb = r'$.
:::

Cả hai phần đều quan trọng. Sự tồn tại nói rằng mỗi số nguyên có một số dư. Tính duy nhất nói rằng số dư xác định tốt: hai người chia đúng $a$ cho $b$ sẽ được cùng $q$ và $r$. Không có điều kiện $0 \leq r < b$ thì tính duy nhất không còn: $23 = 4 \cdot 5 + 3 = 3 \cdot 5 + 8 = 5 \cdot 5 + (-2)$.

::: example ex:div-quotients (Một vài phép chia)
1. $a = 47$, $b = 6$: $47 = 7 \cdot 6 + 5$, nên $q = 7$ và $r = 5$.
2. $a = -47$, $b = 6$: các bội của 6 không vượt quá $-47$ là $-48, -54, \dots$, và bội lớn nhất là $-48 = (-8) \cdot 6$. Vậy $-47 = (-8) \cdot 6 + 1$, với $q = -8$ và $r = 1$.
3. $a = 6$, $b = 47$: $6 = 0 \cdot 47 + 6$. Khi $0 \leq a < b$, thương bằng 0 và số dư bằng $a$.
4. $a = 0$: $0 = 0 \cdot b + 0$ với mỗi $b > 0$.
:::

Với số chia $b$ âm, có một phiên bản với $0 \leq r < \lvert b \rvert$: áp dụng định lý cho $-b$, rồi đổi dấu thương. @exr:div-division-practice dùng phiên bản này.

## Các hệ quả

Hệ quả thứ nhất nối số dư với tính chia hết.

::: corollary cor:div-remainder-zero (Tính chia hết và số dư)
Cho $b > 0$. Khi đó $b \mid a$ khi và chỉ khi $a \bmod b = 0$.
:::

::: proof
Nếu $a \bmod b = 0$ thì $a = qb$, nên $b \mid a$. Ngược lại, nếu $a = kb$ thì $a = kb + 0$ với $0 \leq 0 < b$. Theo tính duy nhất trong @thm:division-algorithm, số dư bằng 0.
:::

::: lean cor:div-remainder-zero
:::

Hệ quả thứ hai phân loại các số nguyên theo số dư của chúng. Với $b = 2$, các số dư là 0 và 1, nên mỗi số nguyên có dạng $2k$ hoặc $2k + 1$, tức là chẵn hoặc lẻ, và không thể cả hai. Chương 3 đã dùng sự kiện này dưới tên @prop:even-or-odd mà không chứng minh; bây giờ nó đã được chứng minh. Với $b = 3$, mỗi số nguyên có đúng một trong các dạng $3k$, $3k + 1$ và $3k + 2$. Chứng minh chia trường hợp theo các dạng này là một phương pháp hay dùng.

::: example ex:div-square-mod-three (Số chính phương và số 3)
Ta chứng minh rằng $n^2 \bmod 3$ bằng 0 hoặc 1 với mỗi số nguyên $n$, không bao giờ bằng 2. Chia $n$ cho 3: $n = 3k + r$ với $r \in \{0, 1, 2\}$.

- Nếu $r = 0$ thì $n^2 = 9k^2 = 3(3k^2)$, với số dư 0.
- Nếu $r = 1$ thì $n^2 = 9k^2 + 6k + 1 = 3(3k^2 + 2k) + 1$, với số dư 1.
- Nếu $r = 2$ thì $n^2 = 9k^2 + 12k + 4 = 3(3k^2 + 4k + 1) + 1$, với số dư 1.

Vậy không có số chính phương nào chia cho 3 dư 2. Chẳng hạn, $n^2 = 3m + 2$ không có nghiệm nguyên, và vì thế số $3 \cdot 10^{100} + 2$ không phải là số chính phương.
:::

Các số chính phương khi chia cho 4 cũng như vậy: số dư của chúng là 0 và 1 (@ex:pf-squares-mod-four).

## Phép chia trong một chương trình

Các ngôn ngữ lập trình có toán tử cho thương và số dư. Trong Go, `a / b` và `a % b` cho một thương và một số dư với `a == (a/b)*b + a%b`. Nhưng Go làm tròn thương về phía 0, nên với $a = -7$ và $b = 5$ nó cho `-7 / 5 == -1` và `-7 % 5 == -2`. Số dư này âm, nên nó không phải là số dư của @thm:division-algorithm. Hàm `DivMod` sửa lại điều đó: khi số dư của Go âm, hàm giảm thương đi một bước và cộng $\lvert b \rvert$ vào số dư.

```go file=examples/F1/euclid/euclid.go region=divmod
q, r = a/b, a%b // Go: a = q*b + r, but r < 0 when a < 0
if r < 0 {
    if b > 0 {
        q, r = q-1, r+b
    } else {
        q, r = q+1, r-b
    }
}
return q, r
```

Tệp kiểm thử kiểm tra `DivMod` trên mọi cặp với $-50 \leq a \leq 50$ và $-9 \leq b \leq 9$, $b \neq 0$: trong mỗi trường hợp $a = qb + r$ và $0 \leq r < \lvert b \rvert$.

::: pitfall pit:div-negative-remainder
Các ngôn ngữ và các máy tính bỏ túi khác nhau cho các đáp số khác nhau về số dư của một số âm. Go, C và Java cho `-7 % 5 == -2`; Python cho `-7 % 5 == 3`. Trong cuốn sách này, cũng như trong @thm:division-algorithm, số dư của $a$ khi chia cho $b > 0$ luôn thuộc $\{0, 1, \dots, b - 1\}$. Khi một chương trình kiểm tra một số có lẻ không bằng `n % 2 == 1`, phép kiểm tra sai với các số lẻ âm trong Go, vì `-3 % 2 == -1`. Hãy viết `n % 2 != 0` thay vào đó.
:::

::: check chk:div-division
1. Hãy tìm $q$ và $r$ với $a = 100$, $b = 7$ và với $a = -100$, $b = 7$.
2. Trong phần chứng minh sự tồn tại, vì sao tập $S$ khác rỗng khi $a$ âm? Hãy kiểm tra với $a = -7$ và $b = 5$.
3. Hãy chứng minh rằng tích của hai số nguyên liên tiếp chia cho 2 dư 0, bằng cách xét các trường hợp của $n \bmod 2$.
:::
