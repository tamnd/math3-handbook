---
title: "Bài tập"
source: content/D9-boolean-functions/01-fourier-expansion/exercises.md
source_hash: "5b4271a8"
translator: agent
reviewed_by: ""
---

::: exercise exr:wcub-or-two {level=1}
Tìm khai triển của $\mathrm{OR}_2$, hàm chỉ bằng $1$ tại $(1, 1)$. Sau đó dùng $\mathrm{OR}_n(x) = -\mathrm{AND}_n(-x)$ và @eq:wcub-and để tìm mọi hệ số của $\mathrm{OR}_n$.
:::

::: exercise exr:wcub-all-equal {level=1}
Cho $E(x) = 1$ khi $x_1 = x_2 = x_3$, và $E(x) = 0$ trong trường hợp ngược lại. Tìm khai triển của $E$. Sau đó tìm khai triển của hàm Boole bằng $-1$ đúng khi ba bit bằng nhau.
:::

::: exercise exr:wcub-reflection {level=1}
Cho $g(x) = f(-x)$. Biểu diễn các hệ số của $g$ qua các hệ số của $f$.
:::

::: exercise exr:wcub-four-means {level=1}
Dùng @prop:wcub-mean-variance để tìm trung bình và phương sai của mỗi hàm sau từ khai triển của nó.

1. $3 + 2 x_1 - x_1 x_2$.
2. $\mathrm{AND}_2$.
3. $\mathrm{Maj}_3$.
4. Hàm chỉ thị của điểm $(1, 1)$ trong $\{-1, 1\}^2$.
:::

::: exercise exr:wcub-odd {level=1}
Một hàm là *hàm lẻ* nếu $f(-x) = -f(x)$ với mọi $x$, và là *hàm chẵn* nếu $f(-x) = f(x)$ với mọi $x$. Những hệ số nào của một hàm lẻ bằng $0$? Những hệ số nào của một hàm chẵn bằng $0$? Chỉ ra rằng một hàm có $\hat{f}(S) = 0$ với mọi tập $S$ có kích thước chẵn là hàm lẻ.
:::

::: exercise exr:wcub-point-indicator {level=2}
Cho $a$ là một điểm của $\{-1, 1\}^n$. Chỉ ra rằng $\widehat{1_{\{a\}}}(S) = 2^{-n} \chi_S(a)$. Suy ra rằng $\sum_S \chi_S(a) \chi_S(x)$ bằng $2^n$ với $x = a$ và bằng $0$ với $x \ne a$.
:::

::: exercise exr:wcub-address {level=2}
Hàm địa chỉ trên $2 + 4$ bit đọc hai bit địa chỉ $x_1, x_2$ và trả về một trong bốn bit dữ liệu $y_{(1,1)}, y_{(1,-1)}, y_{(-1,1)}, y_{(-1,-1)}$, đó là bit có chỉ số $(x_1, x_2)$. Chỉ ra rằng nó có đúng 16 hệ số khác không, mỗi hệ số bằng $\frac{1}{4}$ hoặc $-\frac{1}{4}$. Tìm các trọng lượng $W^k$ của nó.
:::

::: exercise exr:wcub-majority-nine {level=2 compute=true}
Dùng `Values`, `Majority`, `Coefficients` và `Weights` của examples/D9/walsh để tính các trọng lượng $W^1, \dots, W^9$ của $\mathrm{Maj}_9$ từ 512 giá trị của nó. So sánh chúng với các hệ số trong bảng của @sec:wcub-catalogue và với $2/\pi$.
:::

::: exercise exr:wcub-one-coefficient {level=2}
Cho $f$ là một hàm Boole có $|\hat{f}(S)| = 1$ với một $S$ nào đó. Chỉ ra rằng $f = \chi_S$ hoặc $f = -\chi_S$. Cho một ví dụ về một hàm có giá trị trong $\mathbb{R}$, không phải hàm Boole, có một hệ số bằng $1$ và khác $\pm \chi_S$.
:::

::: exercise exr:wcub-change-coordinates {level=2}
Viết các hàm trên hình lập phương thành các hàm trên $\mathbb{F}_2^n$, như trong @sec:wcub-group. Cho $A$ là một ma trận khả nghịch cỡ $n \times n$ trên $\mathbb{F}_2$, và cho $g(a) = f(A a)$. Chỉ ra rằng $\hat{g}(s) = \hat{f}\big( (A^{-1})^{\mathsf{T}} s \big)$ với mỗi từ $s$. $f$ và $g$ có cùng các trọng lượng $W^k$ không? Hãy xét $n = 2$ và $f = \chi_{\{1\}}$.
:::

::: exercise exr:wcub-large-coefficient {level=2}
Chỉ ra rằng mọi hàm Boole trên $n$ bit có một hệ số với $|\hat{f}(S)| \ge 2^{-n/2}$. Chỉ ra rằng dấu bằng, $\max_S |\hat{f}(S)| = 2^{-n/2}$, xảy ra đúng với các hàm bent.
:::

::: exercise exr:wcub-bent-count {level=2 compute=true}
Dùng `Transform` của examples/D9/walsh để đếm các hàm bent trên 4 bit. Ở đó, một hàm Boole $f$ là hàm bent khi mỗi ô trong biến đổi của các giá trị của nó là $4$ hoặc $-4$. Chạy cùng phép đếm này trên 2 bit, và cho biết bạn tìm được những hàm nào.
:::

