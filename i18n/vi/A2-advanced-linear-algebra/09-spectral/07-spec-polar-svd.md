---
title: Phân tích cực và phân tích giá trị kỳ dị
source: content/A2-advanced-linear-algebra/09-spectral/07-spec-polar-svd.md
source_hash: "c371d278"
translator: agent
reviewed_by: ""
---

Mọi số phức đều có dạng cực $z = e^{i\theta}|z|$, với $|z| = \sqrt{\overline{z}z}$. Nhân tử thứ nhất có môđun 1 và nhân tử thứ hai không âm. Với toán tử, các toán tử unita đóng vai trò của đường tròn đơn vị và các toán tử dương đóng vai trò của các số không âm. Vậy ta chờ đợi $T = U\sqrt{T^*T}$, và điều này đúng.

## Phân tích cực

::: definition def:spec-polar (Phân tích cực)
Một **phân tích cực** của một toán tử $T$ trên một không gian tích trong hữu hạn chiều là một phân tích $T = UP$ với $U$ unita và $P$ dương.
:::

::: lean def:spec-polar
:::

::: theorem thm:spec-polar (Phân tích cực) {lean="none: Mathlib không có phân tích cực của một toán tử"}
Mọi toán tử $T$ trên một không gian tích trong phức hữu hạn chiều $V$ có một phân tích cực $T = U\sqrt{T^*T}$. Trong mọi phân tích cực $T = UP$ nhân tử $P$ là $\sqrt{T^*T}$. Nếu $T$ khả nghịch thì $U$ cũng duy nhất.
:::

::: proof
Toán tử $T^*T$ dương theo @thm:spec-square-root, nên $P = \sqrt{T^*T}$ tồn tại. Với mọi $v$,
$$ \lVert Pv \rVert^2 = \langle v, P^2v \rangle = \langle v, T^*Tv \rangle = \lVert Tv \rVert^2 . $$ {#eq:spec-polar-norm}
Định nghĩa $S$ từ $\operatorname{range} P$ tới $\operatorname{range} T$ bởi $S(Pv) = Tv$. Nếu $Pv = Pw$ thì $\lVert T(v - w) \rVert = \lVert P(v - w) \rVert = 0$ theo @eq:spec-polar-norm, nên $Tv = Tw$, và $S$ được định nghĩa tốt. Nó tuyến tính, toàn ánh, và giữ nguyên độ dài theo @eq:spec-polar-norm. Vậy hai ảnh có cùng số chiều, và các phần bù trực giao của chúng cũng vậy. Cho $S'$ gửi một cơ sở trực chuẩn của $(\operatorname{range} P)^\perp$ tới một cơ sở trực chuẩn của $(\operatorname{range} T)^\perp$. Đặt $U = S$ trên $\operatorname{range} P$ và $U = S'$ trên phần bù của nó. Khi đó $U$ giữ nguyên độ dài của mỗi phần trong hai phần trực giao của một vectơ, và gửi chúng tới các vectơ trực giao. Vậy $U$ giữ nguyên độ dài, và nó là unita theo @thm:cip-unitary-equivalent. Ngoài ra $UPv = S(Pv) = Tv$ với mọi $v$.

Nếu $T = UP$ với $U$ unita và $P$ dương thì $T^*T = PU^*UP = P^2$. Vậy $P$ là căn bậc hai dương của $T^*T$, căn này duy nhất theo @thm:spec-square-root. Nếu $T$ khả nghịch thì $P$ khả nghịch theo @eq:spec-polar-norm, và $U = TP^{-1}$.
:::

Cùng chứng minh đó dùng được trên $\mathbb{R}$, với $U$ trực giao. Khi $T$ không khả nghịch, nhân tử $U$ tự do trên $(\operatorname{range} P)^\perp$, nên nó không duy nhất (@exr:spec-polar-unique).

::: example ex:spec-polar-shear (Phân tích cực của một phép trượt)
Cho $T = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$. Khi đó $T^{\mathsf T}T = \begin{pmatrix} 1 & 2 \\ 2 & 5 \end{pmatrix}$, và bạn có thể kiểm tra rằng $P = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ 1 & 3 \end{pmatrix}$ dương với $P^2 = T^{\mathsf T}T$. Vậy $P = \sqrt{T^{\mathsf T}T}$, và
$$ U = TP^{-1} = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}\frac{1}{\sqrt2}\begin{pmatrix} 3 & -1 \\ -1 & 1 \end{pmatrix} = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix} . $$
Phép trượt là một phép kéo giãn $P$ dọc theo hai đường thẳng trực giao, tiếp theo là một phép quay $U$ góc $-45$ độ. Các trị riêng của $P$ là $\sqrt2 + 1$ và $\sqrt2 - 1$.
:::

