---
title: Các số tự nhiên và quy nạp
source: content/F1-proofs/07-induction/01-natural-numbers.md
source_hash: "6f615902"
translator: agent
reviewed_by: ""
---

Hãy cộng vài số lẻ đầu tiên và nhìn các tổng:
$$ 1 = 1, \quad 1 + 3 = 4, \quad 1 + 3 + 5 = 9, \quad 1 + 3 + 5 + 7 = 16, \quad 1 + 3 + 5 + 7 + 9 = 25 . $$
Các tổng là các số chính phương $1, 4, 9, 16, 25$. Có vẻ như tổng của $n$ số lẻ đầu tiên bằng $n^2$ với mọi $n$. Năm trường hợp không chứng minh được điều này, và một nghìn trường hợp cũng không. Một quy luật có thể dừng lại. Các số $n^2 + n + 41$ với $n = 0, 1, 2, \dots$ là $41, 43, 47, 53, 61, 71, \dots$, và mỗi số trong đó đều là số nguyên tố cho đến $n = 39$. Nhưng với $n = 40$, giá trị là $1600 + 40 + 41 = 1681 = 41^2$, không phải số nguyên tố, như @ex:pf-euler-fails đã cho thấy. Để chứng minh một mệnh đề với mọi số tự nhiên, ta cần một phương pháp bao quát tất cả chúng cùng một lúc. Mục này đưa ra phương pháp đó, sau khi ta xác định rõ các số tự nhiên là gì.

## Các số tự nhiên

Bạn biết các số tự nhiên qua việc đếm: bắt đầu từ 0 và cộng thêm 1, lặp đi lặp lại. Các sự kiện dưới đây là những sự kiện mà các chứng minh trong cuốn sách này dùng đến. Chương 11 bắt đầu từ chúng và xây dựng số học của $\mathbb{N}$.

::: definition def:natural-numbers (Các số tự nhiên)
Các **số tự nhiên** là các số $0, 1, 2, 3, \dots$, và $\mathbb{N}$ là tập hợp của chúng. Với mỗi $n \in \mathbb{N}$, số $n + 1$ là **số liền sau** của $n$. Ta dùng các tính chất sau.

1. $0 \in \mathbb{N}$, và nếu $n \in \mathbb{N}$ thì $n + 1 \in \mathbb{N}$.
2. $0$ không là số liền sau của một số tự nhiên nào: $n + 1 \neq 0$ với mỗi $n \in \mathbb{N}$.
3. Các số khác nhau có các số liền sau khác nhau: nếu $n + 1 = m + 1$ thì $n = m$.
4. Nếu một tập $S \subseteq \mathbb{N}$ chứa 0 và chứa $n + 1$ mỗi khi nó chứa $n$, thì $S = \mathbb{N}$.
:::

Trong cuốn sách này, và trong mọi tập của bộ sách, các số tự nhiên bắt đầu từ 0. Nhiều sách khác cho chúng bắt đầu từ 1. Lean và thư viện Mathlib của nó cho chúng bắt đầu từ 0, như chúng ta. Khi một mệnh đề cần các số dương, ta viết $n \geq 1$.

Tính chất 4 nói rằng $\mathbb{N}$ không có phần tử thừa. Bắt đầu từ 0 và lấy số liền sau: bạn được 0, rồi 1, rồi 2, và cứ thế, và mỗi số tự nhiên đều xuất hiện ở một bước nào đó. Một tập chứa 0 và đóng với bước “cộng 1” phải chứa mọi số xuất hiện như vậy, và đó là toàn bộ $\mathbb{N}$. Sau đây là một tập mà tính chất 4 không đúng. Gọi $T$ là tập gồm các số $0, 1, 2, \dots$ cùng với các nửa $\tfrac12, \tfrac32, \tfrac52, \dots$, với số liền sau là $x + 1$ như trước. Khi đó $T$ có các tính chất 1 đến 3, với $T$ thay cho $\mathbb{N}$. Nhưng tập con $\{0, 1, 2, \dots\}$ của nó chứa 0 và đóng với phép cộng 1, mà nó không phải là toàn bộ $T$. Các nửa là những phần tử thừa mà không chuỗi bước nào xuất phát từ 0 đi tới được, và tính chất 4 là quy tắc loại chúng ra.

