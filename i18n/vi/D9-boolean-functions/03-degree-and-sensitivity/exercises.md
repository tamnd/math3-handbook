---
title: "Bài tập"
source: content/D9-boolean-functions/03-degree-and-sensitivity/exercises.md
source_hash: "f3c8183f"
translator: agent
reviewed_by: ""
---

::: exercise exr:dsen-and {level=1}
Tìm $s$, $\mathrm{bs}$, $C^0$, $C^1$, $D$ và $\deg$ của $\mathrm{AND}_n$, hàm chỉ bằng $-1$ tại $(-1, \dots, -1)$.
:::

::: exercise exr:dsen-parity {level=1}
Cho $S \ne \emptyset$. Tìm mọi số đo của chương này cho $\chi_S$ trên $n$ bit.
:::

::: exercise exr:dsen-address {level=1}
Hàm địa chỉ trên $k + 2^k$ bit đọc một địa chỉ $a$ từ $k$ bit đầu và trả về bit $y_a$ (@exr:wcub-address). Chỉ ra rằng độ nhạy của nó là $k + 1$ và $D = k + 1$.
:::

::: exercise exr:dsen-influence-sensitivity {level=1}
@eq:dsen-mean-sensitivity cho $\mathbf{I}[f] \le s(f)$. Chỉ ra rằng dấu bằng xảy ra khi và chỉ khi $s(f, x) = s(f)$ tại mọi điểm $x$. Kiểm tra rằng $\chi_S$ đạt dấu bằng còn $\mathrm{Maj}_3$ thì không.
:::

::: exercise exr:dsen-tree-coefficients {level=1}
Cho $f$ có một cây quyết định độ sâu $d$. Viết $f$ thành một tổng theo các lá, và chỉ ra rằng mỗi hệ số $\hat{f}(S)$ là một bội nguyên của $2^{-d}$. So sánh với @prop:dsen-granularity.
:::

::: exercise exr:dsen-equal {level=2}
Cho $n \ge 2$ và cho $\mathrm{Equ}_n$ bằng $-1$ khi cả $n$ bit bằng nhau và bằng $1$ trong trường hợp ngược lại. Chỉ ra rằng $C^0 = 2$, $C^1 = n$, $C = \max(C^0, C^1) = n$ và $D = n$.
:::

::: exercise exr:dsen-degree-one {level=2}
Chỉ ra rằng một hàm Boole bậc 1 là $x_i$ hoặc $-x_i$ với một $i$ nào đó.
:::

::: exercise exr:dsen-degree-two {level=2 compute=true}
Kiểm tra rằng $\frac{1}{2}(x_1 x_2 + x_1 x_3 + x_2 x_4 - x_3 x_4)$ là một hàm Boole. Sau đó đếm bằng chương trình các hàm Boole bậc 2 trên 4 bit phụ thuộc vào cả 4 bit.
:::

::: exercise exr:dsen-minimal-blocks {level=2}
Cho $f$ là hàm Boole. Gọi một khối nhạy $B$ tại $x$ là *tối tiểu địa phương* nếu không có $B \setminus \{i\}$ nào với $i \in B$ nhạy tại $x$.

1. Chỉ ra rằng $|B| \le s(f)$ cũng đúng với các khối này.
2. Nêu một hàm trên 3 bit có một khối tối tiểu địa phương nhưng không tối tiểu.
:::

::: exercise exr:dsen-smallest-degree {level=2 compute=true}
Dùng `SmallestMaxDegree` của examples/D9/measures để tìm $h(n)$ với $n = 1, 2, 3, 4$ bằng một phép duyệt toàn bộ. So sánh với $\lceil \sqrt{n} \rceil$.
:::

::: exercise exr:dsen-adjacency {level=2}
Cho $A$ là ma trận kề thông thường của $Q_n$, với các phần tử $0$ và $1$. Chỉ ra rằng $A \chi_S = (n - 2|S|) \chi_S$. Tìm trị riêng $\lambda_{2^{n-1}}(A)$, và cho biết @lem:dsen-interlacing cho điều gì với $|H| = 2^{n-1} + 1$ khi ta dùng $A$ thay cho $A_n$.
:::

::: exercise exr:dsen-monotone {level=2}
Cho $f$ là hàm tăng. Chỉ ra rằng $s(f) = \mathrm{bs}(f) = C(f)$. Gợi ý: có thể chọn một chứng chỉ nhỏ nhất tại $x$ trong số các tọa độ có $x_i = f(x)$.
:::

