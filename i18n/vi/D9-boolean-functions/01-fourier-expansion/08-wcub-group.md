---
title: "Hình lập phương như một nhóm"
source: content/D9-boolean-functions/01-fourier-expansion/08-wcub-group.md
source_hash: "8c1f191a"
translator: agent
reviewed_by: ""
---

Tích $xy$ của hai điểm đã được dùng từ @sec:wcub-cube. Mục này nhìn hình lập phương như một nhóm với phép nhân đó, và nhìn cùng nhóm ấy khi nó được viết bằng các bit và phép cộng. Khi đó các đặc trưng là các ánh xạ tôn trọng phép nhân. Các không gian con và linh hóa tử của chúng cho một công thức tính trung bình của $f$ trên một không gian con.

## Các từ với phép cộng modulo 2

::: definition def:wcub-binary-space (Không gian các từ nhị phân) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Cho $\mathbb{F}_2 = \{0, 1\}$ với phép cộng và phép nhân modulo 2. Tập $\mathbb{F}_2^n$ là tập các từ $a = (a_1, \dots, a_n)$ với mỗi $a_i \in \mathbb{F}_2$, với phép cộng $(a + b)_i = a_i + b_i$ modulo 2. Với $a, b \in \mathbb{F}_2^n$, tích vô hướng là $a \cdot b = a_1 b_1 + \dots + a_n b_n$ modulo 2.
:::

Với phép cộng này, $\mathbb{F}_2^n$ là một không gian vectơ trên trường $\mathbb{F}_2$, và mỗi từ là phần tử đối của chính nó: $a + a = 0$. Ánh xạ $a \mapsto x$ với $x_i = (-1)^{a_i}$ là phép chuyển đổi của @sec:wcub-cube, với bit 1 cho dấu $-1$. Nó biến tổng thành tích, vì $(-1)^{a_i + b_i} = (-1)^{a_i} (-1)^{b_i}$. Vậy hình lập phương với phép nhân các điểm và $\mathbb{F}_2^n$ với phép cộng là cùng một nhóm trong hai cách mã hóa. Điểm $\boldsymbol{1} = (1, \dots, 1)$ là từ $0$.

Một tập $S \subseteq [n]$ cũng là một từ $s \in \mathbb{F}_2^n$, với $s_i = 1$ đúng khi $i \in S$. Với điểm $x$ có từ là $a$, đặc trưng là

$$ \chi_S(x) = \prod_{i \in S} (-1)^{a_i} = (-1)^{s \cdot a} . $$

Trong cách mã hóa của @sec:wcub-restrictions, đây là quy tắc nói rằng $\chi_S(x)$ là lũy thừa của $-1$ với số mũ là số bit chung. Trong mục này ta viết một hệ số là $\hat{f}(s)$ hoặc $\hat{f}(S)$, và một giá trị là $f(a)$ hoặc $f(x)$, tùy cách mã hóa nào tiện hơn.

## Các đặc trưng là các đồng cấu

::: proposition prop:wcub-homomorphisms (Các đặc trưng là các đồng cấu) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Một ánh xạ $\varphi \colon \{-1, 1\}^n \to \{-1, 1\}$ thỏa mãn $\varphi(xy) = \varphi(x) \varphi(y)$ với mọi điểm $x$ và $y$ khi và chỉ khi $\varphi = \chi_S$ với một $S \subseteq [n]$ nào đó.
:::

::: proof
Mỗi $\chi_S$ là một tích các tọa độ, và $(xy)_i = x_i y_i$, nên $\chi_S(xy) = \chi_S(x) \chi_S(y)$.

Ngược lại, cho $\varphi$ tôn trọng phép nhân. Trước hết, $\varphi(\boldsymbol{1}) = \varphi(\boldsymbol{1})^2$, và $\varphi(\boldsymbol{1}) \in \{-1, 1\}$, nên $\varphi(\boldsymbol{1}) = 1$. Với $i \in [n]$, cho $e^{(i)}$ là điểm có $-1$ ở vị trí $i$ và $1$ ở các vị trí khác. Mỗi điểm $x$ là tích của các điểm $e^{(i)}$ theo các $i$ có $x_i = -1$, và $\boldsymbol{1}$ là tích rỗng. Đặt $S = \{i : \varphi(e^{(i)}) = -1\}$. Khi đó

$$ \varphi(x) = \prod_{i \,:\, x_i = -1} \varphi(e^{(i)}) = (-1)^{|\{i \in S \,:\, x_i = -1\}|} = \chi_S(x) . $$
:::

