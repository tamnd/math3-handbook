---
title: "Các nhãn trên các quan hệ phủ"
source: content/D13-posets-lattices-matroids/07-order-complexes/07-ocx-labels.md
source_hash: "c85d4c79"
translator: agent
reviewed_by: ""
---

Ta thường có thể đọc ra một thứ tự bóc vỏ của một phức thứ tự từ các nhãn trên các quan hệ phủ của tập sắp thứ tự. Trong mục này $P$ là một tập sắp thứ tự phân bậc bị chặn có hạng $n \ge 1$ (@def:mob-graded). Khi đó mọi xích tối đại của $P$ có độ dài $n$, và các mặt tối đa của $\Delta(\overline{P})$ là các xích tối đại của $P$ sau khi bỏ $\hat{0}$ và $\hat{1}$. Vậy $\Delta(\overline{P})$ thuần túy và có số chiều $n - 2$.

Một *cách gán nhãn cạnh* của $P$ là một ánh xạ $\lambda$ gán cho mỗi quan hệ phủ $x \lessdot y$ của $P$ một số nguyên $\lambda(x, y)$. Một xích tối đại $x = x_0 \lessdot x_1 \lessdot \dots \lessdot x_k = y$ của một đoạn $[x, y]$ có *từ*
$$ \lambda(c) = \bigl( \lambda(x_0, x_1), \lambda(x_1, x_2), \dots, \lambda(x_{k-1}, x_k) \bigr) . $$
Các từ có cùng độ dài được so sánh *theo thứ tự từ điển*: $u$ đứng trước $v$ nếu $u_i < v_i$ tại vị trí đầu tiên $i$ mà ở đó chúng khác nhau. Xích này là *xích tăng* nếu từ của nó tăng ngặt, $\lambda_1 < \lambda_2 < \dots < \lambda_k$.

::: definition def:ocx-el-labelling (Gán nhãn EL) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Một cách gán nhãn cạnh $\lambda$ của một tập sắp thứ tự bị chặn $P$ là một **cách gán nhãn EL** (EL-labelling) nếu mỗi đoạn $[x, y]$ với $x < y$ có hai tính chất sau. Thứ nhất, $[x, y]$ có đúng một xích tối đại tăng. Thứ hai, từ của xích này đứng trước một cách ngặt các từ của mọi xích tối đại khác của $[x, y]$.
:::

Hai xích tối đại khác nhau có thể có cùng một từ. Xích tăng không thể có chung từ với một xích khác, vì từ của nó đứng đầu một cách ngặt.

::: definition def:ocx-falling-chain (Xích giảm) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Một xích tối đại của $P$ là một **xích giảm** (falling chain) nếu từ của nó giảm không ngặt, $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$.
:::

Cặp “tăng ngặt” và “giảm không ngặt” theo [@wachs2007, Definition 3.2.1]. Định nghĩa đầu tiên của Björner, như [@wachs2007, Remark 3.2.5] thuật lại, và Stanley [@stanley2012, Section 3.14] dùng cặp kia, tăng không ngặt và giảm ngặt. Với cặp kia, định lý dưới đây và chứng minh của nó vẫn đúng khi đổi vai trò của ngặt và không ngặt. Một *điểm giảm không ngặt* của một từ là một vị trí $r$ với $\lambda_r \ge \lambda_{r+1}$.

::: example ex:ocx-boolean-labels (Dàn Boole)
Trong dàn $B_n$ các tập con của $[n]$, gán cho quan hệ phủ $S \lessdot S \cup \{a\}$ nhãn $a$. Từ của một xích tối đại của $[S, T]$ liệt kê các phần tử của $T \setminus S$ theo thứ tự chúng được thêm vào. Các xích khác nhau có các từ khác nhau. Từ tăng duy nhất liệt kê $T \setminus S$ theo thứ tự tăng, và từ này đứng đầu trong mọi cách sắp xếp. Vậy cách gán nhãn này là một cách gán nhãn EL. Xích giảm duy nhất của $B_n$ thêm lần lượt $n, n-1, \dots, 1$. Trong lục giác của $B_3$, sáu xích có từ là sáu cách sắp xếp của $123$, và chỉ có $321$ là giảm.
:::

