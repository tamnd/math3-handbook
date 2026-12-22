---
title: Công thức Jensen
source: content/N5-complex-analysis/11-entire/05-ent-jensen.md
source_hash: "9ba9ecfe"
translator: agent
reviewed_by: ""
---

Một đa thức bậc $n$ tăng như $|z|^n$ và có $n$ không điểm. Với hàm nguyên, mối liên hệ tương tự đúng ở dạng yếu hơn: nhiều không điểm buộc hàm phải tăng nhanh. Công thức Jensen làm cho điều này chính xác. Nó là [[mean-value-property|tính chất giá trị trung bình]] cho $\log |f|$, được hiệu chỉnh bởi các không điểm.

## Công thức

Với $|a| < r$, ánh xạ Möbius
$$ \beta_a(z) = \frac{r (z - a)}{r^2 - \bar a z} $$
có không điểm $a$, cực điểm $r^2/\bar a$ nằm ngoài đĩa đóng $\bar D(0, r)$, và môđun $1$ trên đường tròn $|z| = r$. Thật vậy, với $|z| = r$ ta có $r^2 = z \bar z$, nên $r^2 - \bar a z = z (\bar z - \bar a)$, và $|r^2 - \bar a z| = r |z - a|$. Với $r = 1$ các ánh xạ này là các ánh xạ $\varphi_a$ của @eq:conf-phi.

