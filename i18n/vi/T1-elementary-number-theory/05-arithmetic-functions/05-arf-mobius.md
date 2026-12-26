---
title: Nghịch đảo Möbius
source: content/T1-elementary-number-theory/05-arithmetic-functions/05-arf-mobius.md
source_hash: "1785e2d0"
translator: agent
reviewed_by: ""
---

Hàm hằng $\mathbf{1}$ có $\mathbf{1}(1) = 1$, nên nó có một nghịch đảo Dirichlet. Nghịch đảo đó là hàm Möbius. Chỉ một sự kiện này đảo ngược được mọi tổng trên các ước.

::: proposition prop:arf-mobius-sum (Tổng của mu trên các ước)
Với mọi $n \geq 1$,
$$
\sum_{d \mid n} \mu(d) = \begin{cases} 1 & \text{if } n = 1, \\ 0 & \text{if } n > 1. \end{cases}
$$
Nói cách khác, $\mu * \mathbf{1} = \varepsilon$.
:::

::: proof
Cả hai vế đều nhân tính, vế trái theo @thm:arf-multiplicative-sum. Tại một lũy thừa nguyên tố $p^a$ với $a \geq 1$, vế trái bằng $\mu(1) + \mu(p) = 1 - 1 = 0$, vì $\mu(p^j) = 0$ với $j \geq 2$. Giá trị này trùng với $\varepsilon(p^a) = 0$.
:::

::: lean prop:arf-mobius-sum
:::

Để thấy trực tiếp, cho $n > 1$ có $r \geq 1$ ước nguyên tố phân biệt. Các ước không có ước chính phương của $n$ là tích các tập con của các số nguyên tố này, và $\binom{r}{j}$ ước trong số đó có $j$ thừa số. Vậy tổng bằng $\sum_j (-1)^j \binom{r}{j} = (1 - 1)^r = 0$.

::: theorem thm:arf-mobius-inversion (Nghịch đảo Möbius)
Cho $f$ và $g$ là các hàm số học. Khi đó
$$
g(n) = \sum_{d \mid n} f(d) \ \text{ for all } n \quad \text{if and only if} \quad f(n) = \sum_{d \mid n} \mu(d) \, g(n/d) \ \text{ for all } n .
$$
:::

::: proof
Mệnh đề bên trái nói $g = f * \mathbf{1}$, và mệnh đề bên phải nói $f = g * \mu$. Nếu $g = f * \mathbf{1}$, thì $g * \mu = f * (\mathbf{1} * \mu) = f * \varepsilon = f$ theo @prop:arf-convolution-rules và @prop:arf-mobius-sum. Nếu $f = g * \mu$, thì $f * \mathbf{1} = g * (\mu * \mathbf{1}) = g$ theo cùng cách.
:::

::: lean thm:arf-mobius-inversion
:::

Sự tương đương này là **công thức nghịch đảo Möbius**. Möbius tìm ra nó năm 1832, trong một bài báo về phép nghịch đảo chuỗi [@mobius1832]. Mỗi khi một đại lượng $g(n)$ là tổng của một đại lượng đơn giản hơn $f(d)$ trên các ước $d$ của $n$, công thức này khôi phục được $f$. @fig:arf-mobius cho thấy các giá trị của $\mu$ mà nó dùng.

::: figure fig:arf-mobius {fig=t1-arf-mobius width=0.95}
Hàm Möbius với $n \leq 100$: một vạch xanh dương hướng lên khi $\mu(n) = 1$ (31 lần), một vạch xanh mòng két hướng xuống khi $\mu(n) = -1$ (30 lần), và một chấm xám khi $\mu(n) = 0$ (39 lần). Đường màu cam là tổng dồn $M(n) = \mu(1) + \dots + \mu(n)$, ở đây nó nằm giữa $-4$ và 2.
:::

Tổng dồn $M(x) = \sum_{n \leq x} \mu(n)$ là hàm Mertens. Trong hình, nó luôn nhỏ. Người ta biết rằng khẳng định $M(x)/x$ tiến tới 0 tương đương với định lý số nguyên tố, mà Chương 10 phát biểu.

::: proposition prop:arf-phi-mobius (Hàm phi bằng nghịch đảo)
Với mọi $n \geq 1$,
$$
\varphi(n) = \sum_{d \mid n} \mu(d) \, \frac{n}{d} = n \prod_{p \mid n} \Big( 1 - \frac{1}{p} \Big) .
$$
:::

::: proof
@thm:ord-sum-phi nói $\mathrm{id} = \varphi * \mathbf{1}$, nên $\varphi = \mathrm{id} * \mu$ theo @thm:arf-mobius-inversion. Đây là tổng ở trên. Chỉ các ước không có ước chính phương được tính, và đó là tích các tập con của các số nguyên tố của $n$. Vậy tổng bằng $n$ nhân với khai triển của tích $\prod_{p \mid n} (1 - 1/p)$.
:::

::: lean prop:arf-phi-mobius
:::

::: example ex:arf-mangoldt-inversion (Hàm von Mangoldt bằng nghịch đảo)
Cho $n = p_1^{a_1} \cdots p_r^{a_r}$. Các ước $d$ với $\Lambda(d) \neq 0$ là các lũy thừa $p_i^j$ với $1 \leq j \leq a_i$, và mỗi lũy thừa đóng góp $\log p_i$. Vậy
$$
\sum_{d \mid n} \Lambda(d) = \sum_{i=1}^{r} a_i \log p_i = \log n .
$$
Theo nghịch đảo, $\Lambda(n) = \sum_{d \mid n} \mu(d) \log(n/d) = -\sum_{d \mid n} \mu(d) \log d$, trong đó bước cuối dùng $\sum_{d \mid n} \mu(d) \log n = 0$ với $n > 1$. Chương 10 bắt đầu từ đồng nhất thức này.
:::

