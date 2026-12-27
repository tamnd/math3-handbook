---
title: Số nguyên Gauss
source: content/T1-elementary-number-theory/06-sums-of-squares/04-sqs-gaussian.md
source_hash: "1c316880"
translator: agent
reviewed_by: ""
---

Đẳng thức $x^2 + y^2 = (x + yi)(x - yi)$ biến một tổng của hai bình phương thành một tích. Gauss dùng vành này vào năm 1832 để nghiên cứu thặng dư của các lũy thừa bậc bốn [@irelandrosen1990]. Ta làm việc trong vành các số $x + yi$.

::: definition def:sqs-gaussian-integer (Số nguyên Gauss)
Một số nguyên Gauss là một số phức $\alpha = a + bi$ với $a, b \in \mathbb{Z}$. Tập các số này là $\mathbb{Z}[i]$.
:::

::: lean def:sqs-gaussian-integer
:::

Mỗi $\alpha \in \mathbb{Z}[i]$ là một **số nguyên Gauss**. Tổng, hiệu và tích của các số nguyên Gauss là số nguyên Gauss. Tính chia hết được định nghĩa như trong $\mathbb{Z}$: $\beta \mid \alpha$ nếu $\alpha = \kappa \beta$ với $\kappa \in \mathbb{Z}[i]$ nào đó.

::: definition def:sqs-norm (Chuẩn)
Chuẩn của $\alpha = a + bi$ là $N(\alpha) = \alpha \bar\alpha = a^2 + b^2$, trong đó $\bar\alpha = a - bi$.
:::

::: lean def:sqs-norm
:::

Vậy $N(\alpha) = |\alpha|^2$ là **chuẩn của số nguyên Gauss** $\alpha$. Nó là một số nguyên không âm, chỉ bằng 0 khi $\alpha = 0$, và $N(\alpha \beta) = N(\alpha) N(\beta)$, đây lại là @prop:sqs-brahmagupta. Nếu $\beta \mid \alpha$, thì $N(\beta) \mid N(\alpha)$ trong $\mathbb{Z}$. Một đơn vị là một ước của 1. Chuẩn của nó chia hết 1, nên các đơn vị là $\pm 1$ và $\pm i$. Hai số nguyên Gauss là liên kết nếu số này bằng một đơn vị nhân với số kia.

::: definition def:sqs-gaussian-prime (Số nguyên tố Gauss)
Một số nguyên Gauss $\pi$ là nguyên tố nếu nó khác 0, không là đơn vị, và mỗi ước của nó là một đơn vị hoặc một liên kết của $\pi$.
:::

::: lean def:sqs-gaussian-prime
:::

Một $\pi$ như vậy là một **số nguyên tố Gauss**. Nếu $N(\pi)$ là một số nguyên tố của $\mathbb{Z}$, thì $\pi$ là một số nguyên tố Gauss, vì một ước có chuẩn 1 hoặc $N(\pi)$, và một ước $\beta$ có chuẩn $N(\pi)$ cho $\pi = \kappa \beta$ với $N(\kappa) = 1$. Vậy $1 + i$, $2 + i$ và $3 + 2i$ là các số nguyên tố Gauss, còn $5 = (2 + i)(2 - i)$ thì không.

## Phép chia có dư

::: proposition prop:sqs-gaussian-division (Phép chia có dư)
Cho $\alpha, \beta \in \mathbb{Z}[i]$ với $\beta \neq 0$. Có $\kappa, \rho \in \mathbb{Z}[i]$ với $\alpha = \kappa \beta + \rho$ và $N(\rho) \leq N(\beta)/2$.
:::

::: proof
Viết số phức $\alpha / \beta = s + ti$ với $s, t$ hữu tỉ. Gọi $m$ và $n$ là các số nguyên gần $s$ và $t$ nhất, nên $|s - m| \leq \frac12$ và $|t - n| \leq \frac12$, và đặt $\kappa = m + ni$. Khi đó $\rho = \alpha - \kappa \beta$ là một số nguyên Gauss, và
$$
N(\rho) = |\alpha / \beta - \kappa|^2 \, N(\beta) = \bigl( (s - m)^2 + (t - n)^2 \bigr) N(\beta) \leq \tfrac12 N(\beta) .
$$
:::

::: lean prop:sqs-gaussian-division
:::

Thương $\kappa$ là điểm lưới gần $\alpha / \beta$ nhất, như trong @fig:sqs-gaussian-division.

