---
title: "Chọn những gì bỏ ra"
source: content/S21-counting-and-probability/03-choosing-subsets/03-cmb-symmetry.md
source_hash: "c1ddff82"
translator: agent
reviewed_by: ""
---

Một lớp có 30 học sinh, và 28 em đi tham quan. Giáo viên có thể chọn 28 học sinh theo bao nhiêu cách? Công thức cho $\binom{30}{28} = \frac{30!}{28! \, 2!}$. Nhưng có một cách ngắn hơn để thấy đáp số. Chọn 28 học sinh đi cũng chính là chọn 2 học sinh ở lại. Vậy đáp số là $\binom{30}{2} = \frac{30 \cdot 29}{2} = 435$.

::: theorem thm:cmb-symmetry (Tính đối xứng)
Cho $0 \le k \le n$. Khi đó
$$ \binom{n}{k} = \binom{n}{n - k}. $$
:::

::: proof
Thứ nhất, một chứng minh bằng phép đếm. Cho $S$ là một tập gồm $n$ đồ vật. Ghép mỗi tập con $A$ có $k$ phần tử với tập con gồm các đồ vật không thuộc $A$. Tập con thứ hai này có $n - k$ phần tử. Các tập con $A$ khác nhau bỏ ra các đồ vật khác nhau, nên các tập con khác nhau được ghép với các tập con khác nhau. Mỗi tập con $B$ có $n - k$ phần tử được ghép với tập con gồm các đồ vật không thuộc $B$. Vậy phép ghép là một đối một, và hai loại tập con có cùng số lượng.

Thứ hai, một chứng minh bằng đại số. Theo @thm:cmb-formula,
$$ \binom{n}{n - k} = \frac{n!}{(n - k)! \, \bigl(n - (n - k)\bigr)!} = \frac{n!}{(n - k)! \, k!} = \binom{n}{k}. $$
:::

@fig:cmb-symmetry cho thấy phép ghép với $n = 5$ và $k = 2$. Mỗi cột gồm 5 chấm cho thấy một tập con có 2 phần tử được tô màu. 3 chấm còn lại của cột là tập con có 3 phần tử được ghép với nó.

::: figure fig:cmb-symmetry {fig=s21-cmb-symmetry width=1}
10 tập con có 2 phần tử của $\{1, 2, 3, 4, 5\}$, với 2 chấm được chọn tô màu. Các chấm rỗng trong mỗi cột tạo thành một tập con có 3 phần tử. Vậy $\binom{5}{2} = \binom{5}{3} = 10$.
:::

::: example ex:cmb-short (Dùng số nhỏ hơn)
$\binom{100}{98} = \binom{100}{2} = \frac{100 \cdot 99}{2} = 4950$. Ngoài ra $\binom{20}{17} = \binom{20}{3} = \frac{20 \cdot 19 \cdot 18}{6} = 1140$.
:::

## Tất cả các tập con

Theo @thm:mpr-subsets, một tập có $n$ phần tử có $2^n$ tập con. Mỗi tập con có một số $k$ phần tử nào đó, từ 0 đến $n$. Nếu ta phân loại các tập con theo số phần tử của chúng, quy tắc cộng cho một đẳng thức mới.

::: corollary cor:cmb-sum (Tổng các hệ số nhị thức)
Với mỗi số tự nhiên $n \ge 0$,
$$ \binom{n}{0} + \binom{n}{1} + \binom{n}{2} + \dots + \binom{n}{n} = 2^n. $$
:::

::: proof
Phân loại các tập con của một tập có $n$ phần tử thành các nhóm theo số phần tử của chúng. Nhóm các tập con có $k$ phần tử có $\binom{n}{k}$ thành viên, và mỗi tập con thuộc đúng một nhóm. Theo @thm:mpr-addition, tổng số là tổng ở vế trái. Theo @thm:mpr-subsets, tổng số là $2^n$.
:::

Với $n = 4$, điều này nói $1 + 4 + 6 + 4 + 1 = 16$. Chương 5 chứng minh cùng đẳng thức này bằng đại số, từ định lý nhị thức (@prop:bnt-row-sum).

::: pitfall pit:cmb-not-fraction ($\binom{n}{k}$ không phải là một phân số)
Ký hiệu $\binom{6}{2}$ không có gạch phân số giữa 6 và 2. Nó không phải là $\frac{6}{2} = 3$. Nó là số các tập con có 2 phần tử của một tập có 6 phần tử, và $\binom{6}{2} = 15$. Ngoài ra, $\binom{n}{k}$ không phải là $\binom{k}{n}$: số lớn hơn ở trên.
:::

::: check chk:cmb-symmetry
1. Tính $\binom{50}{48}$ và $\binom{15}{12}$.
2. Một tiệm pizza có 10 loại nhân, và một bánh pizza có 7 loại trong số đó. Bạn có thể chọn các loại nhân theo bao nhiêu cách? Hãy giải thích bằng các loại nhân mà bạn bỏ ra.
3. Kiểm tra @cor:cmb-sum với $n = 5$.
4. Có bao nhiêu tập con của $\{1, 2, \dots, 7\}$ có số phần tử lẻ? Hãy dùng tính đối xứng, và so sánh các tập con có $k$ phần tử với các tập con có $7 - k$ phần tử.
:::
