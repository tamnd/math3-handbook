---
title: "Điểm nguyên"
source: content/N13-harmonic-analysis/10-oscillatory-integrals/07-hos-lattice.md
source_hash: "9646eabd"
translator: agent
reviewed_by: ""
---

## Bài toán hình tròn

Gọi $N(R)$ là số các điểm $k \in \mathbb{Z}^2$ có $|k| \le R$. Quanh mỗi điểm ta đặt một hình vuông cạnh $1$. Các hình vuông có tổng diện tích $N(R)$. Chúng nằm trong hình tròn bán kính $R + \frac{\sqrt2}{2}$, và chúng phủ hình tròn bán kính $R - \frac{\sqrt2}{2}$. Vậy
$$ |N(R) - \pi R^2| \le \pi \big( \sqrt2 \, R + \tfrac12 \big) . $$ {#eq:hos-gauss-bound}
@fig:hos-lattice vẽ trường hợp $R = 10$. Câu hỏi về số mũ tốt nhất của sai số là **bài toán hình tròn Gauss**.

::: figure fig:hos-lattice {fig=n13-hos-lattice width=0.5}
Có $317$ điểm nguyên trong hình tròn bán kính $10$. Diện tích của hình tròn là $314.16$.
:::

::: algorithm alg:hos-lattice (Đếm các điểm nguyên trong một hình tròn)
Đầu vào: một số nguyên $R \ge 0$.

1. Bắt đầu với $y = R$ và số đếm $0$. Cho $x$ chạy từ $0$ đến $R$.
2. Chừng nào $x^2 + y^2 > R^2$, giảm $y$ đi $1$. Khi đó cột của $x$ có $2y + 1$ điểm.
3. Cộng $2y + 1$ khi $x = 0$ và $2(2y + 1)$ khi $x > 0$, vì lúc này ta đếm cả cột của $-x$.
:::

```go file=examples/N13/oscillatory/oscillatory.go region=lattice
y := r
for x := int64(0); x <= r; x++ {
    for x*x+y*y > r*r {
        y--
    }
    if x == 0 {
        count += 2*y + 1
    } else {
        count += 2 * (2*y + 1)
    }
}
```

Chi phí là $O(R)$, và số đếm là chính xác.

| $R$ | $N(R)$ | $N(R) - \pi R^2$ | $R^{2/3}$ |
| --- | --- | --- | --- |
| $10$ | $317$ | $2.84$ | $4.6$ |
| $100$ | $31417$ | $1.07$ | $21.5$ |
| $1000$ | $3141549$ | $-43.65$ | $100$ |
| $10000$ | $314159053$ | $-212.36$ | $464.2$ |

Các sai số nhỏ hơn $R$ rất nhiều, và đó là do độ cong: chỉ những phần ngắn của đường tròn chạy dọc theo một hàng điểm nguyên.

::: theorem thm:hos-lattice (Các điểm nguyên trong một hình tròn) {lean="none: new; Mathlib has only the main term for lattice points in bounded sets"}
Có một hằng số $C$ sao cho $|N(R) - \pi R^2| \le C R^{2/3}$ với mọi $R \ge 1$.
:::

Ta áp dụng công thức tổng Poisson cho hàm chỉ thị $\chi_R$ của hình tròn. Tần số $k = 0$ cho $\pi R^2$. Biến đổi của $\chi_1$ có độ lớn $|\xi|^{-3/2}$, và $\sum_k |k|^{-3/2}$ phân kỳ. Vì vậy trước hết ta làm trơn $\chi_R$ ở cỡ $\delta$. Việc này cắt bỏ các tần số trên $\frac1\delta$ và gây ra một sai số cấp $R\delta$. Số $\delta$ tốt nhất làm cho hai sai số bằng nhau.

::: proof
*Biến đổi của hình tròn.* Ta chứng minh rằng
$$ |\hat\chi_1(\xi)| \le C \, |\xi|^{-3/2} \qquad (\xi \ne 0) . $$ {#eq:hos-disc}
Trường vectơ $x \mapsto \xi \, e^{-2\pi i x \cdot \xi}$ có độ phân kỳ $-2\pi i |\xi|^2 e^{-2\pi i x \cdot \xi}$. Vectơ pháp tuyến của đường tròn tại $x$ là $x$. Vậy định lý Green ở dạng thông lượng (@prop:green-flux-form) cho
$$ \hat\chi_1(\xi) = -\frac{1}{2\pi i |\xi|^2} \int_{S^1} (\xi \cdot x) \, e^{-2\pi i x \cdot \xi} \, d\sigma(x) . $$
Tích phân này là $\xi_1 \hat\mu_1(\xi) + \xi_2 \hat\mu_2(\xi)$ với các độ đo $\mu_j = x_j \sigma$. Theo @thm:hos-surface-decay với $n = 2$ môđun của nó không quá $C |\xi| \, |\xi|^{-1/2}$. Điều này chứng minh @eq:hos-disc. Theo phép co giãn $\chi_r$ có biến đổi $r^2 \hat\chi_1(r\xi)$.

*Phép đếm trơn.* Cho $\rho \in C_c^\infty(\mathbb{R}^2)$ không âm, có giá nằm trong hình tròn đơn vị và có $\int \rho \, dx = 1$. Với $0 < \delta \le 1$ và $r > 0$ đặt $N_\delta(r) = \sum_{k \in \mathbb{Z}^2} (\chi_r * \rho_\delta)(k)$. Hàm $\chi_r * \rho_\delta$ thuộc $C_c^\infty(\mathbb{R}^2)$, và biến đổi của nó là $r^2 \hat\chi_1(r\xi) \, \hat\rho(\delta\xi)$. Ta áp dụng @thm:psum-lattice với dàn $\mathbb{Z}^2$ và $x = 0$. Số hạng $k = 0$ là $r^2 \hat\chi_1(0) \hat\rho(0) = \pi r^2$. Vì $\hat\rho$ là một hàm Schwartz, $|\hat\rho(\xi)| \le \frac{C}{1 + |\xi|}$. Vậy theo @eq:hos-disc
$$ |N_\delta(r) - \pi r^2| \le C r^2 \sum_{k \ne 0} (r|k|)^{-3/2} \, \frac{1}{1 + \delta|k|} = C r^{1/2} \sum_{k \ne 0} \frac{|k|^{-3/2}}{1 + \delta|k|} . $$
Có không quá $C 4^j$ điểm $k$ với $2^j \le |k| < 2^{j+1}$. Phần đóng góp của chúng không quá $C 2^{j/2}$ và cũng không quá $C 2^{-j/2} \delta^{-1}$. Ta dùng cận thứ nhất khi $2^j \le \frac1\delta$ và cận thứ hai khi $2^j > \frac1\delta$. Cả hai tổng cấp số nhân đều không quá $C\delta^{-1/2}$. Do đó
$$ |N_\delta(r) - \pi r^2| \le C \, r^{1/2} \, \delta^{-1/2} \qquad (r > 0, \ 0 < \delta \le 1) . $$ {#eq:hos-smooth-count}

*Từ phía trên và từ phía dưới.* Cho $R \ge 2$ và $0 < \delta \le 1$. Giá trị $(\chi_r * \rho_\delta)(x)$ là một trung bình của $\chi_r$ trên các điểm có khoảng cách không quá $\delta$ tới $x$. Nếu $|x| \le R$, mọi điểm này nằm trong hình tròn bán kính $R + \delta$. Nếu $|x| > R$, không điểm nào trong số đó nằm trong hình tròn bán kính $R - \delta$. Vậy
$$ \chi_{R - \delta} * \rho_\delta \le \chi_R \le \chi_{R + \delta} * \rho_\delta , \qquad N_\delta(R - \delta) \le N(R) \le N_\delta(R + \delta) . $$ {#eq:hos-sandwich}
Bây giờ @eq:hos-smooth-count với $r = R \pm \delta \le 2R$ cho
$$ |N(R) - \pi R^2| \le \pi \big( (R + \delta)^2 - R^2 \big) + C (R/\delta)^{1/2} \le C \big( R\delta + (R/\delta)^{1/2} \big) . $$
Hai số hạng bằng nhau khi $\delta = R^{-1/3}$, và khi đó cả hai là $R^{2/3}$. Với $1 \le R \le 2$ định lý đúng vì $N(R) \le 13$.
:::

@fig:hos-lattice-error vẽ các sai số với các số nguyên $R \le 1000$. Thương lớn nhất của $|N(R) - \pi R^2|$ và $R^{2/3}$ là $2.60$, tại $R = 72$. Trong $1000$ sai số này có $981$ số âm. Điều này có một lý do, tuy chưa phải là một chứng minh. Với $R$ lớn, số hạng của $k$ trong tổng Poisson có một thừa số gần bằng $\cos(2\pi R|k| - \frac{3\pi}{4})$, và ở đây ta không chứng minh điều này. Khi $R$ và $|k|$ là các số nguyên, thừa số này là $-\frac{1}{\sqrt2}$.

::: figure fig:hos-lattice-error {fig=n13-hos-lattice-error width=0.9}
Sai số $N(R) - \pi R^2$ với các số nguyên $R$ từ $1$ đến $1000$, cùng với các đường cong $\pm R^{2/3}$ (nét đứt).
:::

Giả thuyết là $O(R^{1/2 + \varepsilon})$ với mỗi $\varepsilon > 0$, và nó vẫn chưa được giải quyết. Huxley đạt được số mũ $\frac{131}{208} = 0.6298$ bằng các tổng mũ [@huxley2003] (@exr:hos-huxley). Với các hình cầu cũng chứng minh đó dùng được (@exr:hos-ball).

::: check chk:hos-lattice
1. Ta sẽ chọn $\delta$ nào nếu biến đổi của $\chi_1$ chỉ là $O(|\xi|^{-1})$? Khi đó ta được cận nào?
2. Vì sao ta không áp dụng công thức tổng Poisson cho chính $\chi_R$?
3. Tính số các điểm nguyên trong hình vuông $|x_1|, |x_2| \le R$ với một số nguyên $R$, và so sánh nó với diện tích.
:::