::: figure fig:sqs-gaussian-division {fig=t1-sqs-gaussian-division width=0.6}
Phép chia $\alpha = 27 + 23i$ cho $\beta = 8 + i$. Thương $\alpha / \beta = (239 + 157i)/65 \approx 3.68 + 2.42i$ nằm trong hình vuông đơn vị quanh $\kappa = 4 + 2i$. Số dư $\rho = \alpha - \kappa \beta = -3 + 3i$ có chuẩn $18 \leq 65/2$.
:::

Như trong $\mathbb{Z}$, lặp lại phép chia cho ta thuật toán Euclid. Chuẩn của các số dư giảm dần, nên thuật toán dừng.

::: algorithm alg:sqs-gaussian-gcd (Thuật toán Euclid trong các số nguyên Gauss)
1. cho $\alpha, \beta \in \mathbb{Z}[i]$
2. khi $\beta \neq 0$
3. | đặt $\kappa$ là số nguyên Gauss gần $\alpha / \beta$ nhất
4. | thay $(\alpha, \beta)$ bằng $(\beta, \alpha - \kappa \beta)$
5. trả về $\alpha$
:::

Kết quả $\gamma$ là một ước chung lớn nhất của $\alpha$ và $\beta$: nó chia hết cả hai, và mỗi ước chung chia hết nó. Nó duy nhất nếu không kể một đơn vị. Chạy ngược các bước sẽ viết được $\gamma = \mu \alpha + \nu \beta$ với $\mu, \nu \in \mathbb{Z}[i]$, như đẳng thức Bézout trong F1. Các chứng minh của F1 khi đó chuyển sang nguyên văn. Nếu một số nguyên tố Gauss $\pi$ chia hết $\alpha \beta$ nhưng không chia hết $\alpha$, thì $\gcd(\pi, \alpha) = 1$, nên $1 = \mu \pi + \nu \alpha$, và $\pi$ chia hết $\beta = \mu \pi \beta + \nu \alpha \beta$. Đây là bổ đề Euclid trong $\mathbb{Z}[i]$. Mọi phần tử khác không và không là đơn vị đều là tích của các số nguyên tố Gauss, theo quy nạp trên chuẩn. Theo bổ đề Euclid, tích này duy nhất nếu không kể thứ tự và các đơn vị. Vậy $\mathbb{Z}[i]$ có tính phân tích duy nhất.

## Các số nguyên tố Gauss

::: theorem thm:sqs-gaussian-primes (Các số nguyên tố Gauss) {lean="none: thư viện này có các số nguyên tố hữu tỉ vẫn là số nguyên tố trong các số nguyên Gauss, nhưng không có danh sách tất cả các số nguyên tố Gauss sai khác một đơn vị"}
Không kể các đơn vị, các số nguyên tố Gauss là:

- $1 + i$, có chuẩn 2;
- các số nguyên tố $q \equiv 3 \pmod 4$ của $\mathbb{Z}$, có chuẩn $q^2$;
- $a + bi$ và $a - bi$ với mỗi số nguyên tố $p = a^2 + b^2 \equiv 1 \pmod 4$, có chuẩn $p$; hai số này không liên kết với nhau.
:::

::: proof
Cho $\pi$ là một số nguyên tố Gauss. Nó chia hết $\pi \bar\pi = N(\pi)$, một tích của các số nguyên tố của $\mathbb{Z}$, nên theo bổ đề Euclid nó chia hết một trong số đó, chẳng hạn $p$. Khi đó $N(\pi) \mid N(p) = p^2$, nên $N(\pi)$ bằng $p$ hoặc $p^2$.

Nếu $N(\pi) = p$, thì $\pi = a + bi$ với $a^2 + b^2 = p$, nên hoặc $p = 2$ và $\pi$ là một liên kết của $1 + i$, hoặc $p \equiv 1 \pmod 4$. Nếu $N(\pi) = p^2$, thì $p = \kappa \pi$ với $N(\kappa) = 1$, nên bản thân $p$ là một số nguyên tố Gauss. Điều này không xảy ra với $p = 2$ và với $p \equiv 1 \pmod 4$, vì $p = (a + bi)(a - bi)$ với các thừa số có chuẩn $p$. Vậy $p \equiv 3 \pmod 4$.

Ngược lại, mỗi số đã liệt kê có chuẩn nguyên tố là một số nguyên tố Gauss. Một số nguyên tố $q \equiv 3 \pmod 4$ cũng vậy: một thừa số $\beta$ không là đơn vị cũng không là liên kết có $N(\beta) = q$, nhưng $q$ không là tổng của hai bình phương. Cuối cùng, nếu $a - bi = \varepsilon (a + bi)$ với một đơn vị $\varepsilon$, thì kiểm tra bốn đơn vị cho $a = 0$, $b = 0$ hoặc $a = \pm b$, điều này không thể xảy ra với một số nguyên tố lẻ $a^2 + b^2$.
:::