::: theorem thm:ocx-labelling (Các cách gán nhãn EL cho các thứ tự bóc vỏ) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự phân bậc bị chặn có hạng $n \ge 1$ với một cách gán nhãn EL $\lambda$. Liệt kê các xích tối đại của $P$ sao cho một xích có từ nhỏ hơn theo thứ tự từ điển thì đứng trước; các xích có cùng một từ có thể đứng theo thứ tự bất kỳ. Khi đó danh sách này, sau khi bỏ $\hat{0}$ và $\hat{1}$ khỏi mỗi xích, là một thứ tự bóc vỏ của $\Delta(\overline{P})$. Tập hạn chế của xích $x_0 \lessdot x_1 \lessdot \dots \lessdot x_n$ là tập các $x_r$ với $1 \le r \le n - 1$ và $\lambda(x_{r-1}, x_r) \ge \lambda(x_r, x_{r+1})$. Do đó
$$ \mu_P(\hat{0}, \hat{1}) = (-1)^n \cdot \#\{\text{các xích giảm của } P\} . $$
:::

Chứng minh có bốn bước.

1. Tại một điểm giảm không ngặt của một xích, một phép đổi chỗ cho một xích đứng trước, khác xích ban đầu ở một phần tử.
2. Nếu một xích $c'$ đứng trước $c$ thì $c$ có một điểm giảm không ngặt tại một phần tử không thuộc $c'$.
3. Bước 1 và Bước 2 cho điều kiện của @def:ocx-shellable, và cho các tập hạn chế.
4. @prop:ocx-shelling-euler và @thm:ocx-hall cho công thức của $\mu$.

::: proof
Cho $c$ là xích tối đại $\hat{0} = x_0 \lessdot x_1 \lessdot \dots \lessdot x_n = \hat{1}$, và viết $\lambda_r = \lambda(x_{r-1}, x_r)$.

Bước 1. Cho $1 \le r \le n - 1$ với $\lambda_r \ge \lambda_{r+1}$. Đoạn $[x_{r-1}, x_{r+1}]$ có độ dài $2$, và xích tăng của nó là $x_{r-1} \lessdot z \lessdot x_{r+1}$ với một phần tử $z$ duy nhất. Xích $x_{r-1} \lessdot x_r \lessdot x_{r+1}$ không tăng, nên $z \ne x_r$, và từ $(\lambda_r, \lambda_{r+1})$ của nó đứng sau một cách ngặt từ của xích tăng. Cho $c''$ là xích nhận được từ $c$ khi thay $x_r$ bởi $z$. Các từ của $c''$ và $c$ trùng nhau ngoài các vị trí $r$ và $r+1$, nên từ của $c''$ đứng trước một cách ngặt từ của $c$. Do đó $c''$ đứng trước $c$ trong danh sách, và $c'' \cap c = c \setminus \{x_r\}$.

Bước 2. Cho $c' = (y_0, \dots, y_n)$ đứng trước $c$ trong danh sách, với $c' \ne c$. Vì $P$ phân bậc nên một phần tử nằm trên cả hai xích có cùng chỉ số trong hai xích. Cho $k$ là chỉ số nhỏ nhất với $x_k \ne y_k$, và cho $m$ là chỉ số nhỏ nhất với $m > k$ và $x_m \in c'$. Chỉ số này tồn tại vì $x_n = \hat{1}$, và khi đó $x_m = y_m$. Vậy $1 \le k < m \le n$, và không phần tử nào trong $x_k, \dots, x_{m-1}$ thuộc $c'$. Hai xích đi từ $x_{k-1}$ tới $x_m$ theo hai cách khác nhau. Giả sử $x_{k-1} \lessdot x_k \lessdot \dots \lessdot x_m$ là xích tăng. Khi đó nó là xích tăng của $[x_{k-1}, x_m]$, và từ của nó đứng trước một cách ngặt từ của $y_{k-1} \lessdot \dots \lessdot y_m$. Hai từ đầy đủ trùng nhau trước vị trí $k$, nên từ của $c$ đứng trước một cách ngặt từ của $c'$. Điều này sai, vì $c'$ đứng trước $c$. Vậy phần từ $x_{k-1}$ tới $x_m$ không tăng, và có một $r$ với $k \le r \le m - 1$ và $\lambda_r \ge \lambda_{r+1}$. Khi đó $1 \le r \le n - 1$, và $x_r \notin c'$.