::: exercise exr:wcub-affine-equality {level=3}
Cho $H$ là một không gian con của $\mathbb{F}_2^n$, cho $a$ là một từ, và cho $a + H = \{a + h : h \in H\}$. Tìm các hệ số của $1_{a + H}$. Chỉ ra rằng $1_{a + H}$ và $\chi_T 1_{a + H}$, với mỗi tập $T$, đạt dấu bằng trong @thm:wcub-uncertainty.
:::

::: exercise exr:wcub-symmetric {level=3}
Một hàm $f$ là *hàm đối xứng* nếu $f(x) = F(|x|)$, trong đó $|x|$ là số tọa độ bằng $-1$ của $x$ và $F \colon \{0, \dots, n\} \to \mathbb{R}$.

1. Chỉ ra rằng $\hat{f}(S)$ chỉ phụ thuộc vào $|S|$.
2. Gọi $c_k$ là hệ số tại các tập có kích thước $k$. Chỉ ra rằng $c_k = 2^{-n} \sum_{j=0}^{n} F(j) \sum_{i} (-1)^i \binom{k}{i} \binom{n-k}{j-i}$.
3. Áp dụng phần 2 cho $\mathrm{AND}_n$, và so sánh với @eq:wcub-and.
:::

::: exercise exr:wcub-bent-even {level=3}
Chỉ ra rằng hàm bent trên $n$ bit chỉ tồn tại khi $n$ chẵn. Sau đó dùng @lem:wcub-product để chỉ ra rằng tích của một hàm bent trên $n$ bit và một hàm bent trên $m$ bit khác là một hàm bent trên $n + m$ bit.
:::

::: exercise exr:wcub-uncertainty-equality {level=4 source=odonnell2014}
Bạn tìm mọi trường hợp dấu bằng trong @thm:wcub-uncertainty. Điều này trả lời Bài tập 3.15(d) của [@odonnell2014]. Cho $f \ne 0$ thỏa mãn $|\operatorname{supp} f| \cdot |\operatorname{supp} \hat{f}| = 2^n$, và viết $B = \operatorname{supp} f$ và $A = \operatorname{supp} \hat{f}$.

1. Đi lại chứng minh của @thm:wcub-uncertainty. Chỉ ra rằng dấu bằng buộc ba điều sau xảy ra. Thứ nhất, $|f(x)| = M$ với mỗi $x \in B$. Thứ hai, $|\hat{f}(S)|$ như nhau với mọi $S \in A$. Thứ ba, với mỗi $x \in B$, mọi số $\hat{f}(S) \chi_S(x)$, $S \in A$, có cùng dấu với $f(x)$.
2. Cố định $x_0 \in B$, và cho $g(x) = f(x_0 x) / f(x_0)$. Chỉ ra rằng $g$ thỏa mãn cùng đẳng thức đó, với $g(\boldsymbol{1}) = 1$. Chỉ ra rằng $\hat{g}(S) = 1 / |\operatorname{supp} \hat{g}|$ với mỗi $S \in \operatorname{supp} \hat{g}$.
3. Cố định $S_0 \in \operatorname{supp} \hat{g}$, và cho $h = \chi_{S_0} g$. Chỉ ra rằng $h = 1_{B'}$, trong đó $B'$ là giá của $g$. Chỉ ra rằng $B'$ là tập các điểm $x$ có $\chi_U(x) = 1$ với mọi $U \in \operatorname{supp} \hat{h}$, và do đó $B'$ là một không gian con.
4. Kết luận rằng $f = c \, \chi_T \, 1_{a + H}$ với một số $c \ne 0$, một tập $T$, một từ $a$ và một không gian con $H$. Cùng với @exr:wcub-affine-equality, đó là mọi trường hợp dấu bằng.
:::

::: exercise exr:wcub-lean-majority {level=2 lean=true}
Trong Lean, viết một dấu thành một số nguyên $a$ với $a = 1$ hoặc $a = -1$. Viết hàm đa số của ba dấu là `if a + b + c > 0 then 1 else -1`. Chứng minh khai triển @eq:wcub-maj3 sau khi nhân cả hai vế với $2$, cho cả tám đầu vào.

```lean
example (a b c : ℤ) (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1) (hc : c = 1 ∨ c = -1) :
    2 * (if a + b + c > 0 then (1 : ℤ) else -1) = a + b + c - a * b * c := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao khai triển của một hàm trên các bit là duy nhất. Dùng số các đặc trưng và số chiều của không gian, và lấy $\mathrm{Maj}_3$ làm ví dụ.
- Một hàm độc tài, một hàm chẵn lẻ, $\mathrm{AND}_5$ và $\mathrm{Maj}_5$ có các cột khác nhau trong @fig:wcub-weights. Mỗi hình nói gì về cách hàm đó dùng các bit của nó?
- Hai cách mã hóa trong @sec:wcub-cube cho hai đa thức khác nhau của cùng một hàm. Bạn sẽ chọn cách nào để tính toán, và cách nào để chứng minh?
- *Dạy lại cho người khác.* Giải thích biến đổi nhanh trên bảng đen với tám giá trị của $\mathrm{Maj}_3$. Vẽ ba lượt của @fig:wcub-butterfly, và cho thấy vì sao mỗi lượt cần các kết quả của lượt trước. Sau đó đếm số phép toán với $n = 20$.
- Dự án: Với $n = 3$, tìm bằng một phép duyệt toàn bộ giá trị nhỏ nhất của $\max_S |\hat{f}(S)|$ trên mọi hàm Boole. Với $n = 5$, tìm bằng cách đổi ngẫu nhiên từng giá trị một. So sánh với cận của @exr:wcub-large-coefficient, và giải thích vì sao $n$ lẻ không thể đạt cận đó.
