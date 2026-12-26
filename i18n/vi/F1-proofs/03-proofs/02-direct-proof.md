---
title: Chứng minh trực tiếp với số nguyên chẵn và lẻ
source: content/F1-proofs/03-proofs/02-direct-proof.md
source_hash: "d4f22cae"
translator: agent
reviewed_by: ""
---

Các chấm ở @fig:pf-even-odd cho ta ý tưởng. Để biến nó thành một chứng minh, ta cần những từ cho “các cặp chấm” và “thừa ra một chấm”. Các từ đó là hai định nghĩa sau.

::: definition def:even (Số nguyên chẵn)
Một số nguyên $n$ là **số chẵn** nếu có một số nguyên $k$ sao cho $n = 2k$.
:::

::: lean def:even
:::

::: definition def:odd (Số nguyên lẻ)
Một số nguyên $n$ là **số lẻ** nếu có một số nguyên $k$ sao cho $n = 2k + 1$.
:::

::: lean def:odd
:::

Mỗi định nghĩa là một mệnh đề có “tồn tại”, như ở @sec:for-all-there-exists. Vì thế, để chỉ ra một số là số chẵn, bạn đưa ra một nhân chứng $k$. Số 14 là số chẵn, với nhân chứng $k = 7$. Số 0 là số chẵn, với $k = 0$, và $-6$ là số chẵn, với $k = -3$. Số 7 là số lẻ, với $k = 3$, vì $7 = 2 \cdot 3 + 1$. Số $-3$ là số lẻ, với $k = -2$, vì $-3 = 2 \cdot (-2) + 1$.

Một ví dụ không hợp lệ: $\frac12 \cdot 2 = 1$ có phải là một chứng minh rằng 1 là số chẵn không? Không. Nhân chứng phải là một số nguyên, mà $\frac12$ thì không phải. Các định nghĩa chỉ nói về số nguyên, nên một phân số như $\frac32$ không chẵn cũng không lẻ.

::: proposition prop:even-or-odd (Chẵn hoặc lẻ)
Mỗi số nguyên là số chẵn hoặc số lẻ, và không số nguyên nào vừa chẵn vừa lẻ.
:::

::: proof
Cho $n$ là một số nguyên. Phép chia có dư cho ta các số nguyên $q$ và $r$ sao cho $n = 2q + r$ và $r = 0$ hoặc $r = 1$. Nếu $r = 0$ thì $n = 2q$ là số chẵn. Nếu $r = 1$ thì $n = 2q + 1$ là số lẻ.

Bây giờ giả sử $n$ vừa chẵn vừa lẻ. Khi đó $n = 2k$ và $n = 2l + 1$ với các số nguyên $k$ và $l$ nào đó. Vậy $2k = 2l + 1$, và $k - l = \frac12$. Nhưng $k - l$ là một số nguyên, còn $\frac12$ thì không. Điều này không thể xảy ra, nên không số nguyên nào vừa chẵn vừa lẻ.
:::

::: lean prop:even-or-odd
:::

Theo @prop:even-or-odd, “$n$ không chẵn” có nghĩa là “$n$ lẻ”, và “$n$ không lẻ” có nghĩa là “$n$ chẵn”. Ta dùng điều này thường xuyên.

## Phương pháp

Một **chứng minh trực tiếp** của “nếu $P$ thì $Q$” giả sử $P$ và đi tới $Q$ bằng một chuỗi các bước. Trong thực hành, nó có ba phần:

1. Viết ra điều mà giả thiết nói, với các định nghĩa được khai triển.
2. Viết ra điều mà kết luận nói, với các định nghĩa được khai triển. Phần này cho bạn biết cần nhắm tới đâu.
3. Nối hai phần bằng đại số.

Sau đây là chứng minh của điều ở phần mở đầu, theo dạng này.

::: proposition prop:sum-of-odds-even (Lẻ cộng lẻ)
Tổng của hai số nguyên lẻ là số chẵn.
:::

::: proof
Cho $m$ và $n$ là các số nguyên lẻ. Theo @def:odd, có các số nguyên $k$ và $l$ sao cho $m = 2k + 1$ và $n = 2l + 1$. Khi đó
$$ m + n = 2k + 1 + 2l + 1 = 2k + 2l + 2 = 2(k + l + 1) . $$
Số $k + l + 1$ là một số nguyên, vì tổng của các số nguyên là số nguyên. Vậy $m + n = 2j$ với số nguyên $j = k + l + 1$, và $m + n$ là số chẵn theo @def:even.
:::

::: lean prop:sum-of-odds-even
:::

Hãy so sánh chứng minh với @fig:pf-even-odd. Số “$+1$” trong $2k + 1$ là chấm thừa, và hai số “$+1$” gộp lại thành cặp “$+2$”. Đại số nói cùng một điều với hình vẽ, nhưng nói cho mọi số nguyên lẻ cùng một lúc.

::: proposition prop:pf-odd-product (Lẻ nhân lẻ)
Tích của hai số nguyên lẻ là số lẻ.
:::

::: proof
Cho $m = 2k + 1$ và $n = 2l + 1$ với các số nguyên $k$ và $l$. Khi đó
$$ mn = (2k + 1)(2l + 1) = 4kl + 2k + 2l + 1 = 2(2kl + k + l) + 1 . $$
Ở đây $2kl + k + l$ là một số nguyên, nên $mn$ là số lẻ.
:::

::: lean prop:pf-odd-product
:::

Với $m = n$, mệnh đề này nói rằng bình phương của một số nguyên lẻ là số lẻ. Theo cách tương tự, tích của một số nguyên chẵn với một số nguyên bất kỳ là số chẵn: nếu $m = 2k$ thì $mn = 2(kn)$.

::: example ex:pf-scratch (Nháp trước)
Khẳng định: nếu $n$ lẻ thì $n^2 - 1$ là một bội của 8. Trước hết hãy thử vài số: $3^2 - 1 = 8$, $5^2 - 1 = 24$ và $7^2 - 1 = 48$. Đây là phần nháp. Nó gợi ý khẳng định, nhưng nó không phải là chứng minh.

Chứng minh. Cho $n = 2k + 1$ với một số nguyên $k$. Khi đó
$$ n^2 - 1 = 4k^2 + 4k = 4k(k + 1) . $$
Một trong hai số nguyên $k$ và $k + 1$ là số chẵn, nên $k(k + 1) = 2j$ với một số nguyên $j$. (@sec:proof-by-cases chứng minh đầy đủ bước này.) Vậy $n^2 - 1 = 8j$.
:::

::: pitfall pit:pf-same-letter (Một chữ cho hai số)
“Cho $m$ và $n$ là các số lẻ, chẳng hạn $m = 2k + 1$ và $n = 2k + 1$.” Câu này sai: nó làm cho $m$ và $n$ bằng nhau. Nhân chứng cho $m$ và nhân chứng cho $n$ có thể khác nhau, nên chúng cần những chữ khác nhau, chẳng hạn $k$ và $l$. Một chứng minh chỉ dùng một chữ chỉ chứng minh khẳng định cho trường hợp $m = n$.
:::

::: check chk:pf-direct
1. Hãy đưa ra một nhân chứng cho thấy $-11$ là số lẻ, và một nhân chứng cho thấy 100 là số chẵn.
2. Chứng minh rằng tổng của một số nguyên chẵn và một số nguyên lẻ là số lẻ.
3. Trong chứng minh của @prop:sum-of-odds-even, bước nào dùng việc tổng của các số nguyên là số nguyên? Vì sao cần bước này?
:::