Vậy $2^n$ đặc trưng là tất cả các đồng cấu từ nhóm này đến $\{-1, 1\}$. Đó là lý do chúng có tên như vậy. Cùng ý tưởng này cho một khai triển Fourier trên mỗi nhóm hữu hạn có tích không phụ thuộc vào thứ tự. Khi đó các giá trị của các đặc trưng là các số phức có giá trị tuyệt đối 1.

## Không gian con và linh hóa tử

Một *không gian con* của $\mathbb{F}_2^n$ là một tập $H$ chứa $0$ và chứa $a + b$ với mọi $a, b \in H$. *Linh hóa tử* của nó là tập

$$ H^{\perp} = \{ s \in \mathbb{F}_2^n : s \cdot h = 0 \text{ với mọi } h \in H \} . $$

Tích vô hướng là tuyến tính theo $s$, nên $H^{\perp}$ cũng là một không gian con. Theo ngôn ngữ của các tập, $S$ thuộc $H^{\perp}$ khi $\chi_S$ bằng $1$ tại mỗi điểm của $H$.

::: lemma lem:wcub-subspace-sum (Tổng của các đặc trưng trên một không gian con) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Cho $H$ là một không gian con của $\mathbb{F}_2^n$, và cho $s \in \mathbb{F}_2^n$. Khi đó

$$ \frac{1}{|H|} \sum_{h \in H} (-1)^{s \cdot h} = \begin{cases} 1 & \text{nếu } s \in H^{\perp} , \\ 0 & \text{nếu } s \notin H^{\perp} . \end{cases} $$

Ngoài ra $|H| \cdot |H^{\perp}| = 2^n$, và $(H^{\perp})^{\perp} = H$.
:::

::: proof
Nếu $s \in H^{\perp}$, mỗi số hạng bằng $1$. Nếu không, có một $h_0 \in H$ với $s \cdot h_0 = 1$. Ánh xạ $h \mapsto h + h_0$ là một song ánh từ $H$ lên chính nó, và là nghịch đảo của chính nó. Vậy tổng $\Sigma = \sum_{h \in H} (-1)^{s \cdot h}$ cũng là $\sum_{h \in H} (-1)^{s \cdot (h + h_0)} = -\Sigma$, và $\Sigma = 0$.

Để tìm số phần tử, tính tổng $\sum_{s \in \mathbb{F}_2^n} \sum_{h \in H} (-1)^{s \cdot h}$ theo hai thứ tự. Theo phần thứ nhất, tổng bên trong theo $h$ là $|H|$ với $s \in H^{\perp}$ và là $0$ trong trường hợp ngược lại, nên tổng toàn bộ là $|H| \cdot |H^{\perp}|$. Theo thứ tự kia, tổng bên trong $\sum_s (-1)^{s \cdot h}$ là $2^n \mathbb{E}[\chi_T]$, trong đó $T$ là tập có từ là $h$. Theo @lem:wcub-characters, nó là $2^n$ với $h = 0$ và là $0$ với $h \ne 0$. Vậy tổng toàn bộ là $2^n$, và $|H| \cdot |H^{\perp}| = 2^n$.

Mỗi $h \in H$ có $s \cdot h = 0$ với mọi $s \in H^{\perp}$, nên $H \subseteq (H^{\perp})^{\perp}$. Áp dụng công thức về số phần tử cho không gian con $H^{\perp}$: $|(H^{\perp})^{\perp}| = 2^n / |H^{\perp}| = |H|$. Một tập con của một tập hữu hạn có cùng số phần tử thì là cả tập đó, nên $(H^{\perp})^{\perp} = H$.
:::

## Công thức Poisson

::: proposition prop:wcub-poisson (Công thức Poisson) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Cho $H$ là một không gian con của $\mathbb{F}_2^n$, và cho $f$ là một hàm thực trên hình lập phương. Khi đó

