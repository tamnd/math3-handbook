---
title: "Các tổng dọc theo một đường chéo"
source: content/S21-counting-and-probability/04-pascals-triangle/04-pas-patterns.md
source_hash: "7a06276f"
translator: agent
reviewed_by: ""
---

Trong @fig:pas-opening, cộng các số $1, 3, 6, 10$ đi xuống phía trái từ đầu hàng 2. Tổng bằng 20, và 20 nằm ở hàng 6, bên dưới và bên phải số 10. Điều tương tự xảy ra trên các đường chéo khác: $1 + 4 + 10 = 15$, và 15 nằm ở hàng 6. Quy luật này là **đẳng thức gậy khúc côn cầu**.

::: theorem thm:pas-hockey (Đẳng thức gậy khúc côn cầu)
Cho $k$ và $n$ là các số tự nhiên với $0 \le k \le n$. Khi đó
$$ \binom{k}{k} + \binom{k + 1}{k} + \binom{k + 2}{k} + \dots + \binom{n}{k} = \binom{n + 1}{k + 1}. $$
:::

@fig:pas-hockey cho thấy đẳng thức với $k = 2$ và $n = 5$. Các số ở vế trái tạo thành một đường dài, là cán gậy. Số ở vế phải là lưỡi gậy.

::: figure fig:pas-hockey {fig=s21-pas-hockey width=0.6}
Cây gậy khúc côn cầu với $k = 2$ và $n = 5$: $\binom{2}{2} + \binom{3}{2} + \binom{4}{2} + \binom{5}{2} = 1 + 3 + 6 + 10 = 20 = \binom{6}{3}$.
:::

::: proof
Thứ nhất, một chứng minh bằng phép đếm. Đếm các tập con có $k + 1$ phần tử của $\{1, 2, \dots, n + 1\}$. Có $\binom{n + 1}{k + 1}$ tập con như vậy. Phân loại chúng theo phần tử lớn nhất $m$. Giá trị của $m$ ít nhất là $k + 1$ và nhiều nhất là $n + 1$. Nếu phần tử lớn nhất là $m$, thì $k$ phần tử còn lại là một tập con của $\{1, \dots, m - 1\}$, nên có $\binom{m - 1}{k}$ tập con như vậy. Với $m = k + 1, k + 2, \dots, n + 1$, các số này là $\binom{k}{k}, \binom{k + 1}{k}, \dots, \binom{n}{k}$. Theo quy tắc cộng, tổng của chúng là $\binom{n + 1}{k + 1}$.

Thứ hai, một chứng minh bằng quy tắc Pascal. Ta dùng quy nạp theo $n$, với $k$ cố định. Với $n = k$, cả hai vế đều bằng 1. Cho $n > k$, và giả sử đẳng thức đúng với $n - 1$. Khi đó tổng các số hạng đầu đến $\binom{n - 1}{k}$ là $\binom{n}{k + 1}$, nên
$$ \binom{k}{k} + \dots + \binom{n - 1}{k} + \binom{n}{k} = \binom{n}{k + 1} + \binom{n}{k} = \binom{n + 1}{k + 1}, $$
theo @thm:pas-rule cho hàng $n + 1$ và vị trí $k + 1$.
:::

Chứng minh bằng quy tắc Pascal cho thấy cây gậy trong tam giác. Lưỡi gậy $\binom{n + 1}{k + 1}$ là tổng của $\binom{n}{k}$ và số ở bên phải nó trong hàng $n$. Số đó lại là một tổng, và cứ thế đi lên dọc theo cán gậy.

::: example ex:pas-gauss (Tổng $1 + 2 + \dots + n$)
Với $k = 1$, cán gậy là $\binom{1}{1} + \binom{2}{1} + \dots + \binom{n}{1} = 1 + 2 + \dots + n$. Vậy
$$ 1 + 2 + \dots + n = \binom{n + 1}{2} = \frac{(n + 1) n}{2}. $$
Đây là tổng của Gauss ở S20, Chương 3. Với $n = 100$, công thức cho $\binom{101}{2} = 5050$.
:::

::: example ex:pas-pyramid (Một kim tự tháp các quả bóng)
Các quả bóng được xếp thành một kim tự tháp có đáy là một tam giác. Lớp trên cùng có 1 quả bóng, và các lớp bên dưới có $3, 6, 10, \dots$ quả bóng, là các số tam giác. Lớp thứ $m$ tính từ trên xuống có $\binom{m + 1}{2}$ quả bóng. Một kim tự tháp 4 lớp có
$$ \binom{2}{2} + \binom{3}{2} + \binom{4}{2} + \binom{5}{2} = \binom{6}{3} = 20 $$
quả bóng, như ở @fig:pas-hockey. Các số $\binom{m + 2}{3} = 1, 4, 10, 20, 35, \dots$ quả bóng trong các kim tự tháp này là các [[tetrahedral-number>|số tứ diện]].
:::

::: pitfall pit:pas-hockey-start (Cán gậy bắt đầu ở cạnh tam giác)
Đẳng thức cần tổng bắt đầu ở $\binom{k}{k} = 1$, ở cạnh của tam giác. Nếu tổng bắt đầu thấp hơn, hãy trừ đi phần bị thiếu. Chẳng hạn,
$$ \binom{4}{2} + \binom{5}{2} + \binom{6}{2} = \binom{7}{3} - \Bigl(\binom{2}{2} + \binom{3}{2}\Bigr) = 35 - \binom{4}{3} = 35 - 4 = 31, $$
và thật vậy $6 + 10 + 15 = 31$.
:::

::: check chk:pas-patterns
1. Tính $1 + 4 + 10 + 20 + 35$ bằng đẳng thức gậy khúc côn cầu.
2. Tính $1 + 2 + 3 + \dots + 30$ bằng đẳng thức gậy khúc côn cầu.
3. Tính $\binom{5}{2} + \binom{6}{2} + \binom{7}{2} + \binom{8}{2} + \binom{9}{2}$.
4. Theo tính đối xứng, mỗi cây gậy khúc côn cầu có một ảnh đối xứng. Viết ảnh đối xứng của @fig:pas-hockey thành một tổng của $\binom{n}{0}$, $\binom{n + 1}{1}$, và cứ thế.
:::
