---
title: "Hai đại số của các chương trình"
source: content/F10-topos-theory/11-effective-topos/03-eftp-algebras.md
source_hash: "5742d464"
translator: agent
reviewed_by: ""
---

Mục này cho hai đại số tổ hợp tử bộ phận mà phần còn lại của chương dùng. Đại số thứ nhất của Kleene có các phần tử là các chương trình của một máy tính. Mô hình đồ thị có các phần tử là các tập số, và mỗi phần tử vừa là một chương trình vừa là một dữ liệu.

## Đại số thứ nhất của Kleene

Ta dùng ba sự kiện của lý thuyết tính được [@kleene1945; @rogers1967]. Cho $\varphi_0, \varphi_1, \dots$ là danh sách chuẩn của các hàm tính được bộ phận $\mathbb{N} \rightharpoonup \mathbb{N}$, trong đó $\varphi_n$ là hàm do chương trình có mã $n$ tính.

1. Mỗi hàm tính được bộ phận một đối số là $\varphi_n$ với một $n$ nào đó.
2. Hàm $(n, m) \mapsto \varphi_n(m)$ là tính được bộ phận.
3. Với mỗi hàm tính được bộ phận $g(x, y)$ có một hàm tính được toàn phần $c$ sao cho $\varphi_{c(x)}(y) \simeq g(x, y)$ với mọi $x, y$. Đây là định lý tham số, thường được gọi là định lý $s$-$m$-$n$.