@fig:spec-polar cho thấy hai bước này.

::: figure fig:spec-polar {fig=a2-spec-polar width=0.95}
Phân tích cực $T = UP$ của phép trượt $T = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$. Bên trái: đường tròn đơn vị với các vectơ riêng trực chuẩn $e_1$ và $e_2$ của $P$. Ở giữa: $P$ kéo giãn $e_1$ theo hệ số $\sqrt2 + 1$ và co $e_2$ theo hệ số $\sqrt2 - 1$. Bên phải: $U$ quay hình elip một góc $-45$ độ, và kết quả là ảnh của đường tròn qua $T$.
:::

## Phân tích giá trị kỳ dị

Phân tích cực cùng với định lý phổ cho $P$ cho ta phân tích giá trị kỳ dị, dưới một dạng không dùng tọa độ.

::: corollary cor:spec-svd (Phân tích giá trị kỳ dị của một toán tử) {lean="none: Mathlib không có phân tích giá trị kỳ dị của một toán tử"}
Cho $T$ là một toán tử trên một không gian tích trong phức $V$ có số chiều $n$. Có các cơ sở trực chuẩn $e_1, \dots, e_n$ và $f_1, \dots, f_n$ của $V$ và các số $\sigma_1 \ge \dots \ge \sigma_n \ge 0$ với
$$ Tv = \sigma_1\langle e_1, v \rangle f_1 + \dots + \sigma_n\langle e_n, v \rangle f_n \quad \text{với mọi } v \text{ trong } V . $$
Các số $\sigma_k$ là các trị riêng của $\sqrt{T^*T}$, các [[singular-value|giá trị kỳ dị]] của $T$.
:::

::: proof
Cho $T = UP$ với $P = \sqrt{T^*T}$. Theo @thm:spec-complex, $P$ có một cơ sở trực chuẩn $e_1, \dots, e_n$ gồm các vectơ riêng, $Pe_k = \sigma_ke_k$, với $\sigma_k \ge 0$ theo @thm:spec-square-root. Sắp xếp chúng sao cho $\sigma_1 \ge \dots \ge \sigma_n$. Đặt $f_k = Ue_k$, một cơ sở trực chuẩn vì $U$ là unita. Khi đó $v = \sum_k \langle e_k, v \rangle e_k$, và $Tv = UPv = \sum_k \sigma_k\langle e_k, v \rangle f_k$.
:::

Theo ngôn ngữ ma trận: cho $V$ có các cột $e_k$, cho $W$ có các cột $f_k$, và cho $\Sigma = \operatorname{diag}(\sigma_1, \dots, \sigma_n)$. Khi đó $A = W\Sigma V^*$, dạng phức của @thm:svd. Ngược lại, phân tích giá trị kỳ dị cho các nhân tử cực $U = WV^*$ và $P = V\Sigma V^*$. Trong @ex:spec-polar-shear các giá trị kỳ dị của phép trượt là $\sqrt2 + 1$ và $\sqrt2 - 1$.

## Tính nhân tử unita

