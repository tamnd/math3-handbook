---
title: "Đếm căn bậc hai"
source: content/A8-representations-of-finite-groups/10-frobenius-schur/04-fsi-square-roots.md
source_hash: "6ed04136"
translator: agent
reviewed_by: ""
---

## Số căn bậc hai

Với $g \in G$, gọi $r(g)$ là số các $x \in G$ với $x^2 = g$. Khi đó $r(1) - 1$ là số phần tử cấp $2$. Frobenius và Schur phát hiện rằng các chỉ số cho ta $r$ [@frobeniusschur1906].

::: theorem thm:fsi-square-roots (Đếm căn bậc hai) {lean="none: chứng minh dựa vào định lý chỉ số Frobenius-Schur cho biết kiểu của đặc trưng, định lý này được để lại cho một lượt sau"}
Với mỗi $g \in G$,
$$ r(g) = \sum_{\chi \in \operatorname{Irr}(G)} \nu(\chi)\,\chi(g). $$
:::

::: proof
Nếu $x^2 = g$, thì $(hxh^{-1})^2 = hgh^{-1}$. Vậy phép liên hợp bởi $h$ biến các căn bậc hai của $g$ một đối một lên các căn bậc hai của $hgh^{-1}$, và $r$ là một hàm lớp. Theo @thm:chor-basis, $r = \sum_\chi \langle r, \chi \rangle\chi$. Mỗi $x \in G$ là căn bậc hai của đúng một $g$, cụ thể là $g = x^2$. Vậy
$$ \langle r, \chi \rangle = \frac{1}{|G|}\sum_{g \in G} r(g)\overline{\chi(g)} = \frac{1}{|G|}\sum_{x \in G}\overline{\chi(x^2)} = \overline{\nu(\chi)} . $$
Theo @thm:fsi-indicator, $\nu(\chi)$ là một số nguyên, nên $\overline{\nu(\chi)} = \nu(\chi)$.
:::

Tại $g = 1$, định lý cho $r(1) = \sum_\chi \nu(\chi)\chi(1) \le \sum_\chi \chi(1)$, với dấu bằng đúng khi mọi kiểu đều là thực.

Với $Q_8$, các chỉ số là $1, 1, 1, 1, -1$, nên $r(1) = 1 + 1 + 1 + 1 - 2 = 2$ và $r(-1) = 1 + 1 + 1 + 1 + 2 = 6$. @fig:fsi-squares cho thấy ánh xạ bình phương của $Q_8$. Với $D_4$, mọi chỉ số đều bằng $1$, nên $r(1) = 1 + 1 + 1 + 1 + 2 = 6$ và $r(r^2) = 4 - 2 = 2$, ứng với các căn bậc hai $r$ và $r^3$ của $r^2$.

::: figure fig:fsi-squares {fig=a8-fsi-squares width=0.8}
Ánh xạ bình phương của $Q_8$: sáu phần tử có bình phương $-1$, và $\pm 1$ có bình phương $1$. Vậy $r(1) = 2$, $r(-1) = 6$, và $r = 0$ tại các phần tử còn lại.
:::

## Kiểm tra số đếm

::: algorithm alg:fsi-count-roots (Căn bậc hai so với các chỉ số)
Đầu vào: một nhóm hoán vị $G$, bảng của nó và các chỉ số $\nu(\chi)$. Đầu ra: một phép kiểm tra @thm:fsi-square-roots tại mỗi lớp.

1. Với mỗi lớp, đặt $r = 0$. Với mỗi $x \in G$, tính $x^2$, và nếu nó là phần tử đại diện của lớp của nó, cộng $1$ vào $r$ của lớp đó.
2. Với mỗi lớp $C_t$, tính $\sum_\chi \nu(\chi)\chi(g_t)$ và so sánh nó với $r(g_t)$.
:::

```go file=examples/A8/indicator/indicator.go region=count-roots
for c := range cl.Rep {
    s := characters.Int(T[0][0].M, 0)
    for n, chi := range T {
        s = s.Add(chi[c].Scale(big.NewRat(nu[n], 1)))
    }
    if !characters.Equal(s, characters.Int(T[0][0].M, r[c])) {
        return fmt.Errorf("class %d: %d square roots, but the sum is %v", c, r[c], s.Reduce())
    }
}
```

Với mười một nhóm của cuốn sách, phép kiểm thử thấy hai vế khớp nhau tại mọi lớp. Chẳng hạn, $\mathrm{GL}_2(\mathbb{F}_3)$ có $r(1) = 14$, và các hàng có $\nu = 0$ của nó là hai hàng có các giá trị $\pm i\sqrt 2$ của @sec:ctab-limits.

## Phép đối hợp trong nhóm đối xứng

Mục 8.6 đã thấy rằng $\sum_\lambda f^\lambda$ bằng $1, 2, 4, 10, 26$ với $n = 1, \dots, 5$, trong đó $f^\lambda$ là số đường đi tới $\lambda$ trong dàn Young (@sec:symr-lattice). Mục này dùng hai sự kiện từ Chương 9. Theo @cor:ytab-rational, mọi đặc trưng bất khả quy của $S_n$ là đặc trưng của một biểu diễn trên $\mathbb{Q}$. Theo @cor:ytab-dimension, $\chi^\lambda(1) = f^\lambda$.

::: corollary cor:fsi-symmetric-involutions (Phép đối hợp và dàn Young) {lean="none: chứng minh dựa vào định lý chỉ số Frobenius-Schur cho biết kiểu của đặc trưng, định lý này được để lại cho một lượt sau"}
Số hoán vị $\sigma \in S_n$ với $\sigma^2 = 1$ là $\sum_\lambda f^\lambda$, với tổng lấy trên các phân hoạch $\lambda$ của $n$.
:::

::: proof
Một biểu diễn trên $\mathbb{Q}$ là một biểu diễn bởi các ma trận thực. Vậy mỗi $\chi^\lambda$ có kiểu thực, và $\nu(\chi^\lambda) = 1$ theo @thm:fsi-indicator. Theo @thm:fsi-square-roots, @thm:symr-irreducibles và @cor:ytab-dimension, $r(1) = \sum_\lambda \chi^\lambda(1) = \sum_\lambda f^\lambda$.
:::

@exr:fsi-young-real chứng minh kiểu thực mà không cần Chương 9. Một hoán vị với $\sigma^2 = 1$ hoặc giữ cố định $n$, hoặc đổi chỗ $n$ với một trong $n - 1$ điểm còn lại. Vậy các số đếm $a_n$ thỏa mãn $a_n = a_{n-1} + (n - 1)a_{n-2}$, và chúng bằng $1, 2, 4, 10, 26, 76, 232, 764$ với $n = 1, \dots, 8$. @fig:fsi-involutions so sánh hai vế tới $n = 10$, và các phép kiểm thử kiểm tra chúng với $n \le 8$.

::: figure fig:fsi-involutions {fig=a8-fsi-involutions width=0.9}
Các hoán vị của $n$ điểm có bình phương $1$ (cột) và $\sum_\lambda f^\lambda$ (chấm), trên thang lôgarit với $n = 1, \dots, 10$. Cả hai đều là $1, 2, 4, 10, 26, 76, 232, 764, 2620, 9496$.
:::

::: check chk:fsi-square-roots
1. Hãy dùng @thm:fsi-square-roots để tìm số phần tử cấp $2$ trong $S_3$.
2. Hãy tìm $r(g)$ với mỗi phần tử $g$ của $C_4$, và so sánh với các chỉ số của bốn đặc trưng của nó.
3. Hãy chứng tỏ rằng $\sum_{g \in G} r(g) = |G|$.
:::
