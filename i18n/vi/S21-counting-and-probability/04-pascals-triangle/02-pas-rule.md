---
title: "Quy tắc Pascal"
source: content/S21-counting-and-probability/04-pascals-triangle/02-pas-rule.md
source_hash: "0e1c211e"
translator: agent
reviewed_by: ""
---

Trong @fig:pas-opening, mỗi số bên trong một hàng là tổng của hai số ở ngay trên nó. Với các hệ số nhị thức, hai số ở trên vị trí $k$ của hàng $n$ nằm ở các vị trí $k - 1$ và $k$ của hàng $n - 1$. Đẳng thức giữa ba số này là **quy tắc Pascal**.

::: theorem thm:pas-rule (Quy tắc Pascal)
Cho $n$ và $k$ là các số tự nhiên với $1 \le k \le n - 1$. Khi đó
$$ \binom{n}{k} = \binom{n - 1}{k - 1} + \binom{n - 1}{k}. $$
:::

::: proof
Thứ nhất, một chứng minh bằng phép đếm. Cho $S$ là một tập gồm $n$ đồ vật, và cố định một đồ vật $x$ trong $S$. Ta phân loại các tập con có $k$ phần tử của $S$ thành hai nhóm.

Nhóm thứ nhất gồm các tập con chứa $x$. Một tập con như vậy có thêm $k - 1$ phần tử, được chọn từ $n - 1$ đồ vật khác $x$. Vậy nhóm thứ nhất có $\binom{n - 1}{k - 1}$ tập con.

Nhóm thứ hai gồm các tập con không chứa $x$. Một tập con như vậy có cả $k$ phần tử nằm trong $n - 1$ đồ vật khác $x$. Vậy nhóm thứ hai có $\binom{n - 1}{k}$ tập con.

Mỗi tập con thuộc đúng một nhóm. Theo quy tắc cộng (@thm:mpr-addition), số tất cả các tập con là tổng của hai số đó. Số này cũng là $\binom{n}{k}$.

Thứ hai, một chứng minh bằng đại số. Theo @thm:cmb-formula, và với $k! = k \cdot (k - 1)!$ và $(n - k)! = (n - k) \cdot (n - k - 1)!$,
$$ \binom{n - 1}{k - 1} = \frac{(n - 1)!}{(k - 1)! \, (n - k)!} = \frac{(n - 1)! \cdot k}{k! \, (n - k)!}, \qquad \binom{n - 1}{k} = \frac{(n - 1)!}{k! \, (n - k - 1)!} = \frac{(n - 1)! \cdot (n - k)}{k! \, (n - k)!}. $$
Hai phân số có cùng mẫu số, nên
$$ \binom{n - 1}{k - 1} + \binom{n - 1}{k} = \frac{(n - 1)! \cdot (k + n - k)}{k! \, (n - k)!} = \frac{(n - 1)! \cdot n}{k! \, (n - k)!} = \frac{n!}{k! \, (n - k)!} = \binom{n}{k}. $$
:::

Chứng minh bằng phép đếm cho biết tại sao quy tắc đúng. Chứng minh bằng đại số kiểm tra nó bằng công thức.

::: example ex:pas-committee (Một ban có hoặc không có Ana)
Một câu lạc bộ có 10 thành viên, và Ana là một trong số đó. Một ban gồm 4 thành viên hoặc có Ana hoặc không có. Nếu có Ana, ta chọn thêm 3 thành viên từ 9 thành viên còn lại, theo $\binom{9}{3} = 84$ cách. Nếu không có Ana, ta chọn cả 4 thành viên từ 9 thành viên còn lại, theo $\binom{9}{4} = 126$ cách. Vậy có $84 + 126 = 210$ ban, và $\binom{10}{4} = 210$.
:::

## Tam giác các tổng

Bây giờ ta có thể trả lời câu hỏi ở đầu chương.

::: corollary cor:pas-sums (Tam giác các tổng)
Lập các hàng số như ở @fig:pas-opening: hàng 0 là số 1, mỗi hàng bắt đầu và kết thúc bằng 1, và mỗi số khác là tổng của hai số ở ngay trên nó. Khi đó số ở vị trí $k$ của hàng $n$ là $\binom{n}{k}$.
:::

::: proof
Ta dùng quy nạp theo $n$. Hàng 0 là $1 = \binom{0}{0}$. Cho $n \ge 1$, và giả sử hàng $n - 1$ chứa các số $\binom{n - 1}{0}, \dots, \binom{n - 1}{n - 1}$. Hai đầu của hàng $n$ là $1 = \binom{n}{0}$ và $1 = \binom{n}{n}$. Với $1 \le k \le n - 1$, số ở vị trí $k$ của hàng $n$ là $\binom{n - 1}{k - 1} + \binom{n - 1}{k}$, và số này bằng $\binom{n}{k}$ theo @thm:pas-rule.
:::

Vậy ta có thể tìm các hệ số nhị thức chỉ bằng phép cộng. Với các hàng nhỏ, cách này thường nhanh hơn công thức.

::: example ex:pas-row-ten (Hàng 10 từ hàng 9)
Hàng 9 là $1, 9, 36, 84, 126, 126, 84, 36, 9, 1$. Cộng từng cặp số kề nhau:
$$ 1, \ \ 1 + 9 = 10, \ \ 9 + 36 = 45, \ \ 36 + 84 = 120, \ \ 84 + 126 = 210, \ \ 126 + 126 = 252, \ \ \dots $$
Theo tính đối xứng, hàng 10 là $1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1$. Vậy $\binom{10}{4} = 210$, như ở @ex:pas-committee.
:::

Quy tắc này cũng giải thích @ex:pas-row-sums. Mỗi số của hàng $n - 1$ được cộng vào hai số của hàng $n$: số ở dưới nó bên trái và số ở dưới nó bên phải. Vậy tổng của hàng $n$ gấp đôi tổng của hàng $n - 1$.

::: pitfall pit:pas-rule-ends (Quy tắc dành cho các số bên trong một hàng)
Quy tắc Pascal cần $1 \le k \le n - 1$. Với $k = 0$, vế phải có $\binom{n - 1}{-1}$, và một tập không có tập con nào có $-1$ phần tử. Hai đầu của mỗi hàng bằng 1 theo định nghĩa, không theo quy tắc. Ngoài ra, hai số mà ta cộng nằm ở hàng $n - 1$, không phải ở hàng $n$: trong quy tắc, cả hai số ở dưới đều là $n - 1$.
:::

::: check chk:pas-rule
1. $\binom{11}{4} = 330$ và $\binom{11}{5} = 462$. Tìm $\binom{12}{5}$.
2. Viết hàng 11 của tam giác từ hàng 10.
3. Một lớp có 15 học sinh, trong đó có Bo. Có bao nhiêu đội 6 học sinh có Bo? Có bao nhiêu đội không có Bo? Kiểm tra rằng tổng bằng $\binom{15}{6} = 5005$.
:::
