---
title: "Đếm số bước"
source: content/F5-computability/14-time/01-pnp-time.md
source_hash: "5a4b202c"
translator: agent
reviewed_by: ""
---

Thời gian của một lần chạy là số bước của nó (@def:turm-configuration), được đo như một hàm theo độ dài của đầu vào.

::: definition def:pnp-time (Thời gian)
1. Cho $M$ là một máy Turing, có một băng hoặc nhiều băng (@def:turm-machine, @def:turm-multitape), dừng trên mọi từ trên bảng chữ cái vào $\Sigma$ của nó. Thời gian $t_M(w)$ của $M$ trên $w$ là số bước của lần chạy của nó trên $w$. Ta gọi **độ phức tạp thời gian** của $M$ là hàm
$$ t_M(n) = \max \{ t_M(w) : w \in \Sigma^*, \ |w| = n \} . $$
2. Một chương trình thanh ghi có số học có các lệnh của @def:rgm-program và thêm bốn lệnh: $\mathrm{add}(i, j, k)$ đặt $R_i$ bằng $R_j + R_k$, $\mathrm{sub}(i, j, k)$ đặt nó bằng $R_j \mathbin{\dot -} R_k$, $\mathrm{half}(i, j)$ đặt nó bằng $\lfloor R_j / 2 \rfloor$ và $\mathrm{mul}(i, j, k)$ đặt nó bằng $R_j R_k$. *Chi phí đơn vị* của một lần chạy là số lệnh mà nó thực hiện, không kể $\mathrm{halt}$. *Chi phí lôgarit* của nó tính cho mỗi lệnh như vậy $1$ cộng với độ dài nhị phân $\ell(R)$ của mỗi đối số thanh ghi, đếm cả lặp lại và lấy trước khi thực hiện lệnh, trong đó $\ell(0) = 0$ và $\ell(x) = \lfloor \log_2 x \rfloor + 1$ với $x \ge 1$.
:::

::: lean def:pnp-time
:::

Độ phức tạp thời gian là một trường hợp xấu nhất. Máy Succ của @prop:turm-binary-successor cộng $1$ vào một số trong hệ nhị phân. Nó cần $2n + 2$ bước trên mỗi từ độ dài $n$ khác $1^n$, và $2n + 3$ bước trên $1^n$, kể cả khi $n = 0$, nên $t_{\mathrm{Succ}}(n) = 2n + 3$. Máy Pal của @prop:turm-palindromes cần $(n + 1)(n + 2)/2 + 1$ bước trên mỗi xâu đối xứng độ dài $n$ và ít hơn trên các từ khác, nên đây là $t_{\mathrm{Pal}}(n)$. Phép kiểm thử `TestWorst` kiểm tra cả hai với $n \le 10$.

Một số $x$ có độ dài $x$ trong hệ đơn phân và $\ell(x)$ trong hệ nhị phân, nên $7xy$ bước của chương trình nhân trong @sec:rgm-computable là mũ trong hệ nhị phân. Từ đây trở đi các số được viết trong hệ nhị phân.

::: algorithm alg:pnp-steps (Đếm số bước)
Đầu vào: một máy Turing $M$ và một độ dài $n$.

1. Với mỗi từ $w$ độ dài $n$ trên $\{ 0, 1 \}$: chạy $M$ trên $w$ và đếm số bước của nó.
2. Trả về số đếm lớn nhất, chính là $t_M(n)$.
:::

@fig:pnp-steps vẽ ba máy cho các xâu đối xứng trên $0^n$, $n \le 64$. Pal có một băng, Pal2 của @sec:turm-variants có hai băng và cần $3n + 4$ bước, còn máy thứ ba mô phỏng Pal2 trên một băng (@thm:turm-multitape).

::: figure fig:pnp-steps {fig=f5-pnp-steps width=1.0}
Số bước của ba máy cho các xâu đối xứng trên $0^n$, $n = 1, 2, 4, \dots, 64$, trên các trục lôgarit, với các đường nét đứt $n$ và $n^2$. Pal2 với hai băng đi theo một đường có hệ số góc $1$. Pal và phép mô phỏng Pal2 trên một băng đi theo các đường có hệ số góc $2$.
:::

::: check chk:pnp-time
1. $t_{\mathrm{Pal}}(4)$ bằng bao nhiêu, và những từ độ dài $4$ nào đạt được giá trị đó?
2. Một máy cần $x + 1$ bước trên biểu diễn nhị phân của $x$. Độ phức tạp thời gian của nó là gì, như một hàm theo độ dài $n$ của đầu vào?
3. Chi phí lôgarit của $\mathrm{mul}(1, 1, 1)$ là bao nhiêu khi $R_1 = 12$?
:::