@fig:sqs-gaussian-plane cho thấy các số nguyên tố Gauss có chuẩn dưới 400. Hình có các đối xứng của hình vuông, vì các đơn vị và phép liên hợp biến số nguyên tố thành số nguyên tố.

::: figure fig:sqs-gaussian-plane {fig=t1-sqs-gaussian-plane width=0.7}
316 số nguyên tố Gauss $a + bi$ với $a^2 + b^2 < 400$. Trên các trục (màu cam) là các số nguyên tố $q \equiv 3 \pmod 4$ đến 19 và các liên kết của chúng. Các số còn lại có chuẩn nguyên tố $2$ hoặc $p \equiv 1 \pmod 4$.
:::

Bây giờ ta có thể chứng minh @prop:sqs-r2. Viết $n = 2^c \prod p_j^{e_j} \prod q_k^{f_k}$, và $p_j = \pi_j \bar\pi_j$. Nếu $x + yi$ có chuẩn $n$, thì phân tích ra thừa số nguyên tố của nó có dạng
$$
x + yi = \varepsilon \, (1 + i)^c \prod_j \pi_j^{u_j} \bar\pi_j^{\,e_j - u_j} \prod_k q_k^{f_k / 2} ,
$$
vì tích các chuẩn phải bằng $n$. Mỗi $q_k$ xuất hiện với chuẩn $q_k^2$, nên mọi $f_k$ phải chẵn. Ngược lại, mỗi cách chọn đơn vị $\varepsilon$ và $0 \leq u_j \leq e_j$ cho một điểm, và theo tính phân tích duy nhất, các cách chọn khác nhau cho các điểm khác nhau. Vậy $r_2(n) = 4 \prod (e_j + 1)$ khi mọi $f_k$ đều chẵn, và bằng 0 trong trường hợp còn lại.

## Tìm nhanh x và y

Ước chung lớn nhất Gauss tìm ra $p = x^2 + y^2$ trong khoảng $\log p$ bước.

::: algorithm alg:sqs-two-squares (Một số nguyên tố dưới dạng tổng của hai bình phương)
1. cho một số nguyên tố $p \equiv 1 \pmod 4$
2. tìm $c$ với $\left(\frac{c}{p}\right) = -1$, thử $c = 2, 3, 4, \dots$
3. đặt $a = c^{(p-1)/4} \bmod p$
4. đặt $x + yi$ là một ước chung lớn nhất của $p$ và $a + i$, theo @alg:sqs-gaussian-gcd
5. trả về $(|x|, |y|)$
:::

Theo tiêu chuẩn Euler, $a^2 = c^{(p-1)/2} \equiv -1 \pmod p$. Vậy $p \mid a^2 + 1 = (a + i)(a - i)$. Theo @thm:sqs-gaussian-primes, $p = \pi \bar\pi$ với $N(\pi) = p$, và $\pi$ chia hết $a + i$ hoặc $a - i$. Trong trường hợp thứ hai, $\bar\pi$ chia hết $a + i$. Trong cả hai trường hợp, ước chung lớn nhất $\gamma$ có một thừa số chuẩn $p$. Nhưng $p \nmid a + i$, vì $(a + i)/p$ có phần ảo $1/p$. Vậy $\gamma$ không là liên kết của $p$, và $N(\gamma) = p$. Với $p = 13$ và $a = 5$, một phép chia cho $13 = 3 (5 + i) + (-2 - 3i)$, và phép chia tiếp theo có số dư 0. Vậy $13 = 2^2 + 3^2$. Gói Go `squares` làm theo thuật toán này.

```go file=examples/T1/squares/squares.go region=gcd
    for w != (Gauss{}) {
        k := Quo(z, w)            // the lattice point nearest to z/w
        z, w = w, z.Sub(k.Mul(w)) // the remainder has norm at most N(w)/2
    }
    return z
```

::: check chk:sqs-gaussian
1. Tính $N(3 + 4i)$ và phân tích $3 + 4i$ ra các số nguyên tố Gauss.
2. Số nào trong các số 2, 3, 7 và 13 là số nguyên tố Gauss?
3. Chia có dư $7 + 5i$ cho $2 + i$, như trong @prop:sqs-gaussian-division.
:::