Ta cũng dùng các phép tính số học và thứ tự của $\mathbb{N}$ mà bạn biết từ phổ thông: phép cộng và phép nhân với các quy tắc của chúng, và $m \leq n$ khi $n = m + k$ với một $k \in \mathbb{N}$ nào đó.

## Nguyên lý quy nạp

Tính chất 4 nói về các tập hợp. Phần lớn thời gian, ta muốn chứng minh một mệnh đề $P(n)$ với mỗi $n$, chẳng hạn “$1 + 3 + \dots + (2n - 1) = n^2$”. Bước chuyển từ tập hợp sang mệnh đề rất ngắn: hãy lấy tập các số mà mệnh đề đúng với chúng.

::: theorem thm:induction (Nguyên lý quy nạp)
Cho $P(n)$ là một mệnh đề về một số tự nhiên $n$. Giả sử

1. $P(0)$ đúng, và
2. với mỗi $k \in \mathbb{N}$, nếu $P(k)$ đúng thì $P(k + 1)$ đúng.

Khi đó $P(n)$ đúng với mỗi $n \in \mathbb{N}$.
:::

::: proof
Đặt $S = \{n \in \mathbb{N} \mid P(n) \text{ đúng}\}$. Theo giả thiết thứ nhất, $0 \in S$. Cho $k \in S$. Khi đó $P(k)$ đúng, nên $P(k + 1)$ đúng theo giả thiết thứ hai, và $k + 1 \in S$. Vậy $S$ chứa 0 và chứa $k + 1$ mỗi khi nó chứa $k$. Theo tính chất 4 của @def:natural-numbers, $S = \mathbb{N}$. Vậy $P(n)$ đúng với mỗi $n \in \mathbb{N}$.
:::

::: lean thm:induction
:::

Một chứng minh dùng @thm:induction là một **chứng minh bằng quy nạp**. Nó có hai phần. **Bước cơ sở** là chứng minh của $P(0)$. **Bước quy nạp** là chứng minh của phép kéo theo $P(k) \Rightarrow P(k + 1)$ với một $k$ tùy ý. Trong bước quy nạp, ta giả sử $P(k)$ và suy ra $P(k + 1)$. Giả thiết $P(k)$ là **giả thiết quy nạp**. Nó không phải là khẳng định rằng $P(k)$ đúng với mọi $k$. Nó là giả thiết của một phép kéo theo, mà ta chứng minh theo cách trực tiếp của Chương 3: giả sử giả thiết, suy ra kết luận. Đây là hai phần của @fig:dominoes: cú đẩy là bước cơ sở, và khoảng cách giữa các quân domino là bước quy nạp.

::: example ex:ind-first-proof (Lũy thừa của 2 tăng nhanh)
Ta chứng minh $2^n \geq n + 1$ với mỗi $n \in \mathbb{N}$. Gọi $P(n)$ là mệnh đề $2^n \geq n + 1$.

Bước cơ sở. $2^0 = 1 \geq 0 + 1$, nên $P(0)$ đúng.

Bước quy nạp. Cho $k \in \mathbb{N}$, và giả sử $P(k)$, tức là $2^k \geq k + 1$. Khi đó
$$ 2^{k+1} = 2 \cdot 2^k \geq 2(k + 1) = 2k + 2 \geq k + 2 , $$
trong đó bất đẳng thức thứ nhất dùng giả thiết quy nạp và bất đẳng thức cuối dùng $k \geq 0$. Vậy $2^{k+1} \geq (k + 1) + 1$, và đó là $P(k + 1)$.

