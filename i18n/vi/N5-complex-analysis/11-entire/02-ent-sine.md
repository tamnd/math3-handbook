---
title: Tích của hàm sin
source: content/N5-complex-analysis/11-entire/02-ent-sine.md
source_hash: "9e0f052f"
translator: agent
reviewed_by: ""
---

Hàm sin có các không điểm đơn $0, \pm 1, \pm 2, \dots$ (@prop:cps-trig-zeros). Tích của Euler ghép cặp các thừa số ứng với $n$ và $-n$, vì $(1 - z/n)(1 + z/n) = 1 - z^2/n^2$. Chứng minh so sánh các đạo hàm lôgarit, và để làm điều đó nó cần biểu diễn hàm côtang dưới dạng một tổng các phân thức đơn giản.

## Hàm côtang

::: proposition prop:ent-cotangent (Khai triển phân thức đơn giản của hàm côtang)
Với $z \in \mathbb{C} \setminus \mathbb{Z}$,
$$ \pi \cot \pi z = \frac{1}{z} + \sum_{n=1}^{\infty} \frac{2z}{z^2 - n^2} = \lim_{N \to \infty} \sum_{n = -N}^{N} \frac{1}{z - n} , $$ {#eq:ent-cotangent}
và chuỗi hội tụ đều địa phương trên $\mathbb{C} \setminus \mathbb{Z}$.
:::

::: proof
Cho $|z| \le r$ và $n \ge 2r$. Khi đó $|z^2 - n^2| \ge n^2 - r^2 \ge \frac{3}{4} n^2$, nên số hạng có chỉ số $n$ có môđun không vượt quá $\frac{8r}{3n^2}$. Theo tiêu chuẩn M (@prop:cps-m-test), chuỗi hội tụ đều trên mỗi tập con compact của $\mathbb{C} \setminus \mathbb{Z}$. Gọi tổng là $h(z)$. Vì $\frac{2z}{z^2 - n^2} = \frac{1}{z - n} + \frac{1}{z + n}$, dạng thứ hai trong @eq:ent-cotangent là cùng một tổng.

Theo @cor:cif-series, ta có thể lấy đạo hàm từng số hạng:
$$ h'(z) = -\sum_{n \in \mathbb{Z}} \frac{1}{(z - n)^2} . $$
Chương 6 đã chứng minh $\sum_{n \in \mathbb{Z}} (n + a)^{-2} = \pi^2/\sin^2 \pi a$ với $a$ thực (@eq:res-shifted-squares). Chứng minh chỉ dùng việc $a$ không phải là số nguyên, nên công thức đúng với mỗi $a \in \mathbb{C} \setminus \mathbb{Z}$. Với $a = -z$ nó cho $h'(z) = -\pi^2/\sin^2 \pi z$, chính là đạo hàm của $\pi \cot \pi z$. Vậy $\pi \cot \pi z - h(z)$ là hằng trên miền $\mathbb{C} \setminus \mathbb{Z}$ (@thm:hol-zero-derivative). Cả hai hàm đều lẻ, nên hằng số $c$ thỏa $c = -c$, và $c = 0$.
:::

::: lean prop:ent-cotangent
:::

@fig:ent-cotangent cho thấy các tổng riêng phần. Chúng hội tụ chậm: phần đuôi $\sum_{n > N} \frac{2x}{x^2 - n^2}$ gần bằng $-\frac{2x}{N}$.

::: figure fig:ent-cotangent {fig=n5-ent-cotangent width=0.56}
Hàm $\pi \cot \pi x$ (nét đậm) và các tổng riêng phần $\frac{1}{x} + \sum_{n=1}^{N} \frac{2x}{x^2 - n^2}$ với $N = 1$ và $4$ (nét mảnh), với $0 < x < 2$. Tất cả đều có cực điểm tại $0$ và $1$. Tại $x = 1/2$ hàm côtang bằng $0$, và các tổng riêng phần với $N = 1$, $4$ và $20$ bằng $0.667$, $0.222$ và $0.049$.
:::

## Tích của Euler

::: theorem thm:ent-sine-product (Tích của hàm sin)
Với mọi $z \in \mathbb{C}$,
$$ \sin \pi z = \pi z \prod_{n=1}^{\infty} \Big( 1 - \frac{z^2}{n^2} \Big) , $$ {#eq:ent-sine-product}
và các tích riêng phần hội tụ đều địa phương trên $\mathbb{C}$.
:::

::: proof
Cho $S(z)$ là vế phải. Trên $|z| \le r$ các số hạng $g_n = -z^2/n^2$ có $\sup |g_n| = r^2/n^2$, và $\sum r^2/n^2 < \infty$. Theo @thm:ent-product-holomorphic, tích hội tụ đều địa phương, $S$ là hàm nguyên, và các không điểm của nó là các số nguyên, mỗi không điểm đều đơn. Trên $\mathbb{C} \setminus \mathbb{Z}$, @eq:ent-log-derivative và @eq:ent-cotangent cho
$$ \frac{S'(z)}{S(z)} = \frac{1}{z} + \sum_{n=1}^{\infty} \frac{-2z/n^2}{1 - z^2/n^2} = \frac{1}{z} + \sum_{n=1}^{\infty} \frac{2z}{z^2 - n^2} = \pi \cot \pi z . $$
Đặt $q = S/\sin \pi z$ trên $\mathbb{C} \setminus \mathbb{Z}$. Khi đó
$$ q' = q \Big( \frac{S'}{S} - \frac{\pi \cos \pi z}{\sin \pi z} \Big) = 0 , $$
nên $q$ là một hằng số $c$ trên miền này. Khi $z \to 0$, cả $S(z)/(\pi z)$ và $\sin(\pi z)/(\pi z)$ đều dần tới $1$, nên $c = 1$. Vậy $S = \sin \pi z$ ngoài các số nguyên, và tại các số nguyên cả hai vế đều bằng $0$.
:::

::: lean thm:ent-sine-product
:::

## Wallis và Euler

Đặt $z = \frac{1}{2}$ trong @eq:ent-sine-product. Vì $1 - \frac{1}{4n^2} = \frac{(2n - 1)(2n + 1)}{(2n)^2}$,
$$ 1 = \frac{\pi}{2} \prod_{n=1}^{\infty} \frac{(2n - 1)(2n + 1)}{2n \cdot 2n} , \qquad \frac{\pi}{2} = \frac{2}{1} \cdot \frac{2}{3} \cdot \frac{4}{3} \cdot \frac{4}{5} \cdot \frac{6}{5} \cdot \frac{6}{7} \cdots . $$
Đây là tích Wallis, mà N1 đã tìm ra từ các tích phân của $\sin^n x$ (@thm:wallis-product).

Euler cũng đọc ra được tổng của $1/n^2$. Tích riêng phần $P_N(z) = \pi z \prod_{n \le N} (1 - z^2/n^2)$ là một đa thức, và hệ số của $z^3$ trong nó là $-\pi \sum_{n \le N} 1/n^2$. Các hệ số của $P_N$ là các tích phân trên đường tròn $|z| = 1$ (@eq:cif-coefficients), và $P_N \to \sin \pi z$ đều trên đó. Vậy các hệ số hội tụ tới các hệ số Taylor của $\sin \pi z = \pi z - \frac{\pi^3 z^3}{6} + \cdots$. Do đó
$$ \sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6} , $$
giá trị mà @prop:res-basel đã tìm bằng thặng dư. Hệ số của $z^5$ cho $\sum 1/n^4 = \pi^4/90$ theo cùng cách.

