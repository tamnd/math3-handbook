---
title: Quy nạp mạnh
source: content/F1-proofs/07-induction/03-strong-induction.md
source_hash: "ec2db577"
translator: agent
reviewed_by: ""
---

Một bưu điện bán tem loại 4 xu và loại 5 xu. Bạn có thể trả đúng những khoản cước nào? Hãy thử vài số đầu tiên: 8 là $4 + 4$, 9 là $4 + 5$, 10 là $5 + 5$, 12 là $4 + 4 + 4$, 13 là $4 + 4 + 5$, và cứ thế. Các khoản 11 xu, 7 xu và 6 xu thì không trả đúng được. Từ 12 trở đi, có vẻ khoản nào cũng trả được.

Hãy thử chứng minh điều này bằng quy nạp. Để trả $k + 1$ xu, khoản $k$ xu không giúp được nhiều: bạn không thể thêm một xu. Nhưng khoản $k - 3$ xu thì giúp được: trả $k - 3$ xu, rồi thêm một con tem 4 xu. Vậy chứng minh khẳng định với $k + 1$ cần khẳng định với $k - 3$, một số đứng trước, nhưng không phải số ngay trước nó. Quy nạp thông thường chỉ cho bạn $P(k)$. Mục này cho thấy bạn được phép giả sử $P$ đúng với mọi số đứng trước cùng một lúc.

## Nguyên lý

::: theorem thm:strong-induction (Quy nạp mạnh)
Cho $P(n)$ là một mệnh đề về một số tự nhiên $n$. Giả sử:

1. $P(0)$ đúng, và
2. với mỗi $k \in \mathbb{N}$, nếu $P(0), P(1), \dots, P(k)$ đều đúng thì $P(k + 1)$ đúng.

Khi đó $P(n)$ đúng với mỗi $n \in \mathbb{N}$.
:::

::: lean thm:strong-induction
:::

Giả thiết trong điều kiện thứ hai, “$P(j)$ với mỗi $j \leq k$”, là giả thiết quy nạp của một phép **quy nạp mạnh**. Nó dài hơn giả thiết “$P(k)$” của quy nạp thông thường, nên nó cho bạn nhiều thứ hơn để dùng. @fig:strong-induction-ladder cho thấy sự khác nhau: trong quy nạp thông thường, mỗi bậc tựa vào một bậc ngay trước nó, còn trong quy nạp mạnh, một bậc có thể tựa vào bất kỳ bậc nào đứng trước nó.

::: figure fig:strong-induction-ladder {fig=f1-strong-induction-ladder width=1.0}
(a) Quy nạp thông thường: $P(k)$ cho $P(k + 1)$. (b) Quy nạp mạnh: tất cả $P(0), \dots, P(k)$ cùng nhau cho $P(k + 1)$; ở đây $k = 5$.
:::

Cái tên “mạnh” có thể gây hiểu lầm. Quy nạp mạnh không chứng minh được nhiều hơn quy nạp thông thường. Ta chứng minh nó từ quy nạp thông thường, bằng một mẹo gói giả thiết dài vào một mệnh đề.

::: proof
Gọi $Q(n)$ là mệnh đề “$P(j)$ đúng với mỗi $j \in \mathbb{N}$ mà $j \leq n$”. Ta chứng minh $Q(n)$ với mỗi $n$ bằng quy nạp thông thường (@thm:induction).

Bước cơ sở. $Q(0)$ nói rằng $P(0)$ đúng, và đó là giả thiết thứ nhất.

Bước quy nạp. Cho $k \in \mathbb{N}$, và giả sử $Q(k)$, tức là $P(0), \dots, P(k)$ đều đúng. Theo giả thiết thứ hai, $P(k + 1)$ đúng. Vậy $P(0), \dots, P(k + 1)$ đều đúng, và đó là $Q(k + 1)$.

Theo quy nạp, $Q(n)$ đúng với mỗi $n$. Vì $Q(n)$ bao gồm $P(n)$, mệnh đề $P(n)$ đúng với mỗi $n$.
:::

Cũng như với quy nạp thông thường, điểm bắt đầu có thể là một số tự nhiên $m$ bất kỳ thay cho 0. Khi đó giả thiết quy nạp là “$P(j)$ với mỗi $j$ mà $m \leq j \leq k$”. Chứng minh vẫn như vậy, với @cor:ind-start-at-m thay cho @thm:induction.

## Tích các số nguyên tố

Một số tự nhiên $p \geq 2$ là số nguyên tố nếu các ước của nó trong $\mathbb{N}$ chỉ là 1 và $p$. Chương 9 nghiên cứu các số nguyên tố. Ở đây ta chứng minh nửa đầu của sự kiện cơ bản về chúng.

::: proposition prop:ind-prime-product (Tích các số nguyên tố)
Mỗi số tự nhiên $n \geq 2$ là tích của một hoặc nhiều số nguyên tố.
:::

Vài ví dụ: $12 = 2 \cdot 2 \cdot 3$, $35 = 5 \cdot 7$, và $13 = 13$ là tích của một số nguyên tố.

::: proof
Ta dùng quy nạp mạnh từ $n = 2$. Gọi $P(n)$ là mệnh đề nói rằng $n$ là tích của các số nguyên tố.

Bước cơ sở. $P(2)$ đúng vì 2 là số nguyên tố.