Bước 3. Lấy $c'$ và $r$ như trong Bước 2, và $c''$ như trong Bước 1 với $r$ này. Khi đó $c''$ đứng trước $c$, xích $c'' \cap c = c \setminus \{x_r\}$ có ít hơn $c$ một phần tử, và $c' \cap c \subseteq c \setminus \{x_r\}$. Điều này vẫn đúng sau khi bỏ $\hat{0}$ và $\hat{1}$, vì $x_r$ không phải là phần tử nào trong hai phần tử đó. Vậy danh sách này là một thứ tự bóc vỏ. Về tập hạn chế của $c$, Bước 1 chỉ ra rằng mỗi $x_r$ tại một điểm giảm không ngặt đều thuộc tập này. Ngược lại, cho $\lambda_r < \lambda_{r+1}$. Một xích tối đại chứa $c \setminus \{x_r\}$ là xích nhận được từ $c$ khi thay $x_r$ bởi một phần tử $w$ nào đó trong đoạn mở $(x_{r-1}, x_{r+1})$. Mà $x_{r-1} \lessdot x_r \lessdot x_{r+1}$ là xích tăng của đoạn của nó, nên mỗi $w \ne x_r$ cho một từ đứng sau một cách ngặt từ của $c$. Vậy không có xích nào đứng trước chứa $c \setminus \{x_r\}$, và $x_r$ không thuộc tập hạn chế.

Bước 4. Mặt tối đa của $c$ có $n - 1$ phần tử. Nó khép kín khi và chỉ khi mỗi $r$ từ $1$ tới $n - 1$ là một điểm giảm không ngặt, tức là khi $c$ là xích giảm. @prop:ocx-shelling-euler với $d = n - 2$ cho $\tilde{\chi}(\Delta(\overline{P})) = (-1)^{n-2} \cdot \#\{\text{các xích giảm}\}$. @thm:ocx-hall biến đẳng thức này thành công thức của $\mu_P(\hat{0}, \hat{1})$.
:::

Định lý này là của Björner [@bjorner1980]; [@wachs2007, Theorem 3.2.2] phát biểu nó ở dạng trên. Mỗi đoạn $[x, y]$ của $P$ lại bị chặn và phân bậc, và cách gán nhãn thu hẹp thành một cách gán nhãn EL của đoạn đó. Vậy công thức đúng cho $\mu(x, y)$ với các xích giảm của $[x, y]$.

Các hạng nhỏ cho các trường hợp đặc biệt.

- Với $n = 1$, xích duy nhất $\hat{0} \lessdot \hat{1}$ có một từ độ dài $1$, và từ này giảm. Phức là $\{\varnothing\}$, và $\mu = -1$.
- Với $n = 2$, cho $P$ có $k$ nguyên tử. Đúng một trong $k$ xích là xích tăng, và $k - 1$ xích còn lại có $\lambda_1 \ge \lambda_2$, nên chúng là xích giảm. Khi đó $\mu = k - 1$, như trong @thm:ocx-hall với $k$ điểm.
- Với $B_n$, @ex:ocx-boolean-labels cho một xích giảm, nên $\mu(\varnothing, [n]) = (-1)^n$, như trong @thm:mob-boolean.

Chương trình thử các từ bằng hai hàm sau, và nó kiểm tra @thm:ocx-labelling trên mọi cách gán nhãn của Mục 7.8.

```go file=examples/D13/ordercomplex/labels.go region=falling
// Increasing reports whether the word is strictly increasing, and Falling whether it is weakly decreasing.
func Increasing(w []int) bool {
    for i := 1; i < len(w); i++ {
        if w[i-1] >= w[i] {
            return false
        }
    }
    return true
}

func Falling(w []int) bool {
    for i := 1; i < len(w); i++ {
        if w[i-1] < w[i] {
            return false
        }
    }
    return true
}
```

::: check chk:ocx-labels

1. Trong $B_3$ với các nhãn của @ex:ocx-boolean-labels, những xích nào có một điểm giảm không ngặt tại vị trí $1$?
2. Một xích $\hat{0} \lessdot a \lessdot \hat{1}$ có từ $(2, 2)$. Xích này tăng, giảm, hay cả hai?
3. Gán nhãn cho các quan hệ phủ của một xích $0 < 1 < 2 < 3$ bởi $\lambda(i-1, i) = 1$ với mọi $i$. Đây có phải là một cách gán nhãn EL không, và $\mu(0, 3)$ bằng bao nhiêu?
:::
