---
title: Tích chập Dirichlet
source: content/T1-elementary-number-theory/05-arithmetic-functions/04-arf-convolution.md
source_hash: "6445058a"
translator: agent
reviewed_by: ""
---

Các tổng trên các ước của @sec:arf-multiplicative có chung một dạng. Mỗi tổng ghép một ước $d$ của $n$ với ước bù $n/d$. Mục này biến dạng đó thành một phép nhân các hàm.

::: definition def:arf-convolution (Tích chập Dirichlet)
Tích chập Dirichlet của hai hàm số học $f$ và $g$ là hàm số học
$$
(f * g)(n) = \sum_{d \mid n} f(d) \, g(n/d) = \sum_{de = n} f(d) \, g(e) ,
$$
trong đó tổng thứ hai chạy qua các cặp số nguyên dương $(d, e)$ với $de = n$.
:::

::: lean def:arf-convolution
:::

Tích $f * g$ này là **tích chập Dirichlet**, hay tích Dirichlet, của $f$ và $g$. Các cặp $(d, e)$ với $de = n$ là các điểm nguyên trên hypebol $xy = n$ trong góc phần tư thứ nhất, như trong @fig:arf-convolution. Có $\tau(n)$ điểm như vậy.

::: figure fig:arf-convolution {fig=t1-arf-convolution width=0.5}
Sáu cặp $(d, e)$ với $de = 12$ trên hypebol $xy = 12$. Giá trị $(f * g)(12)$ cộng $f(d) g(e)$ trên các điểm này.
:::

::: example ex:arf-convolution-examples (Các hàm cũ dưới dạng tích)
Với $f * \mathbf{1}(n) = \sum_{d \mid n} f(d)$, các hàm của @sec:arf-functions trở thành các tích:
$$
\tau = \mathbf{1} * \mathbf{1}, \qquad \sigma = \mathrm{id} * \mathbf{1}, \qquad \sigma_k = \mathrm{id}_k * \mathbf{1}, \qquad \mathrm{id} = \varphi * \mathbf{1} .
$$
Ở đây $\mathrm{id}_k(n) = n^k$, và đồng nhất thức cuối cùng là @thm:ord-sum-phi. Ngoài ra, $f * \varepsilon = f$ với mọi $f$, vì chỉ có cặp $(n, 1)$ có $\varepsilon(e) \neq 0$.
:::

::: proposition prop:arf-convolution-rules (Các quy tắc của phép nhân)
Với các hàm số học $f$, $g$ và $h$:

1. $f * g = g * f$;
2. $(f * g) * h = f * (g * h)$;
3. $f * \varepsilon = f$;
4. $f * (g + h) = f * g + f * h$.
:::

::: proof
Tổng thứ nhất của @def:arf-convolution đối xứng theo hai thành phần của cặp $(d, e)$, và điều này cho phần 1. Với phần 2, cả hai vế tại $n$ đều bằng
$$
\sum_{abc = n} f(a) \, g(b) \, h(c) ,
$$
tổng trên các bộ ba số nguyên dương có tích bằng $n$. Ở vế trái, nhóm các bộ ba theo $d = ab$; ở vế phải, nhóm chúng theo $e = bc$. Phần 3 nằm trong @ex:arf-convolution-examples, và phần 4 suy ra từ luật phân phối trong mỗi số hạng.
:::

::: lean prop:arf-convolution-rules
:::

Vậy các hàm số học với $+$ và $*$ tạo thành một vành giao hoán với phần tử đơn vị $\varepsilon$. Câu hỏi tiếp theo là những hàm nào có nghịch đảo trong vành này.

::: theorem thm:arf-convolution-group (Nghịch đảo Dirichlet)
Một hàm số học $f$ có nghịch đảo Dirichlet, tức là một hàm $g$ với $f * g = \varepsilon$, khi và chỉ khi $f(1) \neq 0$. Nghịch đảo là duy nhất, và nó được cho bởi $g(1) = 1/f(1)$ và, với $n > 1$,
$$
g(n) = -\frac{1}{f(1)} \sum_{d \mid n, \, d > 1} f(d) \, g(n/d) .
$$
:::

::: proof
Nếu $f * g = \varepsilon$, thì $f(1) g(1) = \varepsilon(1) = 1$, nên $f(1) \neq 0$. Ngược lại, cho $f(1) \neq 0$. Phương trình $(f * g)(n) = \varepsilon(n)$ có dạng
$$
f(1) \, g(n) + \sum_{d \mid n, \, d > 1} f(d) \, g(n/d) = \varepsilon(n) .
$$
Với $n = 1$, nó cho $g(1) = 1/f(1)$. Với $n > 1$, tổng chỉ dùng $g$ tại các số $n/d < n$, nên công thức của định lý lần lượt xác định $g(n)$ với $n = 2, 3, \dots$, và đó là cách chọn duy nhất. Do đó $g$ tồn tại và duy nhất.
:::

::: lean thm:arf-convolution-group
:::