Higham tìm ra một phương pháp nhanh để tính $U$ khi $T$ khả nghịch [@higham1986]. Bắt đầu với $X_0 = T$ và lặp
$$ X_{k+1} = \tfrac12\left(X_k + X_k^{-*}\right) , $$ {#eq:spec-newton}
trong đó $X^{-*}$ là nghịch đảo của $X^*$. Để thấy vì sao phương pháp này hiệu quả, viết $T = W\Sigma V^*$. Nếu $X_k = W\Sigma_kV^*$ với $\Sigma_k$ chéo và dương thì $X_k^{-*} = W\Sigma_k^{-1}V^*$, nên lại có $X_{k+1} = W\Sigma_{k+1}V^*$. Mỗi giá trị kỳ dị biến đổi theo quy tắc $s \mapsto \frac12(s + 1/s)$. Đây là phương pháp Newton cho phương trình $s^2 = 1$, và nó hội tụ về 1 từ mọi $s > 0$. Vậy $X_k$ hội tụ về $WV^* = U$. Gần giới hạn, số chữ số đúng tăng gần gấp đôi sau mỗi bước.

::: algorithm alg:spec-polar-newton (Phép lặp Newton cho phân tích cực)
1. đầu vào: một ma trận khả nghịch $T$ cỡ $n \times n$ và một dung sai $\varepsilon$
2. $X \leftarrow T$
3. lặp:
4. | $Y \leftarrow \frac12(X + (X^{-1})^*)$
5. | dừng khi $\lVert Y - X \rVert_F \le \varepsilon\lVert Y \rVert_F$
6. | $X \leftarrow Y$
7. $U \leftarrow Y$ và $P \leftarrow U^*T$
8. trả về $U$ và $P$
:::

Gói Go `polar` nghịch đảo $X$ bằng phép khử Gauss-Jordan với chọn phần tử trụ một phần.

```go file=examples/A2/polar/polar.go region=newton
for done := false; !done; {
    if steps == maxSteps {
        return nil, nil, steps, ErrNoConvergence
    }
    y, err := Inverse(x)
    if err != nil {
        return nil, nil, steps, err
    }
    yh := cmat.ConjTranspose(y) // X^{-*}
    next := cmat.Zero(n, n)
    for i := range next {
        for j := range next[i] {
            next[i][j] = (x[i][j] + yh[i][j]) / 2
        }
    }
    done = cmat.Dist(next, x) <= tol*frobenius(next)
    x = next
    steps++
}
```

Các phép thử kiểm tra @ex:spec-polar-shear, các ma trận ngẫu nhiên tới cấp 20, và lỗi báo cho một ma trận suy biến. @fig:spec-newton cho thấy sai số ở mỗi bước.

::: figure fig:spec-newton {fig=a2-spec-newton width=0.95}
Sai số $\lVert X_k - U \rVert_F$ của phép lặp Newton @eq:spec-newton, trên thang lôgarit. Tô màu: phép trượt của @ex:spec-polar-shear. Màu đen, nét đứt: một ma trận phức ngẫu nhiên cấp 6. Màu xám: một ma trận cấp 6 có các giá trị kỳ dị từ 1 giảm xuống $10^{-4}$. Bước đầu tiên của nó tạo ra giá trị kỳ dị lớn $10^4/2$, và các bước tiếp theo chỉ chia đôi giá trị đó, cho tới khi giai đoạn nhanh bắt đầu.
:::

Sự khởi đầu chậm của đường màu xám có cách chữa. Higham nhân $X_k$ với một vô hướng trước mỗi bước, sao cho giá trị kỳ dị lớn nhất và nhỏ nhất của nó cùng tiến về 1. Với cách chuẩn hóa này, sự khởi đầu chậm gần như biến mất.

::: check chk:spec-polar
Tìm phân tích cực của $T = \begin{pmatrix} -2 & 0 \\ 0 & 3i \end{pmatrix}$.
:::
