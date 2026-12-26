---
title: "Mọi số chiều và mọi chỗ"
source: content/T8-diophantine-approximation/09-subspace-theorem/08-dsub-general.md
source_hash: "bc47a285"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:dsub-three dùng một vật lồi và vật đối ngẫu của nó. Với $n \geq 4$, Schmidt dùng các vật lồi mà Mahler dựng từ các tích ngoài.

## Các vật lồi ghép

Cho $1 \leq p \leq n - 1$ và $N = \binom np$. Với một tập chỉ số $I = \{i_1 < \dots < i_p\}$, tích ngoài $L_I = L_{i_1}\wedge\dots\wedge L_{i_p}$ là một dạng tuyến tính trên $\Lambda^p\mathbb{R}^n = \mathbb{R}^N$. Các hệ số của nó là các định thức con cỡ $p \times p$ của $M$, và $N$ dạng $L_I$ là độc lập. *Vật lồi ghép thứ $p$* (compound body) của $\Pi_c(Q)$ là vật lồi $\lvert L_I(X)\rvert \leq Q^{c_I}$, với $c_I = \sum_{i\in I}c_i$. Tổng của mọi $c_I$ là $\binom{n-1}{p-1}\sum c_i = 0$, nên đây là một vật lồi cùng loại đối với dàn $\Lambda^p\mathbb{Z}^n$.

Định lý Mahler về các vật lồi ghép [@schmidt1980] so sánh các cực tiểu $\nu_1 \leq \dots \leq \nu_N$ của nó với các cực tiểu của $\Pi_c(Q)$. Xếp $N$ tích $\lambda_{i_1}\cdots\lambda_{i_p}$ theo thứ tự tăng dần thành $\pi_1 \leq \dots \leq \pi_N$. Khi đó $c\,\pi_j \leq \nu_j \leq C\pi_j$ với mọi $j$, trong đó $c, C > 0$ chỉ phụ thuộc vào $n$. Nếu $v_1, \dots, v_n$ đạt các cực tiểu của $\Pi_c(Q)$, thì chuẩn của $v_I = v_{i_1}\wedge\dots\wedge v_{i_p}$ không quá $p!\,\lambda_{i_1}\cdots\lambda_{i_p}$.

## Bước mới

Cho $x \neq 0$ là một điểm nguyên với $\lvert x\rvert_{\Pi_c(Q)} \leq Q^{-\delta}$, và gọi $q_0 \geq 1$ là số các cực tiểu không quá $Q^{-\delta}$. Theo @eq:dsub-product, $\lambda_n/\lambda_{q_0}$ ít nhất là một hằng số nhân với $Q^{n\delta/(n-1)}$. Nó là tích của không quá $n - 1$ tỉ số $\lambda_{j+1}/\lambda_j$ với $j \geq q_0$. Vậy với một $q \geq q_0$ nào đó, ta có $\lambda_{q+1}/\lambda_q \geq c'Q^{\delta/(n-1)}$. Vì $\lambda_{q+1} > Q^{-\delta}$, điểm $x$ nằm trong không gian $S_q$ sinh bởi $v_1, \dots, v_q$.

Lấy $p = n - q$. Tích lớn nhất $\pi_N$ là $\lambda_{q+1}\cdots\lambda_n$, và tích lớn thứ hai là $\pi_{N-1} = \lambda_q\lambda_{q+2}\cdots\lambda_n$. Vậy $\nu_{N-1}/\nu_N$ không quá một hằng số nhân với $Q^{-\delta/(n-1)}$. Bây giờ khoảng cách nằm giữa hai cực tiểu cuối cùng, như trong @thm:dsub-penultimate. Với $Q$ lớn, $N - 1$ tích $v_I$ với $I \neq \{q+1, \dots, n\}$ có chuẩn nhỏ hơn $\nu_N$. Vậy chúng sinh ra siêu phẳng của $N - 1$ cực tiểu đầu tiên. Đó là siêu phẳng $X\wedge v_1\wedge\dots\wedge v_q = 0$, và nó xác định $S_q$.

