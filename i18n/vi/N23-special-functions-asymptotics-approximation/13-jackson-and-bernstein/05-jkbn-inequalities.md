---
title: "Các bất đẳng thức của Bernstein và Markov"
source: content/N23-special-functions-asymptotics-approximation/13-jackson-and-bernstein/05-jkbn-inequalities.md
source_hash: "8aa2cd31"
translator: agent
reviewed_by: ""
---

## Một công thức cho đạo hàm

Đối với các định lý ngược, ta cần một cận theo chiều kia. Đạo hàm của một đa thức có thể lớn đến đâu, nếu đa thức không vượt quá 1? Marcel Riesz đã tìm ra một công thức cho $T'$ mà từ đó có thể đọc ra câu trả lời [@rieszm1914].

::: theorem thm:jkbn-riesz (Công thức M. Riesz) {lean="none: Mathlib không có công thức như vậy; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $n \ge 1$, cho $T$ là một đa thức lượng giác bậc nhiều nhất là $n$ với các hệ số thực hoặc phức, và đặt $t_k = \frac{(2k-1)\pi}{2n}$. Khi đó với mọi số thực $t$
$$ T'(t) = \sum_{k=1}^{2n} (-1)^{k+1} w_k \, T(t + t_k) , \qquad w_k = \frac{1}{4n \sin^2 \frac{t_k}{2}} , \qquad \sum_{k=1}^{2n} w_k = n . $$ {#eq:jkbn-riesz}
:::

Đây là **công thức nội suy M. Riesz**.

::: proof
Các số $t_1, \dots, t_{2n}$ là các không điểm của $\cos nt$ trong $[0, 2\pi)$. Đặt
$$ \ell_k(t) = \frac{(-1)^k}{2n} \cos nt \, \cot \frac{t - t_k}{2} = \frac{1}{2n} \sin n(t - t_k) \, \cot \frac{t - t_k}{2} . $$
Hai dạng này trùng nhau vì $n t_k = k\pi - \frac\pi2$. Vì $\sin nu \cot \frac u2 = 1 + 2 \sum_{j=1}^{n-1} \cos ju + \cos nu$, hàm $\ell_k$ là một đa thức lượng giác bậc $n$. Hàm này bằng 1 tại $t_k$ và bằng 0 tại các $t_j$ khác.

Vậy $R = T - \sum_k T(t_k) \, \ell_k$ bằng 0 tại mọi $t_k$. Khi đó $R(t) - R(0) \cos nt$ có $2n$ không điểm này và cả không điểm $0$. Bậc của hàm này nhiều nhất là $n$, nên nó bằng 0. Đạo hàm của $\cos nt$ tại $0$ bằng 0. Do đó $T'(0) = \sum_k T(t_k) \, \ell_k'(0)$, và dạng thứ nhất của $\ell_k$ cho
$$ \ell_k'(0) = \frac{(-1)^k}{2n} \cdot \frac{-1}{2 \sin^2 (t_k / 2)} = (-1)^{k+1} w_k . $$
Đây là công thức với $t = 0$. Ta áp dụng công thức này cho $s \mapsto T(t + s)$ để có công thức với mọi $t$. Với $T(t) = \sin nt$ và $t = 0$, công thức nói rằng $n = \sum_k (-1)^{k+1} w_k \sin n t_k = \sum_k w_k$.
:::

::: example ex:jkbn-riesz-one (Các bậc nhỏ)
Với $n = 1$, các điểm là $\frac\pi2$ và $\frac{3\pi}{2}$, với $w_1 = w_2 = \frac12$. Vậy
$$ T'(t) = \tfrac12 \Big( T \Big( t + \frac\pi2 \Big) - T \Big( t - \frac\pi2 \Big) \Big) $$
đối với $T(t) = a + b \cos t + c \sin t$. Công thức này trông giống như một công thức tính đạo hàm bằng số với bước lớn, nhưng nó chính xác. Với $n = 4$, các trọng số là $1.6421$, $0.2025$, $0.0904$ và $0.0650$, rồi đến chính các số đó theo thứ tự ngược lại. Phần lớn của tổng 4 nằm ở hai điểm cạnh $t$, như @fig:jkbn-riesz cho thấy.
:::

::: figure fig:jkbn-riesz {fig=n23-jkbn-riesz width=0.85}
Công thức M. Riesz với $n = 4$. Ở khoảng cách $t_k$ tính từ $t$ là thừa số $(-1)^{k+1} w_k$ của $T(t + t_k)$. Các giá trị tuyệt đối có tổng bằng 4.
:::

Đoạn chương trình sau là công thức này viết bằng Go. Gói chương trình so sánh công thức với đạo hàm chính xác đối với các hệ số ngẫu nhiên.

```go file=examples/N23/jackson/jackson.go region=riesz
func RieszDerivative(f func(float64) float64, n int, t float64) float64 {
    sum := 0.0
    for k := 1; k <= 2*n; k++ {
        tk := float64(2*k-1) * math.Pi / float64(2*n)
        s := math.Sin(tk / 2)
        w := 1 / (4 * float64(n) * s * s)
        if k%2 == 0 {
            w = -w
        }
        sum += w * f(t+tk)
    }
    return sum
}
```

## Bất đẳng thức Bernstein

::: theorem thm:jkbn-bernstein (Bất đẳng thức Bernstein) {lean="none: Mathlib không có bất đẳng thức như vậy cho các đa thức lượng giác; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $T$ là một đa thức lượng giác bậc nhiều nhất là $n$ với các hệ số thực hoặc phức. Khi đó $\lVert T' \rVert \le n \, \lVert T \rVert$. Dấu bằng xảy ra đối với $\sin nt$.
:::

::: proof
Với $n = 0$, cả hai vế bằng 0. Với $n \ge 1$, @eq:jkbn-riesz cho $|T'(t)| \le \sum_k w_k \lVert T \rVert = n \lVert T \rVert$.
:::

Đây là **bất đẳng thức Bernstein cho đa thức lượng giác**. Phép thế $x = \cos \theta$ đưa bất đẳng thức này về đoạn $[-1, 1]$.

::: corollary cor:jkbn-bernstein-interval (Bất đẳng thức Bernstein trên một đoạn) {lean="none: Mathlib không có bất đẳng thức như vậy; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $p$ là một đa thức thực hoặc phức bậc nhiều nhất là $n$, và gọi $\lVert p \rVert$ là giá trị lớn nhất của $|p|$ trên $[-1, 1]$. Khi đó với $|x| < 1$
$$ |p'(x)| \le \frac{n}{\sqrt{1 - x^2}} \, \lVert p \rVert . $$
:::

::: proof
Đặt $T(\theta) = p(\cos \theta)$. Bậc của $T$ nhiều nhất là $n$, và $T'(\theta) = -p'(\cos \theta) \sin \theta$. Vậy $|p'(\cos \theta)| \, |\sin \theta| \le n \lVert p \rVert$.
:::

Ở bên trong đoạn, đạo hàm có cỡ $n$. Ở hai đầu, cận này vô hạn, và tại đó ta cần một cận khác.

## Bất đẳng thức Markov

::: lemma lem:jkbn-schur (Từ một hàm trọng đến hai đầu) {lean="none: Mathlib không có bổ đề như vậy; bổ đề này sẽ có cùng với tệp Lean của tập này"}
Cho $n \ge 1$, và cho $q$ là một đa thức bậc nhiều nhất là $n - 1$ với $|q(x)| \sqrt{1 - x^2} \le 1$ trên $[-1, 1]$. Khi đó $|q(x)| \le n$ trên $[-1, 1]$.
:::

::: proof
Đặt $x_k = \cos \frac{(2k-1)\pi}{2n}$ với $1 \le k \le n$. Đây là các không điểm của $T_n$.

*Ở giữa.* Cho $|x| \le x_1$. Khi đó $\sqrt{1 - x^2} \ge \sin \frac{\pi}{2n} \ge \frac1n$, vì $\sin u \ge \frac{2u}{\pi}$ với $0 \le u \le \frac\pi2$. Vậy $|q(x)| \le n$.

*Ở gần hai đầu.* Cho $x_1 < x \le 1$; đầu kia tương tự. Phép nội suy của $q$ tại các không điểm của $T_n$ cho
$$ q(x) = \sum_{k=1}^n \frac{q(x_k)}{T_n'(x_k)} \cdot \frac{T_n(x)}{x - x_k} , \qquad |T_n'(x_k)| = \frac{n}{\sqrt{1 - x_k^2}} . $$
Vậy $|q(x_k) / T_n'(x_k)| \le \frac1n$. Mọi số $\frac{T_n(x)}{x - x_k}$ đều dương, và tổng của chúng là $T_n'(x)$. Do đó $|q(x)| \le \frac1n T_n'(x) = U_{n-1}(x)$. Với $x = \cos \theta$, số này là $\frac{\sin n\theta}{\sin \theta}$, và $|\sin n\theta| \le n |\sin \theta|$ bằng quy nạp theo $n$.
:::

::: theorem thm:jkbn-markov (Markov) {lean="none: Mathlib có các cận cho đạo hàm của đa thức tại các điểm ở bên ngoài đoạn; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $p$ là một đa thức thực hoặc phức bậc nhiều nhất là $n$. Trên $[-1, 1]$ ta có $\lVert p' \rVert \le n^2 \lVert p \rVert$. Dấu bằng xảy ra đối với $T_n$.
:::

::: proof
Cho $n \ge 1$ và $\lVert p \rVert > 0$. Theo @cor:jkbn-bernstein-interval, đa thức $q = \frac{p'}{n \lVert p \rVert}$ thỏa mãn điều kiện của @lem:jkbn-schur. Vậy $|p'| \le n^2 \lVert p \rVert$. Đối với $T_n$ ta có $T_n'(1) = n U_{n-1}(1) = n^2$.
:::

A. A. Markov tìm ra bất đẳng thức này, và em trai ông là V. A. Markov tìm ra cận tốt nhất cho mọi đạo hàm cấp cao hơn [@markoff1916]. Cận đó là $\lVert p^{(k)} \rVert \le T_n^{(k)}(1) \, \lVert p \rVert$; ta phát biểu kết quả này mà không chứng minh. Gộp lại, đó là **bất đẳng thức anh em Markov**. Ở bên ngoài đoạn, cận với $T_n^{(k)}$ là một phần của @thm:chba-growth. @fig:jkbn-markov cho thấy hai cận cho đạo hàm của $T_6$.

::: figure fig:jkbn-markov {fig=n23-jkbn-markov width=0.8}
Giá trị tuyệt đối $|T_6'(x)|$ trên $[-1, 1]$ (nét liền), ở dưới cận của Bernstein $\frac{6}{\sqrt{1 - x^2}}$ (nét đứt) và cận của Markov $36$ (chấm chấm). Đường cong chạm vào cận thứ nhất tại 6 điểm, và chỉ đạt đến cận thứ hai tại $\pm 1$.
:::

Cả hai bất đẳng thức đều cần thiết. Trong hai cận, cận của Markov chỉ nhỏ hơn khi $1 - x^2 < \frac{1}{n^2}$, tức là ở sát hai đầu.

::: check chk:jkbn-inequalities
1. Cho $T \in \mathcal{T}_{10}$ với $|T| \le 3$. Số $|T'|$ có thể lớn đến đâu?
2. Cho $p$ là một đa thức bậc 10 với $|p| \le 1$ trên $[-1, 1]$. Bạn được cận nào cho $|p'(0)|$ từ Bernstein, và cận nào từ Markov?
3. Vì sao chứng minh của @thm:jkbn-markov không dùng cận của Bernstein ở gần $x = 1$?
:::
