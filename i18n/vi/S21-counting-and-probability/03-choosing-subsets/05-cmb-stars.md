---
title: "Chia các đồ vật giống nhau"
source: content/S21-counting-and-probability/03-choosing-subsets/05-cmb-stars.md
source_hash: "cb0b712f"
translator: agent
reviewed_by: ""
---

Một người mẹ chia 7 quả táo giống nhau cho 3 đứa con. Một đứa trẻ có thể không nhận được quả táo nào. Người mẹ có thể chia táo theo bao nhiêu cách?

Các quả táo giống nhau, nên một cách chia được xác định bởi số táo mà mỗi đứa trẻ nhận được. Chẳng hạn, 2 quả cho đứa thứ nhất, 4 quả cho đứa thứ hai và 1 quả cho đứa thứ ba là một cách chia. Ta viết nó là $(2, 4, 1)$. Thứ tự của các số là quan trọng, vì những đứa trẻ là những người khác nhau. Nhưng đây không phải là một danh sách các đồ vật khác nhau, và cũng không phải là một tập con. Ta cần một phép ghép mới.

## Ngôi sao và vạch ngăn

Vẽ 7 quả táo thành 7 ngôi sao trên một hàng. Đặt 2 vạch ngăn giữa các ngôi sao để cắt hàng thành 3 phần. Các ngôi sao trước vạch thứ nhất thuộc về đứa thứ nhất, các ngôi sao giữa hai vạch thuộc về đứa thứ hai, và các ngôi sao sau vạch thứ hai thuộc về đứa thứ ba. Chẳng hạn,
$$ \star\star \mid \star\star\star\star \mid \star \quad \text{cho} \quad (2, 4, 1), \qquad \star\star\star\star\star\star\star \mid \mid \quad \text{cho} \quad (7, 0, 0). $$
Hai vạch đứng cạnh nhau cho một đứa trẻ không có quả táo nào. Mỗi cách chia cho đúng một hàng gồm 7 ngôi sao và 2 vạch, và mỗi hàng như vậy cho đúng một cách chia. Cách đếm này được gọi là **phương pháp chia kẹo**. @fig:cmb-stars cho thấy ba hàng như vậy.

::: figure fig:cmb-stars {fig=s21-cmb-stars width=0.75}
Ba cách chia 7 quả táo giống nhau cho 3 đứa trẻ, mỗi cách là một hàng gồm 7 ngôi sao và 2 vạch. Các số ở bên phải là phần của ba đứa trẻ.
:::

Một hàng gồm 7 ngôi sao và 2 vạch có 9 vị trí, và hàng được xác định khi ta biết 2 vị trí của các vạch. Vậy có $\binom{9}{2} = 36$ cách chia.

::: theorem thm:cmb-stars (Chia các đồ vật giống nhau)
Cho $n \ge 0$ và $k \ge 1$. Số cách chia $n$ đồ vật giống nhau cho $k$ người khác nhau, trong đó một người có thể không nhận được đồ vật nào, là
$$ \binom{n + k - 1}{k - 1}. $$
Đây cũng là số nghiệm của $x_1 + x_2 + \dots + x_k = n$ với các số tự nhiên $x_1, \dots, x_k \ge 0$.
:::

::: proof
Một cách chia là một danh sách $(x_1, \dots, x_k)$ gồm các số tự nhiên $x_j \ge 0$ có tổng bằng $n$, trong đó $x_j$ là số đồ vật của người $j$. Vậy hai số đếm của định lý là cùng một số đếm. Ghép mỗi cách chia với hàng gồm $x_1$ ngôi sao, một vạch, $x_2$ ngôi sao, một vạch, và cứ thế, với $x_k$ ngôi sao ở cuối. Hàng có $n$ ngôi sao và $k - 1$ vạch. Ngược lại, mỗi hàng gồm $n$ ngôi sao và $k - 1$ vạch cho một cách chia: đếm các ngôi sao trước vạch thứ nhất, giữa các vạch, và sau vạch cuối cùng. Vậy phép ghép là một đối một. Một hàng có $n + k - 1$ vị trí, và được xác định bởi $k - 1$ vị trí của các vạch. Theo @thm:cmb-formula, có $\binom{n + k - 1}{k - 1}$ hàng.
:::

## Mỗi người nhận ít nhất một

::: corollary cor:cmb-stars-positive (Mỗi người ít nhất một đồ vật)
Cho $1 \le k \le n$. Số cách chia $n$ đồ vật giống nhau cho $k$ người khác nhau, sao cho mỗi người nhận ít nhất một đồ vật, là $\binom{n - 1}{k - 1}$.
:::

::: proof
Trước hết cho mỗi người một đồ vật. Sau đó chia tự do $n - k$ đồ vật còn lại. Mỗi cách chia loại thứ nhất đến từ đúng một cách chia $n - k$ đồ vật. Theo @thm:cmb-stars, có $\binom{(n - k) + k - 1}{k - 1} = \binom{n - 1}{k - 1}$ cách chia.
:::

Với các quả táo, có $\binom{6}{2} = 15$ cách chia trong đó mỗi đứa trẻ nhận ít nhất một quả táo.

::: example ex:cmb-equation (Nghiệm của một phương trình)
Phương trình $x + y + z = 10$ có bao nhiêu nghiệm với các số tự nhiên $x, y, z \ge 0$? Theo @thm:cmb-stars với $n = 10$ và $k = 3$, có $\binom{12}{2} = 66$ nghiệm. Nếu $x, y, z \ge 1$, có $\binom{9}{2} = 36$ nghiệm, theo @cor:cmb-stars-positive.
:::

::: example ex:cmb-ice-cream (Kem có thể lặp vị)
Một cửa hàng có 4 vị kem. Bạn mua 6 cốc, và hai cốc có thể cùng vị. Bạn có thể chọn các cốc theo bao nhiêu cách?

Các cốc cùng vị thì giống nhau, và thứ tự các cốc không quan trọng. Vậy một cách chọn được xác định bởi số cốc của mỗi vị. Các số này là các số tự nhiên có tổng bằng 6. Chia 6 cốc cho 4 vị: có $\binom{6 + 3}{3} = \binom{9}{3} = 84$ cách.
:::

::: pitfall pit:cmb-stars-different (Các ngôi sao là những đồ vật giống nhau)
Một người bà tặng 7 cuốn sách khác nhau cho 3 đứa cháu. Phương pháp chia kẹo không đếm được những món quà này, vì hai cuốn sách không thể đổi chỗ cho nhau trong một hàng ngôi sao giống nhau. Ở đây mỗi cuốn sách chọn một trong 3 đứa cháu, nên có $3^7 = 2187$ cách, theo @thm:mpr-strings. Chỉ dùng phương pháp chia kẹo khi các đồ vật bạn chia là giống nhau.
:::

::: check chk:cmb-stars
1. 5 đồng xu giống nhau có thể được bỏ vào 3 cái hộp khác nhau theo bao nhiêu cách?
2. Theo bao nhiêu cách, nếu mỗi hộp nhận ít nhất một đồng xu?
3. Phương trình $a + b + c + d = 8$ có bao nhiêu nghiệm với các số tự nhiên $a, b, c, d \ge 0$?
4. Một tiệm bánh có 3 loại bánh mì. Bạn có thể mua 10 ổ bánh mì theo bao nhiêu cách?
:::
