---
title: Vì sao cần một phép biến đổi mới
source: content/P3-probability-theory/06-characteristic-functions/01-chf-why.md
source_hash: "4afa1f1e"
translator: agent
reviewed_by: ""
---

Hàm sinh mômen $M_X(t) = \mathbb{E}[e^{tX}]$ của P1 biến tổng của các biến độc lập thành tích, và các giới hạn của nó cho các luật giới hạn. Nhưng nó chỉ tồn tại với các phân phối có đuôi nhẹ. Với phân phối Cauchy, $e^{tx} / (1 + x^2) \to \infty$ khi $x \to \infty$ với $t > 0$, và khi $x \to -\infty$ với $t < 0$, nên $M_X(t) = \infty$ với mỗi $t \ne 0$. Phân phối lôga chuẩn có $M_X(t) = \infty$ với mỗi $t > 0$, và mọi phân phối có đuôi phải giảm như một lũy thừa của $x$ cũng vậy. Cách chữa là đặt $it$ vào chỗ của $t$. Hàm $e^{itx}$ có môđun $1$, nên kỳ vọng của nó tồn tại với mỗi phân phối.

## Các điểm trên đường tròn

::: example ex:chf-circle (Trung bình của các điểm trên đường tròn)
Rút $200$ giá trị $x_1, \ldots, x_{200}$ của phân phối mũ với kỳ vọng $1$, với hạt giống $2$. Với một $t$ cố định, mỗi giá trị cho điểm $e^{itx_j} = \cos t x_j + i \sin t x_j$ của đường tròn đơn vị trong mặt phẳng phức. Trung bình $\frac{1}{200} \sum_j e^{itx_j}$ của chúng là một điểm của đĩa đơn vị đóng, vì đĩa là lồi. Chương trình Go cho:

| $t$ | trung bình của $e^{itx_j}$ | môđun của nó | $1/(1 - it)$ |
| --- | --- | --- | --- |
| $0.5$ | $0.8041 + 0.4083i$ | $0.9018$ | $0.8 + 0.4i$ |
| $1$ | $0.4858 + 0.5458i$ | $0.7307$ | $0.5 + 0.5i$ |
| $3$ | $0.0245 + 0.2731i$ | $0.2742$ | $0.1 + 0.3i$ |

Với $t$ nhỏ, các điểm ở gần $1$, và trung bình ở gần đường tròn. Với $t$ lớn, các góc $t x_j$ trải khắp đường tròn, các điểm triệt tiêu lẫn nhau, và trung bình dịch về phía $0$. Cột cuối là kỳ vọng chính xác $\mathbb{E}[e^{itX}]$, được tính trong @prop:chf-table. Với $200$ giá trị, sai số vào khoảng $1/\sqrt{200} = 0.07$.
:::

@fig:chf-circle vẽ các điểm và trung bình của chúng với ba giá trị của $t$.

::: figure fig:chf-circle {fig=p3-chf-circle width=1.0 panels=3}
Các điểm $e^{itx_j}$ với $200$ giá trị mũ $x_j$ trên đường tròn đơn vị, cùng trung bình của chúng (chấm lớn) và giá trị chính xác $1/(1 - it)$ (vòng tròn). (a) $t = 0.5$. (b) $t = 1$. (c) $t = 3$. Các giá trị đến từ bộ sinh của numpy với hạt giống $2$.
:::

## Hàm mũ phức

