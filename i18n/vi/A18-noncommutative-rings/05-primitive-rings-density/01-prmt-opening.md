---
title: "Toán tử có các giá trị cho trước"
source: content/A18-noncommutative-rings/05-primitive-rings-density/01-prmt-opening.md
source_hash: "06482fdf"
translator: agent
reviewed_by: ""
---

Ta tìm một toán tử vi phân có các giá trị cho trước trên $1, x, \dots, x^m$. Một hệ tam giác tìm ra nó, và định lý trù mật giải thích vì sao các toán tử như vậy tồn tại trong trường hợp tổng quát.

[[weyl-algebra|Đại số Weyl]] $A_1(\mathbb{Q})$ là vành các toán tử $\sum_i p_i(x) \partial^i$ trên $\mathbb{Q}[x]$, trong đó $\partial$ là phép lấy đạo hàm và $p_i(x)$ tác động bằng phép nhân (A6, @def:lmod-weyl-algebra). Câu hỏi của mục này như sau. Cho trước các đa thức $g_0, \dots, g_m$, có hay không một $a \in A_1(\mathbb{Q})$ với
$$ a(x^j) = g_j \qquad \text{với } j = 0, 1, \dots, m \, ? $$ {#eq:prmt-prescribed}

## Một và hai giá trị

Với $m = 0$, toán tử $a = g_0$ thỏa yêu cầu: phép nhân với $g_0$ đưa $1$ tới $g_0$. Với $m = 1$, ta thử $a = p_0 + p_1 \partial$. Khi đó $a(1) = p_0$ và $a(x) = p_0 x + p_1$. Vậy $p_0 = g_0$ và $p_1 = g_1 - x g_0$, và
$$ a = g_0 + (g_1 - x g_0) \partial $$
đưa $1$ tới $g_0$ và $x$ tới $g_1$. Chẳng hạn, $1 \mapsto 0$ và $x \mapsto x^2$ cho $a = x^2 \partial$.

## Số giá trị bất kỳ

Với $m$ tổng quát, ta thử $a = \sum_{i=0}^{m} p_i \partial^i$. Với $i \leq j$ ta có $\partial^i x^j = \frac{j!}{(j-i)!} x^{j-i}$, và với $i > j$ ta có $\partial^i x^j = 0$. Vậy
$$ a(x^j) = \sum_{i=0}^{j} \frac{j!}{(j-i)!} \, p_i \, x^{j-i} = j! \, p_j + \sum_{i<j} \frac{j!}{(j-i)!} \, p_i \, x^{j-i} . $$
Giá trị $a(x^j)$ chứa $p_j$ với hệ số $j! \neq 0$, và ngoài ra chỉ chứa $p_0, \dots, p_{j-1}$. Vậy hệ @eq:prmt-prescribed là hệ tam giác, và nó có đúng một nghiệm:
$$ p_j = \frac{1}{j!} \Bigl( g_j - \sum_{i<j} \frac{j!}{(j-i)!} \, p_i \, x^{j-i} \Bigr) , \qquad j = 0, 1, \dots, m . $$ {#eq:prmt-triangular}
Câu trả lời cho câu hỏi là có, với mọi danh sách. Cùng phép tính đó chỉ ra rằng một toán tử có cấp không quá $m$ được xác định bởi các giá trị của nó trên $1, \dots, x^m$. Đây là trường hợp $n = 1$ của @lem:weya-low-degree. Vậy @eq:prmt-triangular cho nghiệm duy nhất có cấp không quá $m$, và không nghiệm nào có cấp nhỏ hơn.

::: example ex:prmt-three-values (Ba giá trị cho trước)
Ta tìm $a$ với $1 \mapsto x$, $x \mapsto 1$ và $x^2 \mapsto 0$. Công thức @eq:prmt-triangular cho $p_0 = x$ và $p_1 = 1 - x \cdot x = 1 - x^2$. Với $j = 2$, nó cho
$$ p_2 = \tfrac12 \bigl( 0 - p_0 x^2 - 2 p_1 x \bigr) = \tfrac12 \bigl( -x^3 - 2x + 2x^3 \bigr) = \tfrac12 x^3 - x . $$
Vậy $a = x + (1 - x^2) \partial + (\tfrac12 x^3 - x) \partial^2$, chính là toán tử của @fig:prmt-opening. Thử lại: $a(x^2) = x^3 + (1 - x^2) 2x + (\tfrac12 x^3 - x) 2 = 0$.
:::

Hàm `Prescribe` trong `examples/A18/density` giải @eq:prmt-triangular bằng các phân số chính xác. Các phép kiểm tra kèm theo thử hàm này trên $100$ danh sách giá trị ngẫu nhiên, và thử toán tử của @ex:prmt-three-values.

## Các đầu vào khác

Các đầu vào $1, x, \dots, x^m$ có dạng đặc biệt. Cho $f_1, \dots, f_n$ là các đa thức bất kỳ và $g_1, \dots, g_n$ là các giá trị bất kỳ. Một toán tử là $\mathbb{Q}$-tuyến tính, nên một quan hệ tuyến tính giữa các $f_i$ buộc các $g_i$ phải thỏa cùng quan hệ đó. Vì vậy, ta đòi hỏi $f_1, \dots, f_n$ độc lập tuyến tính trên $\mathbb{Q}$. Với môđun này, hệ tam giác vẫn trả lời được. Gọi $M$ là bậc lớn nhất của các $f_i$. Ta mở rộng các $f_i$ thành một cơ sở của không gian các đa thức có bậc không quá $M$, rồi cho trước các giá trị trên cơ sở đó. Định lý trù mật của @sec:prmt-density cho cùng một kiểu trả lời với mọi môđun đơn trên mọi vành, khi không có sẵn hệ tam giác nào. Trong @sec:prmt-examples, ta áp dụng nó cho $\mathbb{Q}[x]$ và cho đại số tự do.

::: check chk:prmt-opening

1. Tìm toán tử có cấp không quá $1$ với $1 \mapsto 1$ và $x \mapsto 0$.
2. Vì sao không có toán tử $a$ nào với $a(1) = 1$ và $a(2) = 0$?
3. Tìm toán tử có cấp không quá $2$ với $1 \mapsto 0$, $x \mapsto 0$ và $x^2 \mapsto 1$.
:::