Bước quy nạp. Cho $k \geq 2$, và giả sử $P(j)$ với mỗi $j$ mà $2 \leq j \leq k$. Xét $n = k + 1$. Nếu $n$ là số nguyên tố thì nó là tích của một số nguyên tố. Nếu $n$ không là số nguyên tố thì $n = ab$ với các số tự nhiên $a$ và $b$ khác 1 và khác $n$, nên $2 \leq a < n$ và $2 \leq b < n$. Cả $a$ và $b$ đều không lớn hơn $k$, nên theo giả thiết quy nạp, mỗi số là tích của các số nguyên tố. Khi đó $n = ab$ cũng là tích của các số nguyên tố.
:::

Quy nạp thông thường không cho được chứng minh này. Biết $k$ là tích của các số nguyên tố không nói gì về $k + 1$: các thừa số của $k + 1$ là những số nhỏ hơn, nhưng ta không biết đó là những số nào. Quy nạp mạnh cho phép ta dùng bất kỳ số nhỏ hơn nào xuất hiện.

## Tem thư và nhiều bước cơ sở

Ta trở lại với các con tem.

::: example ex:ind-stamps (Tem 4 xu và 5 xu)
Ta chứng minh: với mỗi $n \geq 12$, có $a, b \in \mathbb{N}$ sao cho $n = 4a + 5b$.

Các bước cơ sở. $12 = 4 \cdot 3$, $13 = 4 \cdot 2 + 5$, $14 = 4 + 5 \cdot 2$ và $15 = 5 \cdot 3$.

Bước quy nạp. Cho $k \geq 15$, và giả sử khẳng định đúng với mỗi $j$ mà $12 \leq j \leq k$. Khi đó $k + 1 - 4 = k - 3$ không nhỏ hơn 12 và không lớn hơn $k$, nên $k - 3 = 4a + 5b$ với các $a, b \in \mathbb{N}$ nào đó. Khi đó $k + 1 = 4(a + 1) + 5b$.

Theo quy nạp mạnh, khẳng định đúng với mỗi $n \geq 12$.
:::

Vì sao lại có bốn bước cơ sở? Bước quy nạp với lùi lại 4 vị trí, đến $k - 3$. Với $k + 1 = 13$, nó sẽ cần $k - 3 = 9$, số này nhỏ hơn 12, nằm ngoài phạm vi của khẳng định. Vậy bước quy nạp chỉ dùng được với $k + 1 \geq 16$, và các trường hợp 12, 13, 14 và 15 cần các chứng minh riêng. Trong một phép quy nạp mạnh, số các bước cơ sở được quyết định bởi khoảng cách mà bước quy nạp với lùi lại.

::: pitfall pit:ind-few-base-cases
Sau đây là một chứng minh sai rằng mỗi $n \geq 1$ là một tổng của các số 2. “Trước hết, $2 = 2$. Với $k + 1 \geq 3$, viết $k + 1 = (k - 1) + 2$, trong đó $k - 1$ là một tổng của các số 2 theo giả thiết quy nạp.” Bước quy nạp với lùi lại 2 vị trí, nên nó cần hai bước cơ sở, $n = 1$ và $n = 2$. Trường hợp $n = 1$ sai, và cùng với nó là mọi số lẻ. Trước khi viết bước quy nạp, hãy tìm $j$ nhỏ nhất mà nó dùng, và kiểm tra rằng $j$ nằm trong phạm vi của khẳng định với mỗi $k$ mà bạn dùng bước đó. Hãy chứng minh mỗi trường hợp mà bước quy nạp không với tới được như một bước cơ sở.
:::

## Biểu diễn nhị phân

Ví dụ cuối cho thấy mỗi số tự nhiên có một dạng nhị phân. Chương 8 trình bày các hệ cơ số nói chung.

::: example ex:ind-powers-of-two (Tổng các lũy thừa khác nhau của 2)
Ta chứng minh rằng mỗi $n \geq 1$ là một tổng của các lũy thừa khác nhau của 2. Chẳng hạn, $13 = 8 + 4 + 1$ và $22 = 16 + 4 + 2$.

Ta dùng quy nạp mạnh từ $n = 1$. Bước cơ sở: $1 = 2^0$.

Bước quy nạp. Cho $k \geq 1$, giả sử khẳng định đúng với $1, \dots, k$, và đặt $n = k + 1$. Nếu $n$ chẵn thì $n = 2m$ với $1 \leq m \leq k$, và $m$ là một tổng của các lũy thừa khác nhau của 2. Nhân đôi mỗi lũy thừa, ta được các lũy thừa khác nhau của 2 có tổng bằng $n$. Nếu $n$ lẻ thì $n \geq 3$, nên $n - 1 = 2m$ với $1 \leq m \leq k$, và $m$ là một tổng của các lũy thừa khác nhau $2^{e_1}, \dots, 2^{e_r}$, và
$$ n = 2^{e_1 + 1} + \dots + 2^{e_r + 1} + 2^0 . $$
Các lũy thừa $2^{e_i + 1}$ đều không nhỏ hơn 2, nên $2^0$ khác chúng.
:::

Chứng minh này là một quy trình: chia đôi số đó, viết nửa của nó, rồi nhân đôi trở lại. Đó là phương pháp mà máy tính dùng để viết một số trong hệ cơ số 2, mỗi lần một bit.

::: check chk:ind-strong
1. Bước nào trong chứng minh của @thm:strong-induction dùng giả thiết thứ hai?
2. Với tem 3 xu và 5 xu, ta trả được mọi khoản kể từ số nào trở đi? Chứng minh cần bao nhiêu bước cơ sở?
3. Hãy tìm chỗ sai trong chứng minh sau đây rằng $2^n = 1$ với mỗi $n$: “$2^0 = 1$. Giả sử $2^j = 1$ với $j \leq k$. Khi đó $2^{k+1} = 2^k \cdot 2^k / 2^{k-1} = 1 \cdot 1 / 1 = 1$.”
:::