Ta cần hàm mũ của một số phức. Với $z \in \mathbb{C}$, đặt
$$ e^z = \sum_{k=0}^{\infty} \frac{z^k}{k!} . $$ {#eq:chf-exp-series}
Chuỗi hội tụ tuyệt đối, vì $\sum_k \lvert z \rvert^k / k! = e^{\lvert z \rvert}$. Với $z$ thực, đây là hàm mũ của N1.

::: lemma lem:chf-complex-exp (Hàm mũ phức)
Với $z, w$ phức và $\theta$ thực:

1. $e^{z + w} = e^z e^w$;
2. $e^{i\theta} = \cos \theta + i \sin \theta$, $\overline{e^{i\theta}} = e^{-i\theta}$ và $\lvert e^{i\theta} \rvert = 1$;
3. $e^{x + iy} = e^x (\cos y + i \sin y)$ với $x, y$ thực, nên $\lvert e^z \rvert = e^{\operatorname{Re} z}$;
4. hàm $x \mapsto e^{zx}$ của biến thực $x$ có đạo hàm $z e^{zx}$.
:::

::: proof
1. Tích Cauchy của hai chuỗi hội tụ tuyệt đối là chuỗi của $\sum_{j + k = n} z^j w^k / (j! \, k!) = (z + w)^n / n!$, theo định lý nhị thức. Phép chứng minh @thm:cauchy-product vẫn đúng nguyên vẹn cho các chuỗi phức, và nó cho $e^z e^w = e^{z + w}$.
2. Tách chuỗi của $e^{i\theta}$ thành các số hạng chẵn và các số hạng lẻ. Vì $i^{2k} = (-1)^k$ và $i^{2k+1} = (-1)^k i$, các số hạng chẵn cho chuỗi côsin của @def:cos và các số hạng lẻ cho $i$ nhân với chuỗi sin của @def:sin. Liên hợp của chuỗi của $e^{i\theta}$ là chuỗi của $e^{-i\theta}$. Khi đó $\lvert e^{i\theta} \rvert^2 = e^{i\theta} \, \overline{e^{i\theta}} = e^{i\theta} e^{-i\theta} = e^0 = 1$ theo phần 1.
3. Đây là phần 1 và phần 2 với $z = x$ và $w = iy$.
4. Viết $z = a + ib$. Theo phần 3, $e^{zx} = e^{ax} \cos bx + i e^{ax} \sin bx$. Lấy đạo hàm phần thực và phần ảo bằng @thm:sin-cos-derivatives rồi gom các số hạng: đạo hàm là $(a + ib) e^{ax} (\cos bx + i \sin bx) = z e^{zx}$.
:::

::: lean lem:chf-complex-exp
:::

Phần 1 với $z = i\alpha$ và $w = i\beta$ nói rằng $e^{i(\alpha + \beta)} = e^{i\alpha} e^{i\beta}$. Phần thực và phần ảo của đẳng thức này là các công thức cộng của @prop:elem-addition. Phép nhân với $e^{i\theta}$ là phép quay mặt phẳng một góc $\theta$.

## Biến ngẫu nhiên phức

Một hàm phức là khả tích khi phần thực và phần ảo của nó khả tích, và tích phân của nó được lấy theo từng phần.

::: definition def:chf-complex-expectation (Biến ngẫu nhiên phức và kỳ vọng của nó)
Một **biến ngẫu nhiên phức** là một ánh xạ $Z = U + iV$ từ một không gian xác suất vào $\mathbb{C}$ có phần thực $U$ và phần ảo $V$ là các biến ngẫu nhiên. Nó khả tích nếu $\mathbb{E}\lvert Z \rvert < \infty$, và khi đó kỳ vọng của nó là
$$ \mathbb{E}[Z] = \mathbb{E}[U] + i \, \mathbb{E}[V] . $$
:::

::: lean def:chf-complex-expectation
:::

Vì $\max(\lvert U \rvert, \lvert V \rvert) \le \lvert Z \rvert \le \lvert U \rvert + \lvert V \rvert$, biến $Z$ khả tích khi và chỉ khi $U$ và $V$ khả tích. Kỳ vọng tuyến tính với các hệ số phức: $\mathbb{E}[cZ + W] = c \, \mathbb{E}[Z] + \mathbb{E}[W]$, như ta kiểm tra bằng cách viết ra phần thực và phần ảo của $cZ$. Ngoài ra $\mathbb{E}[\overline{Z}] = \overline{\mathbb{E}[Z]}$. Nếu $Z = g(X)$ với một biến ngẫu nhiên $X$ có phân phối $\mu$ và một hàm Borel $g : \mathbb{R} \to \mathbb{C}$, thì công thức đổi biến (@thm:pexp-change-variables), áp dụng cho phần thực và phần ảo, cho $\mathbb{E}[g(X)] = \int g \, d\mu$.

Bất đẳng thức tam giác cho các số phức chuyển sang kỳ vọng. Đây là cận giữ mọi hàm đặc trưng nằm trong đĩa đơn vị.

::: lemma lem:chf-modulus (Môđun của một kỳ vọng)
Nếu $Z$ là một biến ngẫu nhiên phức khả tích, thì $\lvert \mathbb{E}[Z] \rvert \le \mathbb{E}\lvert Z \rvert$.
:::

::: proof
Nếu $\mathbb{E}[Z] = 0$ thì không có gì phải chứng minh. Ngược lại, đặt $w = \overline{\mathbb{E}[Z]} / \lvert \mathbb{E}[Z] \rvert$, sao cho $\lvert w \rvert = 1$ và $w \, \mathbb{E}[Z] = \lvert \mathbb{E}[Z] \rvert$. Khi đó $\mathbb{E}[wZ] = \lvert \mathbb{E}[Z] \rvert$ là số thực, nên nó bằng phần thực của nó:
$$ \lvert \mathbb{E}[Z] \rvert = \mathbb{E}[\operatorname{Re}(wZ)] \le \mathbb{E}\lvert wZ \rvert = \mathbb{E}\lvert Z \rvert . $$
:::

::: lean lem:chf-modulus
:::

Trong @ex:chf-circle, trung bình của các điểm có môđun $1$ có môđun $0.2742$ tại $t = 3$. Dấu bằng trong @lem:chf-modulus chỉ xảy ra khi các điểm có cùng một hướng, hầu chắc chắn, và điều này xảy ra với mọi $t$ chỉ khi $X$ là hằng số.

::: check chk:chf-why
1. Cho $X$ nhận các giá trị $0$ và $1$, mỗi giá trị với xác suất $\frac12$. Tính $\mathbb{E}[e^{itX}]$ tại $t = \pi$ và tại $t = 2\pi$.
2. Cho $U$ có phân phối đều trên $[0, 2\pi]$ và $Z = e^{iU}$. Tính $\mathbb{E}[Z]$ và $\mathbb{E}\lvert Z \rvert$.
3. Vì sao $\mathbb{E}[e^{itX}]$ tồn tại với mỗi biến ngẫu nhiên $X$ và mỗi $t$ thực, trong khi $\mathbb{E}[e^{tX}]$ có thể không tồn tại?
:::
