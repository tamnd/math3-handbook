---
title: Kiểu chu trình và tính liên hợp
source: content/A3-groups/06-symmetric-alternating/02-alt-conjugacy.md
source_hash: "8d880400"
translator: agent
reviewed_by: ""
---

Phép phân tích của @thm:alt-cycle-decomposition cho mỗi hoán vị một hình dạng: nó có bao nhiêu chu trình với mỗi độ dài. Phép liên hợp giữ nguyên hình dạng và chỉ đổi tên các điểm. Mục này chỉ ra rằng hình dạng là tất cả những gì phép liên hợp giữ lại, và đếm số hoán vị có mỗi hình dạng.

## Kiểu chu trình

::: definition def:alt-cycle-type (Kiểu chu trình)
Cho $\sigma \in S_n$. Viết độ dài các chu trình của $\sigma$ theo thứ tự giảm dần, mỗi điểm bất động được xem là một chu trình độ dài 1. Danh sách các số nguyên dương này, có tổng bằng $n$, là **kiểu chu trình** của $\sigma$. Ta viết nó dưới dạng một tổng, chẳng hạn $4 + 3 + 2$.
:::

::: lean def:alt-cycle-type
:::

Hoán vị của @fig:alt-cycle-arrows có kiểu chu trình $4 + 3 + 2$, và một chuyển vị trong $S_5$ có kiểu chu trình $2 + 1 + 1 + 1$. Một danh sách các số nguyên dương theo thứ tự giảm dần có tổng bằng $n$ là một phân hoạch của số $n$. Mỗi phân hoạch của $n$ là kiểu chu trình của một hoán vị nào đó: cắt $1, 2, \dots, n$ thành các khối liên tiếp có độ dài cho trước, và quay mỗi khối như một chu trình. Số 5 có bảy phân hoạch, và chúng là bảy ô của @fig:alt-classes-s5. Kiểu chu trình cho ta cấp, theo @prop:grp-permutation-order: cấp là lcm của các phần.

## Phép liên hợp đổi tên các điểm