Theo @thm:induction, $2^n \geq n + 1$ với mỗi $n \in \mathbb{N}$.
:::

Hãy đọc lại bước quy nạp. Nó không kiểm tra một trường hợp. Nó chứng minh, với một $k$ tùy ý, rằng bất đẳng thức với $k$ cho ta bất đẳng thức với $k + 1$. Áp dụng với $k = 0$, nó cho $P(1)$ từ $P(0)$; áp dụng với $k = 1$, nó cho $P(2)$ từ $P(1)$; và cứ thế dọc theo hàng domino.

## Bắt đầu từ một số khác

Một số mệnh đề sai với vài số đầu tiên và đúng từ một chỗ nào đó trở đi. Bất đẳng thức $2^n > 2n$ sai với $n = 1$ và $n = 2$, và nó đúng với $n = 0$ và với mỗi $n \geq 3$. Quy nạp có thể bắt đầu từ một số tự nhiên bất kỳ.

::: corollary cor:ind-start-at-m (Quy nạp từ một số bắt đầu)
Cho $m \in \mathbb{N}$, và cho $P(n)$ là một mệnh đề về một số tự nhiên $n$. Giả sử $P(m)$ đúng, và với mỗi $k \geq m$, nếu $P(k)$ đúng thì $P(k + 1)$ đúng. Khi đó $P(n)$ đúng với mỗi $n \geq m$.
:::

::: proof
Với $j \in \mathbb{N}$, gọi $Q(j)$ là mệnh đề $P(m + j)$. Khi đó $Q(0)$ là $P(m)$, và nó đúng. Nếu $Q(j)$ đúng thì $P(m + j)$ đúng với $m + j \geq m$, nên $P(m + j + 1)$ đúng theo giả thiết, và đây là $Q(j + 1)$. Theo @thm:induction, $Q(j)$ đúng với mỗi $j \in \mathbb{N}$. Mỗi $n \geq m$ có dạng $n = m + j$ với $j \in \mathbb{N}$, nên $P(n)$ đúng.
:::

::: example ex:ind-start-at-three (Một bất đẳng thức từ 3 trở đi)
Ta chứng minh $2^n > 2n$ với mỗi $n \geq 3$. Bước cơ sở: $2^3 = 8 > 6$. Bước quy nạp: cho $k \geq 3$ với $2^k > 2k$. Khi đó $2^{k+1} = 2 \cdot 2^k > 4k = 2k + 2k \geq 2k + 2$, vì $2k \geq 6 \geq 2$. Vậy $2^{k+1} > 2(k + 1)$. Theo @cor:ind-start-at-m, bất đẳng thức đúng với mỗi $n \geq 3$.
:::

::: pitfall pit:ind-no-base-case
Một bước quy nạp không có bước cơ sở thì không chứng minh được gì. Gọi $P(n)$ là mệnh đề sai $n = n + 1$. Bước quy nạp vẫn đúng: nếu $k = k + 1$ thì cộng 1 vào hai vế ta được $k + 1 = k + 2$, và đó là $P(k + 1)$. Nhưng $P(0)$ nói rằng $0 = 1$, điều này sai, nên không quân domino nào đổ cả. Hãy kiểm tra bước cơ sở mọi lần, kể cả khi nó trông dễ đến mức có vẻ không cần.
:::

::: check chk:ind-principle
1. Trong chứng minh của @thm:induction, tập $S$ là gì, và tính chất nào của $\mathbb{N}$ cho thấy $S = \mathbb{N}$?
2. Hãy chứng minh bằng quy nạp rằng $3^n \geq 2n + 1$ với mỗi $n \in \mathbb{N}$.
3. Một bạn sinh viên chứng minh $P(5)$ và chứng minh $P(k) \Rightarrow P(k + 1)$ với mỗi $k \geq 5$. Điều này chứng minh $P(n)$ với những $n$ nào?
:::