::: exercise exr:dsen-rubinstein {level=2}
Cho $k \ge 1$ và chia $4k^2$ bit thành $2k$ khối, mỗi khối gồm $2k$ bit. Một khối là “đúng” nếu các tọa độ bằng $-1$ của nó chính là hai tọa độ $2p - 1$ và $2p$ của khối, với một $p$ nào đó. Cho $f$ bằng $-1$ khi có một khối là “đúng”.

1. Tại một điểm có $f = 1$, chỉ ra rằng mỗi khối có không quá một tọa độ nhạy.
2. Tại một điểm có $f = -1$, chỉ ra rằng $s(f, x) \le 2k$.
3. Tìm $2k^2$ khối nhạy rời nhau tại $(1, \dots, 1)$. Vậy $\mathrm{bs}(f) \ge s(f)^2 / 2$.
:::

::: exercise exr:dsen-second-signing {level=3}
1. Đặt dấu $(-1)^{u_1 + \dots + u_{i-1}}$ lên mỗi cạnh của $Q_n$ theo hướng $i$. Chỉ ra rằng mỗi hình vuông có một số lẻ dấu trừ.
2. Cho $B$ là một ma trận đối xứng có các phần tử $\pm 1$ trên các cạnh của $Q_n$ và $0$ ở các chỗ khác, sao cho mỗi hình vuông có một số lẻ dấu trừ. Chỉ ra rằng $B^2 = nI$.
:::

::: exercise exr:dsen-symmetric {level=3}
Cho $f$ là một hàm Boole không phải hàm hằng và *đối xứng*: $f(x)$ chỉ phụ thuộc vào số tọa độ bằng $-1$ của $x$. Chỉ ra rằng $s(f) \ge \frac{n + 1}{2}$.
:::

::: exercise exr:dsen-subcube {level=3}
1. Cố định $n - k$ tọa độ của $Q_n$. Chỉ ra rằng ma trận con chính của $A_n$ trên hình lập phương con số chiều $k$ còn lại có bình phương bằng $kI$.
2. Chỉ ra rằng không có vectơ khác không nào bằng $0$ tại các điểm có $x_n = -1$ là vectơ riêng của $A_n$ ứng với $\sqrt{n}$. Vì sao điều này phù hợp với các số chiều trong chứng minh của @thm:dsen-huang?
:::

::: exercise exr:dsen-prime {level=4 source=buhrmandewolf2002}
Cho $p$ là một số nguyên tố lẻ và $n = p - 1$. Đặt $f(x) = F(k)$ tại các điểm $x$ có $k$ tọa độ bằng $-1$, trong đó mỗi $F(k)$ bằng $1$ hoặc $-1$ và $F$ không phải hàm hằng. Chỉ ra rằng $\deg f = n$ theo các bước sau.

1. Chỉ ra rằng $\binom{p-1}{k} \equiv (-1)^k \pmod{p}$ với $0 \le k \le p - 1$.
2. Chỉ ra rằng $2^n \hat{f}([n]) = \sum_k (-1)^k \binom{n}{k} F(k)$, và số nguyên này $\equiv \sum_{k=0}^{p-1} F(k) \pmod{p}$.
3. Một tổng của $p$ số hạng $\pm 1$ không bằng nhau hết thì không chia hết cho $p$. Hãy kết luận.
:::

::: exercise exr:dsen-lean-signed {level=2 lean=true}
Trong Lean, viết $A_2$ thành một ma trận số nguyên và chứng minh $A_2^2 = 2I$.

```lean
def A2 : Matrix (Fin 4) (Fin 4) ℤ := !![0, 1, 1, 0; 1, 0, 0, 1; 1, 0, 0, -1; 0, 1, -1, 0]

example : A2 * A2 = (2 : ℤ) • (1 : Matrix (Fin 4) (Fin 4) ℤ) := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao một tập gồm $2^{n-1} + 1$ đỉnh không thể tránh trị riêng $\sqrt{n}$ của $A_n$. Hãy dùng số chiều của hai không gian con.
- Bậc và độ nhạy gần nhau với mọi hàm, nhưng $\mathbf{I}[f]$ có thể nhỏ hơn $s(f)$ rất nhiều. Hàm nào của chương này cho thấy điều đó?
- Dự án: mở rộng `SmallestMaxDegree` đến $n = 5$ bằng một phép tìm kiếm có dùng tính đối xứng của hình lập phương, và so sánh với $\lceil \sqrt{5} \rceil = 3$.