::: example ex:eftp-kleene-first (Đại số thứ nhất của Kleene)
Cho $\mathcal{K}_1$ là tập $\mathbb{N}$ với $n \, m \simeq \varphi_n(m)$. Đây là một đại số tổ hợp tử bộ phận không tầm thường, gọi là **đại số thứ nhất của Kleene** (Kleene's first algebra). Sự kiện 3 với $g(x, y) = x$ cho một hàm tính được toàn phần $c$ sao cho $\varphi_{c(x)}(y) = x$. Theo sự kiện 1, $c = \varphi_{\mathsf{k}}$ với một số $\mathsf{k}$ nào đó, nên $\mathsf{k} \, a = c(a)$ và $\mathsf{k} \, a \, b = a$. Với $\mathsf{s}$, hàm $(a, b, x) \mapsto \varphi_{\varphi_a(x)}(\varphi_b(x))$ là một hàm tính được bộ phận theo sự kiện 2. Sự kiện 3, dùng cho cặp $(a, b)$ rồi dùng cho $a$, cho các hàm tính được toàn phần $g$ và $h$ sao cho
$$ \varphi_{g(a, b)}(x) \simeq \varphi_{\varphi_a(x)}(\varphi_b(x)) , \qquad \varphi_{h(a)}(b) = g(a, b) . $$
Cho $\mathsf{s}$ là một mã của $h$. Khi đó $\mathsf{s} \, a \, b = g(a, b)$ có một giá trị và $\mathsf{s} \, a \, b \, x \simeq a \, x \, (b \, x)$. Một mã của hàm có miền xác định rỗng cho thấy phép áp dụng không phải là toàn phần.
:::

Ta gọi $\mathcal{K}_1$ và các cấu trúc dựng trên nó là *hữu hiệu*. Trong $\mathcal{K}_1$, theo @prop:eftp-combinatory-completeness, mỗi biểu thức $e$ theo một biến $x$ cho một mã của hàm $a \mapsto e[a/x]$. Vậy tính đầy đủ tổ hợp là một dạng của định lý tham số. Phần 1 của @thm:eftp-functions và một số bài tập dựa trên ba sự kiện này. Các kết quả khác đúng trong mỗi đại số không tầm thường.

## Mô hình đồ thị

Đại số thứ hai có các phần tử là mọi tập con của $\mathbb{N}$. Ở đây một chương trình là một danh sách các quy tắc. Một quy tắc nói rằng: nếu các số của một tập hữu hạn cho trước nằm trong đầu vào, thì một số cho trước nằm trong đầu ra.

Ta mã hóa các tập hữu hạn và các cặp bằng các số. Với $n \in \mathbb{N}$, cho $e_n$ là tập các vị trí của các chữ số nhị phân 1 của $n$, nên $e_0 = \varnothing$, $e_5 = \{0, 2\}$ và $e_{2^n} = \{ n \}$. Mỗi tập con hữu hạn của $\mathbb{N}$ là $e_n$ với đúng một $n$. Mã Cantor
$$ \operatorname{cp}(m, n) = \tfrac{1}{2} (m + n)(m + n + 1) + n $$
là một song ánh $\mathbb{N} \times \mathbb{N} \to \mathbb{N}$. Với $a, b \subseteq \mathbb{N}$, ta đặt
$$ a \cdot b = \{ m : \operatorname{cp}(n, m) \in a \text{ với một } n \text{ nào đó sao cho } e_n \subseteq b \} . $$
Số $\operatorname{cp}(n, m) \in a$ là quy tắc “nếu $e_n$ nằm trong đầu vào, thì $m$ nằm trong đầu ra”. Phép áp dụng là toàn phần. Hai tính chất suy ra từ định nghĩa.

- *Đơn điệu.* Nếu $a \subseteq a'$ và $b \subseteq b'$, thì $a \cdot b \subseteq a' \cdot b'$.
- *Liên tục.* $a \cdot b$ là hợp của các tập $a \cdot e_n$ trên mọi tập hữu hạn $e_n \subseteq b$.

::: example ex:eftp-graph-step (Một phép áp dụng)
Đặt $a = \{ 13, 85 \}$. Vì $13 = \operatorname{cp}(1, 3)$ và $85 = \operatorname{cp}(5, 7)$, phần tử $a$ chứa hai quy tắc: “nếu $0$ nằm trong đầu vào, thì đưa ra $3$” và “nếu $0$ và $2$ nằm trong đầu vào, thì đưa ra $7$”. Vậy $a \cdot \{0, 2\} = \{3, 7\}$ và $a \cdot \{0\} = \{3\}$. @fig:eftp-graph-model cho thấy hai quy tắc hoạt động; phép thử `TestGraphExample` kiểm tra chúng.
:::

::: figure fig:eftp-graph-model {fig=f10-eftp-graph-model width=0.9}
Phần tử $a = \{13, 85\}$ của mô hình đồ thị dưới dạng hai quy tắc, và phép áp dụng nó vào hai đầu vào. Một quy tắc $\operatorname{cp}(n, m)$ đặt $m$ vào đầu ra khi $e_n$ nằm trong đầu vào.
:::

::: theorem thm:eftp-graph-model (Mô hình đồ thị) {lean="none: chương này không có liên kết với Lean"}
Tập $\mathcal{P}(\mathbb{N})$ với phép áp dụng $a \cdot b$ và các phần tử
$$ \begin{aligned} \mathsf{k} &= \{ \operatorname{cp}(n, \operatorname{cp}(l, m)) : m \in e_n , \ l \in \mathbb{N} \} , \\ \mathsf{s} &= \{ \operatorname{cp}(n_0, \operatorname{cp}(n_1, \operatorname{cp}(n_2, m))) : m \in (e_{n_0} \cdot e_{n_2}) \cdot (e_{n_1} \cdot e_{n_2}) \} \end{aligned} $$
là một đại số tổ hợp tử bộ phận toàn phần và không tầm thường, gọi là **mô hình đồ thị** (graph model). Với mỗi hàm $f : \mathbb{N} \to \mathbb{N}$, phần tử $\Gamma_f = \{ \operatorname{cp}(2^n, f(n)) : n \in \mathbb{N} \}$ thỏa mãn $\Gamma_f \cdot \{ n \} = \{ f(n) \}$ với mỗi $n$.
:::

::: proof
Với $\mathsf{k}$: một số $r$ thuộc $\mathsf{k} \cdot a$ khi và chỉ khi $\operatorname{cp}(n, r) \in \mathsf{k}$ với một $e_n \subseteq a$ nào đó. Vậy $\mathsf{k} \cdot a$ là tập các $\operatorname{cp}(l, m)$ sao cho $m \in e_n \subseteq a$ với một $n$ nào đó. Vì có thể có $e_n = \{ m \}$, tập này là $\{ \operatorname{cp}(l, m) : l \in \mathbb{N}, \ m \in a \}$. Khi đó $m \in (\mathsf{k} \cdot a) \cdot b$ khi và chỉ khi $m \in a$ và $e_l \subseteq b$ với một $l$ nào đó. Luôn có thể chọn $l = 0$, với $e_0 = \varnothing$. Vậy $\mathsf{k} \cdot a \cdot b = a$.

Với $\mathsf{s}$: ba bước cùng loại cho thấy $m \in \mathsf{s} \cdot a \cdot b \cdot c$ khi và chỉ khi có $n_0, n_1, n_2$ sao cho $e_{n_0} \subseteq a$, $e_{n_1} \subseteq b$, $e_{n_2} \subseteq c$ và $m \in (e_{n_0} \cdot e_{n_2}) \cdot (e_{n_1} \cdot e_{n_2})$. Khi đó tính đơn điệu cho $m \in (a \cdot c) \cdot (b \cdot c)$.

Với chiều ngược lại, cho $m \in (a \cdot c) \cdot (b \cdot c)$. Khi đó có $n$ sao cho $e_n \subseteq b \cdot c$ và $\operatorname{cp}(n, m) \in a \cdot c$. Khẳng định thứ hai cho $j$ sao cho $e_j \subseteq c$ và $\operatorname{cp}(j, \operatorname{cp}(n, m)) \in a$. Với mỗi $i \in e_n$, khẳng định thứ nhất cho $j_i$ sao cho $e_{j_i} \subseteq c$ và $\operatorname{cp}(j_i, i) \in b$. Cho $n_0$, $n_1$ và $n_2$ là các mã của các tập hữu hạn
$$ \{ \operatorname{cp}(j, \operatorname{cp}(n, m)) \} \subseteq a , \qquad \{ \operatorname{cp}(j_i, i) : i \in e_n \} \subseteq b , \qquad e_j \cup \textstyle\bigcup_{i \in e_n} e_{j_i} \subseteq c . $$
Khi đó $\operatorname{cp}(n, m) \in e_{n_0} \cdot e_{n_2}$ và $e_n \subseteq e_{n_1} \cdot e_{n_2}$. Vậy $m \in (e_{n_0} \cdot e_{n_2}) \cdot (e_{n_1} \cdot e_{n_2})$, và $m \in \mathsf{s} \cdot a \cdot b \cdot c$.

Phép áp dụng là toàn phần, nên $\mathsf{s} \cdot a \cdot b$ có một giá trị. $\mathcal{P}(\mathbb{N})$ có nhiều hơn một phần tử, nên theo @lem:eftp-nontrivial đại số này không tầm thường. Cuối cùng, $e_j \subseteq \{ n \}$ chỉ đúng với $j = 0$ và $j = 2^n$. Không quy tắc nào của $\Gamma_f$ có dạng $\operatorname{cp}(0, m)$, vì $0$ không phải là một lũy thừa của 2. Vậy $\Gamma_f \cdot \{ n \} = \{ f(n) \}$.
:::

Hàm $f$ trong định lý không cần tính được. Đây là khác biệt chính giữa hai đại số. Trong $\mathcal{P}(\mathbb{N})$ mỗi hàm trên các số là một chương trình, nhưng mỗi chương trình đều đơn điệu và liên tục. Trong @sec:eftp-arithmetic, khác biệt này cho hai tập hợp khác nhau gồm các ánh xạ $N \to N$. Mô hình đồ thị bắt nguồn từ Scott [@scott1976]. Tệp `graph.go` của gói tính toán với các phần hữu hạn của các phần tử. Các phép thử `TestGraphKS` và `TestGraphFunction` kiểm tra các đẳng thức của $\mathsf{k}$ và $\mathsf{s}$ trên các tập hữu hạn ngẫu nhiên và đẳng thức của $\Gamma_f$. Còn nhiều đại số tổ hợp tử bộ phận khác nữa; sách của van Oosten liệt kê chúng [@vanoosten2008].

::: check chk:eftp-algebras
Đặt $f(n) = 2n + 1$. Hãy tính $\Gamma_f \cdot \{1, 3\}$ và $\Gamma_f \cdot \varnothing$. Sau đó hãy giải thích vì sao $\Gamma_f \cdot b$ là ảnh $f[b]$ với mỗi $b \subseteq \mathbb{N}$.
:::