Còn lại hai điểm, và chúng là phần việc chính của chứng minh [@schmidt1980, Chapter VI; @bombierigubler2006, Chapter 7]. Thứ nhất, @thm:dsub-penultimate cần $\nu_{N-1} \leq Q^{-\delta'}$, chứ không chỉ một tỉ số nhỏ. Như trong Trường hợp 2 của chứng minh của @thm:dsub-three, một phép thay đổi các số mũ bằng bổ đề Davenport cho điều này. Thứ hai, chứng minh của ta cho @thm:dsub-penultimate chỉ giả sử tính độc lập, nên nó áp dụng được cho các dạng $L_I$, và chỉ có hữu hạn không gian con $S_q$. Với hai điểm này, các tài liệu trên chứng minh @thm:dsub-parametric, và do đó cả @thm:dsub-subspace, với mọi $n$.

## Hữu hạn chỗ

Cho $K$ là một trường số, với các giá trị tuyệt đối $\lvert\cdot\rvert_v$ của @sec:drot-places, chuẩn hóa sao cho công thức tích đúng. Cho $S$ là một tập hữu hạn các chỗ của $K$ chứa các chỗ vô hạn, và gọi $\mathcal{O}_S$ là vành gồm các $x \in K$ với $\lvert x\rvert_v \leq 1$ với mọi $v \notin S$. Độ cao của một điểm $x \in K^n$, $x \neq 0$, là $H(x) = \prod_v\max_i\lvert x_i\rvert_v$, với tích lấy trên mọi chỗ. Với một điểm nguyên thủy của $\mathbb{Z}^n$, độ cao này là $\lvert x\rvert$.

::: theorem thm:dsub-p-adic (Định lý không gian con với nhiều chỗ) {lean="none: rests on the subspace theorem, which is not in Mathlib"}
Cho $n \geq 2$, và với mỗi $v \in S$, cho $L_{1v}, \dots, L_{nv}$ là các dạng tuyến tính độc lập tuyến tính với $n$ biến, có hệ số thuộc $K_v$ và đại số trên $K$. Cho $\delta > 0$. Khi đó các điểm $x \in \mathcal{O}_S^n$, $x \neq 0$, với
$$ \prod_{v\in S}\prod_{i=1}^n\lvert L_{iv}(x)\rvert_v < H(x)^{-\delta} $$ {#eq:dsub-p-adic}
nằm trong hợp của hữu hạn không gian con thực sự của $K^n$.
:::

Đây là **định lý không gian con p-adic**, do Schlickewei chứng minh năm 1977 [@schlickewei1977]. Ta không chứng minh nó [@bombierigubler2006, Chapter 7; @evertsegyory2015, Chapter 3]. Với $K = \mathbb{Q}$ và $S = \{\infty\}$, ta có $\mathcal{O}_S = \mathbb{Z}$, và vì $H(x) \leq \lvert x\rvert$, định lý này chứa @thm:dsub-subspace. Trường hợp $K = \mathbb{Q}$ được dùng trong @sec:dsub-uses, còn Chương 10 dùng trường hợp tổng quát cho các phương trình phần tử khả nghịch.

Với $n = 2$, các không gian con là các đường thẳng qua các nghiệm của bất đẳng thức Roth. Tính đến ngày 25 tháng 12 năm 2026, ta xét các tài liệu đã qua phản biện mà ta biết. Trong đó, không có số đại số nào bậc ít nhất $3$ mà người ta biết một cận tính được với mọi $\varepsilon > 0$ (@rem:drot-ineffective). Vậy trong trường hợp tổng quát, chưa có phương pháp nào tính được một tập hữu hạn các không gian con chứa mọi nghiệm. Một bản thảo ngày 11 tháng 12 năm 2026 [@openai2026al] khẳng định một dạng hữu hiệu của giả thuyết Vojta về độ cao với hàm đếm cắt cụt trên các trường số. Nó chưa qua phản biện. Với các siêu phẳng trong không gian xạ ảnh, giả thuyết Vojta có dạng của định lý không gian con; nhận xét này là của ta, không phải là một phát biểu trong phần tóm tắt của bản thảo. Không có kết quả nào của sách này dựa vào bản thảo đó.

::: check chk:dsub-general
1. Với $n = 4$ và $p = 2$, hãy liệt kê sáu tập $I$ và các số mũ $c_I$, và kiểm tra rằng tổng của chúng là $0$.
2. Vì sao siêu phẳng $X\wedge v_1\wedge\dots\wedge v_q = 0$ chứa $v_I$ với mọi $I \neq \{q+1, \dots, n\}$?
3. Với $K = \mathbb{Q}$ và $S = \{\infty, 2\}$, tính $H(x)$ với $x = (4, 6) \in \mathbb{Z}[\frac12]^2$.
:::
