---
title: "Nhân dương"
source: content/N24-integral-equations/03-hilbert-schmidt-kernels/09-hske-jentzsch.md
source_hash: "4876d40f"
translator: agent
reviewed_by: ""
---

Với một ma trận có các phần tử dương, định lý Perron cho một trị riêng dương lớn hơn môđun của mọi trị riêng khác, cùng với một vectơ riêng dương (@thm:man-perron-frobenius). Năm 1912, Robert Jentzsch đã chỉ ra rằng điều này đúng cho các nhân.

Trong mục này, $X$ là một không gian metric compact khác rỗng với một độ đo Borel hữu hạn $\sigma$, và mỗi tập mở khác rỗng có độ đo $\sigma$ dương. Ta viết $\int f$ thay cho $\int_X f \, d\sigma$. Trường hợp thường gặp là $X = [a, b]$, với $\sigma$ là độ dài. Nhân $k \colon X \times X \to \mathbb{R}$ liên tục, và $(K f)(x) = \int_X k(x, y) f(y) \, d\sigma(y)$ tác động trên không gian $C(X)$ các hàm phức liên tục với chuẩn max. Toán tử này compact theo định lý Arzelà và Ascoli, vì $|(Kf)(x) - (Kf)(x')| \le \sigma(X) \lVert f \rVert \max_y |k(x, y) - k(x', y)|$. Toán tử $K^{\mathsf T}$ có nhân chuyển vị $k(y, x)$. @sec:fdet-alternative trình bày phương trình loại hai trong gần như cùng khung này, kể cả cho các nhân có kỳ dị yếu. Ta chỉ cần một điều: theo định lý Fubini,
$$ \int (K f) \, h = \int f \, (K^{\mathsf T} h) \qquad (f, h \in C(X)) . $$ {#eq:hske-transposed}
Trong công thức này không có liên hợp phức.

::: theorem thm:hske-jentzsch (Định lý Jentzsch) {lean="none: thư viện không có toán tử tích phân trên C(X) với nhân dương"}
Cho $X$ và $\sigma$ như trên, và cho $k(x, y) > 0$ với mọi $x, y \in X$. Có một số $\rho > 0$ và các hàm $u, v \in C(X)$ với $u > 0$, $v > 0$, $K u = \rho u$ và $K^{\mathsf T} v = \rho v$. Hơn nữa:

1. Trị riêng $\rho$ của $K$ là đơn theo nghĩa đại số: $\ker (\rho - K)^m$ do $u$ sinh ra với mỗi $m \ge 1$.
2. Mọi trị riêng khác $\mu \in \mathbb{C}$ của $K$ có $|\mu| < \rho$.
3. Nếu $K w = \mu w$ với $w \in C(X)$, $w \ge 0$ và $w \ne 0$, thì $\mu = \rho$ và $w$ là một bội của $u$.
:::

::: proof
Ý tưởng: định lý điểm bất động Schauder cho $u$ và $v$. Sau đó hàm $v$ đóng vai trò một trọng số: ta nhân các bất đẳng thức với $v$, lấy tích phân và dùng @eq:hske-transposed.

Vì $k$ liên tục trên một không gian compact, có các số $0 < m \le M$ với $m \le k \le M$. Ngoài ra, $0 < \sigma(X) < \infty$.

*Bước 1: sự tồn tại.* Đặt $R = \frac{M}{m \, \sigma(X)}$, và đặt
$$ D = \Big\{ u \in C(X) : u \text{ là hàm thực}, \ 0 \le u \le R , \ \int u = 1 \Big\} . $$
Đây là một tập con đóng, bị chặn và lồi của $C(X)$. Tập này chứa hằng số $\frac{1}{\sigma(X)} \le R$. Với $u \in D$ và mỗi $x$, ta có $m \le (K u)(x) \le M$, vì $\int u = 1$. Vậy $\int K u \ge m \, \sigma(X) > 0$, và
$$ \Phi(u) = \frac{K u}{\int K u} $$
liên tục trên $D$, với $0 \le \Phi(u) \le \frac{M}{m \, \sigma(X)} = R$ và $\int \Phi(u) = 1$. Vậy $\Phi$ là một ánh xạ từ $D$ vào $D$. Với $x, x' \in X$,
$$ |\Phi(u)(x) - \Phi(u)(x')| \le \frac{1}{m \, \sigma(X)} \max_y |k(x, y) - k(x', y)| . $$
Vế phải không phụ thuộc vào $u$, và tiến tới 0 khi $d(x, x') \to 0$, vì $k$ liên tục đều. Vậy $\Phi(D)$ bị chặn và đồng liên tục, và theo @thm:asc-arzela-ascoli, tập này compact tương đối. Theo phần 2 của @thm:fred-schauder-fixed-point, có một $u \in D$ với $\Phi(u) = u$. Điều này có nghĩa là $K u = \rho u$ với $\rho = \int K u > 0$, và $u = \frac1\rho K u \ge \frac{m}{\rho} > 0$.

Nhân $k(y, x)$ thỏa mãn cùng các giả thiết ấy. Vậy có $v > 0$ và $\rho' > 0$ với $K^{\mathsf T} v = \rho' v$. Theo @eq:hske-transposed, $\rho \int u v = \int (K u) v = \int u (K^{\mathsf T} v) = \rho' \int u v$, và $\int uv > 0$. Vậy $\rho' = \rho$.

*Bước 2: trị riêng $\rho$ là đơn.* Cho $K w = \rho w$. Nhân là thực, nên phần thực và phần ảo của $w$ cũng là nghiệm, và ta có thể giả sử rằng $w$ là hàm thực. Đặt $t = \min_X \frac{w}{u}$ và $z = w - t u$. Khi đó $z \ge 0$, $K z = \rho z$, và $z(x_0) = 0$ tại một điểm $x_0$ nào đó. Nếu $z$ khác 0, thì $z > 0$ trên một tập mở khác rỗng. Tập này có độ đo dương, nên $\rho z(x_0) = \int k(x_0, y) z(y) \, d\sigma(y) > 0$, mâu thuẫn. Vậy $w = t u$.

Bây giờ cho $(\rho - K)^2 w = 0$. Khi đó $(\rho - K) w = c u$ với một $c \in \mathbb{C}$ nào đó. Ta nhân với $v$ và lấy tích phân:
$$ c \int u v = \rho \int w v - \int (K w) v = \rho \int w v - \int w (K^{\mathsf T} v) = 0 . $$
Vậy $c = 0$, và $\ker (\rho - K)^2 = \ker (\rho - K)$. Khi đó mọi $\ker (\rho - K)^m$ đều bằng không gian này.

*Bước 3: các trị riêng khác.* Cho $K w = \mu w$ với $w \in C(X)$, $w \ne 0$ và $\mu \in \mathbb{C}$. Khi đó
$$ |\mu| \, |w(x)| = \Big| \int k(x, y) w(y) \, d\sigma(y) \Big| \le \int k(x, y) |w(y)| \, d\sigma(y) = (K |w|)(x) . $$ {#eq:hske-modulus}
Ta nhân với $v(x)$ và lấy tích phân. Ta được $|\mu| \int |w| v \le \int |w| (K^{\mathsf T} v) = \rho \int |w| v$, nên $|\mu| \le \rho$.

Giả sử $|\mu| = \rho$. Khi đó hàm liên tục $(K |w| - \rho |w|) v \ge 0$ có tích phân bằng 0. Vì $\sigma$ dương trên các tập mở, $K |w| = \rho |w|$. Theo bước 2, $|w| = c u$ với $c > 0$. Bây giờ cố định một điểm $x$. Trong @eq:hske-modulus, ta có dấu bằng tại $x$: môđun của tích phân của $k(x, \cdot) w$ bằng tích phân của môđun của hàm này. Vậy có một số $\zeta$ với $|\zeta| = 1$ và $k(x, y) w(y) = \zeta k(x, y) |w(y)|$ với hầu khắp $y$. Do đó $w = \zeta |w| = \zeta c u$ hầu khắp nơi. Cả hai vế đều liên tục và $\sigma$ dương trên các tập mở, nên đẳng thức này đúng khắp nơi. Khi đó $K w = \rho w$, và $\mu = \rho$.

*Bước 4: các hàm riêng dương.* Cho $K w = \mu w$ với $w \ge 0$ và $w \ne 0$. Khi đó $\mu \int w v = \int w (K^{\mathsf T} v) = \rho \int w v$ và $\int w v > 0$. Vậy $\mu = \rho$, và bước 2 cho $w = tu$.
:::

Đây là **định lý Jentzsch**. Nếu $X$ là một tập hữu hạn và $\sigma$ đếm số điểm của nó, thì $K$ là một ma trận với các phần tử dương, và định lý này là định lý Perron. Định lý cũng đúng khi xem $K$ là một toán tử trên $L^2(X)$. Nếu $w \in L^2(X)$ và $K w = \mu w$ với $\mu \ne 0$, thì $w = \frac1\mu K w$ hầu khắp nơi bằng một hàm liên tục. Cũng lập luận ấy, dùng $m$ lần, áp dụng cho $\ker(\mu - K)^m$. Vậy các trị riêng khác 0 và bội của chúng là như nhau trong cả hai không gian. Với $X = [a, b]$ và $\sigma$ là độ dài, ta có thể phát biểu điều này bằng định thức Fredholm $D$. Theo @thm:fdet-multiplicity, phần 1 có nghĩa là $\lambda = \frac1\rho$ là một không điểm đơn của $D$. Theo @thm:fdet-zeros, phần 2 có nghĩa là mọi không điểm khác có môđun lớn hơn.

::: pitfall pit:hske-nonnegative (Nhân có chỗ bằng 0)
Không thể thay giả thiết $k > 0$ bằng $k \ge 0$. Nhân $(x - y)_+$ trên $[0, 1]^2$ liên tục và không âm, nhưng toán tử $V^2$ của nó không có trị riêng nào cả. Nếu một lũy thừa nào đó của $K$ có nhân dương, thì định lý vẫn đúng (@exr:hske-power).
:::

## Phép lặp

Định lý nói rằng $\rho$ tồn tại. Kết quả tiếp theo tìm ra số này, với một cận trên và một cận dưới trong mỗi bước.

::: proposition prop:hske-iteration (Các cận và phép lặp) {lean="none: thư viện không có toán tử tích phân trên C(X) với nhân dương"}
Cho $k > 0$, và cho $\rho$, $u$ và $v$ như trong @thm:hske-jentzsch. Cho $f \in C(X)$ với $f > 0$, và đặt $f_n = K^n f$.

1. Các số $m_n = \min_X \frac{K f_n}{f_n}$ và $M_n = \max_X \frac{K f_n}{f_n}$ thỏa mãn $m_n \le m_{n+1} \le \rho \le M_{n+1} \le M_n$ với mọi $n \ge 0$.
2. Có các số $C$ và $q < 1$ với
$$ \Big\lVert \frac{f_n}{\rho^n} - \frac{\int f v}{\int u v} \, u \Big\rVert \le C q^n \qquad (n \ge 0) . $$
Vậy $m_n \to \rho$ và $M_n \to \rho$.
:::

::: proof
*Phần 1.* Ta có $m_n f_n \le K f_n \le M_n f_n$. Nhân với $v$ và lấy tích phân. Vì $\int (K f_n) v = \rho \int f_n v$ và $\int f_n v > 0$, ta được $m_n \le \rho \le M_n$. Toán tử $K$ giữ nguyên chiều của các bất đẳng thức, vì $k > 0$. Vậy $m_n f_{n+1} \le K f_{n+1} \le M_n f_{n+1}$, và do đó $m_n \le m_{n+1}$ và $M_{n+1} \le M_n$.

*Phần 2.* Đặt $c = \int f v / \int u v$ và $z = f - c u$. Khi đó $z$ thuộc không gian con đóng $Z = \{ h \in C(X) : \int h v = 0 \}$. Nếu $Z = \{0\}$, thì $f_n = c \rho^n u$, và không còn gì phải chứng minh. Bây giờ cho $Z \ne \{0\}$. Với $h \in Z$, ta có $\int (K h) v = \rho \int h v = 0$, nên $K$ biến $Z$ vào $Z$. Thu hẹp $K|_Z$ là compact. Thu hẹp này không có trị riêng $\rho$, vì $u \notin Z$. Vậy theo @thm:hske-jentzsch, mọi trị riêng của nó có môđun nhỏ hơn $\rho$. Theo @thm:fred-spectrum, phổ của nó gồm các trị riêng này và có thể thêm 0, và các trị riêng chỉ có thể tụ tại 0. Vậy bán kính phổ $r$ của $K|_Z$ nhỏ hơn $\rho$. Lấy $q$ với $\frac{r}{\rho} < q < 1$. Theo @thm:sptr-gelfand, $\lVert (K|_Z)^n \rVert \le (q \rho)^n$ với mọi $n$ đủ lớn, và do đó $\lVert K^n z \rVert \le C (q \rho)^n$ với mọi $n$ và một $C$ nào đó. Cuối cùng, $f_n = c \rho^n u + K^n z$. Vì $c u$ có giá trị nhỏ nhất dương, $\frac{K f_n}{f_n} = \rho \cdot \frac{f_{n+1} / \rho^{n+1}}{f_n / \rho^n}$ hội tụ đều tới $\rho$.
:::

::: algorithm alg:hske-iteration (Trị riêng lớn nhất của một nhân dương)
**Đầu vào:** một nhân liên tục $k > 0$, một công thức cầu phương với các nút $x_i$ và các trọng số $w_i > 0$, và số bước.

**Đầu ra:** một cận dưới và một cận trên của trị riêng lớn nhất của ma trận $(k(x_i, x_j) w_j)$, và một hàm riêng dương gần đúng có giá trị lớn nhất bằng 1.

1. Đặt $u = 1$.
2. Trong mỗi bước, tính $v_i = \sum_j w_j k(x_i, x_j) u_j$. Hai cận là số nhỏ nhất và số lớn nhất trong các thương $\frac{v_i}{u_i}$. Sau đó thay $u$ bằng $\frac{v}{\max v}$.
:::

```go file=examples/N24/schmidt/schmidt.go region=positive
for range steps {
    v := make([]float64, len(u))
    lo, hi = math.Inf(1), 0
    top := 0.0
    for i, x := range r.X {
        for j, y := range r.X {
            v[i] += r.W[j] * k(x, y) * u[j]
        }
        lo, hi = min(lo, v[i]/u[i]), max(hi, v[i]/u[i])
        top = max(top, v[i])
    }
    for i := range v {
        u[i] = v[i] / top
    }
}
```

Các cận là chính xác đối với ma trận, nếu không kể sai số làm tròn. Chúng không tính đến sai số của công thức cầu phương.

::: example ex:hske-iteration (Nhân $e^{xy}$)
Với $k = e^{xy}$ trên $[0, 1]$ và $f = 1$, ta có $(K 1)(x) = \int_0^1 e^{xy} \, dy = \frac{e^x - 1}{x}$. Hàm này tăng từ 1 đến $e - 1$. Vậy bước đầu tiên cho $1 \le \rho \le 1.7183$ mà không cần chương trình. Một công thức Gauss với 30 nút cho

| bước | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| cận dưới | 1.000777 | 1.317994 | 1.350219 | 1.352810 | 1.353013 | 1.3530288 |
| cận trên | 1.716729 | 1.376849 | 1.354867 | 1.353174 | 1.353041 | 1.3530310 |

Trong bước đầu tiên, hai cận sát nhau hơn một chút so với 1 và $1.7183$, vì các nút không chạm tới các đầu của đoạn. Giới hạn là $1.3530302$, giá trị kỳ dị thứ nhất trong @ex:hske-exp-rank. Khoảng cách giữa hai cận giảm khoảng 13 lần trong mỗi bước, vì $\frac{s_2}{s_1} = 0.0783$. @fig:hske-jentzsch vẽ bước đầu tiên từ hàm xuất phát này và từ một hàm xuất phát thứ hai, cùng với giới hạn $u$.
:::

::: figure fig:hske-jentzsch {fig=n24-hske-jentzsch width=0.72}
Phép lặp với nhân $e^{xy}$ từ hai hàm $1$ và $e^{-4x}$. Các đường cong nét đứt là các hàm sau một bước. Đường cong nét đậm là hàm riêng dương $u$. Mọi hàm đều được chia cho giá trị lớn nhất của nó.
:::

Định lý Jentzsch cũng trả lời một câu hỏi về phương trình loại hai. Theo phần 2, bán kính phổ của $K$ là $\rho$. Vậy với $0 \le \lambda < \frac1\rho$, nghiệm của $u - \lambda K u = g$ là chuỗi Neumann $\sum \lambda^n K^n g$. Nếu $g \ge 0$, thì mọi số hạng của chuỗi không âm, và $u \ge g$.

::: check chk:hske-jentzsch
1. Một nhân thỏa mãn $1 \le k(x, y) \le 2$ trên $[0, 1]^2$. Hãy cho một cận dưới và một cận trên của $\rho$.
2. Cho $k > 0$ trên $[0, 1]^2$ là một nhân đối xứng. Chỉ ra rằng mọi hàm riêng ứng với một trị riêng $\mu \ne \rho$ đều đổi dấu.
3. Trong bước 3 của chứng minh của @thm:hske-jentzsch, ta dùng việc $\sigma$ dương trên các tập mở ở chỗ nào?
:::