::: theorem thm:ent-jensen (Công thức Jensen)
Cho $f$ chỉnh hình trên một tập mở chứa $\bar D(0, r)$, với $f(0) \ne 0$ và không có không điểm trên đường tròn $|z| = r$. Cho $a_1, \dots, a_N$ là các không điểm của $f$ trong $D(0, r)$, lặp lại theo cấp của chúng. Khi đó
$$ \log |f(0)| + \sum_{k=1}^{N} \log \frac{r}{|a_k|} = \frac{1}{2\pi} \int_0^{2\pi} \log |f(re^{it})| \, dt . $$ {#eq:ent-jensen}
:::

::: proof
Cho $g = f / (\beta_{a_1} \cdots \beta_{a_N})$. Mỗi không điểm của $f$ trong đĩa bị triệt tiêu bởi một không điểm của một thừa số $\beta_{a_k}$, nên $g$ có các kỳ dị khử được ở đó (@prop:cif-factor). Các cực điểm của các $\beta_{a_k}$ cho các không điểm của $g$ nằm ngoài $\bar D(0, r)$. Đường tròn là compact, nên $g$ chỉnh hình và không có không điểm trên một đĩa $D(0, R)$ với $R > r$. Theo @cor:cint-log-simply-connected, $g = e^{h}$ ở đó, và $\log |g| = \operatorname{Re} h$ là hàm điều hòa. Theo định lý giá trị trung bình cho hàm điều hòa (@thm:harm-mean-value),
$$ \log |g(0)| = \frac{1}{2\pi} \int_0^{2\pi} \log |g(re^{it})| \, dt = \frac{1}{2\pi} \int_0^{2\pi} \log |f(re^{it})| \, dt , $$
vì $|\beta_{a_k}| = 1$ trên đường tròn. Tại tâm, $|\beta_{a_k}(0)| = |a_k|/r$, nên $\log |g(0)| = \log |f(0)| + \sum_k \log \frac{r}{|a_k|}$.
:::

::: lean thm:ent-jensen
:::

**Công thức Jensen** @eq:ent-jensen vẫn đúng khi $f$ có không điểm trên đường tròn, khi đó tích phân là suy rộng nhưng hội tụ (@exr:ent-jensen-proof). Với $f$ không có không điểm trong đĩa, nó là tính chất giá trị trung bình của hàm điều hòa $\log |f|$. Mỗi không điểm thêm số hạng dương $\log(r/|a_k|)$ vào vế trái.

Với một đa thức, công thức rút về một sự kiện: trung bình của $\log |z - a|$ trên đường tròn $|z| = r$ bằng $\log \max(r, |a|)$. @fig:ent-jensen cho thấy một ví dụ với hai không điểm bên trong đường tròn đơn vị và một không điểm bên ngoài.

::: figure fig:ent-jensen {fig=n5-ent-jensen width=0.84 panels=2}
(a) Các không điểm $\frac{1}{2}$ và $-0.3i$ của $p(z) = (z - \frac{1}{2})(z + 0.3i)(z - 2)$ bên trong đường tròn đơn vị, và không điểm $2$ bên ngoài. (b) Hàm $\log |p(e^{it})|$ với $0 \le t \le 2\pi$, và trung bình $\log 2 = 0.693$ của nó (nét đứt). Vế trái của @eq:ent-jensen là $\log 0.3 + \log 2 + \log \frac{10}{3} = \log 2$.
:::

## Đếm không điểm

Cho $n(t)$ là số không điểm của $f$ trong $D(0, t)$, đếm theo cấp của chúng. Nó là [hàm đếm]{.idx} của các không điểm. Một không điểm $a_k$ với $|a_k| < r$ được đếm trong $n(t)$ với $|a_k| < t < r$, nên
$$ \int_0^r \frac{n(t)}{t} \, dt = \sum_{|a_k| < r} \int_{|a_k|}^{r} \frac{dt}{t} = \sum_{|a_k| < r} \log \frac{r}{|a_k|} . $$
Công thức Jensen có dạng
$$ \int_0^r \frac{n(t)}{t} \, dt = \frac{1}{2\pi} \int_0^{2\pi} \log |f(re^{it})| \, dt - \log |f(0)| . $$ {#eq:ent-jensen-counting}
Vế phải không vượt quá $\log M(r) - \log |f(0)|$, trong đó $M(r) = \max_{|z| = r} |f(z)|$. Vậy một cận cho sự tăng trưởng của $f$ cho một cận cho số không điểm. @sec:ent-order biến điều này thành @prop:ent-zero-count.

Tương tự, nếu $|f| \le 1$ trên $\mathbb{D}$ và $f(0) \ne 0$, thì @eq:ent-jensen cho $\sum_{|a_k| < r} \log \frac{r}{|a_k|} \le -\log |f(0)|$ với mỗi $r < 1$. @sec:ent-blaschke dùng cận này.

## Kiểm tra công thức

Công thức hình thang trên $m$ điểm cách đều của đường tròn tính trung bình ở vế phải của @eq:ent-jensen.

::: algorithm alg:ent-jensen (Hai vế của công thức Jensen)
Đầu vào: một đa thức $p(z) = c \prod_k (z - a_k)$ với $c \ne 0$ và $p(0) \ne 0$, một bán kính $r$ sao cho không có nghiệm nào trên đường tròn $|z| = r$, và một số nút $m$.

1. Với $j = 0, \dots, m - 1$, đặt $z_j = re^{2\pi ij/m}$. Trung bình là $\frac{1}{m} \sum_j \log |p(z_j)|$.
2. Vế trái là $\log |p(0)|$ cộng với $\log(r/|a_k|)$ cho mỗi nghiệm có $|a_k| < r$.
:::

```go file=examples/N5/products/products.go region=jensen
for k := 0; k < m; k++ {
    z := cmplx.Rect(r, 2*math.Pi*float64(k)/float64(m))
    mean += math.Log(cmplx.Abs(p.Eval(z)))
}
mean /= float64(m)
right = math.Log(cmplx.Abs(p.Eval(0)))
for _, a := range p.Roots {
    if cmplx.Abs(a) < r {
        right += math.Log(r / cmplx.Abs(a))
    }
}
return mean, right, nil
```

Với đa thức của @fig:ent-jensen và $r = 1$, sai số của trung bình là $9.9 \cdot 10^{-4}$, $1.9 \cdot 10^{-6}$ và $1.5 \cdot 10^{-11}$ với $m = 8$, $16$ và $32$. Chúng giảm như $2^{-m}$. Lý do là chuỗi $\log |e^{it} - a| = -\operatorname{Re} \sum_{k \ge 1} \frac{a^k e^{-ikt}}{k}$ với $|a| < 1$: quy tắc trên $m$ nút lấy tích phân đúng các số hạng với $k < m$. Các nghiệm $\frac{1}{2}$ và $2$ đều để lại sai số cỡ $\frac{2^{-m}}{m}$.

::: check chk:ent-jensen
1. Kiểm tra @eq:ent-jensen với $f(z) = z - a$ với $0 < |a| < r$.
2. Cho $f$ là hàm nguyên với $f(0) = 1$ và $|f(z)| \le e^{|z|}$. Chứng tỏ rằng $f$ có nhiều nhất $er$ không điểm trong $D(0, r)$, với mỗi $r > 0$. Gợi ý: chặn dưới $\int_r^{er} \frac{n(t)}{t} \, dt$ bởi $n(r)$.
3. Ở chỗ nào trong chứng minh của @thm:ent-jensen ta dùng việc $f$ không có không điểm trên đường tròn?
:::