## Tính tích

Tích hội tụ, nhưng chậm. Với $x$ thực không phải số nguyên, các thừa số sau $N$ cho
$$ \frac{\sin \pi x}{P_N(x)} = \prod_{n > N} \Big( 1 - \frac{x^2}{n^2} \Big) \approx 1 - x^2 \sum_{n > N} \frac{1}{n^2} \approx 1 - \frac{x^2}{N} . $$
Vậy sai số tương đối của $P_N$ gần bằng $x^2/N$.

::: algorithm alg:ent-sine-product (Các tích riêng phần của hàm sin)
Đầu vào: một điểm $z$ và một số thừa số $N$.

1. Đặt $p = \pi z$.
2. Với $n = 1, \dots, N$, nhân $p$ với $1 - z^2/n^2$.
3. Trả về $p$, và sai số $|p - \sin \pi z|$.
:::

Hàm Go dưới đây thực hiện các bước 1 và 2.

```go file=examples/N5/products/products.go region=sine
p := complex(math.Pi, 0) * z
for k := 1; k <= n; k++ {
    kk := complex(float64(k)*float64(k), 0)
    p *= 1 - z*z/kk
}
return p
```

Tại $z = \frac{1}{2}$ các sai số với $N = 1$, $10$, $100$ và $1000$ là $0.178$, $0.0241$, $0.00249$ và $0.000250$. Mỗi lần $N$ tăng gấp $10$ thì được thêm một chữ số. Tại $z = 2.5$ và $z = 0.5 + i$, $N$ nhân với sai số tương đối bằng $6.27$ và $1.249$ với $N = 1000$, gần với $|z|^2 = 6.25$ và $1.25$. Tích là một công cụ cho chứng minh, không phải để tính hàm sin.

::: check chk:ent-sine
1. Đặt $z = i$ trong @eq:ent-sine-product. Tích $\prod_{n \ge 1} (1 + \frac{1}{n^2})$ bằng bao nhiêu?
2. Viết $\sin z$ dưới dạng một tích. Thừa số nào của tích triệt tiêu tại $z = 3\pi$?
3. @alg:ent-sine-product cần bao nhiêu thừa số để có sai số tương đối $10^{-3}$ tại $z = 3.5$?
:::