## Vòng cổ và đa thức bất khả quy

F1 đã chứng minh định lý Fermat nhỏ bằng cách đếm các chuỗi hạt (@fig:necklaces). Nghịch đảo Möbius hoàn tất phép đếm đó với mọi độ dài. Cố định $a$ màu. Một chuỗi $s = (c_0, \dots, c_{n-1})$ là nguyên thủy nếu mọi phép xoay trong $n$ phép xoay của nó cho các chuỗi khác nhau.

::: proposition prop:arf-irreducible-count (Chuỗi nguyên thủy và vòng cổ)
Gọi $P_a(n)$ là số các chuỗi nguyên thủy độ dài $n$ với $a$ màu. Khi đó
$$
\sum_{d \mid n} P_a(d) = a^n, \qquad P_a(n) = \sum_{d \mid n} \mu(d) \, a^{n/d} ,
$$
và $n$ chia hết $P_a(n)$. Thương $P_a(n)/n$ là số các vòng cổ nguyên thủy, tức là các lớp chuỗi nguyên thủy theo phép xoay.
:::

::: proof
Cho $s$ là một chuỗi độ dài $n$. Gọi $k$ là một chu kỳ của $s$ nếu phép xoay $k$ vị trí giữ nguyên $s$, với $0 < k \leq n$. Tổng của hai chu kỳ, rút gọn modulo $n$, lại là một chu kỳ, hoặc bằng 0. Gọi $d$ là chu kỳ nhỏ nhất. Chia một chu kỳ bất kỳ $k$ cho $d$ để lại một số dư lại là một chu kỳ hoặc bằng 0, và số dư này nhỏ hơn $d$, nên nó bằng 0. Vậy các chu kỳ là các bội của $d$, và $d \mid n$ vì $n$ là một chu kỳ.

Vậy $s$ là khối $(c_0, \dots, c_{d-1})$ lặp lại $n/d$ lần, và khối này là một chuỗi nguyên thủy độ dài $d$. Ngược lại, mỗi khối nguyên thủy độ dài $d \mid n$, khi lặp lại, cho một chuỗi có chu kỳ nhỏ nhất $d$. Xếp tất cả $a^n$ chuỗi theo chu kỳ nhỏ nhất của chúng cho công thức thứ nhất, và @thm:arf-mobius-inversion cho công thức thứ hai. Các phép xoay của một chuỗi nguyên thủy đều nguyên thủy và khác nhau, nên các chuỗi nguyên thủy chia thành các lớp có đúng $n$ phần tử.
:::

Với $n = p$ nguyên tố, công thức cho $P_a(p) = a^p - a$, và $p \mid a^p - a$ lại là định lý Fermat nhỏ. Với $a = 2$ và $n = 1, \dots, 8$, số các vòng cổ nguyên thủy là $2, 1, 2, 3, 6, 9, 18, 30$. Chẳng hạn $n = 4$ cho $(16 - 4)/4 = 3$: các lớp của $0001$, $0011$ và $0111$.

Cùng các số này đếm các đa thức. Gọi $N_p(n)$ là số các đa thức bất khả quy monic bậc $n$ modulo một số nguyên tố $p$. Một định lý về trường hữu hạn, được chứng minh trong A5, nói rằng $x^{p^n} - x$ là tích của mọi đa thức bất khả quy monic modulo $p$ có bậc chia hết $n$. So sánh bậc cho $\sum_{d \mid n} d \, N_p(d) = p^n$, và nghịch đảo Möbius cho
$$
N_p(n) = \frac{1}{n} \sum_{d \mid n} \mu(d) \, p^{n/d} = \frac{P_p(n)}{n} .
$$
Vậy số các đa thức bất khả quy bậc $n$ modulo $p$ bằng số các vòng cổ nguyên thủy độ dài $n$ với $p$ màu. Modulo 2, có 3 đa thức bậc 4: $x^4 + x + 1$, $x^4 + x^3 + 1$ và $x^4 + x^3 + x^2 + x + 1$. Các phép kiểm thử của gói `arith` liệt kê mọi đa thức monic bậc nhỏ modulo 2, 3 và 5, loại bỏ các tích, và so sánh số đếm với công thức.

## Một dạng tích

Nghịch đảo Möbius có một phiên bản nhân. Nếu $F$ và $G$ nhận giá trị dương, thì $G(n) = \prod_{d \mid n} F(d)$ với mọi $n$ khi và chỉ khi $F(n) = \prod_{d \mid n} G(n/d)^{\mu(d)}$ với mọi $n$. Lấy lôgarit và áp dụng @thm:arf-mobius-inversion cho $\log F$ và $\log G$. Chương 10 nghiên cứu các đa thức chia đường tròn $\Phi_n(x)$, định nghĩa bởi $x^n - 1 = \prod_{d \mid n} \Phi_d(x)$. Dạng tích cho
$$
\Phi_n(x) = \prod_{d \mid n} \big( x^{n/d} - 1 \big)^{\mu(d)}, \qquad \text{so} \quad \Phi_6(x) = \frac{(x^6 - 1)(x - 1)}{(x^3 - 1)(x^2 - 1)} = x^2 - x + 1 .
$$

::: check chk:arf-mobius
1. Hãy tính $\sum_{d \mid 60} \mu(d)$ và $\sum_{d \mid 60} \mu(d) \, 60/d$.
2. Hãy dùng @prop:arf-irreducible-count để đếm các vòng cổ nguyên thủy độ dài 6 với 2 màu, và liệt kê chúng.
3. Hãy đếm các đa thức bất khả quy monic bậc 2 modulo 5 và bậc 3 modulo 3.
:::