Ta viết $f^{-1}$ cho nghịch đảo. Cùng với @prop:arf-convolution-rules, định lý nói rằng các hàm với $f(1) \neq 0$ tạo thành một nhóm abel với phép $*$. Các hàm với $f(1) = 1$ tạo thành một nhóm con, và các hàm nhân tính cũng vậy.

::: proposition prop:arf-convolution-multiplicative (Tích của các hàm nhân tính)
Nếu $f$ và $g$ nhân tính, thì $f * g$ và $f^{-1}$ nhân tính.
:::

::: proof
Đặt $h = f * g$. Khi đó $h(1) = 1$. Cho $\gcd(m, n) = 1$. Theo @lem:arf-divisor-split, các ước $d$ của $mn$ là các tích $d_1 d_2$ với $d_1 \mid m$ và $d_2 \mid n$, mỗi tích một lần, và khi đó $mn/d = (m/d_1)(n/d_2)$ cũng là một tích của các thừa số nguyên tố cùng nhau. Vậy
$$
h(mn) = \sum_{d_1 \mid m} \sum_{d_2 \mid n} f(d_1) f(d_2) \, g(m/d_1) \, g(n/d_2) = h(m) \, h(n) .
$$
Với nghịch đảo, gọi $k$ là hàm nhân tính với $k(p^a) = f^{-1}(p^a)$ tại mỗi lũy thừa nguyên tố. Khi đó $f * k$ nhân tính theo phần đầu. Tại một lũy thừa nguyên tố, giá trị của nó chỉ dùng $f$ và $k$ tại các lũy thừa của cùng số nguyên tố đó, nơi $k$ trùng với $f^{-1}$. Vậy $f * k$ trùng với $\varepsilon$ tại mọi lũy thừa nguyên tố. Cả hai đều nhân tính, nên $f * k = \varepsilon$, và $k = f^{-1}$ theo tính duy nhất.
:::

::: lean prop:arf-convolution-multiplicative
:::

Mệnh đề này chứa @thm:arf-multiplicative-sum, trường hợp $g = \mathbf{1}$. Nó cũng cho một cách kiểm tra nhanh các đồng nhất thức: hai hàm nhân tính bằng nhau ngay khi chúng trùng nhau tại các lũy thừa nguyên tố.

## Tính tích và nghịch đảo

Để lập bảng $f * g$ trên $1, \dots, N$, duyệt qua các cặp $(d, e)$ với $de \leq N$ và cộng $f(d) g(e)$ vào ô $de$. Nghịch đảo đi theo chứng minh của @thm:arf-convolution-group: lần lượt tính $g(1), g(2), \dots$, và cộng mỗi giá trị mới vào các tổng cần nó.

::: algorithm alg:arf-convolution (Tích Dirichlet và nghịch đảo)
1. cho $f$ và $g$ trên $1, \dots, N$; đặt $h(m) = 0$ với mọi $m$
2. với $d = 1, \dots, N$ và với $e = 1, \dots, \lfloor N/d \rfloor$
3. | cộng $f(d) \, g(e)$ vào $h(de)$
4. trả về $h = f * g$
5. với nghịch đảo: đặt $s(m) = 0$ với mọi $m$ và $g(1) = 1/f(1)$
6. với $e = 1, \dots, N$
7. | nếu $e > 1$, đặt $g(e) = -s(e)/f(1)$
8. | với $d = 2, \dots, \lfloor N/e \rfloor$, cộng $f(d) \, g(e)$ vào $s(de)$
:::

Khi bước 7 chạy, $s(e)$ đã chứa $\sum f(d) g(e/d)$ trên các ước $d > 1$ của $e$, vì mỗi $g(e/d)$ với $e/d < e$ đã được tính trước đó. Số các cặp $(d, e)$ với $de \leq N$ là $\sum_{d \leq N} \lfloor N/d \rfloor$, khoảng $N \log N$ theo @sec:arf-averages. Gói `arith` cài đặt cả hai phần, và các phép kiểm thử của nó kiểm tra $\mu * \mathbf{1} = \varepsilon$, $\varphi * \mathbf{1} = \mathrm{id}$ và $\mathrm{id} * \mathbf{1} = \sigma$ đến $10^5$.

```go file=examples/T1/arith/conv.go region=conv
    for d := 1; d <= n; d++ {
        for e := 1; d*e <= n; e++ {
            h[d*e] += f[d] * g[e]
        }
    }
```

::: check chk:arf-convolution
1. Hãy tính $(\mathrm{id} * \mathrm{id})(12)$, và chứng minh rằng $\mathrm{id} * \mathrm{id} = \mathrm{id} \cdot \tau$, tích theo từng điểm.
2. Hãy tìm nghịch đảo Dirichlet của $\mathbf{1}$ tại $n = 1, \dots, 6$ bằng công thức của @thm:arf-convolution-group.
3. Hãy chứng minh rằng $f * g$ không nhất thiết nhân tính khi chỉ có $f$ nhân tính.
:::