@ex:hom-conjugate-permutations đã tìm ra quy tắc cho các phần tử liên hợp trong $S_n$. Nếu $\tau(i) = j$, thì $\sigma\tau\sigma^{-1}$ gửi $\sigma(i)$ tới $\sigma(j)$. Vậy hình mũi tên của $\sigma\tau\sigma^{-1}$ là hình của $\tau$ trong đó mỗi nhãn $i$ được thay bằng $\sigma(i)$:
$$ \sigma\,(a_1\ a_2\ \dots\ a_k)\,\sigma^{-1} = (\sigma(a_1)\ \sigma(a_2)\ \dots\ \sigma(a_k)) . $$ {#eq:alt-relabel}
Với một tích các chu trình rời nhau, ta áp dụng @eq:alt-relabel cho từng thừa số, vì $\sigma(c_1 c_2)\sigma^{-1} = (\sigma c_1 \sigma^{-1})(\sigma c_2 \sigma^{-1})$. @fig:alt-conjugate-relabel minh họa quy tắc với $\tau = (1\ 2\ 3)(4\ 5)$ và $\sigma = (1\ 4)(2\ 5)$.

::: figure fig:alt-conjugate-relabel {fig=a3-alt-conjugate-relabel width=0.85}
Phép liên hợp như một phép đặt lại nhãn. Bên trái: $\tau = (1\ 2\ 3)(4\ 5)$ dưới dạng hai vòng. Bên phải: cùng các vòng đó với mỗi nhãn $i$ được thay bằng $\sigma(i)$, với $\sigma = (1\ 4)(2\ 5)$. Kết quả là $\sigma\tau\sigma^{-1} = (4\ 5\ 3)(1\ 2)$, có cùng kiểu chu trình $3 + 2$.
:::

::: theorem thm:alt-conjugacy (Tính liên hợp trong $S_n$)
Hai hoán vị trong $S_n$ liên hợp với nhau khi và chỉ khi chúng có cùng kiểu chu trình. Vậy các lớp liên hợp của $S_n$ tương ứng với các phân hoạch của $n$.
:::

::: proof
Nếu $\rho = \sigma\tau\sigma^{-1}$, thì theo @eq:alt-relabel các chu trình của $\rho$ là các chu trình của $\tau$ với nhãn mới, và chúng có cùng độ dài. Các điểm bất động của $\rho$ là ảnh qua $\sigma$ của các điểm bất động của $\tau$. Vậy $\rho$ và $\tau$ có cùng kiểu chu trình.

Ngược lại, cho $\tau$ và $\rho$ có cùng kiểu chu trình. Viết các chu trình của $\tau$, kể cả các điểm bất động, nối tiếp nhau trên một hàng, chu trình dài nhất trước. Viết các chu trình của $\rho$ bên dưới theo cùng cách, sao cho mỗi chu trình của $\rho$ nằm dưới một chu trình cùng độ dài của $\tau$. Mỗi số $1, \dots, n$ xuất hiện một lần trên mỗi hàng. Cho $\sigma$ là hoán vị gửi mỗi số ở hàng trên tới số nằm dưới nó. Khi đó $\sigma$ gửi mỗi chu trình $(a_1\ \dots\ a_k)$ của $\tau$ tới chu trình $(\sigma(a_1)\ \dots\ \sigma(a_k))$ của $\rho$ nằm dưới nó, nên $\sigma\tau\sigma^{-1} = \rho$ theo @eq:alt-relabel.
:::

::: lean thm:alt-conjugacy
:::

Ví dụ, cho $\tau = (1\ 2\ 3)(4\ 5)$ và $\rho = (2\ 5\ 4)(1\ 3)$ trong $S_5$. Viết
$$ \begin{matrix} (1 & 2 & 3) & (4 & 5) \\ (2 & 5 & 4) & (1 & 3) \end{matrix} $$
và đọc ra $\sigma$: $1 \mapsto 2$, $2 \mapsto 5$, $3 \mapsto 4$, $4 \mapsto 1$, $5 \mapsto 3$. Vậy $\sigma = (1\ 2\ 5\ 3\ 4)$ và $\sigma\tau\sigma^{-1} = \rho$. Các cách viết khác của $\rho$ cho các $\sigma$ khác. Bắt đầu 3-chu trình tại 5, thành $(5\ 4\ 2)$, cho một hoán vị thứ hai. @exr:alt-conjugators đếm tất cả chúng.

## Cỡ của một lớp

Để đếm các hoán vị có một kiểu chu trình cho trước, ta điền vào một khuôn. Với kiểu $3 + 2$ trong $S_5$, khuôn là $(\cdot\ \cdot\ \cdot)(\cdot\ \cdot)$. Có $5! = 120$ cách viết các số $1, \dots, 5$ vào năm chỗ. Mỗi hoán vị thuộc kiểu này đến từ $3 \cdot 2 = 6$ cách điền, vì 3-chu trình có thể bắt đầu tại bất kỳ điểm nào trong 3 điểm của nó và chuyển vị tại một trong 2 điểm của nó. Vậy có $120/6 = 20$ hoán vị thuộc kiểu $3 + 2$. Khi nhiều chu trình có cùng độ dài, các cách điền còn có thể đổi chỗ toàn bộ các chu trình.

::: proposition prop:alt-class-size (Cỡ của một lớp)
Cho một phân hoạch của $n$ có $m_k$ phần bằng $k$, với $k = 1, \dots, n$. Số hoán vị trong $S_n$ có kiểu chu trình này là
$$ \frac{n!}{\prod_{k} k^{m_k}\, m_k!} . $$ {#eq:alt-class-size}
Tâm hóa tử của mỗi hoán vị như vậy có $\prod_k k^{m_k} m_k!$ phần tử.
:::

::: proof
Lập một khuôn có $m_k$ chu trình rỗng độ dài $k$ với mỗi $k$, kể cả các điểm bất động như các chu trình độ dài 1. Điền $n$ chỗ bằng $1, \dots, n$ theo cả $n!$ cách cho ta mọi hoán vị thuộc kiểu này. Theo tính duy nhất trong @thm:alt-cycle-decomposition, hai cách điền cho cùng một hoán vị khi và chỉ khi chúng sai khác nhau ở điểm bắt đầu của một số chu trình và thứ tự của các chu trình cùng độ dài. Mỗi chu trình độ dài $k$ có $k$ điểm bắt đầu, và $m_k$ chu trình độ dài $k$ có thể xếp theo $m_k!$ thứ tự. Vậy mỗi hoán vị đến từ đúng $\prod_k k^{m_k} m_k!$ cách điền, và điều này cho @eq:alt-class-size. Theo @thm:alt-conjugacy, các hoán vị thuộc kiểu này tạo thành một lớp liên hợp, và theo @prop:act-class-size cỡ của lớp là $[S_n : C_{S_n}(\sigma)]$. Vậy $|C_{S_n}(\sigma)| = \prod_k k^{m_k} m_k!$.
:::

::: lean prop:alt-class-size
:::

Với $S_5$, bảy phân hoạch cho các lớp của @fig:alt-classes-s5. Cỡ của chúng là
$$ 1 + 10 + 15 + 20 + 20 + 30 + 24 = 120 . $$
Chẳng hạn, kiểu $2 + 2 + 1$ có $m_2 = 2$ và $m_1 = 1$, nên lớp của nó có $120/(2^2 \cdot 2! \cdot 1) = 15$ phần tử. Lớp các 5-chu trình có $120/5 = 24$ phần tử. Các lớp của $S_4$ trong @fig:act-classes-s4 cũng đến từ cùng công thức.

::: figure fig:alt-classes-s5 {fig=a3-alt-classes-s5 width=1.0}
Bảy lớp liên hợp của $S_5$, mỗi lớp ứng với một phân hoạch của 5. Mỗi ô cho thấy hình dạng các chu trình, cỡ của lớp và cấp của các phần tử trong lớp. Bốn lớp được tô đậm gồm các hoán vị chẵn (@sec:alt-sign); chúng chứa tổng cộng 60 phần tử.
:::

::: example ex:alt-centralizer (Một tâm hóa tử)
Lớp của $(1\ 2\ 3)$ trong $S_5$ có kiểu $3 + 1 + 1$ và có $120/(3 \cdot 1 \cdot 2!) = 20$ phần tử. Vậy tâm hóa tử của nó có $120/20 = 6$ phần tử. Dễ tìm ra sáu phần tử: các lũy thừa của $(1\ 2\ 3)$ giao hoán với nó, và $(4\ 5)$ cũng vậy, vì nó rời với chu trình đó. Vậy tâm hóa tử là $\{ (1\ 2\ 3)^i (4\ 5)^j : 0 \leq i \leq 2,\ 0 \leq j \leq 1 \}$, một nhóm cyclic cấp 6 sinh bởi $(1\ 2\ 3)(4\ 5)$.
:::

::: check chk:alt-conjugacy
1. Hai hoán vị $(1\ 2)(3\ 4\ 5)$ và $(1\ 4\ 2)(3\ 5)$ có liên hợp với nhau trong $S_5$ không? Tìm một $\sigma$ liên hợp hoán vị thứ nhất thành hoán vị thứ hai.
2. $S_6$ có bao nhiêu 4-chu trình?
3. Tâm hóa tử của $(1\ 2)(3\ 4)$ trong $S_4$ có bao nhiêu phần tử? Hãy liệt kê chúng.
:::