$$ \frac{1}{|H|} \sum_{h \in H} f(h) = \sum_{s \in H^{\perp}} \hat{f}(s) . $$ {#eq:wcub-poisson}

Hàm chỉ thị của $H$ có các hệ số $\widehat{1_H}(s) = \frac{|H|}{2^n}$ với $s \in H^{\perp}$ và $\widehat{1_H}(s) = 0$ trong trường hợp ngược lại.
:::

::: proof
Thay khai triển $f(h) = \sum_s \hat{f}(s) (-1)^{s \cdot h}$ vào và đổi thứ tự hai tổng:

$$ \frac{1}{|H|} \sum_{h \in H} f(h) = \sum_{s} \hat{f}(s) \, \frac{1}{|H|} \sum_{h \in H} (-1)^{s \cdot h} = \sum_{s \in H^{\perp}} \hat{f}(s) , $$

theo @lem:wcub-subspace-sum. Với hàm chỉ thị, $\widehat{1_H}(s) = \mathbb{E}[1_H \chi_S] = 2^{-n} \sum_{h \in H} (-1)^{s \cdot h}$, và bổ đề cho $2^{-n} |H|$ hoặc $0$.
:::

Vế trái của @eq:wcub-poisson cần các giá trị của $f$ trên $H$, và vế phải cần các hệ số trên $H^{\perp}$. Một không gian con nhỏ có linh hóa tử lớn, và ngược lại. Với $H = \{0\}$, công thức nói rằng $f(\boldsymbol{1}) = \sum_S \hat{f}(S)$, là khai triển tại điểm $\boldsymbol{1}$. Với $H = \mathbb{F}_2^n$, nó nói rằng $\mathbb{E}[f] = \hat{f}(\emptyset)$.

Các hệ số của $1_H$ là $\frac{|H|}{2^n}$ nhân với hàm chỉ thị của $H^{\perp}$, nên $|\operatorname{supp} 1_H| \cdot |\operatorname{supp} \widehat{1_H}| = |H| \cdot |H^{\perp}| = 2^n$. Mỗi không gian con đạt dấu bằng trong @thm:wcub-uncertainty, như @sec:wcub-transform đã nói.

Với một từ $a$, hàm $g(x) = f(a + x)$ có các hệ số $\hat{g}(s) = (-1)^{s \cdot a} \hat{f}(s)$, vì $(-1)^{s \cdot (a + x)} = (-1)^{s \cdot a} (-1)^{s \cdot x}$. Áp dụng @eq:wcub-poisson cho $g$. Ta được trung bình của $f$ trên tập $a + H$:

$$ \frac{1}{|H|} \sum_{h \in H} f(a + h) = \sum_{s \in H^{\perp}} (-1)^{s \cdot a} \, \hat{f}(s) . $$

::: example ex:wcub-poisson-majority (Một không gian con có hai điểm)
Cho $H = \{000, 110\}$ trong $\mathbb{F}_2^3$. Nó chứa $0$, và $110 + 110 = 000$, nên nó là một không gian con. Một từ $s$ thuộc $H^{\perp}$ khi $s_1 + s_2 = 0$ modulo 2. Vậy

$$ H^{\perp} = \{000, 001, 110, 111\} , $$

tức là các tập $\emptyset$, $\{3\}$, $\{1, 2\}$ và $\{1, 2, 3\}$. Số phần tử phù hợp với @lem:wcub-subspace-sum: $2 \cdot 4 = 8$. @fig:wcub-annihilator cho thấy hai không gian con này.

Theo các dấu, $H$ gồm hai điểm $(1, 1, 1)$ và $(-1, -1, 1)$. Hàm đa số có các giá trị $1$ và $-1$ tại đó, nên trung bình của nó trên $H$ là $0$. Theo @eq:wcub-maj3, các hệ số trên $H^{\perp}$ là $0$, $\frac{1}{2}$, $0$ và $-\frac{1}{2}$, có tổng $0$. Với $\mathrm{AND}_3$, cả hai giá trị đều là $1$, nên trung bình là $1$. Các hệ số từ @sec:wcub-catalogue là $\frac{3}{4}$, $\frac{1}{4}$, $-\frac{1}{4}$ và $\frac{1}{4}$, có tổng $1$.
:::

::: figure fig:wcub-annihilator {fig=d9-wcub-annihilator width=0.85}
Hai bản của hình lập phương $\mathbb{F}_2^3$, với các đỉnh được ghi bằng các từ. Bên trái, không gian con $H = \{000, 110\}$ được tô kín. Bên phải, linh hóa tử của nó $H^{\perp} = \{000, 001, 110, 111\}$ được tô kín. Đó là một mặt phẳng đi qua $000$, và $|H| \cdot |H^{\perp}| = 8$.
:::

## Phần tiếp theo

Khai triển chưa cho biết mỗi bit quan trọng đến mức nào. Chương 2 trả lời câu hỏi này bằng độ ảnh hưởng của một tọa độ, và phần ghi chú liệt kê các ứng dụng khác.

::: check chk:wcub-group

1. Cho $H = \{000, 011, 101, 110\}$ trong $\mathbb{F}_2^3$. Kiểm tra rằng $H$ là một không gian con, và tìm $H^{\perp}$.
2. Dùng @eq:wcub-poisson để tìm trung bình của $\mathrm{Maj}_3$ trên $H$ này. Kiểm tra kết quả bằng các giá trị.
3. Ánh xạ $\varphi \colon \{-1, 1\}^3 \to \{-1, 1\}$ nào tôn trọng phép nhân và có $\varphi(e^{(1)}) = \varphi(e^{(3)}) = -1$ và $\varphi(e^{(2)}) = 1$?
:::
